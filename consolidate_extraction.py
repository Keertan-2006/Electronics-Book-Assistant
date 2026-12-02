
import json
import re
import html
import unicodedata

from pathlib import Path
from collections import Counter


# ==========================================
# 1. CONFIGURATION
# ==========================================

DATA_DIR = Path("data")

PYMUPDF_DIR = DATA_DIR / "extracted" / "pymupdf4llm"
MARKER_DIR = DATA_DIR / "extracted" / "marker"

OUTPUT_DIR = DATA_DIR / "processed"
REPORT_DIR = DATA_DIR / "reports"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
REPORT_DIR.mkdir(parents=True, exist_ok=True)

TEST_MODE = False

BOOKS = [
    "Fiore_DC_Electrical_Circuit_Analysis",
    "Fiore_Semiconductor_Devices"
]


# ==========================================
# 2. LOAD JSONL FILES
# ==========================================

def load_jsonl(path):

    records = {}

    if not path.is_file():
        raise FileNotFoundError(path)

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


# ==========================================
# 3. EXTRACT MARKER LATEX EQUATIONS
# ==========================================

def extract_latex(text):

    pattern = (
        r"\$\$([\s\S]+?)\$\$"
        r"|(?<!\\)\$(?!\$)([^$\n]+?)\$"
        r"|\\\[([\s\S]+?)\\\]"
        r"|\\\(([\s\S]+?)\\\)"
    )

    equations = []

    for match in re.finditer(pattern, text):

        expression = next(
            group
            for group in match.groups()
            if group is not None
        )

        expression = expression.strip()

        # Ignore isolated mathematical variables.
        if "=" not in expression:
            continue

        if expression not in equations:
            equations.append(expression)

    return equations


# ==========================================
# 4. NORMALIZE EQUATIONS FOR COMPARISON
# ==========================================

def equation_signature(text):

    text = unicodedata.normalize("NFC", text)

    replacements = {
        "−": "-",
        "×": "*",
        "÷": "/",
        r"\times": "*",
        r"\cdot": "*",
        r"\parallel": "||",
        r"\Omega": "Ω",
        r"\mu": "μ"
    }

    for old, new in replacements.items():

        text = text.replace(old, new)

    text = re.sub(
        r"\\(?:mathrm|mathbf|text|mathit)\b",
        "",
        text
    )

    text = re.sub(
        r"\\(?:,|!|;|:|quad|qquad)",
        "",
        text
    )

    text = re.sub(
        r"[\s{}_]",
        "",
        text
    )

    return text


# ==========================================
# 5. DETECT PICTURE TEXT BLOCKS
# ==========================================

PICTURE_PATTERN = re.compile(
    r"<!--\s*Start of picture text\s*-->"
    r"(.*?)"
    r"<!--\s*End of picture text\s*-->",
    flags=re.DOTALL | re.IGNORECASE
)


def looks_like_equation(text):

    if "=" not in text:
        return False

    return bool(
        re.search(
            r"[A-Za-zΑ-Ωα-ω]"
            r"[A-Za-z0-9_ ]{0,20}\s*=",
            text
        )
    )


# ==========================================
# 6. MATCH FRACTIONS BETWEEN EXTRACTORS
# ==========================================

def find_matching_fraction(raw, candidates):

    raw_lines = [
        line.strip()
        for line in raw.splitlines()
        if line.strip()
    ]

    if len(raw_lines) != 2:
        return None

    if raw_lines[0].count("=") != 1:
        return None

    lhs, numerator = raw_lines[0].split("=", 1)

    denominator = raw_lines[1]

    expected = (
        equation_signature(lhs),
        equation_signature(numerator),
        equation_signature(denominator)
    )

    matches = []

    for candidate in candidates:

        match = re.fullmatch(
            r"\s*(.*?)\s*=\s*"
            r"\\frac\s*\{([^{}]+)\}"
            r"\s*\{([^{}]+)\}\s*",
            candidate
        )

        if not match:
            continue

        actual = tuple(
            equation_signature(value)
            for value in match.groups()
        )

        if expected == actual:
            matches.append(candidate)

    if len(matches) == 1:
        return matches[0]

    return None


# ==========================================
# 7. PROCESS MULTIPLE EQUATIONS
# ==========================================

def process_equation_block(content, candidates):

    lines = [
        line.strip()
        for line in content.splitlines()
        if line.strip()
    ]

    accepted = []
    uncertain = []
    output = []

    i = 0

    while i < len(lines):

        line = lines[i]

        # Preserve equation numbers.
        if re.fullmatch(
            r"\(\d+(?:\.\d+)+\)", line
        ):

            output.append(line)

            i += 1
            continue

        # Detect possible fraction structures.
        if (
            "=" in line
            and i + 1 < len(lines)
            and "=" not in lines[i + 1]
            and not re.fullmatch(
                r"\(\d+(?:\.\d+)+\)",
                lines[i + 1]
            )
        ):

            block = line + "\n" + lines[i + 1]

            matched = find_matching_fraction(
                block,
                candidates
            )

            if matched:

                accepted.append({
                    "original": block,
                    "latex": matched,
                    "method": "fraction_token_match"
                })

                output.append(
                    "$$\n" + matched + "\n$$"
                )

            else:

                uncertain.append({
                    "original": block,
                    "reason": "Unresolved fraction"
                })

            i += 2
            continue

        # Preserve self-contained equations.
        if line.count("=") == 1:

            lhs, rhs = line.split("=", 1)

            if lhs.strip() and rhs.strip():

                output.append(line)

                i += 1
                continue

        # Store unresolved content separately.
        uncertain.append({
            "original": line,
            "reason": "Unresolved equation structure"
        })

        i += 1

    return output, accepted, uncertain


