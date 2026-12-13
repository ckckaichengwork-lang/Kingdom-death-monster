# Lantern ledger — a Kingdom Death: Monster campaign tracker

A free, unofficial companion app for **Kingdom Death: Monster** that replaces the paper survivor and settlement record sheets. Phones are the controllers at the table and a laptop or iPad shows the whole hunting party at a glance. Everything stays in sync while you play.

**Use it now:** https://ckckaichengwork-lang.github.io/Kingdom-death-monster/
Open it in Safari or Chrome, then use **Share › Add to Home Screen** so it opens full screen like an app.

| Table display (laptop / iPad) | Phone: survivors | Phone: storage |
|---|---|---|
| ![Table display](docs/img/table-display.png) | ![Survivors](docs/img/phone-survivors.png) | ![Storage](docs/img/phone-storage.png) |

> Unofficial fan project, not affiliated with or endorsed by Kingdom Death. Card names and card text belong to Kingdom Death. You need your own copy of the game.

## What it does

**Survivors**
- Full survivor record sheet: Hunt XP, survival and survival actions, attributes, insanity, hit locations, weapon proficiency, courage and understanding, fighting arts, disorders, abilities, impairments and once-per-lifetime effects.
- 3×3 **gear grid** with affinities, stats, keywords and rules. Armor cards fill hit location armor automatically.
- **Permanent injury picker** from the severe injury tables, which applies the stat penalties for you.
- **Overview table** showing every survivor's stats, injuries, weapons, fighting arts and disorders.
- **Card scanner:** photograph a gear or fighting art card and the app reads its name and fills in the rest from the built-in card list. Reading happens on the device; no account needed.

**Showdown**
- **Phone controls** for each hunter: move and activation tokens, survival actions, bleeding, knocked down, and tokens.
- **Attack helper:** the numbers needed to hit, wound and crit (with the rulebook formulas, tokens, Deadly, Sharp, knocked-down monster and blind spot), dice rolling, and recording wounds against the AI deck.
- **Damage helper:** works through armor, then light, then heavy, then a severe injury roll (or insanity, then the brain box, then brain trauma), and applies the result. Every change can be undone.
- **Monster setups** from the core rulebook: White Lion, Screaming Antelope and Phoenix, plus the nemeses Butcher, King's Man, The Hand and Watcher.
- Turn order, ambushes and round counter. **End showdown** heals returning survivors, applies Hunt XP and weapon proficiency, records deaths and adds endeavors.
- **Table display** for a laptop or iPad: all four hunters side by side, the monster bar and the latest rolls. It keeps the screen awake.
- **Rules lookup:** searchable rule summaries, gear keywords, and roll buttons for the severe injury and brain trauma tables.

**Settlement**
- Timeline, milestones (with alerts), quarries, principles and notes.
- **Phase checklists** for the current lantern year, plus an endeavors counter.
- **Survival limit** and settlement-wide survival actions worked out from your innovations and principles.
- **Storage tab:** resource counts with keyword totals, innovations, settlement locations, and **what you can craft** with your current resources.

**Playing together**
- **Play together:** one device hosts and the others join with a 6-character code. Everyone can edit. Hosting can be handed to another device, and the code stays the same.
- **Backups:** download a backup file, restore it, or export printable record sheets.

## Run it yourself

It's a single static web page. There's no build step and no server code.

```bash
git clone https://github.com/ckckaichengwork-lang/Kingdom-death-monster.git
cd Kingdom-death-monster
python3 -m http.server 8000      # then open http://localhost:8000
```

Opening `index.html` directly from disk also works, but the card scanner needs a local server so it can load its files from `ocr/`. For a single offline file with the card list embedded, run `python3 tools/build_standalone.py`.

## Contributing

Improvements are very welcome, whether that's rules fixes, new monsters, better layouts or bug reports. Start with **[CONTRIBUTING.md](CONTRIBUTING.md)**. It covers the code layout, how to run the tests, and the rules-content policy (summarise rules in your own words, and don't paste rulebook text or card art).

| Doc | What's in it |
|---|---|
| [CONTRIBUTING.md](CONTRIBUTING.md) | Setup, code map, tests, pull request checklist |
| [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) | Data model, saving and sync, Play together protocol, card scanner |
| [docs/RULES.md](docs/RULES.md) | Every game rule the app automates, with rulebook page references |
| [docs/DECISIONS.md](docs/DECISIONS.md) | Why things are the way they are, and the feature history |
| [docs/ROADMAP.md](docs/ROADMAP.md) | Ideas and known gaps |
| [AGENTS.md](AGENTS.md) | Context for AI coding assistants (Claude, Copilot, etc.) |

## Credits and licences

- App code: MIT. See [LICENSE](LICENSE).
- Card list (`cards.json`): converted from the fan-made [KDM Manager API](https://github.com/theLaborInVain/kdm-manager-api) (MIT) by `tools/build_cards.py`. The card names and text in it belong to Kingdom Death.
- On-device card reading: [Tesseract.js](https://github.com/naptha/tesseract.js) (Apache-2.0), bundled in `ocr/`.
- Device-to-device play: [PeerJS](https://github.com/peers/peerjs) (MIT), bundled in `vendor/`. It uses the free public PeerJS server to connect devices.
- Kingdom Death: Monster is © Kingdom Death. This project uses no card images or rulebook text; rules are summarised in our own words with page references. See [NOTICE.md](NOTICE.md).
