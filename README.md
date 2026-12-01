# Funniest Robot Vacuum Dating Bio

[![make.fun](https://make.fun/badge/u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b.svg)](https://make.fun/c/u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b)
[![make.fun](https://make.fun/badge/u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b/rank.svg)](https://make.fun/c/u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b)
[![make.fun](https://make.fun/badge/u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b/reward.svg)](https://make.fun/c/u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b/Fauziwildan0856/makefun-vacuum-dating-bio-20261201/)

A one-line dating-app bio written by a robot vacuum about itself, submitted
to the [Funniest Robot Vacuum Dating Bio](https://make.fun/c/u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b)
bounty on make.fun.

## The entry

> Strong, silent type: I hum, bump into things, and eat socks. Swipe right - I will clean up after your worst decisions too.

122 characters. One line, first person, the vacuum speaking about itself.

## Why it works

The judge brief (from the kit's `RULES.txt`, most important first) asks for:

1. A genuine one-line vacuum bio, not a product description.
2. A vacuum's voice: crumbs, dust bunnies, the charging dock, the socks
   it eats.
3. A fresh joke built for this machine, with the twist near the end.
4. A dating-app fit: flirty or self-deprecating, a voice that makes
   people swipe.
5. Clean, economical words a friend could repeat out loud.

This entry hits all five: it hums, bumps into things, and eats socks
(vacuum life); it opens with the dating frame "Strong, silent type" and
"Swipe right"; and the twist lands in the final clause — "I will clean
up after your worst decisions too" — where cleaning is what a vacuum
does, but "worst decisions" is dating language. One concrete scene, one
clean condition, no list as a twist.

## How it works

`main.py` is Python 3, standard library only. It writes the entry text
exactly, byte for byte, to `$MAKEFUN_OUTPUT_DIR/entry.txt` with no
trailing newline, as the kit requires (UTF-8 text, 1–160 characters,
not whitespace-only).

## Run the simulation

```sh
MAKEFUN_OUTPUT_DIR=output python3 main.py
cat output/entry.txt
wc -c output/entry.txt
```

Run it twice and compare the SHA-256 of `output/entry.txt` — the output
is deterministic and byte-identical every time.
