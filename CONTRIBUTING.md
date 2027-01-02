# Three easy ways in

You don't need to be both a clinician and a programmer.

| | What to do | Time |
| --- | --- | --- |
| **1. Correct a decision** | Pick one in [your own specialty](specialties/README.md) and [say what is wrong](https://github.com/abrahamnash/clinical-decision-atlas/issues/new?template=correct-a-decision.yml) | 10 minutes |
| **2. Add what's missing** | Found a paper, open project or dataset that helps with a decision? Add one row to [`sources.csv`](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/library/by-task/sources.csv) in the Toolkit | 10 minutes |
| **3. Build a tool, or a stronger engine** | [Claim a decision](https://github.com/abrahamnash/clinical-decision-atlas/issues/new?template=claim-a-decision.yml), then follow the steps below | An evening to start |

**From a hospital?** [Tell us which decision costs you most](https://github.com/abrahamnash/clinical-decision-atlas/issues/new?template=partner.yml), in beds, time or harm.

## Correct a decision

- **Wrong or missing:** give its ID, such as `orthop-050`, what is wrong, and a link to the guidance.
- **You would let AI go further, or less far:** say which level, and why. Disagreement is worth recording.
- **Changing the data yourself:** edit the one line in `data/deep/`, then run the [five scripts](docs/DATA.md). Only a clinician may set a decision to `reviewed`. Give your specialty and country.

## Build a tool

```
git clone https://github.com/abrahamnash/ai-cdss-toolkit
cd ai-cdss-toolkit
pip install -e .
python -m cdss find "your problem"
python -m cdss new <id>
```

Open `results/screen.html` in the new folder to see it, and follow its README. Keep it in your own repo, and add a line to [`community/tools.csv`](community/tools.csv).

## Rules

1. Write decisions in your own words. Never paste guideline text, tables or flowcharts.
2. Give the document, its year and a link for every source.
3. Never add patient information, even if it looks anonymous.
4. Say what is made up. A number without a source is a placeholder.
