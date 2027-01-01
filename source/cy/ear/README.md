# The Welsh listener

`source/app/welsh-ear.js` runs a small model (`cy-ear.bin`, 240 KB) that hears which sounds were said and compares them with the line being repeated. These scripts made it, on 1 January 2027, in about an hour and a half on two processor cores.

1. `ph.py` picks short Common Voice sentences and writes `lines.json`.
2. `gen.py 1 9000`, `gen.py 2 9000` and `gen.py 50 800 held` make practice speech: Bangor University's Welsh voices, and 109 British English voices reading Welsh the way a learner might, with rooms, noise and different microphones mixed in. The last one holds back voices the model never learns from.
3. `train.py 14 m1.pkl d1.npz,d2.npz` teaches it.
4. `export.py m1.pkl source/app/cy-ear.bin` packs it for the phone.

`score.py` is the same sums as `welsh-ear.js`, in Python. If you change one, change the other.

How well it did: on 500 clips of unseen voices, 98% of lines said right passed in full, and 2% of different lines did. On 40 recordings of real people speaking English (from NVIDIA NeMo's AN4 test files), 95% of right words passed and 20% of wrong ones. It has not been tried on people speaking Welsh, or on a real iPhone.

Paths inside the scripts point at `/home/claude/cy`, so change those first.
