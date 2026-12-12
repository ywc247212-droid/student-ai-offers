# Student AI offers and campus access

A dated teaching dataset for checking who can claim a student AI benefit and when. Students and advisers can use it to compare a public trial, a usage credit and an institution-managed account.

## Files

| File | Unit of observation | What to look for |
| --- | --- | --- |
| [offers.csv](offers.csv) | One named offer, checked 2026-12-11 | Four records across Google, OpenAI and Anthropic. Filter by status, then read the deadline type. |
| [campus.csv](campus.csv) | One institution, product and affiliation | Ten Claude school profiles and the existing ChatGPT Edu observations, with university sources. |
| [RULES.md](RULES.md) | Classification protocol | Decide what counts as open and when to leave an answer unknown. |
| [ACTIVITY.md](ACTIVITY.md) | Classroom activity with answer key | Audit two claims against the sources without signing in or uploading student records. |
| [check.py](check.py) | Offline data check | Run `python check.py` with Python 3.9+ to validate the CSVs and list dated offers due for review. |

The [StudyOnAI tracker](https://studyonai.com/ai-student-discount) provides the current web view of the public offers.

This repository is a snapshot. Check the source on each row before relying on a benefit. The small, purposive sample supports source-checking and data-cleaning exercises. It cannot estimate how common these policies are.

## Reuse

Original tables and teaching notes © 2026 StudyOnAI, licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Credit StudyOnAI, identify the snapshot date and describe changes. The validation script uses the [MIT license](LICENSE). Linked policies and provider materials remain with their respective owners. No endorsement is implied.

## Campus review — 2026-12-12

The campus CSV now includes a ten-school Claude comparison. The seven added Claude entries are Pittsburgh, UW–Madison, Iowa, Boston University, Bowdoin, Champlain and Northeastern. Claude rows include an activation check, offboarding information and supplementary official sources where applicable. The existing ChatGPT Edu observations and the dated offers snapshot remain available.
