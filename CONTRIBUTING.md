# Contributing to Lantern ledger

Thanks for helping. This guide gets you from clone to pull request.

## 1. Get it running

```bash
git clone https://github.com/ckckaichengwork-lang/Kingdom-death-monster.git
cd Kingdom-death-monster
python3 -m http.server 8000        # open http://localhost:8000
```

No framework, bundler or package install is needed. The app is plain HTML, CSS and JavaScript in **`index.html`**. Edit it and reload the page.

The data saves in your browser's localStorage. To start fresh, use a private window or clear the site's data.

## 2. Repository layout

| Path | What it is |
|---|---|
| `index.html` | The whole app: styles, markup and one script |
| `cards.json` | Built-in card list: gear, fighting arts, disorders, abilities, innovations, resources, locations and recipes. **Generated:** don't edit by hand |
| `ocr/` | Tesseract.js (on-device text reading for the card scanner) and its English data |
| `vendor/peerjs.min.js` | PeerJS, for Play together |
| `tools/build_cards.py` | Rebuilds `cards.json` from the KDM Manager API repo |
| `tools/build_standalone.py` | Builds a single offline HTML file with the card list embedded (output goes in `build/`, which is git-ignored) |
| `tests/` | Browser tests (Playwright), test fixtures and a simulated connection for Play together |
| `docs/` | Architecture, rules, decisions and roadmap |

## 3. Code map of `index.html`

The single `<script>` at the end of `<body>` is split into marked sections. Search for these markers:

| Marker | Contents |
|---|---|
| `/* ---------- widgets ---------- */` | `stepper`, `boxes`, `tog`, `inp`: the small HTML builders every view uses |
| `/* ---------- survivors ---------- */` | Survivor list, overview table and record sheet (`list()`, `overview()`, `sheet()`) |
| `/* ---------- rulebook context ... */` | Gear names, gear keyword glossary (`GLOSS`), permanent injuries (`INJ`) |
| `/* ---------- on-device card reader ---------- */` | OCR loading (`getOCR`), image prep, `parseCard()` |
| `/* ---------- card list ... */` | Loading and indexing `cards.json` (`CIX`, `card(kind,name)`), survival limit (`lim()`), survival actions from innovations (`hasSA()`), `applyGear()` |
| `/* ---------- gear ---------- */` | Gear grid, gear slot editor window, gear scanning (`doScan`), fighting art scanning (`scanFA`) |
| `/* ---------- showdown ---------- */` | Phone controls (`tableView`), Table display (`displayView`), Detailed (`showdown`) |
| `/* ---------- storage ---------- */` | Storage tab: resources, innovations, locations, crafting checks (`afford()`) |
| `/* ---------- settlement ---------- */` | Settlement tab |
| `/* ---------- play together ... */` | Hosting, joining, handover and sync messages (`NET`, `netApply`) |
| `/* ---------- export / import ---------- */` | Backup, restore and the printable export |
| `/* ---------- gameplay helpers ... */` | Monster presets (`MONSTERS`), severe injury and brain trauma tables (`SEV`, `BT`), rule summaries (`RULES`), attack and damage windows (`panelHTML`), End showdown (`applyAftermath`), phase checklists, rules lookup |
| `/* ---------- render ---------- */` | `render()`: redraws the current tab |
| `/* ---------- events ---------- */` | One click, input, change and submit listener each on `#app` (event delegation through `data-*` attributes) |
| `/* ---------- boot ---------- */` | Loads saved data or connects to sync |

### How a change flows

1. A button carries `data-*` attributes, for example `data-step="survival" data-d="1" data-sc="<survivorId>"`.
2. The click listener calls `change(scope, fn)`, which edits the state object, calls `save(scope)` and re-renders.
3. `save()` waits briefly, then writes to whichever storage is active (localStorage, the Claude database, or the Play together host and guests).

Scopes: `'set'` is the settlement, `'mon'` the monster, and anything else is a survivor id. Paths such as `head.a` or `sd.bleed` are set with `setP()`.

### Conventions

- **Always escape** anything that came from the user, a card or another device with `esc()` before putting it in HTML.
- Keep **tap targets at least 44px** and **inputs at least 16px** (iOS zooms into smaller inputs).
- New saved fields need a default in `defSet()`, `defSurv()` or `defMon()`. `fill()` adds missing fields to older saves, so existing games keep loading.
- **Never rename or remove saved fields** without code that converts old saves. People's campaigns live in these.
- Don't re-render while someone is typing. `render()` already defers when an input has focus.

## 4. Rules content policy (important)

- **Summarise rules in your own words** and note the rulebook page in `docs/RULES.md`. Don't paste rulebook paragraphs, card text or card art into the app or the docs. The site is public.
- Numbers such as monster levels and table ranges are facts and fine to include. Check them against your own copy.
- The card list comes from KDM Manager's open data through `tools/build_cards.py`. Fix wrong card data upstream or in the build script, not by editing `cards.json`.

## 5. Tests

```bash
pip install playwright pillow
python3 -m playwright install chromium
python3 tests/run_all.py
```

`run_all.py` draws the mock card photos (`tests/make_fixtures.py`), builds the standalone file, and runs every `tests/test_*.py` in headless Chromium. Each test clicks through a real flow and fails on any page error. Play together is tested with `tests/fakepeer.js`, which simulates PeerJS between two browser tabs, so no internet is needed. The scanner tests start a small local web server themselves.

Add a test for anything you change. Screenshots and downloads go to `tests/out/` (git-ignored).

## 6. Rebuilding the card list

```bash
git clone --depth 1 https://github.com/theLaborInVain/kdm-manager-api /tmp/kdm-manager-api
python3 tools/build_cards.py /tmp/kdm-manager-api
```

The script only reads literal Python dictionaries (`ast.literal_eval`) and never runs that repo's code.

## 7. Pull requests

- Keep PRs focused: one feature or fix each.
- Describe what you tested and on which devices. iPhone and iPad Safari matter most.
- Run `python3 tests/run_all.py` before pushing.
- Merging to `main` publishes the site through GitHub Pages within a minute or two.

## 8. Things to know

- **iOS Files preview doesn't run JavaScript.** Open the app in Safari, not Quick Look.
- **Safari can delete a website's saved data after about 7 days without visits**; home-screen apps are generally exempt. That's why the app pushes backups.
- **Play together needs internet** and the free PeerJS server, and some strict networks block it.
- The same `index.html` also runs as a private Claude artifact. There it detects `window.claude` and uses the Claude database for sync instead of Play together, and it hides features the artifact sandbox blocks. Keep those `window.claude` branches working, or guard new ones.
