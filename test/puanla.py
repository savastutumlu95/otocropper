#!/usr/bin/env python3
"""Compare what the app cut with what is printed. Standard library only.

  puanla.py RUN_FOLDER [--dogru dogru] [--json out.json] [--ek _tarama]

RUN_FOLDER/<key>/sonuc.json comes from calistir.py (or RUN_FOLDER/<key>.json, the short form in sonuc/). The rules are in KURALLAR.md.
"""
import argparse, json, math, random, statistics
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
BOOKS = [  # row, files that belong to it
    ("LGS 2026, numerical part", "ODSGM", ["lgs2026_sayisal"]),
    ("LGS 2026, verbal part", "ODSGM", ["lgs2026_sozel"]),
    ("Scholarship exam 2025, grade 8", "ODSGM", ["iokbs2025_8"]),
    ("3 Adım TYT Matematik", "OGM", ["ogm_3adim_matematik"]),
    ("YKS Kampı TYT", "OGM", ["ogm_yks_kampi"]),
    ("Science Olympiad 2025, maths", "TUBITAK", ["tubitak2025_ortaokul_mat"]),
    ("KGS-1 2026, session 1", "KKTC MEB", ["kktc_kgs1_2026"]),
    ("KGS-2 2026, session 2", "KKTC MEB", ["kktc_kgs2_2026"]),
    ("LGS trial 2020, numerical part", "Bartın ODM", ["bartin_odm_2020"]),
    ("Konu Tarama Testleri 2020 (3 tests)", "Tekirdağ ODM", ["tekirdag_fen1", "tekirdag_mat2", "tekirdag_tr4"]),
    ("Grade 8 practice questions 2020", "Şanlıurfa ODM", ["sanliurfa_odm_2020"]),
    ("YTÜYÖS 2019", "Yıldız Technical University", ["ytu_yos_2019"]),
]
BOOKS_B = [  # second closed set, chosen on 24 December for the fourth version
    ("LGS 2024, verbal part (seal)", "ODSGM", ["lgs2024_sozel"]),
    ("Scholarship exam 2024, grades 9 to 11 (seal)", "ODSGM", ["iokbs2024_9"]),
    ("Grade 8 practice questions 2020 (seal)", "Kayseri ODM", ["kayseri"]),
    ("Upper-school placement 2026, session 1", "KKTC MEB", ["kktc_yer1"]),
    ("YTÜYÖS 2017", "Yıldız Technical University", ["ytu2017"]),
    ("Science Olympiad 2025, computing, with solutions", "TUBITAK", ["tub33"]),
]
TOL = 0.015


def wilson(k, n, z=1.959964):
    if not n:
        return (0.0, 0.0)
    p, d = k / n, 1 + z * z / n
    c, r = p + z * z / (2 * n), z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return max(0.0, (c - r) / d), min(1.0, (c + r) / d)


def score(run, truth):
    """One file. Returns the counts and one row per printed question and per frame."""
    frames = {}
    sizes = {p["sayfa"]: p["genislik"] / p["yukseklik"] for p in run["sayfalar"]}
    for q in run["sorular"]:
        frames.setdefault(q["sayfa"], []).append(q)
    labels = {}
    for t in truth["sorular"]:
        labels.setdefault(t["sayfa"], []).append(t)
    rows, owner, false = [], {}, []
    for page, items in frames.items():
        ty = TOL * sizes.get(page, 0.75)
        for f in items:
            x1, y1, x2, y2 = f["kutu_oran"]
            inside = [t for t in labels.get(page, []) if x1 - TOL <= t["x"] <= x2 + TOL and y1 - ty <= t["y"] <= y2 + ty]
            f["_inside"] = sorted(inside, key=lambda t: (t["x"] > (x1 + x2) / 2 and x2 - x1 > 0.6 and t["x"] - x1 > 0.3, t["y"], t["x"]))
            f["_area"] = (x2 - x1) * (y2 - y1)
        for f in sorted(items, key=lambda f: -f["_area"]):
            key = None
            if f["_inside"]:
                t = f["_inside"][0]
                key = (t["bolum"], t["no"])
            if key is None:
                false.append({"sayfa": page, "sira": f["sira"], "neden": "no printed number inside"})
            elif key in owner:
                false.append({"sayfa": page, "sira": f["sira"], "neden": "second frame on question %s" % key[1]})
            else:
                owner[key] = f
    groups = {k: (f["unite"], f["test"]) for k, f in owner.items()}
    home = {}
    for sec in {t["bolum"] for t in truth["sorular"]}:
        c = Counter(g for k, g in groups.items() if k[0] == sec)
        if c:
            best = c.most_common(1)[0][0]
            whole = Counter(k[0] for k, g in groups.items() if g == best)
            if whole[sec] * 2 > sum(whole.values()):
                home[sec] = best
    for t in truth["sorular"]:
        key = (t["bolum"], t["no"])
        row = {"bolum": t["bolum"], "no": t["no"], "sayfa": t["sayfa"]}
        if key in owner:
            f = owner[key]
            row.update(durum="bulundu", sira=f["sira"], uygulama_no=f["no"], bak=f["bak"], no_dogru=f["no"] in (t["no"], t.get("basili")),
                       test_dogru=home.get(t["bolum"]) == groups[key])
        else:
            x = [f for f in frames.get(t["sayfa"], []) if t in f["_inside"]]
            row.update(durum="birlesik" if x else "yok")
        rows.append(row)
    c = Counter(r["durum"] for r in rows)
    found = [r for r in rows if r["durum"] == "bulundu"]
    return {"sayfa": run["sayfa_sayisi"], "soru": len(rows), "bulundu": c["bulundu"], "birlesik": c["birlesik"], "yok": c["yok"],
            "yanlis_kutu": len(false), "yanlis_no": sum(not r["no_dogru"] for r in found),
            "yanlis_no_uyarisiz": sum(not r["no_dogru"] and not r["bak"] for r in found),
            "dogru_test": sum(r["test_dogru"] for r in found), "bak": sum(r["bak"] for r in found), "kutu": len(run["sorular"]),
            "saniye": run["saniye"]}, rows, false


