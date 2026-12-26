"""Regenerate the comparison images from both PDFs, using PyMuPDF."""
from pathlib import Path
import pymupdf as fitz

root = Path(__file__).resolve().parents[1]
for name, label, count, space in [
    ('Quantum-Mechanic-Non-Relativistic-Theory.pdf', 'old', 694, fitz.csGRAY),
    ('main.pdf', 'new', 565, fitz.csRGB),
]:
    with fitz.open(root/name) as document:
        if len(document) != count:
            raise ValueError(f'{name} must contain {count} pages for this concordance.')
        folder = root/'proof'/label
        folder.mkdir(parents=True, exist_ok=True)
        for i, page in enumerate(document, 1):
            zoom = 1400/page.rect.height
            pix = page.get_pixmap(matrix=fitz.Matrix(zoom, zoom), colorspace=space)
            pix.save(folder/f'{i:03}.png')
        print(f'{count} pages rendered into {folder}')
