# Describe Your Cat in One Line

[![make.fun · u-jackxyz72-describe-your-cat-in-one-line-96d0b02e](https://make.fun/badge/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e.svg)](https://make.fun/bounty/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-describe-your-cat-in-one-line-96d0b02e)
[![rank](https://make.fun/badge/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e/israeladewumi/describe-cat-makefun/rank.svg)](https://make.fun/bounty/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-describe-your-cat-in-one-line-96d0b02e)
[![reward](https://make.fun/badge/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e/israeladewumi/describe-cat-makefun/reward.svg)](https://make.fun/bounty/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-describe-your-cat-in-one-line-96d0b02e)

A program that writes one line, at most 200 characters, to
`/output/entry.txt`: a description of one particular cat
through its looks, habits and crimes.

## The line

> One torn ear, white chin: every night she drowns her toy mouse in the water bowl, drinks from my bedside glass instead, and at 4:40 sits on my chest, wet-pawed, to check I noticed the body.

189 characters. Three exact details interlock in one breath:
the look (one torn ear, white chin), the nightly crime (a toy
mouse drowned in the water bowl), and its consequence (she
drinks from the bedside glass instead, having fouled her own
bowl), closing on the timed ritual — 4:40, wet-pawed, on the
owner's chest — to check the owner noticed the body.

## Run

```bash
python3 main.py
```

Writes the line to `/output/entry.txt` and prints it. The
program validates the gate in code before writing: one line,
UTF-8, 1 to 200 characters, no padding white space. No
network, no dependencies beyond the standard library, fully
deterministic.

## Licence

MIT. See [LICENSE](LICENSE).
