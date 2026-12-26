# Master Investor

A free app that teaches investing from a first index fund to how quants work: valuing a company, where to get data,
portfolio risk, trading, factor models, backtesting and option pricing. Short lessons end with hide-and-reveal
question cards (answer in your head, press Reveal, mark Got it / Not yet), reviewed on a spaced-repetition schedule.
For beginners and advanced traders alike. Built on [Anvil](https://anvil.works) as native Anvil Forms (Python + HTML
templates, a layout, custom components, RepeatingPanels). Look: white like a spreadsheet, green like money.

- **App repo:** github.com/arkulinskis/master-investor (branch `master`). Anvil pulls `master`.
- **Live:** https://masterinvestor.yourupskill.com

## What it does

**Learning (open to everyone, no account needed)**
- **11 tracks, 67 lessons, 603 cards, 100 worked examples**, Beginner to Pro: Foundations, Reading a company, Valuing a
  company, Markets and instruments, Macro and the economy, Portfolio and risk, Investing in the real world (ETFs in depth,
  tax-sheltered accounts in the US/Canada/UK as of November 2026, bond ladders and credit, REITs, crypto risks,
  behavioural finance), Trading, The quant's world, Data and tools, Advanced deep dives (option Greeks, spreads and
  implied volatility, earnings calls, stress tests, multiple testing and backtest overfitting, a capstone company case).
  Expanded 2026-11-28: every lesson has 9 cards, and 33 lessons carry a second worked example.
- **Lessons** (`#lesson/<id>`): markdown text with formulas, a worked example with fictional numbers (many lessons have a second one), key terms,
  a link to the matching calculator, "Go further" links, previous / next lesson, and **Share lesson** (the phone's
  share sheet, else the link is copied) pointing at the lesson's public page.
- **Public lesson pages** (`/lessons`, `/lessons/<id>`, server_code/LessonPages.py): every lesson as plain HTML for
  search engines, AI assistants and shared links (summary, text, worked example, terms, the cards as `<details>`
  reveals that work without JavaScript, "Practise these cards in the app"), LearningResource JSON-LD, all in the sitemap.
- **Hide-and-reveal cards** under every lesson: Reveal answer, then Got it / Not yet; "Reveal all" for a quick read.
- **Learn** (`#learn`): track cards with a level filter, lesson search (title, text and terms), continue-where-you-left-off.
- **Track** pages (`#track/<id>`): the lessons as a spreadsheet-style sheet, Start / Continue, Practise this track.
- **Practice** (`#practice`): one card at a time, keys Space / 1 / 2; decks: due for review (members), mixed,
  by level, by track, by lesson, saved lessons, a **12-card placement check** that recommends where to start, and the
  **Hype check** deck (lesson `spotting-hype`: 9 made-up social posts, the reveal names the red flags).
  "Not yet" cards come back once at the end; the end screen lists the misses with answers.
- **The Lab** (`#lab`), decide first, then see; no account needed:
  - **Ten years, one decision a year** (`#sim`, server_code/Sim.py): live through a real, unnamed US decade. Each January:
    the news, how you feel, one of four moves. At the end the decade's name, what every click cost against doing nothing
    (the lines add up to the whole gap), feelings against the market, buying power, sources and the method. Six decades,
    two free. Members' runs are kept (`sim_runs`); a guest's run waits in the browser and is saved at sign-up.
  - **Ledger walk** (theme/assets/mi-nd.js, Components/LedgerWalk): the run in 3D, one ledger sheet = a fixed amount, two
    rows of stacks (yours, did nothing), the gap in highlighter yellow; exact numbers and year buttons under it. On the
    landing page (example player), in the simulator and on Today (last run).
  - **Spot the bad backtest** (`#backtests`, Backtests.py): eight tests, seven with a flaw that is really in the code shown;
    the honest version runs on the same data. Four free.
  - **Read a fund page** (`#fund-page`), **One chart a week** (`#chart`, 20 charts, changes every Monday), **Beliefs, tested**
    (`#myths`, 12 claims, also public at `/myths/<id>`), **TFSA, RRSP, FHSA** (`#canada`, CRA pages checked 2026-12-26):
    all through Reveal.py, which sends an answer only after a pick.
  - **My investing plan** (`#plan`) and **Questions for an adviser** (`#advisor`): printable, kept in the browser only.
  - **Course for an investment club** (`#club`): six weekly hours with Ticker Desk exercises, leader notes, handouts.
- **Education-only wording** in one place (Components/EduNote). Who reviewed it shows only after an admin records a real
  review (Admin, Wording).
- **Calculators** (`#tools/<calc>`, nine; "Copy a link" puts the numbers in the address): the **Fee microscope** (two fees,
  a guess first, the final amount as 100 squares), compound growth with a yearly fee box (lost to fees, value with no fees, dashed
  no-fee line), DCF with a year-by-year table and a sensitivity grid,
  bond price + duration (price/yield curve), option payoff at expiry (chart), Sharpe / Sortino / drawdown from a
  return list (equity curve), position size from a stop, Kelly fraction (growth curve), and the **crash rehearsal**
  (`#tools/crash`): real US yearly returns 1928 to 2025 (Aswath Damodaran, NYU Stern, as published, in
  client_code/history_data.py), a start year, years, stock/bond split (rebalanced yearly) and amount; the chart stops
  at the low point and asks Hold or Move to cash, then reveals kept going vs T-bills after that year, the worst fall
  and the years to recover. Famous-fall presets and a random year.
