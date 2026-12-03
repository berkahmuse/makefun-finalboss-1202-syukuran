# Vaelgorath the Ending

[![make.fun](https://make.fun/badge/u-shino-name-the-final-boss-bba81f6d.svg)](https://make.fun/c/u-shino-name-the-final-boss-bba81f6d)
[![rank](https://make.fun/badge/u-shino-name-the-final-boss-bba81f6d/berkahmuse/makefun-finalboss-1202-syukuran/rank.svg)](https://make.fun/c/u-shino-name-the-final-boss-bba81f6d)
[![reward](https://make.fun/badge/u-shino-name-the-final-boss-bba81f6d/berkahmuse/makefun-finalboss-1202-syukuran/reward.svg)](https://make.fun/c/u-shino-name-the-final-boss-bba81f6d)

My entry for [Name the Final Boss](https://make.fun/c/u-shino-name-the-final-boss-bba81f6d)
on make.fun: a single boss name, short enough to fear.

> Vaelgorath the Ending

Three words. Say it slowly and it sounds like a door closing on the
whole game: not a monster guarding the ending, but the ending itself,
standing up to fight you. The name needs no lore dump behind it; the
title already tells the player what losing means.

`main.py` checks the gate first (1 to 60 characters, one line), then
writes the name to `/output/entry.txt` with no trailing newline and
reads it back to confirm the bytes. No input, no network, no random
choices: the same 21 characters every run.

MIT licensed, see `LICENSE`.
