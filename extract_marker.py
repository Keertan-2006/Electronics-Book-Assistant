
import os

# Force CPU processing before importing Marker.
os.environ["TORCH_DEVICE"] = "cpu"
os.environ["CUDA_VISIBLE_DEVICES"] = ""

import json
import time
import unicodedata
from pathlib import Path

import pymupdf

from marker.converters.pdf import PdfConverter
from marker.models import create_model_dict
from marker.config.parser import ConfigParser
from marker.output import text_from_rendered


# -------------------------------
# Configuration
# -------------------------------

DATA_DIR = Path("data")
OUTPUT_DIR = DATA_DIR / "extracted" / "marker"
REPORT_DIR = DATA_DIR / "reports"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
REPORT_DIR.mkdir(parents=True, exist_ok=True)

BOOKS = {
    "Fiore_DC_Electrical_Circuit_Analysis.pdf":
        "DC Electrical Circuit Analysis - James M. Fiore",

    "Fiore_Semiconductor_Devices.pdf":
        "Semiconductor Devices - James M. Fiore"
}

TEST_MODE = False

TEST_PAGES = {
    "Fiore_DC_Electrical_Circuit_Analysis.pdf":
        [47, 181, 182, 185],

    "Fiore_Semiconductor_Devices.pdf":
        [47, 78, 79, 110]
}


# -------------------------------
# Quality checks
# -------------------------------

def check_quality(text):

    flags = []

    if not text.strip():
        flags.append("empty_text")

    if "\ufffd" in text:
        flags.append("replacement_character")

    if any(
        unicodedata.category(char) == "Co"
        for char in text
    ):
        flags.append("private_use_character")

    return flags


# -------------------------------
# Extract textbook
# -------------------------------

def extract_book(filename, book_name, models):

    pdf_path = DATA_DIR / filename

    if not pdf_path.is_file():
        raise FileNotFoundError(pdf_path)

    print(f"\nExtracting: {book_name}")

    start = time.perf_counter()

    records = []

    with pymupdf.open(pdf_path) as doc:

        total_pages = len(doc)

        if TEST_MODE:
            pages = TEST_PAGES[filename]
        else:
            pages = list(range(1, total_pages + 1))

        for page_number in pages:

            if not 1 <= page_number <= total_pages:
                raise ValueError(
                    f"Invalid page: {page_number}"
                )

            page_start = time.perf_counter()

            print(
                f"\nProcessing PDF page "
                f"{page_number}/{total_pages}"
            )

            config = {
                "output_format": "markdown",

                "page_range": str(page_number - 1),

                "disable_image_extraction": True,

                "disable_multiprocessing": True,

                "use_llm": False,

                "paginate_output": False
            }

            config_parser = ConfigParser(config)

            converter = PdfConverter(
                config=config_parser.generate_config_dict(),

                artifact_dict=models,

                processor_list=config_parser.get_processors(),

                renderer=config_parser.get_renderer(),

                llm_service=None
            )

            rendered = converter(str(pdf_path))

            markdown, _, _ = text_from_rendered(
                rendered
            )

            markdown = markdown.strip()

            raw_text = doc[
                page_number - 1
            ].get_text(sort=False).strip()

            elapsed = time.perf_counter() - page_start

            record = {
                "book": book_name,
                "filename": filename,
                "page": page_number,

                "extraction_method": "marker",

                "raw_text": raw_text,
                "text": markdown,

                "character_count": len(markdown),

                "word_count": len(markdown.split()),

                "quality_flags": check_quality(
                    markdown
                ),

                "extraction_time": round(elapsed, 2)
            }

            records.append(record)

            print(
                "Characters:",
                record["character_count"]
            )

            print(
                "Words:",
                record["word_count"]
            )

            print(
                "Time:",
                record["extraction_time"],
                "seconds"
            )

    # -------------------------------
    # Save JSONL
    # -------------------------------

    suffix = "_test" if TEST_MODE else ""

    jsonl_path = OUTPUT_DIR / (
        pdf_path.stem + suffix + ".jsonl"
    )

    with open(
        jsonl_path, "w", encoding="utf-8"
    ) as file:

        for record in records:

            file.write(
                json.dumps(
                    record,
                    ensure_ascii=False
                ) + "\n"
            )

    # -------------------------------
    # Save Markdown
    # -------------------------------

    markdown_path = OUTPUT_DIR / (
        pdf_path.stem + suffix + ".md"
    )

    with open(
        markdown_path, "w", encoding="utf-8"
    ) as file:

        for record in records:

            file.write(
                f"\n\n# PDF Page {record['page']}\n\n"
            )

            file.write(record["text"])
            file.write("\n\n---\n")

    elapsed = time.perf_counter() - start

    report = {
        "book": book_name,
        "filename": filename,

        "total_pdf_pages": total_pages,

        "extracted_pages": len(records),

        "total_characters": sum(
            r["character_count"] for r in records
        ),

        "total_words": sum(
            r["word_count"] for r in records
        ),

        "empty_pages": sum(
            not r["text"] for r in records
        ),

        "flagged_pages": [
            {
                "page": r["page"],
                "flags": r["quality_flags"]
            }
            for r in records
            if r["quality_flags"]
        ],

        "extraction_time": round(elapsed, 2)
    }

    print("\nBook extraction completed!")
    print("Extracted pages:", len(records))
    print("Words:", report["total_words"])
    print("Time:", round(elapsed, 2), "seconds")

    print("JSONL saved:", jsonl_path)
    print("Markdown saved:", markdown_path)

    return report


