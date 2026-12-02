# NFL Blitz map comparison

All 29 candidates from the project’s saved SCMSCX search resolve to distinct scenario CHK hashes. The comparison uses the stored slots, forces, triggers, and briefing records from those files.

## Version differences

- **1.20 is the most circulated version in this batch.** It has 24 unique uploads, six lobby seats, two allied teams of three, and four classic hyper triggers. The earlier January 2007 timestamps belong to 1.07, 1.04, 1.09, and 1.16. Among these 29 IDs, 1.07 has the earliest qualifying timestamp, 284 seconds before 1.04. [1.20](https://scmscx.com/map/4fcdHH9g) · [1.07](https://scmscx.com/map/kb5DyyYV) · [1.04](https://scmscx.com/map/j3kfVHsV)
- **1.22 and all three 1.22L files have the same 907 trigger records in the same order.** The Jan 2011 1.22L differs from 1.22 in the terrain and placed-unit sections. The Sep 2020 variant also differs in version and rules sections. The Jan 2024 variant changes the string table and rules settings as well as terrain and units. [1.22](https://scmscx.com/map/r55TRj8z) · [Jan 2011 1.22L](https://scmscx.com/map/43c4d8VB) · [Sep 2020 1.22L](https://scmscx.com/map/sfhxHkf8) · [Jan 2024 1.22L](https://scmscx.com/map/VVhHcg42)
- **1.23 has seven confirmed human lobby seats.** It turns P7 into a Zerg human slot in the force named “Observer Spot. (New People)” and moves the classic hypers to the P3 computer. P7 has the Human runtime controller. The team seats remain P1/P2/P4 and P5/P6/P8, and 902 of 1.22’s 907 trigger records are byte-identical to records in 1.23. [1.23](https://scmscx.com/map/5T56xcD8)
- **1.28B and 2.01 also change the slot layout.** In the recovered 1.28B setup, P6 is a Terran computer on Away and P7 is a Zerg human in a separate force. In 2.01, the recovered setup is all Terran, with humans P1–P3 and P4–P6 on the two teams and computers P7 and P8 in separate forces. The 2.01 description credits iDoodler for the overhaul. Both maps have six configured humans and uncertain visible capacity. [1.28B](https://scmscx.com/map/dHb5ygYR) · [2.01](https://scmscx.com/map/cf29Hhrc)
- **Practice and NFL Blitz 2004 have different setups from the numbered competition maps.** Practice puts five Zerg human slots in one force with the Allies flag set and has three computers. Revelade’s NFL Blitz 2004 is all Terran, with three humans and one computer on each initially allied team. It contains 22 trigger records and shares zero byte-identical records with 1.22. Its description embeds 2/15/2004 and a force name embeds 2/22/2004. Its exact SCMSCX ID first appears in the timestamp heuristic in Jan 2025. [Practice](https://scmscx.com/map/cVVBjzrG) · [NFL Blitz 2004](https://scmscx.com/map/Tkz3yxxb)

## All candidates

“First seen” uses the SCMSCX timestamp heuristic for the exact map ID, with dates in America/New_York. Unique uploads count distinct timestamp remainders modulo 3,600 after the Jan 1998 cutoff. The names are the filenames from the saved search. A question mark indicates uncertain visible lobby capacity.

| Filename | Map ID | First seen | Unique uploads | Configured / visible humans | Recovered TRIG records | Classic hypers | Alliance actions | Briefing | MBRF objectives | TRIG objectives |
| --- | --- | --- | ---: | --- | ---: | --- | --- | --- | --- | --- |
| NFL_Blitz_1.20.scx | [4fcdHH9g](https://scmscx.com/map/4fcdHH9g) | Aug 2007 | 24 | 6 / 6 | 917 | present | present | present | present | present |
| NFL_Blitz_1.22.scx | [r55TRj8z](https://scmscx.com/map/r55TRj8z) | Jun 2010 | 16 | 6 / 6 | 907 | present | present | present | present | present |
| NFL_Blitz_1.07.scx | [kb5DyyYV](https://scmscx.com/map/kb5DyyYV) | Jan 2007 | 11 | 6 / ? | 436 | uncertain | present | uncertain | uncertain | uncertain |
| NFL_Blitz_1.04.scx | [j3kfVHsV](https://scmscx.com/map/j3kfVHsV) | Jan 2007 | 10 | 6 / ? | 422 | uncertain | present | uncertain | uncertain | uncertain |
| NFL_Blitz_1.22L.scx | [43c4d8VB](https://scmscx.com/map/43c4d8VB) | Jan 2011 | 9 | 6 / 6 | 907 | present | present | present | present | present |
| NFL_Blitz Practice V 1.0.scx | [cVVBjzrG](https://scmscx.com/map/cVVBjzrG) | Jul 2010 | 7 | 5 / ? | 83 | uncertain | present | uncertain | uncertain | uncertain |
| NFL_Blitz_1.19.scx | [tTqccVVd](https://scmscx.com/map/tTqccVVd) | Feb 2007 | 4 | 6 / 6 | 900 | present | present | present | present | present |
| NFL_Blitz_1.21.scx | [kg6d6TDj](https://scmscx.com/map/kg6d6TDj) | Jul 2015 | 3 | 6 / 6 | 906 | present | present | present | present | present |
| NFL_Blitz_1.30E(풋볼).scx | [DGVkYfdd](https://scmscx.com/map/DGVkYfdd) | Mar 2024 | 3 | 6 / ? | 851 | uncertain | uncertain | uncertain | uncertain | uncertain |
| (6)NFL Blitz 2004.scx | [Tkz3yxxb](https://scmscx.com/map/Tkz3yxxb) | Jan 2025 | 2 | 6 / 6 | 22 | absent | present | present | present | absent |
| NFL Blitz 1.51B EUD.scx | [r3f8HHGx](https://scmscx.com/map/r3f8HHGx) | Aug 2024 | 2 | 6 / ? | 1203 | uncertain | uncertain | uncertain | uncertain | uncertain |
| NFL_Blitz_1.22L.scx | [VVhHcg42](https://scmscx.com/map/VVhHcg42) | Jan 2024 | 2 | 6 / 6 | 907 | present | present | present | present | present |
| NFL_Blitz_1.33G.scx | [ByRdYTVb](https://scmscx.com/map/ByRdYTVb) | May 2024 | 1 | 6 / ? | 907 | uncertain | uncertain | uncertain | uncertain | uncertain |
| NFL_Blitz_1.28B.scx | [dHb5ygYR](https://scmscx.com/map/dHb5ygYR) | Mar 2024 | 1 | 6 / ? | 756 | uncertain | uncertain | uncertain | uncertain | uncertain |
| NFL_Blitz1.09UP.scx | [82ffsVDY](https://scmscx.com/map/82ffsVDY) | Jan 2007 | 1 | 6 / 6 | 436 | present | present | present | present | absent |
| NFL_Blitz_1.50B.scx | [tgdz8Yzx](https://scmscx.com/map/tgdz8Yzx) | Aug 2024 | 1 | 6 / ? | 1125 | uncertain | uncertain | uncertain | uncertain | uncertain |
| NFL_Blitz_1.50F.scx | [7tR8z9Y4](https://scmscx.com/map/7tR8z9Y4) | Jul 2024 | 1 | 6 / ? | 1191 | uncertain | uncertain | uncertain | uncertain | uncertain |
| NFL_Blitz_1.27G.scx | [Bxx39prt](https://scmscx.com/map/Bxx39prt) | Feb 2024 | 1 | 6 / ? | 745 | uncertain | uncertain | uncertain | uncertain | uncertain |
| NFL_Blitz_1.62F.scx | [Yrq74p9h](https://scmscx.com/map/Yrq74p9h) | Dec 2024 | 1 | 6 / ? | 1309 | uncertain | uncertain | uncertain | uncertain | uncertain |
| NFL_Blitz_1.22L.scx | [sfhxHkf8](https://scmscx.com/map/sfhxHkf8) | Sep 2020 | 1 | 6 / 6 | 907 | present | present | present | present | present |
| NFL_Blitz_1.62H.scx | [dY6zg2fB](https://scmscx.com/map/dY6zg2fB) | Dec 2024 | 1 | 6 / ? | 1356 | uncertain | uncertain | uncertain | uncertain | uncertain |
| NFL_Blitz_1.62E.scx | [2j7rGfqy](https://scmscx.com/map/2j7rGfqy) | Nov 2024 | 1 | 6 / ? | 1369 | uncertain | uncertain | uncertain | uncertain | uncertain |
| NFL_Blitz_2.01.scx | [cf29Hhrc](https://scmscx.com/map/cf29Hhrc) | Oct 2026 | 1 | 6 / ? | 71 | uncertain | uncertain | uncertain | uncertain | uncertain |
| NFL_Blitz_1.63C.scx | [tgxRV66k](https://scmscx.com/map/tgxRV66k) | Apr 2025 | 1 | 6 / ? | 1332 | uncertain | uncertain | uncertain | uncertain | uncertain |
| NFL_Blitz_1.28D.scx | [htx422qs](https://scmscx.com/map/htx422qs) | Mar 2024 | 1 | 6 / ? | 773 | uncertain | uncertain | uncertain | uncertain | uncertain |
| NFL_Blitz_1.50E.scx | [9fBtDxd9](https://scmscx.com/map/9fBtDxd9) | Jul 2024 | 1 | 6 / ? | 1144 | uncertain | uncertain | uncertain | uncertain | uncertain |
| NFL_Blitz_1.62J.scx | [T7x8y9r5](https://scmscx.com/map/T7x8y9r5) | Jan 2025 | 1 | 6 / ? | 1343 | uncertain | uncertain | uncertain | uncertain | uncertain |
| NFL_Blitz_1.16.scx | [pBYzx3sb](https://scmscx.com/map/pBYzx3sb) | Jan 2007 | 1 | 6 / 6 | 837 | present | present | present | present | absent |
| NFL_Blitz_1.23.scx | [5T56xcD8](https://scmscx.com/map/5T56xcD8) | Jan 2016 | 1 | 7 / 7 | 909 | present | present | present | present | present |

## Triggers, briefing, and objectives

- **Competition setup in 1.20 and 1.22.** Home is P1/P2/P4 Protoss and Away is P5/P6/P8 Terran. Each human force starts allied internally. P3 and P7 are Zerg computers in separate forces. P7’s force has its Allies flag clear. Five enabled Set Alliance Status actions per version allow alliances to change. For 1.20 these are TRIG #19 actions 1–3, #421 action 1, and #432 action 2. For 1.22 these are TRIG #7 actions 1–3, #410 action 1, and #421 action 2. [1.20](https://scmscx.com/map/4fcdHH9g) · [1.22](https://scmscx.com/map/r55TRj8z)
- **Classic hypers.** In 1.09, 1.16, 1.19, 1.20, 1.21, 1.22, and all three 1.22L variants, TRIG #1–4 belong to P7 and each contains 62 enabled 0 ms Waits, preservation, and Always conditions. In 1.23, TRIG #1–3 use that pattern for P3. The recovered 1.04 and 1.07 candidates have four preserved 62×0 ms Wait records under All Players and Always, at #12–15 and #24–27 respectively. Practice has five such candidates under All Players and Always at #1–5. Their malformed tails make ownership and inventory uncertain. No classic Wait-based hypers were detected in Revelade’s map. [1.09](https://scmscx.com/map/82ffsVDY) · [1.04](https://scmscx.com/map/j3kfVHsV) · [1.07](https://scmscx.com/map/kb5DyyYV) · [Practice](https://scmscx.com/map/cVVBjzrG) · [NFL Blitz 2004](https://scmscx.com/map/Tkz3yxxb)
- **Mission briefing.** The competition briefing repeats “NFL Blitz” and uses portraits, timed waits, and WAV playback. In 1.20 and 1.22 its audience is P1/P2/P4/P5/P6/P8. Revelade’s map uses waits, WAV playback, and one briefing objective for All Players. The later 1.63C briefing advertises timed games, two-point conversions, overtime, jukes, hit sticks, fumbles, and out-of-bounds play to the six team slots. [1.20](https://scmscx.com/map/4fcdHH9g) · [1.22](https://scmscx.com/map/r55TRj8z) · [NFL Blitz 2004](https://scmscx.com/map/Tkz3yxxb) · [1.63C](https://scmscx.com/map/tgxRV66k)
- **Briefing objectives (MBRF).** 1.04’s recovered “BETA TEST VERSION 2” card targets P1–P4. 1.07’s two copies target P1–P8. 1.09 uses “Competition Edition, Beta 3” for P1–P8. 1.20 and 1.22 build up to “Competition Edition, FINAL” with Koltz and ShadowRune credits for the six team slots. 1.30E uses “Competition Edition” and adds update credits for m.0.n.3.y and Ultraviolet. [1.04](https://scmscx.com/map/j3kfVHsV) · [1.07](https://scmscx.com/map/kb5DyyYV) · [1.09](https://scmscx.com/map/82ffsVDY) · [1.20](https://scmscx.com/map/4fcdHH9g) · [1.22](https://scmscx.com/map/r55TRj8z) · [1.30E](https://scmscx.com/map/DGVkYfdd)
- **In-game objectives (TRIG).** 1.20 and 1.22 each store one “Competition Edition, FINAL” objective with the same credits and six-player audience. 1.09, 1.16 and Revelade’s map have no in-game Set Mission Objectives action detected. In 1.63C, the recovered action stores an empty string for Forces 1 and 2. [1.20](https://scmscx.com/map/4fcdHH9g) · [1.22](https://scmscx.com/map/r55TRj8z) · [1.09](https://scmscx.com/map/82ffsVDY) · [1.16](https://scmscx.com/map/pBYzx3sb) · [NFL Blitz 2004](https://scmscx.com/map/Tkz3yxxb) · [1.63C](https://scmscx.com/map/tgxRV66k)

## Coverage

The parser recovered useful data from 18 scenarios with malformed section tails. Where inventory is uncertain, the recovered data supports only the observed settings and records. Classic hyper results describe stored Wait patterns. EUD and switch-based timing, live lobby behavior, and victory conditions were outside the check.

The companion JSON contains each CHK SHA-256, earliest qualifying Unix timestamp, per-slot controller/race/force, force flags, trigger evidence, all recovered briefing and objective entries in order, and parser warnings.
