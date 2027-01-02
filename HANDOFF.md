# For whoever continues the work

Last updated 2 January 2027. Version 0.6. Visitors want the [README](README.md).

Start here, whichever account or person you are. This page covers the whole company site. The [Toolkit](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/HANDOFF.md) and [IV to Oral](https://github.com/abrahamnash/iv-to-oral-cdss/blob/main/HANDOFF.md) have their own short ones.

## The aim

Map the decisions physicians make. Build a tool for each, one at a time. Prove it with a hospital, then repeat. The physician stays in charge, and AI does a task by itself where that is responsible. Many sources feed the health record, and a tool runs over it in three layers: it works the answer out, shows why, and puts it in words. The idea is set out in [Intelligent Protocols](https://github.com/abrahamnash/sovereign-health/blob/main/papers/Intelligent-Protocols.pdf).

The name is **Clinical Decision Atlas**. It stays open source for now.

## The pages, and what makes them

| Page | Made from | By |
| :--- | :--- | :--- |
| [Home](https://abrahamnash.github.io/clinical-decision-atlas/) | `site/template.html` | `scripts/build_site.py` |
| [Tools](https://abrahamnash.github.io/clinical-decision-atlas/tools/) | `site/tools.html`, and the one list `TOOLS` in the script | `scripts/build_site.py` |
| The small picture on each tool | A few lines of Python each | `scripts/build_tool_art.py` |
| [Trust](https://abrahamnash.github.io/clinical-decision-atlas/trust/) | `site/trust.html` | `scripts/build_site.py` |
| [The map](https://abrahamnash.github.io/clinical-decision-atlas/map/) | `map/template.html` and the decisions | `scripts/build_map.py` |
| [Hospitals worldwide](https://abrahamnash.github.io/clinical-decision-atlas/world/) | `data/world/*.csv` | `scripts/build_world.py` |
| [Library](https://abrahamnash.github.io/clinical-decision-atlas/library/), [For hospitals](https://abrahamnash.github.io/clinical-decision-atlas/hospitals/) | Edited by hand. The library reads the Toolkit's `library/by-task/sources.json` | |
| The menu, footer, type and colors on every page | The Toolkit's `scripts/brand.py` | `python scripts/brand.py ../clinical-decision-atlas` from the Toolkit, then rebuild |

## How it should look and read

- **Precise.** Every line, number and word earns its place. Show one idea at a time.
- **The map and the technology lead.** Examples take one row of four, with "See more". Nobody should get lost in a single use case.
- Black, white and grey. Blue square, gold circle and red triangle mean only how far AI should go: acts, recommends, informs.
- Plain words a novice can follow, and the names clinicians use: diagnosis, investigation, treatment, dose.

## In progress

- **Hospitals, country by country.** Toronto is done in depth (254 places, 457 departments). Other regions are being brought to that level. The method is in [`prompts/world_places.md`](prompts/world_places.md), so anyone can take a country.
- **The ten first decisions.** All have a working prototype: nine in the Toolkit's [`prototypes/`](https://github.com/abrahamnash/ai-cdss-toolkit/tree/main/prototypes), and IV to Oral. A clinician has to check each one's judgements. The best data for each is in the Toolkit's [`open-data/ten.md`](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/open-data/ten.md).
- **Datasets.** A wider search is being merged into the [catalog](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/open-data/catalog/README.md).

## Where the decisions stand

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
