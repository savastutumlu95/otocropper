#!/usr/bin/env python3
"""Does a version say what it missed? (rule 15 in KURALLAR.md)   haber.py a|b VERSION [VERSION ...]   for example: haber.py b yeni3 yeni4

A missed question counts as announced when the report names its number or its page. The warning for a whole booklet is right
when at least one tenth of its questions are missing, a false alarm when fewer are, and missing one tenth without a warning
is a silent failure. Standard library only; reads the short results in sonuc/.
"""
import json, sys
from pathlib import Path

from puanla import HERE, score


def main():
    truth = HERE / ("dogru-b" if sys.argv[1] == "b" else "dogru")
    keys = sorted(f.stem for f in truth.glob("*.json") if not f.stem.endswith("_tarama"))
    for version in sys.argv[2:]:
        missed = told = named = true = 0
        warnings = []
        for key in keys:
            run = json.loads((HERE / "sonuc" / version / f"{key}.json").read_text(encoding="utf-8"))
            _, rows, _ = score(run, json.loads((truth / f"{key}.json").read_text(encoding="utf-8")))
            says = [(e.get("sayfa"), e.get("no")) for e in run.get("eksik") or []]
            gone = {(r["sayfa"], r["no"]) for r in rows if r["durum"] != "bulundu"}
            pages = {page for page, _ in gone}
            lost = [r for r in rows if r["durum"] != "bulundu"]
            missed += len(lost)
            told += sum((r["sayfa"], r["no"]) in says or (r["sayfa"], None) in says for r in lost)
            named += len(says)
            true += sum(s in gone or (s[1] is None and s[0] in pages) for s in says)
            tenth = len(lost) >= len(rows) / 10
            if run.get("uyari") or tenth:
                warnings.append(f"{key} ({len(lost)} of {len(rows)} missing): " + ("silent failure" if not run.get("uyari") else "right" if tenth else "false alarm"))
        print(f"{version}: {missed} missed, {told} of them announced; {named} announcements, {true} of them true")
        for w in warnings:
            print("   booklet warning:", w)


if __name__ == "__main__":
    main()
