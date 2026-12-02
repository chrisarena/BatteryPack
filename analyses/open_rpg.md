# Open RPG ancestry comparison

Five representatives from the supplied list, inspected November 21, 2026. Downloaded the actual SCX files, extracted their CHKs with StormLib, and verified every CHK SHA-256 against SCMSCX metadata.

## Finding

There is a credited connection between Adventure and Quests: Adventure is credited to StealthBomber and thanks {NQP}Fastjack, matching Quests creator FastJack77. The nature of that contribution is unspecified. The samples do not establish a direct parent-to-child map relationship across these five families.

Small trigger routines overlap. Geography, descriptions, and larger trigger systems remain distinct in this screen. Keep five map families, with a separate annotation for the Adventure–Quests connection.

## [Quests Open RPG v1.1](https://scmscx.com/map/8xG33HGq)

**Credit:** FastJack77 (NQP)<br>
**Terrain:** 256 × 256, Snow / Arctic<br>
**Trigger records:** 564; 536 distinct meaningful triggers after filtering disabled actions, empty records and comments

Snow world with towns, inns, property income, and separate monster and NPC forces. Tanyard Inn dialog uses gas as interaction state; starting gold is 5,000.

**Internal description:**<br>
Quests Open RPG offers a whole new land to explore with stunning features!<br>
Made By FastJack77<br>
Email @: fastjack@clannqp.com

## [Legends Open RPG v2.4](https://scmscx.com/map/DtkRYp7B)

**Credit:** {GH}GoblinLord<br>
**Terrain:** 256 × 256, Jungle<br>
**Trigger records:** 283; 231 distinct meaningful triggers after filtering disabled actions, empty records and comments

Jungle world with guild membership, jobs, civilian selection controls and recruitable armies. Instructions embed a November 23, 2000 release date.

**Internal description:**<br>
The RPG where you do what you want!<br>
{GH}GoblinLord<br>
of the {GH} map-making clan.<br>
http://go.to/ghorde for internet explorer only!<br>
11-23-2000

## [Legacies Open RPG (v2 internally; filename v2.05)](https://scmscx.com/map/pdgT8Tt5)

**Credit:** Mk)WighT / Wight_Wizzard<br>
**Terrain:** 256 × 256, Snow / Arctic<br>
**Trigger records:** 263; 253 distinct meaningful triggers after filtering disabled actions, empty records and comments

Snow world with four guilds, three adventures per guild and nine collectible items, according to its own help text. Its author explicitly discusses a prospective Legacies 2.

**Internal description:**<br>
Do whatever you want!  Go out into the frozen lands and visit guilds for jobs.<br>
By Mk)WighT<br>
Version v. 2

## [Adventure Open RPG vDiamond (filename Beta)](https://scmscx.com/map/8Th8x7h8)

**Credit:** StealthBomber<br>
**Terrain:** 256 × 256, Jungle<br>
**Trigger records:** 1403; 174 distinct meaningful triggers after filtering disabled actions, empty records and comments

Jungle world called Ersia, starting in Delros Village. Briefing credits StealthBomber and thanks {NQP}Fastjack and H.P_delron. This is the clearest cross-family credited connection.

**Internal description:**<br>
Great Rpg From The Maker Of Conquest And Oter Great rpg's " .Expect more Open Rpg's Coming This Summer and Hollowen "We Never Stop"<br>
But for Now Enjoy the Great "Adventure Open Rpg.<br>
-ADVENTURE Open Rpg-

## [Resident Evil: Open RPG FINAL](https://scmscx.com/map/jBHHYsT5)

**Credit:** 4th_Survivor<br>
**Terrain:** 128 × 128, Badlands<br>
**Trigger records:** 366; 354 distinct meaningful triggers after filtering disabled actions, empty records and comments

Smaller Badlands city map with Resident Evil characters, green herbs, character abilities and enemy spawns. Distinct setting and terrain layout.

**Internal description:**<br>
Create your own Resident Evil story.<br>
-Unique abilities<br>
-Unique characters<br>
-Unique beginning setup<br>
Created by : 4th_Survivor<br>
&lt;:FINAL:&gt;Version

## Specific trigger overlap

| Pair | Observed overlap | Interpretation |
| --- | --- | --- |
| Quests ↔ Legacies | Five gold-transfer triggers: civilian at a payment location + at least 1,000 gold → credit one of players 1–5, deduct 1,000 from the current player, move civilian back, preserve trigger. One additional gas-state unit-movement trigger. | Same small implementation after ignoring locations and execution-owner lists. Compatible with borrowing or a common convention; does not identify a parent map. |
| Quests ↔ Legends | Four gas-state movement triggers, keyed on gas values 1, 2, 3 and 7. | Shared interaction technique; the surrounding scripts differ. |
| Legends ↔ Resident Evil | Six semantically identical Always → disable shared vision for the other players → preserve trigger routines, including the same execution owners. | Standard vision-control block; weak lineage evidence. |
| Adventure ↔ Quests | Explicit thanks in Adventure briefing; zero whole-trigger matches even when text, locations and execution owners are ignored. | Credited connection is established; copying of terrain or trigger code is not established. |

## Terrain and limitations

No pair has an identical terrain section. Among the four 256 × 256 maps, exact tiles at the same coordinates match only about 0.6–2.9%; differences in tileset make those percentages descriptive rather than an ancestry score. A scan of diverse 16 × 16 terrain-group patches at four-tile intervals found no shared patterns except one repeated pattern along the top control strip in Legends and Adventure. There is no broad matched region in this screen.

Comparing one example per family cannot exclude an earlier common ancestor, extensive rewrites, tileset conversions, rotated terrain or smaller copied regions. Some location-name string indexes are malformed/obfuscated, so the binary trigger comparison uses location geometry rather than those names. The local parser reads meaningful action operands directly from CHK; the site’s readable trigger API appears to mislabel unit-count fields.

The local research script `compare.py` reproduces the comparison. Full machine-readable counts, trigger signatures and source indexes are in the local research file `results.json`; downloaded maps and metadata are in `data/`. Trigger indexes are zero-based. Binary layout reference: [CHK format](https://www.starcraftai.com/map-making/chk-format).
