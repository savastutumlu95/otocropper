#!/usr/bin/env python3
"""Turn a clean PDF into a scanned-looking copy, the same way every time.

  tarama_yap.py clean.pdf scan.pdf          makes the copy
  tarama_yap.py --dogru clean.pdf in.json out.json   moves the marks of the answer file to their new places

Each page: drawn at 300 dots per inch on a Letter-sized sheet (the size of the school's real scans), turned by up to
0.7 degrees, shifted by up to 8 pixels, slightly blurred, paper a little yellow and darker towards one edge, fine grain,
saved as a JPEG of quality 72. No text layer is left. The random numbers depend only on the file name and the page.
Needs pypdfium2, Pillow and NumPy.
"""
import hashlib, io, json, math, sys
from pathlib import Path
import numpy as np
import pypdfium2 as pdfium
from PIL import Image, ImageFilter

W, H, DPI = 2550, 3300, 300


def seed_of(src, i):
    return int.from_bytes(hashlib.sha256(f"{src.stem}:{i + 1}".encode()).digest()[:8], "big")


def moved(x, y, page, seed):
    """Where a point of the clean page (shares) lies on the scanned sheet (shares)."""
    r = np.random.default_rng(seed)
    w, h = page.get_size()
    s = min(W / w, H / h)
    angle, dx, dy = r.uniform(-0.7, 0.7), int(r.integers(-8, 9)), int(r.integers(-8, 9))
    px, py = (W - w * s) / 2 + x * w * s, (H - h * s) / 2 + y * h * s
    a, cx, cy = math.radians(angle), W / 2, H / 2          # Pillow turns against the clock, y points down
    return ((px - cx) * math.cos(a) + (py - cy) * math.sin(a) + cx + dx) / W, (-(px - cx) * math.sin(a) + (py - cy) * math.cos(a) + cy + dy) / H


def scan(page, seed):
    r = np.random.default_rng(seed)
    w, h = page.get_size()
    s = min(W / w, H / h)
    im = page.render(scale=s).to_pil().convert("RGB")
    sheet = Image.new("RGB", (W, H), "white")
    sheet.paste(im, ((W - im.width) // 2, (H - im.height) // 2))
    angle, dx, dy = r.uniform(-0.7, 0.7), int(r.integers(-8, 9)), int(r.integers(-8, 9))
    sheet = sheet.rotate(angle, Image.Resampling.BICUBIC, translate=(dx, dy), fillcolor="white").filter(ImageFilter.GaussianBlur(0.9))
    a = np.asarray(sheet, dtype=np.float32)
    shade = 1 - r.uniform(0.02, 0.07) * np.linspace(0, 1, W, dtype=np.float32) ** 4
    a = a * np.array([0.985, 0.975, 0.945], dtype=np.float32) * (shade if r.random() < 0.5 else shade[::-1])[None, :, None]
    a += r.normal(0, 3.0, (H, W, 1)).astype(np.float32)
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def main():
    if sys.argv[1] == "--dogru":
        src, data = Path(sys.argv[2]), json.loads(Path(sys.argv[3]).read_text(encoding="utf-8"))
        doc = pdfium.PdfDocument(src)
        for q in data["sorular"]:
            x, y = moved(q["x"], q["y"], doc[q["sayfa"] - 1], seed_of(src, q["sayfa"] - 1))
            q["x"], q["y"] = round(float(x), 4), round(float(y), 4)
        Path(sys.argv[4]).write_text(json.dumps(data, ensure_ascii=False, indent=0) + "\n", encoding="utf-8")
        return
    src, dst = Path(sys.argv[1]), Path(sys.argv[2])
    doc, out = pdfium.PdfDocument(src), pdfium.PdfDocument.new()
    for i in range(len(doc)):
        im = scan(doc[i], seed_of(src, i))
        buf = io.BytesIO()
        im.save(buf, "JPEG", quality=72)
        buf.seek(0)
        obj = pdfium.PdfImage.new(out)
        obj.load_jpeg(buf, inline=True)
        pw, ph = W * 72 / DPI, H * 72 / DPI
        obj.set_matrix(pdfium.PdfMatrix().scale(pw, ph))
        page = out.new_page(pw, ph)
        page.insert_obj(obj)
        page.gen_content()
    out.save(dst)


if __name__ == "__main__":
    main()
