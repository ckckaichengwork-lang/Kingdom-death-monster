## What this changes

## How I tested it
- [ ] `python3 tests/run_all.py` passes
- [ ] Checked on a phone-sized screen (390px)
- [ ] Checked the Table display (1024–1280px), if it's affected
- Devices tried:

## Checklist
- [ ] Old saves and backups still load (only new fields, with defaults in `defSet`/`defSurv`/`defMon`)
- [ ] User, card and network values go through `esc()`
- [ ] No rulebook text or card art; rules summarised with a page reference in docs/RULES.md
- [ ] `cards.json` not hand-edited
