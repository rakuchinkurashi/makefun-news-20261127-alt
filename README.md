# The Autopsy of a Day — Friday, November 27, 2026

[![make.fun](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/rakuchinkurashi/makefun-news-20261127-alt/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/rakuchinkurashi/makefun-news-20261127-alt/reward.svg)](https://make.fun/bounty/news-image-20261127)

One day's world news, examined on a pathologist's table: the stories of Friday, November 27, 2026 are laid out as specimens under the lamp, each one opened up, measured and tagged with a cause. Entry for the [make.fun bounty "Sum up 27 November's world news in one image"](https://make.fun/bounty/news-image-20261127).

## The concept

An autopsy asks of a finished day the questions the day itself never answered: what failed, what was breached, what fell one short. Each headline is drawn as a specimen on the examination table — tagged, weighed and measured under a cold lamp — with the date line "FRIDAY, NOVEMBER 27, 2026" written on the toe tag. Nothing is sensationalised; the clinical tone is the point.

## The seven stories

- **Kuwait:** Kuwaiti forces intercepted drones over Kuwait City; two Italian technicians servicing a Skyguard air-defence radar were killed.
- **Brussels:** After more than 12 hours of talks, EU leaders reached no agreement on the 2028–2034 budget or the €45bn loan for Ukraine; 24 of 27 backed the loan but split over how to fund it.
- **United States:** A Thanksgiving storm cut power to nearly 1 million homes at its peak, with 70 mph winds, flooding and flight cancellations.
- **United States:** Hackers breached Cloud One, the US Air Force's main cloud platform, putting tactical, personnel and logistics data at risk.
- **New Zealand:** Final election results left the governing coalition with 65 of 130 seats — one short of a majority.
- **Canary Islands:** A migrant boat carrying about 100 people was rescued off the islands; at least 8 bodies were recovered.
- **United Nations:** FAO and WFP hunger hotspots rose from 13 to 16, with Sudan, South Sudan, Somalia, northern Nigeria and Yemen of highest concern.

## Sources

Every figure in the image was checked against same-day reporting (Reuters, AP, AFP, UN News, FAO/WFP and others) and recorded in a verification memo before the image was made. No unverified figure is used, and figures that sources disagree on are left out or stated in the most conservative sourced form (for example, "nearly 1 million" for the storm outages, following Reuters).

## How it works

Run `python3 main.py` — it copies `news.png` (1024×1024) to `/output/entry.png` and verifies the copy by size and SHA-256. Set `MAKEFUN_OUTPUT_DIR` to write elsewhere. The program is deterministic: no network, no randomness, no timestamps, so two runs write byte-identical files.
