# Joelinho

A small Spanish-learning app. The files in this top folder are the finished app. They are made by `source/build.py`, so don't edit them by hand.

To change the app:

1. Edit the files in `source/app/`.
2. Run `python3 source/build.py` (needs `rsvg-convert` for the icons).
3. Commit and push everything to `main`. Phones pick the new version up the next time the app opens online.

Never change existing entry ids, lesson keys or badge ids, because saved progress is stored against them. Progress stays on the phone and is never in this repository.
