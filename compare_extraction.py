
import json
import re
from pathlib import Path
from difflib import SequenceMatcher
from collections import Counter


DATA_DIR = Path("data/extracted")

PYMUPDF_DIR = DATA_DIR / "pymupdf4llm"
MARKER_DIR = DATA_DIR / "marker"

REPORT_DIR = Path("data/reports")
REPORT_DIR.mkdir(parents=True, exist_ok=True)


BOOKS = [
    "Fiore_DC_Electrical_Circuit_Analysis",
    "Fiore_Semiconductor_Devices"
]


# -------------------------------
# Load extracted pages
# -------------------------------

def load_jsonl(path):

    records = {}

    with open(path, "r", encoding="utf-8") as file:

        for line in file:

            if not line.strip():
                continue

            record = json.loads(line)

            page = record["page"]

            if page in records:
                raise ValueError(
                    f"Duplicate page {page}: {path}"
                )

            records[page] = record

    return records


# -------------------------------
# Normalize for comparison only
# -------------------------------

def normalize(text):

    text = re.sub(r"\s+", " ", text)

    return text.strip().lower()


# -------------------------------
# Text similarity
# -------------------------------

def text_similarity(text1, text2):

    return round(
        SequenceMatcher(
            None,
            normalize(text1),
            normalize(text2),
            autojunk=False
        ).ratio() * 100,
        2
    )


# -------------------------------
# Detect Markdown tables
# -------------------------------

def count_tables(text):

    pattern = (
        r"^\s*\|?\s*:?-{3,}:?\s*"
        r"(?:\|\s*:?-{3,}:?\s*)+"
        r"\|?\s*$"
    )

    return len(
        re.findall(
            pattern,
            text,
            flags=re.MULTILINE
        )
    )


# -------------------------------
# Detect LaTeX expressions
# -------------------------------

def count_equations(text):

    pattern = (
        r"\$\$[\s\S]+?\$\$"
        r"|\$(?!\$)[^$\n]+?\$"
        r"|\\\[[\s\S]+?\\\]"
        r"|\\\([\s\S]+?\\\)"
    )

    return len(re.findall(pattern, text))


# -------------------------------
# Detect adjacent repeated words
# -------------------------------

def repeated_words(text):

    pattern = r"\b(\w+)\s+\1\b"

    return re.findall(
        pattern,
        text,
        flags=re.IGNORECASE
    )


# -------------------------------
# Detect repeated lines
# -------------------------------

def repeated_lines(text):

    lines = [
        line.strip()
        for line in text.splitlines()
        if len(line.strip()) >= 15
    ]

    counts = Counter(lines)

    return {
        line: count
        for line, count in counts.items()
        if count > 1
    }


# -------------------------------
# Technical symbol statistics
# -------------------------------

def count_symbols(text):

    symbols = [
        "Ω", "Ω", "μ", "µ",
        "±", "−", "×", "÷",
        "√", "π", "α", "β",
        "Δ", "θ", "°"
    ]

    return {
        symbol: text.count(symbol)
        for symbol in symbols
        if symbol in text
    }


# -------------------------------
# Analyze extracted text
# -------------------------------

def analyze(text):

    return {
        "characters": len(text),

        "words": len(text.split()),

        "markdown_tables": count_tables(text),

        "latex_expressions": count_equations(text),

        "repeated_words": repeated_words(text),

        "repeated_lines": repeated_lines(text),

        "technical_symbols": count_symbols(text),

        "replacement_characters": text.count("\ufffd")
    }


# -------------------------------
# Compare individual pages
# -------------------------------

def compare_page(page, pymupdf_record, marker_record):

    if pymupdf_record["filename"] != marker_record["filename"]:
        raise ValueError("Textbook filename mismatch")

    pymupdf_text = pymupdf_record["text"]
    marker_text = marker_record["text"]

    pymupdf_stats = analyze(pymupdf_text)
    marker_stats = analyze(marker_text)

    return {
        "page": page,

        "similarity_percent": text_similarity(
            pymupdf_text,
            marker_text
        ),

        "pymupdf4llm": pymupdf_stats,

        "marker": marker_stats,

        "word_difference": (
            marker_stats["words"]
            - pymupdf_stats["words"]
        ),

        "character_difference": (
            marker_stats["characters"]
            - pymupdf_stats["characters"]
        )
    }


