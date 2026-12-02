import json
import re
import time
from pathlib import Path
from collections import Counter

from transformers import AutoTokenizer


# ==========================================
# CONFIGURATION
# ==========================================

DATA_DIR = Path("data")

INPUT_FILE = (
    DATA_DIR / "processed" / "pages_enriched.jsonl"
)

OUTPUT_FILE = DATA_DIR / "chunks_v2.json"

REPORT_FILE = (
    DATA_DIR / "reports" / "chunking_v2_report.json"
)

MODEL_NAME = "BAAI/bge-small-en-v1.5"

TARGET_SIZE = 350
MAX_SIZE = 450
OVERLAP = 50
MODEL_LIMIT = 512


# ==========================================
# TOKENIZER
# ==========================================

tokenizer = AutoTokenizer.from_pretrained(
    MODEL_NAME,
    use_fast=True
)


def token_count(text):

    return len(
        tokenizer.encode(
            text,
            add_special_tokens=False
        )
    )


# ==========================================
# LOAD PAGES
# ==========================================

def load_pages():

    if not INPUT_FILE.exists():

        raise FileNotFoundError(
            f"Missing input: {INPUT_FILE}"
        )

    with open(
        INPUT_FILE,
        "r",
        encoding="utf-8"
    ) as file:

        return [
            json.loads(line)
            for line in file
            if line.strip()
        ]


# ==========================================
# METADATA PREFIX
# ==========================================

def build_prefix(page):

    fields = [
        ("Book", page.get("book")),
        ("Chapter", page.get("chapter_title")),
        ("Section", page.get("section")),
        ("Subsection", page.get("subsection"))
    ]

    # Avoid applying a single section heading
    # to an entire page containing transitions.

    if page.get("section_transition"):

        fields = fields[:2]

    prefix = "\n".join(
        f"{name}: {value}"
        for name, value in fields
        if value
    )

    return prefix


def embedding_text(prefix, text):

    return f"{prefix}\n\n{text}".strip()


# ==========================================
# STRUCTURE-AWARE BLOCK EXTRACTION
# ==========================================

def split_blocks(text):

    blocks = []
    current = []

    mode = None

    def flush():

        if current:

            block = "\n".join(current).strip()

            if block:
                blocks.append(block)

            current.clear()

    for line in text.splitlines():

        stripped = line.strip()

        if mode:

            current.append(line)

            if stripped == mode:

                flush()
                mode = None

            continue

        # Display equations and code blocks.

        if stripped in ("$$", "```"):

            flush()
            current.append(line)
            mode = stripped

        # Single-line display equations.

        elif (
            stripped.startswith("$$")
            and stripped.endswith("$$")
            and len(stripped) > 4
        ):

            flush()
            blocks.append(stripped)

        # Markdown headings.

        elif re.match(
            r"^#{1,6}\s+",
            stripped
        ):

            flush()
            current.append(line)

        # Keep consecutive table rows together.

        elif stripped.startswith("|"):

            if (
                current
                and not current[-1].strip().startswith("|")
            ):

                flush()

            current.append(line)

        elif not stripped:

            flush()

        else:

            if (
                current
                and current[-1].strip().startswith("|")
            ):

                flush()

            current.append(line)

    flush()

    return blocks


# ==========================================
# TOKEN-BASED FALLBACK
# ==========================================

def split_by_tokens(text, limit):

    encoded = tokenizer(
        text,
        add_special_tokens=False,
        return_offsets_mapping=True,
        truncation=False
    )

    offsets = encoded["offset_mapping"]

    if not offsets:
        return []

    pieces = []

    start = 0

    while start < len(offsets):

        end = min(
            start + limit,
            len(offsets)
        )

        char_start = offsets[start][0]
        char_end = offsets[end - 1][1]

        piece = text[
            char_start:char_end
        ].strip()

        if piece:
            pieces.append(piece)

        if end == len(offsets):
            break

        start = end

    return pieces


# ==========================================
# SPLIT OVERSIZED PARAGRAPHS
# ==========================================

def split_large_block(block, limit):

    if token_count(block) <= limit:

        return [block]

    # Oversized tables: split by rows.

    if block.startswith("|"):

        units = block.splitlines()

    else:

        # Prefer sentence boundaries.

        units = re.split(
            r"(?<=[.!?])\s+",
            block
        )

    pieces = []
    current = ""

    for unit in units:

        if token_count(unit) > limit:

            if current:

                pieces.append(current)
                current = ""

            pieces.extend(
                split_by_tokens(unit, limit)
            )

            continue

        separator = (
            "\n"
            if block.startswith("|")
            else " "
        )

        candidate = (
            current + separator + unit
        ).strip()

        if token_count(candidate) <= limit:

            current = candidate

        else:

            if current:
                pieces.append(current)

            current = unit

    if current:

        pieces.append(current)

    return pieces


