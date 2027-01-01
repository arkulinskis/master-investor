---
name: masterinvestor
description: Context, workflow and recipes for Master Investor (folder master-investor), the user's Anvil app built as native Anvil Forms (Python + HTML templates, a layout, custom components, RepeatingPanels). A free investing course (beginner to quant) with hide-and-reveal spaced-repetition cards, calculators, a data/GitHub library and a glossary. Load this before any feature request, bug fix, restyle, content change or deploy for this app.
---

# Master Investor: working on the app

**What it is:** a free learning app for investing, from first-time savers to working traders. Core loop: read a short
lesson -> answer its cards in your head -> Reveal -> Got it / Not yet -> cards come back on a spaced-repetition schedule.
Areas: Learn (11 tracks, 67 lessons, 603 cards, 100 worked examples), Practice (decks + placement check + Hype check), the Lab (simulator, backtests, fund page, weekly chart, myths, Canada, plan, adviser list, club; README lists them), Calculators (9, incl.
the crash rehearsal), public lesson pages (/lessons), Library (data
sources, GitHub repos, books), Glossary, Today (member dashboard). Everything but progress-saving works for guests.

**Where it lives:**
- Folder `C:\Users\arkvi\Documents\CLAUDE\master-investor\` = the git clone of **github.com/arkulinskis/master-investor**, branch `master`.
  "git" layout: the folder *is* the Anvil app. Anvil pulls master; pushing is the deploy. Live: https://masterinvestor.yourupskill.com (editor: https://anvil.works/build/apps/YPLTPBVTOLKJQXH2).
- Made from `C:\Users\arkvi\Documents\CLAUDE\APP_MAKER\template-forms` (native Anvil Forms, Nov 2026). Anvil's own agent
  skills describe the same model: `client-forms`, `data-models`, `server-code`, `client-modules`, `anvil-yaml`
  (github.com/anvil-works/anvil-agent-references; see APP_MAKER/ANVIL_NOTES.md, "Native Anvil Forms").
- **README.md** lists every feature. Keep it up to date.

**What the user wants:** "white like a spreadsheet and green like money"; teach everything from valuing a company and
where to get data to what quants do, for beginners AND advanced traders; clear explanations; testing by hiding the
answer until the person reveals it (their favourite); GitHub repositories for trading/investing. Design: white sheet,
gridlines (`--c-grid`), money green `#0b7a3e` (dark `#45c27e`), highlighter yellow `--c-accent` for a marked cell;
Newsreader (headings, the financial press), Hanken Grotesk (body), IBM Plex Mono for cells/formulas/numbers only;
radius 8/5 px, flat sheets with light shadows; motifs: formula bar with "fx", row numbers, cell references. Claude assumes
details and builds; Claude deploys. Mobile-first: every page must fit 390 px. Light and dark.

## Workflow for any change

1. `git pull --ff-only` (Anvil commits "Edited ..." when the user changes something in the IDE; read those commits).
2. Edit: a page's template and Python side by side (`client_code/Pages/X/form_template.html` + `__init__.py`).
3. `python tools/check.py` (no -I) -> **ALL CHECKS PASSED**: Anvil's validator (`anvil validate`, type-checks every
   template and Python file against Anvil's API), JS syntax, asset hashes (`tools/assets.py`), server tests.
   Needs the Anvil CLI once: `npm install -g @anvil-works/anvil-cli`.
4. `python -I tools/ui_test.py` (Docker Desktop running) -> **ALL UI TESTS PASSED**: the folder runs as-is in the
   open-source Anvil App Server (container `masterinvestor-dev`) and headless Chrome walks tools/ui/flow.js, phone.js
   (true 390 px, no sideways scroll), admin.js and a11y.js (axe-core WCAG 2.2 AA on every page, light + dark, plus
   keyboard checks). Client edits show on reload; server edits need `--restart`. `--only a11y.js` runs one script.
   `--shots DIR` = screenshots of every page, desktop + phone, light + dark, guest + member: Read them.
5. Commit only your files as arkulinskis with the Co-Authored-By line; `git push origin master`.
   New tables/columns: tell the user to accept the **Schema Mismatch** alert ("The schema of the source code is correct").

## Architecture

