# CAT & MOUSE CPU — CONTEXT AUDIT AND CORRECTED CONCLUSIONS

27 Nov 2026

The previous claim that ten versions form one established code lineage was
too strong. Complete or nearly complete shop triggers can be instances of a
repeated purchase template. They do not by themselves establish a substantial
map inheritor. The revised network diagram should be read as candidate
similarities, not an established genealogy. This audit supersedes its broad
cross-family claim.

## STRONGLY SUPPORTED FAMILIES

1. Wetrix CPU series: internal v1 / v1.2, v2, v3. Early variant ordering is
   unresolved. Recovered raw matches already preserve numeric location IDs,
   in addition to trigger logic. v2/v3 share 70 raw stored triggers, including
   45 gameplay signatures under the original comparison; terrain agrees at
   95.2%. All four have identical configured SCV settings and effective
   ordinary Terran building permissions for their human players.
2. Winter -> DIRT family: 42 original gameplay signatures, retained Winter
   text and credits, 36 identical numeric custom-unit configurations among
   43 units customized by both files (34 also have the same configured name).
   All configured SCV stats, SCV weapon damage, human Terran building
   permissions and SCV training permissions match. Exact intermediate file
   revisions remain absent.
3. Eagle01 Cat Secret variants: all 69 raw triggers identical, same location
   IDs, same terrain, all 57 customized unit configurations identical, and
   identical effective build/training permissions. They differ elsewhere,
   including placements and location geometry, so are not identical files.

## WEAKER CROSS-FAMILY SIMILARITIES

Wetrix / Cat Secret / CPU-Stack / Jungle share closely similar shop logic.
Winter / Cat Secret share a flag/jail trigger with one changed Wait value.
DIRT / Cat Secret share two short cat-targeting routines after ignoring owner
selectors. These can indicate common older routines or borrowing; they are
not sufficient here to join the maps into one established inheritor lineage.
SCV configuration, broader unit settings and building permissions differ
materially across those branches.

## SCV CONFIGURATION

All rows below use custom unit settings, before upgrades or runtime changes.
Damage is the configured base damage for Fusion Cutter (weapon 13).
Time is stored training time in game frames; it is not a shop-trigger delay.
Cost is stored unit training cost, not the trigger-shop price.

```text
Map family        HP  Armor Damage Time(frames) Mineral Gas  SCV training allowed
Wetrix (all 4)    10    0     25      300          50    0   No
Winter / DIRT      1    0     50      300          50    0   No
Cat Secret (both) 15    5     50       15           5    0   Yes
CPU / Stack      10    0     50       15          25    0   Yes
Jungle           10    0     10      225          30    0   No
Garage           10    0     25      300          50    0   Yes
XL Better        50   10      5      300           0   10   No
```

All SCVs have zero configured shields. All have zero per-upgrade Fusion
Cutter damage bonus except Garage, which stores +1.
Names differ: Wetrix "SCV (25)"; Winter/DIRT "Tech Mouse ($25$)";
Cat Secret "SCV -=25=-"; CPU/Stack "Robotic Mouse -=25=-";
Jungle "Lego Toy (30)"; Garage "RObOt-WOrKer ($25)"; XL "Robotic Mouse".

## ORDINARY TERRAN BUILDING PERMISSIONS

These are effective PUNI permissions for every configured human in each
sample, resolving per-player/default flags. All configured human slots agree
within each map. These are permission lists, not runtime verification of
every visible or currently usable build button: resources, prerequisites,
placement and trigger behavior still matter. Add-ons are not included in
this SCV construction list because parent buildings construct them.

Wetrix: Command Center, Supply Depot, Barracks, Bunker.
Winter / DIRT: Wetrix's four + Academy and Engineering Bay.
Cat Secret: Command Center, Supply Depot, Barracks, Academy, Factory,
  Starport, Science Facility, Engineering Bay, Armory, Bunker.
CPU/Stack: Cat Secret's list minus Bunker.
Jungle: Cat Secret's list plus Missile Turret.
Garage: Command Center, Supply Depot, Barracks, Bunker.
XL Better: none of the ordinary SCV-constructed Terran building types enabled.
Refinery is disabled for all human players in all 12 sampled maps.

## LOCATION CONTEXT

The earlier pass canonicalized locations separately in each trigger. That
was insufficient to establish preserved relationships across a trigger block.
This audit retains the actual IDs for selected shop sequences and verifies
one consistent one-to-one location mapping across their chooser tiles,
shared chooser-return location, and shared purchased-unit spawn location.

Wetrix v1.2 vs Cat Secret, four shop records:
  Wetrix #34,36,38,39 <-> Cat Secret #4,5,7,8.
  Same chooser location IDs 2,4,6,7, shared return ID 16 and spawn ID 18.
  IDs 4,6,7 also have identical stored rectangles; 2,16,18 have changed ones.
  These are stronger shop-module similarities than an isolated SCV trigger,
  but are four instances of one template, not four distinct mechanisms.
  Selector unit changes from Dark Templar to Jim Raynor [Marine].

Cat Secret vs CPU/Stack, selected shop records:
  Shared return/spawn locations map consistently 16->10 and 18->22.
  SCV chooser 2->11; other product choosers are separate locations.
  The independent placement/name metadata confirms chooser/spawn roles,
  but locations and much of the merchandise have changed.

Cat Secret vs Jungle, selected shop records:
  Shared return/spawn locations map consistently 16->38 and 18->6.
  SCV chooser 2->25; other product choosers are separate locations.
  Again, this supports similar shop architecture, not direct map descent.

Cat Secret vs DIRT targeting routines:
  Cat Secret Maze 32 -> DIRT MazE 34; Mice 31 -> Mouseys 35, consistently
  in both matched records. These locations have different rectangles.
  They are a small two-trigger mechanism, not a large preserved block.

Selected mappings and full geometry are in context-evidence.json.

## BROADER CUSTOM SETTINGS CHECK

Comparing configured numeric HP/shield/armor/time/mineral/gas columns for
units customized in both maps, omitting names and weapon tables:
  Winter / Cat Secret: 0 of 28 identical.
  Wetrix v1.2 / Cat Secret: 3 of 32 identical.
  Jungle / Cat Secret: 0 of 44 identical.
  CPU/Stack / Cat Secret: 9 of 43 identical; only 3 also share custom names.
  DIRT / Cat Secret: 1 of 35 identical.
These counts are corroboration rather than a standalone ancestry metric;
stat edits do not disprove ancestry, and common/default-like values do not
prove it. In contrast, Winter/DIRT and the two Cat Secret variants preserve
much broader settings in addition to substantial trigger evidence.

## REPRODUCE

.venv/bin/python output/cat-mouse-cpu-lineage/context.py
Inputs: `data/*.chk`; source hashes were verified against SCMSCX metadata.
Output: context-evidence.json and context-summary.txt.
Original full source IDs, links and dates are in lineage-notes.txt.
Binary settings references:
https://docs.scmjs.dev/chk/unix/
https://docs.scmjs.dev/chk/puni/
