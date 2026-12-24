# Otocropper: the public test

**Taranmış soru kitabını tek tek, numaralı sorulara ayıran Mac programı, ve onu hiç görmediği on sekiz kitapçıkta denediğim test.** Kitap bilgisayarınızdan çıkmaz, internet gerekmez.

[Türkçe](#türkçe) · [English](#english) · [Test ve hataları · The test and the failures](TEST.md)

![Bir kitabın soruları, ünite ve testleriyle](resim/2-sorular.jpg)
*Program örnek kitabımla · The app with my own sample book*

## Türkçe

Öğretmenin elinde kitap var, ama ona o kitaptan üç soru lazım. Ekran görüntüsü al, kes, adını yaz, klasöre koy; sonra bir daha. Bunu öğretmenlerin yerine yapsın diye yaptım. Kitabı pencereye bırakıyorsunuz; ünite ve test klasörleri içinde 1.jpg, 2.jpg, 3.jpg olarak geri geliyor. Soruları sayfada bulan modeli kendim eğittim; hepsi Mac’in içinde çalışır.

**Ne kadar iyi?** Yeni sürümde, ilk kez gördüğü altı sınav kitapçığında her 100 sorudan yaklaşık 89’u kimse dokunmadan, bütün ve doğru numarayla çıktı. Eski sürümde bu sayı 24’tü. Sayfanın arkasında mühür olması artık onu durdurmuyor. Çözümü sorunun altında basılı olan kitapçıkta ise çözüm de resmin içinde kaldı. Tablo, bütün hatalar ve testi kendiniz tekrarlamanın yolu [TEST.md](TEST.md)’de (İngilizce).

Burası programın herkese açık testi. Program: [okulyazilimevi.com/otocropper](https://okulyazilimevi.com/otocropper/). Yeni sürüm önce bir okulda denenecek.

**Bir öğretmen gözü eksik.** Kesimlere şimdiye kadar yalnız bir yapay zekâ baktı. Siz bakarsanız ya da testi tekrarlarsanız, ne bulduğunuzu bana yazın.

## English

**A Mac app that cuts a scanned question book into single, numbered questions, and the test I gave it on eighteen booklets it had never seen.** The book never leaves the computer; no internet needed.

A teacher has the book but needs three questions out of it. I built this so that nobody has to take screenshots, trim them, name them and file them, one after the other. Drop the PDF into the window and it comes back as folders in the book’s own order: unit, test, 1.jpg, 2.jpg, 3.jpg. I trained the model that finds the questions myself; everything runs inside the Mac.

**How good is it?** With the new version, on six exam booklets it met for the first time, about 89 of every 100 questions came out whole and rightly numbered without anybody touching them. With the old version it was 24. A seal printed behind the text no longer stops it. Where the solution is printed under each question, the solution stays in the picture. The tables and all the failures: [TEST.md](TEST.md).

This is its public test. The app: [okulyazilimevi.com/otocropper](https://okulyazilimevi.com/otocropper/). The new version will be tried at a school first.

**Count it yourself**, on any computer, with [uv](https://docs.astral.sh/uv/):
```
git clone https://github.com/savastutumlu95/otocropper
cd otocropper/test
uv run tekrar.py --surum yeni4 --kume b
```
It fetches the booklets from their issuers, checks that they are the same files, builds the answer files again and counts the stored results.

## What may be used
The test (folder `test/`), the texts and the drawings: MIT licence. The app itself is not in this repository. The exam booklets are not mine and not here either; they belong to their issuers. For a paper: [CITATION.cff](CITATION.cff), or GitHub’s «Cite this repository».

---
[Savaş Tutumlu](https://savastutumlu.com), İstanbul · savas@stratagem-systems.com
I build with coding agents (Claude Code, Codex): I decide, I check, and I answer for the result.
