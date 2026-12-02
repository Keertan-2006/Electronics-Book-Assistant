
import json
import re
import unicodedata

from pathlib import Path
from collections import Counter


# ==========================================
# 1. CONFIGURATION
# ==========================================

DATA_DIR = Path("data")

PROCESSED_DIR = DATA_DIR / "processed"

TOC_DIR = (
    DATA_DIR / "extracted" / "pymupdf4llm"
)

REPORT_DIR = DATA_DIR / "reports"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
REPORT_DIR.mkdir(parents=True, exist_ok=True)

TEST_MODE = False

BOOKS = {
    "Fiore_DC_Electrical_Circuit_Analysis.pdf": 374,
    "Fiore_Semiconductor_Devices.pdf": 485
}


# ==========================================
# 2. LOAD JSONL
# ==========================================

def load_jsonl(path):

    if not path.is_file():
        raise FileNotFoundError(path)

    records = []

    with open(path, "r", encoding="utf-8") as file:

        for line in file:

            if line.strip():
                records.append(json.loads(line))

    return records


# ==========================================
# 3. NORMALIZE BOOKMARK TITLES
# ==========================================

def normalize_title(title):

    title = unicodedata.normalize(
        "NFC", title
    )

    title = re.sub(
        r"\s+",
        " ",
        title
    )

    return title.strip()


# ==========================================
# 4. IDENTIFY CONTENTS PAGE ENTRIES
# ==========================================

def is_contents_entry(title):

    # Detect dotted leaders followed by
    # a printed page number.

    if re.search(
        r"(?:\.\s*){3,}\d+\s*$",
        title
    ):
        return True

    if re.search(
        r"…+\s*\d+\s*$",
        title
    ):
        return True

    # Detect tab-separated page numbers.
    if re.search(
        r"\t+\s*\d+\s*$",
        title
    ):
        return True

    return False


# ==========================================
# 5. CLASSIFY BOOKMARK
# ==========================================

def classify_bookmark(title):

    # Examples:
    # 6.4 Thévenin's Theorem
    # 3.2.1 Some subsection

    section_match = re.match(
        r"^(\d+(?:\.\d+)+)\.?\s+(.+)$",
        title
    )

    if section_match:

        number = section_match.group(1)

        return {
            "type": "section",
            "chapter_number": int(
                number.split(".")[0]
            ),
            "section_number": number,
            "title": section_match.group(2)
        }

    # Examples:
    # Chapter 6: Network Theorems
    # Chapter 6 - Network Theorems
    # 6 Network Theorems

    chapter_match = re.match(
        r"^(?:Chapter\s+)?"
        r"(\d+)\s*"
        r"(?:[:.\-–—]\s*|\s+)"
        r"(.+)$",
        title,
        flags=re.IGNORECASE
    )

    if chapter_match:

        return {
            "type": "chapter",
            "chapter_number": int(
                chapter_match.group(1)
            ),
            "section_number": None,
            "title": chapter_match.group(2)
        }

    # Chapter number without a title.
    chapter_only = re.fullmatch(
        r"Chapter\s+(\d+)",
        title,
        flags=re.IGNORECASE
    )

    if chapter_only:

        return {
            "type": "chapter",
            "chapter_number": int(
                chapter_only.group(1)
            ),
            "section_number": None,
            "title": None
        }

    return {
        "type": "other",
        "chapter_number": None,
        "section_number": None,
        "title": title
    }


# ==========================================
# 6. LOAD AND FILTER BOOKMARKS
# ==========================================

def load_bookmarks(filename):

    stem = Path(filename).stem

    toc_path = TOC_DIR / f"{stem}_toc.json"

    if not toc_path.is_file():
        raise FileNotFoundError(toc_path)

    with open(
        toc_path, "r", encoding="utf-8"
    ) as file:

        raw_toc = json.load(file)

    bookmarks = []

    seen = set()

    rejected = Counter()

    total_pages = BOOKS[filename]

    for order, entry in enumerate(raw_toc):

        if len(entry) < 3:

            rejected["invalid_entry"] += 1
            continue

        level, raw_title, page = entry[:3]

        if (
            not isinstance(page, int)
            or not 1 <= page <= total_pages
        ):

            rejected["invalid_page"] += 1
            continue

        if is_contents_entry(raw_title):

            rejected["contents_entry"] += 1
            continue

        title = normalize_title(raw_title)

        if not title:

            rejected["empty_title"] += 1
            continue

        key = (
            page,
            title.casefold()
        )

        if key in seen:

            rejected["duplicate"] += 1
            continue

        seen.add(key)

        classification = classify_bookmark(
            title
        )

        bookmarks.append({
            "level": level,
            "page": page,
            "order": order,
            "original_title": title,
            **classification
        })

    # Keep original bookmark order for
    # headings sharing the same PDF page.

    bookmarks.sort(
        key=lambda item: (
            item["page"],
            item["order"]
        )
    )

    report = {
        "original_bookmarks": len(raw_toc),

        "retained_bookmarks": len(bookmarks),

        "rejected_bookmarks": dict(rejected),

        "chapter_bookmarks": sum(
            b["type"] == "chapter"
            for b in bookmarks
        ),

        "section_bookmarks": sum(
            b["type"] == "section"
            for b in bookmarks
        )
    }

    return bookmarks, report


