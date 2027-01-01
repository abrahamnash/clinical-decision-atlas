# Handoff: Clinical Decision Atlas

Last updated 2 January 2027. Start here to pick up the work in a new chat.

## State

- **Active project.** Version 0.5: 10,712 decisions, 37 specialties, 2,103 clinical problems. The deep pass and the January 2027 coverage round are finished.
- 7,169 decisions (67%) name at least one of about 3,250 documents. The rest name only a body, or "Local policy".
- The landing page is `index.html`, made from `site/template.html`. It opens the 3D map (`map/index.html`) and the hospital map (`map/hospitals.html`) inside itself. Every specialty has a page in `specialties/`.
- **Every specialty now has decisions in all nine stages of care** (`docs/COVERAGE.md`). Risk and prognosis was the gap: 275 before, 595 now.
- **It does not meet its own bar.** In the blind tests, 82% of the older decisions and 74% of the newest 807 were right as written, none were wrong. The bar is 90%. The newest stay marked `draft`.
- No clinician has reviewed anything.
- **Aim, from Abraham:** mostly find where AI can help a physician decide, and map the rest too. The map opens on those with AI readiness above 0; **All** shows every one.
- The three oversight levels are named by what AI does: A acts, B recommends, C informs. In B and C the physician decides. The codes and ratings did not change.

## Where things are

`README.md` is the front page and carries no process detail. How it was made, and every caveat, is in `docs/METHODS.md`. `docs/DATA.md` explains the files, `docs/COVERAGE.md` is generated. Stage 5 is now called "Risk and prognosis".

The toolkit's copy of this data is older than this. Run `python scripts/update_starter.py ../clinical-decision-atlas` there. Its `explore/` sorting doesn't know the new IDs yet.

## What the deep pass taught us

- Looking up guidance before writing raised the blind score from 60% to about 84%.
- A second AI examiner reading 250 decisions at a time changed the substance of 4% of them, and the blind score didn't move. Blind judges reading 25 at a time find faults in 17%. **Small batches find more.**
- About half of the new decisions had no guideline attached when written. Often a fitting one was already on file.

## Next step

Put one specialty in front of a clinician. Pick the smallest useful piece: 25 decisions, about 30 minutes. Compare the clinician's verdicts with the AI judges' before spending more on AI checking.

If more AI checking is wanted, have one agent judge 25 decisions at a time with [`prompts/blind_test.md`](prompts/blind_test.md), and apply its fixes. That is about 400 agents for the whole Atlas, so start with one specialty.

## New: from a decision to code

`python -m cdss new <id>`, in `ai-cdss-toolkit`, turns any decision here into a runnable three-layer kit. It uses a copy of this data, `cdss/starter/atlas.csv.gz`. After the decisions change, rebuild that copy with `python scripts/update_starter.py ../clinical-decision-atlas` in the toolkit. The map shows the command on every decision. `community/tools.csv` lists who is building what.

## Waiting on Abraham

- Which two or three clinicians could review their own specialty?
- **Switch on GitHub Pages?** Abraham decided on 1 January 2027 to make this repo and the toolkit public, and flips the switch himself on GitHub. After that, GitHub Pages can serve the whole landing page from the top folder. Then replace the claude.ai link in `README.md` (it appears several times) with the new address.

## How the data fits together

- `data/deep/*.txt` is the source. The five scripts in the README build everything else.
- The hospital map is a copy from `ai-cdss-toolkit`. After it changes there, run `python scripts/update_hospitals.py ../ai-cdss-toolkit`.
- `data/ids.csv` holds permanent IDs. Never reuse one. `data/retired_ids.csv` says where old ones went.
- `data/guidelines.csv` lists the documents. `opened` says how far AI read each one. `checked` says whether PubMed or Crossref has the same title for that link. `flag` marks a document that is retired, replaced or under question.
- `data/shared.csv` and `data/links.csv` join specialties.
- `prompts/deep/` and `scripts/deep/` hold the agents' instructions and the checks they ran. They expect a scratch folder called `work/`, which isn't kept.

## Known gaps

- Most documents were read only as abstracts, or seen only in search results.
- Pages of the AUA, NCCN and AAO were not opened, because their terms bar AI use.
- The 2026 hypertrophic cardiomyopathy guideline carries a notice of concern from its journal (23 December 2026). Those decisions rest on the 2024 version.
- Homepages of about 300 smaller bodies were filled in from memory and not opened, and 37 have none. In `data/sources.csv` they are marked `check_terms`.
- `reports/deep-pass/specialists/` says what each reviewer couldn't check and what a human should look at first.

## Rules to keep

- After any edit, run the five scripts in the README. The automatic check fails if the generated files are out of date.
- Name guidelines and link to them. Never copy their text. No NICE content.
- Only a clinician sets `reviewed`. No patient data.

## Sister projects

- `ai-cdss-toolkit`: the general designs. `explore/` sorts every decision here into an action, `library/` says what works, `open-data/` lists datasets, and `landscape/` lists hospitals and code by specialty.
- `gaucher-cdss`: the first tool, a working prototype on example patients. Each tool has its own repo.
