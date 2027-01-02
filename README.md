<div align="center">

<!--repos-->
**1. The decisions** &nbsp;→&nbsp; [2. The code](https://github.com/abrahamnash/ai-cdss-toolkit) &nbsp;→&nbsp; tools: [Drip to tablet](https://github.com/abrahamnash/iv-to-oral-cdss), [Gaucher bone](https://github.com/abrahamnash/gaucher-cdss)
<!--/repos-->

<a href="https://abrahamnash.github.io/clinical-decision-atlas/"><img src="assets/hero.svg" alt="Clinical Decision Atlas. Medicine is a chain of decisions, and we're mapping all of them." width="100%"></a>

**An open map of the decisions made in medicine, and the kind of AI each one needs.**

[![Checks](https://github.com/abrahamnash/clinical-decision-atlas/actions/workflows/check.yml/badge.svg)](https://github.com/abrahamnash/clinical-decision-atlas/actions/workflows/check.yml)
[![Code: MIT](https://img.shields.io/badge/code-MIT-1f6fb8)](LICENSE)
[![Data: CC BY 4.0](https://img.shields.io/badge/data-CC%20BY%204.0-1f6fb8)](https://creativecommons.org/licenses/by/4.0/)

[**Explore the map**](https://abrahamnash.github.io/clinical-decision-atlas/) &nbsp;·&nbsp; [Scaffolds](docs/SCAFFOLDS.md) &nbsp;·&nbsp; [Fields](#specialties) &nbsp;·&nbsp; [Data](docs/DATA.md) &nbsp;·&nbsp; [Methods](docs/METHODS.md) &nbsp;·&nbsp; [Contribute](CONTRIBUTING.md)

<!-- auto:numbers -->
| **12,810** | **42** | **2,785** | **11** |
| :---: | :---: | :---: | :---: |
| decisions so far | fields of medicine | clinical problems | scaffolds that fit them |
<!-- /auto:numbers -->

</div>

> [!NOTE]
> **Research preview.** For planning research and products, not for patient care. Clinician review has not started. [How it was made and checked](docs/METHODS.md).

## Why an atlas

Most medical AI starts with a model and then looks for a use. **The Atlas starts with the decision.**

For each one it records the choices, the facts that separate them, the guidance behind them, how ready AI is, and how much say AI should have. That shows where a tool would change care, and where it wouldn't.

## What kind of decision is it?

Cardiovert or medicate? Who gets the last bed? Is this scan normal? Every decision is sorted by what a clinician would call it. Behind those names sit eleven **scaffolds**: [ready-made code](https://github.com/abrahamnash/ai-cdss-toolkit/tree/main/scaffolds), one design for each kind.

<a href="docs/SCAFFOLDS.md"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/scaffolds-dark.svg">
  <img src="assets/scaffolds-light.svg" alt="Decisions by clinical kind: risk, investigation, diagnosis, choice of medicine, surgery or procedure, start or stop, dose, safety, consent, admit or discharge, beds, getting worse and follow-up. And how many have an FDA-authorized product." width="840">
</picture></a>

[What each one does, and why eleven](docs/SCAFFOLDS.md).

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

## What it covers

From the 911 call to the last follow-up, and from the surgeon to the ward clerk.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/kinds-dark.svg">
  <img src="assets/kinds-light.svg" alt="Decisions in the Atlas by stage of care" width="840">
</picture>

[Coverage by field, with the gaps marked](docs/COVERAGE.md).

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
| **Technology:** scaffolds that explain themselves | [AI-CDSS toolkit](https://github.com/abrahamnash/ai-cdss-toolkit) |
| **Research, hospitals and code,** by specialty | [Landscape](https://github.com/abrahamnash/ai-cdss-toolkit/tree/main/library/landscape) |
| **Open data** to build and test on | [Open data](https://github.com/abrahamnash/ai-cdss-toolkit/tree/main/open-data) |
| **What exists** for each problem | [Tools, studies, data, code and hospitals](https://abrahamnash.github.io/ai-cdss-toolkit/matches/) |
| **Our tools**, each for one decision | [Projects](https://github.com/abrahamnash/ai-cdss-toolkit/tree/main/projects) |
| **Worked examples** | [Drip to tablet](https://github.com/abrahamnash/iv-to-oral-cdss) · [Gaucher bone](https://github.com/abrahamnash/gaucher-cdss) |
| **Who is building what** | [Community list](community/tools.csv) |

Any decision can become a working tool. Take its ID to [**the one prompt**](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/prompts/BUILD.md), or start by hand:

```bash
git clone https://github.com/abrahamnash/ai-cdss-toolkit && pip install -e ai-cdss-toolkit
python -m cdss find "last ICU bed"      # search the Atlas
python -m cdss new hospit-017           # a working kit, built on the right scaffold
```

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

<a name="specialties"></a>

## Fields of medicine

Each page lists its clinical problems, and each problem opens into its decisions.

<!-- auto:specialties -->
<details open>
<summary><b>First contact</b> (2,122 decisions)</summary>

| Specialty | Decisions | AI acts | AI recommends | AI informs |
| :--- | ---: | ---: | ---: | ---: |
| [Primary care and prevention](specialties/primary-care-and-prevention.md) | 371 | 7 | 266 | 98 |
| [Emergency medicine](specialties/emergency-medicine.md) | 439 | 1 | 126 | 312 |
| [Pediatrics and newborn care](specialties/pediatrics-and-newborn-care.md) | 366 | 2 | 172 | 192 |
| [Geriatrics and palliative care](specialties/geriatrics-and-palliative-care.md) | 314 | 1 | 144 | 169 |
| [Public health, travel and occupational medicine](specialties/public-health-travel-and-occupational-medicine.md) | 316 |  | 178 | 138 |
| [Toxicology and poisoning](specialties/toxicology-and-poisoning.md) | 316 |  | 69 | 247 |

</details>

<details>
<summary><b>Organs and systems</b> (3,685 decisions)</summary>

| Specialty | Decisions | AI acts | AI recommends | AI informs |
| :--- | ---: | ---: | ---: | ---: |
| [Cardiology](specialties/cardiology.md) | 440 | 1 | 185 | 254 |
| [Pulmonology and sleep](specialties/pulmonology-and-sleep.md) | 311 | 1 | 161 | 149 |
| [Gastroenterology and liver](specialties/gastroenterology-and-liver.md) | 362 |  | 209 | 153 |
| [Nephrology](specialties/nephrology.md) | 314 | 3 | 183 | 128 |
| [Endocrinology and diabetes](specialties/endocrinology-and-diabetes.md) | 299 | 5 | 172 | 122 |
| [Hematology and transfusion](specialties/hematology-and-transfusion.md) | 317 |  | 134 | 183 |
| [Rheumatology](specialties/rheumatology.md) | 311 | 1 | 204 | 106 |
| [Allergy and immunology](specialties/allergy-and-immunology.md) | 308 | 2 | 248 | 58 |
| [Infectious disease](specialties/infectious-disease.md) | 359 |  | 212 | 147 |
| [Oncology](specialties/oncology.md) | 359 | 1 | 157 | 201 |
| [Dermatology](specialties/dermatology.md) | 305 | 4 | 219 | 82 |

</details>

<details>
<summary><b>Surgery and procedures</b> (2,897 decisions)</summary>

| Specialty | Decisions | AI acts | AI recommends | AI informs |
| :--- | ---: | ---: | ---: | ---: |
| [General surgery and trauma](specialties/general-surgery-and-trauma.md) | 324 | 1 | 73 | 250 |
| [Orthopedics and sports medicine](specialties/orthopedics-and-sports-medicine.md) | 310 | 3 | 127 | 180 |
| [Heart, chest and vascular surgery](specialties/heart-chest-and-vascular-surgery.md) | 314 | 1 | 48 | 265 |
| [Neurosurgery and spine](specialties/neurosurgery-and-spine.md) | 321 | 1 | 60 | 260 |
| [Plastic surgery and burns](specialties/plastic-surgery-and-burns.md) | 310 | 4 | 142 | 164 |
| [Urology](specialties/urology.md) | 318 | 1 | 142 | 175 |
| [Obstetrics and gynecology](specialties/obstetrics-and-gynecology.md) | 379 | 1 | 132 | 246 |
| [Anesthesia and pain](specialties/anesthesia-and-pain.md) | 316 | 2 | 124 | 190 |
| [Critical care](specialties/critical-care.md) | 305 | 3 | 123 | 179 |

</details>

<details>
<summary><b>Brain, mind and senses</b> (1,924 decisions)</summary>

| Specialty | Decisions | AI acts | AI recommends | AI informs |
| :--- | ---: | ---: | ---: | ---: |
| [Neurology and stroke](specialties/neurology-and-stroke.md) | 368 |  | 169 | 199 |
| [Psychiatry and addiction](specialties/psychiatry-and-addiction.md) | 310 | 1 | 161 | 148 |
| [Ophthalmology](specialties/ophthalmology.md) | 320 |  | 142 | 178 |
| [Ear, nose and throat](specialties/ear-nose-and-throat.md) | 310 | 3 | 159 | 148 |
| [Dental and oral health](specialties/dental-and-oral-health.md) | 312 | 8 | 215 | 89 |
| [Rehabilitation medicine](specialties/rehabilitation-medicine.md) | 304 | 6 | 185 | 113 |

</details>

<details>
<summary><b>Behind the diagnosis</b> (1,604 decisions)</summary>

| Specialty | Decisions | AI acts | AI recommends | AI informs |
| :--- | ---: | ---: | ---: | ---: |
| [Radiology](specialties/radiology.md) | 296 | 1 | 181 | 114 |
| [Pathology and laboratory](specialties/pathology-and-laboratory.md) | 318 | 1 | 199 | 118 |
| [Genetics and rare disease](specialties/genetics-and-rare-disease.md) | 392 | 3 | 134 | 255 |
| [Medication safety and care transitions](specialties/medication-safety-and-care-transitions.md) | 292 |  | 191 | 101 |
| [Nutrition and obesity medicine](specialties/nutrition-and-obesity-medicine.md) | 306 | 5 | 183 | 118 |

</details>

<details>
<summary><b>Running care</b> (578 decisions)</summary>

| Specialty | Decisions | AI acts | AI recommends | AI informs |
| :--- | ---: | ---: | ---: | ---: |
| [Hospital flow and scheduling](specialties/hospital-flow-and-scheduling.md) | 117 | 10 | 60 | 47 |
| [Nursing and bedside care](specialties/nursing-and-bedside-care.md) | 113 | 3 | 72 | 38 |
| [Ambulance and prehospital care](specialties/ambulance-and-prehospital-care.md) | 120 | 2 | 26 | 92 |
| [Infection prevention](specialties/infection-prevention.md) | 108 | 4 | 82 | 22 |
| [Clinic, records and messages](specialties/clinic-records-and-messages.md) | 120 | 7 | 70 | 43 |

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
