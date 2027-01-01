# Joelinho

A small app for learning Spanish, Japanese, Arabic and Welsh. One setting changes the whole app from one to another. The files in this top folder are the finished app. They are made by `source/build.py`, so don't edit them by hand.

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

Welsh has three courses under one language: `cy` starts from nothing, `cy2` is for someone who can already hold a conversation, and `cy3` is for someone who wants every tense, harder grammar and richer words. The first two are in `source/cy/course.py` and `source/cy/extras.js`, and the third is in `course3.py` and `extras3.js` beside them. `sh source/cy/get-sources.sh` fetches what they're checked against, and then:

1. `python3 source/cy/make.py` looks up every word in two dictionaries, checks every first-letter change against the rules, and writes `cy.js` and `dict-cy.js`. It writes nothing if a check fails.
2. `python3 source/cy/make-voice.py` speaks every line with Bangor University's voice and packs the sound files, because phones have no Welsh voice. Run it whenever a line changes.

`source/app/welsh.js` works out the say-it line and the letter changes, `welsh-voice.js` plays the sound files, and `welsh-ear.js` is a small listener for “Say it back”, because phones can't listen to Welsh either. It was taught with computer voices by the scripts in `source/cy/ear`, and runs on the phone. The sound files are only fetched by people learning Welsh, and then kept on the phone.

Welsh sources: the CyTag word list from the CorCenCC project at Cardiff University, made from Eurfa by Kevin Donnelly (GPL 3, so `dict-cy.js` is GPL 3 too, see `source/cy/dict-cy-LICENSE.txt`), the Apertium Welsh and English dictionary (GPL 2), Common Voice sentences (CC0), Wiktionary's south Wales category, and the National Centre for Learning Welsh outline for the south. Voice: Piper with Bangor University's bu-tts recordings (CC BY 4.0).

## Testing

`python3 source/tests/test.py` plays the app the way a person would: every question, some whole lessons, and every screen on 12 phone sizes, in every language. Add `es`, `ja`, `ar`, `cy`, `cy2` or `cy3` for one.
