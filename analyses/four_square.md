# Four Square map comparison

| Version | SCMSCX map | First seen | Unique uploads | Earliest qualifying Unix timestamp | Recovered TRIG records |
| --- | --- | --- | ---: | ---: | ---: |
| Kutulus v1.3 | [j66y7c24](https://scmscx.com/map/j66y7c24) | Sep 2000 | 1 | 970251806 | 121 |
| Kutulus v2.0 | [6Vt9r2cg](https://scmscx.com/map/6Vt9r2cg) | Feb 2006 | 2 | 1140290528 | 128 |
| Kutulus v3.1 | [Ythx33fr](https://scmscx.com/map/Ythx33fr) | Aug 2000 | 34 | 967611342 | 130 |
| CMM-Ryan Redux | [gfxzGfrd](https://scmscx.com/map/gfxzGfrd) | Jan 2008 | 1 | 1200887806 | 3 |

First seen uses the SCMSCX timestamp heuristic for each exact version, with dates in America/New_York. Upload counts use distinct timestamp remainders modulo 3,600 after the January 1998 cutoff. Release dates remain unverified.

The recovered Kutulus force flags configure P1–P7 as enemies within the Players force and put the P8 Terran computer in Ball. The parser marks visible lobby capacity, force inventory, and classic hyper status uncertain because of malformed section tails. The recovered TRIG records contain zero Wait actions. Each Kutulus briefing contains text and brief timed waits, with no sound or portrait actions.

Versions 1.3 and 2.0 share 113 byte-identical TRIG records and 4,062 of 4,096 terrain tiles. Version 3.1 shares 101 TRIG records with 1.3 and 111 with 2.0, and 3,960 terrain tiles with each. Redux shares zero byte-identical TRIG records with the Kutulus files. Its three TRIG records use Set Resources, Defeat, and Victory.

## Scenario analysis

### Kutulus v1.3

Local source scenario: `data/j66y7c24.chk`
CHK SHA-256: `acaedfff125064e6b47629e3d74c3f9f0ba912aa9070e8ff8bae296fbf8d92ea`

Configured human slots: **7**; maximum visible lobby humans: **None** (uncertain).

| Slot | Controller | Race | Force |
| --- | --- | --- | --- |
| P1 | Human | Terran | 1 |
| P2 | Human | Terran | 1 |
| P3 | Human | Terran | 1 |
| P4 | Human | Terran | 1 |
| P5 | Human | Terran | 1 |
| P6 | Human | Terran | 1 |
| P7 | Human | Terran | 1 |
| P8 | Computer | Terran | 2 |

### Forces (uncertain)

- Force 1: Players; initial relationship within force: **uncertain**; assigned slots [1, 2, 3, 4, 5, 6, 7]; humans [1, 2, 3, 4, 5, 6, 7]; computers []; settings: random start.
- Force 2: Ball; initial relationship within force: **uncertain**; assigned slots [8]; humans []; computers [8]; settings: random start.
- Force 3: Force 3; initial relationship within force: **uncertain**; assigned slots []; humans []; computers []; settings: random start, allied, allied victory, shared vision.
- Force 4: Force 4; initial relationship within force: **uncertain**; assigned slots []; humans []; computers []; settings: random start, allied, allied victory, shared vision.

Alliance-changing triggers: **present**. Stored Set Alliance Status actions only; does not simulate execution, manual diplomacy, AI or EUD changes.
- TRIG #121, action 1; owners Force 1; conditions always; target selector 13, alliance status code 0.

### Hyper triggers: uncertain

Classic repeated-short-Wait hyper-trigger patterns; static analysis only.

Conditional/shortened patterns are candidates. EUD acceleration and switch-based hypers are not classified; absence applies only to this detector.

### Mission briefing (uncertain)

MBRF #3, action 2; owners All Players; enabled=True:

>
>
>             Four Square

MBRF #3, action 4; owners All Players; enabled=True:

> Begin by sending your observer to the start beacon. If you don't get a spot in the four square you must wait in line at the beacon.
>
> During the game your goal is to become king. If someone dies while your king, you get a point. First player to get 10 points wins!
>
> Try to avoid knocking the ball out-of-bounds next to your square. Also watch the ball's hit points, if it is destroyed in your square you go back in line...
>
> Good Luck!


### Briefing objectives (uncertain)

MBRF #3, action 1; owners All Players; conditions briefing; enabled=True:

> - Don't hit the ball out-of-bounds
> - Don't kill the ball in your square
> - Become king and get 10 points
>
> REQUIRES 4 PLAYERS


### In-game objectives (uncertain)

TRIG #1, action 3; owners Force 1; conditions always; enabled=True:

> - Don't hit the ball out-of-bounds
> - Don't kill the ball in your square
> - Become king and get 10 points


### Limitations

- UMS configuration, not a simulation of a particular lobby or game.
- Objective text is not proof of actual victory/defeat logic or which update is shown last.
- Auto text decoding uses UTF-8 then Windows-1252; use --encoding cp949 for legacy Korean maps.

### Parse warnings

- Section b'\x00\x00\x00\x00' at 380133 extends outside the file.

### Kutulus v2.0

Local source scenario: `data/6Vt9r2cg.chk`
CHK SHA-256: `eff5c5bf75e9bf5ef90eb520e84c33432153453dd2fd9ec3ca76f63ca3fdbc49`

Configured human slots: **7**; maximum visible lobby humans: **None** (uncertain).

| Slot | Controller | Race | Force |
| --- | --- | --- | --- |
| P1 | Human | Terran | 1 |
| P2 | Human | Terran | 1 |
| P3 | Human | Terran | 1 |
| P4 | Human | Terran | 1 |
| P5 | Human | Terran | 1 |
| P6 | Human | Terran | 1 |
| P7 | Human | Terran | 1 |
| P8 | Computer | Terran | 2 |

### Forces (uncertain)

- Force 1: Players; initial relationship within force: **uncertain**; assigned slots [1, 2, 3, 4, 5, 6, 7]; humans [1, 2, 3, 4, 5, 6, 7]; computers []; settings: random start.
- Force 2: Ball; initial relationship within force: **uncertain**; assigned slots [8]; humans []; computers [8]; settings: random start.
- Force 3: Force 3; initial relationship within force: **uncertain**; assigned slots []; humans []; computers []; settings: random start, allied, allied victory, shared vision.
- Force 4: Force 4; initial relationship within force: **uncertain**; assigned slots []; humans []; computers []; settings: random start, allied, allied victory, shared vision.

Alliance-changing triggers: **present**. Stored Set Alliance Status actions only; does not simulate execution, manual diplomacy, AI or EUD changes.
- TRIG #128, action 1; owners Force 1; conditions always; target selector 13, alliance status code 0.

### Hyper triggers: uncertain

Classic repeated-short-Wait hyper-trigger patterns; static analysis only.

Conditional/shortened patterns are candidates. EUD acceleration and switch-based hypers are not classified; absence applies only to this detector.

### Mission briefing (uncertain)

MBRF #3, action 2; owners All Players; enabled=True:

>
>
>             Four Square

MBRF #3, action 4; owners All Players; enabled=True:

> Begin by sending your observer to the start beacon. If you don't get a spot in the four square you must wait in line at the beacon.
>
> During the game your goal is to become king. If someone dies while your king, you get a point. First player to get 10 points wins!
>
> Try to avoid knocking the ball out-of-bounds next to your square. Also watch the ball's hit points, if it is destroyed in your square you go back in line...
>
> Good Luck!


### Briefing objectives (uncertain)

MBRF #3, action 1; owners All Players; conditions briefing; enabled=True:

> - Don't hit the ball out-of-bounds
> - Don't kill the ball in your square
> - Become king and get 10 points
>
> REQUIRES 4 PLAYERS


### In-game objectives (uncertain)

TRIG #1, action 3; owners Force 1; conditions always; enabled=True:

> - Don't hit the ball out-of-bounds
> - Don't kill the ball in your square
> - Become king and get 10 points


### Limitations

- UMS configuration, not a simulation of a particular lobby or game.
- Objective text is not proof of actual victory/defeat logic or which update is shown last.
- Auto text decoding uses UTF-8 then Windows-1252; use --encoding cp949 for legacy Korean maps.

### Parse warnings

- Section b'\x00\x00\x00\x00' at 396555 extends outside the file.

### Kutulus v3.1

Local source scenario: `data/Ythx33fr.chk`
CHK SHA-256: `a6ab1c3516809a3fc709c7af54184c869de08ad582913f8b26487923590e373d`

Configured human slots: **7**; maximum visible lobby humans: **None** (uncertain).

| Slot | Controller | Race | Force |
| --- | --- | --- | --- |
| P1 | Human | Terran | 1 |
| P2 | Human | Terran | 1 |
| P3 | Human | Terran | 1 |
| P4 | Human | Terran | 1 |
| P5 | Human | Terran | 1 |
| P6 | Human | Terran | 1 |
| P7 | Human | Terran | 1 |
| P8 | Computer | Terran | 2 |

### Forces (uncertain)

- Force 1: Players; initial relationship within force: **uncertain**; assigned slots [1, 2, 3, 4, 5, 6, 7]; humans [1, 2, 3, 4, 5, 6, 7]; computers []; settings: random start.
- Force 2: Ball; initial relationship within force: **uncertain**; assigned slots [8]; humans []; computers [8]; settings: random start.
- Force 3: Force 3; initial relationship within force: **uncertain**; assigned slots []; humans []; computers []; settings: random start, allied, allied victory, shared vision.
- Force 4: Force 4; initial relationship within force: **uncertain**; assigned slots []; humans []; computers []; settings: random start, allied, allied victory, shared vision.

Alliance-changing triggers: **present**. Stored Set Alliance Status actions only; does not simulate execution, manual diplomacy, AI or EUD changes.
- TRIG #128, action 1; owners Force 1; conditions always; target selector 13, alliance status code 0.

### Hyper triggers: uncertain

Classic repeated-short-Wait hyper-trigger patterns; static analysis only.

Conditional/shortened patterns are candidates. EUD acceleration and switch-based hypers are not classified; absence applies only to this detector.

### Mission briefing (uncertain)

MBRF #3, action 2; owners All Players; enabled=True:

>
>
>             Four Square

MBRF #3, action 4; owners All Players; enabled=True:

> Begin by sending your player to the start beacon. If you don't get a spot in the four square you must wait in line until a spot is available.
>
> During the game your goal is to advance to the king square. When your king you get a slammer and a wizard.  If someone dies while your king, you get a point. First player to get 10 points wins!
>
> Try to avoid knocking the ball out-of-bounds next to your square. Also, watch the ball's hit points, if it is destroyed in your square you go back in line...
>
> Good Luck!


### Briefing objectives (uncertain)

MBRF #3, action 1; owners All Players; conditions briefing; enabled=True:

> - Become king and get 10 points
> ___________
> Version: 3.1
> Created By: Kutulus
> Kutulus@hotmail.com


### In-game objectives (uncertain)

TRIG #1, action 3; owners Force 1; conditions always; enabled=True:

> - Become king and get 10 points
> ___________
> Version: 3.1
> Created By: Kutulus
> Kutulus@hotmail.com


### Limitations

- UMS configuration, not a simulation of a particular lobby or game.
- Objective text is not proof of actual victory/defeat logic or which update is shown last.
- Auto text decoding uses UTF-8 then Windows-1252; use --encoding cp949 for legacy Korean maps.

### Parse warnings

- Section b'\x00\x10\x00\x19' at 400734 extends outside the file.

### CMM-Ryan Redux

Local source scenario: `data/gfxzGfrd.chk`
CHK SHA-256: `f0024464e62e2a82013d096885e5cff106196175315d756213b5d10ef8774b74`

Configured human slots: **8**; maximum visible lobby humans: **8** (present).

| Slot | Controller | Race | Force |
| --- | --- | --- | --- |
| P1 | Human | User selectable | 1 |
| P2 | Human | User selectable | 1 |
| P3 | Human | User selectable | 1 |
| P4 | Human | User selectable | 1 |
| P5 | Human | User selectable | 1 |
| P6 | Human | User selectable | 1 |
| P7 | Human | User selectable | 1 |
| P8 | Human | User selectable | 1 |

### Forces (present)

- Force 1: Force 1; initial relationship within force: **allies**; assigned slots [1, 2, 3, 4, 5, 6, 7, 8]; humans [1, 2, 3, 4, 5, 6, 7, 8]; computers []; settings: random start, allied, allied victory, shared vision.
- Force 2: Force 2; initial relationship within force: **allies**; assigned slots []; humans []; computers []; settings: random start, allied, allied victory, shared vision.
- Force 3: Force 3; initial relationship within force: **allies**; assigned slots []; humans []; computers []; settings: random start, allied, allied victory, shared vision.
- Force 4: Force 4; initial relationship within force: **allies**; assigned slots []; humans []; computers []; settings: random start, allied, allied victory, shared vision.

Alliance-changing triggers: **absent**. Stored Set Alliance Status actions only; does not simulate execution, manual diplomacy, AI or EUD changes.

### Hyper triggers: absent

Classic repeated-short-Wait hyper-trigger patterns; static analysis only.

Conditional/shortened patterns are candidates. EUD acceleration and switch-based hypers are not classified; absence applies only to this detector.

### Mission briefing (absent)

No briefing text extracted; non-text actions are included in JSON.

### Briefing objectives (absent)

No objective-setting actions extracted.

### In-game objectives (absent)

No objective-setting actions extracted.

### Limitations

- UMS configuration, not a simulation of a particular lobby or game.
- Objective text is not proof of actual victory/defeat logic or which update is shown last.
- Auto text decoding uses UTF-8 then Windows-1252; use --encoding cp949 for legacy Korean maps.