# ==========================================
# 7. IDENTIFY SUBSECTION CANDIDATES
# ==========================================

def is_subsection_candidate(bookmark):

    if bookmark["type"] != "other":
        return False

    title = bookmark["title"]

    excluded = (
        "preface",
        "table of contents",
        "contents",
        "index",
        "appendix",
        "references",
        "bibliography",
        "copyright",
        "figure ",
        "table "
    )

    if title.lower().startswith(excluded):
        return False

    return True


# ==========================================
# 8. BUILD METADATA FOR EVERY PDF PAGE
# ==========================================

def build_page_metadata(bookmarks, total_pages):

    metadata = {}

    current_chapter = None
    current_chapter_title = None

    current_section = None
    current_section_title = None
    current_section_level = None

    current_subsection = None

    pointer = 0

    for page in range(1, total_pages + 1):

        # Capture the section active before
        # new headings appear on this page.

        section_at_page_start = (
            current_section
        )

        section_title_at_page_start = (
            current_section_title
        )

        page_headings = []

        while (
            pointer < len(bookmarks)
            and bookmarks[pointer]["page"] == page
        ):

            bookmark = bookmarks[pointer]

            page_headings.append({
                "title": bookmark["original_title"],
                "type": bookmark["type"],
                "level": bookmark["level"]
            })

            # ----------------------------------
            # Chapter bookmark
            # ----------------------------------

            if bookmark["type"] == "chapter":

                current_chapter = (
                    bookmark["chapter_number"]
                )

                current_chapter_title = (
                    bookmark["title"]
                )

                current_section = None
                current_section_title = None
                current_section_level = None
                current_subsection = None

            # ----------------------------------
            # Numbered section bookmark
            # ----------------------------------

            elif bookmark["type"] == "section":

                new_chapter = (
                    bookmark["chapter_number"]
                )

                if new_chapter != current_chapter:

                    current_chapter = new_chapter

                    # Do not invent a chapter title.
                    current_chapter_title = None

                current_section = (
                    bookmark["section_number"]
                )

                current_section_title = (
                    bookmark["title"]
                )

                current_section_level = (
                    bookmark["level"]
                )

                current_subsection = None

            # ----------------------------------
            # Unnumbered subsection candidate
            # ----------------------------------

            elif (
                current_section is not None
                and current_section_level is not None
                and bookmark["level"]
                    > current_section_level
                and is_subsection_candidate(
                    bookmark
                )
            ):

                current_subsection = (
                    bookmark["title"]
                )

            elif (
                current_section_level is not None
                and bookmark["level"]
                    <= current_section_level
            ):

                # Avoid carrying an old subsection
                # into unrelated headings.
                current_subsection = None

                if bookmark["level"] == 1:

                    current_chapter = None
                    current_chapter_title = None
                    current_section = None
                    current_section_title = None
                    current_section_level = None

            pointer += 1

        metadata[page] = {
            "chapter_number": current_chapter,

            "chapter_title": current_chapter_title,

            "section_number": current_section,

            "section": current_section_title,

            "subsection": current_subsection,

            "section_at_page_start":
                section_at_page_start,

            "section_title_at_page_start":
                section_title_at_page_start,

            "headings_on_page": page_headings,

            "metadata_source": "pdf_bookmarks"
        }

    return metadata


# ==========================================
# 9. EXTRACT MARKDOWN HEADINGS
# ==========================================

