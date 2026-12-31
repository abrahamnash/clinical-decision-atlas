# Clinical Decision Atlas

An open map of the decisions clinicians make, and where AI could safely help with each one.

**Status: version 0.3, a complete first pass.** It holds 2,758 decisions in 37 specialties and 1,357 clinical problems.

AI agents (Claude) drafted all of it. No clinician has checked any of it yet. Don't use this for patient care.

| Checking so far | Decisions |
| --- | --- |
| An AI acting as a senior specialist reviewed it | 1,935 |
| A second AI agent challenged it (pilot specialties) | 342 |
| Draft only | 481 |

**How accurate is it?** In a blind test, fresh AI specialists judged 68 random decisions: 41 right, 27 needing a change, none wrong. Those 27 are fixed, but the rest of the Atlas probably has faults at a similar rate. The commonest are an outdated or wrong guideline body and a missing option. Trust it for which decisions exist, not yet for the details.

## See it

Download the repo and open `map/index.html` in a browser. It opens on a 3D network: medicine at the centre, then specialties, clinical problems and decisions. Tap a dot to fly to it. You can also switch to a layered view, a grid or a list, and filter by specialty, AI readiness or level of clinician oversight.

## What each decision holds

| Field | Meaning |
| --- | --- |
| `question` | The decision, written as a question |
| `specialty`, `problem`, `stage` | Where it sits: specialty, clinical problem and one of nine stages of care |
| `options` | The realistic choices |
| `kind` | One of the ten decision types in DICTUM ([Ofstad 2016](https://doi.org/10.1136/bmjopen-2015-010098)) |
| `inputs` | What the clinician needs to know |
| `ai_task` | What an AI would do, such as predict, detect or recommend |
| `maturity` | AI readiness from 0 (human judgment) to 3 (the FDA has authorized a product for this kind of task) |
| `oversight` | A: AI acts, clinician audits. B: AI suggests, clinician confirms. C: clinician decides |
| `sources` | The body whose guidance should be checked. Not yet tied to a specific document |
| `status` | `draft`, `challenged` (a second AI agent tried to prove it wrong), `specialist` (an AI acting as a senior specialist reviewed it), `sourced` or `reviewed` (by a clinician) |

`maturity` and `oversight` are first estimates and the fields most worth arguing about.

## Change it

1. Edit a file in `data/deep/`. Each line is one decision. The format is at the top of `scripts/build.py`.
   `data/shared.csv` lists decisions that more than one specialty faces: each is kept once, under the specialty that usually makes it. `data/links.csv` joins related problems across specialties. If you reword a question, change it in `shared.csv` too.
2. Run `python scripts/build.py` to check every row and write the JSON and CSV files.
3. Run `python scripts/build_map.py` to rebuild the map.

Both scripts need only Python 3.9 or later.

## Grow it

The method, with the exact instructions each AI agent was given:

1. [`prompts/mapper.md`](prompts/mapper.md): one agent per specialty lists the decisions.
2. [`prompts/specialist.md`](prompts/specialist.md): another agent, acting as a senior specialist, corrects the list and adds what is missing.
3. [`prompts/find_duplicates.md`](prompts/find_duplicates.md): decisions listed twice are merged, and related ones linked.
4. [`prompts/blind_test.md`](prompts/blind_test.md): fresh agents judge a random sample.

What each reviewer changed, looked up and could not check is in `reports/specialists/`. The blind test is in `reports/blind-test/`.

**Next:** go condition by condition, tie each decision to a guideline that has been opened and dated, and get clinicians to review their own specialty.

## Scope

US guidance first, with Canadian differences marked. US government material is generally free to reuse. Most specialty society guidelines are copyrighted, so this project names and links them and never copies their text or flowcharts.

## Licence

Code: MIT. Data in `data/`: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
