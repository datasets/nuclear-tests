Nuclear testing peaked at 178 explosions in 1962, and since 1998 only North Korea has tested. Every nuclear test explosion by country and year since 1945, 2,056 in all, from the Arms Control Association. From the Arms Control Association's Nuclear Testing Tally.

This is a frozen snapshot of the tally as last reviewed by the ACA in October 2025 (see Upkeep).

## What stands out

- **A Cold War phenomenon.** The US (1,030 tests) and the Soviet Union and Russia (715) carried out 1,745 of the 2,056 tests; 97% of all tests took place before 1990.
- **1962 was the peak**, with 178 explosions, the year before the Partial Test Ban Treaty ended atmospheric testing by the US, the Soviet Union and the UK.
- **Since 1998 only North Korea has tested**: six tests between 2006 and 2017. The last US test was in 1992 and the last Soviet test in 1990; Russia has not tested since independence.

## Data

### data/nuclear-tests-by-year.csv

One row per country and year from the country's first test, 1945-2017 (396 rows): `year`, `country` and `tests`. Years in which no country tested and which the ACA groups (1999-2005, 2007-2008) appear as zero rows for each country that had tested by then.

### data/nuclear-tests-by-type.csv

Atmospheric and underground tests by country (16 rows), as the ACA classifies them.

The counts are read from the ACA's two tables; footnote marks are dropped. The ACA counts India's and Pakistan's simultaneous explosions of May 1998 as one test each day, and does not count the bombings of Hiroshima and Nagasaki. Its US total rises to 1,054 if joint US-UK tests are included.

## Caveats

- **Counting conventions differ.** Other tallies (for example by SIPRI or national agencies) differ slightly in how they count salvoes and joint tests.
- **North Korea 2010.** A claim of low-yield North Korean tests in 2010 is not counted; the ACA notes it was largely refuted.

## Source and licence

Source: Arms Control Association, "The Nuclear Testing Tally", https://www.armscontrol.org/factsheets/nuclear-testing-tally (last reviewed October 2025), retrieved 19 December 2026. The numbers were read from the page's tables by `scripts/build.py`; `archive/SHA256SUMS` records the page's checksum (the page itself is not stored here).

Licence: the test counts are facts and are not subject to copyright; this table contains no text from the ACA. Please credit: Arms Control Association, The Nuclear Testing Tally.

## Upkeep

Frozen snapshot. If a country tests again, the ACA will update its tally; re-run `scripts/fetch.sh` and `python3 scripts/build.py` and update the figures quoted here.
