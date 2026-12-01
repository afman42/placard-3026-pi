# Working notes — Placard from 3026

Anchor: makefun anchor 8b042d3b0088b9b81a0a44ab25de87155be3dfdf / drand round 34446510.

Constraint check before drafting: exactly one sentence = exactly one `.` at the end (plus the `c.` abbreviation). So the curatorial opening must be joined with a comma, not a full stop, even though the kit example shows "Domestic ..., c. 2026. Used by ...".

## Candidates (each a different object)

**A. Smoke alarm** (264 ch)
> Domestic smoke alarm, c. 2026, sealed to the ceiling and running on a ten-year battery, chirped once every forty seconds when that battery failed, usually at night, until a householder stood on a chair at 03:00 and pressed a button that silenced it for nine hours.

**B. Internet router** (230 ch)
> Domestic internet router, c. 2026, a black plastic box on a shelf where the installer left it, rebooted by unplugging it for thirty seconds whenever the household video stream stuttered, its password still on a sticker underneath.

**C. Inkjet printer**
> Domestic inkjet printer, c. 2026, kept on a desk for four pages a month, and for the remaining hours displayed a warning that its cyan cartridge was low, which was true, and could not be dismissed.

**D. Dishwasher**
> Domestic dishwasher, c. 2026, loaded after dinner and started on a delay so it ran at night, washing twelve place settings in one hundred and forty minutes while its upper rack dropped, on average, one wine glass per month.

**E. Chest freezer**
> Domestic chest freezer, c. 2026, holding forty kilograms of food in a sealed box at -18 degrees, opened roughly twice a week, at which point a bag of peas was excavated from the bottom and the lid lowered again.

**F. Tupperware container**
> Domestic food container, c. 2026, sold in nested sets and used to carry lunch to a workplace, after which its base and its lid were stored in separate cabinets and never again united.

**G. Toaster**
> Domestic toaster, c. 2026, with two slots and a dial numbered one to seven, of which only two positions were ever selected, and whose crumb tray was cleaned once, in the first month of ownership.

**H. Humidifier**
> Domestic humidifier, c. 2026, filled each night from the kitchen tap and run for eight hours beside a bed, producing a visible column of vapour and, by the third week without cleaning, a smell householders compared to a swimming pool.

## Scoring (1-5 per criterion)

| # | Object | Subject | Wit | Specificity | Deadpan | Economy | Total |
|---|--------|---------|-----|-------------|---------|---------|-------|
| A | Smoke alarm | 5 | 5 | 5 | 5 | 4 | 24 |
| B | Router | 5 | 4 | 5 | 5 | 4 | 23 |
| C | Printer | 5 | 3 | 4 | 4 | 4 | 20 |
| D | Dishwasher | 5 | 3 | 4 | 5 | 4 | 21 |
| E | Chest freezer | 5 | 2 | 4 | 5 | 4 | 20 |
| F | Tupperware | 5 | 3 | 3 | 4 | 5 | 20 |
| G | Toaster | 5 | 3 | 4 | 4 | 5 | 21 |
| H | Humidifier | 5 | 3 | 4 | 4 | 4 | 20 |

Notes on the losers:
- C, F, G lean on a stock joke (ink always low / lost lids / crumb tray) — recognisable, not discovered.
- E has no quietly absurd fact at all, only an inventory.
- H's smell comparison is a simile doing the work; it announces its own joke.
- D is fine but reads as a spec sheet: numbers with nothing turned by them.
- B is the runner-up: the absurd fact (password still on the sticker, never changed) is real and stated flat, but the sentence carries two clauses of backstory.

Why A wins: three concrete particulars that only existed in this era — the sealed ten-year battery, the forty-second interval, the 03:00 chair. The quietly absurd fact is that the fix lasted nine hours and then the object resumed, which is stated as procedure, not as a punchline. No reader is addressed, nothing is softened, and the object is fresher than a robot vacuum.

## Refinement pass on A
Cut "running on" -> "on"; cut "usually at night" -> "always at night" (sharper, still true to the ritual); keep 03:00 for the collision with the "night" claim. Final wording below, verified in main.py.