```
anvil.yaml                 startup: module `startup`; db_schema; services; head_html (fonts, Prepsto, theme assets with ?v=)
client_code/
  startup.py               get_me, Privacy & Terms kit, router.start()
  session_guard.py         expired server session -> quiet reload at the same address (start() first in startup.py);
                           server_code/KeepAlive.py session_ping; test: python -I tools/session_test.py
  router.py                PAGES (who may open each page), NAV (main menu), _form (page -> Form), go/href/replace
  state.py                 me(), call() (expected {"ok": False} -> toast + None), toast(), store, set_attr, dates
  auth.py                  sign in / up / reset / Continue with Google / sign out
  legal.py                 Privacy & Terms (installed from APP_MAKER/legal-kit; don't edit here)
  Layouts/Shell            header + account menu + footer + phone tab bar; slot "content"; refresh(page)
  Pages/                   Landing, Auth, Home (EXAMPLE), Profile, Admin (overview, feedback, users, demo data)
  Components/              custom components (Initials = the example); wrap any JS engine here
  Items/                   RepeatingPanel item templates: NavLink, ItemCard (EXAMPLE), FeedbackRow, UserRow
  Dialogs/                 dialog Forms for alert(): AddItem (EXAMPLE)
server_code/               common.py (C.*), Accounts, Admin, DemoData, Feedback, ExampleItems (EXAMPLE), SchemaCheck
theme/assets/              app.css (tokens + pages + the role layer), icons.css (generated), app-kit.js, theme.css
                           (loading spinner), icon.svg + PNGs (tools/make_icons.py)
tools/                     check.py, assets.py, build_icons.py, make_icons.py, ui_test.py + ui/, live/drive.mjs, testing/
```

## How things are done here

- **Page** = `client_code/Pages/X/` with `<anvil-form layout="Master_Investor.Layouts.Shell"><anvil-block slot="content">`
  and `class X(XTemplate)` taking `args=()` (the URL parts after `#x/`). Register it in router.py: `PAGES`, `_form`,
  and `NAV` if it belongs in the menu (max 4). Add its address to tools/ui/phone.js and its journey to flow.js.
- **The layout is reused between pages** (open_form keeps the Shell when the layout matches): anything in the Shell
  that depends on the user or the page goes in `Shell.refresh(page)`.
- **Navigation** = plain `<a href="#page">`; in code `router.go("page", arg)`; build links with `router.href`.
- **Static copy** = plain HTML in the template. **Text that changes** = a `Label` (role for the look).
- **Actions** = Anvil `Button` + `@handle("name", "click")`, roles `["btn", "btn-primary", "ic-plus"]`. Button roles
  are aliases of `.ui-btn` in app.css: `btn-primary`, `btn-ghost`, `btn-danger` + `btn-solid`, `btn-sm`, `btn-lg`,
  `btn-icon`, `btn-block`. Icons: role `ic-<name>` on Buttons/Links, `<i class="ic ic-<name>">` in HTML
  (names in app-kit.js `UI.ICONS`; add one there and run tools/build_icons.py).
- **Inputs** = TextBox / TextArea / DropDown / CheckBox (styled by app.css through `.ui input`, `.ui textarea`).
  Read `.text` / `.selected_value` / `.checked`; `pressed_enter` for Enter.
- **Plain HTML that changes** = `anvil:name="x"`, then `self.x.visible`, `self.x.classes["on"] = ...`,
  `self.x.style[...]`; attributes with `state.set_attr(self.x, "href", ...)`. Native clicks:
  `anvil:on-dom:click="self.x_click"` + `def x_click(self, event)`.
- **Lists** = `RepeatingPanel` + an `Items/` Form; never build repeated HTML strings. Bind fields in the item template
  (`bind:text="self.item['title']"`). Grid/flex CSS goes on the panel's items container: `.anvil-role-<role> > div`.
  Item -> page: `self.parent.raise_event("x-something", ...)` + `panel.add_event_handler("x-something", ...)`.
  Role `contents` lets a panel's items join the surrounding grid.
- **Dialogs** = a Form in `Dialogs/`, `alert(Form(...), buttons=[], role="app-dialog")`; it closes itself with
  `self.raise_event("x-close-alert", value=...)`. Yes/no: `confirm(text, title=..., buttons=[("Cancel", False), ("Delete", True)])`.
- **Toasts** = `state.toast(msg, "ok" | "error")` (Anvil Notification with roles).
- **Server calls** = `state.call("fn", ...)` for normal flows (expected `{"ok": False, "error"}` -> toast, returns None);
  a page that shows a friendly state instead (not found, private) calls `anvil.server.call` and checks `ok` itself.
  Server functions: `@anvil.server.callable(require_user=True)`, `C.require_user()` / `C.require_admin()`, ownership
  checks, return plain dicts (`C.ok(...)` / `C.fail("...")`), never other people's emails. Tables are `client: none`.
