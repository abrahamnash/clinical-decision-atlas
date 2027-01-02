# Hospitals worldwide

**[See the map](https://abrahamnash.github.io/clinical-decision-atlas/world/).** Hospitals, clinics and departments we looked at one by one, whether or not they work with AI.

| File | Holds |
| :--- | :--- |
| [`places.csv`](places.csv) | Each place: what it is, its work with AI, and the decisions a tool could help it with |
| [`departments.csv`](departments.csv) | Departments and programs inside them |
| [`sources.csv`](sources.csv) | Where it comes from, and the credit owed |

- **We work with none of them,** and none has checked its entry.
- **AI gathered this** from public papers, study registers and websites. Mistakes are likely.
- **"None found"** means we looked and found nothing in public. There may be some.
- **"Decisions"** are our reading of what a place faces. They are not a request from it.
- Many map points mark the town, not the building.

To correct a place, edit `places.csv`, then run `python scripts/build_world.py`. Every claim about AI needs a source. Please don't add anyone's name, email or phone number.