# ==========================================
# 8. CLEAN HTML AND UNICODE FORMATTING
# ==========================================

def clean_formatting(text):

    text = html.unescape(text)

    text = unicodedata.normalize(
        "NFC",
        text
    )

    # Convert HTML line breaks.
    text = re.sub(
        r"<br\s*/?>",
        "\n",
        text,
        flags=re.IGNORECASE
    )

    # Preserve mathematical subscripts.
    text = re.sub(
        r"<sub>(.*?)</sub>",
        r"_{\1}",
        text,
        flags=re.IGNORECASE
    )

    # Preserve mathematical superscripts.
    text = re.sub(
        r"<sup>(.*?)</sup>",
        r"^{\1}",
        text,
        flags=re.IGNORECASE
    )

    # Remove unnecessary HTML formatting tags.
    text = re.sub(
        r"</?(?:u|span|div|p|b|i|strong|em)"
        r"(?:\s+[^>]*)?>",
        "",
        text,
        flags=re.IGNORECASE
    )

    # Remove invisible formatting characters.
    text = re.sub(
        r"[\u200b\u200c\u200d\ufeff]",
        "",
        text
    )

    return text


# ==========================================
# 9. REMOVE STANDALONE PAGE NUMBER
# ==========================================

def remove_page_number(text, page):

    lines = text.rstrip().splitlines()

    if lines and lines[-1].strip() == str(page):

        lines.pop()

    return "\n".join(lines)


# ==========================================
# 10. CONSOLIDATE INDIVIDUAL PAGE
# ==========================================

def consolidate_page(primary, secondary):

    page = primary["page"]

    # Validate source metadata.
    if primary["filename"] != secondary["filename"]:
        raise ValueError("Filename mismatch")

    if primary["book"] != secondary["book"]:
        raise ValueError("Book name mismatch")

    if page != secondary["page"]:
        raise ValueError("Page mismatch")

    # PyMuPDF4LLM is our primary source.
    text = primary["text"]

    # Marker provides supplementary equations.
    marker_equations = extract_latex(
        secondary["text"]
    )

    accepted_equations = []
    uncertain_equations = []
    removed_picture_blocks = []

    quality_flags = list(
        primary.get("quality_flags", [])
    )

    # --------------------------------------
    # Process picture-text blocks
    # --------------------------------------

    def process_picture(match):

        original = match.group(1)

        content = clean_formatting(
            original
        ).strip()

        if not content:
            return ""

        # Process mathematical content.
        if looks_like_equation(content):

            output, accepted, uncertain = (
                process_equation_block(
                    content,
                    marker_equations
                )
            )

            accepted_equations.extend(accepted)

            uncertain_equations.extend(uncertain)

            return (
                "\n\n"
                + "\n\n".join(output)
                + "\n\n"
            )

        # Exclude non-equation picture text.
        # Preserve it separately for auditing.
        removed_picture_blocks.append(content)

        return "\n"

    # Apply picture-text processing.
    text = PICTURE_PATTERN.sub(
        process_picture,
        text
    )

    # Clean HTML formatting.
    text = clean_formatting(text)

    # Remove trailing page number.
    text = remove_page_number(
        text,
        page
    )

    # Remove remaining HTML comments.
    text = re.sub(
        r"<!--[\s\S]*?-->",
        "",
        text
    )

    # Remove trailing whitespace.
    text = "\n".join(
        line.rstrip()
        for line in text.splitlines()
    )

    # Reduce excessive blank lines.
    text = re.sub(
        r"\n{3,}",
        "\n\n",
        text
    )

    text = text.strip()

    # --------------------------------------
    # Quality flags
    # --------------------------------------

    if uncertain_equations:

        quality_flags.append(
            "uncertain_equations"
        )

    if removed_picture_blocks:

        quality_flags.append(
            "picture_text_excluded"
        )

    if not text:

        quality_flags.append(
            "empty_text"
        )

    if "\ufffd" in text:

        quality_flags.append(
            "replacement_character"
        )

    if any(
        unicodedata.category(char) == "Co"
        for char in text
    ):

        quality_flags.append(
            "private_use_character"
        )

    # --------------------------------------
    # Final page record
    # --------------------------------------

    return {
        "book": primary["book"],

        "filename": primary["filename"],

        "page": page,

        "extraction_method":
            "pymupdf4llm_marker_consolidated",

        "text": text,

        "character_count": len(text),

        "word_count": len(text.split()),

        "accepted_equations":
            accepted_equations,

        "uncertain_equations":
            uncertain_equations,

        "marker_equation_candidates":
            marker_equations,

        "excluded_picture_text":
            removed_picture_blocks,

        "quality_flags":
            sorted(set(quality_flags))
    }


