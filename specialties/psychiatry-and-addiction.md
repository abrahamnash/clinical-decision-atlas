# Psychiatry and addiction

[← Neurology and stroke](neurology-and-stroke.md) · [All specialties](README.md) · [Ophthalmology →](ophthalmology.md)

[Studies, code and data for this specialty](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/library/landscape/specialties/psychiatry-and-addiction.md)

**310 decisions across 52 clinical problems.** Open a problem to see its decisions, in order of care.

■ AI acts, a clinician checks samples: 1 · ● AI recommends, the clinician decides: 161 · ▲ AI informs, the clinician decides: 148

AI might help with 284 of these. The other 26 rest on human judgment.

> **Research only. No clinician has reviewed it. Never use it for patient care.** AI wrote it. Each decision says how far it has been checked.

<details>
<summary><b>ADHD</b> (10)</summary>

**Get an ECG or cardiology review before starting a stimulant?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Start with blood pressure and pulse checks / ECG first / Cardiology review before any stimulant
- *It depends on:* fainting or chest pain on exertion, family history of early sudden death, known heart disease or murmur, blood pressure and pulse, age, other heart-active drugs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: ADHD in children and adolescents; FDA: stimulant labels
- *Documents:* [Clinical Practice Guideline for the Diagnosis, Evaluation, and Treatment of…](https://doi.org/10.1542/peds.2019-2528) (2019)
- <sub>`psychi-072`, checked by an AI acting as a specialist</sub>

**Diagnose ADHD in a child now, or look for another cause of inattention first?**

- *When:* Diagnose · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Diagnose and plan treatment / Test for learning or sleep problem first / Refer for full evaluation
- *It depends on:* parent and teacher rating scales, age at onset, impairment in two settings, sleep, anxiety or trauma, learning problems
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AAP: ADHD in children and adolescents
- *Documents:* [Clinical Practice Guideline for the Diagnosis, Evaluation, and Treatment of…](https://doi.org/10.1542/peds.2019-2528) (2019)
- <sub>`psychi-001`, checked by an AI acting as a specialist</sub>

**Diagnose ADHD in an adult who was never diagnosed in childhood?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Diagnose and treat / Treat mood, sleep or substance problem first / Refer for detailed assessment
- *It depends on:* childhood symptoms, outside informant, rating scale, substance use, mood or sleep disorder, work impairment
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* CADDRA: ADHD
- <sub>`psychi-002`, checked by an AI acting as a specialist</sub>

**Choose a standard stimulant or another drug for ADHD?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Long-acting methylphenidate or amphetamine / Atomoxetine or viloxazine / Guanfacine or clonidine / Centanafadine
- *It depends on:* age and growth, heart disease and blood pressure, tics or anxiety, suicidal thoughts, substance misuse in patient or home, past response
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: ADHD in children and adolescents; FDA: centanafadine label
- *Documents:* [FDA Approves Centanafadine for ADHD in Children, Adolescents, and Adults](https://www.psychiatrictimes.com/view/fda-approves-centanafadine-for-adhd-in-children-adolescents-and-adults) (2026); [Clinical Practice Guideline for the Diagnosis, Evaluation, and Treatment of…](https://doi.org/10.1542/peds.2019-2528) (2019)
- <sub>`psychi-003`, checked by an AI acting as a specialist</sub>

**Which step when the pharmacy cannot fill a patient's ADHD stimulant?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* send to another pharmacy / change to another form or strength of the same drug / switch drug / planned short break
- *It depends on:* drug and release form, other pharmacies with stock, days left, past response to alternatives, heart or misuse risk, school or driving needs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: drug shortages
- <sub>`psychi-301`, draft</sub>

**Continue an ADHD stimulant through pregnancy and breastfeeding?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue the lowest effective dose / Stop with behavioral support / Use only when needed / Switch to another ADHD drug
- *It depends on:* severity and accident risk off medicine, weeks pregnant, blood pressure and fetal growth, drug and dose, driving and work needs, patient values
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: stimulant labels
- <sub>`psychi-073`, checked by an AI acting as a specialist</sub>

**Continue the stimulant when tics appear or worsen in a child?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue and watch / Lower dose or change stimulant / Add guanfacine or clonidine / Switch to a non-stimulant
- *It depends on:* tic severity and distress, benefit for ADHD, timing after start or dose rise, past tics, anxiety or compulsions, stress and sleep
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAN: tics in Tourette syndrome; FDA: stimulant labels
- *Documents:* [Practice guideline recommendations summary: Treatment of tics in people with Tourette syndrome…](https://doi.org/10.1212/wnl.0000000000007466) (2019)
- <sub>`psychi-074`, checked by an AI acting as a specialist</sub>

**Keep prescribing a stimulant when misuse or sharing is suspected?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue with short supplies and checks / Switch to a long-acting prodrug / Switch to a non-stimulant / Stop and offer addiction assessment
- *It depends on:* early refills or lost prescriptions, prescription monitoring record, drug test results, substance use disorder, roommates or family misuse, benefit when taken
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: stimulant boxed warning; ASAM/AAAP: stimulant use disorder
- *Documents:* [The ASAM/AAAP Clinical Practice Guideline on the Management of Stimulant Use Disorder](https://doi.org/10.1097/adm.0000000000001299) (2024)
- <sub>`psychi-075`, checked by an AI acting as a specialist</sub>

**Stop the stimulant when voices, paranoia or elation appear?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop and assess the same day / Stop and send to emergency / Stop and start an antipsychotic with early review
- *It depends on:* days since start or dose rise, dose taken and misuse, sleep loss, bipolar or psychosis in family, danger to self or others, other drugs used
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: stimulant labels
- <sub>`psychi-076`, checked by an AI acting as a specialist</sub>

**Which next drug when the first stimulant fails or is not tolerated?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Switch to the other stimulant class / Switch to atomoxetine, viloxazine or centanafadine / Add guanfacine or clonidine / Recheck the diagnosis first
- *It depends on:* dose reached and hours covered, doses missed, wrong or missed diagnosis, side effects, blood pressure, depression or suicidal thoughts
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: ADHD in children and adolescents; CADDRA: ADHD
- *Documents:* [Clinical Practice Guideline for the Diagnosis, Evaluation, and Treatment of…](https://doi.org/10.1542/peds.2019-2528) (2019)
- <sub>`psychi-077`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Admission to the psychiatric unit</b> (2)</summary>

**Accept this patient onto the psychiatric unit now, or ask for more medical care first?**

- *When:* Triage · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* accept now / accept with a named medical plan and checks / keep in medical care until stable
- *It depends on:* abnormal vital signs, new confusion, intoxication or withdrawal, lines or oxygen needed, recent overdose, the unit's medical cover tonight
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* American Association for Emergency Psychiatry: medical evaluation of psychiatric patients
- <sub>`psychi-277`, draft</sub>

**Which room for a new psychiatric inpatient: shared, single or close to the nurses?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* shared room / single room / room close to the nursing station
- *It depends on:* recent violence, sexual safety risk, self-harm risk, roommate already there, gender identity and wishes, infection
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`psychi-278`, draft</sub>

</details>

<details>
<summary><b>Agitation</b> (10)</summary>

**Is violence on the psychiatric ward in the next day likely enough to change the staffing plan?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* usual staffing / move to a calmer area with early de-escalation / add staff and a written safety plan
- *It depends on:* confusion or irritability, loud or threatening behavior, violence in the past month, drug use or withdrawal, refusal of medicine, ward crowding
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* APNA: seclusion and restraint
- <sub>`psychi-283`, draft</sub>

**Prescribe dexmedetomidine film for agitation at home in schizophrenia, schizoaffective or bipolar disorder?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Prescribe for home use / Use only in a supervised setting / Adjust regular treatment instead
- *It depends on:* low blood pressure or slow pulse, long QT, sedative or opioid use, liver disease, age 65 or older, past supervised response, someone at home
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: dexmedetomidine sublingual film label
- *Documents:* [2026 in Review: FDA Approvals, Practice Guidelines, and Label Changes in Psychiatry](https://psychopharmacologyinstitute.com/publication/2026-in-review-fda-approvals-practice-guidelines-and-label-changes-in-psychiatry/) (2026)
- <sub>`psychi-006`, checked by an AI acting as a specialist</sub>

**Which calming medicine should be given for severe agitation in the emergency department?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Oral medicine offered first / Antipsychotic injection, with or without midazolam / Midazolam injection alone / Ketamine injection for extreme danger
- *It depends on:* likely cause, willingness to swallow, alcohol or sedatives on board, breathing risk, heart rhythm risk, age
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACEP: severe agitation
- *Documents:* [Clinical Policy: Critical Issues in the Evaluation and Management of Adult Out-of-Hospital or…](https://doi.org/10.1016/j.annemergmed.2023.09.010) (2024); [Clinical Policy: Critical Issues in the Diagnosis and Management of the Adult Psychiatric…](https://doi.org/10.1016/j.annemergmed.2017.01.036) (2017)
- <sub>`psychi-004`, checked by an AI acting as a specialist</sub>

**Which injected medicine for dangerous agitation in pregnancy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Offer an oral medicine first / Haloperidol, with or without lorazepam or diphenhydramine / Lorazepam for withdrawal or catatonia / Magnesium and obstetric care when eclampsia is possible
- *It depends on:* weeks pregnant, eclampsia or medical cause, alcohol or drug withdrawal, usual psychiatric drug, breathing risk, QT interval
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* American Association for Emergency Psychiatry: agitation; ACEP: severe agitation
- <sub>`psychi-078`, checked by an AI acting as a specialist</sub>

**Give an injected benzodiazepine soon after an olanzapine injection when agitation continues?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Repeat olanzapine after the label interval / Different single injection with monitoring / Benzodiazepine only with continuous breathing monitoring
- *It depends on:* minutes since olanzapine, alcohol or opioids on board, breathing and oxygen, blood pressure, danger level, monitoring available
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: olanzapine injection label; ACEP: severe agitation
- *Documents:* [Clinical Policy: Critical Issues in the Evaluation and Management of Adult Out-of-Hospital or…](https://doi.org/10.1016/j.annemergmed.2023.09.010) (2024)
- <sub>`psychi-079`, checked by an AI acting as a specialist</sub>

**Use physical restraint or seclusion when calming the patient has failed?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* One-to-one staff and quiet room / Medicine with patient agreement / Restraint with constant watch / Seclusion
- *It depends on:* immediate danger to others or self, medical illness, trauma history, age or pregnancy, intoxication, staff available
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* CMS: restraint and seclusion rules
- *Documents:* [Updates to American Psychiatric Nurses Association: Seclusion and Restraint Position Statement…](https://doi.org/10.1177/10783903231184200) (2024)
- <sub>`psychi-005`, checked by an AI acting as a specialist</sub>

**Give the as-needed calming medicine now, or try another way to settle the patient first?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* talk and change the surroundings / offer a tablet / call the prescriber and the response team
- *It depends on:* signs of rising agitation, what the patient asks for, trigger that can be removed, sedatives already given today, breathing or heart risk, past response
- *AI:* ● recommends. Today: early research
- *Guidance to check:* American Association for Emergency Psychiatry: agitation
- <sub>`psychi-284`, draft</sub>

**Release restraints now, or keep them on until sedation works?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Release fully with close observation / Release limb by limb / Continue with constant watch and repeat review
- *It depends on:* calm behavior and ability to agree, breathing and pulse, skin and circulation, injury or stimulant use, time in restraint, staff for close watch
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* CMS: restraint and seclusion rules
- *Documents:* [Updates to American Psychiatric Nurses Association: Seclusion and Restraint Position Statement…](https://doi.org/10.1177/10783903231184200) (2024)
- <sub>`psychi-080`, checked by an AI acting as a specialist</sub>

**Which vital sign schedule is needed after an emergency calming injection?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* standard timed checks / closer checks with continuous oxygen monitoring / watch breathing and wakefulness by eye until safe to touch
- *It depends on:* drugs given and timing, level of sedation, alcohol or opioids on board, sleep apnea or heart disease, oxygen reading, patient lets staff near
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* APNA: seclusion and restraint; American Association for Emergency Psychiatry: agitation
- <sub>`psychi-285`, draft</sub>

**Discharge an inpatient who was recently violent on the ward?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Discharge with safety and medicine plan / Extend stay for treatment / Refer to forensic or intensive community team
- *It depends on:* recent violence and triggers, past convictions, psychosis control, substance use, weapons and named targets, housing and follow-up
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* Local policy
- <sub>`psychi-081`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Alcohol use disorder</b> (10)</summary>

**Admit a pregnant patient who drinks daily and wants to stop?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Admit for monitored withdrawal with obstetric care / Residential program with obstetric links / Outpatient support when withdrawal is unlikely
- *It depends on:* weeks pregnant, drinks per day and last drink, past withdrawal seizure or delirium, current symptoms, other drugs used, bleeding or contractions
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASAM: alcohol withdrawal management; ACOG: alcohol use in pregnancy
- *Documents:* [The ASAM Clinical Practice Guideline on Alcohol Withdrawal Management](https://doi.org/10.1097/adm.0000000000000668) (2020)
- <sub>`psychi-082`, checked by an AI acting as a specialist</sub>

**Treat alcohol withdrawal at home rather than in hospital?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home treatment with daily contact / Residential withdrawal unit / Hospital admission
- *It depends on:* past withdrawal seizures or delirium, withdrawal score, other illness, pregnancy, sedative use, support at home
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ASAM: alcohol withdrawal management
- *Documents:* [Canadian guideline for the clinical management of high-risk drinking and alcohol use disorder](https://doi.org/10.1503/cmaj.230715) (2023); [The ASAM Clinical Practice Guideline on Alcohol Withdrawal Management](https://doi.org/10.1097/adm.0000000000000668) (2020)
- *Also faced in:* [Primary care and prevention](primary-care-and-prevention.md)
- <sub>`psychi-007`, checked by an AI acting as a specialist</sub>

**Agree on stopping completely or on cutting down as the drinking goal?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Stop completely / Cut down with a review date / Cut down first then decide on stopping
- *It depends on:* severity of the disorder, liver or pancreas disease, past severe withdrawal, pregnancy, past attempts to cut down, patient preference
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* CRISM: high-risk drinking and alcohol use disorder
- *Documents:* [Canadian guideline for the clinical management of high-risk drinking and alcohol use disorder](https://doi.org/10.1503/cmaj.230715) (2023)
- <sub>`psychi-083`, checked by an AI acting as a specialist</sub>

**Start an antidepressant now for low mood in a heavy drinker, or treat the drinking first?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Treat drinking first and recheck mood within weeks / Antidepressant alongside alcohol treatment / Urgent psychiatric assessment
- *It depends on:* depression before drinking or in sober periods, suicidal thoughts, weeks since last drink, past response, bipolar history, current drinking
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CRISM: high-risk drinking and alcohol use disorder; VA/DoD: substance use disorders
- *Documents:* [Canadian guideline for the clinical management of high-risk drinking and alcohol use disorder](https://doi.org/10.1503/cmaj.230715) (2023)
- <sub>`psychi-084`, checked by an AI acting as a specialist</sub>

**Which medicine should be started to reduce or stop drinking?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Naltrexone / Acamprosate / Disulfiram with supervision when the goal is stopping / Topiramate or gabapentin / Semaglutide when obesity or diabetes also needs it
- *It depends on:* goal of cutting down or stopping, opioid use, liver disease, kidney function, pregnancy potential and past response, obesity or diabetes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* APA: medicines for alcohol use disorder; VA/DoD: substance use disorders
- *Documents:* [Canadian guideline for the clinical management of high-risk drinking and alcohol use disorder](https://doi.org/10.1503/cmaj.230715) (2023)
- <sub>`psychi-008`, checked by an AI acting as a specialist</sub>

**Which medicine to prevent drinking relapse in a patient with cirrhosis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Acamprosate / Baclofen / Naltrexone when liver disease is compensated / Gabapentin
- *It depends on:* jaundice or fluid in the belly, liver severity score, kidney function, past encephalopathy, opioid use, transplant plans
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AASLD: alcohol-associated liver disease; ACG: alcohol-associated liver disease
- *Documents:* [ACG Clinical Guideline: Alcohol-Associated Liver Disease](https://doi.org/10.14309/ajg.0000000000002572) (2024)
- *Also faced in:* [Gastroenterology and liver](gastroenterology-and-liver.md)
- <sub>`psychi-085`, checked by an AI acting as a specialist</sub>

**Add phenobarbital or move to ICU when withdrawal worsens despite benzodiazepines?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* More frequent benzodiazepine doses / Add phenobarbital / Move to ICU for infusion
- *It depends on:* total benzodiazepine given, withdrawal score trend, breathing, confusion or seizure, liver disease, another missed illness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASAM: alcohol withdrawal management
- *Documents:* [The ASAM Clinical Practice Guideline on Alcohol Withdrawal Management](https://doi.org/10.1097/adm.0000000000000668) (2020); [Guidelines for Reasonable and Appropriate Care in the Emergency Department (GRACE-4): Alcohol…](https://doi.org/10.1111/acem.14911) (2024)
- <sub>`psychi-009`, checked by an AI acting as a specialist</sub>

**Dose alcohol withdrawal medicine by symptom score or on a fixed schedule?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* doses by symptom score / fixed tapering schedule / front-loaded doses with close watching
- *It depends on:* past seizures or delirium, can answer score questions, trained staff on the unit, current severity, liver or lung disease, other sedatives
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ASAM: alcohol withdrawal
- *Documents:* [The ASAM Clinical Practice Guideline on Alcohol Withdrawal Management](https://doi.org/10.1097/adm.0000000000000668) (2020)
- <sub>`psychi-308`, draft</sub>

**Change treatment when heavy drinking returns on naltrexone tablets?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Monthly naltrexone injection / Switch to acamprosate / Switch to topiramate or gabapentin / Supervised disulfiram when the goal is stopping
- *It depends on:* doses missed, drinks per week before and now, side effects, kidney and liver tests, untreated depression or anxiety, someone to supervise doses
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CRISM: high-risk drinking and alcohol use disorder; APA: medicines for alcohol use disorder
- *Documents:* [Canadian guideline for the clinical management of high-risk drinking and alcohol use disorder](https://doi.org/10.1503/cmaj.230715) (2023)
- <sub>`psychi-086`, checked by an AI acting as a specialist</sub>

**Stop withdrawal score checks in a patient who seems settled?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* stop checks / space checks out / keep the current schedule
- *It depends on:* hours since last drink, hours since last sedative dose, last few scores, past delirium, vital signs, other cause of symptoms
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASAM: alcohol withdrawal
- <sub>`psychi-309`, draft</sub>

</details>

<details>
<summary><b>Antipsychotic side effects</b> (8)</summary>

**Start metformin together with olanzapine or clozapine, before weight rises?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start both together / Weigh often and add metformin at first gain / Choose a lower-risk antipsychotic
- *It depends on:* starting weight and A1c, age, early weight gain, eGFR, pregnancy plans, alcohol use or liver disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Metformin for the Prevention of Antipsychotic-Induced Weight Gain: Guideline Development and…](https://doi.org/10.1093/schbul/sbae205) (2025)
- <sub>`psychi-087`, checked by an AI acting as a specialist</sub>

**Give an injected anticholinergic at once for neck spasm or noisy breathing after an antipsychotic?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Inject benztropine or diphenhydramine now / Inject and call the airway team / Oral anticholinergic and observe when mild with clear airway / Treat as allergy or seizure alongside
- *It depends on:* noisy breathing or trouble swallowing, hours since dose, eyes or jaw fixed, allergy signs, glaucoma or urinary retention, past dystonia
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: haloperidol label
- <sub>`psychi-088`, checked by an AI acting as a specialist</sub>

**Treat new restlessness as akathisia, or as worsening psychosis?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Lower dose or switch drug / Add propranolol or mirtazapine / Raise the antipsychotic for psychosis
- *It depends on:* days since dose rise, urge to move the legs, relief on walking, suicidal thoughts, missed doses, stimulant or withdrawal state
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* APA: schizophrenia
- *Documents:* [The American Psychiatric Association Practice Guideline for the Treatment of Patients With…](https://doi.org/10.1176/appi.ajp.2020.177901) (2020)
- <sub>`psychi-089`, checked by an AI acting as a specialist</sub>

**Act now on diabetes and heart risk in a young person with psychosis before weight rises?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Healthy living program with scheduled tests / Switch to a lower-risk antipsychotic / Add metformin
- *It depends on:* age and ethnicity, body mass index, smoking, cholesterol and triglycerides, current antipsychotic, family history of diabetes
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* APA: schizophrenia; ADA: diabetes and antipsychotic drugs
- *Documents:* [The psychosis metabolic risk calculator (PsyMetRiC) for young people with psychosis:…](https://doi.org/10.1016/j.lanepe.2022.100493) (2022)
- <sub>`psychi-254`, draft</sub>

**Start an antipsychotic when the baseline QT interval is already long?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Correct electrolytes and remove other QT drugs first / Lower-risk drug with repeat ECG / Benzodiazepine or non-drug care for now
- *It depends on:* QT value and heart rate, potassium and magnesium, heart disease or fainting, methadone or other QT drugs, urgency of treatment, family sudden death
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* APA: schizophrenia; FDA: ziprasidone label
- *Documents:* [The American Psychiatric Association Practice Guideline for the Treatment of Patients With…](https://doi.org/10.1176/appi.ajp.2020.177901) (2020)
- <sub>`psychi-090`, checked by an AI acting as a specialist</sub>

**Change the antipsychotic when raised prolactin causes missed periods or sexual problems?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Lower dose or switch drug / Add low-dose aripiprazole / Pituitary MRI with endocrine review / Continue and treat low estrogen with specialist advice
- *It depends on:* pregnancy test, prolactin level and drug, headache or vision change, thyroid and kidney function, relapse risk, bone risk and fertility plans
- *AI:* ● recommends. Today: early research
- *Guidance to check:* APA: schizophrenia
- *Documents:* [Clinical Practice Guideline for the Management of First-Episode Psychosis and Schizophrenia:…](https://www.healthquality.va.gov/guidelines/MH/scz/VA-DoD-CPG-Schizophrenia-Provider-Summary-30_final.pdf) (2023); [Pharmacological and Somatic Treatments for First-Episode Psychosis and Schizophrenia: Synopsis…](https://mirecc.va.gov/visn22/Buchanan_et_al_2025_Pharmacological_and_Somatic_Treatments_for_First-Episode_Psychosis_and_Sz_Synopsis_of_VA_DoD_CPG.pdf) (2025)
- <sub>`psychi-091`, checked by an AI acting as a specialist</sub>

**Stop benztropine that was started with an antipsychotic?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Taper and recheck movements / Continue at the lowest dose / Switch antipsychotic, then taper
- *It depends on:* age and memory, constipation or urinary retention, tardive movements, months without stiffness, antipsychotic type and dose, clozapine use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* APA: schizophrenia
- *Documents:* [The American Psychiatric Association Practice Guideline for the Treatment of Patients With…](https://doi.org/10.1176/appi.ajp.2020.177901) (2020)
- <sub>`psychi-092`, checked by an AI acting as a specialist</sub>

**Who orders and acts on overdue weight, sugar and lipid checks on an antipsychotic?**

- *When:* Monitor · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* test in the psychiatric clinic today / send a clear request to primary care / pharmacist-led monitoring visit
- *It depends on:* months since last results, a regular primary care doctor, drug's metabolic risk, last abnormal value, chance to test at today's visit, patient willing
- *AI:* ■ acts. Today: early research
- *Guidance to check:* APA and American Diabetes Association: antipsychotic metabolic monitoring
- <sub>`psychi-300`, draft</sub>

</details>

<details>
<summary><b>Anxiety disorders</b> (7)</summary>

**Screen an adult under 65 without symptoms for anxiety at a routine visit?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Screen with a brief questionnaire / Ask only when clues appear / Full interview for those at high risk
- *It depends on:* pregnancy or recent birth, past anxiety or depression, recent stress or loss, alcohol or drug use, long-term illness, access to follow-up care
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* USPSTF: anxiety screening in adults
- *Documents:* [Screening for Anxiety Disorders in Adults: US Preventive Services Task Force Recommendation…](https://doi.org/10.1001/jama.2023.9301) (2023)
- <sub>`psychi-262`, draft</sub>

**Test for heart, lung, thyroid or adrenal disease before calling an attack panic?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* ECG and emergency testing now / Targeted clinic tests then treat / Treat as panic disorder without more tests
- *It depends on:* age and heart risk, chest pain or fainting on effort, clot risk, spells with high blood pressure, weight loss or tremor, stimulant or caffeine use
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Anxiety Disorders Association of Canada: anxiety and related disorders
- *Documents:* [Canadian clinical practice guidelines for the management of anxiety, posttraumatic stress and…](https://doi.org/10.1186/1471-244x-14-s1-s1) (2014)
- <sub>`psychi-093`, checked by an AI acting as a specialist</sub>

**Prescribe a benzodiazepine for severe anxiety while the antidepressant takes effect?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Antidepressant and therapy only with early review / Short course with a fixed stop date / Hydroxyzine or another non-benzodiazepine
- *It depends on:* substance use history, opioid or alcohol use, age and fall risk, breathing or sleep disorder, pregnancy, past benzodiazepine use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: benzodiazepine boxed warning; Anxiety Disorders Association of Canada: anxiety and related disorders
- *Documents:* [Canadian clinical practice guidelines for the management of anxiety, posttraumatic stress and…](https://doi.org/10.1186/1471-244x-14-s1-s1) (2014)
- <sub>`psychi-063`, checked by an AI acting as a specialist</sub>

**Start anxiety treatment while the patient is still drinking heavily, or wait?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Treat both now with therapy and a safe drug / Treat alcohol first and recheck in weeks / Manage withdrawal in hospital first
- *It depends on:* anxiety before drinking began, amount and last drink, withdrawal risk, suicidal thoughts, past sober periods, sedative use
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* VA/DoD: substance use disorders
- <sub>`psychi-094`, checked by an AI acting as a specialist</sub>

**Start therapy, a serotonin antidepressant or both for an adult with generalized anxiety or panic?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Cognitive behavioral therapy / Serotonin antidepressant / Both together / Guided self-help with early review
- *It depends on:* severity and avoidance, depression or suicidal thoughts, alcohol or drug use, past response, therapy access, patient preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Anxiety Disorders Association of Canada: anxiety and related disorders
- *Documents:* [Canadian clinical practice guidelines for the management of anxiety, posttraumatic stress and…](https://doi.org/10.1186/1471-244x-14-s1-s1) (2014)
- <sub>`psychi-011`, checked by an AI acting as a specialist</sub>

**Treat social or performance fear with therapy, a daily drug or a dose before events?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Cognitive behavioral therapy with exposure / Daily serotonin antidepressant / Beta blocker before single performances
- *It depends on:* one setting or many, frequency of events, asthma or slow pulse, alcohol used to cope, depression, therapy access
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Anxiety Disorders Association of Canada: anxiety and related disorders
- *Documents:* [Canadian clinical practice guidelines for the management of anxiety, posttraumatic stress and…](https://doi.org/10.1186/1471-244x-14-s1-s1) (2014)
- <sub>`psychi-095`, checked by an AI acting as a specialist</sub>

**Which next step when generalized anxiety persists after two serotonin drugs?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Intensive therapy after rechecking diagnosis / Switch to a serotonin-norepinephrine drug / Buspirone / Pregabalin / Quetiapine
- *It depends on:* doses and weeks taken, therapy completed, alcohol or opioid use, breathing or sleep disorder, weight and blood sugar, bipolar or trauma history
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Anxiety Disorders Association of Canada: anxiety and related disorders
- *Documents:* [Canadian clinical practice guidelines for the management of anxiety, posttraumatic stress and…](https://doi.org/10.1186/1471-244x-14-s1-s1) (2014)
- <sub>`psychi-096`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Autism</b> (4)</summary>

**Search for illness before treating sudden behavior change in a non-speaking autistic person?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Full exam with targeted tests / Exam under sedation when needed / Catatonia assessment / Behavioral review when no illness is found
- *It depends on:* fever or weight loss, dental or belly pain, constipation, staring spells or seizures, new freezing or mutism, recent drug or home change
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AACAP: psychiatric disorders with intellectual disability; AAP: autism spectrum disorder
- *Documents:* [Practice Parameter for the Assessment and Treatment of Psychiatric Disorders in Children and…](https://doi.org/10.1016/j.jaac.2019.11.018) (2020)
- <sub>`psychi-097`, checked by an AI acting as a specialist</sub>

**Give leucovorin to an autistic child at the parents' request?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Decline and explain the evidence / Refer for cerebral folate deficiency testing / Specialist-monitored trial
- *It depends on:* low spinal fluid folate or known gene variant, seizures or movement problems, developmental regression, current drugs, what parents hope for, specialist access
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: leucovorin label; AAP: autism spectrum disorder
- <sub>`psychi-098`, checked by an AI acting as a specialist</sub>

**Start an antipsychotic for severe aggression in an autistic child?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Look for pain or trigger first / Behavior therapy / Add risperidone or aripiprazole
- *It depends on:* risk of injury, pain or medical trigger, behavior therapy so far, weight and blood sugar, sleep, communication support
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: autism spectrum disorder; FDA: risperidone label
- *Documents:* [Identification, Evaluation, and Management of Children With Autism Spectrum Disorder](https://doi.org/10.1542/peds.2019-3447) (2020)
- <sub>`psychi-012`, checked by an AI acting as a specialist</sub>

**Start melatonin for poor sleep in an autistic child?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Behavioral sleep plan first / Add melatonin / Test for a sleep or medical cause
- *It depends on:* behavioral sleep plan tried, snoring or restless legs, seizures, reflux or pain, other drugs that disturb sleep, daytime behavior
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAN: insomnia in autism spectrum disorder
- *Documents:* [Practice guideline: Treatment for insomnia and disrupted sleep behavior in children and…](https://doi.org/10.1212/wnl.0000000000009033) (2020)
- <sub>`psychi-099`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Bipolar disorder</b> (20)</summary>

**Is this depression bipolar, so an antidepressant alone should be avoided?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Treat as bipolar depression / Treat as unipolar with close review / Interview family before treating
- *It depends on:* past elevated mood, family history, age at first episode, reaction to past antidepressants, psychosis, substance use
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* VA/DoD: bipolar disorder; CANMAT: bipolar disorder
- *Documents:* [VA/DoD Clinical Practice Guideline for the Management of Bipolar Disorder: Quick Reference…](https://www.healthquality.va.gov/guidelines/MH/bd/VA-DoD-CPG-BD-Quick-Reference-GuideFinal508.pdf) (2023)
- <sub>`psychi-013`, checked by an AI acting as a specialist</sub>

**Treat fast mood swings as bipolar II disorder or as borderline personality disorder?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Start a mood drug for bipolar II / Start dialectical behavior therapy without a mood drug / Chart mood and get outside history first / Treat both
- *It depends on:* length of each mood shift, trigger by relationships, less need for sleep without tiredness, family history, self-harm pattern, substance use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CANMAT: bipolar disorder
- <sub>`psychi-100`, checked by an AI acting as a specialist</sub>

**Follow a teenager in a mood clinic when a parent has bipolar disorder and symptoms have begun?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Family education and return if symptoms change / Regular visits in a mood disorder clinic / Start therapy now with regular visits
- *It depends on:* age now, brief spells of high mood, depression or anxiety, sleep change, parent's age at onset, substance use
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AACAP: bipolar disorder in children and adolescents
- *Documents:* [Development and validation of a risk calculator for major mood disorders among the offspring…](https://doi.org/10.1016/j.eclinm.2021.101083) (2021)
- <sub>`psychi-255`, draft</sub>

**Start lithium when age and kidney tests suggest a high chance of later kidney disease?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start with closer kidney tests / Ask nephrology before starting / Choose another mood drug
- *It depends on:* age and sex, eGFR now and its past trend, high blood pressure or diabetes, interacting drugs, past or family response to lithium, suicidal behavior
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* FDA: lithium label; CANMAT: bipolar disorder
- *Documents:* [Prediction of individuals at high risk of chronic kidney disease during treatment with lithium…](https://doi.org/10.1186/s12916-021-01964-z) (2021)
- <sub>`psychi-256`, draft</sub>

**Stop the antidepressant alone or also start a mood drug when mania appears on treatment?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop antidepressant and review within days / Stop and start an antimanic drug / Stop and admit
- *It depends on:* severity and sleep loss, psychosis, days since start or dose rise, past mania or family history, danger to self or money, drug half-life
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CANMAT: bipolar disorder
- *Documents:* [Canadian Network for Mood and Anxiety Treatments (CANMAT) and International Society for…](https://doi.org/10.1111/bdi.12609) (2018)
- <sub>`psychi-101`, checked by an AI acting as a specialist</sub>

**Which drug or combination should be started for acute mania?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Antipsychotic alone / Lithium plus antipsychotic / Valproate plus antipsychotic / Lithium alone
- *It depends on:* severity and psychosis, past response, pregnancy potential, kidney and liver function, stimulant or steroid use, willingness to take tablets
- *AI:* ● recommends. Today: early research
- *Guidance to check:* VA/DoD: bipolar disorder; CANMAT: bipolar disorder
- *Documents:* [VA/DoD Clinical Practice Guideline for the Management of Bipolar Disorder: Quick Reference…](https://www.healthquality.va.gov/guidelines/MH/bd/VA-DoD-CPG-BD-Quick-Reference-GuideFinal508.pdf) (2023); [Canadian Network for Mood and Anxiety Treatments (CANMAT) and International Society for…](https://doi.org/10.1111/bdi.12609) (2018)
- <sub>`psychi-014`, checked by an AI acting as a specialist</sub>

**Which drug should be used for bipolar depression?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Quetiapine or lurasidone / Cariprazine or lumateperone / Lamotrigine or lithium / Add antidepressant to a mood stabilizer
- *It depends on:* past response, history of rapid switching, weight and diabetes, pregnancy potential, urgency, kidney function
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CANMAT: bipolar disorder; VA/DoD: bipolar disorder
- *Documents:* [VA/DoD Clinical Practice Guideline for the Management of Bipolar Disorder: Quick Reference…](https://www.healthquality.va.gov/guidelines/MH/bd/VA-DoD-CPG-BD-Quick-Reference-GuideFinal508.pdf) (2023); [Canadian Network for Mood and Anxiety Treatments (CANMAT) and International Society for…](https://doi.org/10.1111/bdi.12609) (2018)
- <sub>`psychi-015`, checked by an AI acting as a specialist</sub>

**Which long-term drug should prevent relapse after a first manic episode?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Lithium / Quetiapine or another antipsychotic, by mouth or long-acting injection / Valproate, alone or with an antipsychotic / Lamotrigine when depression dominates
- *It depends on:* response in the acute episode, whether depression or mania dominates, kidney and thyroid function, weight and diabetes, pregnancy potential, missed doses
- *AI:* ● recommends. Today: early research
- *Guidance to check:* VA/DoD: bipolar disorder; CANMAT: bipolar disorder
- *Documents:* [VA/DoD Clinical Practice Guideline for the Management of Bipolar Disorder: Quick Reference…](https://www.healthquality.va.gov/guidelines/MH/bd/VA-DoD-CPG-BD-Quick-Reference-GuideFinal508.pdf) (2023); [Canadian Network for Mood and Anxiety Treatments (CANMAT) and International Society for…](https://doi.org/10.1111/bdi.12609) (2018)
- <sub>`psychi-102`, checked by an AI acting as a specialist</sub>

**Which lithium blood level should be the target for this patient?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Standard long-term range / Lower range for older or kidney-impaired patients / Higher range during acute mania
- *It depends on:* age, acute mania or long-term prevention, kidney function, heart disease, tremor or thinking problems, breakthrough episodes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: lithium label; ISBD: bipolar disorder in older adults
- *Documents:* [Lithium effects on renal functioning: an expert opinion and management algorithm](https://doi.org/10.1186/s40345-026-00423-z) (2026); [Towards a Safe and Effective Lithium Therapeutic Range for Older Adults With Bipolar Disorder:…](https://doi.org/10.1111/bdi.70151) (2026)
- <sub>`psychi-103`, checked by an AI acting as a specialist</sub>

**Continue lithium when kidney function is slowly falling?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue at a lower level with closer tests / Ask nephrology before changing / Cross-taper to another drug
- *It depends on:* eGFR trend, lithium level, years on lithium, past response, other kidney risks, interacting drugs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: lithium label; VA/DoD: bipolar disorder
- *Documents:* [Lithium effects on renal functioning: an expert opinion and management algorithm](https://doi.org/10.1186/s40345-026-00423-z) (2026)
- <sub>`psychi-017`, checked by an AI acting as a specialist</sub>

**Hold or lower lithium during vomiting, poor drinking or a new interacting drug?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Hold and check level today / Lower dose and recheck within a week / Swap the interacting drug and keep lithium / Send to emergency
- *It depends on:* tremor, unsteadiness or confusion, fluid losses, new diuretic, ACE inhibitor or anti-inflammatory drug, last lithium level, kidney function, age
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: lithium label
- <sub>`psychi-104`, checked by an AI acting as a specialist</sub>

**Keep valproate in a patient who could become pregnant when other mood drugs have failed?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Switch to another drug before conception / Continue with reliable contraception / Specialist preconception review first
- *It depends on:* pregnancy test now, pregnancy plans and contraception, drugs already tried, past severity, risk of relapse on change, folic acid use
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: valproate label; ACOG: mental health conditions in pregnancy and postpartum
- *Documents:* [VA/DoD Clinical Practice Guideline for the Management of Bipolar Disorder: Quick Reference…](https://www.healthquality.va.gov/guidelines/MH/bd/VA-DoD-CPG-BD-Quick-Reference-GuideFinal508.pdf) (2023); [Treatment and Management of Mental Health Conditions During Pregnancy and Postpartum: ACOG…](https://doi.org/10.1097/aog.0000000000005202) (2023)
- <sub>`psychi-016`, checked by an AI acting as a specialist</sub>

**Stop lamotrigine for a new rash?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop and examine same day / Stop and send to emergency / Continue with close review when rash clearly has another cause
- *It depends on:* weeks since start or dose rise, fever or mouth sores, blistering or spread of rash, valproate use, speed of dose increase, past mood severity
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: lamotrigine label
- <sub>`psychi-064`, checked by an AI acting as a specialist</sub>

**Stop lithium after years without a mood episode?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue at the lowest working level / Taper slowly with a relapse plan / Cross-taper to another preventive drug
- *It depends on:* years well, number and severity of past episodes, past suicide attempts, kidney function trend, side effects, pregnancy plans
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* VA/DoD: bipolar disorder; CANMAT: bipolar disorder
- *Documents:* [VA/DoD Clinical Practice Guideline for the Management of Bipolar Disorder: Quick Reference…](https://www.healthquality.va.gov/guidelines/MH/bd/VA-DoD-CPG-BD-Quick-Reference-GuideFinal508.pdf) (2023); [Canadian Network for Mood and Anxiety Treatments (CANMAT) and International Society for…](https://doi.org/10.1111/bdi.12609) (2018)
- <sub>`psychi-105`, checked by an AI acting as a specialist</sub>

**Stop lithium when thyroid tests or blood calcium become abnormal?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue lithium and give thyroid hormone / Continue and refer for high calcium / Cross-taper to another drug
- *It depends on:* thyroid hormone levels, repeat calcium and parathyroid hormone, symptoms, kidney stones or bone loss, past benefit from lithium, relapse history
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: lithium label
- <sub>`psychi-106`, checked by an AI acting as a specialist</sub>

**Stop valproate when ammonia, liver tests or platelets become abnormal?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop and send to emergency / Lower dose and repeat tests within days / Continue with repeat tests when mild and symptom-free
- *It depends on:* sleepiness or vomiting, belly pain, size and speed of change, bleeding or planned surgery, drug level, topiramate use or possible urea cycle disorder
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: valproate label
- <sub>`psychi-107`, checked by an AI acting as a specialist</sub>

**Treat new tremor and confusion as lithium toxicity even when the level looks normal?**

- *When:* Monitor · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Hold lithium and send to emergency / Hold lithium and call poison center or nephrology about dialysis / Hold lithium and look for infection, stroke or another cause
- *It depends on:* severity of confusion, lithium level and timing, kidney function, dehydration, new interacting drug, acute or long-term use
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: lithium label
- <sub>`psychi-018`, checked by an AI acting as a specialist</sub>

**Which next step when bipolar depression has not improved after two approved drugs?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Switch or combine approved drugs / Add magnetic stimulation / Electroconvulsive therapy / Add bright light with mania watch
- *It depends on:* adherence and doses, rapid cycling or antidepressant use, thyroid and substance use, suicidal risk, psychosis, pregnancy potential
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* VA/DoD: bipolar disorder; ISBD: treatment-resistant bipolar depression
- *Documents:* [VA/DoD Clinical Practice Guideline for the Management of Bipolar Disorder: Quick Reference…](https://www.healthquality.va.gov/guidelines/MH/bd/VA-DoD-CPG-BD-Quick-Reference-GuideFinal508.pdf) (2023); [Light therapy for bipolar disorders: Clinical recommendations from the international society…](https://doi.org/10.1080/19585969.2025.2533806) (2025); [Defining Treatment-Resistant Bipolar Depression: Recommendations From the ISBD Task Force](https://doi.org/10.1111/bdi.70048) (2025)
- <sub>`psychi-108`, checked by an AI acting as a specialist</sub>

**Refill lithium when the level and kidney tests are overdue?**

- *When:* Monitor · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* short refill with tests this week / full refill with a dated test order / same-day tests before the next dose
- *It depends on:* months since last tests, new interacting drugs, tremor or vomiting, age and kidney function, risk of relapse or self-harm, supply left
- *AI:* ● recommends. Today: early research
- *Guidance to check:* VA/DoD: bipolar disorder
- <sub>`psychi-298`, draft</sub>

**Draw the next lithium level now, or wait?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* wait for steady state, then a timed morning sample / sample now because of symptoms / routine periodic level
- *It depends on:* days since the dose change, hours since the last dose, new interacting drug, kidney function, symptoms of toxicity, pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* VA/DoD: bipolar disorder; CANMAT/ISBD: bipolar disorder
- <sub>`psychi-299`, draft</sub>

</details>

<details>
<summary><b>Body-focused and hoarding disorders</b> (2)</summary>

**Make a home visit or call an agency when hoarding makes the home unsafe?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home visit with voluntary clean-up and therapy / Adult or child protective services / Urgent fire or housing safety referral / Capacity and memory assessment
- *It depends on:* blocked exits or fire risk, children or frail adults in the home, animals, dementia or psychosis, risk of eviction, capacity and willingness
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* Local policy
- <sub>`psychi-109`, checked by an AI acting as a specialist</sub>

**Start habit reversal therapy, medicine or both for hair pulling or skin picking?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Habit reversal therapy / Add acetylcysteine or another medicine / Treat infection or suspected hair ball first
- *It depends on:* age, awareness of pulling, skin infection or scars, hair swallowed or belly pain, depression or anxiety, stimulant or cocaine use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Trichotillomania and its treatment: an updated review and recommendations](https://doi.org/10.1080/14737175.2025.2557395) (2025)
- <sub>`psychi-110`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Borderline personality disorder</b> (4)</summary>

**Admit a patient with borderline personality disorder after repeated self-harm?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home with crisis plan and early therapy visit / Brief crisis admission / Partial hospital program
- *It depends on:* change from usual pattern, current intent, psychosis or depression, substance use, therapist contact, past effect of admission
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* APA: borderline personality disorder
- *Documents:* [The American Psychiatric Association Practice Guideline for the Treatment of Patients With…](https://doi.org/10.1176/appi.ajp.24181010) (2024)
- <sub>`psychi-019`, checked by an AI acting as a specialist</sub>

**Diagnose borderline personality disorder in a teenager, or wait and treat symptoms?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Diagnose and start skills-based therapy / Treat symptoms and reassess in months / Full assessment for trauma, mood disorder or autism first
- *It depends on:* years of the pattern, self-harm and unstable relationships, trauma or abuse, bipolar disorder or autism, substance use, family view of the label
- *AI:* ● recommends. Today: early research
- *Guidance to check:* APA: borderline personality disorder
- <sub>`psychi-111`, checked by an AI acting as a specialist</sub>

**Which structured psychotherapy for borderline personality disorder?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Dialectical behavior therapy / Good psychiatric management / Mentalization-based therapy / Transference-focused therapy
- *It depends on:* self-harm frequency, therapy access and waiting time, past therapy and dropout, substance use or eating disorder, trauma symptoms, patient goals
- *AI:* ● recommends. Today: early research
- *Guidance to check:* APA: borderline personality disorder
- *Documents:* [The American Psychiatric Association Practice Guideline for the Treatment of Patients With…](https://doi.org/10.1176/appi.ajp.24181010) (2024)
- <sub>`psychi-112`, checked by an AI acting as a specialist</sub>

**Cut back psychiatric drugs in a patient with borderline personality disorder on several?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Stop one drug at a time / Keep only drugs for a proven co-occurring disorder / Leave unchanged until the crisis passes
- *It depends on:* proven depression or bipolar disorder, benefit from each drug, overdose risk, weight and sedation, benzodiazepine use, current crisis
- *AI:* ● recommends. Today: early research
- *Guidance to check:* APA: borderline personality disorder
- *Documents:* [The American Psychiatric Association Practice Guideline for the Treatment of Patients With…](https://doi.org/10.1176/appi.ajp.24181010) (2024)
- <sub>`psychi-113`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Cannabis use disorder</b> (4)</summary>

**Diagnose cannabis use disorder in a patient who uses cannabis daily for a medical reason?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Continue use with follow-up / Diagnose the disorder and offer treatment / Treat the underlying pain, sleep or anxiety and reassess
- *It depends on:* use beyond what was planned, failed attempts to cut down, symptoms when stopping, work or family harm, the medical problem treated, product strength
- *AI:* ● recommends. Today: early research
- *Guidance to check:* VA/DoD: substance use disorders
- <sub>`psychi-114`, checked by an AI acting as a specialist</sub>

**Give medicine for cannabis withdrawal or support alone?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Education and sleep advice / Short course for sleep or anxiety / Off-label gabapentin or a cannabinoid drug / Admit for psychiatric risk
- *It depends on:* days since last use, daily amount and strength, sleep loss, weight loss or vomiting, suicidal thoughts or psychosis, past relapse from withdrawal
- *AI:* ● recommends. Today: early research
- *Guidance to check:* VA/DoD: substance use disorders
- <sub>`psychi-115`, checked by an AI acting as a specialist</sub>

**Refer a pregnant patient who uses cannabis for nausea or anxiety to addiction care?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Treat nausea or anxiety and advise stopping / Refer to addiction and perinatal psychiatry care / Shared prenatal care with repeat screening
- *It depends on:* weeks pregnant, amount and frequency, reason for use, weight loss or repeated vomiting, other substances, state reporting rules
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: cannabis use in pregnancy and lactation
- <sub>`psychi-116`, checked by an AI acting as a specialist</sub>

**Which treatment for an adult who cannot cut down cannabis with brief advice?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Motivational plus cognitive behavioral therapy / Add reward-based therapy / Add an off-label medicine under specialist care
- *It depends on:* severity of the disorder, goal of stopping or cutting down, psychosis or bipolar history, anxiety or insomnia, therapy access, past treatment
- *AI:* ● recommends. Today: early research
- *Guidance to check:* VA/DoD: substance use disorders
- <sub>`psychi-117`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Capacity and involuntary care</b> (10)</summary>

**Admit a 16-year-old who refuses psychiatric care on a parent's consent?**

- *When:* Triage · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Admit with parent consent and seek assent / Intensive home or day program / Start involuntary process with legal review
- *It depends on:* danger level, maturity and capacity, minor consent age in the state or province, parents in agreement, custody, less restrictive care
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* Local policy
- <sub>`psychi-118`, checked by an AI acting as a specialist</sub>

**Place an involuntary hold on a patient who refuses psychiatric admission?**

- *When:* Triage · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Agree voluntary admission / Start involuntary hold / Outpatient plan with crisis team
- *It depends on:* danger to self or others, ability to meet basic needs, mental illness present, less restrictive options, local law, capacity
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* SAMHSA: civil commitment
- <sub>`psychi-020`, checked by an AI acting as a specialist</sub>

**Accept a refusal of medical treatment when the patient's capacity is in doubt?**

- *When:* Diagnose · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Accept refusal / Treat cause of confusion and reassess / Ask substitute decision-maker / Emergency treatment
- *It depends on:* understanding of the illness, reasoning, stable choice, delirium or psychosis, urgency, substitute decision-maker
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* Local policy
- <sub>`psychi-021`, checked by an AI acting as a specialist</sub>

**Ask for a firearm removal order for a patient in crisis?**

- *When:* Risk and prognosis · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Voluntary off-site storage / Clinician files the petition where state law allows / Ask family or police to seek an order / Admit and address guns before discharge
- *It depends on:* gun access, threat to self or others, voluntary storage refused, others at home, who may apply under local law, effect on trust
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* Local policy
- <sub>`psychi-119`, checked by an AI acting as a specialist</sub>

**Warn a possible victim or police when a patient makes a threat?**

- *When:* Risk and prognosis · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Step up treatment and review soon / Admit / Warn the person or police
- *It depends on:* named target, intent and plan, past violence, psychosis, substance use, local duty-to-protect law
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* HHS: HIPAA and serious threat disclosures; Local policy
- <sub>`psychi-022`, checked by an AI acting as a specialist</sub>

**Give an antipsychotic over the objection of a patient held involuntarily?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Keep offering and negotiate / Emergency dose for immediate danger / Seek court, board or substitute consent
- *It depends on:* immediate danger, capacity to decide on treatment, past response and wishes, less restrictive options, side effect history, state or provincial treatment law
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* Local policy
- <sub>`psychi-120`, checked by an AI acting as a specialist</sub>

**Extend an involuntary hold, or release the patient when it ends?**

- *When:* Monitor · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Release with early follow-up / Change to voluntary status / Apply to extend
- *It depends on:* current danger, change with treatment, insight and agreement to stay, support and follow-up, risk after past release, state or provincial time limits
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* Local policy
- <sub>`psychi-121`, checked by an AI acting as a specialist</sub>

**Seek court-ordered outpatient treatment for a patient who relapses after every discharge?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Voluntary intensive community care / Outpatient commitment or community treatment order / Conditional leave from hospital
- *It depends on:* admissions and violence after stopping treatment, legal criteria in the state or province, services available, long-acting injection use, patient view, family safety
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* SAMHSA: civil commitment; Local policy
- <sub>`psychi-122`, checked by an AI acting as a specialist</sub>

**Write a psychiatric advance directive now, or wait until the patient is more stable?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Complete a legal directive now / Agree an informal crisis plan / Wait and revisit when capacity is clear
- *It depends on:* capacity today, treatments that helped or harmed, trusted person to decide, state or provincial law, fear of forced care, time since last crisis
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* SAMHSA: psychiatric advance directives
- <sub>`psychi-274`, draft</sub>

**Let a voluntary psychiatric inpatient who asks to leave go, or start a legal hold?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* discharge with a safety plan / persuade to stay and review within the notice period / file for an involuntary hold
- *It depends on:* danger to self or others now, ability to meet basic needs, capacity, reason for leaving, family view and home support, state notice period
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* APA: voluntary and involuntary hospitalization
- <sub>`psychi-288`, draft</sub>

</details>

<details>
<summary><b>Catatonia</b> (6)</summary>

**Give a lorazepam test dose to a mute, motionless patient with suspected catatonia?**

- *When:* Diagnose · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Give lorazepam and rescore / EEG and medical tests first / Stop antipsychotic and give lorazepam in monitored bed
- *It depends on:* Bush-Francis catatonia score, fever or unstable pulse, recent antipsychotic, seizure or encephalitis signs, breathing risk, fluid intake
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* APA: catatonia
- *Documents:* [Catatonia: American Psychiatric Association Resource Document](https://doi.org/10.1016/j.jaclp.2025.05.001) (2025)
- <sub>`psychi-023`, checked by an AI acting as a specialist</sub>

**Try lorazepam in an autistic teenager who has slowed, frozen or stopped speaking?**

- *When:* Diagnose · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Lorazepam trial with repeat scoring / Medical and seizure work-up alongside lorazepam / Treat pain, mood or stress cause first
- *It depends on:* change from usual behavior, catatonia score, pain, seizure or infection signs, new antipsychotic, food and fluid intake, self-injury
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* APA: catatonia
- *Documents:* [Catatonia: American Psychiatric Association Resource Document](https://doi.org/10.1016/j.jaclp.2025.05.001) (2025); [Recommendations for a Pediatric Catatonia Clinical Pathway in Acute Medical Care Settings: A…](https://doi.org/10.1016/j.jaclp.2026.03.007) (2026)
- <sub>`psychi-123`, checked by an AI acting as a specialist</sub>

**Move a patient with catatonia and fever or unstable pulse to ICU for urgent electroconvulsive therapy?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* ICU with high-dose lorazepam / ICU plus urgent electroconvulsive therapy / Treat infection or encephalitis alongside
- *It depends on:* temperature, pulse and blood pressure swings, creatine kinase, recent antipsychotic, infection or encephalitis signs, response to lorazepam
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* APA: catatonia
- *Documents:* [Catatonia: American Psychiatric Association Resource Document](https://doi.org/10.1016/j.jaclp.2025.05.001) (2025)
- <sub>`psychi-124`, checked by an AI acting as a specialist</sub>

**Give an antipsychotic to a patient whose schizophrenia presents with catatonia?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Treat catatonia first and hold antipsychotics / Low-risk antipsychotic with lorazepam cover / Restart clozapine that was stopped suddenly
- *It depends on:* response to lorazepam, fever or high creatine kinase, past neuroleptic malignant syndrome, recent clozapine or sedative stop, low iron, severity of psychosis
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* APA: catatonia
- *Documents:* [Catatonia: American Psychiatric Association Resource Document](https://doi.org/10.1016/j.jaclp.2025.05.001) (2025)
- <sub>`psychi-125`, checked by an AI acting as a specialist</sub>

**Go to electroconvulsive therapy when lorazepam only partly relieves catatonia?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Raise lorazepam further / Start electroconvulsive therapy / Add memantine or amantadine while arranging it
- *It depends on:* days on lorazepam and dose, sedation or breathing problems, food and fluid intake, score change, access and consent law, age
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* APA: catatonia
- *Documents:* [Catatonia: American Psychiatric Association Resource Document](https://doi.org/10.1016/j.jaclp.2025.05.001) (2025); [Recommendations for a Pediatric Catatonia Clinical Pathway in Acute Medical Care Settings: A…](https://doi.org/10.1016/j.jaclp.2026.03.007) (2026)
- <sub>`psychi-126`, checked by an AI acting as a specialist</sub>

**Start clot prevention or tube feeding in a patient immobile and not eating with catatonia?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Assisted feeding and daily mobilizing / Add blood thinner injections / Tube feeding with refeeding tests and clot prevention
- *It depends on:* days immobile, fluid and food intake, weight loss, swallowing safety, bleeding risk, expected speed of response
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* APA: catatonia
- *Documents:* [Catatonia: American Psychiatric Association Resource Document](https://doi.org/10.1016/j.jaclp.2025.05.001) (2025)
- <sub>`psychi-127`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Childhood anxiety and school refusal</b> (4)</summary>

**Add a serotonin drug for selective mutism in a young child when therapy stalls?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue behavioral therapy with school coaching / Add a low-dose serotonin drug / Test speech and hearing first
- *It depends on:* age, months of behavioral therapy, speech, hearing or language problem, bilingual home, school function, family history of bipolar disorder
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AACAP: anxiety disorders in children and adolescents
- *Documents:* [Clinical Practice Guideline for the Assessment and Treatment of Children and Adolescents With…](https://doi.org/10.1016/j.jaac.2020.05.005) (2020)
- <sub>`psychi-128`, checked by an AI acting as a specialist</sub>

**Return a child with school refusal to class now, or build up in steps?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Prompt full return with school plan / Stepwise return with exposure therapy / Day treatment program / Home teaching for a short fixed time
- *It depends on:* days missed, bullying or learning problem, separation or social anxiety, depression or suicidal thoughts, medical cause of symptoms, parent and school support
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AACAP: anxiety disorders in children and adolescents
- <sub>`psychi-129`, checked by an AI acting as a specialist</sub>

**Treat a child's anxiety disorder with therapy, medicine or both?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Cognitive behavioral therapy / Serotonin antidepressant / Both together
- *It depends on:* age, severity, school refusal, past therapy, therapy access, depression or suicidal thoughts
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AACAP: anxiety disorders in children and adolescents
- *Documents:* [Clinical Practice Guideline for the Assessment and Treatment of Children and Adolescents With…](https://doi.org/10.1016/j.jaac.2020.05.005) (2020)
- <sub>`psychi-010`, checked by an AI acting as a specialist</sub>

**Which next step when a child stays anxious on a serotonin drug?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Raise the dose / Add exposure-based therapy / Switch to another serotonin drug / Switch to a serotonin-norepinephrine drug
- *It depends on:* weeks at full dose, exposure therapy received, restlessness or activation, family accommodation, autism or ADHD, suicidal thoughts
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AACAP: anxiety disorders in children and adolescents
- *Documents:* [Clinical Practice Guideline for the Assessment and Treatment of Children and Adolescents With…](https://doi.org/10.1016/j.jaac.2020.05.005) (2020)
- <sub>`psychi-130`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Clozapine</b> (13)</summary>

**Test for Duffy-null status when neutrophils are low before clozapine?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Repeat count and start if above the limit / Duffy-null test and lower limits / Hematology review before starting
- *It depends on:* repeat neutrophil counts, African or Middle Eastern ancestry, past infections, marrow-toxic drugs, other blood counts, urgency of treatment
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: clozapine label
- *Documents:* [CLOZAPINE tablet prescribing information](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=7c748f8a-73ce-4bd3-aa30-9c66657f06ec) (2025); [Absolute neutrophil count and adverse drug reaction monitoring during clozapine treatment:…](https://doi.org/10.1016/s2215-0366%2825%2900098-7) (2026)
- <sub>`psychi-131`, checked by an AI acting as a specialist</sub>

**Offer clozapine after one failed drug in first-episode psychosis when recovery looks unlikely?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Second antipsychotic with checked doses / Long-acting injection trial / Clozapine now under specialist care
- *It depends on:* proof that doses were taken, weeks at full dose, symptoms that remain, time ill before treatment, suicidal behavior or aggression, neutrophil count
- *AI:* ● recommends. Today: early research
- *Guidance to check:* APA: schizophrenia; FDA: clozapine label
- *Documents:* [Development and Validation of a Nonremission Risk Prediction Model in First-Episode Psychosis:…](https://doi.org/10.1093/schizbullopen/sgab041) (2021)
- <sub>`psychi-260`, draft</sub>

**Start clozapine after two antipsychotics have failed?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start clozapine / Try long-acting injection first to prove adherence / Olanzapine at full dose when clozapine is refused or blood tests are impossible
- *It depends on:* proof that doses were taken, trial length and dose, suicidal behavior or aggression, neutrophil count, seizure or heart disease, blood test access
- *AI:* ● recommends. Today: early research
- *Guidance to check:* APA: schizophrenia; FDA: clozapine label
- *Documents:* [Clinical Practice Guideline for the Management of First-Episode Psychosis and Schizophrenia:…](https://www.healthquality.va.gov/guidelines/MH/scz/VA-DoD-CPG-Schizophrenia-Provider-Summary-30_final.pdf) (2023); [Pharmacological and Somatic Treatments for First-Episode Psychosis and Schizophrenia: Synopsis…](https://mirecc.va.gov/visn22/Buchanan_et_al_2025_Pharmacological_and_Somatic_Treatments_for_First-Episode_Psychosis_and_Sz_Synopsis_of_VA_DoD_CPG.pdf) (2025); [CLOZAPINE tablet prescribing information](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=7c748f8a-73ce-4bd3-aa30-9c66657f06ec) (2025)
- <sub>`psychi-024`, checked by an AI acting as a specialist</sub>

**Try clozapine again after myocarditis or a severe neutrophil drop?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Do not restart; use other treatments / Slow retrial with cardiology or hematology and close tests / Electroconvulsive therapy plus another antipsychotic
- *It depends on:* severity of the first event, heart pumping on echocardiogram, weeks since recovery, other cause such as a virus or drug, benefit from clozapine, options left
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: clozapine label
- *Documents:* [CLOZAPINE tablet prescribing information](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=7c748f8a-73ce-4bd3-aa30-9c66657f06ec) (2025); [Multidisciplinary consensus on prevention, screening and monitoring of clozapine-associated…](https://doi.org/10.1192/bjp.2025.89) (2026)
- <sub>`psychi-132`, checked by an AI acting as a specialist</sub>

**Cut the clozapine dose during serious infection or with ciprofloxacin or fluvoxamine?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Lower dose and check level / Choose another antibiotic or antidepressant / Hold doses while drowsy or confused / Keep dose with daily review
- *It depends on:* drowsiness or drooling, C-reactive protein and fever, neutrophil count, usual clozapine level, length of the new drug, seizure history
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: clozapine label
- *Documents:* [CLOZAPINE tablet prescribing information](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=7c748f8a-73ce-4bd3-aa30-9c66657f06ec) (2025)
- <sub>`psychi-133`, checked by an AI acting as a specialist</sub>

**Dispense more clozapine when the blood count is overdue?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* supply a few days and get the count now / dispense the usual supply and book the test / hold and call the prescriber today
- *It depends on:* weeks overdue, past counts, months on treatment, fever or sore throat, days of supply left, relapse history
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: clozapine labeling
- *Documents:* [CLOZAPINE tablet prescribing information](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=7c748f8a-73ce-4bd3-aa30-9c66657f06ec) (2025)
- <sub>`psychi-297`, draft</sub>

**Add a beta blocker for a fast heart rate on clozapine?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Test for heart inflammation first / Slow the dose rise and recheck / Add a beta blocker
- *It depends on:* weeks since start, troponin and C-reactive protein, fever or chest symptoms, standing blood pressure, asthma, speed of dose rise
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: clozapine label
- *Documents:* [CLOZAPINE tablet prescribing information](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=7c748f8a-73ce-4bd3-aa30-9c66657f06ec) (2025)
- <sub>`psychi-134`, checked by an AI acting as a specialist</sub>

**Hold clozapine when the neutrophil count falls?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue with more frequent counts / Hold and repeat count / Stop and call hematology
- *It depends on:* neutrophil count, fever or infection, weeks since start, lifelong low baseline count, other marrow-toxic drugs, relapse risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: clozapine label
- *Documents:* [CLOZAPINE tablet prescribing information](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=7c748f8a-73ce-4bd3-aa30-9c66657f06ec) (2025); [Absolute neutrophil count and adverse drug reaction monitoring during clozapine treatment:…](https://doi.org/10.1016/s2215-0366%2825%2900098-7) (2026)
- <sub>`psychi-025`, checked by an AI acting as a specialist</sub>

**Send a patient on clozapine with constipation and belly pain to the emergency department?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Emergency department now / Same-day exam and abdominal X-ray with clozapine held / Same-day exam, then laxatives and next-day recheck
- *It depends on:* days since last stool, swelling or vomiting, fever, other anticholinergic drugs, past bowel blockage, fast pulse
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: clozapine label
- *Documents:* [CLOZAPINE tablet prescribing information](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=7c748f8a-73ce-4bd3-aa30-9c66657f06ec) (2025)
- <sub>`psychi-027`, checked by an AI acting as a specialist</sub>

**Space out neutrophil counts after two stable years on clozapine now the federal registry has ended?**

- *When:* Monitor · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Keep the monthly label schedule / Three-monthly counts by shared decision, outside the label / Return to closer counts after an infection or new drug
- *It depends on:* months without a low count, Duffy-null status, new marrow-toxic drugs, burden of tests and risk of stopping, access to urgent testing with fever, patient preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: clozapine label; FDA: clozapine safety program removal
- *Documents:* [FDA removes risk evaluation and mitigation strategy (REMS) program for the antipsychotic drug…](https://www.fda.gov/drugs/drug-safety-communications/fda-removes-risk-evaluation-and-mitigation-strategy-rems-program-antipsychotic-drug-clozapine) (2025); [CLOZAPINE tablet prescribing information](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=7c748f8a-73ce-4bd3-aa30-9c66657f06ec) (2025); [Absolute neutrophil count and adverse drug reaction monitoring during clozapine treatment:…](https://doi.org/10.1016/s2215-0366%2825%2900098-7) (2026)
- <sub>`psychi-135`, checked by an AI acting as a specialist</sub>

**Stop clozapine for possible heart inflammation in the first weeks of treatment?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop and admit / Hold and repeat blood tests same day / Continue at same dose with daily tests
- *It depends on:* fever, chest pain or breathlessness, heart rate, troponin trend, C-reactive protein, ECG or echo change
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: clozapine label
- *Documents:* [CLOZAPINE tablet prescribing information](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=7c748f8a-73ce-4bd3-aa30-9c66657f06ec) (2025); [Multidisciplinary consensus on prevention, screening and monitoring of clozapine-associated…](https://doi.org/10.1192/bjp.2025.89) (2026)
- <sub>`psychi-026`, checked by an AI acting as a specialist</sub>

**Stop clozapine, lower it or add a seizure drug after a first seizure?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Hold and find the cause / Restart at a lower dose with a seizure drug / Change to another antipsychotic
- *It depends on:* clozapine level and recent dose rise, interacting drug or smoking change, alcohol or sedative withdrawal, head injury or fever, past response, seizure type
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: clozapine label
- *Documents:* [CLOZAPINE tablet prescribing information](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=7c748f8a-73ce-4bd3-aa30-9c66657f06ec) (2025)
- <sub>`psychi-136`, checked by an AI acting as a specialist</sub>

**Which treatment to add when clozapine helps only partly?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Raise the level first / Add aripiprazole or another second-generation drug / Add electroconvulsive therapy / Add cognitive behavioral therapy
- *It depends on:* clozapine level and weeks at that level, missed doses, smoking change, symptom type, weight and QT risk, access to electroconvulsive therapy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* VA/DoD: first-episode psychosis and schizophrenia; APA: schizophrenia
- *Documents:* [Clinical Practice Guideline for the Management of First-Episode Psychosis and Schizophrenia:…](https://www.healthquality.va.gov/guidelines/MH/scz/VA-DoD-CPG-Schizophrenia-Provider-Summary-30_final.pdf) (2023); [Pharmacological and Somatic Treatments for First-Episode Psychosis and Schizophrenia: Synopsis…](https://mirecc.va.gov/visn22/Buchanan_et_al_2025_Pharmacological_and_Somatic_Treatments_for_First-Episode_Psychosis_and_Sz_Synopsis_of_VA_DoD_CPG.pdf) (2025)
- <sub>`psychi-137`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Controlled drug prescribing</b> (1)</summary>

**Prescribe a stimulant, benzodiazepine or buprenorphine by video without an in-person visit?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Prescribe by video under a telemedicine registration / Require an in-person exam first / Refer to a local prescriber
- *It depends on:* drug schedule, prescriber telemedicine registration, state law, prescription monitoring record, identity check, distance from in-person care
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* DEA: telemedicine prescribing of controlled substances
- *Documents:* [Telehealth Stimulant Prescribing Survives the DEA's Final Rule, With New Hoops for Psychiatry](https://www.psychiatrictimes.com/view/telehealth-stimulant-prescribing-survives-the-deas-final-rule-with-new-hoops-for-psychiatry) (2026)
- *Also faced in:* [Primary care and prevention](primary-care-and-prevention.md)
- <sub>`psychi-138`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Delusional disorder</b> (3)</summary>

**Order skin, blood and drug tests before treating a fixed belief of skin infestation?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Skin exam with specimen review only / Add blood and urine drug tests / Add brain imaging or dementia work-up
- *It depends on:* skin findings and specimens brought, stimulant or opioid use, travel or exposure, itch from liver, kidney or thyroid disease, memory decline, distress
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Consensus recommendations for the diagnosis and management of delusional infestation: A Delphi…](https://doi.org/10.1111/jdv.70502) (2026)
- <sub>`psychi-139`, checked by an AI acting as a specialist</sub>

**Admit a patient with delusional jealousy or stalking beliefs, or treat in the community?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Community treatment while living apart / Voluntary admission / Involuntary hold and warning to the named person
- *It depends on:* threats and past violence, access to the named person, weapons, alcohol or stimulant use, acting on the belief, acceptance of treatment
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`psychi-140`, checked by an AI acting as a specialist</sub>

**Offer an antipsychotic to a patient sure of infestation who wants only skin treatment?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Offer it for distress with honest consent / Regular visits and skin care first / Shared dermatology and psychiatry visit
- *It depends on:* trust in the clinician, distress and skin damage, harmful self-treatment, age and heart risk, dementia or drug cause, ability to consent
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Consensus recommendations for the diagnosis and management of delusional infestation: A Delphi…](https://doi.org/10.1111/jdv.70502) (2026)
- <sub>`psychi-141`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Depression</b> (25)</summary>

**Check an ECG before starting or raising citalopram or escitalopram?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Start without an ECG / ECG and electrolytes first / Choose sertraline or another lower-risk drug instead
- *It depends on:* age over 60, heart disease or past fainting, family sudden death, other rhythm-affecting drugs, low potassium or magnesium, liver disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: citalopram label; CANMAT: major depressive disorder
- *Documents:* [Canadian Network for Mood and Anxiety Treatments (CANMAT) 2023 Update on Clinical Guidelines…](https://doi.org/10.1177/07067437241245384) (2024); [FDA Drug Safety Communication: Revised recommendations for Celexa (citalopram hydrobromide)…](https://www.fda.gov/drugs/drugsafety/ucm297391.htm) (2012)
- <sub>`psychi-143`, checked by an AI acting as a specialist</sub>

**Look for thyroid, sleep apnea, alcohol or drug causes before treating new depression?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Treat now without tests / Treat now and add targeted blood or sleep tests / Remove the likely drug or alcohol cause and reassess first
- *It depends on:* snoring or daytime sleepiness, weight change or cold intolerance, alcohol and cannabis use, recent steroid or hormone drug, first episode late in life, new neurologic signs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CANMAT: major depressive disorder
- *Documents:* [Canadian Network for Mood and Anxiety Treatments (CANMAT) 2023 Update on Clinical Guidelines…](https://doi.org/10.1177/07067437241245384) (2024)
- <sub>`psychi-144`, checked by an AI acting as a specialist</sub>

**Order a drug-gene test before choosing or changing an antidepressant?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Choose the drug without a test / Order the test after unusual side effects or poor response / Use a result already on file
- *It depends on:* number of failed drugs, severe side effects at low doses, blocking drugs taken alongside, result already on file, cost to patient, urgency of treatment
- *AI:* ● recommends. Today: early research
- *Guidance to check:* VA/DoD: major depressive disorder; CANMAT: major depressive disorder
- *Documents:* [Canadian Network for Mood and Anxiety Treatments (CANMAT) 2023 Update on Clinical Guidelines…](https://doi.org/10.1177/07067437241245384) (2024); [The Management of Major Depressive Disorder: Synopsis of the 2022 U.S. Department of Veterans…](https://doi.org/10.7326/m22-1603) (2022)
- <sub>`psychi-145`, checked by an AI acting as a specialist</sub>

**Call depression treatment resistant after two failed drugs, or recheck the diagnosis first?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Recheck diagnosis and quality of past trials / Refer now for brain stimulation or esketamine / Shift the main goal to daily function and symptom control
- *It depends on:* doses and weeks actually taken, past mania or hypomania, alcohol or drug use, trauma or personality disorder, thyroid or sleep disease, psychotherapy tried
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CANMAT: major depressive disorder
- *Documents:* [Canadian Network for Mood and Anxiety Treatments (CANMAT) 2023 Update on Clinical Guidelines…](https://doi.org/10.1177/07067437241245384) (2024)
- <sub>`psychi-146`, checked by an AI acting as a specialist</sub>

**Treat new symptoms after stopping an antidepressant as withdrawal or as relapse?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Reassure and recheck within days / Restart and taper more slowly / Treat as relapse with full-dose treatment
- *It depends on:* days since last dose or cut, dizziness or electric-shock feelings, likeness to past depression, half-life of the drug, speed of taper, suicidal thoughts
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CANMAT: major depressive disorder
- *Documents:* [Canadian Network for Mood and Anxiety Treatments (CANMAT) 2023 Update on Clinical Guidelines…](https://doi.org/10.1177/07067437241245384) (2024)
- <sub>`psychi-147`, checked by an AI acting as a specialist</sub>

**Keep severe depression in clinic care, or step up to a day program or hospital?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Clinic with visits within days / Partial hospital or intensive outpatient program / Hospital admission
- *It depends on:* suicidal intent and plan, food and fluid intake, psychosis, ability to care for self or children, support at home, response to treatment so far
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* VA/DoD: major depressive disorder; VA/DoD: suicide risk assessment and management
- <sub>`psychi-148`, checked by an AI acting as a specialist</sub>

**Go straight to electroconvulsive therapy when depression is psychotic or the patient stops eating?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Electroconvulsive therapy now / Antidepressant plus antipsychotic with close review / Stabilize medically then reassess
- *It depends on:* food and fluid intake, psychosis, suicidal intent, past response, heart or brain disease, ability to consent
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* VA/DoD: major depressive disorder; CANMAT: major depressive disorder
- *Documents:* [Canadian Network for Mood and Anxiety Treatments (CANMAT) 2023 Update on Clinical Guidelines…](https://doi.org/10.1177/07067437241245384) (2024)
- <sub>`psychi-031`, checked by an AI acting as a specialist</sub>

**Offer magnetic stimulation, esketamine or electroconvulsive therapy after failed antidepressants?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Magnetic stimulation / Esketamine nasal spray / Intravenous ketamine / Electroconvulsive therapy
- *It depends on:* number of adequate trials, psychosis, suicidal thoughts, seizure history, blood pressure or aneurysm, access and travel
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* VA/DoD: major depressive disorder; FDA: esketamine label
- *Documents:* [Canadian Network for Mood and Anxiety Treatments (CANMAT) 2023 Update on Clinical Guidelines…](https://doi.org/10.1177/07067437241245384) (2024)
- <sub>`psychi-030`, checked by an AI acting as a specialist</sub>

**Start esketamine in a patient with high blood pressure, past psychosis or drug misuse?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start in a certified clinic with monitoring / Control blood pressure or substance use first / Choose magnetic stimulation or electroconvulsive therapy
- *It depends on:* blood pressure today, aneurysm or past brain bleed, psychosis, ketamine or other drug misuse, pregnancy, safe ride home
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: esketamine label
- *Documents:* [Ketamine/Esketamine in Clinical Practice: Areas of Consensus and Nonconsensus from an American…](https://doi.org/10.4088/jcp.26cs16585) (2026)
- <sub>`psychi-149`, checked by an AI acting as a specialist</sub>

**Start light therapy, medicine or talk therapy for winter depression?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Morning bright light / Cognitive behavioral therapy / Bupropion or another antidepressant / Light plus antidepressant
- *It depends on:* severity and suicidal thoughts, past mania, eye disease or light-sensitizing drugs, seizure history, response in past winters, time free each morning
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CANMAT: major depressive disorder; FDA: bupropion extended-release label
- *Documents:* [Canadian Network for Mood and Anxiety Treatments (CANMAT) 2023 Update on Clinical Guidelines…](https://doi.org/10.1177/07067437241245384) (2024)
- <sub>`psychi-150`, checked by an AI acting as a specialist</sub>

**Start psychotherapy, an antidepressant or both for new depression?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Psychotherapy alone / Antidepressant alone / Both together / Supervised exercise or guided self-help with early review
- *It depends on:* severity score, past episodes and response, suicidal thoughts, bipolar history, therapy access, patient preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* VA/DoD: major depressive disorder; CANMAT: major depressive disorder
- *Documents:* [Canadian Network for Mood and Anxiety Treatments (CANMAT) 2023 Update on Clinical Guidelines…](https://doi.org/10.1177/07067437241245384) (2024); [The Management of Major Depressive Disorder: Synopsis of the 2022 U.S. Department of Veterans…](https://doi.org/10.7326/m22-1603) (2022)
- <sub>`psychi-028`, checked by an AI acting as a specialist</sub>

**Which antidepressant should be tried first, given side effects and other illnesses?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Serotonin reuptake inhibitor / Bupropion / Mirtazapine / Serotonin-norepinephrine drug
- *It depends on:* past response, sleep and appetite, sexual side effects, bleeding or low sodium risk, heart rhythm risk, interacting drugs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CANMAT: major depressive disorder; VA/DoD: major depressive disorder
- *Documents:* [Canadian Network for Mood and Anxiety Treatments (CANMAT) 2023 Update on Clinical Guidelines…](https://doi.org/10.1177/07067437241245384) (2024)
- <sub>`psychi-029`, checked by an AI acting as a specialist</sub>

**Which drug should be added when an antidepressant has only partly helped?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Second-generation antipsychotic / Lithium / Bupropion or mirtazapine / Thyroid hormone
- *It depends on:* weight and diabetes, kidney and thyroid function, suicidal thoughts, seizure or eating disorder history, past movement side effects, leftover symptoms such as fatigue or poor sleep
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CANMAT: major depressive disorder; VA/DoD: major depressive disorder
- *Documents:* [Canadian Network for Mood and Anxiety Treatments (CANMAT) 2023 Update on Clinical Guidelines…](https://doi.org/10.1177/07067437241245384) (2024)
- <sub>`psychi-151`, checked by an AI acting as a specialist</sub>

**Refer for an implanted vagus nerve stimulator after many depression treatments fail?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Repeat or maintain magnetic or electroconvulsive treatment / Refer for a vagus nerve stimulator / Refer to a registered trial
- *It depends on:* number and quality of past trials, response to electroconvulsive therapy, years ill, suicidal thoughts, sleep apnea or heart rhythm problem, insurance or study cover
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CMS: vagus nerve stimulation for depression; CANMAT: major depressive disorder
- *Documents:* [Canadian Network for Mood and Anxiety Treatments (CANMAT) 2023 Update on Clinical Guidelines…](https://doi.org/10.1177/07067437241245384) (2024)
- <sub>`psychi-266`, draft</sub>

**Add an app program or home brain stimulation to usual depression care?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Usual medicine or therapy alone / Add a prescription app program / Add home electrical stimulation with remote checks
- *It depends on:* severity and suicidal thoughts, current antidepressant, skull or brain implant, past mania or seizure, able to use a phone daily, wish to avoid more drugs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: digital and home stimulation devices for depression; CANMAT: major depressive disorder
- <sub>`psychi-267`, draft</sub>

**Continue ketamine as home lozenges or by video, or only in a monitored clinic?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Monitored clinic doses only / Esketamine in a certified clinic / Stop ketamine and choose another treatment / Home doses with small supplies and regular review
- *It depends on:* response to supervised doses, blood pressure and heart disease, substance misuse, psychosis or dissociation, bladder symptoms, sober adult present at home
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: compounded ketamine safety warning; ASCP: ketamine and esketamine
- *Documents:* [Ketamine/Esketamine in Clinical Practice: Areas of Consensus and Nonconsensus from an American…](https://doi.org/10.4088/jcp.26cs16585) (2026)
- <sub>`psychi-152`, checked by an AI acting as a specialist</sub>

**Give magnetic stimulation as a standard course or several sessions a day over one week?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Standard daily course over weeks / Accelerated course over days / Delay until seizure or withdrawal risk is controlled
- *It depends on:* metal in or near the head, past seizure, alcohol or stimulant use, urgency and suicidal thoughts, travel and work limits, insurance cover
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CANMAT: major depressive disorder
- *Documents:* [Canadian Network for Mood and Anxiety Treatments (CANMAT) 2023 Update on Clinical Guidelines…](https://doi.org/10.1177/07067437241245384) (2024); [Assessment and Management of Concurrent Substance Use in Patients Receiving Repetitive…](https://doi.org/10.1176/appi.ajp.20240403) (2025)
- <sub>`psychi-153`, checked by an AI acting as a specialist</sub>

**Which drug-free gap is needed when switching to or from a monoamine oxidase inhibitor?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Standard drug-free gap at home / Longer gap after a long-acting drug such as fluoxetine / Drug-free gap in hospital when suicide risk is high / Choose a different treatment
- *It depends on:* half-life of the current drug, direction of the switch, other serotonin drugs or opioids taken, suicidal risk while untreated, high blood pressure, ability to follow the diet
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: tranylcypromine label; FDA: phenelzine label
- <sub>`psychi-154`, checked by an AI acting as a specialist</sub>

**Keep a serotonin antidepressant in a patient on a blood thinner or daily pain reliever?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue and add stomach protection / Stop the pain reliever that is not needed / Switch to bupropion or mirtazapine
- *It depends on:* past stomach or brain bleeding, type of blood thinner or pain reliever, age, kidney or liver disease, planned surgery, relapse risk if changed
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CANMAT: major depressive disorder; FDA: sertraline label
- *Documents:* [Canadian Network for Mood and Anxiety Treatments (CANMAT) 2023 Update on Clinical Guidelines…](https://doi.org/10.1177/07067437241245384) (2024)
- <sub>`psychi-155`, checked by an AI acting as a specialist</sub>

**Stop a serotonin antidepressant when blood sodium falls?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue and repeat sodium within days / Stop the other sodium-lowering drug first / Stop and switch to a lower-risk antidepressant / Send to emergency now
- *It depends on:* sodium level and speed of fall, confusion or seizure, falls, thiazide or other sodium-lowering drug, weeks since starting, past depression severity
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: sertraline label; CANMAT: major depressive disorder
- <sub>`psychi-156`, checked by an AI acting as a specialist</sub>

**Stop an antidepressant after recovery, or stay on it long term?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue / Taper slowly / Taper while adding relapse-prevention therapy
- *It depends on:* number of episodes, months well, leftover symptoms, past severity, trouble stopping before, patient preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* VA/DoD: major depressive disorder; CANMAT: major depressive disorder
- *Documents:* [Canadian Network for Mood and Anxiety Treatments (CANMAT) 2023 Update on Clinical Guidelines…](https://doi.org/10.1177/07067437241245384) (2024)
- <sub>`psychi-033`, checked by an AI acting as a specialist</sub>

**Switch, add a second treatment or wait when an antidepressant has only partly helped?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Raise dose and wait / Switch drug / Add second drug / Add psychotherapy
- *It depends on:* weeks at full dose, change in symptom score, adherence, side effects, missed bipolar disorder, substance use or thyroid disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* VA/DoD: major depressive disorder; CANMAT: major depressive disorder
- *Documents:* [Canadian Network for Mood and Anxiety Treatments (CANMAT) 2023 Update on Clinical Guidelines…](https://doi.org/10.1177/07067437241245384) (2024)
- <sub>`psychi-032`, checked by an AI acting as a specialist</sub>

**Which step for sexual side effects when the antidepressant is working?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Wait and review with the patient / Lower the dose / Switch to a drug with fewer sexual effects / Add bupropion or sildenafil
- *It depends on:* sexual function before treatment, how well depression is controlled, distress and relationship strain, seizure or eating disorder history, nitrate use or heart disease, other medical causes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CANMAT: major depressive disorder
- *Documents:* [Canadian Network for Mood and Anxiety Treatments (CANMAT) 2023 Update on Clinical Guidelines…](https://doi.org/10.1177/07067437241245384) (2024)
- <sub>`psychi-157`, checked by an AI acting as a specialist</sub>

**Which patients on a collaborative care list should the consulting psychiatrist review first this week?**

- *When:* Monitor · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* review this week / review at the next meeting / care manager contact only
- *It depends on:* depression score not falling, suicide item positive, weeks since last contact, drug side effects, pregnancy, care manager's concern
- *AI:* ● recommends. Today: early research
- *Guidance to check:* APA: collaborative care model
- <sub>`psychi-291`, draft</sub>

**Recheck within days or weeks after starting an antidepressant?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* call or visit within about a week / visit in two to four weeks / monthly check with symptom scores by app
- *It depends on:* age under 25, suicidal thoughts at the start, severity, past bipolar symptoms, other drugs, support at home
- *AI:* ● recommends. Today: early research
- *Guidance to check:* VA/DoD: major depression; FDA: antidepressant suicidality warning
- *Documents:* [The Management of Major Depressive Disorder: Synopsis of the 2022 U.S. Department of Veterans…](https://doi.org/10.7326/m22-1603) (2022)
- <sub>`psychi-292`, draft</sub>

</details>

<details>
<summary><b>Depression in young people</b> (6)</summary>

**Screen a child or teenager without symptoms for depression at a routine visit?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Screen now with a brief questionnaire / Ask only when concerns arise / Go straight to a full interview
- *It depends on:* age, family history, trauma or bullying, long-term illness, parent concern, access to follow-up care
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* USPSTF: depression and suicide risk screening in children and adolescents; AAP: adolescent depression in primary care
- *Documents:* [Screening for Depression and Suicide Risk in Children and Adolescents: US Preventive Services…](https://doi.org/10.1001/jama.2022.16946) (2022)
- <sub>`psychi-034`, checked by an AI acting as a specialist</sub>

**Offer magnetic stimulation to a teenager after two failed antidepressants?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Add magnetic stimulation / Switch to another drug with therapy / Refer for electroconvulsive therapy
- *It depends on:* age, seizure history or metal implant, adequacy of past trials and therapy, psychosis or refusal to eat, suicidal intent, school and travel
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: magnetic stimulation for adolescent depression; AACAP: major depressive disorder in children and adolescents
- <sub>`psychi-158`, checked by an AI acting as a specialist</sub>

**Start an antidepressant in a depressed teenager, or try psychotherapy first?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Psychotherapy first / Fluoxetine or escitalopram / Medicine plus psychotherapy
- *It depends on:* severity, suicidal thoughts, family history of bipolar disorder, past therapy, therapy access, teenager and parent views
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AACAP: major depressive disorder in children and adolescents; AAP: adolescent depression in primary care
- *Documents:* [Clinical Practice Guideline for the Assessment and Treatment of Children and Adolescents With…](https://doi.org/10.1016/j.jaac.2022.10.001) (2023)
- <sub>`psychi-035`, checked by an AI acting as a specialist</sub>

**Stop the antidepressant after a teenager has recovered from depression?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue for now / Slow taper in a calm period / Taper with booster therapy sessions
- *It depends on:* months well, number and severity of episodes, leftover symptoms, past suicide attempt, exams or school change ahead, family history
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AACAP: major depressive disorder in children and adolescents
- *Documents:* [Clinical Practice Guideline for the Assessment and Treatment of Children and Adolescents With…](https://doi.org/10.1016/j.jaac.2022.10.001) (2023)
- <sub>`psychi-159`, checked by an AI acting as a specialist</sub>

**Stop the antidepressant when a teenager becomes restless or agitated soon after starting?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop and see within days / Lower dose with close review / Same-day emergency assessment
- *It depends on:* new suicidal thoughts, signs of mania, days since dose change, restlessness type, other drugs, home supervision
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: antidepressant boxed warning on suicidal thoughts in young people; AACAP: major depressive disorder in children and adolescents
- *Documents:* [Clinical Practice Guideline for the Assessment and Treatment of Children and Adolescents With…](https://doi.org/10.1016/j.jaac.2022.10.001) (2023)
- <sub>`psychi-036`, checked by an AI acting as a specialist</sub>

**Which next step when the first antidepressant fails in a depressed teenager?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Switch to another serotonin drug plus therapy / Raise the dose and wait / Add therapy to the same drug / Recheck the diagnosis first
- *It depends on:* weeks at full dose, doses missed, suicidal thoughts, signs of bipolar disorder, bullying, abuse or substance use, therapy received
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AACAP: major depressive disorder in children and adolescents
- *Documents:* [Clinical Practice Guideline for the Assessment and Treatment of Children and Adolescents With…](https://doi.org/10.1016/j.jaac.2022.10.001) (2023)
- <sub>`psychi-160`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Dissociative disorders</b> (1)</summary>

**Treat voices and lost time as a dissociative disorder or as psychosis?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Structured dissociation interview and specialist assessment first, including whether both are present / Staged trauma therapy / Antipsychotic and psychosis program referral / EEG and medical tests first
- *It depends on:* gaps in memory, childhood trauma, organized thinking and insight, seizures or head injury, alcohol or drug blackouts, past response to antipsychotics
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ISSTD: dissociative identity disorder in adults
- <sub>`psychi-264`, draft</sub>

</details>

<details>
<summary><b>Driving with mental illness</b> (1)</summary>

**Stop driving for a time after a manic or psychotic episode?**

- *When:* Risk and prognosis · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Stop until stable at review / Drive with agreed limits / Stop and report where the law requires or allows
- *It depends on:* insight and judgment now, crashes or risky driving while unwell, sedating drugs, substance use, private or commercial license, state or provincial reporting law
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Canadian Medical Association: fitness to drive; Local policy
- <sub>`psychi-261`, draft</sub>

</details>

<details>
<summary><b>Eating disorders</b> (9)</summary>

**Admit a patient with anorexia to a medical ward?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Medical admission / Inpatient eating disorder unit or residential treatment / Partial hospital or intensive outpatient program / Family-based treatment at home
- *It depends on:* pulse and blood pressure lying and standing, percent of expected weight and speed of loss, ECG and temperature, potassium with phosphate and glucose, food refusal and refeeding risk, suicidal risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SAHM: medical management of restrictive eating disorders; APA: eating disorders
- *Documents:* [Medical Management of Restrictive Eating Disorders in Adolescents and Young Adults](https://doi.org/10.1016/j.jadohealth.2022.08.006) (2022); [The American Psychiatric Association Practice Guideline for the Treatment of Patients With…](https://doi.org/10.1176/appi.ajp.23180001) (2023)
- <sub>`psychi-037`, checked by an AI acting as a specialist</sub>

**Admit or treat at home a patient with diabetes who skips insulin to lose weight?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Emergency department for ketones or vomiting / Admit to supervise insulin and eating / Joint diabetes and eating disorder clinic with supervised insulin
- *It depends on:* ketones and glucose now, vomiting, past ketoacidosis, A1c trend, suicidal thoughts, person able to supervise insulin
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ADA: standards of care in diabetes; APA: eating disorders
- <sub>`psychi-161`, checked by an AI acting as a specialist</sub>

**Aim for full weight recovery or for quality of life in an adult ill with anorexia for many years?**

- *When:* Risk and prognosis · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* New recovery-focused treatment / Quality-of-life goals with medical safety limits / Second opinion with palliative and ethics input
- *It depends on:* full treatment ever received, medical danger now, treatable depression or trauma, capacity to refuse food, years ill and past gains, patient's own goals
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* APA: eating disorders; Local policy
- *Documents:* [Terminal anorexia nervosa cannot currently be identified.](https://doi.org/10.1002/eat.23957) (2023)
- <sub>`psychi-259`, draft</sub>

**Add fluoxetine to therapy for bulimia now, or wait to see the effect of therapy?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Therapy first with review in weeks / Therapy plus fluoxetine now / Fluoxetine with guided self-help while waiting
- *It depends on:* binges and purges per week, depression or suicidal thoughts, potassium and ECG, bipolar history, therapy access, response after first weeks
- *AI:* ● recommends. Today: early research
- *Guidance to check:* APA: eating disorders; FDA: fluoxetine label
- *Documents:* [The American Psychiatric Association Practice Guideline for the Treatment of Patients With…](https://doi.org/10.1176/appi.ajp.23180001) (2023)
- <sub>`psychi-162`, checked by an AI acting as a specialist</sub>

**Add olanzapine when anorexia is not improving with food and therapy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue nutrition and therapy alone / Add low-dose olanzapine / Move to a higher level of care
- *It depends on:* distress and rigid thoughts at meals, weight trend, ECG and electrolytes, blood sugar and lipids, age, patient agreement
- *AI:* ● recommends. Today: early research
- *Guidance to check:* APA: eating disorders
- <sub>`psychi-163`, checked by an AI acting as a specialist</sub>

**Give compulsory feeding to an adult with life-threatening anorexia who refuses treatment?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Keep negotiating voluntary care / Involuntary admission with tube feeding / Guardianship or court review / Comfort-focused care after ethics review
- *It depends on:* medical danger now, capacity to refuse food and treatment, years ill and past treatment, response to past compulsory care, patient goals and advance wishes, state or provincial law
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* APA: eating disorders; Local policy
- *Documents:* [The American Psychiatric Association Practice Guideline for the Treatment of Patients With…](https://doi.org/10.1176/appi.ajp.23180001) (2023)
- <sub>`psychi-164`, checked by an AI acting as a specialist</sub>

**Start family-based or individual therapy for a teenager or young adult with anorexia?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Family-based treatment / Individual eating disorder therapy / Day or residential program
- *It depends on:* age and living at home, caregiver able to lead meals, abuse or high conflict at home, medical stability, weight loss speed, past therapy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* APA: eating disorders; SAHM: medical management of restrictive eating disorders
- *Documents:* [The American Psychiatric Association Practice Guideline for the Treatment of Patients With…](https://doi.org/10.1176/appi.ajp.23180001) (2023); [Medical Management of Restrictive Eating Disorders in Adolescents and Young Adults](https://doi.org/10.1016/j.jadohealth.2022.08.006) (2022)
- <sub>`psychi-165`, checked by an AI acting as a specialist</sub>

**Treat bone loss and missed periods in anorexia with hormones or weight gain alone?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Weight gain with calcium and vitamin D / Add estrogen patch with cyclic progesterone / Refer to bone or hormone clinic
- *It depends on:* bone density score, months without periods, fractures, age and growth, clot risk, chance of weight recovery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Endocrine Society: functional hypothalamic amenorrhea
- <sub>`psychi-166`, checked by an AI acting as a specialist</sub>

**Step down watched meals and bathroom visits on an eating disorder unit?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* keep full supervision / supervise meals only / trial unsupervised meal with review
- *It depends on:* meals finished this week, purging or exercise found, weight trend, blood potassium and phosphate, patient's own readiness, discharge date
- *AI:* ● recommends. Today: early research
- *Guidance to check:* APA: eating disorders
- <sub>`psychi-311`, draft</sub>

</details>

<details>
<summary><b>Electroconvulsive therapy</b> (10)</summary>

**Go ahead or delay treatment after a recent heart attack, stroke or raised brain pressure?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Proceed with cardiac and anesthesia plan / Delay until stable / Get cardiology or neurosurgery review first / Use another treatment
- *It depends on:* weeks since the event, heart failure or unstable rhythm, brain mass or unrepaired aneurysm, pacemaker or defibrillator, refusal of food or suicidal risk, other treatments left
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* APA: electroconvulsive therapy practice
- <sub>`psychi-167`, checked by an AI acting as a specialist</sub>

**Seek court or substitute consent when a severely ill patient cannot consent to treatment?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Follow a valid advance directive / Ask the legal substitute or court / Treat another way until capacity returns
- *It depends on:* capacity today, danger of waiting, advance directive or past wishes, active objection, legal decision-maker, state or provincial law
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* Local policy
- <sub>`psychi-168`, checked by an AI acting as a specialist</sub>

**Hold lithium, an anticonvulsant or a benzodiazepine before the treatment sessions?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue with close watch / Skip the dose before each session / Taper before the course / Reverse the benzodiazepine at treatment
- *It depends on:* lithium level, epilepsy or mood use of the anticonvulsant, daily benzodiazepine dose, seizure quality so far, confusion after sessions, relapse risk if stopped
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* APA: electroconvulsive therapy practice
- *Documents:* [Lithium, Electroconvulsive Therapy and Cognition: A Systematic Review and Meta-Analysis](https://doi.org/10.1111/acps.70095) (2026)
- <sub>`psychi-169`, checked by an AI acting as a specialist</sub>

**Which drug should end a treatment seizure that does not stop?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Extra dose of the anesthetic drug / Benzodiazepine by vein / Intubate and treat as status epilepticus
- *It depends on:* seizure length on EEG, oxygen level and airway, anesthetic used, low sodium or theophylline use, past epilepsy, benzodiazepine or anticonvulsant stopped recently
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* APA: electroconvulsive therapy practice
- <sub>`psychi-170`, checked by an AI acting as a specialist</sub>

**Which electrode placement and pulse width should the course start with?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Right-sided ultrabrief pulse / Right-sided brief pulse / Both temples with brief pulse / Both sides of the forehead
- *It depends on:* urgency such as refusing food or catatonia, past response, age and baseline memory, job needs, heart risk, right- or left-handedness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CANMAT: major depressive disorder; APA: electroconvulsive therapy practice
- *Documents:* [Canadian Network for Mood and Anxiety Treatments (CANMAT) 2023 Update on Clinical Guidelines…](https://doi.org/10.1177/07067437241245384) (2024)
- <sub>`psychi-171`, checked by an AI acting as a specialist</sub>

**Go ahead with today's electroconvulsive treatment or put it off?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* go ahead / delay a few hours / cancel today and get medical review
- *It depends on:* last food or drink, blood pressure and oxygen today, new chest, head or nerve symptoms, confusion since last session, drugs taken this morning, consent still given
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* APA: electroconvulsive therapy
- <sub>`psychi-312`, draft</sub>

**Repeat the stimulus or accept a short or missed seizure during electroconvulsive therapy?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* accept it and adjust next time / repeat at a higher setting now / stop today and change the anesthetic or drugs
- *It depends on:* seizure length by EEG and movement, stimulus used, electrode contact quality, anesthetic dose, anticonvulsant or benzodiazepine use, heart response
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* APA: electroconvulsive therapy
- <sub>`psychi-313`, draft</sub>

**Change technique, space out or stop when memory loss or confusion grows mid-course?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Switch to right-sided or ultrabrief pulse / Space sessions out / Pause and look for drug or medical cause / Stop and continue on medicine
- *It depends on:* depression score now, objective memory test, electrode placement, sessions per week, lithium or sedative use, relapse danger
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CANMAT: major depressive disorder; APA: electroconvulsive therapy practice
- *Documents:* [Canadian Network for Mood and Anxiety Treatments (CANMAT) 2023 Update on Clinical Guidelines…](https://doi.org/10.1177/07067437241245384) (2024)
- <sub>`psychi-172`, checked by an AI acting as a specialist</sub>

**Which plan should prevent relapse after a successful course?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Lithium plus an antidepressant / Same drugs plus tapering sessions / Maintenance sessions long term with medicine
- *It depends on:* psychotic or severe depression, number of failed drugs, relapse after past courses, kidney function for lithium, memory effects, travel to sessions
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CANMAT: major depressive disorder
- *Documents:* [Canadian Network for Mood and Anxiety Treatments (CANMAT) 2023 Update on Clinical Guidelines…](https://doi.org/10.1177/07067437241245384) (2024); [A Global Delphi-Based Expert Consensus on Relapse Prevention Strategies Following Successful…](https://doi.org/10.1176/appi.ajp.20250641) (2026)
- <sub>`psychi-173`, checked by an AI acting as a specialist</sub>

**End the first course of electroconvulsive therapy now, or give more sessions?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* stop and start relapse prevention / give a few more sessions / change technique and continue
- *It depends on:* symptom score trend, sessions so far, plateau over the last few, memory or confusion, patient's wish, relapse plan ready
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* APA: electroconvulsive therapy
- <sub>`psychi-314`, draft</sub>

</details>

<details>
<summary><b>Emergency psychiatric assessment</b> (6)</summary>

**Assess suicide risk now in an intoxicated patient, or wait until clinically sober?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Safe observation and reassess when sober / First assessment now and repeat later / Medical work-up or withdrawal treatment first
- *It depends on:* alertness, speech and walking, blood alcohol trend, head injury or overdose, threats made, withdrawal risk, someone sober to give history
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACEP: adult psychiatric patient in the emergency department
- <sub>`psychi-174`, checked by an AI acting as a specialist</sub>

**Send a mobile crisis team, ambulance or police to a psychiatric crisis at home?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Phone support and next-day visit / Mobile crisis team / Ambulance / Police with crisis-trained officer
- *It depends on:* weapon or violence, overdose or injury, suicidal intent, calm by phone, past police contact, team response time
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SAMHSA: behavioral health crisis care
- *Documents:* [2025 National Guidelines for a Behavioral Health Coordinated System of Crisis Care](https://library.samhsa.gov/sites/default/files/national-guidelines-crisis-care-pep24-01-037.pdf) (2025)
- <sub>`psychi-175`, checked by an AI acting as a specialist</sub>

**Take a person in crisis to a crisis stabilization unit or an emergency department?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Crisis unit for a short stay / Emergency department / Stay home with mobile crisis follow-up
- *It depends on:* overdose or injury, abnormal vital signs or confusion, weapon or violence, alcohol or sedative withdrawal risk, suicidal intent, unit open and able to accept
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SAMHSA: behavioral health crisis care
- *Documents:* [2025 National Guidelines for a Behavioral Health Coordinated System of Crisis Care](https://library.samhsa.gov/sites/default/files/national-guidelines-crisis-care-pep24-01-037.pdf) (2025)
- <sub>`psychi-263`, draft</sub>

**Which patient waiting in the emergency department should the psychiatric team assess first?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* assess this patient next / keep the place in line with closer watching / ask the medical team to see first
- *It depends on:* suicidal intent or recent attempt, agitation or risk of leaving, medical stability, hours already waited, hold expiry time, age or vulnerability
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACEP: adult psychiatric emergencies
- <sub>`psychi-275`, draft</sub>

**Order blood tests or a head CT before psychiatric admission?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* History and exam only / Targeted tests / Full tests plus head CT
- *It depends on:* first episode, age, abnormal vital signs, confusion or head injury, new neurologic signs, known psychiatric history
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACEP: adult psychiatric patient in the emergency department
- *Documents:* [Clinical Policy: Critical Issues in the Diagnosis and Management of the Adult Psychiatric…](https://doi.org/10.1016/j.annemergmed.2017.01.036) (2017)
- <sub>`psychi-039`, checked by an AI acting as a specialist</sub>

**Start regular psychiatric treatment while a patient waits in the emergency department for a bed?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Restart usual medicines and review daily / Start new treatment with psychiatry input / Hold new drugs and reassess need for admission
- *It depends on:* expected wait, diagnosis certainty, usual medicines and missed doses, medical tests, consent status, change since arrival
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACEP: adult psychiatric emergencies; APA: boarding of psychiatric patients
- *Documents:* [Adult Psychiatric Emergencies policy statement](https://acep.org/patient-care/policy-statements/adult-psychiatric-emergencies) (2023); [Boarding of Mentally Ill Patients in Emergency Departments: American Psychiatric Association…](https://doi.org/10.1176/appi.focus.23022001) (2023)
- <sub>`psychi-176`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Family and information sharing</b> (1)</summary>

**Share news with a relative who phones about a psychiatric inpatient with no signed release?**

- *When:* Monitor · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* listen without confirming anything / ask the patient for consent first / share the minimum needed for safety
- *It depends on:* patient's stated wishes, capacity, serious and immediate safety risk, relative is legal decision maker, whether staff only listen or also disclose
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* HHS: HIPAA and mental health information
- <sub>`psychi-289`, draft</sub>

</details>

<details>
<summary><b>Forensic psychiatry</b> (1)</summary>

**Release a forensic hospital patient with past serious violence to the community under conditions?**

- *When:* Risk and prognosis · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Stay in hospital and treat / Move to a step-down unit / Conditional release with supervision
- *It depends on:* past violence and age at first offense, symptom control, insight and doses taken, substance use, housing and supervision, contact with victims
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* Local policy
- *Documents:* [Violence risk assessment instruments in forensic psychiatric populations: a systematic review…](https://doi.org/10.1016/S2215-0366%2823%2900256-0) (2023)
- <sub>`psychi-258`, draft</sub>

</details>

<details>
<summary><b>Gambling disorder</b> (2)</summary>

**Which treatment for an adult with gambling disorder?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Cognitive behavioral therapy with money controls / Therapy plus off-label naltrexone / Peer support group and brief counseling
- *It depends on:* severity and debts, suicidal thoughts, alcohol or drug use, mood disorder or ADHD, dopamine drugs taken, family involvement
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SAMHSA: gambling problems
- <sub>`psychi-065`, checked by an AI acting as a specialist</sub>

**Stop aripiprazole or a dopamine drug when new gambling or other urges appear?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Lower dose and review soon / Stop or taper and watch / Switch to another drug / Continue with money safeguards and close review
- *It depends on:* timing after start or dose rise, drug and dose, past gambling, psychiatric or Parkinson stability, money losses, alternative drugs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: aripiprazole label
- <sub>`psychi-066`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Intellectual disability</b> (1)</summary>

**Taper a long-term antipsychotic in an adult with intellectual disability and no psychosis?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Slow taper with behavior support / Treat pain or illness first then taper / Continue with set reviews
- *It depends on:* why it was started, behavior now, past taper results, weight and abnormal movements, pain or hidden illness, caregiver and behavior support
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Canadian consensus guidelines: primary care of adults with intellectual and developmental disabilities
- <sub>`psychi-270`, draft</sub>

</details>

<details>
<summary><b>Kratom, ketamine and club drugs</b> (4)</summary>

**Admit a daily gamma-hydroxybutyrate user who wants to stop?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Emergency admission now with high-dose sedative cover / Booked specialist inpatient withdrawal / ICU when delirium has begun
- *It depends on:* hours between doses, daily amount, time since last dose, past delirium or seizure, alcohol or sedative use, confusion or fast pulse
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`psychi-177`, checked by an AI acting as a specialist</sub>

**Refer a regular ketamine user with painful, frequent urination to urology now?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Addiction treatment to stop ketamine and early recheck / Kidney ultrasound plus urology referral / Same-day hospital care for kidney blockage
- *It depends on:* blood in urine, urine culture, kidney function, flank pain or swollen kidneys, bladder capacity, ability to stop ketamine
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`psychi-178`, checked by an AI acting as a specialist</sub>

**Start buprenorphine for dependence on kratom or concentrated 7-hydroxymitragynine products?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Buprenorphine / Self-directed taper of plain-leaf kratom with support / Short course of symptom drugs / Methadone clinic
- *It depends on:* product type and daily amount, withdrawal severity, past opioid use disorder, use for pain or mood, liver tests, failed attempts to stop
- *AI:* ● recommends. Today: early research
- *Guidance to check:* DEA: 7-hydroxymitragynine scheduling; ASAM: opioid use disorder
- *Documents:* [Schedules of Controlled Substances: Temporary Placement of 7-Hydroxymitragynine and…](https://www.federalregister.gov/documents/2026/10/14/2026-20943/schedules-of-controlled-substances-temporary-placement-of-7--hydroxymitragynine-and-mitragynine) (2026); [DEA puts kratom products on Schedule I](https://www.epocrates.com/online/article/dea-puts-kratom-products-on-schedule-i) (2026)
- <sub>`psychi-179`, checked by an AI acting as a specialist</sub>

**Support a patient who asks for psilocybin or ecstasy treatment outside an approved program?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Offer approved treatments not yet tried / Refer to a registered trial / Give safety advice without endorsing use
- *It depends on:* psychosis or bipolar history in patient or family, heart disease, lithium or serotonin drugs taken, treatments already tried, suicidal thoughts, state law
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* FDA: psychedelic drug development
- *Documents:* [FDA will decide next year whether to approve the first psychedelic medicine for depression](https://pbs.org/newshour/health/fda-will-decide-next-year-whether-to-approve-the-first-psychedelic-medicine-for-depression) (2026)
- <sub>`psychi-180`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Leave from the psychiatric unit</b> (2)</summary>

**Let a psychiatric inpatient leave the unit today for the grounds or home?**

- *When:* Monitor · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* unescorted leave / leave with staff or family / no leave today and review tomorrow
- *It depends on:* legal status, suicidal or violent thoughts today, how past leave went, who goes along, drug or alcohol risk, medicine taken reliably
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`psychi-281`, draft</sub>

**Which step first when a psychiatric inpatient does not return from leave on time?**

- *When:* Monitor · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* phone the patient and family / search nearby with security / ask police for a welfare check or return
- *It depends on:* hold or voluntary status, suicide or violence risk at last check, minutes overdue, phone contact made, medicine or health needs, possible victim
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* Local policy
- <sub>`psychi-282`, draft</sub>

</details>

<details>
<summary><b>Level of addiction care</b> (1)</summary>

**Which setting should addiction treatment start in: clinic, day program, residential or hospital?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* clinic visits / intensive outpatient or day program / residential program / medically managed hospital care
- *It depends on:* withdrawal risk, medical illness, mental health and suicide risk, readiness, relapse risk, home safety and support
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ASAM: levels of care criteria
- <sub>`psychi-310`, draft</sub>

</details>

<details>
<summary><b>Medical illness on psychiatric units</b> (1)</summary>

**Call the medical emergency team for a psychiatric inpatient who is hard to wake?**

- *When:* Monitor · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* call the emergency team now / get urgent on-call medical review at the bedside / stay with the patient and repeat checks within minutes
- *It depends on:* breathing rate and oxygen, sedatives in the past day, possible hidden drugs, blood sugar, usual sleep pattern, fever or stiffness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Joint Commission: recognizing and responding to clinical deterioration
- <sub>`psychi-286`, draft</sub>

</details>

<details>
<summary><b>Mental illness around birth</b> (9)</summary>

**Start preventive medicine at birth after a past postpartum psychosis?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Lithium or antipsychotic right after birth / Continue medicine through pregnancy and birth / No medicine with sleep protection and daily checks
- *It depends on:* bipolar disorder between births, past response, medicine taken in pregnancy, breastfeeding plans, night help for sleep, distance from care
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CANMAT: perinatal mental health; ACOG: mental health conditions in pregnancy and postpartum
- *Documents:* [Canadian Network for Mood and Anxiety Treatments 2024 Clinical Practice Guideline for the…](https://doi.org/10.1177/07067437241303031) (2025); [Treatment and Management of Mental Health Conditions During Pregnancy and Postpartum: ACOG…](https://doi.org/10.1097/aog.0000000000005202) (2023)
- <sub>`psychi-181`, checked by an AI acting as a specialist</sub>

**Admit a new mother with sudden confusion, elation or strange beliefs?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Emergency psychiatric admission / Emergency medical work-up first / Mother and baby unit where available
- *It depends on:* days since birth, thoughts of harming self or baby, bipolar history, fever or high blood pressure, sleep loss, support at home
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: mental health conditions in pregnancy and postpartum
- *Documents:* [Canadian Network for Mood and Anxiety Treatments 2024 Clinical Practice Guideline for the…](https://doi.org/10.1177/07067437241303031) (2025); [Screening and Diagnosis of Mental Health Conditions During Pregnancy and Postpartum: ACOG…](https://doi.org/10.1097/aog.0000000000005200) (2023); [Treatment and Management of Mental Health Conditions During Pregnancy and Postpartum: ACOG…](https://doi.org/10.1097/aog.0000000000005202) (2023)
- *Also faced in:* [Obstetrics and gynecology](obstetrics-and-gynecology.md)
- <sub>`psychi-040`, checked by an AI acting as a specialist</sub>

**Which action today for a high postpartum depression score or a yes to self-harm?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Same-day suicide and infant safety assessment / Start treatment and review within a week / Support and rescore within two weeks
- *It depends on:* total score, self-harm answer, days since birth, past mania or psychosis, thoughts about the baby, support at home
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACOG: mental health conditions in pregnancy and postpartum; CANMAT: perinatal mental health
- *Documents:* [Canadian Network for Mood and Anxiety Treatments 2024 Clinical Practice Guideline for the…](https://doi.org/10.1177/07067437241303031) (2025); [Screening and Diagnosis of Mental Health Conditions During Pregnancy and Postpartum: ACOG…](https://doi.org/10.1097/aog.0000000000005200) (2023)
- <sub>`psychi-182`, checked by an AI acting as a specialist</sub>

**Are thoughts of harming the baby obsessive fears or a sign of psychosis?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Treat obsessive fears and keep mother and baby together / Emergency assessment with baby supervised / See within days with family watching
- *It depends on:* distress at the thought or belief in it, avoidance and checking, voices or strange beliefs, sleep loss with high energy, past bipolar disorder, any plan or act
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: mental health conditions in pregnancy and postpartum; CANMAT: perinatal mental health
- *Documents:* [Canadian Network for Mood and Anxiety Treatments 2024 Clinical Practice Guideline for the…](https://doi.org/10.1177/07067437241303031) (2025); [Screening and Diagnosis of Mental Health Conditions During Pregnancy and Postpartum: ACOG…](https://doi.org/10.1097/aog.0000000000005200) (2023)
- <sub>`psychi-183`, checked by an AI acting as a specialist</sub>

**Breastfeed or use formula when the mother needs lithium, clozapine or lamotrigine?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Breastfeed with infant checks / Mix breast and formula / Use formula / Change drug only when safe for the mother
- *It depends on:* drug and dose, baby born early or unwell, kidney and hydration of the baby, access to infant blood tests, mother's sleep and relapse risk, mother's wishes
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ACOG: mental health conditions in pregnancy and postpartum; CANMAT: perinatal mental health
- *Documents:* [Canadian Network for Mood and Anxiety Treatments 2024 Clinical Practice Guideline for the…](https://doi.org/10.1177/07067437241303031) (2025); [Treatment and Management of Mental Health Conditions During Pregnancy and Postpartum: ACOG…](https://doi.org/10.1097/aog.0000000000005202) (2023)
- <sub>`psychi-184`, checked by an AI acting as a specialist</sub>

**Continue, change or stop an antidepressant during pregnancy?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue same drug / Switch before or early in pregnancy / Taper with therapy and close review
- *It depends on:* past severity and relapse, weeks pregnant, current drug, past response, suicidal thoughts, patient values
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: mental health conditions in pregnancy and postpartum
- *Documents:* [Canadian Network for Mood and Anxiety Treatments 2024 Clinical Practice Guideline for the…](https://doi.org/10.1177/07067437241303031) (2025); [Treatment and Management of Mental Health Conditions During Pregnancy and Postpartum: ACOG…](https://doi.org/10.1097/aog.0000000000005202) (2023)
- <sub>`psychi-041`, checked by an AI acting as a specialist</sub>

**Continue, change or stop lithium when planning or starting a pregnancy?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue at the lowest working level with frequent tests / Switch to an antipsychotic / Taper before conception with a relapse plan
- *It depends on:* past severity and relapse off lithium, weeks pregnant, lithium level and dose, kidney and thyroid function, response to other drugs, patient values
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* VA/DoD: bipolar disorder; CANMAT: perinatal mental health
- *Documents:* [Canadian Network for Mood and Anxiety Treatments 2024 Clinical Practice Guideline for the…](https://doi.org/10.1177/07067437241303031) (2025); [VA/DoD Clinical Practice Guideline for the Management of Bipolar Disorder: Quick Reference…](https://www.healthquality.va.gov/guidelines/MH/bd/VA-DoD-CPG-BD-Quick-Reference-GuideFinal508.pdf) (2023); [Treatment and Management of Mental Health Conditions During Pregnancy and Postpartum: ACOG…](https://doi.org/10.1097/aog.0000000000005202) (2023)
- <sub>`psychi-185`, checked by an AI acting as a specialist</sub>

**Hold or continue lithium during labor and in the first days after birth?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Hold briefly around birth then restart / Continue without a gap / Return to the pre-pregnancy dose with an early level
- *It depends on:* lithium level, risk of postpartum mania or psychosis, planned cesarean or labor, kidney function and fluid loss, preeclampsia, dose raised in pregnancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CANMAT: perinatal mental health
- *Documents:* [Canadian Network for Mood and Anxiety Treatments 2024 Clinical Practice Guideline for the…](https://doi.org/10.1177/07067437241303031) (2025)
- <sub>`psychi-186`, checked by an AI acting as a specialist</sub>

**Keep mother and baby together while severe postpartum illness is treated?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Joint admission to a mother-baby unit / Mother admitted with supervised visits / Home with constant adult supervision / Child protection referral
- *It depends on:* delusions about the baby, intent or past harm, another safe adult at home, mother-baby unit nearby, breastfeeding, mother's wishes and legal status
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* CANMAT: perinatal mental health
- *Documents:* [Canadian Network for Mood and Anxiety Treatments 2024 Clinical Practice Guideline for the…](https://doi.org/10.1177/07067437241303031) (2025)
- <sub>`psychi-187`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Obsessive-compulsive disorder</b> (5)</summary>

**Test for infection or brain inflammation when obsessions start overnight in a child?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Strep test and standard behavioral care / Add blood tests, MRI or EEG / Admit for suspected encephalitis
- *It depends on:* recent sore throat or rash, seizures or confusion, abnormal movements, food refusal and weight loss, new bed-wetting or regression, family rheumatic fever
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: pediatric acute-onset neuropsychiatric syndrome
- *Documents:* [Pediatric Acute-Onset Neuropsychiatric Syndrome (PANS): Clinical Report](https://doi.org/10.1542/peds.2024-070334) (2025)
- <sub>`psychi-188`, checked by an AI acting as a specialist</sub>

**Treat fixed strange fears as obsessive-compulsive disorder or as psychosis?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Exposure therapy plus serotonin antidepressant / Antipsychotic and early psychosis referral / Second opinion before any drug
- *It depends on:* insight into the fear, rituals done to reduce it, voices or disorganized speech, onset age and speed, autism, drug use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CANMAT: obsessive-compulsive disorder
- <sub>`psychi-189`, checked by an AI acting as a specialist</sub>

**Start exposure therapy, a serotonin antidepressant or both for new obsessive-compulsive disorder?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Exposure and response prevention therapy / Serotonin antidepressant / Both together
- *It depends on:* severity and hours lost, age, depression, trained therapist nearby or online, bipolar history or tics, pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CANMAT: obsessive-compulsive disorder
- *Documents:* [Canadian Network for Mood and Anxiety Treatments (CANMAT) and International College of…](https://doi.org/10.1016/j.jpsychires.2025.12.039) (2026)
- <sub>`psychi-190`, checked by an AI acting as a specialist</sub>

**Which next step when obsessive-compulsive symptoms persist on a serotonin antidepressant?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Raise dose and wait / Add exposure and response prevention therapy / Switch to another serotonin drug or clomipramine / Add low-dose antipsychotic
- *It depends on:* dose and weeks taken, change in symptom score, exposure therapy so far, tics, side effects, hours lost each day
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CANMAT: obsessive-compulsive disorder
- *Documents:* [Canadian Network for Mood and Anxiety Treatments (CANMAT) and International College of…](https://doi.org/10.1016/j.jpsychires.2025.12.039) (2026)
- <sub>`psychi-043`, checked by an AI acting as a specialist</sub>

**Which step when obsessions stay severe after several drugs and weekly therapy?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Clomipramine with heart checks / Residential exposure program / Magnetic stimulation / Refer for deep brain stimulation or focused lesion surgery
- *It depends on:* adequacy of each trial, past clomipramine use and ECG, quality of exposure therapy, suicidal risk, years of disability, tics or psychosis
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CANMAT: obsessive-compulsive disorder; ISRS: capsulotomy for obsessive-compulsive disorder
- *Documents:* [Canadian Network for Mood and Anxiety Treatments (CANMAT) and International College of…](https://doi.org/10.1016/j.jpsychires.2025.12.039) (2026); [Stereotactic Radiosurgery Capsulotomy for Intractable Severe Obsessive-Compulsive Disorder: A…](https://doi.org/10.1227/neu.0000000000003842) (2026)
- <sub>`psychi-191`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Opioid use disorder</b> (22)</summary>

**Diagnose opioid use disorder, or only physical dependence, in a patient on long-term prescribed opioids?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Keep the pain plan with regular review / Diagnose use disorder and start treatment / Switch to buprenorphine for pain and reassess
- *It depends on:* craving or loss of control, use despite harm, doses taken as prescribed, early refills or other prescribers, uncontrolled pain, other substances used
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: opioids for pain; ASAM: opioid use disorder
- *Documents:* [CDC Clinical Practice Guideline for Prescribing Opioids for Pain - United States, 2022](https://doi.org/10.15585/mmwr.rr7103a1) (2022)
- <sub>`psychi-192`, checked by an AI acting as a specialist</sub>

**Choose buprenorphine or methadone for a pregnant patient using fentanyl?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Buprenorphine / Methadone / Raise the dose of the medicine she already takes
- *It depends on:* weeks pregnant, withdrawal severity, past treatment response, access to a daily clinic, other sedative use, heart rhythm risk, patient preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: opioid use and opioid use disorder in pregnancy; ASAM: opioid use disorder
- *Documents:* [The ASAM National Practice Guideline for the Treatment of Opioid Use Disorder: 2020 Focused…](https://doi.org/10.1097/adm.0000000000000633) (2020)
- <sub>`psychi-067`, checked by an AI acting as a specialist</sub>

**Start methadone or buprenorphine for a hospital patient with untreated opioid use disorder?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Buprenorphine with a standard or low-dose start / Methadone with a clinic handover / Symptom drugs only when opioid treatment is declined
- *It depends on:* withdrawal score, fentanyl use and last use, pain and planned surgery, QT interval and sedatives, wish for treatment after discharge, clinic or prescriber available at discharge
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASAM: opioid use disorder; SAMHSA: medications for opioid use disorder
- *Documents:* [The ASAM National Practice Guideline for the Treatment of Opioid Use Disorder: 2020 Focused…](https://doi.org/10.1097/adm.0000000000000633) (2020)
- *Also faced in:* [Medication safety and care transitions](medication-safety-and-care-transitions.md)
- <sub>`psychi-193`, checked by an AI acting as a specialist</sub>

**Which medicine should be started for opioid use disorder?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Buprenorphine by mouth or injection / Methadone / Extended-release naltrexone after full withdrawal / Slow-release oral morphine in Canada
- *It depends on:* fentanyl use, past treatment response, pregnancy, access to daily clinic, heart rhythm risk, alcohol or sedative use, patient preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASAM: opioid use disorder; CRISM: opioid use disorder
- *Documents:* [Management of opioid use disorder: 2024 update to the national clinical practice guideline](https://doi.org/10.1503/cmaj.241173) (2024); [The ASAM National Practice Guideline for the Treatment of Opioid Use Disorder: 2020 Focused…](https://doi.org/10.1097/adm.0000000000000633) (2020)
- <sub>`psychi-044`, checked by an AI acting as a specialist</sub>

**Which opioid treatment should start before release from jail or prison?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Daily buprenorphine with a booked visit / Buprenorphine injection before release / Methadone with a clinic handover / Naltrexone injection
- *It depends on:* release date, days since last opioid, treatment before custody, first clinic visit booked, insurance on release, patient preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASAM: opioid use disorder; SAMHSA: medications for opioid use disorder in the criminal justice system
- *Documents:* [The ASAM National Practice Guideline for the Treatment of Opioid Use Disorder: 2020 Focused…](https://doi.org/10.1097/adm.0000000000000633) (2020)
- <sub>`psychi-194`, checked by an AI acting as a specialist</sub>

**Offer supervised injectable opioid treatment after methadone and buprenorphine have failed?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Improve the methadone or buprenorphine dose / Slow-release oral morphine where approved / Supervised injectable hydromorphone or diacetylmorphine where legal
- *It depends on:* doses and length of past treatment, fentanyl injecting now, overdoses, sedatives or breathing disease, daily clinic access, law in the state or province
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CRISM: injectable opioid treatment
- <sub>`psychi-269`, draft</sub>

**Allow take-home methadone doses in the first weeks of treatment?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Daily observed doses / Up to a week at home with early review / Longer supply with set call-backs
- *It depends on:* days in treatment, sedation or heavy drinking, missed visits, locked storage and children at home, diversion risk, work or travel distance
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SAMHSA: opioid treatment program rule
- *Documents:* [42 CFR Part 8 Final Rule - Frequently Asked Questions](https://www.samhsa.gov/substance-use/treatment/opioid-treatment-program/42-cfr-part-8/faqs) (2024)
- <sub>`psychi-195`, checked by an AI acting as a specialist</sub>

**Give more buprenorphine when withdrawal suddenly worsens after the first dose?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* More buprenorphine plus symptom drugs / Symptom drugs alone and retry later / Send to hospital for fluids and monitored treatment
- *It depends on:* jump in withdrawal score, minutes since the dose, last fentanyl or methadone use, vomiting and dehydration, confusion or unstable vital signs, sedatives or alcohol taken
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASAM: buprenorphine and high-potency synthetic opioids
- *Documents:* [ASAM Clinical Considerations: Buprenorphine Treatment of Opioid Use Disorder for Individuals…](https://doi.org/10.1097/adm.0000000000001202) (2023)
- <sub>`psychi-196`, checked by an AI acting as a specialist</sub>

**Give the first buprenorphine dose now, or wait for more withdrawal?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Start now at usual dose / Wait and rescore / Low-dose start with overlap / High-dose start in emergency department
- *It depends on:* withdrawal score, hours since last use, fentanyl or methadone use, past worsened withdrawal, pregnancy, setting
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ASAM: opioid use disorder
- *Documents:* [ASAM Clinical Considerations: Buprenorphine Treatment of Opioid Use Disorder for Individuals…](https://doi.org/10.1097/adm.0000000000001202) (2023)
- <sub>`psychi-045`, checked by an AI acting as a specialist</sub>

**Move a patient from daily buprenorphine to a weekly or monthly injection?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stay on daily film or tablets / Weekly injection / Monthly injection
- *It depends on:* stability on the current dose, missed or lost doses, liver disease, pregnancy or plans for it, clinic access, patient preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: buprenorphine extended-release injection labels; ASAM: opioid use disorder
- <sub>`psychi-197`, checked by an AI acting as a specialist</sub>

**Restart methadone at the old dose after several missed days?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Resume the full dose / Restart lower and rebuild with daily checks / Hold until assessed for sedation
- *It depends on:* days missed, previous dose and time on it, opioid use while away, sedation now, alcohol or sedative use, QT interval or new interacting drugs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SAMHSA: opioid treatment programs; FDA: methadone label
- <sub>`psychi-198`, checked by an AI acting as a specialist</sub>

**Split or raise the methadone dose when withdrawal returns late in pregnancy?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Raise the once-daily dose / Split the same dose / Raise and split the dose
- *It depends on:* weeks pregnant, hour of the day withdrawal returns, sedation after the dose, current dose, other opioid use, clinic rules on take-home doses
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: opioid use and opioid use disorder in pregnancy; ASAM: opioid use disorder
- *Documents:* [The ASAM National Practice Guideline for the Treatment of Opioid Use Disorder: 2020 Focused…](https://doi.org/10.1097/adm.0000000000000633) (2020)
- <sub>`psychi-199`, checked by an AI acting as a specialist</sub>

**Switch from methadone to buprenorphine by low-dose overlap, or taper methadone first?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Low-dose buprenorphine overlap / Taper methadone then start after a gap / Stay on methadone
- *It depends on:* reason for switching, current methadone dose, QT interval, past worsened withdrawal, pregnancy, daily support or inpatient bed
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASAM: opioid use disorder; SAMHSA: medications for opioid use disorder
- *Documents:* [The ASAM National Practice Guideline for the Treatment of Opioid Use Disorder: 2020 Focused…](https://doi.org/10.1097/adm.0000000000000633) (2020)
- <sub>`psychi-200`, checked by an AI acting as a specialist</sub>

**Give today's methadone dose to a patient who arrives drowsy or smelling of alcohol?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* give the full dose / hold the dose, watch and reassess later today / call the clinic doctor for a reduced dose / send to emergency
- *It depends on:* wakefulness and breathing, breath alcohol level, days on current dose, recent missed days, other sedatives, way home
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASAM: opioid use disorder; SAMHSA: opioid treatment programs
- <sub>`psychi-302`, draft</sub>

**Arrange guest dosing or take-home doses when a methadone patient must travel?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* take-home bottles / guest dosing at another clinic / mix of both
- *It depends on:* days away, time in treatment and stability, safe storage, clinic near the destination, children in the home, state rules
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SAMHSA: opioid treatment programs
- <sub>`psychi-303`, draft</sub>

**Give a short buprenorphine bridge supply when it was lost or finished early?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* bridge supply to the next visit / same-day visit and dose review / daily observed supply / switch to an injection
- *It depends on:* days without medicine, overdose risk, craving or extra use, pattern of early refills, prescription database, next visit date
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASAM: opioid use disorder
- <sub>`psychi-305`, draft</sub>

**Lower methadone or switch to buprenorphine when the QT interval lengthens?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Correct salts and stop other QT drugs then repeat ECG / Lower the methadone dose / Switch to buprenorphine / Admit for heart monitoring
- *It depends on:* QT length and trend, fainting, potassium and magnesium, other QT-lengthening drugs, methadone dose, relapse and overdose risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: methadone label; ASAM: opioid use disorder
- *Documents:* [The ASAM National Practice Guideline for the Treatment of Opioid Use Disorder: 2020 Focused…](https://doi.org/10.1097/adm.0000000000000633) (2020)
- <sub>`psychi-201`, checked by an AI acting as a specialist</sub>

**Raise the buprenorphine dose when craving or fentanyl use continues?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Raise the daily dose / Split the dose through the day / Move to a monthly injection / Switch to methadone
- *It depends on:* time of day craving returns, missed or wrongly taken doses, fentanyl use and test results, sedatives or alcohol, liver disease, overdose since starting
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASAM: buprenorphine and high-potency synthetic opioids
- *Documents:* [ASAM Clinical Considerations: Buprenorphine Treatment of Opioid Use Disorder for Individuals…](https://doi.org/10.1097/adm.0000000000001202) (2023)
- <sub>`psychi-202`, checked by an AI acting as a specialist</sub>

**Taper off buprenorphine or methadone when a stable patient asks to stop?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stay on treatment and solve the problem behind the request / Slow taper with a plan to restart / Move to an injection first
- *It depends on:* years stable, reason for stopping, past relapse or overdose, recent stress, pregnancy, housing and support
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CRISM: opioid use disorder; ASAM: opioid use disorder
- *Documents:* [Management of opioid use disorder: 2024 update to the national clinical practice guideline](https://doi.org/10.1503/cmaj.241173) (2024)
- <sub>`psychi-203`, checked by an AI acting as a specialist</sub>

**Which step when a methadone take-home bottle check comes up short?**

- *When:* Monitor · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Review safety and keep take-homes / Fewer take-homes with more support / Observed dosing for now with a review date / Urgent check if sedated or overdose is suspected, with naloxone supplied
- *It depends on:* explanation given, signs of sedation or withdrawal, doses missing, home theft or pressure, past checks, overdose risk if the plan changes, cravings at the present dose
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SAMHSA: opioid treatment programs
- <sub>`psychi-304`, draft</sub>

**Send a confirmatory lab test before acting on a surprising urine drug screen?**

- *When:* Monitor · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* accept the patient's account and go on / send confirmation first / repeat a collection and talk it over
- *It depends on:* patient's explanation, known cross-reacting drugs, prescribed drug missing from the result, consequences such as custody or lost doses, test panel limits
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASAM: appropriate use of drug testing
- <sub>`psychi-306`, draft</sub>

**Discharge after opioid withdrawal care without starting a long-term medicine?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Start buprenorphine or methadone before leaving / Naltrexone injection after full withdrawal / Leave with naloxone and fast return when medicine is declined
- *It depends on:* days since last opioid, past overdose, fentanyl use, reason for declining medicine, clinic visit booked, housing and support
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASAM: opioid use disorder; CRISM: opioid use disorder
- *Documents:* [The ASAM National Practice Guideline for the Treatment of Opioid Use Disorder: 2020 Focused…](https://doi.org/10.1097/adm.0000000000000633) (2020)
- <sub>`psychi-272`, draft</sub>

</details>

<details>
<summary><b>Post-traumatic stress</b> (5)</summary>

**Treat or watch in the first month after a trauma?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Practical support with a set recheck / Brief trauma-focused therapy now / Urgent psychiatric care
- *It depends on:* days since the event, acute stress symptom severity, ongoing danger, suicidal thoughts, sleep loss or alcohol use, past trauma or mental illness
- *AI:* ● recommends. Today: early research
- *Guidance to check:* VA/DoD: post-traumatic stress disorder and acute stress disorder
- *Documents:* [The Management of Posttraumatic Stress Disorder and Acute Stress Disorder: Synopsis of the…](https://doi.org/10.7326/m23-2757) (2024)
- <sub>`psychi-204`, checked by an AI acting as a specialist</sub>

**Offer trauma-focused therapy or a medicine for post-traumatic stress disorder?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Trauma-focused therapy / Sertraline, paroxetine or venlafaxine / Therapy plus medicine
- *It depends on:* patient preference, therapy access, suicidal risk, substance use, sleep and nightmares, past treatment
- *AI:* ● recommends. Today: early research
- *Guidance to check:* VA/DoD: post-traumatic stress disorder and acute stress disorder
- *Documents:* [The Management of Posttraumatic Stress Disorder and Acute Stress Disorder: Synopsis of the…](https://doi.org/10.7326/m23-2757) (2024)
- <sub>`psychi-047`, checked by an AI acting as a specialist</sub>

**Start trauma therapy now despite active substance use, psychosis or dissociation?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start with added support / Treat both conditions together / Stabilize danger first with a set start date
- *It depends on:* suicidal behavior, intoxication or withdrawal, psychosis control, severity of dissociation, safe housing, patient preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* VA/DoD: post-traumatic stress disorder and acute stress disorder
- *Documents:* [The Management of Posttraumatic Stress Disorder and Acute Stress Disorder: Synopsis of the…](https://doi.org/10.7326/m23-2757) (2024)
- <sub>`psychi-205`, checked by an AI acting as a specialist</sub>

**Which treatment for nightmares that persist after trauma?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Prazosin / Imagery or sleep-focused therapy / Sleep study first / Trauma-focused therapy and recheck
- *It depends on:* standing blood pressure, snoring or known sleep apnea, alcohol use, violent movements in sleep, other blood pressure drugs, trauma therapy so far
- *AI:* ● recommends. Today: early research
- *Guidance to check:* VA/DoD: post-traumatic stress disorder and acute stress disorder
- *Documents:* [The Management of Posttraumatic Stress Disorder and Acute Stress Disorder: Synopsis of the…](https://doi.org/10.7326/m23-2757) (2024)
- <sub>`psychi-206`, checked by an AI acting as a specialist</sub>

**Which next step when one trauma therapy and one medicine have both failed?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Try a different trauma-focused therapy / Switch to another recommended drug / Intensive daily therapy program / Recheck diagnosis and hidden illness
- *It depends on:* sessions attended, dose and weeks taken, ongoing threat, alcohol, sleep apnea or brain injury, reason for dropping out, benzodiazepine use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* VA/DoD: post-traumatic stress disorder and acute stress disorder
- *Documents:* [The Management of Posttraumatic Stress Disorder and Acute Stress Disorder: Synopsis of the…](https://doi.org/10.7326/m23-2757) (2024)
- <sub>`psychi-207`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Premenstrual dysphoric disorder</b> (3)</summary>

**Diagnose it from history now, or chart two menstrual cycles first?**

- *When:* Diagnose · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Chart daily symptoms for two cycles / Start treatment while charting / Treat as depression that worsens before periods
- *It depends on:* symptom-free days after the period, depression or bipolar disorder all month, suicidal thoughts before periods, cycle regularity, hormone use, thyroid or perimenopause signs
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACOG: premenstrual disorders
- *Documents:* [Management of Premenstrual Disorders: ACOG Clinical Practice Guideline No. 7](https://doi.org/10.1097/aog.0000000000005426) (2023)
- <sub>`psychi-208`, checked by an AI acting as a specialist</sub>

**Start a serotonin drug, a hormonal pill or therapy as first treatment?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Serotonin drug only before periods / Daily serotonin drug / Pill containing drospirenone / Cognitive behavioral therapy
- *It depends on:* need for contraception or pregnancy plans, clot risk or migraine with aura, smoking and age, bipolar history, side effects on past drugs, severity
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: premenstrual disorders; FDA: drospirenone and ethinyl estradiol label
- *Documents:* [Management of Premenstrual Disorders: ACOG Clinical Practice Guideline No. 7](https://doi.org/10.1097/aog.0000000000005426) (2023)
- <sub>`psychi-209`, checked by an AI acting as a specialist</sub>

**Try ovarian suppression after serotonin drugs and pills have failed?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Suppression trial with add-back hormones / Try another serotonin drug or dosing pattern / Refer about removing ovaries after a successful trial
- *It depends on:* charted diary proof, wish for future pregnancy, bone density, clot or hormone-sensitive cancer risk, suicidal thoughts each cycle, age
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: premenstrual disorders
- *Documents:* [Management of Premenstrual Disorders: ACOG Clinical Practice Guideline No. 7](https://doi.org/10.1097/aog.0000000000005426) (2023)
- <sub>`psychi-210`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Psychiatric hospital discharge</b> (2)</summary>

**Which aftercare for a psychiatric inpatient likely to be readmitted within a month?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Clinic visit within a week / Home treatment or transition team / Day program / Short extension of stay
- *It depends on:* past admissions, symptoms at discharge, missed doses, substance use, housing and support, recent suicide attempt
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Predicting early psychiatric readmission with natural language processing of narrative…](https://doi.org/10.1038/tp.2015.182) (2016)
- <sub>`psychi-273`, draft</sub>

**Which step when a patient misses the first visit after a psychiatric discharge?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* call and rebook within days / home or outreach visit / ask the crisis team or police for a welfare check
- *It depends on:* suicide risk at discharge, medicine supply left, housing or phone contact, family contact allowed, past dropout, reason for missing
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCQA: follow-up after hospitalization for mental illness
- <sub>`psychi-294`, draft</sub>

</details>

<details>
<summary><b>Psychiatry in medical illness</b> (4)</summary>

**Which hospital consults should the psychiatry team see first today?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* see first / see later today / give phone or written advice now
- *It depends on:* suicide attempt or threat, refusal of urgent care, catatonia or delirium, discharge waiting on advice, severe withdrawal, phone advice enough
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Academy of Consultation-Liaison Psychiatry: consultation practice
- <sub>`psychi-290`, draft</sub>

**List a patient with severe mental illness or a past suicide attempt for heart or lung transplant?**

- *When:* Risk and prognosis · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* List with a psychiatric care plan / Treat and reassess before listing / Do not list and offer other care
- *It depends on:* current stability, treatment adherence, substance use, support person, capacity and understanding, steroid effect on mood
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ISHLT: psychosocial evaluation for heart and lung transplant
- *Documents:* [The 2018 ISHLT/APM/AST/ICCAC/STSW Recommendations for the Psychosocial Evaluation of Adult…](https://doi.org/10.1016/j.psym.2018.04.003) (2018)
- <sub>`psychi-211`, checked by an AI acting as a specialist</sub>

**Offer therapy or a drug for depression during or after cancer treatment?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Cognitive behavioral therapy or activity program / Antidepressant that suits cancer drugs and symptoms / Therapy plus antidepressant / Urgent psychiatric review
- *It depends on:* severity and suicidal thoughts, past response, tamoxifen use, nausea, sleep and appetite, bleeding or QT risk, therapy access
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO: anxiety and depression in adult cancer survivors
- *Documents:* [Management of Anxiety and Depression in Adult Survivors of Cancer: ASCO Guideline Update](https://doi.org/10.1200/jco.23.00293) (2023)
- <sub>`psychi-212`, checked by an AI acting as a specialist</sub>

**Taper the steroid or add a psychiatric drug when mania or psychosis starts on prednisone?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Lower the steroid with the treating team / Add olanzapine or another antipsychotic / Do both / Test for brain disease or infection first
- *It depends on:* steroid dose and days taken, disease needing it, danger or suicidal thoughts, infection or brain disease, adrenal suppression, QT and glucose
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: prednisone label
- <sub>`psychi-213`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Psychosis</b> (20)</summary>

**Check blood levels and refills before calling schizophrenia treatment-resistant?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Blood level plus refill check / Supervised doses or long-acting injection trial / Accept as resistant and offer clozapine
- *It depends on:* refill record and missed doses, dose and weeks of each trial, smoking or enzyme-raising drugs, cannabis or stimulant use, side effects at current dose, certainty of diagnosis
- *AI:* ● recommends. Today: early research
- *Guidance to check:* APA: schizophrenia; VA/DoD: first-episode psychosis and schizophrenia
- *Documents:* [Clinical Practice Guideline for the Management of First-Episode Psychosis and Schizophrenia:…](https://www.healthquality.va.gov/guidelines/MH/scz/VA-DoD-CPG-Schizophrenia-Provider-Summary-30_final.pdf) (2023); [Pharmacological and Somatic Treatments for First-Episode Psychosis and Schizophrenia: Synopsis…](https://mirecc.va.gov/visn22/Buchanan_et_al_2025_Pharmacological_and_Somatic_Treatments_for_First-Episode_Psychosis_and_Sz_Synopsis_of_VA_DoD_CPG.pdf) (2025)
- <sub>`psychi-214`, checked by an AI acting as a specialist</sub>

**Look for autoimmune or other brain disease with MRI, EEG or spinal tap in first psychosis?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Basic blood and urine tests only / Add MRI and EEG / Add spinal fluid and antibody tests
- *It depends on:* speed of onset, seizures, abnormal movements, fluctuating alertness, fever or headache, poor antipsychotic tolerance
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* APA: schizophrenia; VA/DoD: first-episode psychosis and schizophrenia
- *Documents:* [Clinical Practice Guideline for the Management of First-Episode Psychosis and Schizophrenia:…](https://www.healthquality.va.gov/guidelines/MH/scz/VA-DoD-CPG-Schizophrenia-Provider-Summary-30_final.pdf) (2023)
- <sub>`psychi-048`, checked by an AI acting as a specialist</sub>

**Treat psychosis after cannabis or stimulant use as drug-induced or as a primary illness?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Support drug-free and reassess in days / Short antipsychotic course with review / Refer to early psychosis program now
- *It depends on:* time since last use, symptoms before use, family history, age, past episodes, amount and strength used
- *AI:* ● recommends. Today: early research
- *Guidance to check:* APA: schizophrenia; ASAM: stimulant use disorder
- <sub>`psychi-049`, checked by an AI acting as a specialist</sub>

**Refer a teenager with mild or brief psychotic symptoms to an early psychosis program?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Refer to early psychosis program / Monitor often with therapy / Treat anxiety or mood first and recheck
- *It depends on:* symptom severity and change, drop in school function, family history, cannabis use, trauma, suicidal thoughts
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AACAP: schizophrenia in children and adolescents
- <sub>`psychi-050`, checked by an AI acting as a specialist</sub>

**Move to routine care when an early psychosis program ends, or keep specialist follow-up?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Primary care with a fast return route / Community psychiatry follow-up / Extend early psychosis care
- *It depends on:* admissions in the past year, symptoms that remain, missed visits or doses, substance use, work or school and family support, patient preference
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* VA/DoD: first-episode psychosis and schizophrenia
- *Documents:* [Development and external validation of an admission risk prediction model after treatment from…](https://doi.org/10.1038/s41398-020-01172-y) (2021)
- <sub>`psychi-253`, draft</sub>

**Continue, switch or stop an antipsychotic when a patient with schizophrenia becomes pregnant?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue the effective drug / Switch before or early in pregnancy / Slow reduction with specialist care
- *It depends on:* past relapse severity, weeks pregnant, response to current drug, weight and gestational diabetes risk, valproate or other drugs taken, patient values
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: mental health conditions in pregnancy and postpartum
- *Documents:* [Treatment and Management of Mental Health Conditions During Pregnancy and Postpartum: ACOG…](https://doi.org/10.1097/aog.0000000000005202) (2023)
- <sub>`psychi-216`, checked by an AI acting as a specialist</sub>

**Start an antipsychotic in a child under 13 who reports hallucinations?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Look for medical, trauma or anxiety cause first / Therapy and close watch / Start antipsychotic with child psychiatry
- *It depends on:* loss of function, disorganized speech or behavior, trauma or anxiety, seizures or regression, development and autism, family history
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AACAP: schizophrenia in children and adolescents
- <sub>`psychi-215`, checked by an AI acting as a specialist</sub>

**Start xanomeline-trospium in a patient with bladder, bowel, liver or kidney risk?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start slowly with bladder and liver checks / Remove other anticholinergics first / Choose a different antipsychotic
- *It depends on:* urinary retention or enlarged prostate, liver tests and gallstones, eGFR, constipation or slow stomach, narrow-angle glaucoma, other anticholinergic drugs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: xanomeline-trospium label
- *Documents:* [COBENFY (xanomeline and trospium chloride) prescribing information](https://www.accessdata.fda.gov/drugsatfda_docs/label/2026/216158Orig1s005lbl.pdf) (2026)
- <sub>`psychi-217`, checked by an AI acting as a specialist</sub>

**Which antipsychotic should be tried first in schizophrenia?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Aripiprazole or another low-weight-gain drug / Risperidone or paliperidone / Olanzapine / Xanomeline-trospium
- *It depends on:* past response, weight and diabetes, movement side effects, prolactin and fertility, liver or bladder problems, adherence
- *AI:* ● recommends. Today: early research
- *Guidance to check:* APA: schizophrenia; FDA: xanomeline-trospium label
- *Documents:* [Clinical Practice Guideline for the Management of First-Episode Psychosis and Schizophrenia:…](https://www.healthquality.va.gov/guidelines/MH/scz/VA-DoD-CPG-Schizophrenia-Provider-Summary-30_final.pdf) (2023); [Pharmacological and Somatic Treatments for First-Episode Psychosis and Schizophrenia: Synopsis…](https://mirecc.va.gov/visn22/Buchanan_et_al_2025_Pharmacological_and_Somatic_Treatments_for_First-Episode_Psychosis_and_Sz_Synopsis_of_VA_DoD_CPG.pdf) (2025)
- <sub>`psychi-051`, checked by an AI acting as a specialist</sub>

**Which long-acting antipsychotic injection for a patient who has agreed to one?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Paliperidone or risperidone injection / Aripiprazole injection / Under-skin monthly olanzapine / Muscle olanzapine with three-hour watch
- *It depends on:* response to the oral form, weight and diabetes, kidney function, prolactin problems, visit interval wanted, access to a three-hour observation site
- *AI:* ● recommends. Today: early research
- *Guidance to check:* APA: schizophrenia; FDA: long-acting antipsychotic injection labels
- *Documents:* [ZYPREXA RELPREVV (olanzapine) prescribing information](https://www.accessdata.fda.gov/drugsatfda_docs/label/2026/022173s043lbl022173s040lbl.pdf) (2026); [2026 in Review: FDA Approvals, Practice Guidelines, and Label Changes in Psychiatry](https://psychopharmacologyinstitute.com/publication/2026-in-review-fda-approvals-practice-guidelines-and-label-changes-in-psychiatry/) (2026)
- <sub>`psychi-218`, checked by an AI acting as a specialist</sub>

**Which step for lasting low drive and withdrawal in schizophrenia once hallucinations are controlled?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Treat depression or drug side effects first / Switch to cariprazine or another partial agonist / Add exercise with skills or cognitive training / Add a prescription digital program
- *It depends on:* depression, stiffness or sedation from drugs, current antipsychotic and dose, cannabis use, social isolation, goals for work or school
- *AI:* ● recommends. Today: early research
- *Guidance to check:* APA: schizophrenia; VA/DoD: first-episode psychosis and schizophrenia
- *Documents:* [Clinical Practice Guideline for the Management of First-Episode Psychosis and Schizophrenia:…](https://www.healthquality.va.gov/guidelines/MH/scz/VA-DoD-CPG-Schizophrenia-Provider-Summary-30_final.pdf) (2023); [Pharmacological and Somatic Treatments for First-Episode Psychosis and Schizophrenia: Synopsis…](https://mirecc.va.gov/visn22/Buchanan_et_al_2025_Pharmacological_and_Somatic_Treatments_for_First-Episode_Psychosis_and_Sz_Synopsis_of_VA_DoD_CPG.pdf) (2025); [Morning Rounds: October 5-12](https://www.psychiatrictimes.com/view/morning-rounds-october-5-12) (2026)
- <sub>`psychi-219`, checked by an AI acting as a specialist</sub>

**Give the usual dose, reload or add tablets after a missed long-acting injection?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Give the usual injection now / Reload with extra injections / Injection plus a period of tablets
- *It depends on:* product and interval, weeks since last injection, number of doses received, current symptoms, kidney function, past response to tablets
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: long-acting antipsychotic injection labels
- <sub>`psychi-220`, checked by an AI acting as a specialist</sub>

**Offer a long-acting injection instead of daily antipsychotic tablets?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stay on tablets with support / Monthly injection / Injection every two months or longer
- *It depends on:* missed doses, relapses and admissions, response to the oral form, patient preference, clinic access, homelessness
- *AI:* ● recommends. Today: early research
- *Guidance to check:* APA: schizophrenia
- *Documents:* [Clinical Practice Guideline for the Management of First-Episode Psychosis and Schizophrenia:…](https://www.healthquality.va.gov/guidelines/MH/scz/VA-DoD-CPG-Schizophrenia-Provider-Summary-30_final.pdf) (2023); [Pharmacological and Somatic Treatments for First-Episode Psychosis and Schizophrenia: Synopsis…](https://mirecc.va.gov/visn22/Buchanan_et_al_2025_Pharmacological_and_Somatic_Treatments_for_First-Episode_Psychosis_and_Sz_Synopsis_of_VA_DoD_CPG.pdf) (2025)
- <sub>`psychi-052`, checked by an AI acting as a specialist</sub>

**Try tablets first, or go straight to the long-acting injection of the same drug?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* short tablet trial then injection / injection now after known past tolerance / stay on tablets
- *It depends on:* past use and tolerance of the drug, likely to take tablets, past severe side effects, product loading rules, hospital stay left, patient choice
- *AI:* ● recommends. Today: early research
- *Guidance to check:* APA: schizophrenia
- *Documents:* [The American Psychiatric Association Practice Guideline for the Treatment of Patients With…](https://doi.org/10.1176/appi.ajp.2020.177901) (2020)
- <sub>`psychi-296`, draft</sub>

**Lower or stop the antipsychotic after a first episode has fully cleared?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Continue current dose / Slow reduction with relapse plan / Stay on a lower dose
- *It depends on:* months well, final diagnosis, cannabis use, severity of first episode, side effects, patient wish to stop
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* APA: schizophrenia
- *Documents:* [Clinical Practice Guideline for the Management of First-Episode Psychosis and Schizophrenia:…](https://www.healthquality.va.gov/guidelines/MH/scz/VA-DoD-CPG-Schizophrenia-Provider-Summary-30_final.pdf) (2023)
- <sub>`psychi-054`, checked by an AI acting as a specialist</sub>

**Send to emergency a patient who becomes drowsy or confused after a long-acting olanzapine injection?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Ambulance to emergency department / Staffed observation until fully clear, with emergency backup / Hospital admission for monitoring
- *It depends on:* minutes since injection, muscle or under-skin product, alertness and walking, breathing and blood pressure, sedatives or alcohol taken, blood sugar
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: olanzapine pamoate label; FDA: subcutaneous olanzapine label
- *Documents:* [ZYPREXA RELPREVV (olanzapine) prescribing information](https://www.accessdata.fda.gov/drugsatfda_docs/label/2026/022173s043lbl022173s040lbl.pdf) (2026)
- *Also faced in:* [Toxicology and poisoning](toxicology-and-poisoning.md)
- <sub>`psychi-221`, checked by an AI acting as a specialist</sub>

**Switch the antipsychotic or add a drug when weight or blood sugar climbs?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Switch to lower-risk drug / Add metformin / Add GLP-1 drug / Lifestyle program and recheck
- *It depends on:* amount and speed of weight gain, A1c and lipids, symptom control, past relapses, eating disorder, age
- *AI:* ● recommends. Today: early research
- *Guidance to check:* APA: schizophrenia; ADA: diabetes and antipsychotic drugs
- *Documents:* [Clinical Practice Guideline for the Management of First-Episode Psychosis and Schizophrenia:…](https://www.healthquality.va.gov/guidelines/MH/scz/VA-DoD-CPG-Schizophrenia-Provider-Summary-30_final.pdf) (2023); [Pharmacological and Somatic Treatments for First-Episode Psychosis and Schizophrenia: Synopsis…](https://mirecc.va.gov/visn22/Buchanan_et_al_2025_Pharmacological_and_Somatic_Treatments_for_First-Episode_Psychosis_and_Sz_Synopsis_of_VA_DoD_CPG.pdf) (2025)
- <sub>`psychi-053`, checked by an AI acting as a specialist</sub>

**Cut back to one antipsychotic when a stable patient takes two?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Slowly taper the second drug / Continue both with a review date / Move to clozapine alone when illness is resistant
- *It depends on:* why the second was added, clozapine as one of the two, relapse on past changes, side effects, total dose and QT interval, patient preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* APA: schizophrenia; VA/DoD: first-episode psychosis and schizophrenia
- <sub>`psychi-271`, draft</sub>

**Who goes after a patient who missed a long-acting antipsychotic injection visit?**

- *When:* Monitor · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* clinic nurse phones and rebooks / outreach team visits with the injection / prescriber reviews and alerts the crisis team
- *It depends on:* days overdue for this product, early warning signs, court order, past relapse speed and danger, phone or housing, tablets at home
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SAMHSA: long-acting injectable medications
- <sub>`psychi-295`, draft</sub>

**Refer to an assertive community team instead of clinic care after repeated psychosis admissions?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Assertive community team / Clinic care with case manager and phone contact / Early psychosis program when illness is recent
- *It depends on:* admissions in the past year, missed visits, homelessness, substance use, ability to manage daily needs, family support
- *AI:* ● recommends. Today: early research
- *Guidance to check:* VA/DoD: first-episode psychosis and schizophrenia
- *Documents:* [Clinical Practice Guideline for the Management of First-Episode Psychosis and Schizophrenia:…](https://www.healthquality.va.gov/guidelines/MH/scz/VA-DoD-CPG-Schizophrenia-Provider-Summary-30_final.pdf) (2023); [Psychosocial Management of First-Episode Psychosis and Schizophrenia: Synopsis of the US…](https://doi.org/10.1093/schbul/sbaf035) (2025)
- <sub>`psychi-222`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Refused or hidden medicine</b> (1)</summary>

**Which step when a psychiatric inpatient refuses or hides a scheduled medicine?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* talk, then offer it again later / check the mouth or change to a liquid or melting form / tell the prescriber today and review the plan
- *It depends on:* which drug and risk of a gap, reason given, side effects, capacity and legal status, doses missed so far, other forms available
- *AI:* ● recommends. Today: early research
- *Guidance to check:* APNA: psychiatric nursing practice
- <sub>`psychi-287`, draft</sub>

</details>

<details>
<summary><b>Sedative dependence</b> (4)</summary>

**Admit a patient who takes street benzodiazepines of unknown strength and wants to stop?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Hospital withdrawal with a long-acting sedative / Residential withdrawal unit / Outpatient taper with frequent dispensing
- *It depends on:* daily pill count and source, last use, past withdrawal seizure or delirium, fentanyl or alcohol use, pregnancy, safe housing
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASAM: benzodiazepine tapering
- *Documents:* [Joint Clinical Practice Guideline on Benzodiazepine Tapering: Considerations When Risks…](https://doi.org/10.1007/s11606-025-09499-2) (2025)
- <sub>`psychi-223`, checked by an AI acting as a specialist</sub>

**Switch to a longer-acting benzodiazepine before tapering?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Taper the current drug / Switch to a longer-acting drug then taper / Switch only part of the dose first
- *It depends on:* current drug and dose, withdrawal between doses, liver disease, age and falls, other sedating drugs, past failed taper
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASAM: benzodiazepine tapering
- *Documents:* [Joint Clinical Practice Guideline on Benzodiazepine Tapering: Considerations When Risks…](https://doi.org/10.1007/s11606-025-09499-2) (2025)
- <sub>`psychi-224`, checked by an AI acting as a specialist</sub>

**Pause, slow or continue a benzodiazepine taper when symptoms appear after a dose cut?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Hold the current dose then make smaller cuts / Go back to the last comfortable dose / Continue with added therapy / Send to hospital
- *It depends on:* seizure or confusion, size and date of the last cut, return of the original anxiety, sleep loss or suicidal thoughts, other substances, therapy in place
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASAM: benzodiazepine tapering
- *Documents:* [Joint Clinical Practice Guideline on Benzodiazepine Tapering: Considerations When Risks…](https://doi.org/10.1007/s11606-025-09499-2) (2025)
- <sub>`psychi-225`, checked by an AI acting as a specialist</sub>

**Taper a long-term benzodiazepine, or continue it with regular risk review?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Slow taper with behavioral therapy / Lower to a safer dose and hold / Continue with regular risk review / Refer for inpatient taper when seizure risk is high
- *It depends on:* years and daily dose, past withdrawal seizures, falls or overdose risk, opioid or alcohol use, pregnancy, anxiety disorder, patient agreement
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASAM: benzodiazepine tapering; FDA: benzodiazepine boxed warning
- *Documents:* [Joint Clinical Practice Guideline on Benzodiazepine Tapering: Considerations When Risks…](https://doi.org/10.1007/s11606-025-09499-2) (2025)
- <sub>`psychi-055`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Severe drug reaction</b> (4)</summary>

**Keep in hospital a patient with tremor and clonus after a serotonin drug change?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stop the drug and go home with next-day check / Observe in hospital until signs clear / Admit, sedate and consider cyproheptadine
- *It depends on:* temperature, clonus and stiffness, pulse and blood pressure trend, long-acting or monoamine drug involved, overdose, someone at home
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: antidepressant labels on serotonin syndrome
- <sub>`psychi-226`, checked by an AI acting as a specialist</sub>

**Is fever with stiffness neuroleptic malignant syndrome, serotonin syndrome or infection?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Stop antipsychotic and move to ICU / Stop serotonin drugs and give sedation / Start infection tests and antibiotics alongside
- *It depends on:* recent dose change, type of stiffness, clonus and reflexes, temperature, creatine kinase, overlapping drugs
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* FDA: antipsychotic labels on neuroleptic malignant syndrome; FDA: antidepressant labels on serotonin syndrome
- *Also faced in:* [Medication safety and care transitions](medication-safety-and-care-transitions.md), [Toxicology and poisoning](toxicology-and-poisoning.md)
- <sub>`psychi-056`, checked by an AI acting as a specialist</sub>

**Add bromocriptine, dantrolene or electroconvulsive therapy for neuroleptic malignant syndrome?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* ICU support with a benzodiazepine / Add bromocriptine or dantrolene / Electroconvulsive therapy when drugs fail
- *It depends on:* temperature and stiffness, creatine kinase and kidney function, breathing, hours since drug stopped, psychosis severity, catatonia signs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: antipsychotic labels on neuroleptic malignant syndrome
- <sub>`psychi-227`, checked by an AI acting as a specialist</sub>

**Restart an antipsychotic after recovery from neuroleptic malignant syndrome?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Wait, then low dose of a different drug / Electroconvulsive therapy or mood stabilizer instead / Longer drug-free period with close watch
- *It depends on:* weeks since full recovery, drug and dose involved, long-acting injection used, severity, need for treatment, dehydration or lithium use
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: antipsychotic labels on neuroleptic malignant syndrome
- <sub>`psychi-228`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Severe irritability in children</b> (5)</summary>

**Bring a violent, out-of-control child to the emergency department tonight?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Calm at home with crisis line support / Mobile crisis team visit / Emergency department by ambulance or police
- *It depends on:* weapon or injury, suicidal or homicidal threats, confusion or drugs taken, usual pattern of outbursts, siblings at risk, crisis team available
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SAMHSA: behavioral health crisis care; AAP: pediatric mental health emergencies
- *Documents:* [2025 National Guidelines for a Behavioral Health Coordinated System of Crisis Care](https://library.samhsa.gov/sites/default/files/national-guidelines-crisis-care-pep24-01-037.pdf) (2025)
- <sub>`psychi-229`, checked by an AI acting as a specialist</sub>

**Diagnose disruptive mood dysregulation disorder or bipolar disorder in a child with severe outbursts?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Treat ADHD and irritability with parent training / Treat as bipolar disorder / Track mood daily and reassess
- *It depends on:* mood between outbursts, distinct periods of elation and little sleep, age at onset, settings affected, family bipolar history, trauma, autism or ADHD
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AACAP: bipolar disorder in children and adolescents
- <sub>`psychi-230`, checked by an AI acting as a specialist</sub>

**Add an antipsychotic for severe aggression in a child with ADHD or conduct disorder?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Optimise the stimulant and parent training / Add guanfacine or clonidine / Add risperidone for a set time / Intensive family-based program
- *It depends on:* injury to others, ADHD drug dose optimised, parent training done, trauma or abuse, planned or impulsive aggression, weight and family diabetes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: ADHD in children and adolescents; AACAP: antipsychotics in children and adolescents
- <sub>`psychi-231`, checked by an AI acting as a specialist</sub>

**Start parent training, school support or ADHD medicine first for a defiant, disruptive child?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Parent training / Parent training plus school behavior plan / ADHD medicine plus parent training / Intensive family program
- *It depends on:* age, aggression or danger, untreated ADHD, trauma or family violence, learning or language problem, parent stress or depression
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SDBP: complex ADHD; Local policy
- <sub>`psychi-265`, draft</sub>

**Taper an antipsychotic given to a child for aggression that has settled?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Slow taper trial / Continue with scheduled metabolic checks / Lower dose and hold
- *It depends on:* months calm, weight gain, blood sugar and lipids, abnormal movements, other supports in place, past relapse on stopping
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AACAP: antipsychotics in children and adolescents
- <sub>`psychi-232`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Somatic symptoms</b> (5)</summary>

**Report suspected illness caused or invented by a caregiver, or gather more proof first?**

- *When:* Triage · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Report to child protection now / Admit for watched observation and call the child abuse team / Limit care to one doctor and collect records
- *It depends on:* mismatch of story and findings, symptoms only with caregiver present, harm so far, records from other hospitals, siblings, immediate danger
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: caregiver-fabricated illness in a child
- *Documents:* [Caregiver-fabricated illness in a child: a manifestation of child maltreatment](https://doi.org/10.1542/peds.2013-2045) (2013)
- <sub>`psychi-233`, checked by an AI acting as a specialist</sub>

**Order more tests for a patient with many unexplained physical symptoms and normal results so far?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Regular scheduled visits without new tests / Targeted test for a new sign / Refer for cognitive behavioral therapy
- *It depends on:* new objective signs, tests already done, years of symptoms, depression or anxiety, harm from past procedures, patient fears
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`psychi-068`, checked by an AI acting as a specialist</sub>

**Offer therapy or an antidepressant for severe health anxiety or somatic symptom disorder?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Cognitive behavioral therapy / Serotonin antidepressant / Both together / Regular visits with one doctor
- *It depends on:* depression or panic, distress and lost function, past therapy, drug side effect fears, opioid or sedative use, patient view of cause
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`psychi-234`, checked by an AI acting as a specialist</sub>

**Tell a patient directly that illness appears self-induced, or first contain harm quietly?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Joint supportive talk with psychiatry / One team, no invasive tests, delay the talk / Legal or ethics advice first
- *It depends on:* strength of evidence, risk of procedures or infection, suicide risk, treating teams involved, health worker job, past flight from care
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* Local policy
- <sub>`psychi-235`, checked by an AI acting as a specialist</sub>

**Which treatment for functional seizures once video EEG has confirmed the diagnosis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Cognitive behavioral therapy after a clear explanation / Therapy plus taper of unneeded seizure drugs with neurology / Treat depression or trauma disorder first
- *It depends on:* epilepsy also present, seizure drugs taken, trauma, depression or panic, acceptance of the diagnosis, injuries and driving, therapy access
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAN: functional seizures
- *Documents:* [Management of Functional Seizures Practice Guideline Executive Summary: Report of the AAN…](https://doi.org/10.1212/wnl.0000000000214466) (2026)
- <sub>`psychi-236`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Stimulant use disorder</b> (5)</summary>

**Add an off-label medicine to reward-based therapy for methamphetamine use disorder?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Reward-based therapy alone / Add bupropion plus naltrexone / Add mirtazapine / Add topiramate
- *It depends on:* days used per month, opioid use or treatment, seizure or eating disorder history, heart disease, depression or ADHD, past psychosis
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASAM/AAAP: stimulant use disorder
- *Documents:* [The ASAM/AAAP Clinical Practice Guideline on the Management of Stimulant Use Disorder](https://doi.org/10.1097/adm.0000000000001299) (2024)
- <sub>`psychi-057`, checked by an AI acting as a specialist</sub>

**Prescribe a stimulant for ADHD in a patient with methamphetamine or cocaine use disorder?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Non-stimulant ADHD drug / Long-acting stimulant with close monitoring / Behavioral treatment then reassess ADHD
- *It depends on:* proof of childhood ADHD, current use and test results, past psychosis, heart disease and blood pressure, diversion risk, past response
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASAM/AAAP: stimulant use disorder
- *Documents:* [The ASAM/AAAP Clinical Practice Guideline on the Management of Stimulant Use Disorder](https://doi.org/10.1097/adm.0000000000001299) (2024)
- <sub>`psychi-237`, checked by an AI acting as a specialist</sub>

**Which off-label medicine, if any, should be added to reward-based therapy for cocaine use disorder?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Reward-based therapy alone / Add topiramate / Add bupropion / Specialist trial of modafinil or a long-acting stimulant
- *It depends on:* frequency of use, alcohol use disorder, seizure or eating disorder history, heart disease and blood pressure, past psychosis, hormonal contraception or pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASAM/AAAP: stimulant use disorder
- *Documents:* [The ASAM/AAAP Clinical Practice Guideline on the Management of Stimulant Use Disorder](https://doi.org/10.1097/adm.0000000000001299) (2024)
- <sub>`psychi-238`, checked by an AI acting as a specialist</sub>

**Stop the antipsychotic once methamphetamine psychosis has cleared?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Slow taper with relapse watch / Continue while use goes on / Refer to a psychosis program before stopping
- *It depends on:* weeks free of symptoms, continued stimulant use, psychosis before drug use, past episodes, side effects, danger during the last episode
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASAM/AAAP: stimulant use disorder
- *Documents:* [The ASAM/AAAP Clinical Practice Guideline on the Management of Stimulant Use Disorder](https://doi.org/10.1097/adm.0000000000001299) (2024)
- <sub>`psychi-239`, checked by an AI acting as a specialist</sub>

**Reset, pause or keep the reward level after a missed or positive drug test?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* reset to the starting reward with quick recovery / hold the level for an excused miss / step back part of the way and agree a plan
- *It depends on:* reason for the miss, run of negative tests so far, program rules, risk of dropout, funding limit, test reliability
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASAM/AAAP: stimulant use disorder
- *Documents:* [The ASAM/AAAP Clinical Practice Guideline on the Management of Stimulant Use Disorder](https://doi.org/10.1097/adm.0000000000001299) (2024)
- <sub>`psychi-307`, draft</sub>

</details>

<details>
<summary><b>Suicide risk</b> (13)</summary>

**Reach out to a patient whom a health record model flags as high suicide risk?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Phone call and early visit / Review care plan and wait for next visit / Welfare check when contact fails
- *It depends on:* past attempts, recent psychiatric discharge, model risk level, missed visits, current treatment, pain or insomnia
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* VA/DoD: suicide risk assessment and management
- <sub>`psychi-058`, checked by an AI acting as a specialist</sub>

**Send emergency help without the caller's agreement during a crisis line call?**

- *When:* Triage · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* keep talking and agree a safety plan / send a mobile crisis team / send emergency services now
- *It depends on:* plan and means at hand, attempt already under way, location known, willingness to make a safety plan, someone with the caller, past harm from police contact
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SAMHSA: national crisis care guidelines
- *Documents:* [2025 National Guidelines for a Behavioral Health Coordinated System of Crisis Care](https://library.samhsa.gov/sites/default/files/national-guidelines-crisis-care-pep24-01-037.pdf) (2025)
- <sub>`psychi-293`, draft</sub>

**Admit, refer to intensive outpatient care or send home an adult with suicidal thoughts?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home with safety plan and early visit / Intensive outpatient or partial program / Voluntary admission / Involuntary hold
- *It depends on:* intent and plan, past attempts, psychosis or intoxication, access to guns or other lethal means, support at home, ability to follow a safety plan
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* VA/DoD: suicide risk assessment and management
- *Documents:* [Clinical Practice Guideline for Assessment and Management of Patients at Risk for Suicide:…](https://www.healthquality.va.gov/guidelines/MH/srb/VADoD-CPG-Suicide-Risk-Provider-Summary-2024_Final_508.pdf) (2024)
- <sub>`psychi-059`, checked by an AI acting as a specialist</sub>

**Let a suicidal teenager go home with family rather than admit?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home with family safety plan / Home-based crisis team or partial program / Psychiatric admission
- *It depends on:* intent and plan, past attempts, caregiver supervision and locked guns and medicines, conflict or abuse at home, psychosis or substance use, speed of follow-up
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: youth suicide prevention; AACAP: suicidal behavior in children and adolescents
- *Documents:* [Suicide and Suicide Risk in Adolescents](https://doi.org/10.1542/peds.2023-064800) (2024)
- *Also faced in:* [Pediatrics and newborn care](pediatrics-and-newborn-care.md)
- <sub>`psychi-060`, checked by an AI acting as a specialist</sub>

**Send to emergency or finish the assessment in clinic after a positive suicide screen?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Full assessment and safety plan in clinic / Same-day mental health visit / Emergency transfer with escort
- *It depends on:* plan and intent, recent attempt, psychosis or intoxication, access to guns or pills, someone to stay with them, same-day mental health access
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* VA/DoD: suicide risk assessment and management
- *Documents:* [Clinical Practice Guideline for Assessment and Management of Patients at Risk for Suicide:…](https://www.healthquality.va.gov/guidelines/MH/srb/VADoD-CPG-Suicide-Risk-Provider-Summary-2024_Final_508.pdf) (2024)
- <sub>`psychi-240`, checked by an AI acting as a specialist</sub>

**Add suicide-focused care in schizophrenia or bipolar disorder when suicidal thoughts are denied?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Usual care with a planned recheck / Safety plan and home safety steps now / Suicide-focused therapy with closer visits / Review medicines: clozapine in schizophrenia or lithium in bipolar disorder, overdose risk weighed
- *It depends on:* past self-harm, recent admission, age and sex, alcohol or drug use, current depression, suicide in a parent
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* VA/DoD: suicide risk assessment and management
- *Documents:* [Predicting suicide risk in 137,112 people with severe mental illness in Finland: external…](https://doi.org/10.1038/s41398-023-02422-5) (2023)
- <sub>`psychi-257`, draft</sub>

**Use clozapine, ketamine or lithium to lower suicide risk?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Clozapine in schizophrenia / Ketamine infusion for short-term thoughts in depression / Lithium for mood disorder relapse / Suicide-focused therapy without a new drug
- *It depends on:* schizophrenia or mood disorder, past attempts, speed of effect needed, kidney function and overdose danger, blood pressure or psychosis, tests possible
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* VA/DoD: suicide risk assessment and management
- *Documents:* [Clinical Practice Guideline for Assessment and Management of Patients at Risk for Suicide:…](https://www.healthquality.va.gov/guidelines/MH/srb/VADoD-CPG-Suicide-Risk-Provider-Summary-2024_Final_508.pdf) (2024)
- <sub>`psychi-241`, checked by an AI acting as a specialist</sub>

**Step down constant observation of a suicidal hospital patient?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Keep one-to-one observation / Change to frequent checks in a safer room / Move to a psychiatric unit
- *It depends on:* current intent, attempts on the ward, psychosis or agitation, room hazards, reliability of report, sleep and drug effects
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Joint Commission: suicide risk reduction in hospitals
- <sub>`psychi-242`, checked by an AI acting as a specialist</sub>

**Which checking schedule does a newly admitted psychiatric inpatient need tonight?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* routine timed checks / more frequent irregular checks / constant line of sight / one-to-one within reach
- *It depends on:* current suicidal intent, attempt before admission, agitation or impulsivity, hanging points in the room, ability to talk with staff about urges, recent sedation
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Joint Commission: suicide risk reduction; VA/DoD: suicide risk
- <sub>`psychi-279`, draft</sub>

**Let a psychiatric inpatient keep a phone charger, belt or other restricted item?**

- *When:* Monitor · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* allow it / allow supervised use only / store it until risk falls
- *It depends on:* suicide or self-harm risk today, past use of cords or sharps, other patients' risk, purpose of the item, staff available to supervise
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Joint Commission: suicide risk reduction
- <sub>`psychi-280`, draft</sub>

**Involve family in making the home safer when a suicidal patient does not want them told?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Make the home safety plan with patient alone / Negotiate limited family contact / Contact family without consent for safety
- *It depends on:* level of current risk, reason for refusal, patient capacity, who lives in the home, family conflict or violence, local privacy law
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* VA/DoD: suicide risk assessment and management; HHS: HIPAA and mental health disclosures
- <sub>`psychi-061`, checked by an AI acting as a specialist</sub>

**Which contact plan for the first weeks after discharge from a suicide-related admission?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Visit within days / Phone call before the visit plus caring messages / Home crisis team or day program
- *It depends on:* attempt before admission, living alone, missed past visits, substance use, phone access, symptoms at discharge
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* VA/DoD: suicide risk assessment and management
- *Documents:* [Clinical Practice Guideline for Assessment and Management of Patients at Risk for Suicide:…](https://www.healthquality.va.gov/guidelines/MH/srb/VADoD-CPG-Suicide-Risk-Provider-Summary-2024_Final_508.pdf) (2024)
- <sub>`psychi-243`, checked by an AI acting as a specialist</sub>

**Which limits on guns and medicines at home for a patient after an overdose or attempt?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Store guns off site and give small supplies / Locked storage held by someone else / Switch to safer drugs with weekly supply
- *It depends on:* method used or considered, guns and storage, drugs dangerous in overdose, others in the home, willingness, need for the medicines
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* VA/DoD: suicide risk assessment and management
- *Documents:* [Clinical Practice Guideline for Assessment and Management of Patients at Risk for Suicide:…](https://www.healthquality.va.gov/guidelines/MH/srb/VADoD-CPG-Suicide-Risk-Provider-Summary-2024_Final_508.pdf) (2024)
- <sub>`psychi-244`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Tardive dyskinesia</b> (4)</summary>

**Treat new face or limb movements as tardive dyskinesia, or look for another cause?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Treat as tardive dyskinesia / Recheck in weeks after a recent drug cut / Refer to neurology and test for other causes
- *It depends on:* months on dopamine-blocking drugs, recent stop or dose cut, tremor or stiffness, family history of Huntington disease, mouth or denture problems, stimulant or anticholinergic use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* APA: schizophrenia; AAN: tardive syndromes
- <sub>`psychi-245`, checked by an AI acting as a specialist</sub>

**Choose valbenazine or deutetrabenazine with liver disease, a long QT or depression?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Valbenazine, reduced dose if needed / Deutetrabenazine when the liver is healthy / Treat depression or drug conflict first / Avoid both and change the antipsychotic
- *It depends on:* liver function, QT interval, current depression or suicidal thoughts, Huntington disease, other drugs that share the enzyme, monoamine oxidase inhibitor use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: valbenazine label; FDA: deutetrabenazine label
- *Documents:* [AUSTEDO XR and AUSTEDO (deutetrabenazine) prescribing information](https://www.accessdata.fda.gov/drugsatfda_docs/label/2025/208082s018,216354s008lbl.pdf) (2025); [INGREZZA (valbenazine) prescribing information](https://www.accessdata.fda.gov/drugsatfda_docs/label/2025/209241s029lbl.pdf) (2025)
- <sub>`psychi-246`, checked by an AI acting as a specialist</sub>

**Offer botulinum toxin or brain stimulation for disabling tardive dystonia?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Botulinum toxin injections / Clozapine or a transporter blocker trial first / Refer for deep brain stimulation
- *It depends on:* body area affected, pain and function, response to transporter blocker or clozapine, psychiatric stability, swallowing risk, surgical fitness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAN: tardive syndromes
- *Documents:* [Updating the recommendations for treatment of tardive syndromes: A systematic review of new…](https://doi.org/10.1016/j.jns.2018.02.010) (2018)
- <sub>`psychi-247`, checked by an AI acting as a specialist</sub>

**Which step for new tardive dyskinesia in a patient who still needs an antipsychotic?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Add valbenazine or deutetrabenazine / Switch to clozapine or a lower-risk drug / Lower dose with relapse watch / Taper an unneeded anticholinergic
- *It depends on:* movement severity score, distress and function, psychiatric stability, current antipsychotic and dose, anticholinergic drugs, age
- *AI:* ● recommends. Today: early research
- *Guidance to check:* APA: schizophrenia; AAN: tardive syndromes
- *Documents:* [Clinical Practice Guideline for the Management of First-Episode Psychosis and Schizophrenia:…](https://www.healthquality.va.gov/guidelines/MH/scz/VA-DoD-CPG-Schizophrenia-Provider-Summary-30_final.pdf) (2023); [Pharmacological and Somatic Treatments for First-Episode Psychosis and Schizophrenia: Synopsis…](https://mirecc.va.gov/visn22/Buchanan_et_al_2025_Pharmacological_and_Somatic_Treatments_for_First-Episode_Psychosis_and_Sz_Synopsis_of_VA_DoD_CPG.pdf) (2025); [Updating the recommendations for treatment of tardive syndromes: A systematic review of new…](https://doi.org/10.1016/j.jns.2018.02.010) (2018)
- <sub>`psychi-069`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Teenage substance use</b> (4)</summary>

**Refer a teenager who uses cannabis often to specialist treatment?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Brief counseling with follow-up / Refer for family-based treatment / Full psychiatric assessment
- *It depends on:* screening score, days used per month, school decline, psychotic symptoms, other drugs, family support
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AAP: substance use screening and brief intervention
- *Documents:* [Clinical Practice Guideline: Assessment and Treatment of Adolescents and Young Adults With…](https://doi.org/10.1016/j.jaac.2025.08.006) (2026)
- <sub>`psychi-062`, checked by an AI acting as a specialist</sub>

**Do a drug test on a teenager at a parent's request without telling the teenager?**

- *When:* Choose tests · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Talk to the teenager alone first / Test with the teenager agreeing / Test now when needed for emergency care
- *It depends on:* confusion or overdose signs now, age and capacity, reason for concern, state consent law, risk of family violence, planned use of the result
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAP: drug testing in children and adolescents
- <sub>`psychi-248`, checked by an AI acting as a specialist</sub>

**Send a teenager with a substance use disorder to residential care or treat at home?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Outpatient family therapy or cognitive behavioral therapy / Intensive outpatient or day program / Residential program / Psychiatric or medical admission
- *It depends on:* overdose or injecting, suicidal thoughts or psychosis, withdrawal risk, failed outpatient care, family support and safety, school attendance
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AACAP: substance use disorders in adolescents; ASAM: levels of care
- *Documents:* [Clinical Practice Guideline: Assessment and Treatment of Adolescents and Young Adults With…](https://doi.org/10.1016/j.jaac.2025.08.006) (2026)
- <sub>`psychi-249`, checked by an AI acting as a specialist</sub>

**Keep a teenager on buprenorphine long term, or taper once stable?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue long term / Slow taper with relapse plan / Move to an injection off-label
- *It depends on:* months stable, fentanyl use, past overdose or relapse, family support, side effects, teenager and parent views
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AACAP: substance use disorders in adolescents; AAP: medicines for opioid use disorder in adolescents
- *Documents:* [Clinical Practice Guideline: Assessment and Treatment of Adolescents and Young Adults With…](https://doi.org/10.1016/j.jaac.2025.08.006) (2026)
- <sub>`psychi-250`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Tobacco use</b> (3)</summary>

**Which stop-smoking medicine for a smoker with serious mental illness?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Varenicline / Combination nicotine replacement / Bupropion / Varenicline plus nicotine patch
- *It depends on:* cigarettes per day, past quit attempts and response, seizure or eating disorder history, psychiatric stability, current psychiatric drugs, readiness to quit
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATS: tobacco dependence treatment in adults; USPSTF: tobacco smoking cessation in adults
- *Documents:* [Tobacco Use Treatment: Synopsis of the 2026 U.S. Department of Veterans Affairs and U.S.…](https://doi.org/10.7326/annals-26-01499) (2026)
- <sub>`psychi-070`, checked by an AI acting as a specialist</sub>

**Change the plan when a patient still smokes after several weeks of varenicline?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Raise the varenicline dose above the label / Add nicotine replacement / Switch to combination nicotine replacement / Extend varenicline with intensive counseling
- *It depends on:* cigarettes per day before and now, doses missed, nausea or sleep problems, weeks taken, kidney function, nicotine products also used
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATS: tobacco dependence treatment in adults
- *Documents:* [Tobacco Use Treatment: Synopsis of the 2026 U.S. Department of Veterans Affairs and U.S.…](https://doi.org/10.7326/annals-26-01499) (2026)
- <sub>`psychi-251`, checked by an AI acting as a specialist</sub>

**Lower the clozapine or olanzapine dose when a patient stops smoking?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Lower dose in steps and check level / Keep dose and check level in a week / Keep dose and watch for side effects
- *It depends on:* cigarettes per day before quitting, drug level, days since last cigarette, sedation or seizure signs, nicotine replacement or vaping only, hospital smoking ban
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: clozapine label
- *Documents:* [CLOZAPINE tablet prescribing information](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=7c748f8a-73ce-4bd3-aa30-9c66657f06ec) (2025)
- <sub>`psychi-071`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Waiting for a psychiatric bed</b> (2)</summary>

**Send a patient to a distant psychiatric bed tonight, or treat here until one is closer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Transfer to the distant bed / Stay with daily psychiatric treatment / Reassess for a crisis unit or home team
- *It depends on:* danger and legal status, medical stability, hours waited, family and clinic ties nearby, age or pregnancy needs, safe transport
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* APA: boarding of psychiatric patients; ACEP: adult psychiatric emergencies
- *Documents:* [Boarding of Mentally Ill Patients in Emergency Departments: American Psychiatric Association…](https://doi.org/10.1176/appi.focus.23022001) (2023)
- <sub>`psychi-268`, draft</sub>

**Who gets the next open inpatient psychiatric bed?**

- *When:* Choose treatment · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* offer the bed to this patient / hold it for a higher-risk patient / offer a crisis unit or day program instead
- *It depends on:* danger to self or others, current setting and its safety, hours waited, medical needs the unit can manage, legal status, fit with the unit's patients today
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* APA: boarding of psychiatric patients in emergency departments
- *Documents:* [Boarding of Mentally Ill Patients in Emergency Departments: American Psychiatric Association…](https://doi.org/10.1176/appi.focus.23022001) (2023)
- <sub>`psychi-276`, draft</sub>

</details>

<details>
<summary><b>Xylazine and adulterants</b> (1)</summary>

**Admit a person using fentanyl with xylazine for a deep or spreading skin wound?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Outpatient wound care with opioid treatment / Admit for antibiotics, surgical review and withdrawal care / Same-day surgical assessment for dead tissue or bone infection
- *It depends on:* exposed tendon or bone, fever or spreading redness, ability to do daily wound care, housing, opioid treatment status, past leaving against advice
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`psychi-252`, checked by an AI acting as a specialist</sub>

</details>

## Documents behind this page

200 of 310 decisions name a document. When one of these changes, the decisions that use it need another look.

<details>
<summary>See all 93 documents</summary>

| Document | From | Decisions | How far AI read it |
| :--- | :--- | ---: | :--- |
| [Canadian Network for Mood and Anxiety Treatments (CANMAT) 2023 Update on Clinical Guidelines for Management of Major Depressive Disorder in Adults: Réseau canadien pour les traitements de l'humeur et de l'anxiété (CANMAT) 2023 : Mise à jour des lignes directrices cliniques pour la prise en charge du trouble dépressif majeur chez les adultes](https://doi.org/10.1177/07067437241245384) (2024) | CANMAT | 20 | AI opened the full text |
| [CLOZAPINE tablet prescribing information](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=7c748f8a-73ce-4bd3-aa30-9c66657f06ec) (2025) | FDA | 12 | AI opened the full text |
| [Clinical Practice Guideline for the Management of First-Episode Psychosis and Schizophrenia: Provider Summary](https://www.healthquality.va.gov/guidelines/MH/scz/VA-DoD-CPG-Schizophrenia-Provider-Summary-30_final.pdf) (2023) | VA/DoD | 12 | AI opened the full text |
| [Canadian Network for Mood and Anxiety Treatments 2024 Clinical Practice Guideline for the Management of Perinatal Mood, Anxiety, and Related Disorders: Guide de pratique 2024 du Canadian Network for Mood and Anxiety Treatments pour le traitement des troubles de l'humeur, des troubles anxieux et des troubles connexes périnatals](https://doi.org/10.1177/07067437241303031) (2025) | CANMAT | 9 | AI opened the full text |
| [Pharmacological and Somatic Treatments for First-Episode Psychosis and Schizophrenia: Synopsis of the VA/DoD Guidelines](https://mirecc.va.gov/visn22/Buchanan_et_al_2025_Pharmacological_and_Somatic_Treatments_for_First-Episode_Psychosis_and_Sz_Synopsis_of_VA_DoD_CPG.pdf) (2025) | VA/DoD | 9 | AI opened the full text |
| [The ASAM National Practice Guideline for the Treatment of Opioid Use Disorder: 2020 Focused Update](https://doi.org/10.1097/adm.0000000000000633) (2020) | ASAM | 8 | AI saw it only in search results |
| [VA/DoD Clinical Practice Guideline for the Management of Bipolar Disorder: Quick Reference Guide](https://www.healthquality.va.gov/guidelines/MH/bd/VA-DoD-CPG-BD-Quick-Reference-GuideFinal508.pdf) (2023) | VA/DoD | 8 | AI opened the full text |
| [Treatment and Management of Mental Health Conditions During Pregnancy and Postpartum: ACOG Clinical Practice Guideline No. 5](https://doi.org/10.1097/aog.0000000000005202) (2023) | ACOG | 7 | AI read the summary |
| [Catatonia: American Psychiatric Association Resource Document](https://doi.org/10.1016/j.jaclp.2025.05.001) (2025) | APA | 6 | AI read the summary |
| [The ASAM/AAAP Clinical Practice Guideline on the Management of Stimulant Use Disorder](https://doi.org/10.1097/adm.0000000000001299) (2024) | ASAM/AAAP | 6 | AI opened the full text |
| [Canadian Network for Mood and Anxiety Treatments (CANMAT) and International Society for Bipolar Disorders (ISBD) 2018 guidelines for the management of patients with bipolar disorder](https://doi.org/10.1111/bdi.12609) (2018) | CANMAT/ISBD | 5 | AI read the summary |
| [Canadian clinical practice guidelines for the management of anxiety, posttraumatic stress and obsessive-compulsive disorders](https://doi.org/10.1186/1471-244x-14-s1-s1) (2014) | Anxiety Disorders Association of Canada | 5 | AI read the summary |
| [Canadian guideline for the clinical management of high-risk drinking and alcohol use disorder](https://doi.org/10.1503/cmaj.230715) (2023) | CRISM (Canada) | 5 | AI opened the full text |
| [Clinical Practice Guideline for Assessment and Management of Patients at Risk for Suicide: Provider Summary](https://www.healthquality.va.gov/guidelines/MH/srb/VADoD-CPG-Suicide-Risk-Provider-Summary-2024_Final_508.pdf) (2024) | VA/DoD | 5 | AI opened the full text |
| [The Management of Posttraumatic Stress Disorder and Acute Stress Disorder: Synopsis of the 2023 U.S. Department of Veterans Affairs and U.S. Department of Defense Clinical Practice Guideline](https://doi.org/10.7326/m23-2757) (2024) | VA/DoD | 5 | AI read the summary |
| [2025 National Guidelines for a Behavioral Health Coordinated System of Crisis Care](https://library.samhsa.gov/sites/default/files/national-guidelines-crisis-care-pep24-01-037.pdf) (2025) | SAMHSA | 4 | AI saw it only in search results |
| [Clinical Practice Guideline for the Assessment and Treatment of Children and Adolescents With Major and Persistent Depressive Disorders](https://doi.org/10.1016/j.jaac.2022.10.001) (2023) | AACAP | 4 | AI read the summary |
| [Clinical Practice Guideline for the Diagnosis, Evaluation, and Treatment of Attention-Deficit/Hyperactivity Disorder in Children and Adolescents](https://doi.org/10.1542/peds.2019-2528) (2019) | AAP | 4 | AI read the summary |
| [Joint Clinical Practice Guideline on Benzodiazepine Tapering: Considerations When Risks Outweigh Benefits](https://doi.org/10.1007/s11606-025-09499-2) (2025) | ASAM and nine partner societies | 4 | AI opened the full text |
| [The ASAM Clinical Practice Guideline on Alcohol Withdrawal Management](https://doi.org/10.1097/adm.0000000000000668) (2020) | ASAM | 4 | AI saw it only in search results |
| [The American Psychiatric Association Practice Guideline for the Treatment of Patients With Eating Disorders](https://doi.org/10.1176/appi.ajp.23180001) (2023) | APA | 4 | AI opened the full text |
| [The American Psychiatric Association Practice Guideline for the Treatment of Patients With Schizophrenia](https://doi.org/10.1176/appi.ajp.2020.177901) (2020) | APA | 4 | AI saw it only in search results |
| [ASAM Clinical Considerations: Buprenorphine Treatment of Opioid Use Disorder for Individuals Using High-potency Synthetic Opioids](https://doi.org/10.1097/adm.0000000000001202) (2023) | ASAM | 3 | AI read the summary |
| [Absolute neutrophil count and adverse drug reaction monitoring during clozapine treatment: consensus guidelines from a global Delphi panel](https://doi.org/10.1016/s2215-0366%2825%2900098-7) (2026) | Global Delphi panel | 3 | AI read the summary |
| [Boarding of Mentally Ill Patients in Emergency Departments: American Psychiatric Association Resource Document](https://doi.org/10.1176/appi.focus.23022001) (2023) | APA | 3 | AI saw it only in search results |
| [Canadian Network for Mood and Anxiety Treatments (CANMAT) and International College of Obsessive-Compulsive Spectrum Disorders (ICOCS) 2025 international guidelines for the management of patients with obsessive-compulsive disorder](https://doi.org/10.1016/j.jpsychires.2025.12.039) (2026) | CANMAT/ICOCS | 3 | AI read the summary |
| [Clinical Practice Guideline for the Assessment and Treatment of Children and Adolescents With Anxiety Disorders](https://doi.org/10.1016/j.jaac.2020.05.005) (2020) | AACAP | 3 | AI read the summary |
| [Clinical Practice Guideline: Assessment and Treatment of Adolescents and Young Adults With Substance Use Disorders and Problematic Substance Use (Excluding Tobacco)](https://doi.org/10.1016/j.jaac.2025.08.006) (2026) | AACAP | 3 | AI read the summary |
| [Management of Premenstrual Disorders: ACOG Clinical Practice Guideline No. 7](https://doi.org/10.1097/aog.0000000000005426) (2023) | ACOG | 3 | AI read the summary |
| [Screening and Diagnosis of Mental Health Conditions During Pregnancy and Postpartum: ACOG Clinical Practice Guideline No. 4](https://doi.org/10.1097/aog.0000000000005200) (2023) | ACOG | 3 | AI read the summary |
| [The American Psychiatric Association Practice Guideline for the Treatment of Patients With Borderline Personality Disorder](https://doi.org/10.1176/appi.ajp.24181010) (2024) | APA | 3 | AI saw it only in search results |
| [The Management of Major Depressive Disorder: Synopsis of the 2022 U.S. Department of Veterans Affairs and U.S. Department of Defense Clinical Practice Guideline](https://doi.org/10.7326/m22-1603) (2022) | VA/DoD | 3 | AI read the summary |
| [2026 in Review: FDA Approvals, Practice Guidelines, and Label Changes in Psychiatry](https://psychopharmacologyinstitute.com/publication/2026-in-review-fda-approvals-practice-guidelines-and-label-changes-in-psychiatry/) (2026) | Psychopharmacology Institute | 2 | AI opened the full text |
| [Clinical Policy: Critical Issues in the Diagnosis and Management of the Adult Psychiatric Patient in the Emergency Department](https://doi.org/10.1016/j.annemergmed.2017.01.036) (2017) | ACEP | 2 | AI saw it only in search results |
| [Clinical Policy: Critical Issues in the Evaluation and Management of Adult Out-of-Hospital or Emergency Department Patients Presenting With Severe Agitation: Approved by the ACEP Board of Directors, October 6, 2023](https://doi.org/10.1016/j.annemergmed.2023.09.010) (2024) | ACEP | 2 | AI saw it only in search results |
| [Consensus recommendations for the diagnosis and management of delusional infestation: A Delphi study](https://doi.org/10.1111/jdv.70502) (2026) | European Society for Dermatology and Psychiatry | 2 | AI read the summary |
| [Ketamine/Esketamine in Clinical Practice: Areas of Consensus and Nonconsensus from an American Society of Clinical Psychopharmacology (ASCP) Delphi Panel Task Force](https://doi.org/10.4088/jcp.26cs16585) (2026) | ASCP | 2 | AI read the summary |
| [Lithium effects on renal functioning: an expert opinion and management algorithm](https://doi.org/10.1186/s40345-026-00423-z) (2026) | IGSLi/ISBD experts | 2 | AI read the summary |
| [Management of opioid use disorder: 2024 update to the national clinical practice guideline](https://doi.org/10.1503/cmaj.241173) (2024) | CRISM (Canada) | 2 | AI opened the full text |
| [Medical Management of Restrictive Eating Disorders in Adolescents and Young Adults](https://doi.org/10.1016/j.jadohealth.2022.08.006) (2022) | SAHM | 2 | AI opened the full text |
| [Multidisciplinary consensus on prevention, screening and monitoring of clozapine-associated myocarditis and clozapine rechallenge after myocarditis](https://doi.org/10.1192/bjp.2025.89) (2026) | International Delphi panel | 2 | AI opened the full text |
| [Recommendations for a Pediatric Catatonia Clinical Pathway in Acute Medical Care Settings: A Delphi Consensus Study](https://doi.org/10.1016/j.jaclp.2026.03.007) (2026) | North American expert panel | 2 | AI read the summary |
| [Tobacco Use Treatment: Synopsis of the 2026 U.S. Department of Veterans Affairs and U.S. Department of Defense Clinical Practice Guideline](https://doi.org/10.7326/annals-26-01499) (2026) | VA/DoD | 2 | AI read the summary |
| [Updates to American Psychiatric Nurses Association: Seclusion and Restraint Position Statement and Standards of Practice](https://doi.org/10.1177/10783903231184200) (2024) | APNA | 2 | AI read the summary |
| [Updating the recommendations for treatment of tardive syndromes: A systematic review of new evidence and practical treatment algorithm](https://doi.org/10.1016/j.jns.2018.02.010) (2018) | International panel | 2 | AI read the summary |
| [ZYPREXA RELPREVV (olanzapine) prescribing information](https://www.accessdata.fda.gov/drugsatfda_docs/label/2026/022173s043lbl022173s040lbl.pdf) (2026) | FDA | 2 | AI saw it only in search results |
| [42 CFR Part 8 Final Rule - Frequently Asked Questions](https://www.samhsa.gov/substance-use/treatment/opioid-treatment-program/42-cfr-part-8/faqs) (2024) | SAMHSA | 1 | AI saw it only in search results |
| [A Global Delphi-Based Expert Consensus on Relapse Prevention Strategies Following Successful Electroconvulsive Therapy for Major Depressive Disorder](https://doi.org/10.1176/appi.ajp.20250641) (2026) | International expert panel | 1 | AI read the summary |
| [ACG Clinical Guideline: Alcohol-Associated Liver Disease](https://doi.org/10.14309/ajg.0000000000002572) (2024) | ACG | 1 | AI opened the full text |
| [AUSTEDO XR and AUSTEDO (deutetrabenazine) prescribing information](https://www.accessdata.fda.gov/drugsatfda_docs/label/2025/208082s018,216354s008lbl.pdf) (2025) | FDA | 1 | AI saw it only in search results |
| [Adult Psychiatric Emergencies policy statement](https://acep.org/patient-care/policy-statements/adult-psychiatric-emergencies) (2023) | ACEP | 1 | AI saw it only in search results |
| [Assessment and Management of Concurrent Substance Use in Patients Receiving Repetitive Transcranial Magnetic Stimulation for Depressive, Obsessive-Compulsive, Psychotic, and Trauma-Related Disorders: A Delphi Consensus Study and Guideline](https://doi.org/10.1176/appi.ajp.20240403) (2025) | International expert panel | 1 | AI read the summary |
| [CDC Clinical Practice Guideline for Prescribing Opioids for Pain - United States, 2022](https://doi.org/10.15585/mmwr.rr7103a1) (2022) | CDC | 1 | AI opened the full text |
| [COBENFY (xanomeline and trospium chloride) prescribing information](https://www.accessdata.fda.gov/drugsatfda_docs/label/2026/216158Orig1s005lbl.pdf) (2026) | FDA | 1 | AI opened the full text |
| [Caregiver-fabricated illness in a child: a manifestation of child maltreatment](https://doi.org/10.1542/peds.2013-2045) (2013) | AAP | 1 | AI read the summary |
| [DEA puts kratom products on Schedule I](https://www.epocrates.com/online/article/dea-puts-kratom-products-on-schedule-i) (2026) | HHS, reported by epocrates | 1 | AI saw it only in search results |
| [Defining Treatment-Resistant Bipolar Depression: Recommendations From the ISBD Task Force](https://doi.org/10.1111/bdi.70048) (2025) | ISBD | 1 | AI read the summary |
| [Development and Validation of a Nonremission Risk Prediction Model in First-Episode Psychosis: An Analysis of 2 Longitudinal Studies.](https://doi.org/10.1093/schizbullopen/sgab041) (2021) | First-episode psychosis cohort authors, England | 1 | AI read the summary |
| [Development and external validation of an admission risk prediction model after treatment from early intervention in psychosis services.](https://doi.org/10.1038/s41398-020-01172-y) (2021) | Early intervention cohort authors, England | 1 | AI read the summary |
| [Development and validation of a risk calculator for major mood disorders among the offspring of bipolar parents using information collected in routine clinical practice.](https://doi.org/10.1016/j.eclinm.2021.101083) (2021) | Canadian and Swiss high-risk offspring cohort authors | 1 | AI read the summary |
| [FDA Approves Centanafadine for ADHD in Children, Adolescents, and Adults](https://www.psychiatrictimes.com/view/fda-approves-centanafadine-for-adhd-in-children-adolescents-and-adults) (2026) | FDA, reported by Psychiatric Times | 1 | AI saw it only in search results |
| [FDA Drug Safety Communication: Revised recommendations for Celexa (citalopram hydrobromide) related to a potential risk of abnormal heart rhythms with high doses](https://www.fda.gov/drugs/drugsafety/ucm297391.htm) (2012) | FDA | 1 | AI saw it only in search results |
| [FDA removes risk evaluation and mitigation strategy (REMS) program for the antipsychotic drug Clozapine](https://www.fda.gov/drugs/drug-safety-communications/fda-removes-risk-evaluation-and-mitigation-strategy-rems-program-antipsychotic-drug-clozapine) (2025) | FDA | 1 | AI opened the full text |
| [FDA will decide next year whether to approve the first psychedelic medicine for depression](https://pbs.org/newshour/health/fda-will-decide-next-year-whether-to-approve-the-first-psychedelic-medicine-for-depression) (2026) | AP, on PBS News | 1 | AI saw it only in search results |
| [Guidelines for Reasonable and Appropriate Care in the Emergency Department (GRACE-4): Alcohol use disorder and cannabinoid hyperemesis syndrome management in the emergency department](https://doi.org/10.1111/acem.14911) (2024) | SAEM | 1 | AI read the summary |
| [INGREZZA (valbenazine) prescribing information](https://www.accessdata.fda.gov/drugsatfda_docs/label/2025/209241s029lbl.pdf) (2025) | FDA | 1 | AI saw it only in search results |
| [Identification, Evaluation, and Management of Children With Autism Spectrum Disorder](https://doi.org/10.1542/peds.2019-3447) (2020) | AAP | 1 | AI read the summary |
| [Light therapy for bipolar disorders: Clinical recommendations from the international society for bipolar disorders (ISBD) Chronobiology and Chronotherapy Task Force](https://doi.org/10.1080/19585969.2025.2533806) (2025) | ISBD | 1 | AI read the summary |
| [Lithium, Electroconvulsive Therapy and Cognition: A Systematic Review and Meta-Analysis](https://doi.org/10.1111/acps.70095) (2026) | Research review | 1 | AI read the summary |
| [Management of Anxiety and Depression in Adult Survivors of Cancer: ASCO Guideline Update](https://doi.org/10.1200/jco.23.00293) (2023) | ASCO | 1 | AI read the summary |
| [Management of Functional Seizures Practice Guideline Executive Summary: Report of the AAN Guidelines Subcommittee](https://doi.org/10.1212/wnl.0000000000214466) (2026) | AAN | 1 | AI read the summary |
| [Metformin for the Prevention of Antipsychotic-Induced Weight Gain: Guideline Development and Consensus Validation](https://doi.org/10.1093/schbul/sbae205) (2025) | International panel | 1 | AI read the summary |
| [Morning Rounds: October 5-12](https://www.psychiatrictimes.com/view/morning-rounds-october-5-12) (2026) | Psychiatric Times | 1 | AI opened the full text |
| [Pediatric Acute-Onset Neuropsychiatric Syndrome (PANS): Clinical Report](https://doi.org/10.1542/peds.2024-070334) (2025) | AAP | 1 | AI saw it only in search results |
| [Practice Parameter for the Assessment and Treatment of Psychiatric Disorders in Children and Adolescents With Intellectual Disability (Intellectual Developmental Disorder)](https://doi.org/10.1016/j.jaac.2019.11.018) (2020) | AACAP | 1 | AI read the summary |
| [Practice guideline recommendations summary: Treatment of tics in people with Tourette syndrome and chronic tic disorders](https://doi.org/10.1212/wnl.0000000000007466) (2019) | AAN | 1 | AI read the summary |
| [Practice guideline: Treatment for insomnia and disrupted sleep behavior in children and adolescents with autism spectrum disorder: Report of the Guideline Development, Dissemination, and Implementation Subcommittee of the American Academy of Neurology](https://doi.org/10.1212/wnl.0000000000009033) (2020) | AAN | 1 | AI read the summary |
| [Predicting early psychiatric readmission with natural language processing of narrative discharge summaries.](https://doi.org/10.1038/tp.2015.182) (2016) | Inpatient depression record study authors | 1 | AI read the summary |
| [Predicting suicide risk in 137,112 people with severe mental illness in Finland: external validation of the Oxford Mental Illness and Suicide tool (OxMIS).](https://doi.org/10.1038/s41398-023-02422-5) (2023) | OxMIS Finland validation authors | 1 | AI read the summary |
| [Prediction of individuals at high risk of chronic kidney disease during treatment with lithium for bipolar disorder.](https://doi.org/10.1186/s12916-021-01964-z) (2021) | UK primary care record study authors | 1 | AI read the summary |
| [Psychosocial Management of First-Episode Psychosis and Schizophrenia: Synopsis of the US Department of Veterans Affairs and US Department of Defense Clinical Practice Guidelines](https://doi.org/10.1093/schbul/sbaf035) (2025) | VA/DoD | 1 | AI read the summary |
| [Schedules of Controlled Substances: Temporary Placement of 7-Hydroxymitragynine and Mitragynine (title cut in search result)](https://www.federalregister.gov/documents/2026/10/14/2026-20943/schedules-of-controlled-substances-temporary-placement-of-7--hydroxymitragynine-and-mitragynine) (2026) | DEA | 1 | AI saw it only in search results |
| [Screening for Anxiety Disorders in Adults: US Preventive Services Task Force Recommendation Statement](https://doi.org/10.1001/jama.2023.9301) (2023) | USPSTF | 1 | AI read the summary |
| [Screening for Depression and Suicide Risk in Children and Adolescents: US Preventive Services Task Force Recommendation Statement](https://doi.org/10.1001/jama.2022.16946) (2022) | USPSTF | 1 | AI read the summary |
| [Stereotactic Radiosurgery Capsulotomy for Intractable Severe Obsessive-Compulsive Disorder: A Systematic Review, Meta-Analysis, and International Stereotactic Radiosurgery Society Practice Guidelines](https://doi.org/10.1227/neu.0000000000003842) (2026) | ISRS | 1 | AI read the summary |
| [Suicide and Suicide Risk in Adolescents](https://doi.org/10.1542/peds.2023-064800) (2024) | AAP | 1 | AI read the summary |
| [Telehealth Stimulant Prescribing Survives the DEA's Final Rule, With New Hoops for Psychiatry](https://www.psychiatrictimes.com/view/telehealth-stimulant-prescribing-survives-the-deas-final-rule-with-new-hoops-for-psychiatry) (2026) | DEA, reported by Psychiatric Times | 1 | AI saw it only in search results |
| [Terminal anorexia nervosa cannot currently be identified.](https://doi.org/10.1002/eat.23957) (2023) | Eating disorder review author | 1 | AI read the summary |
| [The 2018 ISHLT/APM/AST/ICCAC/STSW Recommendations for the Psychosocial Evaluation of Adult Cardiothoracic Transplant Candidates and Candidates for Long-term Mechanical Circulatory Support](https://doi.org/10.1016/j.psym.2018.04.003) (2018) | ISHLT/APM/AST/ICCAC/STSW | 1 | AI read the summary |
| [The psychosis metabolic risk calculator (PsyMetRiC) for young people with psychosis: International external validation and site-specific recalibration in two independent European samples.](https://doi.org/10.1016/j.lanepe.2022.100493) (2022) | PsyMetRiC authors | 1 | AI read the summary |
| [Towards a Safe and Effective Lithium Therapeutic Range for Older Adults With Bipolar Disorder: An ISBD Task Force Systematic Review](https://doi.org/10.1111/bdi.70151) (2026) | ISBD | 1 | AI read the summary |
| [Trichotillomania and its treatment: an updated review and recommendations](https://doi.org/10.1080/14737175.2025.2557395) (2025) | Research review | 1 | AI read the summary |
| [Violence risk assessment instruments in forensic psychiatric populations: a systematic review and meta-analysis.](https://doi.org/10.1016/S2215-0366%2823%2900256-0) (2023) | Forensic risk tool review authors | 1 | AI read the summary |

</details>

## Shared with other specialties

These decisions come up here too. Each is kept once, on the page of the specialty that usually makes it.

- Continue or taper an opioid and a benzodiazepine that a patient takes together? ([Anesthesia and pain](anesthesia-and-pain.md))
- Which calming medicine for a severely agitated child or teenager? ([Emergency medicine](emergency-medicine.md))
- Is new confusion delirium, dementia, or both? ([Geriatrics and palliative care](geriatrics-and-palliative-care.md))
- Which drug for Alzheimer agitation when non-drug care is not enough? ([Geriatrics and palliative care](geriatrics-and-palliative-care.md))
- Treat tics now, or teach and watch? ([Neurology and stroke](neurology-and-stroke.md))
- Which treatment for moderate or severe depression in the weeks after birth? ([Obstetrics and gynecology](obstetrics-and-gynecology.md))
- Diagnose autism in primary care now, or refer a child aged 18 to 72 months to a specialist? ([Pediatrics and newborn care](pediatrics-and-newborn-care.md))
- Operate on a cosmetic surgery patient who screens positive for body dysmorphic disorder? ([Plastic surgery and burns](plastic-surgery-and-burns.md))
- Add medicine to counseling for a teenager who vapes nicotine every day? ([Primary care and prevention](primary-care-and-prevention.md))
- Ask every adult about drug use, or only when a clue appears? ([Primary care and prevention](primary-care-and-prevention.md))
- Give brief advice, assess for alcohol use disorder or start treatment after a positive alcohol screen? ([Primary care and prevention](primary-care-and-prevention.md))
- Give every adult a depression questionnaire, or ask only when clues appear? ([Primary care and prevention](primary-care-and-prevention.md))
- Refer a well pregnant patient for counseling because her risk of depression is high? ([Primary care and prevention](primary-care-and-prevention.md))
- Start quit-smoking medicine in a person who is not ready to stop? ([Primary care and prevention](primary-care-and-prevention.md))
- Treat sudden vomiting and high blood pressure after fentanyl use as medetomidine withdrawal? ([Toxicology and poisoning](toxicology-and-poisoning.md))
