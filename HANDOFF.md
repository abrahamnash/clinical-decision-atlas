# Handoff: Clinical Decision Atlas

Last updated 31 December 2026. Start here to pick up the work in a new chat.

## State

- **Active project.** Version 0.3: 2,758 decisions, 37 specialties, 1,357 clinical problems.
- The 3D map is `map/index.html`. Every specialty has a page in `specialties/`.
- The first pass did not meet its own bar. In a blind test, 41 of 68 decisions were right, 27 needed a change and none were wrong. The bar is 90%.
- No clinician has reviewed anything.

## Next step

Run the deeper pass on 8 to 10 conditions in one specialty. Hematology is suggested, because it holds the diseases most often confused with Gaucher disease. Paste [`prompts/super_prompt.md`](prompts/super_prompt.md) into a new Claude Code session opened in this repo, and set CONDITIONS.

- **The rule that changed:** open the current guideline before writing a decision. Most faults came from guidelines named from memory.
- **Stop if** fewer than 27 of 30 sampled decisions are right. Fix the instructions before going on.
- **Size:** about 150 decisions for the trial. The whole of medicine might be 15,000 to 25,000, at several times the usage of the first pass. That is a rough estimate.

## Waiting on Abraham

- Which specialty goes first?
- Which two or three clinicians could review their own specialty?
- When should this repo go public? Once it is, GitHub Pages can serve the 3D map as a live link.

## How specialties were merged

Agents write rows to `data/deep/`. When two specialties held the same decision, one row was kept and the other specialty was listed in `data/shared.csv`. For new rows, use [`prompts/find_duplicates.md`](prompts/find_duplicates.md) and add the matches to that file by hand. The one-off script used the first time isn't here, and isn't needed.

## Known gaps

- 481 decisions are draft only. They were added by the specialist reviewers, and nobody has checked them.
- 110 smaller guideline bodies, about 5% of all source mentions, have no web link yet. `scripts/build_map.py` lists them.
- Guideline names are bodies and topics, not dated documents.
- Emergency medicine, cardiology and rare disease had an earlier, lighter process and weren't in the blind test.
- `reports/specialists/` says what each reviewer couldn't check and what a human should look at first.

## Rules to keep

- After any edit, run the three scripts in the README. The automatic check fails if the generated files are out of date.
- Name guidelines and link to them. Never copy their text. No NICE content.
- Only a clinician sets `reviewed`. No patient data.

## Sister projects

- `ai-cdss-toolkit`: the general method, with working code on made-up patients. Its `landscape/` folder is active: it lists the hospitals, code and datasets for each specialty. Its plan is to tag them with the decision IDs used here.
- `gaucher-cdss`: a plan for measuring Gaucher bone disease on MRI. Its next step is a free research tool.