def report(run, truth, json_path=None, ek="", books=None):
    """The table as text; the details go to json_path."""
    out = []
    table, detail = [], {}
    for name, issuer, keys in books or BOOKS:
        parts = []
        for key in keys:
            path = run / (key + ek) / "sonuc.json"
            path = path if path.is_file() else run / f"{key}{ek}.json"
            if path.is_file():
                s, rows, false = score(json.loads(path.read_text(encoding="utf-8")), json.loads((truth / f"{key}{ek}.json").read_text(encoding="utf-8")))
                parts.append(s)
                detail[key + ek] = {"ozet": s, "sorular": rows, "yanlis_kutular": false}
        if len(parts) == len(keys):
            table.append({"ad": name, "yayin": issuer, **{k: sum(x[k] for x in parts) for k in parts[0]}})
    if not table:
        raise SystemExit("no results found")
    out.append("| Booklet | Issuer | Pages | Questions | Found | Missed (merged) | False | Wrong number (unmarked) | Right test | Minutes |")
    out.append("|---|---|--:|--:|--:|--:|--:|--:|--:|--:|")
    def line(r):
        return (f"| {r['ad']} | {r['yayin']} | {r['sayfa']} | {r['soru']} | {r['bulundu']} ({100 * r['bulundu'] / r['soru']:.1f} %) | {r['birlesik'] + r['yok']} ({r['birlesik']}) | "
                f"{r['yanlis_kutu']} | {r['yanlis_no']} ({r['yanlis_no_uyarisiz']}) | {r['dogru_test']} | {r['saniye'] / 60:.1f} |")
    for r in table:
        out.append(line(r))
    total = {"ad": "**Total**", "yayin": f"{len({r['yayin'] for r in table})} issuers", **{k: sum(r[k] for r in table) for k in table[0] if k not in ("ad", "yayin")}}
    out.append(line(total))
    shares = [r["bulundu"] / r["soru"] for r in table]
    lo, hi = wilson(total["bulundu"], total["soru"])
    rng = random.Random(20261223)
    boot = sorted(sum(r["bulundu"] for r in s) / sum(r["soru"] for r in s) for s in ([rng.choice(table) for _ in table] for _ in range(10000)))
    worst = min(table, key=lambda r: r["bulundu"] / r["soru"])
    summary = {"bulunan_pay": total["bulundu"] / total["soru"], "wilson95": [lo, hi], "kitap_yeniden_orneklem95": [boot[250], boot[9749]],
               "medyan_kitap": statistics.median(shares), "en_kotu": [worst["ad"], worst["bulundu"] / worst["soru"]]}
    out.append(f"\nFound {100 * summary['bulunan_pay']:.1f} % of {total['soru']} questions (95 % interval {100 * lo:.1f} to {100 * hi:.1f}; resampling whole booklets {100 * boot[250]:.1f} to {100 * boot[9749]:.1f}). "
          f"Median booklet {100 * summary['medyan_kitap']:.1f} %. Worst: {worst['ad']}, {100 * worst['bulundu'] / worst['soru']:.1f} %.")
    if json_path:
        json_path.write_text(json.dumps({"tablo": table, "toplam": total, "ozet": summary, "ayrinti": detail}, ensure_ascii=False, indent=0) + "\n", encoding="utf-8")
    return "\n".join(out) + "\n"


def main():
    p = argparse.ArgumentParser()
    p.add_argument("run", type=Path)
    p.add_argument("--dogru", type=Path, default=HERE / "dogru")
    p.add_argument("--json", type=Path)
    p.add_argument("--ek", default="", help="ending of the run folders, for example _tarama")
    p.add_argument("--kume", default="a", choices=["a", "b"], help="first or second set")
    a = p.parse_args()
    truth = HERE / "dogru-b" if a.kume == "b" else a.dogru
    print(report(a.run, truth, a.json, a.ek, BOOKS_B if a.kume == "b" else BOOKS), end="")


if __name__ == "__main__":
    main()
