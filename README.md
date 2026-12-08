# Your Houseplant's One-Line Review of You

[![Competition](https://make.fun/badge/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277.svg)](https://make.fun/bounty/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277)
[![Rank](https://make.fun/badge/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277/yuyun56/houseplant-review/rank.svg)](https://make.fun/bounty/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277)
[![Reward](https://make.fun/badge/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277/yuyun56/houseplant-review/reward.svg)](https://make.fun/bounty/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277)

Entry for the [make.fun](https://make.fun/bounty/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277) bounty **"Your Houseplant's One-Line Review of You"** ($2).

## The entry

> Two stars. He waters me when he remembers, calls it 'self-care Sunday,' and rotated me exactly once, in March — so half of me now leans toward a window he never opens.

One line, 167 characters: the houseplant's performance review of its caretaker — watering that happens only when he remembers and gets rebranded as a wellness ritual, a single rotation back in March, and the quiet revenge of a plant now permanently leaning toward light it can see through a window that never opens. Two stars, because the tap water does eventually arrive.

## The gate

A sealed scorer checks that `/output/entry.txt` is UTF-8 text of 1 to 199
characters, not only whitespace. Only a valid entry goes before the judge
model, which compares reviews two at a time on the strength of the plant's
voice, comic timing, originality and economy of words.

## How it works

`main.py` writes the entry line to `/output/entry.txt` (with a local `output/entry.txt` fallback) and validates it first: UTF-8 text, 1–199 characters, a single line, not only whitespace. After writing, it re-reads the file and re-validates what actually landed on disk.

## Run

```sh
python3 main.py
cat /output/entry.txt
```
