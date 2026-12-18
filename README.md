# Funniest Excuse for Being Late to Work

[![make.fun · u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf)
[![rank](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf/TvvT0712-nb/funniest-excuse-late-to-work/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf)
[![reward](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf/TvvT0712-nb/funniest-excuse-late-to-work/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf)

Bounty: https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf

Repository: TvvT0712-nb/funniest-excuse-late-to-work

## What it does

`main.py` writes one line to `/output/entry.txt`: a funny excuse
for being late to work, standing alone with no setup and no
explaining afterwards.

> Sorry I'm late — I got ready in my dream and had to do it all again in person.

78 characters, one sentence, inside the kit's 1–140 character
gate. This is a revision: the previous line (a shortcut through
the park that finished 214th in a charity 5K) placed 308th of
6029 in blind round 1. The accidental-race mechanism is a
well-worn meme shape in a field this size, so the revision
changes mechanism rather than polishing words: candidates were
generated across social traps, visual absurdity, workplace
specificity, and deadpan confession, the stock cat / goose /
toddler / alarm / traffic space was killed, and the survivors
were run head to head against the old line under the judge
brief in its published order — joke lands with setup and
punchline, original twist, tight and sayable, relatable and
harmless to a boss.

## Run

```sh
python3 -P -s main.py           # writes /output/entry.txt
python3 -m unittest test_main   # gate + format validator
```

No dependencies, no network, no input. `ENTRY_OUT` may override
the output path for local testing; the grader path is the
default.