- **JavaScript** only for engines Python is too slow for (canvas, SVG drawing, WebGL, audio, maps, PDF): put it in
  `theme/assets/<name>.js`, load it in head_html (then `python tools/assets.py`), wrap it in one Python module
  (`from anvil.js import window`) and/or a `Components/` custom component. Little Hero Books is the worked example.

- **Accessibility (WCAG 2.2 AA, the legal bar; 2026-11-04)**: tools/ui/a11y.js runs axe-core on every page (light +
  dark, guest + member) and fails on serious problems; add new pages to its PUBLIC/MEMBER lists. The rules:
  - Text colours reach 4.5:1 on every surface: check new tokens (`--c-faint`, `--c-accent` used as text, status
    colours on their `-soft` fills). Text on good/bad/warn fills is `var(--c-on-status)` (white light, ink dark).
  - Every field has a name: wrap it in `<label class="ui-field"><span>Caption</span>...</label>`, or
    `state.set_control_attr(box, "aria-label", "...")` when the caption isn't a label (set it AFTER `.items` on a
    DropDown: Anvil rebuilds the select). Name/email/phone/password get `autocomplete` (set_control_attr).
  - The page's title Label is a heading: `state.heading(label, 1)` (one per page; Labels render as divs).
  - Toggle buttons say they're on: `.ui-seg` buttons get aria-pressed from the "on" class automatically (app-kit.js);
    elsewhere `state.set_control_attr(btn, "aria-pressed", ...)`. Never `role="tablist"` without real tabs.
  - Messages that appear are read out: roles msg-error/msg-note get role alert/status automatically; other changing
    Labels: `state.live(label)`. Hidden text just for screen readers: Label role `sr`.
  - When a click redraws a RepeatingPanel, keep the keyboard's place: give the item's button a `data-key` and call
    `state.refocus(panel, key)` after the event (PlanPlate's Items/Chip). Buttons have no `.focus()`: `state.focus(btn)`.
  - Images: content images get real alt text (photos: their caption); decorative ones `alt=""`; a Button icon image
    is set to alt="" automatically. Hidden anti-spam fields: `tabindex=-1`, `autocomplete=off`.

- **Design kit (2026-11-05)**: `APP_MAKER/design/README.md` is the bar for every visual change (craft floor, the
  "AI-made" tells, motion rules, worst-case data). app.css carries its CSS between `design-kit:start/end` (easing and
  duration tokens, browser surfaces, text wrapping, press feedback, gentle reduced motion): every transition uses
  `--ease-*` / `--dur-*`, no `ease-in`, no `transition: all`, no eyebrow labels, no gradient text. Checks:
  `python -I APP_MAKER/tools/design_check.py masterinvestor` (source; check.py prints its summary) and tools/ui/design.js
  (rendered, desktop + phone, inside ui_test.py; add new pages to its PUBLIC/MEMBER). Deliberate exceptions:
  `design-ok: <rule>` comment on the line.

## This app's pieces

- **The Lab (New Dawn, 2026-12-26).** Rules: commit first, then see, and the answer stays on the server until the pick
  (`Reveal.commit`, `Backtests.commit_backtest`, `Sim.sim_state` tells only what is known so far). Every figure in the text is
  computed from `market_data.py` when the module loads, or has a source link. The simulator's server keeps no session: the
  page sends the moves. Answers live in the browser (`mi.picks`, `mi.backtests`, `mi.plan`, `mi.advisor`, `mi.sim`).
  Never write that anybody reviewed the wording: Admin, Wording records a real review.
  Yearly: in January refresh `market_data.py` + `client_code/history_data.py` (Damodaran); in November `quiz_canada.py`
  (open every CRA page in PAGES, then change CHECKED) and the limits in the lesson `accounts-and-wrappers`.
- **Anvil wraps every component in `<anvil-dropzone>`** (display: contents): CSS child selectors (`>`) don't reach a
  component from its container; use descendant selectors on the role.
- **Lifetime**: `lifetime.gate("Name", was_free=True)` on the page and `Lifetime.unlocked(user, was_free=True)` on the server.

- **Curriculum = data.** `server_code/tr_<track>.py` (one `TRACK` dict each; schema in `tools/content_check.py`'s
  docstring, style in `tools/CONTENT_BRIEF.md`). `Curriculum.TRACK_MODULES` sets the order and each track's icon.
  Card ids are `<lesson id>~<n>`: **only add cards at the end of a lesson** (reordering changes ids and orphans members'
  reviews; `Study._due_cards` skips unknown ids). Lesson ids are permanent (they're in URLs and progress rows).
  Bodies are markdown rendered by Anvil's RichText (`format="markdown"`, `enable_slots=False`); writers hard-wrap
  lines, so `Curriculum.unwrap()` joins them before sending (Anvil turns single newlines into `<br>`).
  Optional `example2` = a second worked example (Lesson page box `example2_box`, public page second `.ex` section).
  Card counts: 6..9 per lesson; since the 2026-11-28 expansion every lesson has 9, so new practice for an old lesson
  means raising the cap in content_check or writing a new lesson. Date-sensitive facts (account limits in
  `accounts-and-wrappers`) are marked "as of November 2026": refresh them each year (IRS, CRA, GOV.UK pages linked).
  After any content edit: `python -I tools/content_check.py` -> CONTENT OK.
- **Library = data** in `server_code/lib_data.py` (SOURCES, REPOS, BOOKS). Repos were checked with the GitHub API on
  2026-11-14 (OpenBB now redirects to openbq-org/OpenBB, PyPortfolioOpt to PyPortfolio/PyPortfolioOpt;
  twopirllc/pandas-ta 404'd and was dropped).
- **Study.py**: Leitner boxes (INTERVAL_DAYS 1/3/7/16/35, box 5 = mastered, Not yet = 10 minutes), decks (`get_deck`
  modes due/mixed/level/track/lesson/saved/placement), placement (3 cards per level; start at the first level with
  fewer than 2 right), Today (`get_home`), `reset_progress`. Guests can call every deck except due/saved.
- **Pages**: Learn (`#learn`, `#learn/search/<words>`), Track, Lesson (RevealCard items, Reveal all, done/save),
  Practice (one session engine in Python; keys via a document keydown listener added only during a session),
  Tools (`#tools/<calc>`, each calculator a Form in `client_code/Calcs/`, made on first open into a LinearPanel),
  Library, Glossary, Home ("Today"). Phone tab bar: guests Learn/Practice/Calculators/Library + Sign in; members
  Today/Learn/Practice/Calculators + You (router.tabs()).
- **Calculators** share `client_code/calc.py` (num/money/pct/rows/wire) and show results as a sheet of
  `Items/SheetRow` (`mark` = highlighted cell). The DCF defaults equal the landing hero (Harbour Mills: 49.95/share);
  change both together.
- **Charts**: `theme/assets/mi-chart.js` (`MIChart.draw(el, json)`: line/area series, marks, zero line, CSS-variable
  colours so theme switches apply live) wrapped by `Components/LineChart` (`.show_spec(dict)`).
- **Crash rehearsal** (`#tools/crash`, `Calcs/Crash`): data in `client_code/history_data.py` = Damodaran's "Historical
  Returns for the US" (S&P 500 incl. dividends, 3-month T-bill, 10-year T-bond, 1928 to 2025, updated 2026-01-05),
  copied exactly; check 2008 = -36.55 / 1.40 / 20.10. Each January Damodaran adds a year: regenerate the dict from
  histretSP.html (first table, columns 1/3/4), keep the credit in the page's fine print. Decision point = the deepest
  year-end low before the last year (else the weakest year); cash = T-bills from there. Any input change hides the
  outcome again. Educational framing only: it reports what happened, never says what to do.
- **Fee box** (Calcs/Compound): monthly `value * (1 + rm) * (1 - fee) ** (1/12)` plus a no-fee pass; fee 0 hides the
  fee rows and the dashed line. 100,000 at 4% for 20 years: 1% fee 179,213, 0.25% fee 208,413 (SEC bulletin: about
  179,000 and 208,000).
- **Public lesson pages** (`server_code/LessonPages.py`): `@anvil.server.route("/lessons")` and
  `("/lessons/:lesson_id")`, plain HTML from `Curriculum.index()` + its own escaped `md()` (only the subset
  content_check allows), cards as `<details>`, LearningResource + BreadcrumbList JSON-LD, unknown id = 404. The paths
  are `sitemap_extra` in APP_MAKER/seo/apps/masterinvestor.json: a new lesson = add its path there and rerun
  `seo.py all masterinvestor --push`. The Lesson page's Share button shares that public URL.
- **Hype check**: lesson `spotting-hype` (end of tr_foundations), cards are fictional social posts; Practice's
  `hype_button` starts `#practice/lesson/spotting-hype` (`HYPE_LESSON`).
- **Landing hero**: `Components/SheetHero`, a static spreadsheet whose answer cell is a Reveal button (CSS row
  stagger with `--ease-expo`, reduced motion = fade).

## Recipes

- **New lesson:** add it to a track file (new unique id, full schema), run content_check, add a card test if useful.
- **New calculator:** a Form in `Calcs/` following the others (BOXES, recalc, fail/ok), add it to `Pages/Tools`
  (`CALCS`, `_make`, a seg Button), add its key to `content_check.CALCS` so lessons can link it.

- **New table or column:** `db_schema` in anvil.yaml (same shape as the existing tables, `client: none`), then add it
  to server tests. Deploy, then the Schema Mismatch step. Personal data -> the legal kit (below).
- **New server function:** in a server module + tests in tools/testing/test_server.py (happy path, bad input,
  someone not allowed; public ones in `PUBLIC`).
- **Demo content:** DemoData.py (`is_demo=True`, `DEMO_TABLES`, children first).
- **Restyle:** tokens at the top of app.css (light and dark blocks), fonts in head_html, the spinner in theme.css
  (`python -I APP_MAKER/tools/loaders.py apply masterinvestor <preset>`), `LEGAL_THEME` in startup.py.
- **Icon:** edit theme/assets/icon.svg, `python -I tools/make_icons.py`, then `python tools/assets.py`.

## Gotchas

- Placement maths: all Beginner + Intermediate right (6/12) recommends **Advanced** (first level under 2 of 3).
- Anvil Labels carry an inline `text-align: left`: number cells use `!important` right alignment (end of app.css).
- `calc.wire` only adds `pressed_enter` to TextBoxes (a TextArea raises on it).
- Prepsto link `cumg2kz` (made 2026-11-14 once Prepsto's limit went to 100 links): anvil.yaml, state.py, Shell footer.

- The local App Server (1.18) lags hosted Anvil: no `HtmlComponent.attrs` (use state.set_attr), `Notification(role=)`
  raises (state.toast falls back), notifications are `.anvil-alert[data-notify]`, components are wrapped in
  `<anvil-dropzone>` (app.css: `display: contents`). app.css styles both. Test on hosted Anvil too for big changes.
- Anvil's alert() without `large=True` is a 300 px modal: our role `app-dialog` widens it.
- Headless Chrome: Anvil's service worker breaks reused profiles (drive.mjs bypasses it); phone width needs device
  emulation (`MOBILE=390,844`), windows can't go below ~500 px.
- `require_secure_passwords` rejects leaked passwords: tests use random ones.
- Heredocs in the Bash tool mangle quotes: write files with the Write tool.
- A script's `el.focus()` doesn't always match `:focus-visible`, so tests check focus rings through the CSS rules,
  not computed styles. Never put `outline: none` on `input:focus` without `:not([type=checkbox]):not([type=radio])`.
- Never write Anvil's theme-colour token pattern (percent, `color:`, name, percent) in theme.css.

## Privacy & Terms (legal kit)

From `C:/Users/arkvi/Documents/CLAUDE/APP_MAKER/legal-kit`: change `apps/masterinvestor.json`, then there
`python -I build.py masterinvestor && python -I install.py masterinvestor` (writes theme/assets/legal-kit.js,
client_code/legal.py, server_code/legal_server.py and the head_html tag), then `python tools/assets.py` and deploy.
Sign-up keeps the tick box (`legal.consent_field()` in Pages/Auth). Feedback = Prepsto only ("Submit feedback").
- Client and server modules share ONE Python package: a server module can't have the same name as a client
  package or module (server `Items.py` + client `Items/` = "Cannot resolve imported module"). The template's example
  server module is `ExampleItems.py` for that reason.

## Recorded lessons
`#audio` (Pages/Audio) and the bar on lesson pages (Components/RecordingBar) play the course read aloud, from the private Cloudflare bucket `yourupskill-voice`.
The paywall (server_code/Recordings.py) is ALWAYS up, also before a Stripe key exists: only the free sample plays without a purchase. App Secret `voice_key`.
Shared files: edit them in APP_MAKER/new-dawn/kit/voice and run `voice_rollout.py apply`, not here. `recordings_data.py` is generated. After changing course text: course-voice/run.py, media/voice/voice_r2.py upload, `voice_rollout.py data`.
Test: `python tools/testing/test_recordings.py`.

## First principles
`#principles` (Pages/Principles) and the strip on lesson pages (Components/PrincipleStrip): the few principles of this field, the rule sold in place of each, a sorting drill, and which principle every lesson trains.
Texts: APP_MAKER/principles/content/masterinvestor.json, never `content_principles.py` (generated). Shared files: APP_MAKER/principles/kit. Every text there is also recorded, so after a change follow the steps at the top of APP_MAKER/principles/rollout.py.
A new lesson needs a line under `pages`. Test: `python tools/testing/test_principles.py`.
