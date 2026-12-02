import pymupdf
import json

pdf_path = "data/Electronics_Reference_Pack.pdf"

doc = pymupdf.open(pdf_path)

pages = []

for i, page in enumerate(doc):

    text = page.get_text()

    page_data = {
        "book": "Electronics Reference Pack",
        "page": i + 1,
        "text": text
    }

    pages.append(page_data)

doc.close()

with open("data/pages.json", "w", encoding="utf-8") as file:
    json.dump(pages, file, indent=4, ensure_ascii=False)

print("Extraction completed!")
print("Total pages extracted:", len(pages))