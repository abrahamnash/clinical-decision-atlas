<div align="center">

<a href="https://claude.ai/artifact/V3DEGAwnC7PU1YgPWvdzvP"><img src="assets/hero.svg" alt="Clinical Decision Atlas. Medicine is a chain of decisions, and we're mapping all of them. Thousands of dots move between four pictures: a network of specialties, layers of the patient's journey, three groups by how far AI should go, and a world map of hospitals testing clinical AI." width="100%"></a>

[**Open the live Atlas**](https://claude.ai/artifact/V3DEGAwnC7PU1YgPWvdzvP) &nbsp;·&nbsp; [Vision](#the-vision) &nbsp;·&nbsp; [Specialties](#explore-the-37-specialties) &nbsp;·&nbsp; [How far should AI go?](#how-far-should-ai-go) &nbsp;·&nbsp; [Can you trust it?](#how-far-can-you-trust-it)

<!-- auto:numbers -->
| **9,945** | **37** | **1,954** | **9** |
| :---: | :---: | :---: | :---: |
| decisions so far | specialties | clinical problems | stages of care |
<!-- /auto:numbers -->

</div>

> [!WARNING]
> AI agents drafted and checked everything here. **No clinician has reviewed it yet.** It is for planning research and tools, not for patient care.

## Three ways in

**The network.** Medicine at the center, then 37 specialties, then clinical problems, then single decisions. Tap a dot to fly to it.

<a href="https://claude.ai/artifact/V3DEGAwnC7PU1YgPWvdzvP"><img src="assets/atlas.gif" alt="The network turning in 3D. It flies from medicine into cardiology, then heart attack, then one decision with its options." width="100%"></a>

<table>
<tr>
<td width="50%" valign="top">
<a href="https://claude.ai/artifact/V3DEGAwnC7PU1YgPWvdzvP"><img src="assets/layers.gif" alt="The Layers view turning. Specialties sit around a cylinder, and nine rings run from prevention at the top to follow-up at the bottom." width="100%"></a>
<br/><b>The layers.</b> The same decisions in the order a patient meets them, from screening down to follow-up. Nearer the middle means AI is more ready.
</td>
<td width="50%" valign="top">
<a href="https://claude.ai/artifact/V3DEGAwnC7PU1YgPWvdzvP"><img src="assets/hospitals.gif" alt="A world map of cities where hospitals are studying clinical AI. It zooms in to Boston and lists the studies at one hospital." width="100%"></a>
<br/><b>The hospitals.</b> Who is testing clinical AI, and where: 1,294 studies running in 862 cities. Tap a city to see its hospitals and their studies.
</td>
</tr>
</table>

> [!TIP]
> GitHub can't run these inside a readme. The pictures above open the [live page](https://claude.ai/artifact/V3DEGAwnC7PU1YgPWvdzvP), which may not open for you yet. To run it yourself: press **Code**, then **Download ZIP**, unzip, and open `index.html`.

## The vision

**Most medical AI starts with a model and then looks for a use. We start with the decision.**

A model that reads a scan well still has to change what happens next. So we list the choices first, see what each one turns on, and ask how far AI should go. Only then is it worth building a tool.

```mermaid
flowchart LR
    A["<b>1. Map</b><br/>Find every decision,<br/>its options and<br/>what it depends on"] --> B["<b>2. Choose</b><br/>Where are patients<br/>harmed or delayed?"]
    B --> C["<b>3. Build</b><br/>One tool for one<br/>decision, explained in<br/>words clinicians use"]
    C --> D["<b>4. Prove</b><br/>Do patients<br/>do better?"]
    D -->|what we learn| A
    style A fill:#0b4a94,color:#fff,stroke:#0b4a94
    style B fill:#1f6fb8,color:#fff,stroke:#1f6fb8
    style C fill:#1f6fb8,color:#fff,stroke:#1f6fb8
    style D fill:#1f6fb8,color:#fff,stroke:#1f6fb8
```

**What we most want to find is where AI can help a physician decide.** That is about 96% of what we have mapped. The other 4% rest on values, law or conversation, and we map those too, so the edges are clear. The live map opens on the first group, and **All** adds the rest.

Doctors made **13.4 decisions per hospital encounter** in [one study of 372 encounters](https://doi.org/10.1136/bmjopen-2017-018042). Yet about 86% of the decisions we mapped are about *choosing* a test or treatment, while most shared AI code is about *seeing* something, such as a tumor on a scan. The [landscape study](https://github.com/abrahamnash/ai-cdss-toolkit/tree/main/landscape) lists the hospitals, open code and open data for each specialty.

## From a decision to a tool

**Pick any decision, and one command turns it into a small working tool:**

```
python -m cdss find "sepsis fluids"     # search all 9,945 decisions
python -m cdss new infect-027           # make a kit for one of them
```

You get a folder with one file for each layer: **works it out, shows why, puts it in words**. It runs at once, on invented numbers that are clearly marked. Your job is to make it real. It needs the [AI-CDSS toolkit](https://github.com/abrahamnash/ai-cdss-toolkit).

**See what others are building, or add yours:** [`community/tools.csv`](community/tools.csv). [How to help](CONTRIBUTING.md).

Almost every decision is one of **five kinds**: what is wrong, which treatment, how much and when, is another test worth it, or where and how fast. So a few good designs could serve most of them.

<a href="https://claude.ai/artifact/EDqWq5q4WCeR7zmpxL9S3Y"><img src="assets/actions.webp" alt="Dots, each a decision, flow from 37 specialties into five kinds of decision" width="100%"></a>

- **AI-CDSS, explained:** [the interactive page](https://claude.ai/artifact/EDqWq5q4WCeR7zmpxL9S3Y), with open data and hospitals beside it. The [toolkit](https://github.com/abrahamnash/ai-cdss-toolkit) explains what an AI-CDSS is, how its layers fit together, and how to build one well. It also gives [the kind of each decision here](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/explore/actions.csv).
- **The tools:** each lives in its own repo. So far: [gaucher-cdss](https://github.com/abrahamnash/gaucher-cdss) (private for now), for bone disease in Gaucher disease, and [iv-to-oral-cdss](https://github.com/abrahamnash/iv-to-oral-cdss), for switching antibiotics from a drip to tablets.

**Where we are**

- [x] **Breadth:** a first pass across every specialty
- [x] **Depth:** a second pass that more than tripled it, looking up current guidance *before* writing
- [ ] **People:** clinicians review their own specialty
- [x] **A way in:** any decision becomes a runnable starting point
- [ ] **Tools:** two working prototypes so far. One has been run on 50 real, anonymous records. Neither has been used for a patient

## How far should AI go?

For most decisions the physician stays in charge. What changes is how much AI should say.

| | AI’s role | Used for |
| :---: | :--- | :--- |
| 🟦 | **AI acts**, a clinician checks samples | Only where a missed error does no serious harm |
| 🟡 | **AI recommends**, the physician accepts or rejects it | Most tests, drugs and doses |
| 🔺 | **AI informs**, the physician weighs it up | Major surgery, personal values, or where delay can kill |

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

**🟡 AI recommends, the physician decides.**

- **Options:** rescreen as usual, refer, refer urgently, or take better pictures
- **It depends on:** image quality, bleeding or new vessels, swelling, symptoms and pregnancy
- **AI today:** an FDA-authorized product exists, such as LumineticsCore

</details>

<details>
<summary><b>3. A scan suggests a blocked brain artery: call in the clot-removal team?</b></summary>
<br/>

**🔺 AI informs by raising the alarm. The physician decides.**

- **Options:** activate now, have a radiologist read it first, or don't activate
- **It depends on:** where the blockage is, how severe the stroke is, time since last well and earlier disability
- **AI today:** an FDA-authorized product exists, such as Viz LVO. Being authorized doesn't make it the one deciding.

</details>

<details>
<summary><b>4. Recovery looks unlikely in intensive care: keep going, or move to comfort care?</b></summary>
<br/>

**🔺 The physician decides, with the patient and family.**

- **Options:** continue, set a time-limited trial, or withdraw treatment and give comfort care
- **It depends on:** what the patient values, the outlook, how many organs are failing and what the family understands
- **AI today:** none should. AI can gather facts, but the choice rests on values.

</details>

## Explore the 37 specialties

Pick any specialty to open its page. Each clinical problem unfolds into its decisions.

🟦 AI acts, clinician checks  ·  🟡 AI recommends, physician decides  ·  🔺 AI informs, physician decides

<!-- auto:specialties -->
<details open>
<summary>🚪 <b>First contact</b> (1,741 decisions)</summary>

| Specialty | Decisions | 🟦 | 🟡 | 🔺 |
| :--- | ---: | ---: | ---: | ---: |
| [Primary care and prevention](specialties/primary-care-and-prevention.md) | 308 | 6 | 221 | 81 |
| [Emergency medicine](specialties/emergency-medicine.md) | 377 | 1 | 114 | 262 |
| [Pediatrics and newborn care](specialties/pediatrics-and-newborn-care.md) | 301 | 1 | 133 | 167 |
| [Geriatrics and palliative care](specialties/geriatrics-and-palliative-care.md) | 255 |  | 114 | 141 |
| [Public health, travel and occupational medicine](specialties/public-health-travel-and-occupational-medicine.md) | 251 |  | 134 | 117 |
| [Toxicology and poisoning](specialties/toxicology-and-poisoning.md) | 249 |  | 43 | 206 |

</details>

<details>
<summary>🫀 <b>Organs and systems</b> (3,021 decisions)</summary>

| Specialty | Decisions | 🟦 | 🟡 | 🔺 |
| :--- | ---: | ---: | ---: | ---: |
| [Cardiology](specialties/cardiology.md) | 375 |  | 142 | 233 |
| [Pulmonology and sleep](specialties/pulmonology-and-sleep.md) | 249 |  | 124 | 125 |
| [Gastroenterology and liver](specialties/gastroenterology-and-liver.md) | 307 |  | 174 | 133 |
| [Nephrology](specialties/nephrology.md) | 250 | 1 | 141 | 108 |
| [Endocrinology and diabetes](specialties/endocrinology-and-diabetes.md) | 243 | 1 | 135 | 107 |
| [Hematology and transfusion](specialties/hematology-and-transfusion.md) | 253 |  | 93 | 160 |
| [Rheumatology](specialties/rheumatology.md) | 252 |  | 165 | 87 |
| [Allergy and immunology](specialties/allergy-and-immunology.md) | 248 |  | 207 | 41 |
| [Infectious disease](specialties/infectious-disease.md) | 303 |  | 179 | 124 |
| [Oncology](specialties/oncology.md) | 293 |  | 116 | 177 |
| [Dermatology](specialties/dermatology.md) | 248 |  | 177 | 71 |

</details>

<details>
<summary>🔪 <b>Surgery and procedures</b> (2,316 decisions)</summary>

| Specialty | Decisions | 🟦 | 🟡 | 🔺 |
| :--- | ---: | ---: | ---: | ---: |
| [General surgery and trauma](specialties/general-surgery-and-trauma.md) | 253 |  | 36 | 217 |
| [Orthopedics and sports medicine](specialties/orthopedics-and-sports-medicine.md) | 248 | 2 | 84 | 162 |
| [Heart, chest and vascular surgery](specialties/heart-chest-and-vascular-surgery.md) | 251 | 1 | 24 | 226 |
| [Neurosurgery and spine](specialties/neurosurgery-and-spine.md) | 256 |  | 36 | 220 |
| [Plastic surgery and burns](specialties/plastic-surgery-and-burns.md) | 249 |  | 115 | 134 |
| [Urology](specialties/urology.md) | 256 |  | 100 | 156 |
| [Obstetrics and gynecology](specialties/obstetrics-and-gynecology.md) | 313 |  | 103 | 210 |
| [Anesthesia and pain](specialties/anesthesia-and-pain.md) | 250 |  | 83 | 167 |
| [Critical care](specialties/critical-care.md) | 240 | 1 | 91 | 148 |

</details>

<details>
<summary>🧠 <b>Brain, mind and senses</b> (1,564 decisions)</summary>

| Specialty | Decisions | 🟦 | 🟡 | 🔺 |
| :--- | ---: | ---: | ---: | ---: |
| [Neurology and stroke](specialties/neurology-and-stroke.md) | 307 |  | 140 | 167 |
| [Psychiatry and addiction](specialties/psychiatry-and-addiction.md) | 249 |  | 127 | 122 |
| [Ophthalmology](specialties/ophthalmology.md) | 260 |  | 112 | 148 |
| [Ear, nose and throat](specialties/ear-nose-and-throat.md) | 251 |  | 119 | 132 |
| [Dental and oral health](specialties/dental-and-oral-health.md) | 251 | 2 | 175 | 74 |
| [Rehabilitation medicine](specialties/rehabilitation-medicine.md) | 246 |  | 143 | 103 |

</details>

<details>
<summary>🔬 <b>Behind the diagnosis</b> (1,303 decisions)</summary>

| Specialty | Decisions | 🟦 | 🟡 | 🔺 |
| :--- | ---: | ---: | ---: | ---: |
| [Radiology](specialties/radiology.md) | 237 |  | 146 | 91 |
| [Pathology and laboratory](specialties/pathology-and-laboratory.md) | 250 | 1 | 148 | 101 |
| [Genetics and rare disease](specialties/genetics-and-rare-disease.md) | 327 | 1 | 101 | 225 |
| [Medication safety and care transitions](specialties/medication-safety-and-care-transitions.md) | 239 |  | 154 | 85 |
| [Nutrition and obesity medicine](specialties/nutrition-and-obesity-medicine.md) | 250 | 3 | 149 | 98 |

</details>
<!-- /auto:specialties -->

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

🟦 AI acts, clinician checks  ·  🟡 AI recommends, physician decides  ·  🔺 AI informs, physician decides

These come from the [general surgery page](specialties/general-surgery-and-trauma.md), where you can see the options and what each depends on.

## Where AI stands today

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/readiness-dark.svg">
  <img src="assets/readiness-light.svg" alt="How ready AI is for each decision in the Atlas" width="840">
</picture>

These ratings are a first estimate by AI agents, and the part most worth arguing about.

## How far can you trust it?

Trust it for **which decisions exist**. Don't rely on the details yet.

<!-- auto:status -->
| Checking so far | Decisions |
| :--- | ---: |
| Reviewed by an AI acting as a senior specialist | 9,945 |
| Tied to a named document, mostly guidelines (2,961 documents) | 6,799 |
| **Reviewed by a clinician** | 0 |
<!-- /auto:status -->

We test it blind: fresh AI specialists judge random decisions without knowing who wrote them.

| Blind test | Judged | Right | Needed a change | Wrong |
| :--- | ---: | ---: | ---: | ---: |
| First version | 68 | 41 (60%) | 27 | 0 |
| Deep pass, first look | 153 | 130 (85%) | 23 | 0 |
| **Deep pass, after a second examiner** | **148** | **122 (82%)** | **26** | **0** |

**Our bar is 90%, so we aren't there.** We fixed every fault found, but about one decision in six probably still has one. The usual fault is a missing option, then the wrong source or the wrong stage of care. The second examiner didn't raise the score, so more AI checking of this kind won't be enough. It needs clinicians.

Two more limits:

- **Most documents were read only as summaries.** Of the 2,961 linked, AI opened the full text of about one in ten. A computer check matched 2,351 links to the same title in PubMed or Crossref, two public indexes of papers. The other 610 are mostly web pages it couldn't check.
- **It isn't complete.** Our rough guess for all of medicine is 15,000 to 25,000 decisions.

## Help build it

**You're a clinician.** Open your specialty above. Find one decision that is wrong or missing and [tell us](../../issues/new). Ten minutes of your time beats another AI agent.

**You build AI.** Pick a decision and check whether a tool exists. If not, that may be your project.

**You run AI agents.** Every instruction we used is in [`prompts/`](prompts/), and [`super_prompt.md`](prompts/super_prompt.md) starts the next, deeper pass.

Read [CONTRIBUTING.md](CONTRIBUTING.md) first. Never add patient data. To pick up the work where we left it, start with [HANDOFF.md](HANDOFF.md).

<details>
<summary><b>How it was made</b></summary>
<br/>

**First pass** (2,758 decisions): [one agent per specialty](prompts/mapper.md) listed the decisions, and [another](prompts/specialist.md) corrected them.

**Deep pass** (9,945 decisions), for each of the 37 specialties:

1. [A planner](prompts/deep/1_plan.md) divided the specialty into three or four parts and named what was missing.
2. [One writer per part](prompts/deep/2_write.md) looked up current guidance, wrote 45 to 60 new decisions and rechecked the old ones.
3. [A senior specialist](prompts/deep/3_review.md) judged every row.
4. [Repeats were merged](prompts/find_duplicates.md): 308 were folded, so a decision faced by two specialties appears once and links to both.
5. [A second examiner](prompts/deep/4_second_examiner.md) reread everything for the faults the blind test had found.
6. [A fresh panel](prompts/blind_test.md) judged a random sample blind.

All of these were AI agents. What each one changed, and couldn't check, is in [`reports/`](reports/).

</details>

<details>
<summary><b>For developers: the data and how to change it</b></summary>
<br/>

Everything is generated from the plain text files in `data/deep/`, one line per decision. The format is described at the top of `scripts/build.py`.

```bash
python scripts/build.py         # check every row, write JSON and CSV
python scripts/build_map.py     # rebuild the 3D map
python scripts/build_pages.py   # rebuild the specialty pages and this page's tables
python scripts/build_site.py    # rebuild the landing page, index.html
python scripts/build_hero.py    # redraw the moving picture above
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
| `oversight` | A: AI acts, clinician checks. B: AI recommends, physician decides. C: AI informs, physician decides |
| `sources` | The body whose guidance should be checked |
| `guidelines` | The documents it rests on, listed in [`guidelines.csv`](data/guidelines.csv). Empty when none was found |
| `status` | How far it has been checked. Only a clinician can set `reviewed` |

If you reword a question, change it in `data/ids.csv` and `data/shared.csv` too. The first keeps each decision's permanent `id`. The second lists decisions shared between specialties. IDs no longer in use are in `data/retired_ids.csv`.

</details>

## Scope and licence

US guidance comes first, then Canadian. Most specialty society guidelines are copyrighted, so we name them and never copy them.

Code is [MIT](LICENSE). Data is [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/): use it freely and credit the Clinical Decision Atlas.

<div align="center"><br/><b>Medicine runs on decisions. Let's map them all.</b></div>
