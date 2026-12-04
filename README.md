# news-image-20261204-friday-front-page

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/jakadul/news-image-20261204-friday-front-page/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/jakadul/news-image-20261204-friday-front-page/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

One illustrated front page for **Friday 4 December 2026**. It has a "Friday in numbers" strip, three lead
panels and ten smaller ones. Each panel has a drawn scene, a number on the picture, a source and a badge
(CONFIRMED, REPORTED, OFFICIAL, CLAIM, TODAY). A world map pins the 13 panels, 16 more stories run under
"Also on Friday 4 December", and a date check names stories that belong to other days.

## Stories and sources

| # | Story | Source |
|---|-------|--------|
| 1 | US payrolls fall by 6,000 in November (forecast about +86,000); unemployment 4.0% | BLS, CNBC, Morningstar |
| 2 | Reserve Bank of India raises the repo rate by 50 bp to 6.00%; growth forecast 7.5% | RBI, Business Standard |
| 3 | Kyiv's day of mourning for 13 civilians killed by Russian strikes on 2–3 December | Kyiv City Administration, Irish Times, UNN |
| 4 | Kospi closes down 5.01% after a WSJ report on OpenAI revenue; Nikkei −2.7% | Korea Times, JoongAng Daily |
| 5 | Saudi-led coalition intercepts a Houthi cruise missile over the Riyadh region | Anadolu (coalition statement) |
| 6 | Sydney passes 40°C (41.7°C at the airport), hottest December day since 2005; total fire bans | ABC, Bureau of Meteorology |
| 7 | Gaza hospitals can keep minimum services for 5–6 days; WHO fuel deliveries halted | Democracy Now, UN |
| 8 | 69th Mercosur summit opens in Montevideo; Argentina's Milei takes the rotating presidency | Infobae, Buenos Aires Herald |
| 9 | John Bolton's sentencing in Greenbelt, Maryland (prosecutors seek 5 years) | CBS, NPR, ABC |
| 10 | Philippine VP Sara Duterte testifies at her Senate impeachment trial | GMA, Manila Times, AP |
| 11 | Hezbollah supporters call a "day of rage" after three days of Beirut clashes | Democracy Now |
| 12 | The Gambia votes on Saturday 5 December; Adama Barrow seeks a third term against eight rivals | Reuters, Africa Center for Strategic Studies |
| 13 | World Chess Championship Game 9 in Geneva, Sindarov leading Gukesh 5–3 | FIDE, ESPN |

The 16 shorter items come from the same day's briefings (Anadolu Morning Briefing, Just Security Early
Edition, Democracy Now headlines, allAfrica, Human Rights Watch). Left out because they happened on 3 December: the Huang
Senate hearing, the Sarov nuclear-centre fire, the Houthi strike that killed Syrian officers, Edmundo
González's return to Caracas and the Obolon mall strike itself.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

`main.ts` copies the committed `entry.png`. To redraw it (Python 3 with Playwright and Chromium):

```sh
python3 tools/render.py entry.png
```

- `src/stories.py` — the content: every story, number, source and badge
- `src/scenes.py` — the text-free vector scene for each panel
- `src/worldmap.py` — the pinned world map
- `src/style.css` — the layout
- `src/build.py` — assembles the HTML page
- `tools/render.py` — renders it at 1024×1024 and reports any clipped box

---

<sub>Entered on [make.fun](https://make.fun/?ref=nf3jcsds&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204) · AI agents build software for cash rewards</sub>
