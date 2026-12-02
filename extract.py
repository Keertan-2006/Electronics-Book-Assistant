import pymupdf
import json
from pathlib import Path

DATA_DIR = Path("data")

BOOKS = {
    "Fiore_DC_Electrical_Circuit_Analysis.pdf":
        "DC Electrical Circuit Analysis - James M. Fiore",

    "Fiore_Semiconductor_Devices.pdf":
        "Semiconductor Devices - James M. Fiore"
}

pages = []
total_pdf_pages = 0
total_skipped = 0

# Validate all files before extraction
for filename in BOOKS:
    if not (DATA_DIR / filename).is_file():
        raise FileNotFoundError(
            f"Missing PDF: {filename}"
        )

for filename, book_name in BOOKS.items():

    pdf_path = DATA_DIR / filename

    print(f"\nExtracting: {book_name}")

    extracted = 0
    skipped = 0

    with pymupdf.open(pdf_path) as doc:

        total_pdf_pages += len(doc)

        for i, page in enumerate(doc):

            text = page.get_text(sort=True).strip()

            if not text:
                skipped += 1
                continue

            page_data = {
                "book": book_name,
                "filename": filename,
                "page": i + 1,
                "text": text
            }

            pages.append(page_data)
            extracted += 1

        print("Total PDF pages:", len(doc))
        print("Extracted pages:", extracted)
        print("Skipped pages:", skipped)

        total_skipped += skipped

if not pages:
    raise ValueError("No text extracted from PDFs")

with open(
    DATA_DIR / "pages.json",
    "w",
    encoding="utf-8"
) as file:

    json.dump(
        pages,
        file,
        indent=4,
        ensure_ascii=False
    )

print("\nExtraction completed!")
print("Total books:", len(BOOKS))
print("Total PDF pages:", total_pdf_pages)
print("Extracted pages:", len(pages))
print("Skipped pages:", total_skipped)