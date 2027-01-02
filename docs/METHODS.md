# Methods

[← Back to the Atlas](../README.md)

> **Research only. No clinician has reviewed it. Never use it for patient care.**

AI agents wrote every decision from published guidance, and other agents checked 9,905 of the 12,810. It is a first draft of which decisions exist. Don't rely on the details.

## Where checking stands

<!-- auto:status -->
| Checking so far | Decisions |
| :--- | ---: |
| Checked by an AI acting as a senior specialist | 9,905 |
| Tied to a named document, mostly guidelines (3,305 documents) | 7,421 |
| Not checked yet | 2,905 |
| **Reviewed by a clinician** | 0 |
<!-- /auto:status -->

We check it blind: fresh AI judges, each told to act as a specialist, read random decisions without knowing who wrote them.

| Blind check | Judged | Right as written | Needed a change | Wrong |
| :--- | ---: | ---: | ---: | ---: |
| First version | 68 | 41 (60%) | 27 | 0 |
| Main set, first look | 153 | 130 (85%) | 23 | 0 |
| Main set, after a second examiner | 148 | 122 (82%) | 26 | 0 |
| Third round | 150 | 111 (74%) | 39 | 0 |
| **Newest** | **300** | **251 (84%)** | **49** | **0** |

**Our bar is 90%, so we aren't there.** We fixed the faults found, but about one decision in six probably still has one. The 2,905 not yet checked stay marked as drafts. The usual fault is a missing option, often the urgent or safe step. Next come the wrong source and the wrong stage of care. A second AI examiner didn't raise the score, so more AI checking of this kind won't be enough. It needs clinicians.

Two more limits:

- **Most documents were read only as summaries.** AI opened the full text of about one in ten. A computer check matched about 2,640 links to the same title in PubMed or Crossref, two public indexes of papers. The other 612 are mostly web pages it couldn't check.
- **It isn't complete.** Our rough guess for all of medicine is 15,000 to 25,000 decisions.

## How it was made

**First pass** (2,758 decisions): [one agent per specialty](../prompts/mapper.md) listed the decisions, and [another](../prompts/specialist.md) corrected them.

**Main set** (9,945 decisions), for each of the 37 specialties:

1. [A planner](../prompts/deep/1_plan.md) divided the specialty into three or four parts and named what was missing.
2. [One writer per part](../prompts/deep/2_write.md) looked up current guidance, wrote 45 to 60 new decisions and rechecked the old ones.
3. [A senior specialist](../prompts/deep/3_review.md) judged every row.
4. [Repeats were merged](../prompts/find_duplicates.md): 308 were folded, so a decision faced by two specialties appears once and links to both.
5. [A second examiner](../prompts/deep/4_second_examiner.md) reread everything for the faults the blind test had found.
6. [A fresh panel](../prompts/blind_test.md) judged a random sample blind.

**Third round,** to fill gaps (January 2027): one [specialist critic](../prompts/deep/5_critic.md) for each of the 37 specialties rated 14 kinds of decision as covered, thin or missing. They added 807 decisions, corrected 193 and retired 40. Risk and prognosis was the clear gap, thin or missing in every specialty. They also judged 925 older decisions: 773 (84%) were right as they stood. Ratings are in [Coverage](COVERAGE.md).

**Newest round,** everyday work (January 2027): [16 agents](../prompts/everyday.md), acting as doctors, nurses, pharmacists, dispatchers and clerks, walked through the protocols, lists and queues of 42 specialties, five of them new. They wrote 2,106 decisions. We dropped 16 repeats. Before this, only 33 of 10,720 decisions were tagged as who goes next; now it is 324 of 12,810. Most of these name only a body or "Local policy", because few guidelines cover daily work. The same round tagged every decision with its [clinical task](SCAFFOLDS.md).

All of these were AI agents. What each one changed, and couldn't check, is in [`reports/`](../reports/).

## How far AI should go, and how ready it is

Both are first estimates by AI agents. They are the part most worth arguing about.

| Level | What AI does | Used for |
| :--- | :--- | :--- |
| ■ **Acts** | AI acts, and a clinician checks samples | Only where a missed error does no serious harm |
| ● **Recommends** | AI recommends, and the clinician accepts or rejects it | Most tests, drugs and doses |
| ▲ **Informs** | AI informs, and the clinician weighs it up | Major surgery, personal values, or where delay can kill |

**Readiness** runs from 0 (human judgment) through 1 (early research) and 2 (a validated tool exists for this question) to 3 (an FDA-authorized product exists for this question).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/readiness-dark.svg">
  <img src="../assets/readiness-light.svg" alt="How ready AI is for each decision in the Atlas" width="840">
</picture>

## Scope

US guidance comes first, then Canadian. Most specialty society guidelines are copyrighted, so we name them and never copy them. Doctors made 13.4 decisions per hospital encounter in [one study of 372 encounters](https://doi.org/10.1136/bmjopen-2017-018042), so no list will ever be complete.
