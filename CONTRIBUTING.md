# How to help

You don't need to be both a doctor and a programmer. Pick the line that fits you.

| You are | The most useful thing you can do | How long |
| --- | --- | --- |
| **A clinician** | Correct ten decisions in your own specialty. Open an issue: "Correct a decision" | 30 minutes |
| **A clinician with a problem** | Tell us which decision gets missed or delayed where you work: "Claim a decision" | 5 minutes |
| **A developer** | Turn one decision into a kit, then make one invented part real | An evening to start |
| **A researcher** | Add a study or a dataset to the [toolkit's library](https://github.com/abrahamnash/ai-cdss-toolkit) | 30 minutes |
| **From a hospital** | Say which decision you would let a tool answer silently, with nobody seeing it | 5 minutes |

## Build something

```
git clone https://github.com/abrahamnash/ai-cdss-toolkit && pip install -e ai-cdss-toolkit
python -m cdss find "your problem"
python -m cdss new <id>
cd <id> && python run.py --page
```

Then follow the eight steps in the kit's README. Put it in your own repo, and add a line to [`community/tools.csv`](community/tools.csv).

## Fix a decision

- **Wrong or missing:** give its `id`, what is wrong, and a link to the guidance.
- **A rating you disagree with:** say which level you would give and why. Disagreement is worth recording.
- **Reviewing:** clinicians can change `status` to `reviewed`. Give your specialty and country.

## Rules

1. Write decisions in your own words. Don't paste guideline text, tables or flowcharts.
2. Give the document, its year and a link for every source.
3. Never add patient information, even if it looks anonymous.
4. Say what is invented. A number without a source is a placeholder.
5. Only a clinician may mark something as reviewed by a clinician.
