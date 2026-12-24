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
6. **24 December, 03:00, the new version came in two forms.** «New 1» (commit 5aec616) had been running for a minute when its team found, on a
   booklet of its own, that it stops with an error where it finds no test at all, and handed in «New 2» (9b90c1a). No figure of this set had
   been given to that team. Both run on the whole set and both stand in the table; a stop with an error counts as nothing found.
7. Both programs turn a crooked page upright before they cut. Their frames are given back in the page as printed before counting. For the old
   version this changed no figure.
8. **03:22, a hang, before any figure of the new version was known.** «New 1» stopped working on one private booklet: Apple's own text reader
   (Vision) waited for itself for 13 minutes. Rule from here on: a run that uses no processor time for five minutes is stopped and started
   once more, as a teacher would do. The second start counts, and every hang is reported beside the table.
9. **03:18, «New 3» instead of «New 2».** Before «New 2» had begun, its team replaced it (commit 1397d7f), still without having seen a figure
   of this set. The changes came from its own practice booklets. «New 1» stays as the first try, «New 3» is the version it stands behind.
   Nothing is changed any more until the table is written.
10. **24 December, 05:10, before the blind judging.** 689 of the drawn questions have the same frame in the old and in the new version (less than
   0.8 % of the page apart on every edge). They keep the verdict of the first judging, for both. Judged blind are the frames that differ
   and, unmarked among them, 100 of the shared ones to see how steady the eye is.
11. **24 December, 05:14, how blind it was.** The judge was the same AI agent, in the same sitting, that had judged the old version's cuts the evening
    before. It repeated 244 of 245 verdicts (the one difference: «cut» or «neighbour» for the same bad frame). That shows a steady hand and
    not a second opinion: it remembered some frames, and in a few cases could tell from the question which version a frame came from.
    Notes sealed at 05:13:53, key opened after that.
12. **After the key was open, two checks that changed no verdict.** The ten shared frames with a bad verdict were looked at again in both versions:
    bad in both. The new version's 38 bad cuts were looked at as the finished pictures a teacher gets, with their shared-text copies: the same.
    Hangs, counted over 32 runs each: «New 1» 2 (second start fine), «New 3» 1 (second start fine), 1.0.5 none.

---
## Third round, written on 24 December, 06:11, before «New 4» had been started on anything
13. **What the team of «New 4» (commit 461440c) knew:** the totals of the first two rounds, three kinds of failure described in words, and the
    published table with names and figures per booklet. It says that it opened no page, no raw result and no picture. It practised the seal on
    seals of its own drawing. So on the first set «New 4» is a **second attempt at a known task**, not a first look, and is called that.
14. **Therefore a second closed set (B):** six public booklets that nobody of the team has been told about, chosen before the run, at least two
    of them with a large seal behind the text, counted by the same program and the same rules. What «New 4» does there is the honest figure for
    a book it meets for the first time. «New 3» and 1.0.5 run on set B as well, so that all three can be compared there.
15. **Announcements are counted now, for all versions:** a missed question counts as announced when the report names its number or its page.
    A warning for the whole booklet («uyari») is counted per booklet: right when at least one tenth of the questions are missing, a false
    alarm when fewer are missing, a silent failure when at least one tenth are missing and no warning stands.
16. **The eye:** on set A the same drawn questions; frames shared with «New 3» (0.8 %) keep their verdict, the others are judged under neutral
    names, 60 of the shared ones mixed in. On set B 20 questions per booklet, same seed, all three versions mixed. Same judge as before, with
    the same limit: one AI agent, no person.
17. The first two results stay where they are. «New 4» gets its own column.
18. **Two rules for set B, written 06:15, before any run on it.** In the computing olympiad the number stands in its own box above the
    question («SORU 5»). There the mark is set on the first line of the question under that box, so that a frame may begin below the box. The
    printed solution and «CEVAP: D» follow each question: a cut that shows them is counted as «neighbour», because the answer is in the picture.
19. **08:19, set A judged.** 238 frames of «New 4» under neutral names, 60 of them shared with «New 3»; 808 more shared frames kept their
    verdict. Notes sealed before the key was opened. All 60 repeated verdicts were the same as before.
20. **08:19, a flaw in the counting, found while judging and left as it is.** The tolerance of 1.5 % can let the number of the next column into a
    frame; if it is printed a hair higher, the frame is given to that question. The rule was fixed before the runs, so the tables keep it. With
    the frame's own number first («New 4» on set A): 2,831 found instead of 2,828, 3 wrong numbers instead of 4. «New 3»: 2,703 instead of
    2,702. «New 1» and 1.0.5: the same total. Set B: no change for «New 3» and «New 4», the same total for 1.0.5. Two such cuts were judged by
    what they show (a whole question); in the count they stand as «wrong number».
21. **08:21, set B judged.** 176 frames of the three versions mixed, notes sealed before the key was opened. By rule 18 fourteen of the nineteen
    drawn cuts of the computing olympiad are «neighbour» for «New 4», because the printed solution is in the picture. Without that booklet
    «ready to use» would be 94 of 100 instead of 89 (1.0.5: 26 instead of 24). The 89 is the figure we quote.
22. **Hangs of «New 4»:** 1 in 38 runs, while cutting a book of 262 pages, a step its new time limit does not cover; the second start finished it.
    In another run the time limit restarted the text reader by itself, as meant.
23. **24 December, 11:25, a mistake in this test, against the program tested.** Notes 12 and 22 count hangs. The watcher that found them added up the
    processor time of the living processes only. When a helper that had worked long came to its end, the sum fell, and the rest had to work as
    long again before it counted as work; so it could stop a healthy run. The times prove it for «New 4»: the stopped run lasted 522 seconds at
    most, and its last line is of second 501, so it cannot have stood still for 300. **«New 4»: no hang in 38 runs.** For «New 3» (1 in 32) the
    times allow both; it is not shown. For «New 1» one of the two was looked at while it stood, in Apple's text reader; the other was the
    watcher's word. Found while testing the next version, when a run was stopped less than three minutes after it had written a file. The
    watcher now adds up the work of every process, finished ones included; tried on healthy work, which the old one stopped and the new one
    lets through, and on a real standstill, which the new one finds. No count of questions, numbers or cuts depends on this: a stopped run
    was started again and finished.
24. **24 December, noon, «New 4.1» (commit cc2b099).** Handed in as «same cuts, better notices». Run on all eighteen booklets and compared with
    «New 4» frame by frame (page, number, unit, test, every edge within 0.1 % of the page): 3,289 frames, no difference. So no cut was judged
    again. Notices, by rule 15: 9 made, 7 true, against 54 and 6; warnings for a whole booklet: none, against one right and three false; two
    silent failures, against one. Its team knew the figures of «New 4» and the reasons behind the false notices, no page and no name: a
    second attempt at a known task. No run stood still; one was stopped by the faulty watcher of note 23 and finished on its second start.
