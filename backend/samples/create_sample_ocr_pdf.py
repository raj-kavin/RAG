"""Create a sample PDF that contains ONLY a raster image of text (no text layer, no selectable text).
Run from backend/: python samples/create_sample_ocr_pdf.py
Output: samples/sample_document_image_of_text.pdf
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

# Output path (next to this script)
SAMPLES_DIR = Path(__file__).resolve().parent
OUTPUT_PNG = SAMPLES_DIR / "sample_document_image_of_text.png"
OUTPUT_PDF = SAMPLES_DIR / "sample_document_image_of_text.pdf"

# Page size (A4-like at 150 DPI for readable text)
WIDTH, HEIGHT = 1240, 1754
BG_COLOR = (255, 255, 255)
TEXT_COLOR = (0, 0, 0)

# Sample text — will be drawn as pixels only (no PDF text layer)
SAMPLE_TEXT = """
Sample Document (Image of Text)
================================

This PDF contains only a raster image. There is no text layer.
It simulates a scanned document or screenshot. Your OCR pipeline
should extract this content using Tesseract when processing this file.

Use this file to test:
- Document upload and ingestion
- OCR for image-of-text pages
- Chunking and embedding
- RAG retrieval and chat
""".strip()


def main():
    img = Image.new("RGB", (WIDTH, HEIGHT), BG_COLOR)
    draw = ImageDraw.Draw(img)

    try:
        font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 36)
    except OSError:
        try:
            font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 36)
        except OSError:
            font = ImageFont.load_default()

    margin = 80
    y = margin
    line_height = 48
    for line in SAMPLE_TEXT.split("\n"):
        draw.text((margin, y), line, fill=TEXT_COLOR, font=font)
        y += line_height

    # Save as PNG first (pure raster — no text layer possible)
    img.save(OUTPUT_PNG, "PNG")

    # PDF from PNG only: PDF will contain just the image, no selectable text
    img_from_png = Image.open(OUTPUT_PNG).convert("RGB")
    img_from_png.save(OUTPUT_PDF, "PDF", resolution=150)

    # Remove temp PNG (optional; keep if you want to inspect the image)
    OUTPUT_PNG.unlink(missing_ok=True)

    print(f"Created: {OUTPUT_PDF}")
    print("Upload this file to your assistant to test OCR (image-of-text) ingestion.")


if __name__ == "__main__":
    main()
