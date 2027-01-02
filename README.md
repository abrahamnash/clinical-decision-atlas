<!--repos-->
**Atlas** &nbsp;·&nbsp; [Toolkit](https://github.com/abrahamnash/ai-cdss-toolkit) &nbsp;·&nbsp; [IV to Oral](https://github.com/abrahamnash/iv-to-oral-cdss)
<!--/repos-->

# Clinical Decision Atlas

<a href="https://abrahamnash.github.io/clinical-decision-atlas/map/"><img src="assets/hero.svg" alt="We start with the decision. One decision, X-ray this injured ankle or treat it as a sprain, is joined to its choices. Beside it, thousands of decisions form a moving network." width="100%"></a>

**Clinical AI starts with the decision. This is an open map of the decisions physicians make, and how far AI should go with each one.**

> **Research only. No clinician has reviewed it. Never use it for patient care.**

<!-- auto:numbers -->
**12,810 decisions, 42 specialties, 2,785 clinical problems.** AI wrote all of them, and other AI agents checked 9,905.
<!-- /auto:numbers -->

## Try it

**[Open the map](https://abrahamnash.github.io/clinical-decision-atlas/map/)**, then search for a problem you know. Nothing to install.

<a href="https://abrahamnash.github.io/clinical-decision-atlas/map/"><img src="assets/atlas.webp" alt="Typing headache scan into the map. 117 decisions light up, then one opens with its choices." width="100%"></a>

<a href="https://abrahamnash.github.io/clinical-decision-atlas/map/"><img src="assets/layers.webp" alt="The layers view: the same decisions in nine rings, from prevention to follow-up" width="49%"></a> <a href="https://abrahamnash.github.io/clinical-decision-atlas/map/hospitals.html"><img src="assets/hospitals.webp" alt="A world map of cities with running studies of clinical AI" width="49%"></a>

The network, the order a patient meets each decision, and 1,294 running studies in 862 cities.

## How it works

Healthcare AI is scattered across thousands of papers and products. We map the physician's job decision by decision, so each tool has a place. The physician stays in charge, and AI does a task by itself where that is responsible.

Every decision is written the same way. This one is `orthop-050`.

| Part | In this one |
| :--- | :--- |
| **The moment** | An injured ankle or knee in the clinic |
| **The decision** | X-ray it, or treat as a sprain? |
| **The choices** | X-ray. No X-ray, with advice on when to return. Re-examine in a few days |
| **What it turns on** | Where it is tender, whether they can take four steps, age, force of the injury, numbness |
| **How far AI should go** | ● **It recommends**, and the clinician decides. Elsewhere it ■ **acts**, and a clinician checks samples, or ▲ only **informs** |

Each one names its clinical task, such as diagnosis or dose. That leads to a tool in three layers: it **works the answer out**, **shows why**, and **puts it in words**. [See the tools, and the research and code inside them](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/library/by-task/README.md).

## A few of the tools

Four of many. Each opens on its own page.

| <a href="https://abrahamnash.github.io/iv-to-oral-cdss/app/"><img src="https://abrahamnash.github.io/clinical-decision-atlas/assets/tools/iv.webp" alt="Switch to tablets today?" width="200"></a> | <a href="https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/test/example/"><img src="https://abrahamnash.github.io/clinical-decision-atlas/assets/tools/test.webp" alt="Which test first, if any?" width="200"></a> | <a href="https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/estimate/example/"><img src="https://abrahamnash.github.io/clinical-decision-atlas/assets/tools/estimate.webp" alt="Who needs help after going home?" width="200"></a> | <a href="https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/watch/example/"><img src="https://abrahamnash.github.io/clinical-decision-atlas/assets/tools/watch.webp" alt="Call the team now?" width="200"></a> |
| :--- | :--- | :--- | :--- |
| **[Switch to tablets today?](https://abrahamnash.github.io/iv-to-oral-cdss/app/)**<br>Prototype | **[Which test first, if any?](https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/test/example/)**<br>Example | **[Who needs help after going home?](https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/estimate/example/)**<br>Example | **[Call the team now?](https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/watch/example/)**<br>Example |

**[See all the tools](https://abrahamnash.github.io/clinical-decision-atlas/tools/#all)**

## Does it work?

Not well enough yet. Fresh AI judges read random decisions without knowing who wrote them. Our bar is 90% right as written.

| Blind check | Judged | Right | To change | Wrong |
| :--- | ---: | ---: | ---: | ---: |
| First | 68 | 60% | 27 | 0 |
| Main | 148 | 82% | 26 | 0 |
| Third | 150 | 74% | 39 | 0 |
| **Newest** | **300** | **84%** | **49** | **0** |

AI judges are no substitute for clinicians. [How it was made and checked](docs/METHODS.md).

## Find your way

- [Specialties](specialties/README.md): every decision, to read
- [Clinical tasks](docs/SCAFFOLDS.md): the eleven things a decision can ask for
- [Coverage](docs/COVERAGE.md): what is thin or missing
- [Data](docs/DATA.md): files, fields and how to rebuild them
- [Existing tools and studies](https://abrahamnash.github.io/ai-cdss-toolkit/matches/), for each clinical problem
- [Who is building what](community/README.md)

## Help and licence

**Clinicians:** [correct a decision](https://github.com/abrahamnash/clinical-decision-atlas/issues/new?template=correct-a-decision.yml). Ten minutes helps. **Everyone else:** [three easy ways in](CONTRIBUTING.md). For a private word, [write to Abraham Nash](https://www.linkedin.com/in/abraham-nash-866502270/), a medical doctor and computer scientist. Never post patient information.

Code is under [MIT](LICENSE). Data is under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/): use it freely and [credit the Atlas](CITATION.cff).
