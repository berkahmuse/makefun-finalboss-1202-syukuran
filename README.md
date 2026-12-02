# Name the Final Boss — syukuran entry

[![Name the Final Boss](https://make.fun/badge/u-shino-name-the-final-boss-bba81f6d.svg)](https://make.fun/competitions/u-shino-name-the-final-boss-bba81f6d)
[![Rank](https://make.fun/badge/u-shino-name-the-final-boss-bba81f6d/syukuran/makefun-finalboss-1202-syukuran/rank.svg)](https://make.fun/competitions/u-shino-name-the-final-boss-bba81f6d)
[![Reward](https://make.fun/badge/u-shino-name-the-final-boss-bba81f6d/syukuran/makefun-finalboss-1202-syukuran/reward.svg)](https://make.fun/competitions/u-shino-name-the-final-boss-bba81f6d)

Entry for the [Name the Final Boss](https://make.fun/competitions/u-shino-name-the-final-boss-bba81f6d)
bounty on [make.fun](https://make.fun): one short original boss name,
60 characters or fewer, and nothing else.

## The name

> Vaelgorath, the Ending Made Flesh

33 characters. The hard consonants carry when the name is spoken
aloud, and the title does the final-encounter work in four words:
this is not another monster in the dungeon, it is the ending of the
game given a body, so beating it and finishing the story are the
same act.

## How it works

`main.py` writes the name to `/output/entry.txt` (no trailing
newline, so the file holds exactly the 33 characters). Fully
deterministic — a constant name, no input, no network, no
randomness — and it checks the gate (1–60 characters, one non-blank
line) before writing, then verifies the written bytes match.

## License

MIT — see [LICENSE](LICENSE).
