# Rules the app automates

Everything here is summarised from the **Kingdom Death: Monster core rulebook (1.6)**, with PDF page numbers so contributors can check their own copy. Card data such as gear stats, fighting arts and innovations comes from the KDM Manager card list instead (see `tools/build_cards.py`).

If something is wrong, open an issue using the "Rules correction" template and include the page number.

## Survivor attacks (p. 78–79)

- **Attack dice** = weapon speed + survivor speed modifiers (attribute + tokens).
- **A die hits** when roll + survivor accuracy modifiers ≥ weapon accuracy + monster evasion.
  - **Monster knocked down:** attack rolls hit on **3+** instead of normal accuracy (p. 77).
  - **Blind spot:** +1 accuracy (glossary).
- **Perfect hit** = a lantern 10 on an attack roll. Each one triggers its own rules.
- **Wound** when d10 + weapon strength + survivor strength modifiers ≥ monster toughness (including toughness tokens).
- **Critical wound:** an unmodified lantern 10 on a hit location that lists a critical wound. It always wounds. Each +1 luck widens the range: +1 luck crits on 9–10, +2 on 8–10, and so on.
  - The app adds **Deadly** as +1 luck. For **Sharp**, it rolls an extra d10 and adds it to strength.
  - The app marks dice that *could* crit. Only the hit location card can say whether one does.
- **A wound** moves the top AI card to the wound stack. If the AI deck is empty, shuffle the AI discard in first. A monster wounded with no cards left in either is defeated (glossary).

## Damage to survivors (p. ~73)

Each hit's damage is spent one point at a time:

1. **Armor** at that location, down to 0.
2. **Light, then heavy** injury box. Filling heavy knocks the survivor down. The head has only a heavy box.
3. Anything left over means **one roll on that location's severe injury table**.

The hit location die has 6 faces: head, arms, body, body, waist, legs.

**Brain damage:** insanity acts as armor, then the brain box fills, then the survivor rolls on **brain trauma**. Intimidate actions cause brain damage and can't be dodged.

**Bleeding:** a survivor with **5 bleeding tokens** is dead. All tokens are removed at the end of each showdown.

## Severe injuries (p. 88–89) and brain trauma (p. 91)

The tables are in `SEV` and `BT` in `index.html`: d10 ranges, a short summary in our own words, and machine-readable effects (`dead`, `bleed`, `kd`, `skip`, `tok`, `perm`, `ins`, and so on).

- **Recording limits:** when a permanent injury has already been recorded the maximum number of times, the survivor gains 1 bleeding token instead (p. 88). See `INJLIM`.
- **Brain trauma** goes up to 13. The app lets you add a modifier for cards that change the roll.

## Survivor's act and knockdown (p. 77)

- Each act starts with +1 move and +1 activation, and unspent ones are lost at the end.
- A **knocked-down survivor** stands at the end of the next monster turn, or when someone encourages them. The app stands them up when the survivors' turn starts.
- A **knocked-down monster** stands at the start of the next turn. The app clears it on every turn change.

## Settlement phase (p. 83–87)

The 10 steps in the checklist: set up → survivors return → gain endeavors → settlement event → update death count → update timeline → develop → prepare departing survivors → record and archive resources → end.

- **Returning survivors:** light and heavy injuries heal and all tokens are removed. Survival and insanity stay as they are. Permanent injuries remain.
- **Endeavors:** +1 per returning survivor.
- **First death** triggers *Principle: Death*. The milestone alerts follow the record sheet.
- **Survival limit:** innovations that raise it add +1 each. The card list's `sl` field records which ones do. Chosen principles count too (Cannibalize, Survival of the Fittest, Romantic, Barbaric each give +1 per the card list; check your principle cards).
- **Weapon mastery** becomes an innovation and gives every survivor the specialist bonus.

## Showdown aftermath (monster story events)

On a **quarry** victory, the app's End showdown gives +1 Hunt XP and +1 weapon proficiency (if the survivor has a weapon type). This follows the White Lion, Screaming Antelope and Phoenix aftermath sections. Nemesis aftermaths differ and aren't automated. Resource rewards aren't automated either.

## Monster presets (showdown story events, p. 161–171, 181)

AI deck = basic + advanced + legendary cards.

| Monster | Lvl | AI (B/A/L) | Mov | Tgh | Spd | Dmg | Traits / tokens |
|---|---|---|---|---|---|---|---|
| White Lion | 1 | 7/3/0 | 6 | 8 | – | – | |
| | 2 | 10/5/0 | 7 | 10 | +1 | +1 | Cunning |
| | 3 | 10/9/2 | 8 | 14 | +2 | +2 | Cunning, Merciless; +2 acc, +1 luck |
| Screaming Antelope | 1 | 7/3/0 | 6 | 8 | – | – | Trample |
| | 2 | 10/5/0 | 8 | 10 | +1 | +1 | Trample, Diabolical |
| | 3 | 12/8/2 | 8 | 12 | +2 | +2 | + Hypermetabolism; +1 evasion |
| Phoenix | 1 | 8/3/1 | 8 | 10 | – | – | Materialize, Spiral Age, Zeal, Dreaded Decade |
| | 2 | 10/6/1 | 8 | 12 | +1 | +1 | + Top of the Food Chain |
| | 3 | 13/7/2 | 8 | 16 | +2 | +3 | +1 evasion, +1 luck |
| Butcher | 1 | 7/5/0 | 5 | 9 | – | – | Berserker, Fast Target, Infectious Lunacy, Dreaded Trophies |
| | 2 | 10/5/0 | 5 | 12 | +1 | +1 | Frenzied Berserker (replaces Berserker) |
| | 3 | 11/10/0 | 8 | 15 | +2 | +2 | + Invincible; +2 accuracy |
| King's Man | 1 | 10/2/0 | 5 | 12 | – | – | Weak Spot, King's Combat, Battle Tempo, King's Aura, Out-Fighting |
| | 2 | 11/4/1 | 6 | 15 | +1 | +1 | + Silent Hymn |
| | 3 | 12/6/1 | 6 | 18 | +2 | +2 | +2 accuracy |
| The Hand | 1 | 10/0/0 | 5 | 14 | – | – | Red, Blue, Green Lens (Closed), Ghost Step, Applause, Impossible Eyes, Polarized Aura |
| | 2 | 10/1/0 | 6 | 15 | +1 | +1 | |
| | 3 | 10/2/0 | 6 | 30 | +3 | +6 | |
| Watcher | 1 | 12/0/0 | ∞ | = lantern year | – | – | Life = lantern year − 10; Audience, Retinue, Lantern Vortex, Vapor of Nothingness |

Expansion monsters aren't included yet. Their stats are in their own expansion books (see ROADMAP).
