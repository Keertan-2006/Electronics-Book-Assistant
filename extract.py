
import json
import time
from pathlib import Path

import pymupdf
import pymupdf4llm


# -------------------------------
# Configuration
# -------------------------------

DATA_DIR = Path("data")

OUTPUT_DIR = DATA_DIR / "extracted" / "pymupdf4llm"
REPORT_DIR = DATA_DIR / "reports"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
REPORT_DIR.mkdir(parents=True, exist_ok=True)


BOOKS = {
    "Fiore_DC_Electrical_Circuit_Analysis.pdf":
        "DC Electrical Circuit Analysis - James M. Fiore",

    "Fiore_Semiconductor_Devices.pdf":
        "Semiconductor Devices - James M. Fiore"
}


# Extract selected pages for initial testing.
TEST_MODE = False

TEST_PAGES = {
    "Fiore_DC_Electrical_Circuit_Analysis.pdf":
        [47, 181, 182, 185],

    "Fiore_Semiconductor_Devices.pdf":
        [47, 78, 79, 110]
}


# -------------------------------
# Extraction
# -------------------------------

def extract_book(filename, book_name):

    pdf_path = DATA_DIR / filename

    if not pdf_path.is_file():
        raise FileNotFoundError(
            f"Missing textbook: {pdf_path}"
        )

    print(f"\nExtracting: {book_name}")

    start = time.perf_counter()

    records = []

    with pymupdf.open(pdf_path) as doc:

        total_pages = len(doc)

        # Extract PDF bookmarks.
        toc = doc.get_toc()

        if TEST_MODE:
            page_indices = [
                page - 1
                for page in TEST_PAGES[filename]
            ]
        else:
            page_indices = list(range(total_pages))

        # Validate page numbers.
        for page_index in page_indices:

            if not 0 <= page_index < total_pages:
                raise ValueError(
                    f"Invalid PDF page: {page_index + 1}"
                )

        # Structured Markdown extraction.
        extracted = pymupdf4llm.to_markdown(
            doc,
            pages=page_indices,
            page_chunks=True,
            write_images=False,
            embed_images=False,
            show_progress=True
        )

        # Ensure no requested pages were lost.
        if len(extracted) != len(page_indices):
            raise ValueError(
                "Extracted page count mismatch"
            )

        for page_index, item in zip(
            page_indices, extracted
        ):

            markdown = item["text"].strip()

            metadata = item.get("metadata", {})

            actual_page = metadata.get(
                "page", page_index + 1
            )

            if actual_page != page_index + 1:
                raise ValueError(
                    "Extracted page number mismatch"
                )

            # Preserve original plain text for comparison.
            raw_text = doc[page_index].get_text(
                sort=False
            ).strip()

            quality_flags = []

            if not markdown:
                quality_flags.append("empty_text")

            if "\ufffd" in markdown:
                quality_flags.append(
                    "replacement_character"
                )

            if any(
                0xE000 <= ord(char) <= 0xF8FF
                for char in markdown
            ):
                quality_flags.append(
                    "private_use_character"
                )

            record = {
                "book": book_name,
                "filename": filename,
                "page": page_index + 1,

                "extraction_method": "pymupdf4llm",

                "raw_text": raw_text,
                "text": markdown,

                "character_count": len(markdown),
                "word_count": len(markdown.split()),

                "quality_flags": quality_flags
            }

            records.append(record)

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

    # -------------------------------
    # Save Bookmarks
    # -------------------------------

    toc_path = OUTPUT_DIR / (
        pdf_path.stem + "_toc.json"
    )

    with open(
        toc_path, "w", encoding="utf-8"
    ) as file:

        json.dump(
            toc,
            file,
            indent=4,
            ensure_ascii=False
        )

    # -------------------------------
    # Extraction Statistics
    # -------------------------------

    elapsed = time.perf_counter() - start

    report = {
        "book": book_name,
        "filename": filename,
        "total_pdf_pages": total_pages,
        "extracted_pages": len(records),
        "bookmarks": len(toc),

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

    print("Total PDF pages:", total_pages)
    print("Extracted pages:", len(records))
    print("Bookmarks:", len(toc))
    print("Characters:", report["total_characters"])
    print("Words:", report["total_words"])
    print("Empty pages:", report["empty_pages"])
    print("Flagged pages:", len(report["flagged_pages"]))
    print("Time taken:", round(elapsed, 2), "seconds")

    print("JSONL saved:", jsonl_path)
    print("Markdown saved:", markdown_path)
    print("Bookmarks saved:", toc_path)

    return report


# -------------------------------
# Main
# -------------------------------

def main():

    start = time.perf_counter()

    reports = []

    print("Electronics Book Assistant")
    print("PyMuPDF4LLM Extraction")

    print(
        "Mode:",
        "TEST" if TEST_MODE else "FULL"
    )

    for filename, book_name in BOOKS.items():

        report = extract_book(
            filename,
            book_name
        )

        reports.append(report)

    total_time = time.perf_counter() - start

    final_report = {
        "extractor": "pymupdf4llm",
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

        "total_time": round(total_time, 2),

        "books": reports
    }

    report_name = (
        "pymupdf4llm_test_report.json"
        if TEST_MODE
        else "pymupdf4llm_report.json"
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
        "Total PDF pages:",
        final_report["total_pdf_pages"]
    )

    print(
        "Extracted pages:",
        final_report["total_extracted_pages"]
    )

    print(
        "Flagged pages:",
        final_report["total_flagged_pages"]
    )

    print(
        "Total execution time:",
        round(total_time, 2),
        "seconds"
    )

    print("Report saved:", report_path)


if __name__ == "__main__":
    main()