# -------------------------------
# Main
# -------------------------------

def main():

    start = time.perf_counter()

    print("Electronics Book Assistant")
    print("Marker Extraction")
    print("Device: CPU")

    print(
        "Mode:",
        "TEST" if TEST_MODE else "FULL"
    )

    # Load models only once.
    print("\nLoading Marker models...")

    model_start = time.perf_counter()

    models = create_model_dict()

    model_loading_time = round(
        time.perf_counter() - model_start, 2
    )

    print(
        "Model loading time:",
        model_loading_time,
        "seconds"
    )

    reports = []

    for filename, book_name in BOOKS.items():

        report = extract_book(
            filename,
            book_name,
            models
        )

        reports.append(report)

    total_time = time.perf_counter() - start

    final_report = {
        "extractor": "marker",

        "device": "cpu",

        "test_mode": TEST_MODE,

        "total_books": len(reports),

        "total_pdf_pages": sum(
            r["total_pdf_pages"] for r in reports
        ),

        "total_extracted_pages": sum(
            r["extracted_pages"] for r in reports
        ),

        "total_empty_pages": sum(
            r["empty_pages"] for r in reports
        ),

        "total_flagged_pages": sum(
            len(r["flagged_pages"]) for r in reports
        ),

        "model_loading_time": model_loading_time,

        "total_extraction_time": round(
            sum(
                r["extraction_time"] for r in reports
            ),
            2
        ),

        "total_time": round(total_time, 2),

        "books": reports
    }

    report_name = (
        "marker_test_report.json"
        if TEST_MODE
        else "marker_report.json"
    )

    report_path = REPORT_DIR / report_name

    with open(
        report_path, "w", encoding="utf-8"
    ) as file:

        json.dump(
            final_report,
            file,
            indent=4,
            ensure_ascii=False
        )

    print("\nExtraction completed!")
    print("-------------------------------")

    print("Total books:", len(reports))

    print(
        "Extracted pages:",
        final_report["total_extracted_pages"]
    )

    print(
        "Flagged pages:",
        final_report["total_flagged_pages"]
    )

    print(
        "Model loading time:",
        model_loading_time,
        "seconds"
    )

    print(
        "Total execution time:",
        round(total_time, 2),
        "seconds"
    )

    print("Report saved:", report_path)


if __name__ == "__main__":
    main()

