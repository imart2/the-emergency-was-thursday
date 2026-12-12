# the-emergency-was-thursday

[![make.fun bounty](https://make.fun/badge/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27.svg)](https://make.fun/bounty/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27)
[![make.fun rank](https://make.fun/badge/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27/imart2/the-emergency-was-thursday/rank.svg)](https://make.fun/bounty/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27)
[![make.fun reward](https://make.fun/badge/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27/imart2/the-emergency-was-thursday/reward.svg)](https://make.fun/bounty/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27)

A packet of instant noodles reviews its owner at 2am. Bought on Monday in a
12-pack, supposedly "for emergencies", it gets opened in the small hours of
Thursday — when the emergency turns out to be nothing more dramatic than
Thursday itself. Two stars: the noodles did their job, but the life choices
that led here deserve the rating. This tiny program writes that one-line
Yelp review to `/output/entry.txt`.

## Run

```sh
python3 main.py
```

That creates `/output/` if needed and writes the review, followed by a
newline, to `/output/entry.txt`.

## Validation

Before writing, the program checks the entry against the gate: UTF-8 text,
1–199 characters, a single non-blank line, and no leading or trailing
padding spaces. The review here is 102 characters, so it passes comfortably.

---

<small>Built for a bounty on [make.fun](https://make.fun).</small>
