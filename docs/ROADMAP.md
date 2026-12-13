# Roadmap and known gaps

Good first issues are marked ⭐.

## Gameplay

- ⭐ **Crafting doesn't deduct resources.** Add a "Craft" button on the Storage tab that removes the cost from storage and lets you pick which resource pays a keyword cost (for example, which bone).
- **AI discard pile isn't tracked.** The app tracks the AI deck and the wound stack only. Tracking the discard would allow automatic reshuffles and an exact "monster defeated" check.
- ⭐ **More monster presets:** expansion quarries and nemeses (Gorm, Sunstalker, Dragon King, Spidicules, Flower Knight…). Their stats are in their own expansion books. Add them to `MONSTERS` with page references in docs/RULES.md.
- **Nemesis aftermath** and **resource rewards** after a showdown aren't automated.
- **Hit location deck** helper: track drawn and discarded monster hit locations, traps, and persistent injuries.
- **Hunt phase board:** track the survivors' position and which events have been revealed.
- **Gear storage:** count crafted gear that isn't in anyone's grid.
- ⭐ **Paired weapons:** add the second copy's speed automatically in the attack helper.
- **Weapon specialization and mastery bonuses** in the attack helper.
- Survival limit from **principles** relies on the card list's data. Check it against the principle cards.
- Disorders, abilities and fighting arts that change stats aren't applied automatically. Only permanent injuries are.

## Tech

- **Offline:** add a service worker so the site loads with no connection (the card list and OCR files are already local).
- **Optional cloud sync** (Firebase or Supabase) for groups who want sync without a host device.
- Split `index.html` into modules once it grows further. Keep a single-file build for offline use.
- ⭐ Accessibility pass: labels for icon-only buttons, focus order in the bottom-sheet windows.
- Detect the card's affinity colours when scanning on the device.

## Docs

- ⭐ Screenshots or a short video for each tab in the README.
- Translations.
