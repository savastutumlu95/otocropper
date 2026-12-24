# The test: eighteen booklets nobody had tuned it on, with the failures

**On six exam booklets it met for the first time, the new version handed over about 89 of 100 questions ready to use: whole, and with the right number. The old one: 24.** On the first twelve booklets it is 97 against 80, but there the builders already knew what had gone wrong.

*Old version: 1.0.5. New version: the fourth form of a new engine, tested on 24 December 2026. It is not yet the app you can download.*

## The six new booklets
436 questions, 187 pages, 5 issuers. Three of them have a large seal printed behind the text and one prints the solution under every question: I chose them because that is where it had failed, or might.

| | Old (1.0.5) | New |
|---|--:|--:|
| Found | 210 (48.2 %) | **427 (97.9 %)** |
| Wrong number | 69 | **0** |
| Standing in the right test | 116 | 420 |
| False frames | 23 | 10 |
| Whole cuts, by eye | 46 of 59 (78 %) | 99 of 118 (84 %) |
| **Whole and rightly numbered, of 100 printed** | **24** | **89** |

| Found, and in brackets ready to use of 100 (estimate) | Questions | Old | New |
|---|--:|--:|--:|
| LGS 2024, verbal part (seal) | 50 | 14 (19) | 50 (100) |
| Scholarship exam 2024, grades 9 to 11 (seal) | 105 | 23 (20) | 105 (100) |
| Practice questions 2020, Kayseri (seal) | 96 | 66 (41) | 90 (84) |
| Upper-school placement 2026, Northern Cyprus | 75 | 62 (8) | 75 (100) |
| YTÜYÖS 2017 | 80 | 37 (36) | 78 (88) |
| **Science Olympiad 2025, computing, with solutions** | 30 | 8 (0) | 29 (**20**) |

95 % interval for the 89: 85 to 92. For «found»: 96.1 to 98.9 counting questions, 95.6 to 99.8 when whole booklets are drawn again.

## The first twelve booklets
2,848 questions, 784 pages, 8 issuers. The new version was tested here in two rounds: its first and third form in the night, its fourth in the morning. In between the builders were told the totals and the three kinds of failure, and could read the table; they say they opened no page of it. So the last column is a **second attempt at a known task**.

| | Old (1.0.5) | New, third form | New, fourth form |
|---|--:|--:|--:|
| Found | 2,557 (89.8 %) | 2,702 (94.9 %) | **2,828 (99.3 %)** |
| Wrong number (of these without a mark) | 231 (0) | 8 (3) | **4** (4) |
| Standing in the right test | 1,727 | 2,693 | **2,827** |
| False frames | 36 | 22 | 24 |
| Whole cuts, by eye | 387 of 416 (93.0 %) | 475 of 513 (92.6 %) | 580 of 609 (95.2 %) |
| **Whole and rightly numbered, of 100 printed** | **80** | **93** | **97** |
| The same without the two big books | 40 | 69 | 92 |
| The same, median booklet | 62 | 90 | 97 |
| Six new booklets, for comparison | 24 | 85 | **89** |

| Ready to use, of 100 (estimate) | Old | New | | Old | New |
|---|--:|--:|---|--:|--:|
| 3 Adım TYT Matematik | 89 | 100 | YTÜYÖS 2019 | 72 | 85 |
| YKS Kampı TYT | 94 | 98 | LGS 2026, numerical (seal) | 20 | 92 |
| Science Olympiad 2025, maths | 91 | 100 | **KGS-2 2026** | 0 | **78** |
| LGS trial 2020, Bartın | 95 | 98 | KGS-1 2026 | 51 | 98 |
| Konu Tarama, Tekirdağ | 73 | 95 | Scholarship exam 2025 (seal) | 7 | 99 |
| Practice questions, Şanlıurfa (seal) | 29 | 96 | **LGS 2026, verbal (seal)** | 4 | **78** |

Scanned commercial exams: 79 of 80 found on the two unseen ones (old: 77), 358 of 360 on the eight studied before (old: 341); 431 of 437 cuts whole.
Six booklets as scanned copies: 307 of 313 found (old: 201).

## What got better
1. **The seal.** On the seven booklets that have one: 522 of 537 questions found. The old version found 178.
2. **The numbers and the tests.** It works them out for the whole book at once: 4 wrong numbers in 3,255 found questions. The old one had 300 in 2,767.

## What is still wrong
1. **What it says about itself is mostly not true.** It announced 54 missing questions; 6 were really missing. It missed 29 and named 6 of them. Its warning «this book could not be read fully» stood on four booklets: right on one, a false alarm on three (nothing, 1 of 90 and 6 of 96 questions were missing). A twenty-question test with two missing got no warning.
2. **Printed solutions.** Where the solution stands under the question, 14 of 19 cuts show it. Such a booklet cannot be handed to a class as it comes out.
3. **Options, pictures, reading texts.** On the first twelve booklets 5 of 100 cuts are not whole: options below the frame, a picture on the right, a gap text or reading text left out. Of the 48 bad cuts I saw in all, 5 carried a mark.
4. **It got stuck once in 38 runs,** in the middle of cutting the longest book. A second start took up the work and finished it.

## How it was judged
The same questions, drawn before the first run; on the new booklets 20 from each. The cuts of all versions were mixed under neutral names, judged, and the notes sealed before the key was opened. Where two versions had made the same frame, it got one verdict; 60 of those were mixed in again on the first twelve booklets and all 60 got the same verdict as before. **The judge was one AI agent. No person has judged these cuts yet.**

One flaw of my own counting, found while judging: a number standing just outside a frame in the next column can be taken for the frame's own. I left the rule as it was written. Counted strictly, the fourth form would have 2,831 found and 3 wrong numbers, the third 2,703 found; on the six new booklets nothing changes for the new version ([test/KURALLAR.md](test/KURALLAR.md), notes 13 to 22).

The second form was replaced before it ran; the first found 2,699.

---

# The first result: the old version (1.0.5) on the first twelve booklets, 23 December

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
I did not write a rule for the seal. A new version was built that reads the whole book instead of trusting the frames. Its results stand above, **beside** this one and not in its place.

## How it was done
- **The rules were written before the first run** ([test/KURALLAR.md](test/KURALLAR.md)), with everything that was changed later and why.
- The number of questions comes from each booklet's own printed numbering, checked against its answer key, never from the app. In two places book and key disagree; the note stands in `test/bolumler.json`.
- «Found» means: the printed number stands in one of the app's frames and is the first one in it.
- 60 questions per booklet (all, if fewer) were drawn with a fixed seed before anybody looked. **The eye was an AI agent (Claude), not a teacher.** Every verdict is in [goz-v105.csv](test/sonuc/goz-v105.csv), those of the comparisons in [goz-kor.csv](test/sonuc/goz-kor.csv), [goz-kor4a.csv](test/sonuc/goz-kor4a.csv) and, for the six new booklets, [goz-kor4b.csv](test/sonuc/goz-kor4b.csv).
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
The new version’s stored results: `uv run tekrar.py --surum yeni4`; on the six new booklets: `uv run tekrar.py --surum yeni4 --kume b`. What it announced and what was true: `python3 haber.py b yeni4`.
The booklets belong to their issuers and are not in this repository. Please do not pass them on.

## What this test does not show
Books for small children, two pages scanned as one, photographs taken with a phone, handwriting on the page, languages other than Turkish and a little English. Nobody outside has repeated it yet. If you do, tell me what you got: savas@stratagem-systems.com