def extract_markdown_headings(text):

    headings = []

    inside_math = False
    inside_code = False

    for line in text.splitlines():

        line = line.strip()

        if line.startswith("```"):
            inside_code = not inside_code
            continue

        if line == "$$":
            inside_math = not inside_math
            continue

        if inside_math or inside_code:
            continue

        match = re.match(
            r"^(#{1,6})\s+(.+)$",
            line
        )

        if not match:
            continue

        title = match.group(2)

        title = re.sub(
            r"[*_~]",
            "",
            title
        ).strip()

        # Figure captions are not sections.
        if re.match(
            r"^(?:Figure|Table)\s+\d",
            title,
            flags=re.IGNORECASE
        ):
            continue

        headings.append({
            "level": len(match.group(1)),
            "title": title
        })

    return headings


# ==========================================
# 10. ENRICH INDIVIDUAL PAGE
# ==========================================

def enrich_page(record, page_metadata):

    result = dict(record)

    result.update(page_metadata)

    markdown_headings = (
        extract_markdown_headings(
            record["text"]
        )
    )

    result["markdown_headings"] = (
        markdown_headings
    )

    flags = list(
        record.get("quality_flags", [])
    )

    if result["chapter_number"] is None:

        flags.append(
            "chapter_not_assigned"
        )

    if result["section_number"] is None:

        flags.append(
            "section_not_assigned"
        )

    # Identify pages where a section changes.
    start_section = result[
        "section_at_page_start"
    ]

    end_section = result[
        "section_number"
    ]

    section_headings = [
        h for h in result["headings_on_page"]
        if h["type"] == "section"
    ]

    result["section_transition"] = (
        len(section_headings) > 1
        or (
            start_section is not None
            and start_section != end_section
        )
    )

    if result["section_transition"]:

        flags.append(
            "section_transition_page"
        )

    # Compare numbered Markdown headings
    # against bookmark section numbers.

    markdown_sections = []

    for heading in markdown_headings:

        classification = classify_bookmark(
            heading["title"]
        )

        if classification["type"] == "section":

            markdown_sections.append(
                classification["section_number"]
            )

    result["markdown_section_numbers"] = (
        markdown_sections
    )

    if (
        markdown_sections
        and end_section is not None
        and end_section not in markdown_sections
    ):

        flags.append(
            "heading_bookmark_mismatch"
        )

    result["quality_flags"] = sorted(
        set(flags)
    )

    return result


# ==========================================
# 11. SAVE JSONL
# ==========================================

def save_jsonl(records, path):

    with open(
        path, "w", encoding="utf-8"
    ) as file:

        for record in records:

            file.write(
                json.dumps(
                    record,
                    ensure_ascii=False
                ) + "\n"
            )


# ==========================================
# 12. SAVE MARKDOWN REVIEW
# ==========================================

def save_markdown(records, path):

    with open(
        path, "w", encoding="utf-8"
    ) as file:

        for record in records:

            file.write(
                f"\n\n# {record['book']}\n\n"
            )

            file.write(
                f"## PDF Page {record['page']}\n\n"
            )

            file.write(
                f"**Chapter:** "
                f"{record['chapter_number']}\n\n"
            )

            file.write(
                f"**Chapter title:** "
                f"{record['chapter_title']}\n\n"
            )

            file.write(
                f"**Section:** "
                f"{record['section_number']} "
                f"{record['section']}\n\n"
            )

            file.write(
                f"**Subsection:** "
                f"{record['subsection']}\n\n"
            )

            file.write(
                f"**Section transition:** "
                f"{record['section_transition']}\n\n"
            )

            file.write(
                f"**Quality flags:** "
                f"{record['quality_flags']}\n\n"
            )

            file.write(record["text"])

            file.write("\n\n---\n")


# ==========================================
# 13. GENERATE REPORT
# ==========================================

def generate_report(records, bookmark_reports):

    total = len(records)

    chapter_assigned = sum(
        r["chapter_number"] is not None
        for r in records
    )

    section_assigned = sum(
        r["section_number"] is not None
        for r in records
    )

    subsection_assigned = sum(
        r["subsection"] is not None
        for r in records
    )

    flag_counts = Counter()

    for record in records:

        flag_counts.update(
            record["quality_flags"]
        )

    return {
        "test_mode": TEST_MODE,

        "total_pages": total,

        "total_books": len({
            r["filename"] for r in records
        }),

        "chapters_assigned": chapter_assigned,

        "sections_assigned": section_assigned,

        "subsections_assigned": subsection_assigned,

        "chapter_coverage_percent": round(
            chapter_assigned / total * 100, 2
        ),

        "section_coverage_percent": round(
            section_assigned / total * 100, 2
        ),

        "section_transition_pages": sum(
            r["section_transition"]
            for r in records
        ),

        "heading_bookmark_mismatches": sum(
            "heading_bookmark_mismatch"
            in r["quality_flags"]
            for r in records
        ),

        "quality_flags": dict(flag_counts),

        "bookmark_reports": bookmark_reports,

        "page_metadata": [
            {
                "book": r["book"],
                "page": r["page"],
                "chapter_number":
                    r["chapter_number"],
                "chapter_title":
                    r["chapter_title"],
                "section_number":
                    r["section_number"],
                "section":
                    r["section"],
                "subsection":
                    r["subsection"],
                "headings_on_page":
                    r["headings_on_page"],
                "markdown_headings":
                    r["markdown_headings"],
                "quality_flags":
                    r["quality_flags"]
            }

            for r in records
        ]
    }


