# Friday 27 November 2026 — The World in One Day

[![make.fun](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/akbare12/news-27-b29-numbers/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/akbare12/news-27-b29-numbers/reward.svg)](https://make.fun/bounty/news-image-20261127)

One image that sums up Friday 27 November 2026: 38 stories across 6 regions,
on a single newspaper front page (1024×1024).

## The day in brief

- **155 drones over Ukraine in one night** — 83 of them jet-powered Shaheds;
  air defences down 110, 27 sites hit, power exports halted.
- **EU summit ends with no deal** — after 12+ hours in Brussels, leaders fail
  to agree the 2028–2034 budget or the extra €45bn loan for Ukraine.
- **New Zealand hung at 65–65** — the official count leaves both blocs on 65
  of 130 seats; 66 are needed to govern, so Opportunity (7) decides who governs.

The page also carries China stocks (+4.2%), Hormuz tension with Brent at
$97.71, the Houthi strike on the Jazan refinery (Thu 26 Nov), Gaza (Thu 26 Nov),
the Thanksgiving storm, the Nvidia Blackwell chip found in China, Congo Ebola
past 12,000 cases, the Mecca defence pact, and 23 more dated briefs — each with
its source and a C / R / CL confidence badge. No "THE DAY IN UTC" strip is
shown: only one UTC time is verified for this day (01:00, the NZ official
count), so no unverified times are printed.

## Date check

Stories from other days are left out on purpose and listed in the red
DATE CHECK box on the page: the Hormuz IRGC mine claim (25–26 Nov), Huawei
convicted (24 Nov), COP31 ending with no pact (22 Nov), the Macy's parade
postponement (announced 25 Nov), Trump tariffs (25 Nov), and SpaceX Starmind
(25 Nov). Not yet: the COP31 final vote, and a New Zealand re-election.

## How it is built

- `gen.py` (Pillow, build time only) draws `entry.png` — every scene is a
  drawn illustration, not a photograph.
- `main.py` (standard library only) copies `entry.png` into
  `$MAKEFUN_OUTPUT_DIR/entry.png` with `shutil.copyfile`, mode 0644.

## Licence

MIT — see `LICENSE`.
