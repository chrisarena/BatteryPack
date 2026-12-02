# Basketball versions

**Playtest MillenniumArmy’s All-Star and MisTeeq’s Street v8 side by side.** Both have the shuttle game: unload the Archon to shoot, steal or block, and unload a teammate’s designated passenger to pass. All-Star is the useful reference for the original designer’s rules. Street v8 has the highest deduplicated count among these 18 archive IDs (54) and represents the later community game.

## What changed on the court

| Version | Change and evidence |
|---|---|
| GgG → Perfect | The original advertises first to 15. Perfect’s own fix list covers dropped balls, shots getting stuck, accidental auto-shooting after a steal/block inside the two-point zone, and spider mines obstructing movement. The two archived Perfect IDs have identical CHK hashes. |
| Experts → BEST | BEST credits an intervening Experts edition, missing from this set. BEST offers four victory conditions: first to 15, first to 22, or high score after five or ten minutes. The exact revision introducing each mode is unknown. |
| BEST → All-Star | MillenniumArmy reports fixing late-game lag. All-Star adds a yes/no curve-mode prompt absent from BEST; this is the strongest match for the optional feature mentioned in its briefing. The four victory choices remain. |
| All-Star → 3pt / No Stat | These edits credit 3pt[NeKo] for removing stats. The two share all 270 recovered gameplay-trigger signatures. The “3pt” name alone is poor evidence for a scoring change: three-point shots already appear in Perfect. |
| All-Star → SC version | XtremeRunner’s edit retains 269 gameplay-trigger signatures from All-Star. A distinct scoring or control change has not been established. |
| Street v3 → v6 | The recovered game triggers are byte-identical. v6 advertises anti-maphack and normal observer speed. Placed unit records rise from 202 to 288; unit settings and upgrade permissions also change. |
| Street v6 → v8 | Still the same stored game triggers. Placed unit records rise to 492. Terrain, trigger locations and the briefing change. Passing instructions now identify teammates by color (e.g. blue and teal) instead of slot numbers. Identical trigger code can still behave differently when its locations move. |
| Street vX / vPatch / v1.14 / vTest2 | vX identifies itself as a v6 modification by E[Rock]R. The other three identify internally as v8. vPatch retains all 270 v8 gameplay signatures; vTest2 shares 270 with vPatch. v1.14 shares only 229 with v8. A specific player-facing fix for those filenames remains unverified. |
| Sarin PRO BETA02 → BETA08 | 616 → 827 recovered gameplay triggers, with 513 in common. This is a substantial rules-script revision; the available English evidence does not establish which changes a player would notice. |
| RealNewNewbie 2.1 | Separate comparison file. Direct ancestry from the MillenniumArmy game has not been established. |

## Hyper triggers by exact file

**17 of 18 archive IDs contain preserved 63 × Wait(0) blocks.** The exception is RealNewNewbie 2.1. The analyzer marks the 17 as uncertain for runtime activation. Some blocks depend on a switch and some have unresolved force ownership. These are recognizable stored hyper-trigger patterns; effective in-game cadence was not measured.

| Edition | First seen | Unique uploads | Preserved 63-wait blocks | First matching record / condition |
|---|---|---:|---:|---|
| [GgG / Korean filename](https://scmscx.com/map/D8H8Vsxj) | Oct 2003 | 13 | 16 | #78, Force 3, always |
| [GgG - PE / Perfect Edition](https://scmscx.com/map/tRyG6rtD) | Oct 2003 | 24 | 16 | #84, Force 3, always |
| [Perfect Edtion](https://scmscx.com/map/dgYkR7qr) | Feb 2007 | 6 | 16 | #84, Force 3, always |
| [BEST Edition](https://scmscx.com/map/4Hpf3rzt) | Dec 2003 | 43 | 26 | #89, Force 3, conditional |
| [All-Star Edition](https://scmscx.com/map/k9xdk9dh) | Feb 2004 | 38 | 26 | #89, Force 3, conditional |
| [3pt](https://scmscx.com/map/3BTfD9YG) | Apr 2004 | 12 | 26 | #89, Force 3, conditional |
| [No Stat](https://scmscx.com/map/8p9q3c3d) | Jun 2004 | 27 | 26 | #89, Force 3, conditional |
| [All.Star / SC version](https://scmscx.com/map/36g2Vphp) | Jul 2007 | 10 | 26 | #89, Force 3, conditional |
| [Street v3](https://scmscx.com/map/gB3dddy4) | Nov 2004 | 10 | 26 | #89, Force 3, conditional |
| [Street v6](https://scmscx.com/map/rjkYR3Gp) | May 2006 | 13 | 26 | #89, Force 3, conditional |
| [Street v8](https://scmscx.com/map/c29cxfV2) | Aug 2006 | 54 | 26 | #89, Force 3, conditional |
| [Street vPatch](https://scmscx.com/map/59yTHryk) | Oct 2006 | 36 | 26 | #89, Force 3, conditional |
| [Street vX](https://scmscx.com/map/r8g9rrgp) | Jan 2007 | 6 | 26 | #89, Force 3, conditional |
| [Street v1.14](https://scmscx.com/map/rV55kYHH) | May 2007 | 27 | 26 | #89, Force 3, conditional |
| [Street vTest2](https://scmscx.com/map/qsz62YT3) | Dec 2008 | 11 | 26 | #91, Force 3, conditional |
| [PRO vBETA02](https://scmscx.com/map/5r74TGd6) | Aug 2013 | 8 | 26 | #304, Force 3, always |
| [PRO vBETA08](https://scmscx.com/map/3qdsxsq2) | Apr 2016 | 6 | 26 | #472, Force 3, always |
| [Starcraft Basketball 2.1](https://scmscx.com/map/h7t68qRG) | Sep 2003 | 13 | 0 | — |

First seen and upload counts use the SCMSCX timestamp heuristic. These 18 IDs include 17 distinct scenario hashes. Protected or irregular data limits comparisons to recovered sections. The local research file `lineage-notes.txt` documents the underlying comparisons and attribution.