# ==========================================
# PARAGRAPH OVERLAP
# ==========================================

def get_overlap(blocks):

    selected = []

    for block in reversed(blocks):

        candidate = [
            block
        ] + selected

        text = "\n\n".join(candidate)

        if token_count(text) > OVERLAP:

            break

        selected = candidate

    return selected


# ==========================================
# CREATE PAGE CHUNKS
# ==========================================

def chunk_page(page):

    text = page.get("text", "").strip()

    if not text:

        return []

    prefix = build_prefix(page)

    prefix_tokens = token_count(prefix)

    # Reserve additional space for separators
    # and model special tokens.

    limit = min(
        MAX_SIZE,
        MODEL_LIMIT - prefix_tokens - 8
    )

    if limit < 100:

        raise ValueError(
            "Metadata prefix is too large."
        )

    target = min(TARGET_SIZE, limit)

    blocks = split_blocks(text)

    prepared = []

    for block in blocks:

        prepared.extend(
            split_large_block(block, limit)
        )

    chunks = []
    current = []

    def fits(candidate):

        body = "\n\n".join(candidate)

        full_text = embedding_text(
            prefix,
            body
        )

        return (
            token_count(body) <= limit
            and len(
                tokenizer.encode(
                    full_text,
                    add_special_tokens=True
                )
            ) <= MODEL_LIMIT
        )

    for block in prepared:

        candidate = current + [block]

        if (
            current
            and (
                token_count(
                    "\n\n".join(candidate)
                ) > target
                or not fits(candidate)
            )
        ):

            chunks.append(
                "\n\n".join(current)
            )

            current = get_overlap(current)

            while (
                current
                and not fits(current + [block])
            ):

                current.pop(0)

        current.append(block)

        if not fits(current):

            raise ValueError(
                f"Oversized chunk on page "
                f"{page['page']}"
            )

    if current:

        chunks.append(
            "\n\n".join(current)
        )

    records = []

    for number, chunk in enumerate(
        chunks,
        start=1
    ):

        full_text = embedding_text(
            prefix,
            chunk
        )

        records.append({

            "book": page["book"],

            "filename": page["filename"],

            "page": page["page"],

            "chapter_number": page.get(
                "chapter_number"
            ),

            "chapter_title": page.get(
                "chapter_title"
            ),

            "section_number": page.get(
                "section_number"
            ),

            "section": page.get("section"),

            "subsection": page.get(
                "subsection"
            ),

            "chunk_number": number,

            "text": chunk,

            "embedding_text": full_text,

            "token_count": token_count(chunk),

            "embedding_token_count": len(
                tokenizer.encode(
                    full_text,
                    add_special_tokens=True
                )
            ),

            "quality_flags": page.get(
                "quality_flags",
                []
            )

        })

    return records


# ==========================================
# MAIN
# ==========================================

def main():

    start = time.perf_counter()

    pages = load_pages()

    all_chunks = []
    skipped_pages = 0

    for page in pages:

        records = chunk_page(page)

        if not records:

            skipped_pages += 1

        for record in records:

            record["id"] = len(all_chunks)

            all_chunks.append(record)

    if not all_chunks:

        raise ValueError(
            "No chunks generated."
        )

    counts = [
        chunk["token_count"]
        for chunk in all_chunks
    ]

    embedding_counts = [
        chunk["embedding_token_count"]
        for chunk in all_chunks
    ]

    report = {

        "total_pages": len(pages),

        "total_chunks": len(all_chunks),

        "skipped_pages": skipped_pages,

        "average_chunk_tokens": round(
            sum(counts) / len(counts),
            2
        ),

        "maximum_chunk_tokens": max(counts),

        "minimum_chunk_tokens": min(counts),

        "maximum_embedding_tokens": max(
            embedding_counts
        ),

        "chunks_by_book": dict(
            Counter(
                chunk["book"]
                for chunk in all_chunks
            )
        ),

        "execution_time": round(
            time.perf_counter() - start,
            2
        )

    }

    OUTPUT_FILE.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    REPORT_FILE.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with open(
        OUTPUT_FILE,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            all_chunks,
            file,
            ensure_ascii=False,
            indent=2
        )

    with open(
        REPORT_FILE,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            report,
            file,
            ensure_ascii=False,
            indent=2
        )

    print("\nCHUNKING COMPLETE\n")

    print(
        json.dumps(
            report,
            indent=2,
            ensure_ascii=False
        )
    )

    print(f"\nSaved: {OUTPUT_FILE}")


if __name__ == "__main__":

    main()