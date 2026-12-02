# Detection rules and limits

Version 0.1 supports offline CHK data and SCM/SCX archives, using mpyq for MPQ metadata and crypto. The scenario extractor also handles encrypted sectors and zlib, bzip2 or PKWARE compression (the latter via dclimplode). Other compression masks and some protected archive layouts require another extractor. Never silently fall back to analyzing archive bytes as a CHK. The analyzer is self-contained and does not import the original project's map-specific scripts.

## Slots and forces

`OWNR` has 12 controller bytes; only P1–P8 contribute human lobby seats. Values 6 (human) and 2 (occupied human, unusual in a saved map) count as configured human slots. Values 1 and 5 are computers. Observer 9 is separate. Max visible humans also excludes human slots with out-of-range force IDs. Missing/invalid ownership or force data makes that capacity uncertain.

`FORC` stores eight zero-based assignments, four u16 name IDs and four flag bytes. Short sections are zero-padded; oversized sections are uncertain. Flags represent random starts, alliance, allied victory, and shared vision. Report initial flags, not presumed permanent alliances. Last valid fixed-section copies supply settings; malformed copies raise warnings. Incomplete section traversal downgrades inventories.

Explicitly report the initial same-force relationship: flag 0x02 means allies; without it, enemies (FFA within that force). Neither allied victory nor shared vision establishes the Allies flag. This is not a classification of the whole map's game mode. List TRIG action 57 (Set Alliance Status) separately with ownership, target selector, condition evidence and enabled state; its status is stored in bytes 24–25. Do not infer final alliances from the last stored action or assume diplomacy is symmetric. See [Set Alliance Status](https://docs.scmjs.dev/triggers/actions/#set-alliance-status).

## Hyper patterns

The classic rule requires at least 60 enabled Wait actions of 0–42 ms, preservation (action or record flag), only Wait/Preserve/Comment actions, Always or no enabled conditions, an enabled record, and resolved ownership with a possible participant. The threshold admits the usual 62/63-wait template without depending on one exact count. This identifies a recognizable construction, not proven runtime timing.

Only preserved triggers qualify for candidate review: an enabled Preserve Trigger action or the preserved record flag must be present. Non-preserved wait sequences are excluded entirely. Four or more enabled waits of 0–126 ms then trigger candidate review. Conditional, shortened, mixed-action and ownership-unresolved patterns stay uncertain; Never, disabled and ownerless preserved patterns are retained as inactive evidence. Disabled individual actions/conditions are excluded. Runtime-in-progress flags or unknown opcodes prevent a definitive negative.

The negative result means only no supported classic pattern was detected. Switch-based hyper constructions, EUD systems, exact wait blocking, player departures, and actual cycle frequency are not evaluated. Text mentioning “hypers” is not evidence.

## Briefing and objectives

`TRIG` and `MBRF` are distinct lists of 2400-byte records, concatenated across sections. Each record contains 16 conditions and 64 actions. Lists end at the first zero opcode; bytes beyond that point are not executable actions. Keep one-based record/action numbers and absolute offsets into the extracted CHK as evidence.

MBRF actions 3/8 contain briefing text, action 4 sets briefing objectives, and 2/8 reference sound filenames. Other briefing actions are retained with raw parameters in JSON. The initial condition must identify a mission briefing. TRIG action 12 sets in-game objective text. Store enabled, disabled and Never-conditioned occurrences separately through their metadata, rather than treating every stored string as active. Objective text may be cleared, overwritten or changed conditionally; it does not establish win conditions.

Strings use the last STR table, or STRx for known Remastered versions 64/206 when available. Zero IDs mean empty/default strings. Missing references remain invalid with warnings. Cleaned text strips control codes; raw decoded text is retained. Automatic decoding is UTF-8 then Windows-1252, not automatic language detection; legacy Korean needs `--encoding cp949`.

## Sources for maintaining the parser

- [scmJS CHK reference](https://docs.scmjs.dev/chk/): editor implementation documentation for section layout, controller codes and strings.
- [Trigger record layout](https://docs.scmjs.dev/triggers/the-trigger-record/): flags, disabled bits and action fields.
- [Briefing actions](https://docs.scmjs.dev/triggers/mission-briefing-actions/): separate MBRF action numbering.
- [TrigScript construction guidance](https://docs.scmjs.dev/trigscript/writing-triggers/): ordinary repeated-Wait hyper construction and wait-slot interactions.
- [mpyq implementation](https://github.com/eagleflo/mpyq): archive metadata and sector crypto primitives; [dclimplode](https://pypi.org/project/dclimplode/) supplies PKWARE decompression.

The user's examples establish the initial positive/negative calibration. Their other properties are parser observations, not independently editor-verified ground truth.
