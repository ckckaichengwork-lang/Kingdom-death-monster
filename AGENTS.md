# Context for AI coding assistants

You're working on **Lantern ledger**, an unofficial Kingdom Death: Monster campaign tracker. Read this, then README.md, CONTRIBUTING.md and docs/ARCHITECTURE.md before changing code.

## The people using it

- A group playing a live campaign. **Phones change stats; a laptop or iPad shows the Table display.** Devices connect with **Play together** (host + 6-character code).
- Some players have **no Claude account**, and the iPad has no Claude app. The GitHub Pages site must work with no sign-in and no outside services except the PeerJS connection server.
- They expect **rule-accurate automation, with Undo**. When in doubt, show what the app changed rather than changing it silently.
- They prefer being asked clarifying questions up front over guesses, and like visual, interactive designs.

## Hard rules

1. **Don't break saved games.** Fields in `defSet`, `defSurv` and `defMon` are stored on people's devices and in backups. Only add fields (with defaults). Never rename or remove one without code that converts old saves.
2. **Escape everything** from users, cards or other devices with `esc()` before it goes into HTML.
3. **No rulebook text or card art.** Summarise rules in your own words and add a page reference to docs/RULES.md. Monster numbers and table ranges are fine.
4. **Don't hand-edit `cards.json`.** Change `tools/build_cards.py` and regenerate.
5. **Keep it one static page.** No build step, framework or backend. Third-party libraries go in the repo (`ocr/`, `vendor/`) so the site works without CDNs.
6. **Phones first:** tap targets ≥ 44px, inputs ≥ 16px, and test at 390px wide. The Table display must also look right at 1024–1280px.
7. **Run `python3 tests/run_all.py`** and add or extend a test for every change.
8. The same file also runs as a **Claude artifact.** Code paths that check `window.claude` (database sync, `sample` for scanning, `downloads`) must keep working, and features the artifact sandbox blocks must stay hidden there (see `canNet()`).

## Where things are

See the code map in CONTRIBUTING.md. Quick pointers:

- Rules data: `MONSTERS`, `SEV`, `BT`, `INJ`/`INJLIM`, `RULES`, `GLOSS`, `PHASES`
- Rules logic: `atkCalc`, `dealDamage`, `applyEff`, `applyAftermath`, `lim()`, `hasSA()`, `afford()`
- Sync: `save()`, `netApply()`, `hostGame()`, `joinGame()`, `takeOver()`
- Views: `list`, `overview`, `sheet`, `tableView` (phone), `displayView` (big screen), `storage`, `settlement`

## Gotchas learned the hard way

- iOS **Files Quick Look doesn't run JavaScript**: users must open the app in Safari.
- Don't use CSS `light-dark()` (older iPadOS doesn't support it) or render-blocking web fonts.
- A body class named `big` once clashed with the `.big` button style. Check class names don't collide.
- Re-rendering the gear window on `change` swallowed taps on Done. Update parts of the page in place instead.
- `render()` skips redrawing while an input has focus. Don't fight it.
