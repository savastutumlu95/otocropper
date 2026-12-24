#!/usr/bin/env python3
"""Cut one PDF with the released Otocropper engine and return the result as data.

  calistir.py BOOK.pdf --cikti FOLDER [--baslik TITLE] [--sayfalar 5-12] [--app Otocropper.app] [--calisma-kalsin]

Every call works in a new, empty workspace (old caches once hid a real fault). Nothing is sent anywhere.
Writes FOLDER/sonuc.json, FOLDER/kesikler/*.jpg and FOLDER/sayfalar/*.jpg.
"""
import argparse, hashlib, json, os, plistlib, shutil, subprocess, sys, tempfile, time
from pathlib import Path

APP = Path(os.environ.get("OTOCROPPER_APP", "/Applications/Otocropper.app"))


def engine(app, *args):
    res = app / "Contents/Resources"
    env = {"HOME": os.environ["HOME"], "PATH": "/usr/bin:/bin", "TMPDIR": os.environ.get("TMPDIR", "/tmp"),
           "PYTHONHOME": str(res / "Runtime/python"), "PYTHONDONTWRITEBYTECODE": "1", "PYTHONNOUSERSITE": "1",
           "PYTHONUTF8": "1", "TESSERACT_CMD": str(app / "Contents/MacOS/tesseract"),
           "TESSDATA_PREFIX": str(res / "tessdata"), "OTO_ARACLAR": str(app / "Contents/MacOS")}
    return [str(app / "Contents/MacOS/otocropper-python"), "-u", "-s", str(res / "engine/native_engine.py"), *args], env


def version(app):
    with (app / "Contents/Info.plist").open("rb") as f:
        info = plistlib.load(f)
    return f"{info['CFBundleShortVersionString']} ({info['CFBundleVersion']})"


def page_range(text, count):
    first, _, last = text.partition("-")
    first, last = int(first), int(last or first)
    if not 1 <= first <= last <= count:
        sys.exit(f"--sayfalar {text}: the PDF has {count} pages")
    return list(range(first - 1, last))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("pdf", type=Path)
    p.add_argument("--cikti", type=Path, required=True)
    p.add_argument("--baslik")
    p.add_argument("--sayfalar", help="only these pages, for example 5-12")
    p.add_argument("--app", type=Path, default=APP)
    p.add_argument("--calisma-kalsin", action="store_true", help="keep the work folder (about 25 MB a page)")
    a = p.parse_args()
    pdf, out, app = a.pdf.resolve(), a.cikti.resolve(), a.app.resolve()
    if not pdf.is_file():
        sys.exit(f"no such file: {pdf}")
    if (out / "sonuc.json").exists():
        sys.exit(f"{out} already holds a result; choose a new folder")
    out.mkdir(parents=True, exist_ok=True)
    ws = Path(tempfile.mkdtemp(prefix="calisma-", dir=out))
    managed = ws / "data/raw_pdfs/input.pdf"
    managed.parent.mkdir(parents=True)
    offset = 0
    if a.sayfalar:
        code = ("import sys,pypdfium2 as p\ns=p.PdfDocument(sys.argv[1]);k=list(range(int(sys.argv[3]),int(sys.argv[4])+1))\n"
                "d=p.PdfDocument.new();d.import_pages(s,k);d.save(sys.argv[2])")
        cmd, env = engine(app)
        count = int(subprocess.run([cmd[0], "-s", "-c", "import sys,pypdfium2 as p;print(len(p.PdfDocument(sys.argv[1])))", str(pdf)],
                                   env=env, capture_output=True, text=True, check=True).stdout)
        pages = page_range(a.sayfalar, count)
        offset = pages[0]
        subprocess.run([cmd[0], "-s", "-c", code, str(pdf), str(managed), str(pages[0]), str(pages[-1])], env=env, check=True)
    else:
        shutil.copyfile(pdf, managed)
    cmd, env = engine(app, "run", "--workspace", str(ws), "--input", str(managed), "--title", a.baslik or pdf.stem, "--device", "auto")
    start = time.monotonic()
    last = {}
    with (out / "olaylar.txt").open("w", encoding="utf-8") as log:
        proc = subprocess.Popen(cmd, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding="utf-8")
        for line in proc.stdout:
            log.write(line)
            try:
                last = json.loads(line)
            except ValueError:
                continue
            if last.get("type") == "stage":
                print(last["message"], file=sys.stderr, flush=True)
        code = proc.wait()
    seconds = round(time.monotonic() - start, 1)
    if code or not (ws / "result.json").is_file():
        shutil.copyfile(ws / "engine.log", out / "engine.log") if (ws / "engine.log").is_file() else None
        sys.exit(f"the engine stopped (code {code}): {last.get('message', '')}")
    r = json.loads((ws / "result.json").read_text(encoding="utf-8"))
    (out / "kesikler").mkdir()
    (out / "sayfalar").mkdir()
    pages, questions = {}, []
    for i, q in enumerate(r["questions"], 1):
        page, w, h = q["page_no"], q["source_width"], q["source_height"]
        name = f"s{page + offset:03d}-{i:04d}-soru{q['number']}.jpg"
        shutil.copyfile(q["image_path"], out / "kesikler" / name)
        if page not in pages:
            pages[page] = {"sayfa": page + offset, "genislik": w, "yukseklik": h, "resim": f"sayfalar/s{page + offset:03d}.jpg"}
            shutil.copyfile(q["source_preview_path"], out / pages[page]["resim"])
        variants = []
        for v in q.get("variants", []):
            vname = name[:-4] + "-" + str(v.get("suffix", "ek")) + ".jpg"
            shutil.copyfile(v["image_path"], out / "kesikler" / vname)
            variants.append("kesikler/" + vname)
        x1, y1, x2, y2 = q["bbox"]
        questions.append({"sira": i, "no": q["number"], "no_okundu": bool(q["number_verified"]), "unite": q["unit"], "test": q["test"],
                          "sayfa": page + offset, "kutu": [x1, y1, x2, y2],
                          "kutu_oran": [round(x1 / w, 5), round(y1 / h, 5), round(x2 / w, 5), round(y2 / h, 5)],
                          "resim": "kesikler/" + name, "parcali_resimler": variants, "bak": bool(q["flags"]), "isaretler": q["flags"]})
    result = {"surum": "1", "motor": version(app),
              "dosya": pdf.name, "sha256": hashlib.sha256(pdf.read_bytes()).hexdigest(), "sayfa_sayisi": r["page_count"],
              "saniye": seconds, "soru_sayisi": len(questions), "bakilacak": sum(q["bak"] for q in questions),
              "birimler": [{"unite": u["name"], "testler": [{"test": t["name"], "sayfalar": [n + offset for n in t["pages"]], "soru": t["question_count"]}
                                                            for t in u["tests"]]} for u in r["units"]],
              "sayfalar": [pages[k] for k in sorted(pages)], "sorular": questions}
    (out / "sonuc.json").write_text(json.dumps(result, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    if not a.calisma_kalsin:
        shutil.rmtree(ws)
    print(json.dumps({"sonuc": str(out / "sonuc.json"), "soru": len(questions), "bakilacak": result["bakilacak"], "saniye": seconds}, ensure_ascii=False))


if __name__ == "__main__":
    main()
