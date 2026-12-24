#!/usr/bin/env python3
"""Build the answer files: where every printed question number stands, from the PDF's own text layer.

Needs pypdfium2. The expected runs of numbers per section come from the printed answer key and are written in
bolumler.json. The program walks through the pages in reading order and takes the next expected number each time.
Numbers that exist only as a picture are listed there under «elle» (page, x, y as shares of the page), added by eye.
Nothing in here looks at the output of Otocropper.
"""
import json, re, sys
from pathlib import Path
import pypdfium2 as pdfium

HERE = Path(__file__).resolve().parent
TOKEN = re.compile(r"(?<![\w.,)])(\d{1,3})\s?([.)\-])(?![\da-zçğıöşü])")


WORD = {"SORU": re.compile(r"SORU\s?(\d{1,3})()(?!\d)")}


def labels(page, pattern=TOKEN):
    """Every 'N.' or 'N)' that starts a line, with its place on the page as shares of width and height."""
    x0, y0, x1, y1 = page.get_cropbox() if page.get_cropbox() else page.get_mediabox()
    w, h = x1 - x0, y1 - y0
    tp = page.get_textpage()
    n = tp.count_chars()
    text = "".join(chr(c) if (c := pdfium.raw.FPDFText_GetUnicode(tp, i)) < 0x110000 else "?" for i in range(n))
    found = []
    for m in pattern.finditer(text):
        before = text[:m.start()].rstrip(" \t\x00")
        i, j = m.start(1), m.end(1) - 1
        a, b = tp.get_charbox(i), tp.get_charbox(j)
        cx, cy = (a[0] + b[2]) / 2, (a[1] + a[3]) / 2
        fx, fy = (cx - x0) / w, 1 - (cy - y0) / h
        if not (0 <= fx <= 1 and 0 <= fy <= 1):
            continue
        found.append({"n": int(m[1]), "x": round(fx, 4), "y": round(fy, 4), "h": round((a[3] - a[1]) / h, 4),
                      "start": (not before) or before[-1] in "\r\n", "mark": m[2]})
    return found


def ordered(items, columns):
    if columns == 2:
        return sorted(items, key=lambda t: (t["x"] > 0.5, t["y"]))
    return sorted(items, key=lambda t: t["y"])


def build(key, spec, folder=HERE / "tekrar" / "kaynak"):
    doc = pdfium.PdfDocument(folder / spec["dosya"])
    sections = spec["bolumler"]
    out, problems = [], []
    for sec in sections:
        lo, hi = sec["sayfa"]
        want = sec.get("ilk", 1)
        last = want + sec["soru"] - 1
        for pno in range(lo, hi + 1):
            page = doc[pno - 1]
            cols = sec.get("sutun", spec.get("sutun", 1))
            lanes = sec.get("x") or spec["x"]
            hand = [dict(n=n, x=x, y=y, h=0.01, start=True, elle=True) for p, n, x, y in spec.get("elle", []) if p == pno]
            cand = [t for t in labels(page, WORD.get(spec.get("desen"), TOKEN)) if any(a <= t["x"] <= b for a, b in lanes) and (sec.get("ilk_ust") if pno == lo and sec.get("ilk_ust") else spec.get("ust", 0.04)) <= t["y"] <= spec.get("alt", 0.97)] + hand
            cand = ordered(cand, cols)
            for t in cand:
                if t["n"] == want and want <= last:
                    row = {"bolum": sec["ad"], "no": want, "sayfa": pno, "x": t["x"], "y": round(t["y"] + spec.get("kaydir", 0), 4)}
                    if f"{pno}:{want}" in spec.get("basili", {}):
                        row["basili"] = spec["basili"][f"{pno}:{want}"]
                    if t.get("elle"):
                        row["elle"] = True
                    out.append(row)
                    want += 1
        if want != last + 1:
            problems.append(f"{sec['ad']}: stopped at {want} of {last}")
    return {"kitap": key, "sayfa_sayisi": len(doc), "soru": len(out), "sorular": out}, problems


def main():
    specs = json.loads((HERE / "bolumler.json").read_text(encoding="utf-8"))
    keys = sys.argv[1:] or list(specs)
    for key in keys:
        data, problems = build(key, specs[key])
        expected = sum(s["soru"] for s in specs[key]["bolumler"])
        (HERE / "dogru").mkdir(exist_ok=True)
        (HERE / "dogru" / f"{key}.json").write_text(json.dumps(data, ensure_ascii=False, indent=0) + "\n", encoding="utf-8")
        print(f"{key}: {data['soru']} of {expected} expected", "" if not problems else problems[:12])


if __name__ == "__main__":
    main()
