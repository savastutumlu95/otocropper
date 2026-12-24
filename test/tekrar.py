# /// script
# requires-python = ">=3.10"
# dependencies = ["pypdfium2==5.13.0", "pillow==12.3.0", "numpy>=2", "truststore>=0.10"]
# ///
"""Repeat the public part of the test.

  uv run tekrar.py                                      downloads the booklets, checks them, builds the answer files again
                                                        and counts the results stored in sonuc/ (a few minutes, any computer)
  uv run tekrar.py --surum yeni4                        the same for the new version (v105, yeni1, yeni3, yeni4)
  uv run tekrar.py --surum yeni4 --kume b               the six booklets of the second set (v105, yeni3, yeni4)
  uv run tekrar.py --uygulama /Applications/Otocropper.app   also cuts every booklet again with the app (a Mac, about an hour)

Without uv: pip install pypdfium2==5.13.0 pillow numpy truststore, then python tekrar.py.
Everything lands in the folder tekrar/. The booklets belong to their issuers: they are fetched from the issuers' own
addresses, used here for counting, and must not be passed on.
"""
import argparse, hashlib, json, ssl, subprocess, sys, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import truststore

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import dogru_yap, puanla  # noqa: E402


def fetch(item, folder):
    # One issuer's server leaves out an intermediate certificate; the operating system can fetch it. Checking stays on.
    context = truststore.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
    path = folder / f"{item['anahtar']}.pdf"
    if not path.is_file():
        req = urllib.request.Request(item["adres"], headers={"User-Agent": "Mozilla/5.0 (compatible; otocropper-test)"})
        with urllib.request.urlopen(req, timeout=180, context=context) as r:
            path.write_bytes(r.read())
    got = hashlib.sha256(path.read_bytes()).hexdigest()
    return item["anahtar"], got == item["sha256"], got


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--uygulama", type=Path, help="Otocropper.app; cuts the booklets again")
    p.add_argument("--surum", default="v105", help="stored results to count (folder in sonuc/)")
    p.add_argument("--kume", default="a", choices=["a", "b"], help="first or second set of booklets")
    p.add_argument("--klasor", type=Path, default=HERE / "tekrar")
    a = p.parse_args()
    ek = "-b" if a.kume == "b" else ""
    work = a.klasor.resolve() / a.kume
    pdfs, truth, runs = work / "kaynak", work / "dogru", work / "kosu"
    pdfs.mkdir(parents=True, exist_ok=True)
    truth.mkdir(exist_ok=True)
    items = json.loads((HERE / f"kaynaklar{ek}.json").read_text(encoding="utf-8"))
    with ThreadPoolExecutor(3) as pool:
        states = list(pool.map(lambda i: fetch(i, pdfs), items))
    bad = [k for k, ok, _ in states if not ok]
    print(f"booklets: {len(states)} fetched, {len(states) - len(bad)} with the same fingerprint", *(f"\n  changed at the source: {k}" for k in bad))
    if bad:
        sys.exit("A booklet is not the one we tested. Results would not be comparable.")
    specs = json.loads((HERE / f"bolumler{ek}.json").read_text(encoding="utf-8"))
    wrong = 0
    for key, spec in specs.items():
        data, problems = dogru_yap.build(key, spec, pdfs)
        text = json.dumps(data, ensure_ascii=False, indent=0) + "\n"
        (truth / f"{key}.json").write_text(text, encoding="utf-8")
        same = json.loads(text) == json.loads((HERE / f"dogru{ek}" / f"{key}.json").read_text(encoding="utf-8"))
        wrong += not same or bool(problems)
    print(f"answer files: {len(specs)} built again from the booklets, {len(specs) - wrong} identical to ours")
    source = HERE / "sonuc" / a.surum
    if a.uygulama:
        for item in items:
            key = item["anahtar"]
            if not (runs / key / "sonuc.json").is_file():
                print("cutting", key, flush=True)
                subprocess.run([sys.executable, str(HERE / "calistir.py"), str(pdfs / f"{key}.pdf"), "--cikti", str(runs / key),
                                "--baslik", key, "--app", str(a.uygulama)], check=True, stderr=subprocess.DEVNULL)
        source = runs
    table = puanla.report(source, truth, work / "puan.json", books=puanla.BOOKS_B if ek else None)
    (work / "TABLO.md").write_text(table, encoding="utf-8")
    print("\n" + table)
    ours = HERE / "sonuc" / f"TABLO-{a.surum}{ek}.md"
    if ours.is_file():
        strip = lambda t: ["|".join(line.split("|")[:-2]) if line.startswith("|") else line for line in t.splitlines()]
        print("same table as ours (minutes left aside):", "YES" if strip(table) == strip(ours.read_text(encoding="utf-8")) else "NO, compare with " + str(ours))
    if wrong:
        sys.exit("An answer file differs from ours.")


if __name__ == "__main__":
    main()
