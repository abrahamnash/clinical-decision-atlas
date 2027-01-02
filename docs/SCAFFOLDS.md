# The ten scaffolds

[← Back to the Atlas](../README.md)

Every decision in medicine asks one of 17 kinds of question. Ten pieces of ready-made code can handle them. We call each one a **scaffold**: plug in your data, and it trains, tests and explains itself.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/scaffolds-dark.svg">
  <img src="../assets/scaffolds-light.svg" alt="The ten scaffolds, how many decisions each one covers, and how many of those have an FDA-authorized product" width="840">
</picture>

**What this shows.** Reading scans and traces is where AI products are. Queues, beds and what a person wants have none we could name.

<!-- auto:scaffolds -->
### Estimate

**How likely is it?** 166 decisions. [Code](https://github.com/abrahamnash/ai-cdss-toolkit/tree/main/scaffolds/estimate) · [Map](https://abrahamnash.github.io/clinical-decision-atlas/map/#estimate)

| Kind of choice | It asks | Example |
| :--- | :--- | :--- |
| How likely | Is the risk high enough to act on? | Is the stroke risk high enough to treat? |

Most often in [cardiology](../specialties/cardiology.md), [neurosurgery and spine](../specialties/neurosurgery-and-spine.md), [ophthalmology](../specialties/ophthalmology.md). In use today: Acumen Hypotension Prediction Index.

### Choose

**This or that?** 5,805 decisions. [Code](https://github.com/abrahamnash/ai-cdss-toolkit/tree/main/scaffolds/choose) · [Map](https://abrahamnash.github.io/clinical-decision-atlas/map/#choose)

| Kind of choice | It asks | Example |
| :--- | :--- | :--- |
| This or that | Which of two or more treatments fits this person? | Cardiovert or control the rate? |
| Where and by whom | Home, clinic, ward or ICU? Which team? | Home today, or one more night? |

Most often in [emergency medicine](../specialties/emergency-medicine.md), [cardiology](../specialties/cardiology.md), [oncology](../specialties/oncology.md). In use today: Acumen Hypotension Prediction Index.

### Time

**Start, wait, stop, or check again when?** 2,650 decisions. [Code](https://github.com/abrahamnash/ai-cdss-toolkit/tree/main/scaffolds/time) · [Map](https://abrahamnash.github.io/clinical-decision-atlas/map/#time)

| Kind of choice | It asks | Example |
| :--- | :--- | :--- |
| Start or wait | Act now, or hold off? | Start antibiotics now, or wait for the culture? |
| Stop or step down | Can this treatment, device or test end? | Take the urinary catheter out today? |
| When and how often | What is the deadline, and when do we check again? | How often to check this potassium? |
| What comes first | In what sequence should the steps happen? | Scan first, or lumbar puncture first? |

Most often in [hematology and transfusion](../specialties/hematology-and-transfusion.md), [genetics and rare disease](../specialties/genetics-and-rare-disease.md), [gastroenterology and liver](../specialties/gastroenterology-and-liver.md). In use today: Bunkerhill iCAC.

### Dose

**How much, and when to adjust?** 279 decisions. [Code](https://github.com/abrahamnash/ai-cdss-toolkit/tree/main/scaffolds/dose) · [Map](https://abrahamnash.github.io/clinical-decision-atlas/map/#dose)

| Kind of choice | It asks | Example |
| :--- | :--- | :--- |
| Set and adjust | How much, how fast, which setting? | Raise the insulin after this reading? |

Most often in [medication safety and care transitions](../specialties/medication-safety-and-care-transitions.md), [critical care](../specialties/critical-care.md), [endocrinology and diabetes](../specialties/endocrinology-and-diabetes.md). In use today: DreaMed Advisor Pro.

### Test

**Would one more test change the plan?** 1,390 decisions. [Code](https://github.com/abrahamnash/ai-cdss-toolkit/tree/main/scaffolds/test) · [Map](https://abrahamnash.github.io/clinical-decision-atlas/map/#test)

| Kind of choice | It asks | Example |
| :--- | :--- | :--- |
| Test or not | Would one more test change the plan? | Scan this headache? |

Most often in [pathology and laboratory](../specialties/pathology-and-laboratory.md), [genetics and rare disease](../specialties/genetics-and-rare-disease.md), [primary care and prevention](../specialties/primary-care-and-prevention.md). In use today: Ultromics EchoGo Amyloidosis.

### Read

**What does this scan, trace or note show?** 668 decisions. [Code](https://github.com/abrahamnash/ai-cdss-toolkit/tree/main/scaffolds/read) · [Map](https://abrahamnash.github.io/clinical-decision-atlas/map/#read)

| Kind of choice | It asks | Example |
| :--- | :--- | :--- |
| Make sense of it | What is this, and how sure are we? | Is this raised troponin a heart attack? |

Most often in [pathology and laboratory](../specialties/pathology-and-laboratory.md), [radiology](../specialties/radiology.md), [emergency medicine](../specialties/emergency-medicine.md). In use today: ScanNav Anatomy Peripheral Nerve Block.

### Allocate

**Who goes next, and who gets the bed?** 322 decisions. [Code](https://github.com/abrahamnash/ai-cdss-toolkit/tree/main/scaffolds/allocate) · [Map](https://abrahamnash.github.io/clinical-decision-atlas/map/#allocate)

| Kind of choice | It asks | Example |
| :--- | :--- | :--- |
| Who goes next | In what order should people be seen, scanned or treated? | Which emergency goes to the operating room first? |
| Who gets it | Who gets the scarce bed, organ, slot, staff or unit of blood? | Who gets the last intensive care bed? |

Most often in [hospital flow and scheduling](../specialties/hospital-flow-and-scheduling.md), [clinic, records and messages](../specialties/clinic-records-and-messages.md), [ambulance and prehospital care](../specialties/ambulance-and-prehospital-care.md).

### Check

**Is it safe, and do they qualify?** 631 decisions. [Code](https://github.com/abrahamnash/ai-cdss-toolkit/tree/main/scaffolds/check) · [Map](https://abrahamnash.github.io/clinical-decision-atlas/map/#check)

| Kind of choice | It asks | Example |
| :--- | :--- | :--- |
| Safe to go ahead | Is anything in the way of doing this safely? | Safe to start surgery with this blood thinner on board? |
| Who qualifies | Does this person meet the rules for it? | Does this person qualify for the new drug? |

Most often in [public health, travel and occupational medicine](../specialties/public-health-travel-and-occupational-medicine.md), [pathology and laboratory](../specialties/pathology-and-laboratory.md), [clinic, records and messages](../specialties/clinic-records-and-messages.md). In use today: CellaVision DC-1.

### Watch

**Is it time to call for help? Who chases this?** 307 decisions. [Code](https://github.com/abrahamnash/ai-cdss-toolkit/tree/main/scaffolds/watch) · [Map](https://abrahamnash.github.io/clinical-decision-atlas/map/#watch)

| Kind of choice | It asks | Example |
| :--- | :--- | :--- |
| Call for help | Is it time to call a senior, a team or a transfer? | Call the rapid response team now? |
| Close the loop | Who follows this up, and what happens if nobody does? | Who chases this unread result? |

Most often in [emergency medicine](../specialties/emergency-medicine.md), [ambulance and prehospital care](../specialties/ambulance-and-prehospital-care.md), [nursing and bedside care](../specialties/nursing-and-bedside-care.md). In use today: Powerful Medical Queen of Hearts.

### Agree

**What does this person want?** 592 decisions. [Code](https://github.com/abrahamnash/ai-cdss-toolkit/tree/main/scaffolds/agree) · [Map](https://abrahamnash.github.io/clinical-decision-atlas/map/#agree)

| Kind of choice | It asks | Example |
| :--- | :--- | :--- |
| Agree and explain | What does the person want, and what must they be told? | Is this person able to refuse treatment? |

Most often in [geriatrics and palliative care](../specialties/geriatrics-and-palliative-care.md), [nutrition and obesity medicine](../specialties/nutrition-and-obesity-medicine.md), [public health, travel and occupational medicine](../specialties/public-health-travel-and-occupational-medicine.md).
<!-- /auto:scaffolds -->

## Did the ten emerge, or did we choose them?

Both, so we tested it. A computer grouped the decisions without being told our ten.

| Test | What emerged |
| :--- | :--- |
| **By how each of the 17 kinds behaves:** who acts, when, and what the AI must do. 2,090 decisions | Cut into ten groups, six matched ours exactly: **estimate, dose, test, read, allocate, agree** |
| **By wording alone,** with disease words removed. 12,810 decisions | Anything from 7 to 16 groups was about equally steady, and the groups overlap. Wording alone can't settle the number |

Four places where the data disagrees with us:

- **Choose and time came out as one group.** Both compare doing something with not doing it, so they share the same engine in the code.
- **"Safe to go ahead" joined that group too.** "Who qualifies" stood alone. It is closer to paperwork.
- **"Close the loop"** (who chases this result?) stood apart from "call for help".
- **"Where and by whom" sat with "call for help",** not with choosing a treatment.

So ten is a working number, not a law of medicine. Run [`scripts/emerge.py`](../scripts/emerge.py) again as decisions are added. If a group keeps standing apart and its decisions need different code, it earns its own scaffold. **Close the loop** is the first in line.

## How the tags were made

AI specialists tagged the 2,090 newest decisions as they wrote them. A computer tagged the other 10,720 from their wording. Claude, an AI, then read 100 of those at random and agreed with 84. To correct one, edit [`data/scaffolds.csv`](../data/scaffolds.csv).
