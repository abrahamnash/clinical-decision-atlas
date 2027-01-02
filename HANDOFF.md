# For whoever continues the work

Last updated 2 January 2027. Version 0.6. Visitors want the [README](README.md).

## Where it stands

- 12,810 decisions in 42 specialties. AI checked 9,905. The other 2,905 are marked `draft`.
- The newest blind check found 84% right as written. Our bar is 90%. No clinician has reviewed anything.
- About 7,400 decisions name a document. Most of the newest 2,090 name only a body or "Local policy".

## Do next

1. **Put one specialty in front of a clinician.** 25 decisions, about 30 minutes. Compare their verdicts with the AI judges' before spending more on AI checks.
2. If more AI checking is wanted, give each judge 25 decisions and [`prompts/blind_test.md`](prompts/blind_test.md). Small batches find more: judges reading 25 found faults in 17%, and an examiner reading 250 changed 4%.

## After a change

- `data/deep/*.txt` is the source. Run the [five scripts](docs/DATA.md) in order. The automatic check fails if the results are out of date.
- A new decision needs a clinical task first: `python scripts/tag_scaffold.py`.
- The Toolkit holds a copy. There, run `python scripts/update_starter.py ../clinical-decision-atlas`.
- The studies map comes from the Toolkit. Here, run `python scripts/update_hospitals.py ../ai-cdss-toolkit`.
- Never reuse an ID. `data/ids.csv` keeps them, and `data/retired_ids.csv` says where old ones went.

## Known gaps

- Most documents were read only as summaries, or seen only in search results.
- We did not open pages of the AUA, NCCN and AAO, because their terms bar AI use.
- The 2026 hypertrophic cardiomyopathy guideline carries its journal's notice of concern (23 December 2026). Those decisions rest on the 2024 version.
- About 300 websites of smaller bodies were filled in from memory, and 37 have none. They are marked `check_terms` in `data/sources.csv`.
- What each AI reviewer couldn't check is in [`reports/`](reports/README.md).

## Rules to keep

Name guidelines and link to them, and never copy their text. Only a clinician sets `reviewed`. No patient data.
