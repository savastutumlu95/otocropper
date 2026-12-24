*The old version. This page stays as it was written on 24 December 2026, before the new version had been tested. What came after it: [TEST.md](TEST.md).*

# The test: twelve booklets it had never seen, with the failures

**23 December 2026 · Otocropper 1.0.5 · 784 pages · 2,848 questions · 8 issuers**

It found **2,557 of the 2,848 questions (89.8 %)**. I had 416 of its cuts looked at one by one: **387 were whole (93 %)**. Put together, about **87 of 100 printed questions come out found and whole.**

That average hides the truth, so here it is: on five booklets it found 97 % or more. On **four booklets with a large pale seal printed behind the text it found 26 %**. In the worst one, the verbal part of the 2026 high-school entrance exam, 5 of 50.

In September I tested one book and got 97.1 %. That number was real, and it was one book. It is not what you should expect from any book.

## The table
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
I did not write a rule for the seal. A new version is being built that reads the whole book instead of trusting the frames. It will be measured on these same booklets, with the same questions drawn, and the two versions' cuts will be judged mixed together. Its result will stand **beside** this table, never in its place.

## How it was done
- **The rules were written before the first run** ([test/KURALLAR.md](test/KURALLAR.md)), with everything that was changed later and why.
- The number of questions comes from each booklet's own printed numbering, checked against its answer key, never from the app. In two places book and key disagree; the note stands in `test/bolumler.json`.
- «Found» means: the printed number stands in one of the app's frames and is the first one in it.
- 60 questions per booklet (all, if fewer) were drawn with a fixed seed before anybody looked. **The eye was an AI agent (Claude), not a teacher.** Every verdict is in [test/sonuc/goz-v105.csv](test/sonuc/goz-v105.csv).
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
The booklets belong to their issuers and are not in this repository. Please do not pass them on.

## What this test does not show
Books for small children, two pages scanned as one, photographs taken with a phone, handwriting on the page, languages other than Turkish and a little English. Nobody outside has repeated it yet. If you do, tell me what you got: savas@stratagem-systems.com
