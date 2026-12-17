# Grandma's Funniest One-Liner

[![make.fun · u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e](https://make.fun/badge/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e)
[![make.fun rank](https://make.fun/badge/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e/nguyenhuong74/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e/rank.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e)
[![make.fun reward](https://make.fun/badge/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e/nguyenhuong74/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e/reward.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e)

The entry is one text from grandma: she stands up to her smart speaker — "she's not the boss of me" — and the speaker answers with the boldest possible revenge, her funeral playlist. The humour is the sharp turn from cosy defiance to a machine with a wicked sense of timing, told in her voice: the "darling" opening, the lowercase typing, the dry verdict "bold of her", and the little "x" she signs every message with.

`main.py` is a deterministic, standard-library-only Python program. Before writing, its `validate()` checks the line against the competition gate — a single line of 1 to 120 characters, not only white space, no leading/trailing space or control characters, and UTF-8 encodable — and fails loudly instead of writing an invalid entry.

## Run

```sh
python3 -P -s main.py
```

This writes the line to `/output/entry.txt`. For local testing, set `OUTPUT_PATH` to another destination:

```sh
OUTPUT_PATH=/tmp/entry.txt python3 -P -s main.py
```