# -------------------------------
# Main comparison
# -------------------------------

def main():

    all_results = []

    review_path = (
        REPORT_DIR / "extraction_comparison.md"
    )

    with open(
        review_path, "w", encoding="utf-8"
    ) as review:

        review.write("# Extraction Comparison\n\n")

        for book in BOOKS:

            pymupdf_path = (
                PYMUPDF_DIR / f"{book}_test.jsonl"
            )

            marker_path = (
                MARKER_DIR / f"{book}_test.jsonl"
            )

            pymupdf_pages = load_jsonl(pymupdf_path)
            marker_pages = load_jsonl(marker_path)

            if set(pymupdf_pages) != set(marker_pages):

                raise ValueError(
                    f"Page mismatch in {book}"
                )

            print(f"\nTextbook: {book}")

            review.write(f"\n# {book}\n\n")

            for page in sorted(pymupdf_pages):

                result = compare_page(
                    page,
                    pymupdf_pages[page],
                    marker_pages[page]
                )

                result["book"] = book

                all_results.append(result)

                p = result["pymupdf4llm"]
                m = result["marker"]

                print(f"\nPDF Page: {page}")

                print(
                    "Similarity:",
                    result["similarity_percent"],
                    "%"
                )

                print(
                    "Words:",
                    p["words"], "vs", m["words"]
                )

                print(
                    "Tables:",
                    p["markdown_tables"],
                    "vs",
                    m["markdown_tables"]
                )

                print(
                    "LaTeX expressions:",
                    p["latex_expressions"],
                    "vs",
                    m["latex_expressions"]
                )

                print(
                    "Repeated words:",
                    len(p["repeated_words"]),
                    "vs",
                    len(m["repeated_words"])
                )

                # Save both outputs for inspection.

                review.write(
                    f"\n## PDF Page {page}\n\n"
                )

                review.write(
                    f"Similarity: "
                    f"{result['similarity_percent']}%\n\n"
                )

                review.write(
                    "### PyMuPDF4LLM\n\n"
                )

                review.write(
                    pymupdf_pages[page]["text"]
                )

                review.write(
                    "\n\n### Marker\n\n"
                )

                review.write(
                    marker_pages[page]["text"]
                )

                review.write("\n\n---\n\n")

    # -------------------------------
    # Overall comparison
    # -------------------------------

    summary = {
        "total_pages": len(all_results),

        "average_similarity": round(
            sum(
                r["similarity_percent"]
                for r in all_results
            ) / len(all_results),
            2
        ),

        "pymupdf4llm": {},

        "marker": {}
    }

    for method in ["pymupdf4llm", "marker"]:

        for metric in [
            "characters",
            "words",
            "markdown_tables",
            "latex_expressions",
            "replacement_characters"
        ]:

            summary[method][metric] = sum(
                r[method][metric]
                for r in all_results
            )

        summary[method]["repeated_words"] = sum(
            len(r[method]["repeated_words"])
            for r in all_results
        )

    report = {
        "summary": summary,
        "page_comparisons": all_results
    }

    report_path = (
        REPORT_DIR / "extraction_comparison.json"
    )

    with open(
        report_path, "w", encoding="utf-8"
    ) as file:

        json.dump(
            report,
            file,
            indent=4,
            ensure_ascii=False
        )

    print("\n==============================")
    print("FINAL COMPARISON")
    print("==============================")

    print(
        json.dumps(
            summary,
            indent=4,
            ensure_ascii=False
        )
    )

    print("\nJSON report:", report_path)
    print("Markdown review:", review_path)


if __name__ == "__main__":
    main()
