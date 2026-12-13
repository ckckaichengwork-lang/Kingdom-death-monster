# Decisions and history

Why the app looks and works the way it does. The project was built in one long session with Claude (December 2026), driven by a group playing a live campaign.

## How the group plays

- **Phones update stats; a laptop or iPad shows the overview.** Each player keeps their survivors' numbers on their phone, and the big screen shows the whole hunting party.
- **Not everyone has a Claude account,** and the iPad has no Claude app. So the main version has to work as a plain website with no sign-up. That's this GitHub Pages site.
- **Rules accuracy matters more than cleverness.** Every automated rule is checked against the rulebook (docs/RULES.md), and the app explains what it changed and offers Undo.

## Key decisions

| Decision | Why |
|---|---|
| One `index.html`, no framework or build step | Anyone can open, edit and host it. It works offline as a single file and as a Claude artifact. |
| Data in localStorage plus backup files | No server to run or pay for. Backups protect against Safari clearing data from rarely visited sites. |
| **Play together** with one host device (PeerJS) over a Firebase-style database | The group chose "no sign-up" over always-on cloud sync. Trade-off: the host must keep the app open. |
| The same code keeps working when hosting moves | Players reuse one code all session. Handover sends the game to the new host. |
| Card data from the KDM Manager API | A complete, maintained, MIT-licensed source. The group agreed to include card text on the public site, as KDM Manager does. |
| Rules **summarised in our own words**, not copied | The site is public. Rulebook text is copyrighted, but numbers and table ranges are facts. |
| Scanner reads only the name, then fills from the card list | Phone text reading is unreliable on stats and icons. Card names are easy to match. |
| Phone controls / Table display / Detailed views | Phones need big tap targets; the big screen needs density. |
| Smaller default text, with an Aa button for large | The group found the first large default too big. |
| Wounds counter also lowers the AI deck | In the game, every wound takes the top AI card. |
| Survival limit worked out from innovations | Language gives +1, and the group kept forgetting to update it by hand. |

## Feature timeline

1. Survivor and settlement record sheets from photos of the paper sheets, synced between phones as a Claude artifact.
2. Gear grid, showdown turn tracker, monster tracker and quick rules reference.
3. Full-screen mode, whole party on one screen, paper-style layout on tablets, text size control.
4. Export and import (backup file, printable sheets).
5. Fixed iPad loading. Root cause: iOS Files Quick Look doesn't run JavaScript. Also removed render-blocking fonts and `light-dark()`.
6. Standalone GitHub Pages site (this repo) for devices without Claude.
7. Overview table and permanent injury tracking.
8. Gear card scanner (on-device OCR) with a glossary and severe injury picker from the rulebook.
9. Fighting art scanning, armor from gear, weapons and card text in the overview.
10. Built-in card list from KDM Manager.
11. Play together (host or join with a code) and host handover.
12. Table display for laptop or iPad; smaller default text.
13. Who goes first and ambushes; survival limit and survival actions from innovations.
14. Storage tab: resources, innovations, locations, craftability.
15. Gameplay helpers: attack and damage helpers, monster presets, End showdown, phase checklists, rules lookup.
16. Wounds automatically drain the AI deck.

## Known limitations

See [ROADMAP.md](ROADMAP.md).