# ==========================================
# 14. MAIN FUNCTION
# ==========================================

def main():

    suffix = "_test" if TEST_MODE else ""

    input_path = (
        PROCESSED_DIR /
        f"pages{suffix}.jsonl"
    )

    records = load_jsonl(input_path)

    if not records:
        raise ValueError("Empty dataset")

    print("Electronics Book Assistant")
    print("Chapter and Section Metadata")

    print(
        "Mode:",
        "TEST" if TEST_MODE else "FULL"
    )

    all_page_metadata = {}

    bookmark_reports = {}

    # --------------------------------------
    # Build metadata for both textbooks
    # --------------------------------------

    for filename, total_pages in BOOKS.items():

        print(f"\nLoading bookmarks: {filename}")

        bookmarks, report = load_bookmarks(
            filename
        )

        bookmark_reports[filename] = report

        all_page_metadata[filename] = (
            build_page_metadata(
                bookmarks,
                total_pages
            )
        )

        print(
            "Original bookmarks:",
            report["original_bookmarks"]
        )

        print(
            "Retained bookmarks:",
            report["retained_bookmarks"]
        )

        print(
            "Rejected bookmarks:",
            report["rejected_bookmarks"]
        )

        print(
            "Chapter bookmarks:",
            report["chapter_bookmarks"]
        )

        print(
            "Section bookmarks:",
            report["section_bookmarks"]
        )

    # --------------------------------------
    # Enrich consolidated dataset
    # --------------------------------------

    enriched_records = []

    seen = set()

    print("\nAssigning metadata...")

    for record in records:

        filename = record["filename"]

        page = record["page"]

        key = (filename, page)

        if key in seen:

            raise ValueError(
                f"Duplicate record: {key}"
            )

        seen.add(key)

        if filename not in all_page_metadata:

            raise ValueError(
                f"Unknown textbook: {filename}"
            )

        if page not in all_page_metadata[filename]:

            raise ValueError(
                f"Invalid PDF page: {page}"
            )

        page_metadata = (
            all_page_metadata[filename][page]
        )

        enriched = enrich_page(
            record,
            page_metadata
        )

        enriched_records.append(enriched)

        print(
            f"\n{Path(filename).stem} | "
            f"Page {page}"
        )

        print(
            "Chapter:",
            enriched["chapter_number"]
        )

        print(
            "Chapter title:",
            enriched["chapter_title"]
        )

        print(
            "Section:",
            enriched["section_number"],
            enriched["section"]
        )

        print(
            "Subsection:",
            enriched["subsection"]
        )

        print(
            "Section transition:",
            enriched["section_transition"]
        )

    # --------------------------------------
    # Save enriched dataset
    # --------------------------------------

    output_path = (
        PROCESSED_DIR /
        f"pages_enriched{suffix}.jsonl"
    )

    save_jsonl(
        enriched_records,
        output_path
    )

    markdown_path = (
        PROCESSED_DIR /
        f"pages_enriched{suffix}.md"
    )

    save_markdown(
        enriched_records,
        markdown_path
    )

    # --------------------------------------
    # Save metadata report
    # --------------------------------------

    report = generate_report(
        enriched_records,
        bookmark_reports
    )

    report_path = (
        REPORT_DIR /
        f"metadata{suffix}_report.json"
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

    # --------------------------------------
    # Display results
    # --------------------------------------

    print("\n==============================")
    print("METADATA ENRICHMENT COMPLETED")
    print("==============================")

    for key, value in report.items():

        if key not in [
            "page_metadata",
            "bookmark_reports"
        ]:

            print(f"{key}: {value}")

    print("\nDataset:", output_path)
    print("Markdown:", markdown_path)
    print("Report:", report_path)


if __name__ == "__main__":
    main()
