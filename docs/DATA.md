# Data

[← Back to the Atlas](../README.md)

Everything is generated from the plain text files in `data/deep/`, one line per decision. The format is described at the top of `scripts/build.py`.

```bash
python scripts/build.py         # check every row, write JSON and CSV
python scripts/build_map.py     # rebuild the 3D map
python scripts/build_pages.py   # rebuild the specialty pages, the charts and the generated tables
python scripts/build_site.py    # rebuild the landing page, index.html
python scripts/build_hero.py    # redraw the picture at the top of the README
```

They need only Python 3.9 or later. Ready-made data: [`decision_points.json`](../data/decision_points.json) and [`.csv`](../data/decision_points.csv).

| Field | Meaning |
| :--- | :--- |
| `question`, `options` | The decision and its realistic choices |
| `specialty`, `problem`, `stage` | Where it sits, from prevention to follow-up |
| `inputs` | What the choice depends on |
| `kind` | One of ten decision types from [DICTUM](https://doi.org/10.1136/bmjopen-2015-010098) |
| `ai_task` | What an AI would do, such as predict, detect or recommend |
| `scaffold`, `scaffold_by` | Which of the [eleven clinical tasks](SCAFFOLDS.md) it is, by its code name, and who said so. Kept in [`scaffolds.csv`](../data/scaffolds.csv) |
| `clinical_task` | The same in words. It splits treatment in three: medicine, procedure, and place of care |
| `maturity` | How ready AI is, from 0 (human judgment) to 3 (an FDA-authorized product) |
| `oversight` | How far AI should go. A: it acts, and a clinician checks samples. B: it recommends. C: it informs. In B and C the clinician decides |
| `sources` | The body whose guidance should be checked |
| `guidelines` | The documents it rests on, listed in [`guidelines.csv`](../data/guidelines.csv). Empty when none was found |
| `status` | How far it has been checked. Only a clinician can set `reviewed` |

If you reword a question, change it in `data/ids.csv` and `data/shared.csv` too. The first keeps each decision's permanent `id`. The second lists decisions shared between specialties. IDs no longer in use are in `data/retired_ids.csv`.
