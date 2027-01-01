# Joelinho

A small app for learning Spanish and Japanese. One setting changes the whole app from one to the other. The files in this top folder are the finished app. They are made by `source/build.py`, so don't edit them by hand.

To change the app:

1. Edit the files in `source/app/`.
2. Run `python3 source/build.py` (needs `rsvg-convert` for the icons).
3. Commit and push everything to `main`. Phones pick the new version up the next time the app opens online.

Never change existing entry ids, lesson keys or badge ids, because saved progress is stored against them. Progress stays on the phone and is never in this repository.

## Languages

Every screen is shared. What changes between languages is in `source/app/lang.js`, and each language has its own word files. Japanese is written in `source/ja/course.py` and `source/ja/extras.js`; `source/ja/make.py` checks it against dictionaries and writes `ja.js`, `kana.js` and `dict-ja.js`.

Japanese sources: JMdict (EDRDG, CC BY-SA 4.0), KanjiVG (Ulrich Apel, CC BY-SA 3.0), Irodori (the Japan Foundation) for the order of the grammar.
