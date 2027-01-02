# Clinical tasks

[← Back to the Atlas](../README.md)

Every decision in the Atlas asks for one of **eleven clinical tasks**. Each has a working example tool in the [Toolkit](https://github.com/abrahamnash/ai-cdss-toolkit), and a page that lists the research and open code behind it. In the code, the reusable part is called a *scaffold*.

<!-- auto:scaffolds -->
| Clinical task | It asks | For example | Decisions | Open |
| :--- | :--- | :--- | ---: | :--- |
| <a name="estimate"></a>**Risk and prognosis** | How likely is it? | Is the stroke risk high enough to treat? | 166 | [Map](https://abrahamnash.github.io/clinical-decision-atlas/map/#estimate), [code](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/scaffolds/estimate/README.md), [research](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/library/by-task/estimate.md) |
| <a name="test"></a>**Investigation** | Would one more test change the plan? | Scan this headache? | 1,390 | [Map](https://abrahamnash.github.io/clinical-decision-atlas/map/#test), [code](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/scaffolds/test/README.md), [research](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/library/by-task/test.md) |
| <a name="read"></a>**Diagnosis** | What does this scan, trace or note show? | Is this raised troponin a heart attack? | 675 | [Map](https://abrahamnash.github.io/clinical-decision-atlas/map/#read), [code](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/scaffolds/read/README.md), [research](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/library/by-task/read.md) |
| <a name="choose"></a>**Treatment** | This or that? | Cardiovert or control the rate? | 5,805 | [Map](https://abrahamnash.github.io/clinical-decision-atlas/map/#choose), [code](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/scaffolds/choose/README.md), [research](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/library/by-task/choose.md) |
| <a name="time"></a>**Start, stop or wait** | Start, wait, stop, or check again when? | Start antibiotics now, or wait for the culture? | 2,650 | [Map](https://abrahamnash.github.io/clinical-decision-atlas/map/#time), [code](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/scaffolds/time/README.md), [research](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/library/by-task/time.md) |
| <a name="dose"></a>**Dose** | How much, and when to adjust? | Raise the insulin after this reading? | 279 | [Map](https://abrahamnash.github.io/clinical-decision-atlas/map/#dose), [code](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/scaffolds/dose/README.md), [research](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/library/by-task/dose.md) |
| <a name="check"></a>**Safety and eligibility** | Is it safe, and do they qualify? | Safe to start surgery with this blood thinner on board? | 631 | [Map](https://abrahamnash.github.io/clinical-decision-atlas/map/#check), [code](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/scaffolds/check/README.md), [research](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/library/by-task/check.md) |
| <a name="agree"></a>**Consent and goals of care** | What does this person want? | Is this person able to refuse treatment? | 591 | [Map](https://abrahamnash.github.io/clinical-decision-atlas/map/#agree), [code](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/scaffolds/agree/README.md), [research](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/library/by-task/agree.md) |
| <a name="allocate"></a>**Beds and waiting lists** | Who goes next, and who gets the bed? | Which emergency goes to the operating room first? | 324 | [Map](https://abrahamnash.github.io/clinical-decision-atlas/map/#allocate), [code](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/scaffolds/allocate/README.md), [research](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/library/by-task/allocate.md) |
| <a name="watch"></a>**Getting worse** | Is it time to call for help? | Call the rapid response team now? | 155 | [Map](https://abrahamnash.github.io/clinical-decision-atlas/map/#watch), [code](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/scaffolds/watch/README.md), [research](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/library/by-task/watch.md) |
| <a name="chase"></a>**Follow-up** | Who follows this up, and has it been lost? | Who chases this unread result? | 144 | [Map](https://abrahamnash.github.io/clinical-decision-atlas/map/#chase), [code](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/scaffolds/chase/README.md), [research](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/library/by-task/chase.md) |
<!-- /auto:scaffolds -->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/scaffolds-dark.svg">
  <img src="../assets/scaffolds-light.svg" alt="Decisions for each clinical task, and how many have an FDA-authorized product" width="840">
</picture>

Of the 106 decisions where we could name an FDA-authorized product, 61 are diagnosis, mostly reading scans and tracings. We found none for consent or follow-up.

## Why eleven?

We let the decisions sort themselves, with one rule: **a task earns its own code only if it needs different code.** We began with [17 kinds of choice](../data/choices.csv).

| Test | What came out |
| :--- | :--- |
| By how each kind behaves: who acts, when, and what the AI must do. 2,090 decisions | Risk, dose, investigation, diagnosis, beds and lists, and consent each stood alone |
| | So did follow-up. It finds what got lost, which is different from spotting who is getting worse |
| | Treatment and "start, stop or wait" share one engine, because both compare acting with not acting. They need different data, so they stay two |
| | "Is it safe?" and "do they qualify?" are both rules a person can read, so one piece of code serves both |
| By wording alone, without the disease words. 12,810 decisions | Anything from 7 to 16 groups was about equally steady. Wording can't settle it |

The number may change as decisions are added. [`scripts/emerge.py`](../scripts/emerge.py) tests it again.

## How the tags were made

AI agents tagged the 2,090 newest decisions as they wrote them. A computer tagged the other 10,720 from their wording. An AI then read 100 of those at random and agreed with 84. To correct one, edit [`data/scaffolds.csv`](../data/scaffolds.csv).
