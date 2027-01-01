# Joelinho

A small app for learning Spanish, Japanese and Arabic. One setting changes the whole app from one to another. The files in this top folder are the finished app. They are made by `source/build.py`, so don't edit them by hand.

To change the app:

1. Edit the files in `source/app/`.
2. Run `python3 source/build.py` (needs `rsvg-convert` for the icons).
3. Commit and push everything to `main`. Phones pick the new version up the next time the app opens online.

Never change existing entry ids, lesson keys or badge ids, because saved progress is stored against them. Progress stays on the phone and is never in this repository.

## Languages

Every screen is shared. What changes between languages is in `source/app/lang.js`, and each language has its own word files. Japanese is written in `source/ja/course.py` and `source/ja/extras.js`; `source/ja/make.py` checks it against dictionaries and writes `ja.js`, `kana.js` and `dict-ja.js`.

Japanese sources: JMdict (EDRDG, CC BY-SA 4.0), KanjiVG (Ulrich Apel, CC BY-SA 3.0), Irodori (the Japan Foundation) for the order of the grammar.

Arabic works the same way: `source/ar/course.py` and `source/ar/extras.js` are written by hand, and `python3 source/ar/make.py` checks every word and writes `ar.js` and `dict-ar.js`. It won't write anything if a check fails. Run `sh source/ar/get-sources.sh` once first to fetch what it checks against. `source/app/arabic.js` works out the spelling in our letters and the say-it line from the vowel marks.

Arabic sources: English Wiktionary as packed by Langle (CC BY-SA 4.0), Buckwalter's dictionary through pyaramorph, and for Moroccan the Darija Open Dataset (CC BY-NC 4.0), the Peace Corps Morocco textbook and Omniglot. The Moroccan ones are only used for checking, and nothing is copied from them.

## Testing

`python3 source/tests/test.py` plays the app the way a person would: every question, some whole lessons, and every screen on 12 phone sizes, in all three languages. Add `es`, `ja` or `ar` for one language.
