# Rules of the test, written before the first run

Written on 23 December 2026 between 18:41 and 18:46 (Istanbul), before the app had been started on any booklet of this set.
A later change to these rules is added at the bottom with its hour and its reason. Nothing above that line is edited.

## What is tested
- Otocropper for Mac, school edition, version 1.0.5 (build 6), the signed and notarized package of 30 October 2026.
  Package SHA-256 `aa9e3316d9cbcc8565254ccd7b51bae8e20d48cb3c9d774b1030883c8949c39c`,
  `engine-manifest.json` SHA-256 `e7480c0146abdab403e39ed0df67d55942b193aa3e245408900ca6ce46506be9`.
- No setting is touched. Every booklet is processed by the engine inside the app, as the app itself starts it, in an empty
  work folder. Nothing is corrected by hand afterwards.
- One run per booklet counts. A second run is made only to see whether the result repeats.

## The books
- Main set: booklets that neither the model nor its developer had seen. Books that were used for training, for the first
  test or for tuning the grouping are on a separate list and are not in the total.
- Public part: twelve booklets from eight issuers, processed exactly as downloaded (`kaynaklar.json` has addresses and fingerprints).
- Scanned copies: the app is made for scans, so six of the public booklets are also turned into scanned-looking copies by
  `tarama_yap.py` (fixed seed) and processed again. They are shown beside the main result, not added to it.
- Private part: scanned commercial booklets. Results only; no page, no question, no name of a publisher.

## How many questions a booklet has
The printed numbering decides, checked against the printed answer key. The position of each printed question number
(page, x, y) is taken from the PDF's own text layer, never from the app. Numbers that exist only as a picture are added by eye
and marked `elle`. A question that is printed but has no answer in the key is still counted and noted.

## Words
- **Found:** the printed question number lies inside one of the frames the app made on that page, and it is the first
  question number (in reading order) inside that frame.
- **Merged:** the printed number lies inside a frame that already belongs to another question. Counts as missed.
- **Missed:** no frame holds the printed number. Missed in the table = missed + merged; both are listed.
- **False:** a frame that holds no printed question number, and every extra frame on a question that already has one.
- **Wrongly numbered:** the question is found, but the app's number is not the printed number. Reported in two parts: with
  the app's own «please check» mark, and without it (the dangerous kind).
- **In the right test:** the question stands in the same unit and test folder as most questions of its own printed test, and
  that folder belongs mostly to that test. Reported apart; it does not change the numbers above.
- A tolerance of 1.5 % of the page width is allowed when deciding whether a number lies inside a frame.

## Quality of the cuts
- Per booklet, 60 frames (all, if there are fewer) are drawn with `random.Random(20261223)` from the frames sorted by id,
  before any picture is looked at.
- Each is judged on the rendered picture. **Good** = the whole question with its figure and all its options, and nothing of a
  neighbour that could mislead. A few stray lines of frame or blank paper are fine. **Cut** = something of the question is
  missing. **Neighbour** = readable text or figure of another question is inside. **Not a question** = should not exist.
- A shared passage that the app keeps in its «with passage» copy is not a missing part.
- The eye is that of an AI agent (Claude) looking at the pictures. No person has judged them. The verdict for every frame is
  in `sonuc/goz.csv`, so anybody can check it.

## Sums
Found share = found / printed. Intervals are 95 % Wilson intervals over questions. Because questions of one book resemble each
other, the median over books and the worst book are given beside the total, and an interval from resampling whole books.

---
## Added before the first run

**23 December 2026, 18:58, still before any run.** The set now also judges a second, new version of the program that another
team is building. Three things follow:
1. The set stays closed: the team that builds the new version does not see the list of books, the answer files or the results
   per page until its version has been handed in.
2. The sample for the eye is drawn from the **printed questions** and not from the app's frames, so that both versions are judged
   on the same questions: per booklet 60 printed questions (all, if fewer), `random.Random(20261223)`, from the list in
   printed order. A question a version did not find gets no picture and counts as missed. The words Good, Cut and Neighbour stay the same;
   «Not a question» falls away here, because false frames are counted by the program for every page.
3. When the new version is in, the cuts of both versions are mixed in random order under neutral names and judged again
   together, without knowing which version made them. The old version is judged once tonight on its own; the mixed
   judging decides, and the difference between the two judgings of the old version is reported.

---
## What was changed or decided after the first run had started (written on 24 December)
1. **19:21, one question.** In «3 Adım», page 83, the book prints «2.» where question 5 stands. The answer file now accepts 2 or 5 as the
   app's number for it. That booklet had not been cut yet.
2. **About 20:20, scanned copies only.** The first count of the scans used the marks of the clean pages and gave 125 of 313 found, because
   the scan step turns and shifts the page. The marks are now moved by the same known turn and shift (`tarama_yap.py --dogru`): 201 of 313.
   Nothing about the frames was touched. The main table is not affected.
3. The eye looked at every sampled cut as a frame on its page; 16 doubtful ones were opened again as the finished picture. Seven of those
   were then judged whole.
4. A hard case under these rules: a question whose frame starts just under its number counts as missed, and the frame
   as false, although most of the question is in the picture. The rules say so; it happened a few times.
5. Two of the team's helpers knew something about the set: the team that builds the new version saw the folder names of 14 booklets once, and
   one of its helpers wrote an answer file for a sister booklet of the Şanlıurfa one (same series, other province) before we stopped it. Its
   engine never ran on it.
