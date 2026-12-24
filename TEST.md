# The test: eighteen booklets nobody had tuned it on, with the failures

**On six exam booklets it met for the first time, the new version handed over about 89 of 100 questions ready to use: whole, and with the right number. The old one: 24.** On the first twelve booklets it is 97 against 80, but there the builders already knew what had gone wrong.

*Old version: 1.0.5; its own page with every failure is [TEST-1.0.5.md](TEST-1.0.5.md). New version: the fourth form of a new engine, tested on 24 December 2026. A form 4.1 of the same day differs only in what it says about itself: on all eighteen booklets its 3,289 frames are the same, so every figure here holds for it too. It is not the app you can get today.*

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
*As of 24 December 2026, noon.*

1. **It doesn't tell you everything it missed.** Of the 29 missed questions it points to 7, by their page. What it does say is now mostly true: 9 notices, 7 of them right. In the morning it had been 54 notices and only 6 right, and a false alarm for three whole booklets; those are gone. But two booklets with a tenth of their questions missing (5 of 50, 2 of 20) got no warning either. This was mended after the builders had read the morning's figures, on the same eighteen booklets, so it is a second attempt at a known task.
2. **Printed solutions.** Where the solution stands under the question, 14 of 19 cuts show it. Such a booklet cannot be handed to a class as it comes out.
3. **Options, pictures, reading texts.** On the first twelve booklets 5 of 100 cuts are not whole: options below the frame, a picture on the right, a gap text or reading text left out. Of the 48 bad cuts I saw in all, 5 carried a mark.

**Taken back on 24 December, 11:30: «It got stuck once in 38 runs».** That stood here as point 4 since the morning, and it was wrong. The fault was mine: the program I watched the runs with counted working time wrongly and stopped a healthy run, about twenty seconds after its last sign of life. In 38 runs I have not seen this version stand still ([test/KURALLAR.md](test/KURALLAR.md), note 23).

## How it was judged
The same questions, drawn before the first run; on the new booklets 20 from each. The cuts of all versions were mixed under neutral names, judged, and the notes sealed before the key was opened. Where two versions had made the same frame, it got one verdict; 60 of those were mixed in again on the first twelve booklets and all 60 got the same verdict as before. **The judge was one AI agent. Nobody outside has judged these cuts yet.**

One flaw of my own counting, found while judging: a number standing just outside a frame in the next column can be taken for the frame's own. I left the rule as it was written. Counted strictly, the fourth form would have 2,831 found and 3 wrong numbers, the third 2,703 found; on the six new booklets nothing changes for the new version ([test/KURALLAR.md](test/KURALLAR.md), notes 13 to 24).

The second form was replaced before it ran; the first found 2,699.

- **The rules were written before the first run** ([test/KURALLAR.md](test/KURALLAR.md)), with everything that was changed later and why.
- The number of questions comes from each booklet’s own printed numbering, never from the app. «Found» means: the printed number stands in one of the app’s frames and is the first one in it.
- «Ready to use» joins two counts: found and rightly numbered, counted for every question, and whole, taken from the cuts that were looked at.
- Every verdict is in [goz-kor4b.csv](test/sonuc/goz-kor4b.csv) (the six), [goz-kor4a.csv](test/sonuc/goz-kor4a.csv) (the twelve) and [goz-kor.csv](test/sonuc/goz-kor.csv) (the third form).
- **Not in the test**, because the model or I had seen them: the five books it was trained and first tested on (three publishers), sixteen more books used to tune the sorting, and sixteen exams.

## Do it again
```
cd test
uv run tekrar.py --surum yeni4 --kume b
```
Fetches the six booklets from their issuers, compares fingerprints, builds the answer files again and counts the stored results. A minute or two, any computer. Without `--kume b` it takes the first twelve booklets, with `--surum v105` the old version. What the program announced and what was true: `python3 haber.py b yeni4 yeni41`.

We did all of that from an empty folder on 24 December: the same tables. To cut the booklets again you need the program itself; we did that for the old version, and all 2,593 frames came out identical.
The booklets belong to their issuers and are not in this repository. Please do not pass them on.

## What this test does not show
Books for small children, two pages scanned as one, photographs taken with a phone, handwriting on the page, languages other than Turkish and a little English and French. Nobody outside has repeated it or judged the cuts yet. If you do, tell me what you got: savas@stratagem-systems.com
