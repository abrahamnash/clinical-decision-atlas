<div align="center">

<a href="https://abrahamnash.github.io/clinical-decision-atlas/"><img src="assets/hero.svg" alt="Clinical Decision Atlas. Medicine is a chain of decisions, and we're mapping all of them." width="100%"></a>

**An open map of the decisions clinicians make, and where decision support can help.**

[![Checks](https://github.com/abrahamnash/clinical-decision-atlas/actions/workflows/check.yml/badge.svg)](https://github.com/abrahamnash/clinical-decision-atlas/actions/workflows/check.yml)
[![Code: MIT](https://img.shields.io/badge/code-MIT-1f6fb8)](LICENSE)
[![Data: CC BY 4.0](https://img.shields.io/badge/data-CC%20BY%204.0-1f6fb8)](https://creativecommons.org/licenses/by/4.0/)

[**Explore the map**](https://abrahamnash.github.io/clinical-decision-atlas/) &nbsp;·&nbsp; [Specialties](#specialties) &nbsp;·&nbsp; [Data](docs/DATA.md) &nbsp;·&nbsp; [Methods](docs/METHODS.md) &nbsp;·&nbsp; [Contribute](CONTRIBUTING.md)

<!-- auto:numbers -->
| **10,720** | **37** | **2,106** | **9** |
| :---: | :---: | :---: | :---: |
| decisions so far | specialties | clinical problems | stages of care |
<!-- /auto:numbers -->

</div>

> [!NOTE]
> **Research preview.** For planning research and products, not for patient care. Clinician review has not started. [How it was made and checked](docs/METHODS.md).

## Why an atlas

Most medical AI starts with a model and then looks for a use. **The Atlas starts with the decision.**

For each one it records the choices, the facts that separate them, the guidance behind them, how ready AI is, and how much say AI should have. That shows where a tool would change care, and where it wouldn't.

## What it covers

Every stage of care, from prevention to follow-up, in all 37 specialties.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/kinds-dark.svg">
  <img src="assets/kinds-light.svg" alt="Decisions in the Atlas by stage of care" width="840">
</picture>

[See the full coverage table](docs/COVERAGE.md), specialty by specialty, with the gaps marked.

## Explore

<a href="https://abrahamnash.github.io/clinical-decision-atlas/"><img src="assets/atlas.gif" alt="The network in 3D. It flies from medicine into cardiology, then heart attack, then one decision with its options." width="100%"></a>

<table>
<tr>
<td width="50%" valign="top">
<a href="https://abrahamnash.github.io/clinical-decision-atlas/"><img src="assets/layers.gif" alt="The layers view. Nine rings run from prevention at the top to follow-up at the bottom." width="100%"></a>
<br/><b>By stage of care.</b> The same decisions in the order a patient meets them.
</td>
<td width="50%" valign="top">
<a href="https://abrahamnash.github.io/clinical-decision-atlas/"><img src="assets/hospitals.gif" alt="A world map of cities where hospitals are studying clinical AI." width="100%"></a>
<br/><b>By hospital.</b> 1,294 running studies of clinical AI, in 862 cities.
</td>
</tr>
</table>

You can also run it yourself: choose **Code**, **Download ZIP**, unzip, and open `index.html`. Nothing to install.

## From a decision to care

```mermaid
flowchart LR
    A["<b>Map</b><br/>The decision, its<br/>options and its facts"] --> B["<b>Match</b><br/>Research, open data<br/>and hospitals"]
    B --> C["<b>Build</b><br/>One explained tool<br/>for one decision"]
    C --> D["<b>Prove</b><br/>Silent test, then<br/>a fair trial"]
    D --> E["<b>Use</b><br/>In the record,<br/>watched over time"]
    E -->|what we learn| A
    style A fill:#0b4a94,color:#fff,stroke:#0b4a94
    style B fill:#1f6fb8,color:#fff,stroke:#1f6fb8
    style C fill:#1f6fb8,color:#fff,stroke:#1f6fb8
    style D fill:#1f6fb8,color:#fff,stroke:#1f6fb8
    style E fill:#1f6fb8,color:#fff,stroke:#1f6fb8
```

Many good tools are built in research and never reach a patient. The Atlas gives each one a place: the decision it serves, the work around it, and the next step it needs.

| | Where |
| :--- | :--- |
| **Technology:** reusable designs that explain themselves | [AI-CDSS toolkit](https://github.com/abrahamnash/ai-cdss-toolkit) |
| **Research, hospitals and code,** by specialty | [Landscape](https://github.com/abrahamnash/ai-cdss-toolkit/tree/main/landscape) |
| **Open data** to build and test on | [Open data](https://github.com/abrahamnash/ai-cdss-toolkit/tree/main/open-data) |
| **What exists** for each problem | [Tools, studies, data, code and hospitals](https://abrahamnash.github.io/ai-cdss-toolkit/matches/) |
| **Our tools**, each for one decision | [Projects](https://github.com/abrahamnash/ai-cdss-toolkit/tree/main/projects) |
| **Worked examples** | [Drip to tablet](https://github.com/abrahamnash/iv-to-oral-cdss) · [Gaucher bone](https://github.com/abrahamnash/gaucher-cdss) |
| **Who is building what** | [Community list](community/tools.csv) |

Any decision can become a starting point for a tool:

```bash
git clone https://github.com/abrahamnash/ai-cdss-toolkit && pip install -e ai-cdss-toolkit
python -m cdss find "sepsis fluids"     # search the Atlas
python -m cdss new infect-027           # a small working kit for one decision
```

The kit runs on invented numbers, clearly marked, until you replace them.

## How far should AI go?

Each decision carries one of three levels. In two of them, the clinician always decides.

| Level | AI's role | Used for |
| :--- | :--- | :--- |
| **Acts** | AI acts, and a clinician checks samples | Only where a missed error does no serious harm |
| **Recommends** | AI recommends, and the clinician accepts or rejects | Most tests, drugs and doses |
| **Informs** | AI informs, and the clinician weighs it up | Major surgery, personal values, or where delay can kill |

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/readiness-dark.svg">
  <img src="assets/readiness-light.svg" alt="How ready AI is for each decision in the Atlas" width="840">
</picture>

## Specialties

Each page lists its clinical problems, and each problem opens into its decisions.

<!-- auto:specialties -->
<details open>
<summary><b>First contact</b> (1,866 decisions)</summary>

| Specialty | Decisions | AI acts | AI recommends | AI informs |
| :--- | ---: | ---: | ---: | ---: |
| [Primary care and prevention](specialties/primary-care-and-prevention.md) | 329 | 6 | 232 | 91 |
| [Emergency medicine](specialties/emergency-medicine.md) | 396 | 1 | 108 | 287 |
| [Pediatrics and newborn care](specialties/pediatrics-and-newborn-care.md) | 324 | 1 | 144 | 179 |
| [Geriatrics and palliative care](specialties/geriatrics-and-palliative-care.md) | 273 |  | 119 | 154 |
| [Public health, travel and occupational medicine](specialties/public-health-travel-and-occupational-medicine.md) | 273 |  | 144 | 129 |
| [Toxicology and poisoning](specialties/toxicology-and-poisoning.md) | 271 |  | 49 | 222 |

</details>

<details>
<summary><b>Organs and systems</b> (3,249 decisions)</summary>

| Specialty | Decisions | AI acts | AI recommends | AI informs |
| :--- | ---: | ---: | ---: | ---: |
| [Cardiology](specialties/cardiology.md) | 396 |  | 151 | 245 |
| [Pulmonology and sleep](specialties/pulmonology-and-sleep.md) | 272 |  | 132 | 140 |
| [Gastroenterology and liver](specialties/gastroenterology-and-liver.md) | 325 |  | 177 | 148 |
| [Nephrology](specialties/nephrology.md) | 274 | 1 | 154 | 119 |
| [Endocrinology and diabetes](specialties/endocrinology-and-diabetes.md) | 262 | 1 | 147 | 114 |
| [Hematology and transfusion](specialties/hematology-and-transfusion.md) | 272 |  | 101 | 171 |
| [Rheumatology](specialties/rheumatology.md) | 272 |  | 173 | 99 |
| [Allergy and immunology](specialties/allergy-and-immunology.md) | 268 |  | 220 | 48 |
| [Infectious disease](specialties/infectious-disease.md) | 324 |  | 186 | 138 |
| [Oncology](specialties/oncology.md) | 314 |  | 123 | 191 |
| [Dermatology](specialties/dermatology.md) | 270 | 1 | 193 | 76 |

</details>

<details>
<summary><b>Surgery and procedures</b> (2,520 decisions)</summary>

| Specialty | Decisions | AI acts | AI recommends | AI informs |
| :--- | ---: | ---: | ---: | ---: |
| [General surgery and trauma](specialties/general-surgery-and-trauma.md) | 281 |  | 42 | 239 |
| [Orthopedics and sports medicine](specialties/orthopedics-and-sports-medicine.md) | 270 | 2 | 97 | 171 |
| [Heart, chest and vascular surgery](specialties/heart-chest-and-vascular-surgery.md) | 273 | 1 | 28 | 244 |
| [Neurosurgery and spine](specialties/neurosurgery-and-spine.md) | 279 |  | 40 | 239 |
| [Plastic surgery and burns](specialties/plastic-surgery-and-burns.md) | 269 |  | 119 | 150 |
| [Urology](specialties/urology.md) | 279 |  | 112 | 167 |
| [Obstetrics and gynecology](specialties/obstetrics-and-gynecology.md) | 334 |  | 108 | 226 |
| [Anesthesia and pain](specialties/anesthesia-and-pain.md) | 271 |  | 95 | 176 |
| [Critical care](specialties/critical-care.md) | 264 | 1 | 97 | 166 |

</details>

<details>
<summary><b>Brain, mind and senses</b> (1,682 decisions)</summary>

| Specialty | Decisions | AI acts | AI recommends | AI informs |
| :--- | ---: | ---: | ---: | ---: |
| [Neurology and stroke](specialties/neurology-and-stroke.md) | 323 |  | 146 | 177 |
| [Psychiatry and addiction](specialties/psychiatry-and-addiction.md) | 270 |  | 137 | 133 |
| [Ophthalmology](specialties/ophthalmology.md) | 281 |  | 116 | 165 |
| [Ear, nose and throat](specialties/ear-nose-and-throat.md) | 273 |  | 130 | 143 |
| [Dental and oral health](specialties/dental-and-oral-health.md) | 273 | 2 | 191 | 80 |
| [Rehabilitation medicine](specialties/rehabilitation-medicine.md) | 262 |  | 154 | 108 |

</details>

<details>
<summary><b>Behind the diagnosis</b> (1,403 decisions)</summary>

| Specialty | Decisions | AI acts | AI recommends | AI informs |
| :--- | ---: | ---: | ---: | ---: |
| [Radiology](specialties/radiology.md) | 259 |  | 156 | 103 |
| [Pathology and laboratory](specialties/pathology-and-laboratory.md) | 273 | 1 | 161 | 111 |
| [Genetics and rare disease](specialties/genetics-and-rare-disease.md) | 348 | 1 | 107 | 240 |
| [Medication safety and care transitions](specialties/medication-safety-and-care-transitions.md) | 254 |  | 157 | 97 |
| [Nutrition and obesity medicine](specialties/nutrition-and-obesity-medicine.md) | 269 | 2 | 158 | 109 |

</details>
<!-- /auto:specialties -->

## Work with us

| You are | Start here |
| :--- | :--- |
| **A health system, insurer or public body** | [Tell us which decision costs you most](../../issues/new?template=partner.yml), in beds, time, money or harm |
| **A research group with a tool that has stalled** | [Add it to the map](../../issues/new?template=partner.yml) and say what it needs next |
| **A clinician** | [Correct a decision](../../issues/new?template=correct-a-decision.yml) in your own specialty. Ten minutes helps |
| **A developer** | [Claim a decision](../../issues/new?template=claim-a-decision.yml) and build from a kit |

Never post patient information. Issues are public, so keep anything confidential out of them too.

## Documentation

| | |
| :--- | :--- |
| [Coverage](docs/COVERAGE.md) | What is mapped in each specialty, and what is still thin |
| [Methods](docs/METHODS.md) | How decisions were found, checked and scored, and the known limits |
| [Data](docs/DATA.md) | Files, fields and how to rebuild everything |
| [Contributing](CONTRIBUTING.md) | How to correct, add, review or build |
| [Handoff](HANDOFF.md) | Current state and next steps |

## Scope, licence and citation

US guidance comes first, then Canadian. Guidelines are named and linked, never copied.

Code is [MIT](LICENSE). Data is [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/): use it freely and credit the Clinical Decision Atlas. To cite it, use [`CITATION.cff`](CITATION.cff) or GitHub's **Cite this repository** button.
