#!/usr/bin/env python3
"""Count every stored result again and compare it with the stored table. Standard library only, no booklet needed."""
import sys

from puanla import BOOKS, BOOKS_B, HERE, report

wrong = 0
for table in sorted((HERE / "sonuc").glob("TABLO-*.md")):
    name = table.stem.removeprefix("TABLO-")
    scan, second = name.endswith("-tarama"), name.endswith("-b")
    version = name.removesuffix("-tarama").removesuffix("-b")
    counted = report(HERE / "sonuc" / version, HERE / ("dogru-b" if second else "dogru"), ek="_tarama" if scan else "", books=BOOKS_B if second else BOOKS)
    same = counted == table.read_text(encoding="utf-8")
    wrong += not same
    print("same " if same else "OTHER", table.name, "·", counted.strip().splitlines()[-1].split(" (95")[0])
sys.exit(1 if wrong else 0)
