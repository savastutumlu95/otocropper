# The test: twelve booklets it had never seen, with the failures

**The new version brings about 93 of 100 questions out whole and with the right number, without anybody touching them. The old one brought about 80.** On two of the twelve booklets, text pages with a large seal printed behind them, the new one fails as badly as the old one.

*12 public booklets, 8 issuers, 784 pages, 2,848 questions. Old version (1.0.5) run on 23 December 2026, new version on 24 December. It is an engine being tested, not yet the app you can download.*

## Old and new, on the same questions
| | Old (1.0.5) | New |
|---|--:|--:|
| Found | 2,557 (89.8 %) | **2,702 (94.9 %)** |
| Wrong number (of these without a mark) | 231 (0) | **8** (3) |
| Standing in the right test | 1,727 | **2,693** |
| False frames | 36 | 22 |
| Whole cuts, by eye | 387 of 416 (93.0 %) | 475 of 513 (92.6 %) |
| **Whole and rightly numbered, of 100 printed** | **80** | **93** |
| The same without the two big books | 40 | 69 |
| The same, median booklet | 62 | 90 |
| Marked «please check» | 2,330 of 2,557 | 132 of 2,702 |

| Whole and rightly numbered, of 100 printed (estimate) | Old | New | | Old | New |
|---|--:|--:|---|--:|--:|
| 3 Adım TYT Matematik | 89 | 100 | YTÜYÖS 2019 | 72 | 85 |
| YKS Kampı TYT | 94 | 98 | LGS 2026, numerical | 20 | 82 |
| Science Olympiad 2025 | 91 | 100 | KGS-2 2026 | 0 | 73 |
| LGS trial 2020, Bartın | 95 | 98 | KGS-1 2026 | 51 | 92 |
| Konu Tarama, Tekirdağ | 73 | 97 | **Scholarship exam 2025** | 7 | **8** |
| Practice questions, Şanlıurfa | 29 | 87 | **LGS 2026, verbal** | 4 | **0** |

**What got better:** the numbers and the tests. The new version works the numbers out for the whole book at once and, where it can read it, against the printed answer key.

**What did not:**
1. **Two booklets with the seal: 16 of 140 questions found.** On the other ten it found 2,686 of 2,708 (99.2 %).
2. **It does not tell you so.** Of the 146 questions it missed, its report named 9. Whoever cuts such a booklet has to count for himself.
3. **The cuts themselves are no better:** 7 of 100 still lack something or show a neighbour, and only 4 of the 38 bad ones carried a mark. Mostly a picture standing to the right of the text, options lost under a formula, or a reading text left out.
4. **It can get stuck.** In 1 of 32 runs Apple's text reader stopped working for good; the second start went through. An earlier form of the new version did it in 2 of 32.

Scanned commercial exams: 79 of 80 found on the two new ones (old: 77), 358 of 360 on the eight I had studied before (old: 341); 430 of 437 cuts whole (98 %).
Six booklets as scanned copies: 264 of 313 found (old: 201).

**How it was judged.** Same questions, drawn before the first run. Where both versions had made the same frame, the first verdict stood for both. The other 406 frames and 100 of the shared ones were mixed under neutral names, judged, and the notes sealed before the key was opened. The judge was the same AI agent as the evening before: it agreed with itself on 244 of 245 repeated verdicts, but it had seen the old cuts once already, so it was not blind in the strict sense. **No person has judged these cuts yet.**
The team that built the new version got no figure and no page of this test before the table was written. It handed in three times: the first form found 2,699 and got 7 numbers wrong, the second was replaced before it ran, the third is the one in the table ([test/KURALLAR.md](test/KURALLAR.md), notes 6 to 12).

---

# The first result: the old version (1.0.5), 23 December

**23 December 2026 · Otocropper 1.0.5 · 784 pages · 2,848 questions · 8 issuers**

It found **2,557 of the 2,848 questions (89.8 %)**. I had 416 of its cuts looked at one by one: **387 were whole (93 %)**. Put together, about **87 of 100 printed questions come out found and whole.**

That average hides the truth, so here it is: on five booklets it found 97 % or more. On **four booklets with a large pale seal printed behind the text it found 26 %**. In the worst one, the verbal part of the 2026 high-school entrance exam, 5 of 50.

In September I tested one book and got 97.1 %. That number was real, and it was one book. It is not what you should expect from any book.

## The table of 1.0.5
| Booklet | Issuer | Pages | Questions | Found | Missed (of these: two in one frame) | False frames | Wrong number | Whole cuts, by eye |
|---|---|--:|--:|--:|--:|--:|--:|--:|
| LGS 2026, numerical part | Ministry of Education, exams (ÖDSGM) | 33 | 40 | 9 (22.5 %) | 31 (1) | 0 | 0 | 8 of 9 |
| LGS 2026, verbal part | same | 33 | 50 | **5 (10.0 %)** | 45 (3) | 0 | 0 | 2 of 5 |
| Scholarship exam 2025, grade 8 | same | 33 | 90 | 9 (10.0 %) | 81 (1) | 0 | 1 | 5 of 6 |
| 3 Adım TYT Matematik (book) | Ministry of Education, high schools (OGM) | 222 | 1,120 | 1,116 (99.6 %) | 4 (0) | 3 | 123 | 59 of 59 |
| YKS Kampı TYT (book) | same | 262 | 1,130 | 1,097 (97.1 %) | 33 (9) | 13 | 20 | 54 of 56 |
| Science Olympiad 2025, maths | TÜBİTAK | 25 | 32 | 32 (100 %) | 0 | 1 | 3 | 32 of 32 |
| KGS-1 2026, session 1 | Ministry of Education, Northern Cyprus | 20 | 51 | 51 (100 %) | 0 | 2 | 24 | 48 of 51 |
| KGS-2 2026, session 2 | same | 18 | 49 | 40 (81.6 %) | 9 (0) | 2 | 39 | 34 of 40 |
| LGS trial 2020, numerical part | Bartın assessment centre | 20 | 40 | 40 (100 %) | 0 | 0 | 0 | 38 of 40 |
| Konu Tarama 2020 (3 tests) | Tekirdağ assessment centre | 33 | 60 | 47 (78.3 %) | 13 (0) | 2 | 2 | 45 of 47 |
| Practice questions 2020, grade 8 | Şanlıurfa assessment centre | 56 | 106 | 52 (49.1 %) | 54 (12) | 10 | 19 | 23 of 31 |
| YTÜYÖS 2019 | Yıldız Technical University | 29 | 80 | 59 (73.8 %) | 21 (0) | 3 | 0 | 39 of 40 |
| **Total** | **8 issuers** | **784** | **2,848** | **2,557 (89.8 %)** | **291 (26)** | **36** | **231** | **387 of 416** |

