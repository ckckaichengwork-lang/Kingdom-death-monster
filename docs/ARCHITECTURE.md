# Architecture

Lantern ledger is one static page (`index.html`) plus data files. There's no backend of our own.

## State

Everything lives in one object, `S`:

```js
S = {
  set:  { ...settlement },        // saved as one document
  mon:  { ...current monster },   // saved as one document
  surv: { [id]: { ...survivor } },// one document per survivor
  // view-only (not saved): tab, open, filter, sdView, listView, gearI, panel, after, mpick, rq, ...
}
```

### Settlement (`defSet()`)

| Field | Meaning |
|---|---|
| `name` | Settlement name |
| `limitX` | Manual survival-limit adjustments. The limit itself is calculated by `lim()`: 1 + innovations + principles + `limitX` |
| `deaths`, `endeav` | Death count and endeavors |
| `years{1..36}`, `notes{year}` | Timeline ticks and notes |
| `ms{child,death1,pop15,innov5,pop0}` | Milestone boxes |
| `innov[]` | Innovation names (matched to the card list, case-insensitive) |
| `locs{name:bool}`, `customLocs[]` | Settlement locations |
| `quarries{name:bool}`, `customQ[]` | Quarries |
| `princ{newLife,death,society,conviction}` | Chosen principle names |
| `res{name:count}` | Resources in storage |
| `storage` | Free-text notes |
| `chk{y,hunt{},sd{},st{}}` | Phase checklist ticks for lantern year `y` |

### Survivor (`defSurv()`)

| Field | Meaning |
|---|---|
| `name, sex, xp, created` | Basics (`created` sorts the list) |
| `survival, noSpend, sa{}, saOff{}` | Survival, the "cannot spend" flag, survival actions the survivor has, and ones switched off by injuries. `hasSA()` combines these with actions from innovations |
| `mov acc str eva luck spd` | Permanent attributes (movement starts at 5) |
| `insanity, brain` | Insanity and the brain light box |
| `head{a,h}`, `arms/body/waist/legs{a,l,h}` | Armor and light/heavy boxes per location |
| `wpType, wp, courage, und, cAb, uAb` | Proficiency and milestone choices |
| `fa[3], faT[3], noFA` | Fighting art names, their card text, "cannot use" |
| `dis[3], abil, skip, opl, reroll, inj[]` | Disorders, abilities and impairments (one per line), skip next hunt, once per lifetime, permanent injuries |
| `gear[9]` | `{n,t,spd,acc,str,arm,loc[],kw,rules,note,aff[top,right,bottom,left],cat}` |
| `sd{mv,ac,acc,str,eva,luck,spd,mov,bleed,kd}` | Showdown-only state: tokens, bleeding, knocked down. Cleared by End showdown |
| `hunt, dead` | In the hunting party; dead |

### Monster (`defMon()`)

`name, lvl, round, phase ('monster'|'survivors'), first, ai (AI deck), disc (wounds), tough, movBase, mov/acc/str/eva/luck/spd/dmg (tokens), traits[], inst, aiMix, kd, log[], notes`.

Adding a wound with the Wounds + button, or with the attack helper, takes one card off `ai`.

## Saving and sync: three modes

`mode` is decided at boot:

1. **Claude artifact (`mode='db'`).** When the page runs as a Claude artifact with the `db` capability, `claude.use('db')` returns a database. The docs are `settlement/main`, `showdown/monster` and `survivors/{id}`. `onSnapshot` keeps every device live. Edits wait in `pending[]` so an incoming snapshot can't overwrite something you're typing.
2. **Local (`mode='local'`).** Everywhere else, including the GitHub Pages site and the standalone file, the whole state is saved to `localStorage['kdm-ledger']`.
3. **Play together** (on top of local). One device hosts; the others are guests.

Other localStorage keys: `kdm-host-code`, `kdm-ledger-before-host` (a backup made when a device takes over hosting), `kdm-view`, `kdm-list`, `kdm-big`.

### Play together protocol (`NET`)

- Uses PeerJS. The peer id is `lantern-ledger-kdm-` plus the lowercase 6-character code. A host reuses its saved code.
- The host holds the game and saves it locally. Guests keep the host's game in memory and leave their own save untouched (`NET.saved`), restoring it when they leave.
- Messages (JSON):
  - `{t:'full', set, mon, surv}`: the whole game. The host sends it when a guest joins; anyone sends it after a restore.
  - `{t:'doc', k:'settlement'|'monster'|<survivorId>, d}`: one changed document. The host relays it to the other guests.
  - `{t:'del', id}`: a survivor was deleted.
  - `{t:'handover'}`: a guest takes over. The old host stops, waits a few seconds and rejoins as a guest. The new host saves the game and hosts with the **same code**.
- Guests retry every 4–5 seconds while the host is unreachable. A host retries for up to about 60 seconds if its code is still held by the PeerJS server.

### Backup format

```json
{ "app": "lantern-ledger", "v": 1, "exported": "ISO date", "settlement": {}, "monster": {}, "survivors": {} }
```

Restoring runs every document through `fill()` with the current defaults, so old backups keep working.

## Card list (`cards.json`)

`tools/build_cards.py` converts KDM Manager's asset dictionaries into compact arrays:

- `gear[]`: `{n, t, kw, x, spd, acc, str, arm, loc[], rules, d, aff[], at (crafting location), rc[] (recipes: loc[], res{name:n}, ty{keyword:n}, inn[], gear{}, note)}`
- `fa[]`: `{n, d, k ('', 'secret', 'strain'), x}`
- `dis[]`, `ai[]`: `{n, d, x}`
- `inn[]`: `{n, d, sl (survival limit +), sa (survival action unlocked), x}`
- `res[]`: `{n, ty (Basic, White Lion, Strange…), kw[], d, x}`
- `loc[]`: `{n, x}`

On the website the app fetches `cards.json`. The standalone file embeds it in a `<script id="cardsData">` tag instead.

## Card scanner

1. **In a Claude artifact,** if `claude.use('sample')` is available, Claude reads the photo and returns JSON.
2. **Otherwise** Tesseract.js runs on the device (`ocr/`, loaded on first use), and `parseCard()` reads the text:
   - The **name** is fuzzy-matched (Levenshtein distance) against the card list names. If it matches, `applyGear()` fills everything from the card list.
   - If not, it falls back to reading keywords, special rules, and the white-on-dark stat boxes. `darkBoxes()` finds dark rectangles and reads each one with a digits-only setting.

## Rendering

`render()` rebuilds `#app` from template strings, so there's no virtual DOM. It skips redrawing while an input has focus, so incoming syncs never steal the cursor, and catches up when focus leaves. The gear editor and the attack and damage windows draw into `#modal`.

## Hosting

- **GitHub Pages** serves the `main` branch as-is. `.nojekyll` is there so files are served unchanged.
- **Claude artifacts:** the same `index.html` is also published as a private Claude artifact, with the `db`, `downloads`, `sample` and `ui` capabilities. The artifact sandbox blocks WebRTC and outside fetches, so Play together is hidden there (`canNet()`).
