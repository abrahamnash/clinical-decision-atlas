<div align="center">

# Clinical Decision Atlas

### Mapping every decision in medicine and surgery, so we can build the right tool for each one.

<a href="#see-it-move"><img src="assets/atlas.gif" alt="The Atlas turning in 3D. It flies from medicine into cardiology, then heart attack, then one decision with its options." width="840"></a>

[**Explore the specialties**](#explore-the-37-specialties) · [**Test yourself**](#would-you-let-ai-decide) · [**Open the 3D map**](#see-it-move) · [**Help build it**](#help-build-it)

<!-- auto:numbers -->
| **2,758** | **37** | **1,357** | **9** |
| :---: | :---: | :---: | :---: |
| decisions so far | specialties | clinical problems | stages of care |
<!-- /auto:numbers -->

</div>

> [!WARNING]
> AI agents drafted and checked this first version. **No clinician has reviewed it yet.** It is for planning research and tools, not for patient care.

## Why map decisions?

Care is a chain of decisions. Scan or wait? Operate or treat with drugs? Send home or keep in? Doctors made **13.4 decisions per hospital encounter** in [one study of 372 encounters](https://doi.org/10.1136/bmjopen-2017-018042).

Most medical AI starts with a model and then looks for a use. We start from the other end: **find the decision, then ask what would make it better.**

```mermaid
flowchart LR
    A["<b>1. Map</b><br/>Find every decision<br/>in every pathway"] --> B["<b>2. Choose</b><br/>Where are patients<br/>harmed or delayed?"]
    B --> C["<b>3. Build</b><br/>One targeted tool<br/>for one decision"]
    C --> D["<b>4. Prove</b><br/>Do patients<br/>do better?"]
    D -->|what we learn| A
    style A fill:#0b4a94,color:#fff,stroke:#0b4a94
    style B fill:#1f6fb8,color:#fff,stroke:#1f6fb8
    style C fill:#1f6fb8,color:#fff,stroke:#1f6fb8
    style D fill:#1f6fb8,color:#fff,stroke:#1f6fb8
```

Some decisions may be safe to automate. Some need a second opinion from AI. Some should always stay between a doctor and a patient. The Atlas is how we tell them apart.

## One pathway, five decisions

A person arrives with a sore belly. Even a common problem like appendicitis is a string of real choices, and each could be helped by a different tool.

```mermaid
flowchart TD
    S(["Pain in the lower right belly"]) --> Q1["🟡 <b>Scan, observe or send home?</b>"]
    Q1 -->|scan unclear in a child| Q2["🟡 <b>Which test next?</b>"]
    Q1 -->|simple appendicitis| Q3["🔺 <b>Operate, or treat with antibiotics?</b>"]
    Q2 --> Q3
    Q3 -->|operate| Q4["🔺 <b>Tonight, or in the morning?</b>"]
    Q3 -->|antibiotics| W(["Watch closely, with surgery as a rescue"])
    Q4 -->|it had burst| Q5["🟡 <b>After surgery: stop antibiotics or continue?</b>"]
```

🟦 AI acts, clinician audits  ·  🟡 AI suggests, clinician confirms  ·  🔺 Clinician decides

These come from the [general surgery page](specialties/general-surgery-and-trauma.md), where you can see the options and what each depends on.

## Would you let AI decide?

Make your own call, then open the answer.

<details>
<summary><b>1. A twisted ankle: does it need an X-ray?</b></summary>
<br/>

**🟦 AI could act, with a clinician checking samples.**

- **Options:** no X-ray, ankle X-ray, or foot X-ray
- **It depends on:** where the bone is tender, whether they can put weight on it, age, sensation and time since injury
- **AI today:** validated tools. Simple bedside rules already do this well.

</details>

<details>
<summary><b>2. An eye photo from someone with diabetes: is there more than mild damage?</b></summary>
<br/>

**🟡 AI suggests, a clinician confirms.**

- **Options:** rescreen as usual, refer, refer urgently, or take better pictures
- **It depends on:** image quality, bleeding or new vessels, swelling, symptoms and pregnancy
- **AI today:** an FDA-authorized product exists, such as LumineticsCore

</details>

<details>
<summary><b>3. A scan suggests a blocked brain artery: call in the clot-removal team?</b></summary>
<br/>

**🔺 The clinician decides, with AI raising the alarm.**

- **Options:** activate now, have a radiologist read it first, or don't activate
- **It depends on:** where the blockage is, how severe the stroke is, time since last well and earlier disability
- **AI today:** an FDA-authorized product exists, such as Viz LVO. Being authorized doesn't make it the one deciding.

</details>

<details>
<summary><b>4. Recovery looks unlikely in intensive care: keep going, or move to comfort care?</b></summary>
<br/>

**🔺 The clinician decides, with the patient and family.**

- **Options:** continue, set a time-limited trial, or withdraw treatment and give comfort care
- **It depends on:** what the patient values, the outlook, how many organs are failing and what the family understands
- **AI today:** none should. AI can gather facts, but the choice rests on values.

</details>

## Explore the 37 specialties

Pick any specialty to open its page. Each clinical problem unfolds into its decisions.

🟦 AI acts, clinician audits  ·  🟡 AI suggests, clinician confirms  ·  🔺 Clinician decides

<!-- auto:specialties -->
<details open>
<summary>🚪 <b>First contact</b> (480 decisions)</summary>

| Specialty | Decisions | 🟦 | 🟡 | 🔺 |
| :--- | ---: | ---: | ---: | ---: |
| [Primary care and prevention](specialties/primary-care-and-prevention.md) | 67 |  | 48 | 19 |
| [Emergency medicine](specialties/emergency-medicine.md) | 137 | 1 | 75 | 61 |
| [Pediatrics and newborn care](specialties/pediatrics-and-newborn-care.md) | 68 |  | 26 | 42 |
| [Geriatrics and palliative care](specialties/geriatrics-and-palliative-care.md) | 71 | 1 | 29 | 41 |
| [Public health, travel and occupational medicine](specialties/public-health-travel-and-occupational-medicine.md) | 69 |  | 41 | 28 |
| [Toxicology and poisoning](specialties/toxicology-and-poisoning.md) | 68 |  | 27 | 41 |

</details>

<details>
<summary>🫀 <b>Organs and systems</b> (811 decisions)</summary>

| Specialty | Decisions | 🟦 | 🟡 | 🔺 |
| :--- | ---: | ---: | ---: | ---: |
| [Cardiology](specialties/cardiology.md) | 142 |  | 59 | 83 |
| [Pulmonology and sleep](specialties/pulmonology-and-sleep.md) | 63 |  | 29 | 34 |
| [Gastroenterology and liver](specialties/gastroenterology-and-liver.md) | 69 |  | 40 | 29 |
| [Nephrology](specialties/nephrology.md) | 67 | 1 | 40 | 26 |
| [Endocrinology and diabetes](specialties/endocrinology-and-diabetes.md) | 63 | 1 | 41 | 21 |
| [Hematology and transfusion](specialties/hematology-and-transfusion.md) | 67 |  | 26 | 41 |
| [Rheumatology](specialties/rheumatology.md) | 74 |  | 50 | 24 |
| [Allergy and immunology](specialties/allergy-and-immunology.md) | 70 |  | 57 | 13 |
| [Infectious disease](specialties/infectious-disease.md) | 61 |  | 34 | 27 |
| [Oncology](specialties/oncology.md) | 67 |  | 25 | 42 |
| [Dermatology](specialties/dermatology.md) | 68 |  | 43 | 25 |

</details>

<details>
<summary>🔪 <b>Surgery and procedures</b> (616 decisions)</summary>

| Specialty | Decisions | 🟦 | 🟡 | 🔺 |
| :--- | ---: | ---: | ---: | ---: |
| [General surgery and trauma](specialties/general-surgery-and-trauma.md) | 68 |  | 15 | 53 |
| [Orthopedics and sports medicine](specialties/orthopedics-and-sports-medicine.md) | 66 | 2 | 29 | 35 |
| [Heart, chest and vascular surgery](specialties/heart-chest-and-vascular-surgery.md) | 67 | 1 | 13 | 53 |
| [Neurosurgery and spine](specialties/neurosurgery-and-spine.md) | 71 |  | 11 | 60 |
| [Plastic surgery and burns](specialties/plastic-surgery-and-burns.md) | 66 |  | 30 | 36 |
| [Urology](specialties/urology.md) | 73 |  | 35 | 38 |
| [Obstetrics and gynecology](specialties/obstetrics-and-gynecology.md) | 71 |  | 24 | 47 |
| [Anesthesia and pain](specialties/anesthesia-and-pain.md) | 66 |  | 27 | 39 |
| [Critical care](specialties/critical-care.md) | 68 | 1 | 32 | 35 |

</details>

<details>
<summary>🧠 <b>Brain, mind and senses</b> (425 decisions)</summary>

| Specialty | Decisions | 🟦 | 🟡 | 🔺 |
| :--- | ---: | ---: | ---: | ---: |
| [Neurology and stroke](specialties/neurology-and-stroke.md) | 68 |  | 29 | 39 |
| [Psychiatry and addiction](specialties/psychiatry-and-addiction.md) | 71 |  | 41 | 30 |
| [Ophthalmology](specialties/ophthalmology.md) | 73 |  | 38 | 35 |
| [Ear, nose and throat](specialties/ear-nose-and-throat.md) | 71 |  | 31 | 40 |
| [Dental and oral health](specialties/dental-and-oral-health.md) | 75 | 2 | 50 | 23 |
| [Rehabilitation medicine](specialties/rehabilitation-medicine.md) | 67 |  | 41 | 26 |

</details>

<details>
<summary>🔬 <b>Behind the diagnosis</b> (426 decisions)</summary>

| Specialty | Decisions | 🟦 | 🟡 | 🔺 |
| :--- | ---: | ---: | ---: | ---: |
| [Radiology](specialties/radiology.md) | 64 |  | 43 | 21 |
| [Pathology and laboratory](specialties/pathology-and-laboratory.md) | 70 | 1 | 38 | 31 |
| [Genetics and rare disease](specialties/genetics-and-rare-disease.md) | 154 | 1 | 49 | 104 |
| [Medication safety and care transitions](specialties/medication-safety-and-care-transitions.md) | 66 |  | 46 | 20 |
| [Nutrition and obesity medicine](specialties/nutrition-and-obesity-medicine.md) | 72 | 2 | 39 | 31 |

</details>
<!-- /auto:specialties -->

## Where AI stands today

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/readiness-dark.svg">
  <img src="assets/readiness-light.svg" alt="How ready AI is for each decision in the Atlas" width="840">
</picture>

These ratings are a first estimate by AI agents, and the part most worth arguing about.

## Who is already working on this?

The companion [landscape](https://github.com/abrahamnash/ai-cdss-toolkit/tree/main/landscape) lists the hospitals running studies, the open code and the open datasets for each specialty. It shows a mismatch: about 70% of these decisions are about *choosing* a test or treatment, but most shared code is about *seeing* something, such as a tumor on a scan.

## See it move

GitHub can't run the 3D map inside this page, but it is one file and needs no installation:

1. Press the green **Code** button, then **Download ZIP**, and unzip it.
2. Open **`map/index.html`** in your browser.

Tap a dot to fly to it. Search for "sepsis" or "MRI". Filter by specialty, by how ready AI is, or by who should decide.

<details>
<summary><b>See the Layers view: all 37 specialties around the circle, and the patient's journey from top to bottom</b></summary>
<br/>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/layers-dark.png">
  <img src="assets/layers-light.png" alt="The Layers view. Specialties sit around a cylinder, and nine rings run from prevention at the top to follow-up at the bottom." width="840">
</picture>

</details>

## How far can you trust it?

Trust it for **which decisions exist**. Don't rely on the details yet.

<!-- auto:status -->
| Checking so far | Decisions |
| :--- | ---: |
| An AI acting as a senior specialist reviewed it | 1,935 |
| A second AI challenged it (first three specialties) | 342 |
| Draft only | 481 |
| **A clinician reviewed it** | 0 |
<!-- /auto:status -->

In a blind test, fresh AI specialists judged 68 random decisions: **41 were right, 27 needed a change and none were wrong.** Our bar is 90% right, so we aren't there. We fixed those 27, but the rest probably have faults at a similar rate. The usual ones are an outdated guideline or a missing option.

It is also far from complete. Medicine has many more decisions than this, perhaps 15,000 to 25,000 by our rough estimate.

## What comes next

- [x] **Breadth:** a first pass across every specialty
- [ ] **Depth:** one condition at a time, opening the current guideline *before* writing each decision
- [ ] **People:** clinicians review their own specialty
- [ ] **Tools:** pick the decisions where a tool could help patients most, then build and test one

## Help build it

**You're a clinician.** Open your specialty above. Find one decision that is wrong or missing and [tell us](../../issues/new). Ten minutes of your time beats another AI agent.

**You build AI.** Pick a decision and check whether a tool exists. If not, that may be your project.

**You run AI agents.** Every instruction we used is in [`prompts/`](prompts/), and [`super_prompt.md`](prompts/super_prompt.md) starts the next, deeper pass.

Read [CONTRIBUTING.md](CONTRIBUTING.md) first. Never add patient data. To pick up the work where we left it, start with [HANDOFF.md](HANDOFF.md).

<details>
<summary><b>How it was made</b></summary>
<br/>

1. [One agent per specialty](prompts/mapper.md) listed the decisions, working through its board exam outline and recent drug and guideline changes.
2. [Another agent](prompts/specialist.md), acting as a senior specialist, corrected the list and added what was missing.
3. [Repeats were merged](prompts/find_duplicates.md), so a decision faced by two specialties appears once and links to both.
4. [A fresh panel](prompts/blind_test.md) judged a random sample blind.

The first three specialties (emergency medicine, cardiology and rare disease) used an earlier version of these steps. What each reviewer changed, and couldn't check, is in [`reports/`](reports/).

</details>

<details>
<summary><b>For developers: the data and how to change it</b></summary>
<br/>

Everything is generated from the plain text files in `data/deep/`, one line per decision. The format is described at the top of `scripts/build.py`.

```bash
python scripts/build.py         # check every row, write JSON and CSV
python scripts/build_map.py     # rebuild the 3D map
python scripts/build_pages.py   # rebuild the specialty pages and this page's tables
```

They need only Python 3.9 or later. Ready-made data: [`decision_points.json`](data/decision_points.json) and [`.csv`](data/decision_points.csv).

| Field | Meaning |
| :--- | :--- |
| `question`, `options` | The decision and its realistic choices |
| `specialty`, `problem`, `stage` | Where it sits, from prevention to follow-up |
| `inputs` | What the choice depends on |
| `kind` | One of ten decision types from [DICTUM](https://doi.org/10.1136/bmjopen-2015-010098) |
| `ai_task` | What an AI would do, such as predict, detect or recommend |
| `maturity` | How ready AI is, from 0 (human judgment) to 3 (an FDA-authorized product) |
| `oversight` | A: AI acts, clinician audits. B: AI suggests, clinician confirms. C: clinician decides |
| `sources` | The body whose guidance should be checked, not yet a specific document |
| `status` | How far it has been checked. Only a clinician can set `reviewed` |

If you reword a question, change it in `data/shared.csv` too. That file lists decisions shared between specialties.

</details>

## Scope and licence

US guidance comes first, then Canadian. Most specialty society guidelines are copyrighted, so we name them and never copy them.

Code is [MIT](LICENSE). Data is [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/): use it freely and credit the Clinical Decision Atlas.

<div align="center"><br/><b>Medicine runs on decisions. Let's map them all.</b></div>