- 95 % interval for the found share: 88.6 to 90.8 counting questions; **49.9 to 96.5 when whole booklets are drawn again**. The second one is the honest one: what matters is which book you have. Median booklet: 80 %.
- Two books make up four fifths of the questions. Without them it found 344 of 598 (57.5 %).
- «Whole» by eye: 95 % interval 90 to 95. Of the 29 cuts that were not, 17 had something cut off and 12 had part of a neighbour inside.
- 1,727 of the 2,557 found questions stood in the right test folder. Exams have no «TEST 5» badge, and then it guesses.
- **Its «please check» mark says little:** it marked 2,330 of the 2,557. The 227 unmarked cuts all had the right number.
- Time: 62 minutes for 784 pages on a Mac (M5 Max) that was busy with other work all evening. On a free Mac of the same kind, 414 pages took 6 minutes 22 seconds in September. Other Macs: not measured.

### Scanned commercial booklets (results only, they are other people's books)
| | Questions | Found | Whole cuts, by eye |
|---|--:|--:|--:|
| Publisher A, two new exams. Older books of A had helped me tune the sorting, never the model | 80 | 77 (96 %) | 73 of 77 |
| Publishers B, C, D, E, eight exams. **Shown apart:** the model never trained on them, but I had studied them in September for the exam edition | 360 | 341 (95 %) | 333 of 341 |

### Does scanning hurt it?
Six of the public booklets, printed and «scanned» by a fixed recipe (`test/tarama_yap.py`): 201 of 313 found. The same six as clean PDFs: 203 of 313. No.

## How it fails
![Five kinds of failure, drawn](resim/hatalar.svg)

1. **A seal behind the text: 211 of the 291 missed questions.** Its training books had none. On six such pages I wiped the pale colour away and asked the model again: before, it saw no question on any of them; after, it saw some on all six.
2. **Formulas and pictures without sentences:** 21 missed at Yıldız, most of them one-line equations. It learned questions that begin with text.
3. **A short question between two long ones, or two questions in one frame:** 37 missed in the two big books. Where big pictures fill the page, 13 more in Tekirdağ.
4. **An edge cut off:** a figure that stands to the right of the text, or option D at the far right.
5. **Numbers that run on:** a new section starts again at 1 and the app goes on counting with 10. Most of the 231 wrong numbers are of this kind. In one booklet with «1)» instead of «1.» a false frame at the start pushed all the others.

The other 9 were missed in one Cypriot booklet; four of them are gaps in a text, numbered 15 to 18, not questions with a sentence of their own. In the same booklet the three questions found under a reading text came out without that text.

## What I did about it
I did not write a rule for the seal. A new version was built that reads the whole book instead of trusting the frames. Its result stands above, **beside** this one and not in its place.

## How it was done
- **The rules were written before the first run** ([test/KURALLAR.md](test/KURALLAR.md)), with everything that was changed later and why.
- The number of questions comes from each booklet's own printed numbering, checked against its answer key, never from the app. In two places book and key disagree; the note stands in `test/bolumler.json`.
- «Found» means: the printed number stands in one of the app's frames and is the first one in it.
- 60 questions per booklet (all, if fewer) were drawn with a fixed seed before anybody looked. **The eye was an AI agent (Claude), not a teacher.** Every verdict is in [goz-v105.csv](test/sonuc/goz-v105.csv), those of the comparison in [goz-kor.csv](test/sonuc/goz-kor.csv).
- **Not in the test**, because the model or I had seen them: the five books it was trained and first tested on (three publishers), sixteen more books used to tune the sorting, and the sixteen exams behind the exam edition.

## Do it again
```
cd test
uv run tekrar.py
```
Fetches the booklets from their issuers, compares fingerprints, builds the answer files again and counts. A minute or two, any computer. With a Mac and the app it also cuts everything again (about an hour). We did that from an empty folder on 24 December: the same table, and all 2,593 frames identical to the pixel.

```
uv run tekrar.py --uygulama /Applications/Otocropper.app
```
The new version's stored results are counted with `uv run tekrar.py --surum yeni3`.
The booklets belong to their issuers and are not in this repository. Please do not pass them on.

## What this test does not show
Books for small children, two pages scanned as one, photographs taken with a phone, handwriting on the page, languages other than Turkish and a little English. Nobody outside has repeated it yet. If you do, tell me what you got: savas@stratagem-systems.com
