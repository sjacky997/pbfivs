"""Produce a tampered copy of the Acrobat-signed contract for Figure 3.

The original revision is preserved byte-for-byte (incremental save), so Acrobat
reports "document has been modified after signing" instead of "signature
corrupted", which is the behaviour we want to demonstrate.
"""
import os

import pymupdf

BASE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(BASE, "contract_0_signed.pdf")
DST = os.path.join(BASE, "contract_0_signed_tampered.pdf")

doc = pymupdf.open(SRC)
page = doc[0]

size = None
for block in page.get_text("dict")["blocks"]:
    for line in block.get("lines", []):
        for span in line["spans"]:
            if span["text"].strip() == "5%":
                size = span["size"]
                print("span:", span["text"], "size:", size, "font:", span["font"])

hits = page.search_for("5%")
print("hits:", hits)
if not hits:
    raise SystemExit("5% not found - aborting")

rect = hits[0]
size = size or rect.height * 0.85

# Remove the original glyphs, then draw the inflated figure in their place.
page.add_redact_annot(
    pymupdf.Rect(rect.x0 - 1, rect.y0 - 1, rect.x1 + 26, rect.y1 + 1),
    fill=(1, 1, 1),
)
page.apply_redactions()
page.insert_text(
    (rect.x0, rect.y1 - size * 0.22),
    "25%",
    fontsize=size,
    fontname="tiro",
    color=(0, 0, 0),
)

try:
    doc.save(DST, incremental=True, encryption=pymupdf.PDF_ENCRYPT_KEEP)
    print("saved (incremental):", DST)
except Exception as exc:  # fall back to a full rewrite
    print("incremental failed:", exc)
    doc.save(DST)
    print("saved (full rewrite):", DST)

check = pymupdf.open(DST)
print("---- text after tamper ----")
print(check[0].get_text())
print("size bytes:", os.path.getsize(DST))