- **Library** (`#library/<sources|repos|books>`): 38 data sources, 31 GitHub repositories (checked to exist), 18
  books; kind filter and search.
- **Glossary** (`#glossary`): every key term (A to Z, no duplicates), each linked to its lesson.

**Members (free account)**
- **Today** (`#home`): cards ready (due + new from finished lessons), next lesson, this week, streak,
  progress per track, saved lessons, and the last simulator run as a ledger walk. One next step on top.
- Mark lessons done, save for later; every graded card is scheduled (Leitner boxes: 1, 3, 7, 16, 35 days; box 5 =
  mastered; Not yet = back in 10 minutes). Reset my progress on the Profile page.

**Admin**: overview (people, lessons finished, cards reviewed, most finished lessons), users, older feedback, demo
learners (3 fictional learners with progress, removable).

**Lifetime access** ($29 once, server_code/lifetime_config.py): off until the App Secret `stripe_secret_key` is set, and accounts
from before that day keep everything. Unlocks four decades, four backtest cases and the club pack for weeks 3 to 6.

**Landing**: the hero is the ledger walk of an example player; below it a small spreadsheet DCF (Harbour Mills) whose answer cell stays hidden until the visitor
presses Reveal (49.95 a share, matching the DCF calculator's defaults); the Watch section (pitch video, loads from
YouTube only on play); the tracks as a ledger; three live cards; FAQ.

## Setting it up in Anvil (once)

1. Anvil editor: **Create app → Clone from GitHub**, paste `https://github.com/arkulinskis/master-investor`.
2. Check the **Users** service (email + password, Continue with Google, sign-up on).
3. Accept the **Schema Mismatch** alert with **"The schema of the source code is correct"**.
4. Run it, sign up with the admin email first, then **Publish**.

<!-- libraries:start -->
## Libraries and outside services

What this project uses besides its own code. Generated by `APP_MAKER/tools/libraries.py`; to change it, edit `APP_MAKER/libraries/catalog.py` and re-run the script.

| Name | How it gets in | Used here for |
|---|---|---|
| [YouTube embeds](https://developers.google.com/youtube/player_parameters) | Outside web service | Plays a YouTube video inside the page (the privacy-friendlier youtube-nocookie address). |
| [Google Fonts](https://fonts.google.com) | Loaded from a CDN | Hanken Grotesk, IBM Plex Mono, Newsreader |

**Built into the browser:** localStorage.

**Anvil platform:** Anvil, Anvil Data Tables, Anvil Email, Anvil JS bridge (anvil.js), Anvil Secrets, Anvil Users, Anvil Google service, Anvil HTTP, Anvil timezones (anvil.tz).

**Build and test tools (not shipped):** axe-core, Node.js, Headless Chrome (DevTools Protocol), PyYAML.

<!-- libraries:end -->

## Working on it

See `.claude/skills/masterinvestor/SKILL.md`. In short:

```
python -I tools/content_check.py         # the curriculum's schema and house style -> CONTENT OK
python tools/check.py                    # Anvil's validator, JS syntax, asset hashes, server tests -> ALL CHECKS PASSED
python -I tools/ui_test.py               # the real app in the Anvil App Server (Docker) driven by headless Chrome
python -I tools/ui_test.py --shots DIR   # + screenshots of every page (desktop/phone, light/dark, guest/member)
git push origin master                   # deploy
```

## Project layout

```
client_code/    startup.py, router.py, state.py, auth.py, legal.py, calc.py (calculator helpers)
                Layouts/Shell; Pages/ Landing Auth Home Learn Track Lesson Practice Tools Library Glossary Profile Admin
                Components/ LineChart (wraps mi-chart.js) LedgerWalk (mi-nd.js) CommitQ EduNote SheetHero; Calcs/ 9 calculator Forms
                Items/ TrackCard LessonRow RevealCard TermRow LinkRow LibItem TrackProgress DayBar LedgerRow SheetRow ...
server_code/    market_data.py (yearly returns 1928 to 2025), Sim + sim_data, Backtests, Reveal + quiz_*.py, Extras + club_data,
                Curriculum.py (tracks/lessons/glossary/library/search), Study.py (progress, reviews, decks, Today),
                tr_*.py (the curriculum, one file per track), lib_data.py (library), Accounts, Admin, DemoData,
                Feedback, SchemaCheck, KeepAlive, legal_server, common
theme/assets/   app.css (tokens + skin), ndmi.css (Lab, hero, Today), mi-nd.js (3D), mi-chart.js (SVG charts), icons.css (generated), app-kit.js, theme.css (spinner)
tools/          content_check.py + CONTENT_BRIEF.md, check.py, assets.py, ui_test.py + ui/, testing/
```