# ==========================================
# 11. SAVE CONSOLIDATED JSONL
# ==========================================

def save_jsonl(records, path):

    with open(path, "w", encoding="utf-8") as file:

        for record in records:

            file.write(
                json.dumps(
                    record,
                    ensure_ascii=False
                ) + "\n"
            )


# ==========================================
# 12. SAVE READABLE MARKDOWN
# ==========================================

def save_markdown(records, path):

    with open(path, "w", encoding="utf-8") as file:

        for record in records:

            file.write(
                f"\n\n# {record['book']}\n\n"
            )

            file.write(
                f"## PDF Page {record['page']}\n\n"
            )

            file.write(record["text"])

            file.write("\n\n---\n")


# ==========================================
# 13. GENERATE QUALITY REPORT
# ==========================================

def generate_report(records):

    flag_counts = Counter()

    for record in records:

        flag_counts.update(
            record["quality_flags"]
        )

    report = {
        "test_mode": TEST_MODE,

        "total_books": len({
            r["filename"] for r in records
        }),

        "total_pages": len(records),

        "total_words": sum(
            r["word_count"]
            for r in records
        ),

        "total_characters": sum(
            r["character_count"]
            for r in records
        ),

        "accepted_equations": sum(
            len(r["accepted_equations"])
            for r in records
        ),

        "uncertain_equation_blocks": sum(
            len(r["uncertain_equations"])
            for r in records
        ),

        "marker_equation_candidates": sum(
            len(r["marker_equation_candidates"])
            for r in records
        ),

        "excluded_picture_blocks": sum(
            len(r["excluded_picture_text"])
            for r in records
        ),

        "quality_flags": dict(flag_counts),

        "pages_requiring_review": [
            {
                "book": r["book"],

                "filename": r["filename"],

                "page": r["page"],

                "flags": r["quality_flags"],

                "uncertain_equations":
                    r["uncertain_equations"],

                "excluded_picture_text":
                    r["excluded_picture_text"]
            }

            for r in records

            if r["quality_flags"]
        ]
    }

    return report


# ==========================================
# 14. MAIN FUNCTION
# ==========================================

def main():

    suffix = "_test" if TEST_MODE else ""

    all_records = []

    print("Electronics Book Assistant")
    print("Improved Extraction Consolidation")

    print(
        "Mode:",
        "TEST" if TEST_MODE else "FULL"
    )

    # --------------------------------------
    # Process both textbooks
    # --------------------------------------

    for book in BOOKS:

        print(f"\nProcessing: {book}")

        primary_path = (
            PYMUPDF_DIR /
            f"{book}{suffix}.jsonl"
        )

        secondary_path = (
            MARKER_DIR /
            f"{book}{suffix}.jsonl"
        )

        primary_pages = load_jsonl(
            primary_path
        )

        secondary_pages = load_jsonl(
            secondary_path
        )

        # Ensure both extractors contain
        # exactly the same page numbers.
        if set(primary_pages) != set(
            secondary_pages
        ):

            raise ValueError(
                f"Page mismatch: {book}"
            )

        for page in sorted(primary_pages):

            record = consolidate_page(
                primary_pages[page],
                secondary_pages[page]
            )

            all_records.append(record)

            print(
                f"Page {page}: "
                f"{record['word_count']} words | "
                f"{len(record['accepted_equations'])} "
                f"matched equations | "
                f"{len(record['uncertain_equations'])} "
                f"uncertain equation blocks | "
                f"{len(record['excluded_picture_text'])} "
                f"excluded picture blocks"
            )

    if not all_records:

        raise ValueError(
            "No consolidated pages generated"
        )

    # --------------------------------------
    # Save final dataset
    # --------------------------------------

    output_path = (
        OUTPUT_DIR / f"pages{suffix}.jsonl"
    )

    save_jsonl(
        all_records,
        output_path
    )

    # --------------------------------------
    # Save Markdown review
    # --------------------------------------

    markdown_path = (
        OUTPUT_DIR / f"pages{suffix}.md"
    )

    save_markdown(
        all_records,
        markdown_path
    )

    # --------------------------------------
    # Generate report
    # --------------------------------------

    report = generate_report(
        all_records
    )

    report_path = (
        REPORT_DIR /
        f"consolidation{suffix}_report.json"
    )

    with open(
        report_path,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            report,
            file,
            indent=4,
            ensure_ascii=False
        )

    # --------------------------------------
    # Display final results
    # --------------------------------------

    print("\n==============================")
    print("CONSOLIDATION COMPLETED")
    print("==============================")

    for key, value in report.items():

        if key != "pages_requiring_review":

            print(f"{key}: {value}")

    print("\nDataset:", output_path)

    print("Markdown:", markdown_path)

    print("Report:", report_path)


if __name__ == "__main__":
    main()
