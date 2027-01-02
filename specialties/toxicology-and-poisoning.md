# Toxicology and poisoning

[← Public health, travel and occupational medicine](public-health-travel-and-occupational-medicine.md) · [All specialties](README.md) · [Cardiology →](cardiology.md)

[Studies, code and data for this specialty](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/library/landscape/specialties/toxicology-and-poisoning.md)

**316 decisions across 82 clinical problems.** Open a problem to see its decisions, in order of care.

■ AI acts, a clinician checks samples: 0 · ● AI recommends, the clinician decides: 69 · ▲ AI informs, the clinician decides: 247

AI might help with 299 of these. The other 17 rest on human judgment.

> **Research only. No clinician has reviewed it. Never use it for patient care.** AI wrote it. Each decision says how far it has been checked.

<details>
<summary><b>Acetaminophen poisoning</b> (13)</summary>

**Send a caller reporting an acetaminophen dosing error to hospital, or monitor at home?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* refer to emergency department / home monitoring with callback / no follow-up needed
- *It depends on:* exposure pattern, time elapsed, symptoms, intent, age and weight, liver risk factors
- *AI:* ● recommends. Today: early research
- *Guidance to check:* America's Poison Centers: out-of-hospital acetaminophen exposure
- *Documents:* [Acetaminophen poisoning: an evidence-based consensus guideline for out-of-hospital management](https://doi.org/10.1080/15563650500394571) (2006); [Management of Acetaminophen Poisoning in the US and Canada: A Consensus Statement](https://doi.org/10.1001/jamanetworkopen.2023.27739) (2023)
- <sub>`toxico-001`, checked by an AI acting as a specialist</sub>

**Take a second acetaminophen level when the first falls below the treatment line?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* repeat the level after some hours / no treatment and no repeat / start acetylcysteine and repeat
- *It depends on:* slow-release product, opioid or anticholinergic taken too, time of first level, amount, symptoms
- *AI:* ● recommends. Today: early research
- *Guidance to check:* America's Poison Centers/ACMT: acetaminophen poisoning consensus
- *Documents:* [Management of Acetaminophen Poisoning in the US and Canada: A Consensus Statement](https://doi.org/10.1001/jamanetworkopen.2023.27739) (2023)
- <sub>`toxico-069`, checked by an AI acting as a specialist</sub>

**Draw the acetaminophen level now, or wait until it can be interpreted?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Draw now only / Wait for the set time / Draw now and again at the set time
- *It depends on:* time of swallowing, certainty of that time, staggered doses, slow-release product, symptoms, delay before treatment
- *AI:* ● recommends. Today: early research
- *Guidance to check:* America's Poison Centers: acetaminophen poisoning
- *Documents:* [Management of Acetaminophen Poisoning in the US and Canada: A Consensus Statement](https://doi.org/10.1001/jamanetworkopen.2023.27739) (2023)
- <sub>`toxico-278`, draft</sub>

**Rely on the treatment nomogram for this acetaminophen level, or treat or retest without it?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* use the nomogram / repeat the level / treat without the nomogram
- *It depends on:* certainty of ingestion time, single or repeated intake, slow-release product, co-ingested drugs, liver enzymes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACMT: acetaminophen poisoning consensus; America's Poison Centers: acetaminophen poisoning consensus
- *Documents:* [Management of Acetaminophen Poisoning in the US and Canada: A Consensus Statement](https://doi.org/10.1001/jamanetworkopen.2023.27739) (2023)
- <sub>`toxico-002`, checked by an AI acting as a specialist</sub>

**Refer a patient with acetaminophen liver failure to a transplant center tonight?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* transfer now / call the center and recheck in hours / continue local care
- *It depends on:* blood pH, lactate, INR trend, creatinine, encephalopathy grade, phosphate
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACG: acute liver failure; AASLD: acute liver failure
- *Documents:* [Acute Liver Failure Guidelines](https://doi.org/10.14309/ajg.0000000000002340) (2023); [Management of Acetaminophen Poisoning in the US and Canada: A Consensus Statement](https://doi.org/10.1001/jamanetworkopen.2023.27739) (2023)
- <sub>`toxico-003`, checked by an AI acting as a specialist</sub>

**Give acetylcysteine after repeated excess acetaminophen use over several days?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* start acetylcysteine / repeat blood tests and hold / stop acetaminophen only
- *It depends on:* acetaminophen level, liver enzymes, symptoms, alcohol use, fasting, age
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACMT: acetaminophen poisoning consensus; America's Poison Centers: acetaminophen poisoning consensus
- *Documents:* [Management of Acetaminophen Poisoning in the US and Canada: A Consensus Statement](https://doi.org/10.1001/jamanetworkopen.2023.27739) (2023)
- <sub>`toxico-004`, checked by an AI acting as a specialist</sub>

**Start acetylcysteine sooner in pregnancy than the usual treatment line advises?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* usual treatment line plus obstetric review / start at once plus obstetric review / repeat level then decide
- *It depends on:* level against time, week of pregnancy, time since ingestion, liver enzymes, vomiting, fetal status
- *AI:* ● recommends. Today: early research
- *Guidance to check:* America's Poison Centers/ACMT: acetaminophen poisoning consensus
- *Documents:* [Management of Acetaminophen Poisoning in the US and Canada: A Consensus Statement](https://doi.org/10.1001/jamanetworkopen.2023.27739) (2023)
- <sub>`toxico-070`, checked by an AI acting as a specialist</sub>

**Give acetylcysteine by mouth or by vein?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* By mouth / By vein / Start by vein and switch to mouth
- *It depends on:* vomiting, liver failure signs, pregnancy, asthma or past reaction, vein access, expected length of stay
- *AI:* ● recommends. Today: early research
- *Guidance to check:* America's Poison Centers: acetaminophen poisoning
- *Documents:* [Management of Acetaminophen Poisoning in the US and Canada: A Consensus Statement](https://doi.org/10.1001/jamanetworkopen.2023.27739) (2023)
- <sub>`toxico-312`, draft</sub>

**Escalate beyond standard acetylcysteine in a very large acetaminophen overdose?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* standard regimen / higher acetylcysteine dosing alone / higher dosing plus fomepizole / higher dosing, fomepizole and dialysis
- *It depends on:* acetaminophen level against time, amount taken, acidosis and lactate, mental state, kidney function, slow-release product
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* America's Poison Centers/ACMT: acetaminophen poisoning consensus; EXTRIP: acetaminophen
- *Documents:* [Management of Acetaminophen Poisoning in the US and Canada: A Consensus Statement](https://doi.org/10.1001/jamanetworkopen.2023.27739) (2023); [Extracorporeal treatment for acetaminophen poisoning: recommendations from the EXTRIP workgroup](https://doi.org/10.3109/15563650.2014.946994) (2014); [Clinical impact of fomepizole as an adjunct therapy in high-risk acetaminophen overdose](https://doi.org/10.1016/j.ajem.2026.03.014) (2026)
- <sub>`toxico-005`, checked by an AI acting as a specialist</sub>

**Use a shorter acetylcysteine course in a low-risk acetaminophen overdose?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* standard full course / shorter course with blood tests before stopping / standard course stopped early after normal tests
- *It depends on:* amount taken, time to treatment, liver enzymes at start, repeat level and enzymes, single or repeated intake
- *AI:* ● recommends. Today: early research
- *Guidance to check:* America's Poison Centers/ACMT: acetaminophen poisoning consensus
- *Documents:* [Management of Acetaminophen Poisoning in the US and Canada: A Consensus Statement](https://doi.org/10.1001/jamanetworkopen.2023.27739) (2023); [A non-inferiority randomised controlled trial of a shorter acetylcysteine regimen for…](https://doi.org/10.1016/j.jhep.2025.05.008) (2025); [Early Cessation of Acetylcysteine Treatment After Paracetamol Overdose (NACSTOP 2): A…](https://doi.org/10.5694/mja2.70114) (2026)
- <sub>`toxico-071`, checked by an AI acting as a specialist</sub>

**Which fix when an acetylcysteine bag ran late, stopped or ran too fast?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Resume at the planned rate / Recalculate the remaining dose / Pause and call the poison center
- *It depends on:* minutes lost or dose given in error, which bag, liver tests, drug level, patient weight, reaction signs
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* ISMP: infusion safety; America's Poison Centers: acetaminophen poisoning
- <sub>`toxico-309`, draft</sub>

**Restart acetylcysteine after flushing, hives or wheeze during the infusion?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* pause, treat and restart slower / keep running with an antihistamine for flushing only / switch to oral acetylcysteine
- *It depends on:* breathing and blood pressure, asthma, infusion stage, time since overdose, liver risk, able to swallow
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* America's Poison Centers/ACMT: acetaminophen poisoning consensus
- *Documents:* [Management of Acetaminophen Poisoning in the US and Canada: A Consensus Statement](https://doi.org/10.1001/jamanetworkopen.2023.27739) (2023)
- <sub>`toxico-072`, checked by an AI acting as a specialist</sub>

**Stop acetylcysteine at the end of the protocol, or keep it running?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* stop now / continue and repeat blood tests / continue and call a liver center
- *It depends on:* acetaminophen level, liver enzyme trend, INR, mental state, creatinine, symptoms
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACMT: duration of intravenous acetylcysteine
- *Documents:* [Management of Acetaminophen Poisoning in the US and Canada: A Consensus Statement](https://doi.org/10.1001/jamanetworkopen.2023.27739) (2023); [ACMT Position Statement: Duration of Intravenous Acetylcysteine Therapy Following…](https://doi.org/10.1007/s13181-016-0542-z) (2017)
- <sub>`toxico-006`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Alcohol withdrawal</b> (4)</summary>

**Treat hallucinations with clear thinking as withdrawal, or as delirium tremens or psychosis?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* benzodiazepine or phenobarbital with ward watch / ICU care for delirium tremens / psychiatric review plus withdrawal care
- *It depends on:* orientation and attention, fever and heart rate, hours since last drink, past psychosis, other drugs, infection signs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASAM: alcohol withdrawal management
- *Documents:* [The ASAM Clinical Practice Guideline on Alcohol Withdrawal Management](https://doi.org/10.1097/adm.0000000000000668) (2020)
- <sub>`toxico-073`, checked by an AI acting as a specialist</sub>

**Give treatment-dose thiamine for possible Wernicke encephalopathy, or preventive doses only?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* treatment-dose intravenous thiamine / preventive thiamine
- *It depends on:* eye movements, gait, confusion, poor nutrition, vomiting, past bariatric surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASAM: alcohol withdrawal management
- *Documents:* [The ASAM Clinical Practice Guideline on Alcohol Withdrawal Management](https://doi.org/10.1097/adm.0000000000000668) (2020)
- <sub>`toxico-008`, checked by an AI acting as a specialist</sub>

**Use phenobarbital or a benzodiazepine for moderate to severe alcohol withdrawal?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* benzodiazepine / phenobarbital plus benzodiazepine / phenobarbital alone
- *It depends on:* withdrawal severity, admission planned or not, past severe withdrawal, liver disease, breathing risk, sedatives already given
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASAM: alcohol withdrawal management; SAEM: alcohol withdrawal in the emergency department
- *Documents:* [Guidelines for Reasonable and Appropriate Care in the Emergency Department (GRACE-4): Alcohol…](https://doi.org/10.1111/acem.14911) (2024); [The ASAM Clinical Practice Guideline on Alcohol Withdrawal Management](https://doi.org/10.1097/adm.0000000000000668) (2020)
- <sub>`toxico-007`, checked by an AI acting as a specialist</sub>

**Dose by withdrawal score in a patient who is septic, confused or cannot talk?**

- *When:* Monitor · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* observer-rated sedation scale / scheduled doses with bedside review / expert review with move to ICU
- *It depends on:* ability to answer, fever or infection, heart drugs, brain injury, sedation level, drinking history
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASAM: alcohol withdrawal management
- *Documents:* [The ASAM Clinical Practice Guideline on Alcohol Withdrawal Management](https://doi.org/10.1097/adm.0000000000000668) (2020)
- <sub>`toxico-074`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Anticholinergic poisoning</b> (1)</summary>

**Give physostigmine, rivastigmine or sedation alone for anticholinergic delirium?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* benzodiazepine or dexmedetomidine alone / rivastigmine plus sedation if needed / physostigmine if in-date stock exists
- *It depends on:* delirium severity, QRS width, heart rate, seizures, asthma, in-date physostigmine in stock
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCCM: physostigmine shortage; America's Poison Centers: diphenhydramine poisoning
- *Documents:* [Drug Shortage Alert: Physostigmine](https://lms.sccm.org/AssetListing/SCCM-Resource-Library-69122/Drug-Shortage-Alert-Physostigmine-17819); [Physostigmine Salicylate Injection shortage detail](https://www.ashp.org/drug-shortages/current-shortages/drug-shortage-detail.aspx?id=721) (2026); [Diphenhydramine and dimenhydrinate poisoning: an evidence-based consensus guideline for…](https://doi.org/10.1080/15563650600585920) (2006)
- <sub>`toxico-009`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Antidepressant overdose</b> (7)</summary>

**Send to hospital a well young child who may have swallowed one tricyclic tablet?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* ambulance to the emergency department / home watch with callback / no referral once the risk window has passed
- *It depends on:* drug and strength, weight, time since ingestion, drowsiness, heart or seizure disorder, other drugs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* America's Poison Centers: tricyclic antidepressant poisoning
- *Documents:* [Tricyclic antidepressant poisoning: an evidence-based consensus guideline for out-of-hospital…](https://doi.org/10.1080/15563650701226192) (2007)
- <sub>`toxico-075`, checked by an AI acting as a specialist</sub>

**Admit a well-looking patient after bupropion overdose to watch for late seizures?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* monitored admission / extended emergency observation / discharge to psychiatric care
- *It depends on:* slow-release product, time since ingestion, tremor or agitation, heart rate, QRS width, seizure history
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [The predictive value of heart rate in determining clinical course after a bupropion overdose](https://doi.org/10.1080/15563650.2024.2347514) (2024)
- <sub>`toxico-010`, checked by an AI acting as a specialist</sub>

**Keep on a heart monitor overnight after a citalopram or venlafaxine overdose with few symptoms?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* overnight monitored bed / several hours with repeat ECG then psychiatric care / ICU
- *It depends on:* drug and release type, amount, QT and QRS trend, time since ingestion, seizure, potassium and magnesium
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* America's Poison Centers: selective serotonin reuptake inhibitor poisoning; Local policy
- *Documents:* [Selective serotonin reuptake inhibitor poisoning: An evidence-based consensus guideline for…](https://doi.org/10.1080/15563650701285289) (2007)
- <sub>`toxico-076`, checked by an AI acting as a specialist</sub>

**Clear an adult for psychiatric care hours after a tricyclic overdose when the ECG looks normal?**

- *When:* Risk and prognosis · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* clear after a set watch with a normal repeat ECG / overnight monitored bed / ICU
- *It depends on:* hours since ingestion, QRS and QT trend, heart rate, alertness, seizure, amount and other drugs taken
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [QRS interval in tricyclic antidepressant overdosage: inaccuracy as a toxicity indicator in…](https://doi.org/10.1016/s0196-0644%2887%2980006-9) (1987)
- <sub>`toxico-254`, draft</sub>

**Give sodium bicarbonate for a widening QRS after overdose, or keep watching the ECG?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* bicarbonate now / repeat ECG within minutes / bicarbonate plus intubation
- *It depends on:* QRS width and change, heart rhythm, blood pressure, seizures, blood pH, potassium
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: life-threatening toxicity due to poisoning
- *Documents:* [Part 10: Adult and Pediatric Special Circumstances of Resuscitation: 2025 American Heart…](https://cpr.heart.org/en/resuscitation-science/cpr-and-ecc-guidelines/adult-and-pediatric-special-circumstances-of-resuscitation) (2025)
- <sub>`toxico-011`, checked by an AI acting as a specialist</sub>

**Which rescue when bicarbonate no longer controls rhythm or shock after a tricyclic overdose?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* lidocaine / lipid emulsion / heart-lung support
- *It depends on:* QRS width, blood pH, rhythm, blood pressure on vasopressor, seizures, heart-lung support access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: poisoning in special circumstances of resuscitation; AACT: lipid emulsion in poisoning
- *Documents:* [Part 10: Adult and Pediatric Special Circumstances of Resuscitation: 2025 American Heart…](https://cpr.heart.org/en/resuscitation-science/cpr-and-ecc-guidelines/adult-and-pediatric-special-circumstances-of-resuscitation) (2025); [Evidence-based recommendations on the use of intravenous lipid emulsion therapy in poisoning](https://doi.org/10.1080/15563650.2016.1214275) (2016)
- <sub>`toxico-077`, checked by an AI acting as a specialist</sub>

**Stop bicarbonate once the QRS narrows after a tricyclic overdose?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* stop and repeat the ECG at set times / continue for more hours / restart if the QRS widens again
- *It depends on:* QRS trend, blood pH, sodium and potassium, hours stable, seizures, vasopressor need
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`toxico-271`, draft</sub>

</details>

<details>
<summary><b>Antidote supply</b> (4)</summary>

**Which antidotes should this hospital stock, and which can it borrow?**

- *When:* Prevent and screen · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Stock a full course here / Stock a starting dose and borrow the rest / Share stock by written agreement
- *It depends on:* local poisons and snakes, hours until needed, travel time to a partner, cost and expiry, patient numbers, storage
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Expert panel: hospital antidote stocking; ASHP: emergency medicine pharmacist services
- *Documents:* [Expert Consensus Guidelines for Stocking of Antidotes in Hospitals That Provide Emergency Care](https://doi.org/10.1016/j.annemergmed.2017.05.021) (2018)
- <sub>`toxico-296`, draft</sub>

**Move the antidote to the patient, or the patient to the antidote?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Courier the antidote here / Transfer the patient now / Send both to meet on the way
- *It depends on:* stability for travel, time to each option, need for ICU or dialysis, vials at the other site, weather, staff skill
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ACMT: antidote supply; America's Poison Centers: poison center standards
- <sub>`toxico-297`, draft</sub>

**Who gets the last vials of a scarce antidote?**

- *When:* Dose and deliver · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Sickest patient likely to benefit / Smaller first dose for two patients / Transfer one patient to a stocked hospital
- *It depends on:* severity, chance of benefit, other treatments, vials needed for a full course, next delivery, another patient arriving
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ASHP: managing drug shortages; ACMT: antidote supply
- <sub>`toxico-295`, draft</sub>

**Use an antidote past its labeled date when no other is in reach?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Use it with consent and a record / Get fresh stock from a partner / Use another treatment first
- *It depends on:* danger of the poisoning, official date extension or none, storage record, look of the solution, time to fresh stock
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: drug shortage expiration dating extensions
- <sub>`toxico-301`, draft</sub>

</details>

<details>
<summary><b>Antimalarial drug overdose</b> (1)</summary>

**Start epinephrine, early ventilation and diazepam after a large hydroxychloroquine overdose?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* all three together early / epinephrine and ventilation with diazepam for seizures only / ICU watch with drugs and airway team ready
- *It depends on:* amount taken, blood pressure, QRS and QT width, potassium, hours since ingestion, alertness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Acute chloroquine poisoning: A comprehensive experimental toxicology assessment of the role of…](https://doi.org/10.1111/bph.15101) (2020)
- <sub>`toxico-263`, draft</sub>

</details>

<details>
<summary><b>Antipsychotic overdose</b> (3)</summary>

**Keep at home a child who swallowed someone else's antipsychotic tablet?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* home watch with callbacks / emergency department by car / ambulance
- *It depends on:* drug and strength, amount, age, drowsiness, time since ingestion, whether the family will be asleep
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* America's Poison Centers: newer antipsychotic poisoning
- *Documents:* [Atypical antipsychotic medication poisoning: an evidence-based consensus guideline for…](https://doi.org/10.1080/15563650701665142) (2007)
- <sub>`toxico-078`, checked by an AI acting as a specialist</sub>

**Which vasopressor when fluids fail for low blood pressure after a quetiapine or clozapine overdose?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* norepinephrine / phenylephrine / norepinephrine plus vasopressin
- *It depends on:* blood pressure, heart rate, QT interval, heart pumping on ultrasound, co-ingested drugs, line access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: quetiapine label
- <sub>`toxico-079`, checked by an AI acting as a specialist</sub>

**Give take-home anticholinergic tablets after an injection settles an antipsychotic muscle spasm?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* short take-home course / no tablets with return advice / short course plus antipsychotic review
- *It depends on:* drug half-life or long-acting injection, throat involvement, age, glaucoma or urine retention, past episodes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`toxico-080`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Antiseizure drug overdose</b> (6)</summary>

**Keep repeating valproate levels when the first is low and the patient looks well?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* repeat levels and ammonia until clearly falling / one repeat then decide / observe by symptoms alone
- *It depends on:* coated or extended-release product, time since ingestion, amount, drowsiness, ammonia, bowel function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`toxico-081`, checked by an AI acting as a specialist</sub>

**Dialyze for severe carbamazepine poisoning, or continue charcoal and support?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* dialysis plus repeat charcoal / repeat charcoal and support alone / transfer to a dialysis center
- *It depends on:* repeated seizures, dangerous rhythm, need for a ventilator, level trend despite charcoal, bowel stoppage
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* EXTRIP: carbamazepine
- *Documents:* [Extracorporeal treatment for carbamazepine poisoning: systematic review and recommendations…](https://doi.org/10.3109/15563650.2014.973572) (2014)
- <sub>`toxico-082`, checked by an AI acting as a specialist</sub>

**Give bicarbonate for a wide QRS after a carbamazepine or lamotrigine overdose?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* bicarbonate with repeat ECG / close repeat ECG only / bicarbonate, then lipid emulsion if the patient collapses
- *It depends on:* QRS width and change, rhythm, blood pressure, seizures, blood pH, potassium
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: poisoning in special circumstances of resuscitation; AACT: lipid emulsion in poisoning
- *Documents:* [Part 10: Adult and Pediatric Special Circumstances of Resuscitation: 2025 American Heart…](https://cpr.heart.org/en/resuscitation-science/cpr-and-ecc-guidelines/adult-and-pediatric-special-circumstances-of-resuscitation) (2025); [Evidence-based recommendations on the use of intravenous lipid emulsion therapy in poisoning](https://doi.org/10.1080/15563650.2016.1214275) (2016)
- <sub>`toxico-083`, checked by an AI acting as a specialist</sub>

**Give levocarnitine for a raised ammonia level after a valproate overdose?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* intravenous levocarnitine / repeat ammonia and observe / levocarnitine plus dialysis
- *It depends on:* consciousness, ammonia trend, valproate level, liver enzymes, age under two, known metabolic disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* EXTRIP: valproic acid
- *Documents:* [Extracorporeal treatment for valproic acid poisoning: systematic review and recommendations…](https://doi.org/10.3109/15563650.2015.1035441) (2015)
- <sub>`toxico-084`, checked by an AI acting as a specialist</sub>

**Repeat charcoal doses in a drowsy patient with a rising carbamazepine level?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* repeat charcoal with a safe airway / intubate then give repeat charcoal / withhold charcoal and support
- *It depends on:* airway protection, bowel sounds, level trend, slow-release product, vomiting, seizures
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* EXTRIP: carbamazepine; AACT: multiple-dose activated charcoal
- *Documents:* [Extracorporeal treatment for carbamazepine poisoning: systematic review and recommendations…](https://doi.org/10.3109/15563650.2014.973572) (2014)
- <sub>`toxico-085`, checked by an AI acting as a specialist</sub>

**Hold phenytoin or lower it when a patient becomes unsteady after a dose or drug change?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* hold with repeat levels then restart lower / lower the dose without a gap / switch to another seizure drug
- *It depends on:* total and free level, albumin, new interacting drug, seizure control, falls, home support
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: phenytoin label
- <sub>`toxico-086`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Blood thinner overdose</b> (1)</summary>

**Which action for a large apixaban or rivaroxaban overdose when nothing is bleeding?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* charcoal plus repeat drug-specific tests / observation with repeat tests alone / clotting factor concentrate now for high bleeding danger
- *It depends on:* hours since ingestion, amount, kidney function, anti-Xa level, recent fall or head injury, clot risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`toxico-265`, draft</sub>

</details>

<details>
<summary><b>Button battery ingestion</b> (1)</summary>

**Send for an emergency X-ray, with honey on the way, a child who may have swallowed a button battery?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* emergency X-ray with honey on the way / emergency X-ray without honey for infants or late presenters / ambulance for bleeding or breathing trouble
- *It depends on:* battery size, age, time since swallowing, swallowing or breathing symptoms, magnet also swallowed, honey at hand
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* National Capital Poison Center: button battery ingestion
- *Documents:* [Battery Ingestion Triage and Treatment Guideline](https://www.poison.org:443/battery/guideline) (2018); [Button battery ingestion clinical practice guidelines: An APSA Quality and Safety Committee…](https://doi.org/10.1016/j.jpedsurg.2026.163128) (2026)
- *Also faced in:* [Pediatrics and newborn care](pediatrics-and-newborn-care.md)
- <sub>`toxico-087`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Calcium or beta blocker overdose</b> (7)</summary>

**Admit a well-looking patient after a slow-release calcium channel blocker overdose?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* monitored bed through the late-effect window / ICU admission / shorter watch if immediate-release
- *It depends on:* drug and release type, time since ingestion, self-harm intent, amount against usual dose, heart rate and blood pressure, heart disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* America's Poison Centers: calcium channel blocker ingestion
- *Documents:* [Calcium channel blocker ingestion: an evidence-based consensus guideline for out-of-hospital…](https://doi.org/10.1080/15563650500357404) (2005)
- <sub>`toxico-088`, checked by an AI acting as a specialist</sub>

**Add glucagon after a beta blocker overdose, or go straight to high-dose insulin?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* vasopressor plus glucagon trial / vasopressor plus high-dose insulin / glucagon while insulin is prepared
- *It depends on:* heart rate, blood pressure on vasopressor, vomiting and airway risk, glucagon supply, time to prepare insulin
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: poisoning in special circumstances of resuscitation
- *Documents:* [Part 10: Adult and Pediatric Special Circumstances of Resuscitation: 2025 American Heart…](https://cpr.heart.org/en/resuscitation-science/cpr-and-ecc-guidelines/adult-and-pediatric-special-circumstances-of-resuscitation) (2025)
- <sub>`toxico-089`, checked by an AI acting as a specialist</sub>

**Dialyze for atenolol or sotalol poisoning when the kidneys are failing?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* dialysis plus drug treatment / drug treatment and pacing without dialysis / transfer to a dialysis center
- *It depends on:* which beta blocker, kidney function, heart rate and blood pressure on treatment, repeated torsades, blood pressure tolerance
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* EXTRIP: beta blockers; AHA: poisoning in special circumstances of resuscitation
- *Documents:* [Extracorporeal treatment for poisoning to beta-adrenergic antagonists: systematic review and…](https://doi.org/10.1186/s13054-021-03585-7) (2021); [Part 10: Adult and Pediatric Special Circumstances of Resuscitation: 2025 American Heart…](https://cpr.heart.org/en/resuscitation-science/cpr-and-ecc-guidelines/adult-and-pediatric-special-circumstances-of-resuscitation) (2025)
- <sub>`toxico-090`, checked by an AI acting as a specialist</sub>

**Which rescue when amlodipine leaves the vessels wide open but the heart pumps well?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* High-dose insulin with calcium / Raise norepinephrine and add vasopressin / Add methylene blue / Prepare heart-lung support
- *It depends on:* heart pumping on ultrasound, vasopressor doses, serotonin drug use, G6PD status, lung fluid, lactate
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: poisoning in special circumstances of resuscitation
- *Documents:* [Part 10: Adult and Pediatric Special Circumstances of Resuscitation: 2025 American Heart…](https://cpr.heart.org/en/resuscitation-science/cpr-and-ecc-guidelines/adult-and-pediatric-special-circumstances-of-resuscitation) (2025)
- <sub>`toxico-091`, checked by an AI acting as a specialist</sub>

**Which treatment first for low blood pressure after a calcium channel blocker overdose?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* vasopressor plus calcium / vasopressor, calcium and early high-dose insulin / fluids and calcium with rapid recheck
- *It depends on:* heart pumping on ultrasound, heart rate, drug taken, glucose and potassium, central line access, digoxin use
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: poisoning in special circumstances of resuscitation
- *Documents:* [Part 10: Adult and Pediatric Special Circumstances of Resuscitation: 2025 American Heart…](https://cpr.heart.org/en/resuscitation-science/cpr-and-ecc-guidelines/adult-and-pediatric-special-circumstances-of-resuscitation) (2025); [Part 10: Adult and Pediatric Special Circumstances of Resuscitation: 2025 American Heart…](https://doi.org/10.1161/cir.0000000000001380) (2025)
- *Also faced in:* [Critical care](critical-care.md)
- <sub>`toxico-092`, checked by an AI acting as a specialist</sub>

**Raise the insulin rate or add another drug when shock persists after a calcium channel blocker overdose?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* raise the insulin rate / add or raise a vasopressor / call a heart-lung support center while raising both
- *It depends on:* heart pumping on ultrasound, current insulin rate, glucose, potassium, fluid overload, lactate trend
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: poisoning in special circumstances of resuscitation
- *Documents:* [Part 10: Adult and Pediatric Special Circumstances of Resuscitation: 2025 American Heart…](https://cpr.heart.org/en/resuscitation-science/cpr-and-ecc-guidelines/adult-and-pediatric-special-circumstances-of-resuscitation) (2025)
- <sub>`toxico-093`, checked by an AI acting as a specialist</sub>

**Wean high-dose insulin or the vasopressor first once shock from a heart drug overdose settles?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* wean the vasopressor first / wean insulin first / hold both and recheck in hours
- *It depends on:* heart pumping on ultrasound, vasopressor dose, glucose and potassium, fluid overload, lactate trend, slow-release product
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: poisoning in special circumstances of resuscitation
- *Documents:* [Part 10: Adult and Pediatric Special Circumstances of Resuscitation: 2025 American Heart…](https://cpr.heart.org/en/resuscitation-science/cpr-and-ecc-guidelines/adult-and-pediatric-special-circumstances-of-resuscitation) (2025)
- <sub>`toxico-269`, draft</sub>

</details>

<details>
<summary><b>Cannabis poisoning</b> (3)</summary>

**Check INR in a synthetic cannabinoid user who has no bleeding?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* INR now / INR now and again in two days / no test with clear return advice
- *It depends on:* local alerts on tainted product, bruising, time since use, pregnancy, blood thinner use, ability to return
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: synthetic cannabinoids and bleeding
- <sub>`toxico-094`, checked by an AI acting as a specialist</sub>

**Scan the head of a very sleepy toddler, or test the urine for cannabis first?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* urine cannabis test with close watch / head CT now / head CT plus infection tests
- *It depends on:* glucose, known edibles at home, bruises or injury signs, fever, seizures, focal signs, breathing
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`toxico-095`, checked by an AI acting as a specialist</sub>

**Admit a toddler who ate a cannabis edible, or watch in the emergency department until awake?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* watch in the emergency department until back to normal / admit to a monitored ward / admit to ICU
- *It depends on:* estimated dose for weight, time since eaten, alertness, breathing rate, seizures, product label
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`toxico-096`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Carbon monoxide poisoning</b> (8)</summary>

**Measure carboxyhemoglobin when several people at one address have headache or nausea?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* oxygen and blood co-oximetry for everyone exposed / blood co-oximetry for the sickest, others if raised / handheld screen for all with blood test for symptoms or raised readings
- *It depends on:* shared symptoms, heating or engine source, season, pregnancy, fainting, time since leaving
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: carbon monoxide poisoning; ACEP: acute carbon monoxide poisoning
- *Documents:* [New Clinical Policy for Adult Patients with Acute Carbon Monoxide Poisoning (ACEP Now article)](https://www.acepnow.com/article/new-clinical-policy-for-adult-patients-with-acute-carbon-monoxide-poisoning/) (2025)
- <sub>`toxico-012`, checked by an AI acting as a specialist</sub>

**Order heart tests after carbon monoxide poisoning when there is no chest pain?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* ECG and troponin for all but mild cases / add echocardiography or heart MRI when raised / test only with symptoms
- *It depends on:* fainting or coma, exposure length, age and heart disease, ECG, blood pressure, carboxyhemoglobin
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACEP: acute carbon monoxide poisoning
- *Documents:* [Practical Recommendations for the Evaluation and Management of Cardiac Injury Due to Carbon…](https://doi.org/10.1016/j.jchf.2024.01.001) (2024)
- <sub>`toxico-097`, checked by an AI acting as a specialist</sub>

**Is delayed brain injury likely enough to scan or keep a patient recovering from carbon monoxide?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* discharge with a planned check in weeks / brain MRI before discharge / stay for neurology and rehabilitation review
- *It depends on:* age, consciousness on arrival, shock, creatine kinase, hyperbaric oxygen given or not, symptoms now
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACEP: acute carbon monoxide poisoning
- *Documents:* [Derivation and Validation of a Score for Predicting Poor Neurocognitive Outcomes in Acute…](https://doi.org/10.1001/jamanetworkopen.2022.10552) (2022); [Magnetic resonance imaging for predicting delayed neurologic sequelae caused by carbon…](https://doi.org/10.1097/MD.0000000000031981) (2022)
- <sub>`toxico-252`, draft</sub>

**Transfer for hyperbaric oxygen, or give high-flow oxygen locally?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* high-flow oxygen locally / transfer for hyperbaric oxygen / discuss with a chamber first
- *It depends on:* loss of consciousness, neurologic or heart injury signs, carboxyhemoglobin level, pregnancy, time since exposure, distance to chamber
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACEP: acute carbon monoxide poisoning; UHMS: carbon monoxide poisoning
- *Documents:* [New Clinical Policy for Adult Patients with Acute Carbon Monoxide Poisoning (ACEP Now article)](https://www.acepnow.com/article/new-clinical-policy-for-adult-patients-with-acute-carbon-monoxide-poisoning/) (2025)
- <sub>`toxico-013`, checked by an AI acting as a specialist</sub>

**Use hyperbaric oxygen for a pregnant patient who looks well after carbon monoxide?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* hyperbaric transfer / longer high-flow oxygen with fetal monitoring / joint call with chamber and obstetrics first
- *It depends on:* carboxyhemoglobin, weeks of pregnancy, fetal heart tracing, fainting at any time, hours since exposure, transfer time
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* UHMS: carbon monoxide poisoning
- <sub>`toxico-098`, checked by an AI acting as a specialist</sub>

**Book memory and mood testing weeks after carbon monoxide poisoning?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* planned visit at about a month for all / visit only if symptoms appear / early neuropsychology and rehabilitation referral
- *It depends on:* fainting or coma, age, hyperbaric oxygen given, new memory or walking trouble, work or driving demands, family report
- *AI:* ● recommends. Today: early research
- *Guidance to check:* UHMS: carbon monoxide poisoning
- <sub>`toxico-099`, checked by an AI acting as a specialist</sub>

**Discharge a recovered patient before the carbon monoxide source has been found?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* discharge to another address / hold until the home is cleared / psychiatric evaluation
- *It depends on:* source inspection, other occupants, safe place to stay, symptoms, self-harm intent
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: carbon monoxide poisoning
- <sub>`toxico-014`, checked by an AI acting as a specialist</sub>

**Book heart follow-up when troponin was raised after carbon monoxide?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* cardiology visit with repeat heart scan / heart MRI or coronary testing first / primary care review only
- *It depends on:* peak troponin, heart pumping on ultrasound, rhythm trouble, age, known heart disease, chest pain now
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Practical Recommendations for the Evaluation and Management of Cardiac Injury Due to Carbon…](https://doi.org/10.1016/j.jchf.2024.01.001) (2024)
- <sub>`toxico-272`, draft</sub>

</details>

<details>
<summary><b>Caustic ingestion</b> (5)</summary>

**Start regular endoscopy for cancer many years after a caustic esophageal injury?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* start regular endoscopy / endoscopy only for new symptoms / one baseline check then decide
- *It depends on:* years since injury, narrowing present, new trouble swallowing, smoking and alcohol, age, fitness for treatment
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASGE: endoscopy in premalignant upper gut conditions
- <sub>`toxico-100`, checked by an AI acting as a specialist</sub>

**Do early endoscopy after caustic ingestion, or CT or observation?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* endoscopy within a day / contrast CT first / observe and test swallowing
- *It depends on:* drooling, stridor, abdominal signs, intent, product type, age
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Caustic Ingestion: A Risk-Based Algorithm](https://doi.org/10.14309/ajg.0000000000001953) (2022)
- <sub>`toxico-015`, checked by an AI acting as a specialist</sub>

**Give a short course of steroids to a child with a severe caustic esophageal burn?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* no steroids / short high-dose course with acid blocker / steroids only for airway swelling
- *It depends on:* burn grade on endoscopy, perforation signs, infection, days since injury, airway swelling
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`toxico-101`, checked by an AI acting as a specialist</sub>

**Operate now when CT suggests dead gut wall after a caustic swallow?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* emergency removal of dead tissue / endoscopy to confirm first / ICU with repeat CT in hours
- *It depends on:* wall enhancement on CT, free air, shock, lactate, belly signs, patient wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`toxico-102`, checked by an AI acting as a specialist</sub>

**Start stretching a caustic esophageal narrowing early, or wait for healing?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* first dilation after healing / early gentle dilation / feeding tube and wait / surgical replacement
- *It depends on:* weeks since injury, swallowing ability, narrowing length and number, weight loss, perforation history, age
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`toxico-103`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Chemical attack or mass exposure</b> (6)</summary>

**Give nerve agent injectors in the field before the agent is known?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* atropine plus pralidoxime injector now / add a benzodiazepine injector for seizures / decontaminate and watch when only the eyes are affected
- *It depends on:* pinpoint pupils, secretions and wheeze, twitching or seizures, several victims at once, age and weight, injector supply
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: life-threatening toxicity due to poisoning; HHS: Chemical Hazards Emergency Medical Management
- *Documents:* [Part 10: Adult and Pediatric Special Circumstances of Resuscitation: 2025 American Heart…](https://doi.org/10.1161/cir.0000000000001380) (2025)
- <sub>`toxico-104`, checked by an AI acting as a specialist</sub>

**Lock the entrance and decontaminate outside when chemical victims walk in?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* lock down and decontaminate outside in full protective gear / undress patients outside while the team assembles / bring in after undressing when only gas was involved
- *It depends on:* number arriving, visible liquid or smell, staff symptoms, trained team and respirators ready, sickest patient's needs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* OSHA: hospital first receivers of contaminated victims
- <sub>`toxico-105`, checked by an AI acting as a specialist</sub>

**Undress and wipe dry, or shower, a crowd exposed to an unknown chemical?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* undress and dry wipe / undress, dry wipe then shower / shower at once for caustic or powder exposure
- *It depends on:* liquid or vapor, burning or caustic agent, minutes since exposure, water and shelter, air temperature, people who cannot walk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* HHS: Chemical Hazards Emergency Medical Management
- <sub>`toxico-106`, checked by an AI acting as a specialist</sub>

**Call a school fainting outbreak a stress reaction, or keep looking for a poison?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* treat as a release until air readings are clear / basic tests, calm separation and return to class / full environmental investigation
- *It depends on:* spread by sight or by room, objective signs, oxygen and carbon monoxide readings, smell reported, air sampling, quick recovery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: environmental outbreak investigation
- <sub>`toxico-107`, checked by an AI acting as a specialist</sub>

**Send home a well person after possible mustard gas exposure?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* observe up to a day for late injury / discharge with urgent return advice / admit to burn and eye care
- *It depends on:* time since exposure, eye soreness, skin redness, cough or hoarse voice, liquid contact, decontamination done
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATSDR: medical management guidelines for chemical exposures
- <sub>`toxico-109`, checked by an AI acting as a specialist</sub>

**Give naloxone to a responder who feels faint after touching suspected fentanyl?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* assess and observe without naloxone / naloxone and breathing support when breathing is slow / look for heat illness, heart cause or panic
- *It depends on:* breathing rate, pupils, consciousness, skin or airborne contact, heat and exertion, chest pain or fast breathing
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACMT: occupational fentanyl exposure
- *Documents:* [ACMT and AACT Position Statement: Preventing Occupational Fentanyl and Fentanyl Analog…](https://doi.org/10.1007/s13181-017-0628-2) (2017)
- <sub>`toxico-108`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Chemical contamination</b> (1)</summary>

**Put the room or ambulance back in use after a contaminated patient?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Reopen after washing / Air out and recheck / Close and call the hazardous materials team
- *It depends on:* chemical and its form, skin or vapor risk, cleaning done, air flow, staff symptoms, other rooms free
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* ATSDR: managing hazardous materials incidents
- <sub>`toxico-304`, draft</sub>

</details>

<details>
<summary><b>Childhood poisoning</b> (9)</summary>

**Which home safety step before methadone or buprenorphine goes home with small children?**

- *When:* Prevent and screen · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* lockbox with storage teaching / lockbox plus naloxone and teaching / observed clinic doses until storage is safe
- *It depends on:* children's ages, drug and strength, storage now, past swallowing event, other adults at home, stable treatment
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASAM: opioid use disorder; FDA: methadone label
- <sub>`toxico-261`, draft</sub>

**Keep a child at home after an accidental exposure, or send to hospital?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* home observation with callback / emergency department by car / emergency medical services
- *It depends on:* product and strength, worst-case exposure, age and weight, symptoms, caregiver reliability, travel time
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* America's Poison Centers: out-of-hospital management
- <sub>`toxico-016`, checked by an AI acting as a specialist</sub>

**Admit a well toddler after possible exposure to an opioid or diabetes tablet?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* admit for monitoring / short observation then recheck / discharge with callback
- *It depends on:* drug and release type, time since exposure, glucose, breathing rate, reliability of pill count
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* America's Poison Centers: out-of-hospital management; Local policy
- <sub>`toxico-017`, checked by an AI acting as a specialist</sub>

**Admit a well toddler who may have swallowed one heart or blood pressure tablet?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* admit with heart monitoring / set emergency watch then home / home watch if dose is proven small
- *It depends on:* drug class, slow-release form, highest possible dose for weight, time since exposure, heart rate and pressure, glucose
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`toxico-110`, checked by an AI acting as a specialist</sub>

**Try naloxone in a drowsy child with a slow heart rate after clonidine or eye drops?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* naloxone trial plus airway support / touch and airway support alone / atropine or fluids for poor circulation / intubate
- *It depends on:* breathing, heart rate, blood pressure, pupils, product involved, opioid possibly present
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`toxico-111`, checked by an AI acting as a specialist</sub>

**Flavor it, use a stomach tube or skip it when a child refuses charcoal?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Mix with a drink and retry / Give by stomach tube / Skip it and observe
- *It depends on:* danger of the poison, time since swallowing, alertness, vomiting, antidote available, child's distress
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* AACT: single-dose activated charcoal
- <sub>`toxico-313`, draft</sub>

**What next when a caregiver watching a poisoned child at home cannot be reached?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* send emergency services to the home / ask police for a welfare check / keep calling and try other contacts
- *It depends on:* product and worst-case dose, hours into risk window, last known symptoms, other contacts, distance to care
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`toxico-112`, checked by an AI acting as a specialist</sub>

**Which callback time suits a child kept at home after a possible poisoning?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Early callback within hours / Callback at the time of peak effect / Next-day callback / No callback with clear warning signs
- *It depends on:* substance and time to peak effect, amount, age, symptoms now, caregiver able to watch, distance to hospital
- *AI:* ● recommends. Today: early research
- *Guidance to check:* America's Poison Centers: out-of-hospital poisoning guidelines
- <sub>`toxico-277`, draft</sub>

**Report a young child's drug exposure to child protection services?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* report now / social work review then decide / home safety teaching without report
- *It depends on:* child's age, substance, home storage, repeated events, delay in seeking care, reporting law
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAP: child abuse and neglect; State or provincial law: mandatory reporting
- <sub>`toxico-018`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Colchicine poisoning</b> (2)</summary>

**Transfer a still-well patient to a major center after a colchicine overdose?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* transfer now while stable / admit to local ICU with repeat blood tests / monitored ward with early transfer plan
- *It depends on:* amount for weight, time since ingestion, kidney and liver function, interacting drugs, vomiting, blood count
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`toxico-113`, checked by an AI acting as a specialist</sub>

**Stop colchicine when a kidney patient gets diarrhea or weakness after a new antibiotic?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* stop and admit for blood count and muscle enzymes / stop with next-day blood tests / lower the dose and change the antibiotic
- *It depends on:* kidney and liver function, interacting drug such as clarithromycin, muscle strength, blood count, muscle enzymes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: colchicine label
- *Documents:* [COLCRYS (colchicine) prescribing information](https://www.accessdata.fda.gov/drugsatfda_docs/label/2019/022352s022lbl.pdf) (2019)
- <sub>`toxico-114`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Diabetes drug poisoning</b> (4)</summary>

**Admit after a deliberate insulin overdose when glucose is normal after treatment?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* admit for frequent glucose checks beyond the insulin's action / emergency observation then recheck / ICU with central dextrose
- *It depends on:* insulin type and amount, time since injection, dextrose still running, kidney function, food intake, self-harm risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`toxico-115`, checked by an AI acting as a specialist</sub>

**Admit after a large dosing error with compounded semaglutide or tirzepatide?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* home care with callbacks for days / emergency observation with fluids / hospital admission
- *It depends on:* multiple of the intended dose, vomiting, fluid intake, glucose, insulin or sulfonylurea use, kidney function
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: compounded semaglutide dosing errors
- *Documents:* [FDA alerts health care providers, compounders and patients of dosing errors associated with…](https://www.fda.gov/drugs/human-drug-compounding/fda-alerts-health-care-providers-compounders-and-patients-dosing-errors-associated-compounded)
- <sub>`toxico-116`, checked by an AI acting as a specialist</sub>

**Add octreotide for repeated low glucose after a sulfonylurea, or continue dextrose alone?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* dextrose plus octreotide and food / repeat dextrose doses with food and frequent checks / continuous dextrose infusion alone
- *It depends on:* glucose trend, relapse after dextrose, kidney function, drug duration, age, able to eat
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Variations in Octreotide Dosing in Published Reports of Sulfonylurea Toxicity: A Systematic…](https://doi.org/10.1007/s13181-024-01054-5) (2025)
- <sub>`toxico-019`, checked by an AI acting as a specialist</sub>

**Start dextrose in a well child after one sulfonylurea tablet, or feed and check glucose?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* food with frequent glucose checks / dextrose infusion / dextrose for a low glucose, with octreotide if it recurs
- *It depends on:* glucose trend, age, time since ingestion, slow-release product, overnight fasting, monitoring available
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`toxico-117`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Dialysis for poisoning</b> (1)</summary>

**Call in the dialysis team now, before a poisoned patient clearly needs it?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Call the team in now / Place them on standby / Repeat levels and decide at a set time
- *It depends on:* drug level trend, acid level, mental state, kidney function, hours needed to set up, transfer distance
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* EXTRIP: dialysis for poisoning
- <sub>`toxico-288`, draft</sub>

</details>

<details>
<summary><b>Digoxin and plant glycoside poisoning</b> (7)</summary>

**Give antibody fragments after an acute digoxin overdose while the heart rhythm is still stable?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* give antibody now / charcoal and repeat potassium, ECG and level with antibody at the bedside / transfer to a center holding antibody
- *It depends on:* potassium, rhythm on ECG, amount swallowed, time since ingestion, timing of the digoxin level, age
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: poisoning in special circumstances of resuscitation; FDA: digoxin immune fab label
- *Documents:* [Part 10: Adult and Pediatric Special Circumstances of Resuscitation: 2025 American Heart…](https://cpr.heart.org/en/resuscitation-science/cpr-and-ecc-guidelines/adult-and-pediatric-special-circumstances-of-resuscitation) (2025)
- <sub>`toxico-118`, checked by an AI acting as a specialist</sub>

**Give calcium for high potassium when digoxin poisoning is suspected?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* antibody first and hold calcium / slow calcium with ECG monitoring plus antibody / insulin with glucose until antibody arrives
- *It depends on:* ECG pattern, potassium, acute or long-term digoxin use, kidney failure, delay until antibody arrives
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: calcium gluconate label
- <sub>`toxico-119`, checked by an AI acting as a specialist</sub>

**Give digoxin antibody after someone swallows oleander, foxglove or toad venom?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* give antibody / monitor with repeat ECG and potassium / charcoal plus monitoring
- *It depends on:* plant or product, rhythm, potassium, vomiting, digoxin test result and its limits, antibody stock
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: poisoning in special circumstances of resuscitation
- *Documents:* [Part 10: Adult and Pediatric Special Circumstances of Resuscitation: 2025 American Heart…](https://cpr.heart.org/en/resuscitation-science/cpr-and-ecc-guidelines/adult-and-pediatric-special-circumstances-of-resuscitation) (2025)
- <sub>`toxico-120`, checked by an AI acting as a specialist</sub>

**Give digoxin antibody fragments to an older adult with long-term digoxin toxicity?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* give antibody fragments / stop digoxin and monitor / temporary pacing while antidote comes
- *It depends on:* rhythm and heart rate, potassium, kidney function, digoxin level timing, symptoms, need for digoxin
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: life-threatening toxicity due to poisoning; FDA: digoxin immune fab label
- *Documents:* [Part 10: Adult and Pediatric Special Circumstances of Resuscitation: 2025 American Heart…](https://cpr.heart.org/en/resuscitation-science/cpr-and-ecc-guidelines/adult-and-pediatric-special-circumstances-of-resuscitation) (2025); [DigiFab, Digoxin Immune Fab (Ovine) prescribing information](https://fda.gov/media/74693/download); [Part 10: Adult and Pediatric Special Circumstances of Resuscitation: 2025 American Heart…](https://doi.org/10.1161/cir.0000000000001380) (2025)
- *Also faced in:* [Medication safety and care transitions](medication-safety-and-care-transitions.md)
- <sub>`toxico-021`, checked by an AI acting as a specialist</sub>

**Give a full antibody dose or smaller repeated doses when the digoxin amount is unknown?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* full empiric dose / smaller dose repeated by response / dose calculated from level and weight
- *It depends on:* acute or long-term exposure, unstable rhythm, potassium, weight, need for digoxin in heart failure, antibody stock
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: digoxin immune fab label
- *Documents:* [DigiFab, Digoxin Immune Fab (Ovine) prescribing information](https://fda.gov/media/74693/download)
- <sub>`toxico-121`, checked by an AI acting as a specialist</sub>

**Act on a very high digoxin level measured after antibody treatment?**

- *When:* Monitor · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* follow ECG and potassium and disregard the total level / send a free digoxin level / repeat antibody for returning toxicity
- *It depends on:* total or free level, time since antibody, rhythm, potassium trend, symptoms, kidney failure or dialysis
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Quebec poison centre: digoxin antibody guidance; FDA: digoxin immune fab label
- *Documents:* [Digoxin-specific antibodies](https://www.ciusss-capitalenationale.gouv.qc.ca/en/antidotes/digoxin-specific-antibodies)
- <sub>`toxico-122`, checked by an AI acting as a specialist</sub>

**Restart digoxin after recovery from toxicity, or manage without it?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* stop for good and watch the heart rate / switch to another rate or heart failure drug / restart lower with early level check
- *It depends on:* cause of the episode, kidney function, heart rate now, reason for digoxin, interacting drugs, help with medicines
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: digoxin label
- <sub>`toxico-273`, draft</sub>

</details>

<details>
<summary><b>Double dose at home</b> (1)</summary>

**Skip the next dose, watch or come in after a double dose of a medicine?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Skip the next dose and carry on / Watch at home with a callback / Go to hospital now
- *It depends on:* drug and size of the extra dose, age, kidney disease, symptoms, other medicines, time since taken
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* America's Poison Centers: out-of-hospital poisoning guidelines
- <sub>`toxico-314`, draft</sub>

</details>

<details>
<summary><b>Drug packet ingestion</b> (1)</summary>

**Operate on a person carrying swallowed drug packets, or use bowel irrigation and observe?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* whole-bowel irrigation with monitoring / surgery now / naloxone infusion and ICU for an opioid leak / observe until packets pass
- *It depends on:* drug type, signs of packet leak, bowel obstruction, packet count on CT, packets passed, time since swallowing
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AACT: whole-bowel irrigation; Local policy
- *Documents:* [Position paper update: whole bowel irrigation for gastrointestinal decontamination of overdose…](https://doi.org/10.3109/15563650.2014.989326) (2015)
- <sub>`toxico-059`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Epinephrine injector accident</b> (1)</summary>

**Treat a pale, cold finger after an accidental epinephrine injector stick, or warm it and watch?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* warmth with repeat checks / nitroglycerin paste / phentolamine injection / urgent hand surgeon review
- *It depends on:* color and capillary refill, pain and numbness, hours since injection, circulation disease, age, blood pressure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`toxico-266`, draft</sub>

</details>

<details>
<summary><b>GHB poisoning and withdrawal</b> (3)</summary>

**Which drug plan for severe gamma-hydroxybutyrate withdrawal in hospital?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* high-dose benzodiazepine / benzodiazepine plus baclofen / phenobarbital / pharmaceutical oxybate taper
- *It depends on:* daily amount and dosing interval, last dose, delirium, breathing, past withdrawal seizures, kidney function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`toxico-123`, checked by an AI acting as a specialist</sub>

**Continue prescribed oxybate in a narcolepsy patient admitted with a breathing problem?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* hold and watch for withdrawal / continue with monitoring / continue at a lower dose
- *It depends on:* nightly dose and years of use, carbon dioxide level, opioids or sedatives, sleep apnea, alertness, supply rules
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: sodium oxybate label
- <sub>`toxico-124`, checked by an AI acting as a specialist</sub>

**Move to ICU when gamma-hydroxybutyrate withdrawal delirium outlasts large sedative doses?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* ICU with propofol or dexmedetomidine / add phenobarbital on a monitored ward / continue the current plan with hourly review
- *It depends on:* sedatives given so far, temperature, creatine kinase, breathing, agitation, hours since last use
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`toxico-125`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Hallucinogen and party drug toxicity</b> (4)</summary>

**Which tests for a teenager who took cough medicine to get high?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* acetaminophen level plus ECG / acetaminophen, salicylate, ECG and pregnancy test / watch without tests if a single-drug product is proven
- *It depends on:* product ingredients, amount, time, self-harm intent, muscle tone and clonus, antidepressant use
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`toxico-126`, checked by an AI acting as a specialist</sub>

**Accept hallucinations lasting beyond a day as drug effect, or look for another cause?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* medical delirium workup / psychiatric admission / observe another day and retest
- *It depends on:* orientation, fever, substance and usual duration, family or past psychosis, repeated use, neurologic signs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`toxico-127`, checked by an AI acting as a specialist</sub>

**Give a sedative for a frightening mushroom or acid trip, or calm support only?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* calm support in a quiet room / benzodiazepine plus support / antipsychotic added
- *It depends on:* danger to self or others, temperature, heart rate, other drugs, past psychosis or mania, quiet space and sitter
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`toxico-128`, checked by an AI acting as a specialist</sub>

**Give concentrated saline for confusion with low sodium after ecstasy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* concentrated saline now / restrict fluids and recheck within hours / concentrated saline plus head CT
- *It depends on:* sodium level, seizure or coma, water intake, temperature, head injury, hours since use
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASAM: stimulant use disorder
- *Documents:* [The ASAM/AAAP Clinical Practice Guideline on the Management of Stimulant Use Disorder](https://doi.org/10.1097/adm.0000000000001299) (2024)
- <sub>`toxico-129`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Heart drug poisoning</b> (3)</summary>

**Move a still-stable patient to a heart-lung support center after a large heart drug overdose?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* transfer now while stable / local ICU with an early call and agreed transfer triggers / monitored bed with repeat ECG
- *It depends on:* drug and release type, amount, hours since ingestion, blood pressure trend, QRS width, transfer time
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: poisoning in special circumstances of resuscitation
- *Documents:* [Part 10: Adult and Pediatric Special Circumstances of Resuscitation: 2025 American Heart…](https://cpr.heart.org/en/resuscitation-science/cpr-and-ecc-guidelines/adult-and-pediatric-special-circumstances-of-resuscitation) (2025)
- <sub>`toxico-257`, draft</sub>

**Start heart-lung support for poisoning shock that is not responding to drugs?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* start now / transfer to a capable center / continue maximal drug treatment
- *It depends on:* vasopressor needs, lactate, rhythm, expected drug clearance, bleeding risk, center access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: life-threatening toxicity due to poisoning; ELSO: cardiac support in adults
- *Documents:* [Part 10: Adult and Pediatric Special Circumstances of Resuscitation: 2025 American Heart…](https://cpr.heart.org/en/resuscitation-science/cpr-and-ecc-guidelines/adult-and-pediatric-special-circumstances-of-resuscitation) (2025)
- <sub>`toxico-020`, checked by an AI acting as a specialist</sub>

**Which treatment for a long QT with runs of torsades after a drug overdose?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* magnesium and potassium correction / faster pacing or isoproterenol added / shock for a sustained rhythm / stop QT drugs and monitor only
- *It depends on:* QT interval, heart rate, potassium and magnesium, drug taken, pulse present, pacing available
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: advanced cardiovascular life support
- *Documents:* [Part 9: Adult Advanced Life Support: 2025 American Heart Association Guidelines for…](https://doi.org/10.1161/cir.0000000000001376) (2025)
- <sub>`toxico-130`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Herbal and supplement poisoning</b> (3)</summary>

**Order an ECG and digoxin level for vomiting in someone taking tejocote slimming pills?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* ECG, potassium and digoxin test now / treat as plant heart poison before results when rhythm or potassium is dangerous / stop the product and recheck when well
- *It depends on:* product name and seller, heart rate, vision change or weakness, potassium, last dose, kidney function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: yellow oleander in supplements
- *Documents:* [FDA Issues Warning About Certain Products Containing Toxic Yellow Oleander](https://www.fda.gov/food/alerts-advisories-safety-information/fda-issues-warning-about-certain-products-containing-toxic-yellow-oleander) (2026)
- <sub>`toxico-131`, checked by an AI acting as a specialist</sub>

**Test for lead alone or several metals in someone using ayurvedic or folk remedies?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* blood lead only / lead plus arsenic and mercury / test household members and the product too
- *It depends on:* product type and origin, belly pain or numbness, anemia, pregnancy, children sharing it, product sample available
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: lead in traditional medicines
- <sub>`toxico-132`, checked by an AI acting as a specialist</sub>

**Admit, or stop the product and retest, for liver injury from a supplement?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* stop all products and repeat tests within days / admit and call a liver transplant center / biopsy with steroid trial when autoimmune hepatitis is possible
- *It depends on:* jaundice, INR, confusion, enzyme pattern and trend, other causes excluded, autoimmune markers
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACG: drug-induced liver injury; AASLD: drug-induced liver injury
- *Documents:* [ACG Clinical Guideline: Diagnosis and Management of Idiosyncratic Drug-Induced Liver Injury](https://doi.org/10.14309/ajg.0000000000001259) (2021); [AASLD practice guidance on drug, herbal, and dietary supplement-induced liver injury](https://doi.org/10.1002/hep.32689) (2023)
- <sub>`toxico-133`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Household cleaner or detergent exposure</b> (2)</summary>

**Keep a child who bit a laundry pod at home, or send to hospital?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* watch at home with callback / emergency department now / ambulance now
- *It depends on:* repeated vomiting, drowsiness, cough or noisy breathing, drooling, eye contact, time since bite
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`toxico-134`, checked by an AI acting as a specialist</sub>

**Send in someone who coughs after mixing bleach with ammonia or acid?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* fresh air and home watch with callback / emergency department / ambulance now
- *It depends on:* breathlessness, wheeze, asthma or lung disease, minutes exposed, eye pain, symptoms after fresh air
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`toxico-135`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Hydrocarbon ingestion</b> (3)</summary>

**Keep a child home after a mouthful of gasoline or lamp oil?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* watch at home with callback / hospital watch for several hours / ambulance now
- *It depends on:* cough or choking at the time, breathing now, drowsiness, product thickness, toxic additives, travel time
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`toxico-136`, checked by an AI acting as a specialist</sub>

**X-ray the chest at once after a hydrocarbon swallow, or wait several hours?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* X-ray now for symptoms / delayed X-ray before discharge / no X-ray if well after the watch period
- *It depends on:* cough, breathing rate, oxygen level, fever, hours since exposure, alertness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`toxico-137`, checked by an AI acting as a specialist</sub>

**Add antibiotics or steroids for fever and lung shadows after inhaling a hydrocarbon?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* supportive care only / antibiotics / inhaled bronchodilator with supportive care / short steroid course
- *It depends on:* days since exposure, fever pattern, oxygen need, sputum and cultures, wheeze, new worsening after recovery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`toxico-138`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Hydrofluoric acid poisoning</b> (2)</summary>

**Send home after a small hydrofluoric acid splash once the pain settles?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* home with calcium gel and next-day check / watch for several hours / admit with heart monitoring
- *It depends on:* acid strength, area and site, delay before treatment, pain returning, ECG and calcium, ability to return
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATSDR: medical management guidelines for hydrogen fluoride
- *Documents:* [Medical Management Guidelines for Hydrogen Fluoride](https://wwwn.cdc.gov/TSp/MMG/MMGDetails.aspx?mmgid=1142&toxid=250)
- <sub>`toxico-139`, checked by an AI acting as a specialist</sub>

**Give calcium by vein before results after a large hydrofluoric acid burn or swallow?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* calcium and magnesium by vein now / ECG and calcium level first with drugs ready / calcium by mouth plus vein after a swallow
- *It depends on:* burn area and acid strength, swallowed or inhaled, QT interval, rhythm, time since exposure, tingling or spasm
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATSDR: medical management guidelines for hydrogen fluoride
- *Documents:* [Medical Management Guidelines for Hydrogen Fluoride](https://wwwn.cdc.gov/TSp/MMG/MMGDetails.aspx?mmgid=1142&toxid=250)
- <sub>`toxico-140`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Hydrogen sulfide and asphyxiant gases</b> (3)</summary>

**Tell callers to pull a collapsed worker from a pit or tank, or stay out?**

- *When:* Triage · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* stay out until crews with air supply arrive / pull out by attached line from outside / ventilate the space from outside
- *It depends on:* space type, victims down, line or harness attached, rescue crew arrival time, gas readings, victim visible and breathing
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* OSHA: permit-required confined spaces
- *Also faced in:* [Public health, travel and occupational medicine](public-health-travel-and-occupational-medicine.md)
- <sub>`toxico-141`, checked by an AI acting as a specialist</sub>

**Blame low oxygen alone for collapse near helium, nitrogen or dry ice, or test further?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* oxygen and supportive care alone / add carbon monoxide, cyanide and overdose testing / add brain imaging when waking is slow
- *It depends on:* gas source and closed space, recovery on oxygen, blood gas and lactate, carbon monoxide level, self-harm note, head injury or pills
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`toxico-142`, checked by an AI acting as a specialist</sub>

**Give an antidote after hydrogen sulfide knock-down, or oxygen and support alone?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* oxygen, ventilation and blood pressure support alone / add hydroxocobalamin / add sodium nitrite / add hyperbaric oxygen
- *It depends on:* minutes since exposure, still unconscious, blood pressure and lactate, cyanide or smoke also possible, antidote on site
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATSDR: medical management guidelines for chemical exposures
- <sub>`toxico-143`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Inhalant poisoning</b> (3)</summary>

**Avoid epinephrine and use a beta blocker for a dangerous rhythm after sniffing solvent?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* beta blocker without shocks when a stable pulse is present / shocks plus beta blocker, epinephrine avoided / shocks plus standard arrest drugs / shocks plus amiodarone or lidocaine
- *It depends on:* pulse or arrest, rhythm on ECG, substance and time, blood pressure, potassium, oxygen level
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`toxico-144`, checked by an AI acting as a specialist</sub>

**Give bicarbonate with potassium for weakness and acidosis after sniffing paint?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* potassium and fluids first, bicarbonate held / potassium with cautious bicarbonate / potassium plus breathing support in ICU
- *It depends on:* potassium level, blood pH, muscle and breathing strength, ECG, phosphate, kidney function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`toxico-145`, checked by an AI acting as a specialist</sub>

**Send home a teenager who has recovered after sniffing an inhalant?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* home after monitored watch / admit overnight / mental health review before leaving
- *It depends on:* time since use, ECG, potassium, oxygen level, self-harm intent, supervision and products at home
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`toxico-146`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Iron poisoning</b> (2)</summary>

**Start deferoxamine for a child after iron ingestion, or observe?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* observe with repeat levels / whole-bowel irrigation plus observation / deferoxamine / deferoxamine plus whole-bowel irrigation
- *It depends on:* elemental iron for weight, blood pressure, consciousness, acidosis, iron level timing, tablets on X-ray
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: deferoxamine label; AACT: whole-bowel irrigation
- *Documents:* [Position paper update: whole bowel irrigation for gastrointestinal decontamination of overdose…](https://doi.org/10.3109/15563650.2014.989326) (2015)
- <sub>`toxico-022`, checked by an AI acting as a specialist</sub>

**Stop deferoxamine in iron poisoning, or continue into a second day?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* stop and watch for relapse / continue with review every few hours / stop and call a liver center for liver injury
- *It depends on:* acidosis, alertness and blood pressure, iron level before the drug, liver tests, new breathlessness, kidney function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: deferoxamine label
- <sub>`toxico-270`, draft</sub>

</details>

<details>
<summary><b>Irritant gas exposure</b> (1)</summary>

**Discharge a symptom-free worker after irritant gas exposure, or observe for late lung injury?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* discharge with return advice after a brief water-soluble gas exposure / observe for several hours / observe up to a day for phosgene or nitrogen oxides
- *It depends on:* gas identity and solubility, length and concentration of exposure, oxygen level on exertion, asthma, chest X-ray, poison center advice
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATSDR: medical management guidelines for chemical exposures
- <sub>`toxico-023`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Isoniazid or refractory toxic seizures</b> (3)</summary>

**Give pyridoxine after a known isoniazid overdose or false morel meal before any seizure?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* give pyridoxine now / monitor with pyridoxine at the bedside / transfer to a hospital holding pyridoxine
- *It depends on:* amount taken, time since exposure, vomiting, acidosis, mushroom identification, pyridoxine stock
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Quebec poison centre: pyridoxine guidance
- *Documents:* [Pyridoxine](https://www.ciusss-capitalenationale.gouv.qc.ca/en/antidotes/pyridoxine)
- <sub>`toxico-147`, checked by an AI acting as a specialist</sub>

**Give pyridoxine now for seizures that will not stop when isoniazid is only suspected?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* pyridoxine plus benzodiazepine now / second-line seizure drug first / anesthetic and intubation plus pyridoxine
- *It depends on:* tuberculosis medicine in the home, response to benzodiazepine, severe acidosis, wild mushroom or rocket fuel exposure, pyridoxine stock
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Quebec poison centre: pyridoxine guidance; EXTRIP: isoniazid
- *Documents:* [Pyridoxine](https://www.ciusss-capitalenationale.gouv.qc.ca/en/antidotes/pyridoxine); [Extracorporeal treatments for isoniazid poisoning: Systematic review and recommendations from…](https://doi.org/10.1002/phar.2519) (2021)
- <sub>`toxico-148`, checked by an AI acting as a specialist</sub>

**Which drug next when a benzodiazepine fails to stop a seizure caused by poisoning?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* phenobarbital / propofol with intubation / levetiracetam while preparing an anesthetic / pyridoxine plus another sedative
- *It depends on:* suspected drug, QRS width, blood pressure, airway, benzodiazepine dose already given, possible isoniazid
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACMT/AACT: Choosing Wisely on phenytoin in poisoning
- *Documents:* [Ten Things Physicians and Patients Should Question (Choosing Wisely)](https://www.clintox.org/wp-content/uploads/2016/04/Choosing-Wisely-Recommendations_AACT_ACMT.pdf) (2015)
- <sub>`toxico-149`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Lead poisoning</b> (8)</summary>

**Test the children at home when a parent brings lead dust back from work?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* blood lead for young children now / blood lead for everyone at home plus dust control / dust control first with testing if the worker's level is raised
- *It depends on:* parent's job and blood lead, children's ages, work clothes washed at home, pregnancy in the home, past child lead tests, old paint
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: take-home lead exposure
- <sub>`toxico-262`, draft</sub>

**Book the vein lead test within days or weeks after a child's raised fingerstick?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Same-day vein test / Test within days / Test within weeks / Sooner if the source remains
- *It depends on:* fingerstick value, symptoms, child's age, known source, clean-hand collection, family travel
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: recommended actions by blood lead level
- <sub>`toxico-281`, draft</sub>

**Refer a young child for developmental help after a high blood lead, or follow at routine visits?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* refer to early intervention now / formal developmental testing now and before school / screening at routine visits
- *It depends on:* highest blood lead and how long raised, age, speech and behavior now, iron deficiency, family concern, source removed
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: childhood lead poisoning follow-up; AAP: lead toxicity
- <sub>`toxico-260`, draft</sub>

**Chelate a pregnant patient with a very high blood lead, or remove the source and retest?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* source removal, calcium and repeat levels / chelation with obstetric and toxicology team / chelation after the first trimester when safe to wait
- *It depends on:* blood lead and trend, weeks of pregnancy, symptoms, source removed, calcium intake, eating soil or clay
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: lead screening in pregnancy; CDC: lead and pregnancy
- <sub>`toxico-150`, checked by an AI acting as a specialist</sub>

**Remove bullet fragments because blood lead is rising?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* repeat levels without surgery / remove joint or accessible fragments / chelation before and after removal
- *It depends on:* fragment in or near a joint, blood lead trend, symptoms, surgical risk, pregnancy or plans, other lead sources
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: retained bullet fragments and lead
- <sub>`toxico-151`, checked by an AI acting as a specialist</sub>

**Which chelators for lead brain swelling now that dimercaprol is no longer made?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* edetate calcium by vein plus succimer by tube in ICU / start succimer and transfer for edetate calcium / add dimercaprol or unithiol when obtainable
- *It depends on:* seizures or coma, blood lead, chelators on site, bowel working for tube drugs, kidney function, transfer time
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: lead poisoning treatment; CDC: lead treatment
- <sub>`toxico-152`, checked by an AI acting as a specialist</sub>

**Which home should get the next lead inspection visit?**

- *When:* Hand over and follow up · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Highest blood lead first / Home with the youngest children first / Building with several cases first
- *It depends on:* child's blood lead, child's age, other children or pregnancy at home, building age, renovation under way, repeat cases
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: childhood lead poisoning prevention; EPA: lead in homes
- <sub>`toxico-276`, draft</sub>

**Let a child go home after chelation when the house may still hold lead?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Go home after clearance / Go to a lead-safe address / Stay in hospital until housing is found
- *It depends on:* inspection result, repairs done, other safe address, blood lead trend, siblings, family support
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* CDC: childhood lead poisoning prevention; AAP: lead toxicity
- <sub>`toxico-302`, draft</sub>

</details>

<details>
<summary><b>Lithium poisoning</b> (4)</summary>

**Dialyze a confused long-term lithium user whose level is only slightly raised?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* dialysis / fluids with repeat levels and nerve checks / continuous dialysis if blood pressure is low
- *It depends on:* confusion or seizures, kidney function, expected time for lithium to fall, other causes of confusion, bleeding risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* EXTRIP: lithium
- *Documents:* [Extracorporeal Treatment for Lithium Poisoning: Systematic Review and Recommendations from the…](https://doi.org/10.2215/cjn.10021014) (2015); [Haemodialysis for lithium poisoning: Translating EXTRIP recommendations into practical…](https://doi.org/10.1111/bcp.14212) (2020)
- <sub>`toxico-153`, checked by an AI acting as a specialist</sub>

**Dialyze for lithium toxicity, or treat with fluids and repeat levels?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* fluids with repeat levels / dialysis now / whole-bowel irrigation plus fluids
- *It depends on:* confusion or seizures, lithium level trend, kidney function, long-term use, slow-release product
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* EXTRIP: lithium
- *Documents:* [Extracorporeal Treatment for Lithium Poisoning: Systematic Review and Recommendations from the…](https://doi.org/10.2215/cjn.10021014) (2015); [Position paper update: whole bowel irrigation for gastrointestinal decontamination of overdose…](https://doi.org/10.3109/15563650.2014.989326) (2015)
- <sub>`toxico-025`, checked by an AI acting as a specialist</sub>

**Repeat dialysis when the lithium level rises again after the first session?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* second dialysis session / serial levels and watch / continuous dialysis
- *It depends on:* size of rebound, confusion or tremor, slow-release product, kidney function, time since session
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* EXTRIP: lithium
- *Documents:* [Extracorporeal Treatment for Lithium Poisoning: Systematic Review and Recommendations from the…](https://doi.org/10.2215/cjn.10021014) (2015)
- <sub>`toxico-154`, checked by an AI acting as a specialist</sub>

**Restart lithium or change the mood drug after recovery from lithium poisoning?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* restart lower with early levels / switch to another mood drug / hold until psychiatry and kidney review
- *It depends on:* cause of the episode, kidney function, past response, suicide risk, interacting drugs, lasting nerve signs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`toxico-155`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Local anesthetic toxicity</b> (2)</summary>

**Use smaller epinephrine doses in cardiac arrest caused by a local anesthetic?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* smaller epinephrine doses plus lipid / standard doses plus lipid / repeat lipid and call for heart-lung support
- *It depends on:* rhythm, drug injected, lipid emulsion given, pregnancy, time in arrest, heart-lung support access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASRA: local anesthetic toxicity
- *Documents:* [The Third American Society of Regional Anesthesia and Pain Medicine Practice Advisory on Local…](https://doi.org/10.1097/aap.0000000000000720) (2018); [American Society of Regional Anesthesia and Pain Medicine Local Anesthetic Systemic Toxicity…](https://doi.org/10.1136/rapm-2020-101986) (2021)
- <sub>`toxico-156`, checked by an AI acting as a specialist</sub>

**Discharge from the clinic once local anesthetic toxicity symptoms have settled?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* observe on site for hours / transfer for hospital monitoring / admit to ICU
- *It depends on:* seizure or heart signs, drug used, lipid emulsion given, time since recovery, heart or liver disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASRA: local anesthetic toxicity
- *Documents:* [The Third American Society of Regional Anesthesia and Pain Medicine Practice Advisory on Local…](https://doi.org/10.1097/aap.0000000000000720) (2018); [American Society of Regional Anesthesia and Pain Medicine Local Anesthetic Systemic Toxicity…](https://doi.org/10.1136/rapm-2020-101986) (2021)
- <sub>`toxico-157`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Marine sting</b> (2)</summary>

**Which first aid should a caller use for a jellyfish sting in North American waters?**

- *When:* Triage · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* tentacle removal then hot water immersion / vinegar rinse then hot water where the species suits it / seawater rinse and numbing cream when hot water is not at hand / emergency services now
- *It depends on:* region and likely species, tentacles on skin, pain severity, breathing or collapse, eye involvement
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: first aid
- <sub>`toxico-060`, checked by an AI acting as a specialist</sub>

**Image and explore a stingray or lionfish wound after hot water, or send home?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* hot water and wound care alone / imaging plus exploration / imaging, exploration and antibiotics / leave a deep trunk spine in place for surgery
- *It depends on:* pain after hot water, wound depth, chest or belly or neck wound, retained spine risk, diabetes or liver disease, tetanus status
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`toxico-061`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Medetomidine withdrawal</b> (2)</summary>

**Treat sudden vomiting and high blood pressure after fentanyl use as medetomidine withdrawal?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* treat for medetomidine plus opioid withdrawal / treat opioid withdrawal alone / investigate other causes first
- *It depends on:* speed of onset, heart rate, blood pressure, tremor, lack of diarrhea, local drug supply
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASAM: medetomidine intoxication and withdrawal; CDC: medetomidine in the illegal drug supply
- *Documents:* [Medetomidine in the U.S. Illegal Fentanyl Supply Increasing Risk for Overdose and Severe…](https://www.cdc.gov/han/php/notices/han00527.html) (2026); [2026 Health Advisory #2: Medetomidine Withdrawal](https://www.nyc.gov/assets/doh/downloads/pdf/han/advisory/2026/han-advisory-2-medetomidine-withdrawal.pdf) (2026)
- *Also faced in:* [Psychiatry and addiction](psychiatry-and-addiction.md)
- <sub>`toxico-026`, checked by an AI acting as a specialist</sub>

**Move to a dexmedetomidine infusion when clonidine is not controlling withdrawal?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* increase clonidine and opioid treatment / ICU transfer for dexmedetomidine infusion / clonidine patch plus injected drugs
- *It depends on:* vomiting, blood pressure, heart rate, agitation, opioid withdrawal control, ICU access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASAM: medetomidine intoxication and withdrawal; CDC: medetomidine in the illegal drug supply
- *Documents:* [Medetomidine in the U.S. Illegal Fentanyl Supply Increasing Risk for Overdose and Severe…](https://www.cdc.gov/han/php/notices/han00527.html) (2026); [2026 Health Advisory #2: Medetomidine Withdrawal](https://www.nyc.gov/assets/doh/downloads/pdf/han/advisory/2026/han-advisory-2-medetomidine-withdrawal.pdf) (2026)
- <sub>`toxico-027`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Medicine mix-up in a care home</b> (1)</summary>

**Send in a resident who took another resident's pills, or watch in the home?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Call poison center and watch for the time it advises / Send to hospital now / Call poison center and send if checks are not possible overnight
- *It depends on:* drugs and doses taken, usual medicines, kidney function, symptoms, nurse checks possible overnight, care wishes, time since taken and long-acting form
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* America's Poison Centers: out-of-hospital poisoning guidelines; AMDA: medication safety in long-term care
- <sub>`toxico-300`, draft</sub>

</details>

<details>
<summary><b>Medicines after overdose</b> (2)</summary>

**Restart the patient's usual medicines tonight, or hold them after an overdose?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Restart only essential drugs / Hold all and review in the morning / Restart all but the overdose drug
- *It depends on:* which drugs were taken, expected duration of effect, harm from missing doses, blood pressure, ECG, kidney function
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACMT: inpatient care of poisoning
- <sub>`toxico-290`, draft</sub>

**Which supply size when prescribing again after a recent overdose?**

- *When:* Hand over and follow up · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Few days at a time / Weekly packs / Full supply held by a relative / Switch to a safer drug
- *It depends on:* suicide risk, danger of the drug in overdose, family able to hold it, pharmacy access, cost, follow-up date
- *AI:* ● recommends. Today: early research
- *Guidance to check:* VA/DoD: suicide risk management
- <sub>`toxico-311`, draft</sub>

</details>

<details>
<summary><b>Metal poisoning</b> (8)</summary>

**Leave the house for a mercury spill, or clean it up at home?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* small-spill clean-up with ventilation / leave and call environmental responders / leave plus urine mercury tests
- *It depends on:* amount spilled, heated or vacuumed, carpet or hard floor, small children or pregnancy, cough or tremor, air reading
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATSDR: mercury toxicity; EPA: mercury spill clean-up
- <sub>`toxico-158`, checked by an AI acting as a specialist</sub>

**Act on a raised total urine arsenic, or order speciation after a seafood-free period?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* repeat with speciation after avoiding seafood / test well water and household / refer to toxicology now
- *It depends on:* seafood in past days, well water, symptoms, work exposure, nerve or skin findings, creatinine correction
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATSDR: arsenic toxicity
- *Documents:* [Arsenic Exposure, Assessment, Toxicity, Diagnosis, and Management: Guidance for Occupational…](https://doi.org/10.1097/jom.0000000000001485) (2018)
- <sub>`toxico-062`, checked by an AI acting as a specialist</sub>

**Act on a urine metal test taken after a chelating drug was given?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* disregard and retest without chelator / look for an exposure source / refer to toxicology
- *It depends on:* exposure history, symptoms, timing of chelator, recent seafood, reference range used
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACMT: post-chelator challenge urinary metal testing
- *Documents:* [Ten Things Physicians and Patients Should Question (Choosing Wisely)](https://www.clintox.org/wp-content/uploads/2016/04/Choosing-Wisely-Recommendations_AACT_ACMT.pdf) (2015)
- <sub>`toxico-028`, checked by an AI acting as a specialist</sub>

**Refer for hip revision when blood cobalt is raised with a metal-on-metal implant?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* repeat levels and image the hip / heart, thyroid and nerve tests plus orthopedic referral / urgent orthopedic referral for revision
- *It depends on:* blood cobalt and chromium, hip pain, heart or thyroid changes, hearing or vision change, soft tissue imaging, kidney function
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: metal-on-metal hip implants
- <sub>`toxico-063`, checked by an AI acting as a specialist</sub>

**Chelate for a raised blood mercury in a frequent fish eater, or change diet and retest?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* change fish intake and retest / look for non-diet sources and test urine / refer to toxicology for chelation decision
- *It depends on:* fish intake, mercury form tested, symptoms, pregnancy or plans, blood level trend, other mercury sources
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: advice about eating fish; ATSDR: mercury toxicity
- <sub>`toxico-064`, checked by an AI acting as a specialist</sub>

**Give Prussian blue for painful feet and hair loss before thallium is confirmed?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Prussian blue now with urine sent / Prussian blue plus dialysis when severe / urine result first when mild and late
- *It depends on:* onset of foot pain, hair loss, others ill, result turnaround, bowel movement, kidney function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: insoluble Prussian blue label
- *Documents:* [Radiation Countermeasures for Treatment of Internal Radiation Contamination](https://remm.hhs.gov/Countermeasures.pdf)
- <sub>`toxico-159`, checked by an AI acting as a specialist</sub>

**Start chelation for suspected acute arsenic poisoning before urine results?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* oral or tube succimer now / unithiol or dimercaprol by injection when obtainable / supportive care and urgent urine test first
- *It depends on:* severe vomiting and shock, heart rhythm and QT, time since exposure, nerve weakness, able to swallow, injected chelator obtainable
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATSDR: arsenic toxicity
- <sub>`toxico-160`, checked by an AI acting as a specialist</sub>

**Remove a worker from cadmium exposure when urine or blood markers rise?**

- *When:* Monitor · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* continue with repeat monitoring / tighter controls and earlier retest / medical removal from exposure
- *It depends on:* urine cadmium, blood cadmium, urine beta-2 microglobulin, kidney function, years exposed, smoking
- *AI:* ● recommends. Today: early research
- *Guidance to check:* OSHA: cadmium standard
- <sub>`toxico-029`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Metformin poisoning</b> (3)</summary>

**Treat a very high lactate on metformin as drug build-up, or look for sepsis and dead bowel first?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* stop metformin and start sepsis care plus bowel imaging / arrange dialysis for metformin build-up / do both at once
- *It depends on:* kidney function, metformin dose, blood pressure, abdominal pain, fever, lactate and pH trend
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: metformin label
- <sub>`toxico-161`, checked by an AI acting as a specialist</sub>

**Discharge a well patient after a metformin overdose when the first lactate is normal?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* observe and repeat lactate / admit for monitoring / clear for psychiatric care
- *It depends on:* amount taken, slow-release product, time since ingestion, kidney function, repeat lactate, vomiting
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`toxico-162`, checked by an AI acting as a specialist</sub>

**Dialyze for metformin lactic acidosis, or continue bicarbonate and support?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* dialysis now / supportive care with repeat lactate and pH / continuous dialysis when blood pressure is low
- *It depends on:* lactate and trend, blood pH, kidney function, blood pressure, consciousness, response to first hours of care
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* EXTRIP: metformin
- *Documents:* [Extracorporeal Treatment for Metformin Poisoning: Systematic Review and Recommendations From…](https://doi.org/10.1097/ccm.0000000000001002) (2015); [Retrospective evaluation of management guidelines for extracorporeal treatment of metformin…](https://doi.org/10.1080/15563650.2022.2156880) (2023)
- <sub>`toxico-163`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Methemoglobinemia</b> (3)</summary>

**Give methylene blue for methemoglobinemia, or oxygen and observation?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* oxygen and observation after stopping the cause / methylene blue / exchange transfusion or hyperbaric oxygen when methylene blue fails or is unsafe / ascorbic acid when nothing else is available
- *It depends on:* symptoms, methemoglobin level, G6PD status, serotonin-raising drugs, anemia, heart disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: life-threatening toxicity due to poisoning; FDA: methylene blue label
- *Documents:* [Part 10: Adult and Pediatric Special Circumstances of Resuscitation: 2025 American Heart…](https://doi.org/10.1161/cir.0000000000001380) (2025)
- <sub>`toxico-030`, checked by an AI acting as a specialist</sub>

**Give methylene blue to a blue infant with diarrhea or numbing gel exposure, or fluids first?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* methylene blue plus fluids now / fluids and acid correction with repeat level / exchange transfusion when methylene blue is unsafe
- *It depends on:* methemoglobin level, breathing and alertness, acidosis and dehydration, well water or benzocaine use, G6PD risk, age
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: life-threatening toxicity due to poisoning; FDA: benzocaine oral products
- *Documents:* [Part 10: Adult and Pediatric Special Circumstances of Resuscitation: 2025 American Heart…](https://doi.org/10.1161/cir.0000000000001380) (2025)
- <sub>`toxico-164`, checked by an AI acting as a specialist</sub>

**Discharge after one methylene blue dose when dapsone caused the methemoglobinemia?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* admit with repeat levels / repeat methylene blue plus repeated charcoal / discharge after a normal late level
- *It depends on:* repeat methemoglobin level, hours since dose, dapsone amount, hemolysis, G6PD status, kidney function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: methylene blue label
- <sub>`toxico-165`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Methylxanthine overdose</b> (3)</summary>

**Admit a teenager with vomiting and a racing heart after caffeine tablets or energy drinks?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* monitored emergency observation / hospital admission / discharge with advice once settled
- *It depends on:* amount and form, heart rate and rhythm, potassium, vomiting, stimulant medicine, heart disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`toxico-166`, checked by an AI acting as a specialist</sub>

**Dialyze for theophylline poisoning before seizures or rhythm trouble start?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* dialysis plus repeat charcoal / repeat charcoal with serial levels / transfer to a dialysis center
- *It depends on:* theophylline level and trend, acute or long-term exposure, age, vomiting that blocks charcoal, blood pressure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* EXTRIP: theophylline
- *Documents:* [Extracorporeal treatment for theophylline poisoning: systematic review and recommendations…](https://doi.org/10.3109/15563650.2015.1014907) (2015)
- <sub>`toxico-167`, checked by an AI acting as a specialist</sub>

**Give a beta blocker for a fast heart rate with low blood pressure after caffeine or theophylline?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* fluids and benzodiazepine first / short-acting beta blocker with close monitoring / vasopressor plus short-acting beta blocker
- *It depends on:* rhythm, blood pressure, asthma, potassium, heart pumping on ultrasound, seizure risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`toxico-168`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Mushroom poisoning</b> (3)</summary>

**Repeat kidney tests for weeks after wild mushrooms when first results are normal?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* repeat creatinine over two to three weeks / one repeat within days / admit under a kidney team when creatinine rises
- *It depends on:* mushroom identification, day of first symptoms, thirst or flank pain, creatinine, others ill, kidney disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`toxico-169`, checked by an AI acting as a specialist</sub>

**Admit a patient whose vomiting began many hours after eating wild mushrooms?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* admit with liver monitoring / transfer to a transplant center / observe with repeat liver tests
- *It depends on:* delay to symptoms, liver enzymes, INR, kidney function, hydration, mushroom identification
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACG: acute liver failure; AASLD: acute liver failure
- *Documents:* [Acute Liver Failure Guidelines](https://doi.org/10.14309/ajg.0000000000002340) (2023)
- <sub>`toxico-031`, checked by an AI acting as a specialist</sub>

**Add silibinin, penicillin or acetylcysteine for suspected death cap poisoning?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* fluids plus acetylcysteine / add intravenous silibinin / add penicillin when silibinin is unavailable / early transplant center transfer with drug treatment
- *It depends on:* delay to vomiting, liver enzymes and INR, mushroom identification, hours since meal, urine output, silibinin access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACG: acute liver failure; AASLD: acute liver failure
- *Documents:* [Acute Liver Failure Guidelines](https://doi.org/10.14309/ajg.0000000000002340) (2023)
- <sub>`toxico-170`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Nicotine poisoning</b> (2)</summary>

**Send a toddler who swallowed nicotine liquid or a pouch to hospital, or watch at home?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* watch at home with callback / emergency department by car / ambulance now
- *It depends on:* strength and amount missing, age and weight, vomiting, time since exposure, drowsiness, travel time
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Health Advisory: Increase in Nicotine Pouch-Related Cases Reported to U.S. Poison Centers](https://poisoncenters.org/news-alerts/13543426) (2025)
- <sub>`toxico-171`, checked by an AI acting as a specialist</sub>

**Give atropine for a slow heart rate and heavy secretions after nicotine poisoning?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* atropine plus airway support / airway support and watch / early intubation
- *It depends on:* breathing strength, secretions, heart rate, blood pressure, muscle weakness, seizures
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`toxico-172`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Nitrous oxide toxicity</b> (2)</summary>

**Image for a clot when a heavy nitrous oxide user has leg pain, headache or breathlessness?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* image the vein or lung now / clotting blood test first / brain vein imaging too
- *It depends on:* amount and length of use, leg swelling, oxygen level, new headache or focal signs, homocysteine, other clot risks
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: nitrous oxide inhalation
- *Documents:* [FDA Advises Consumers Not to Inhale Nitrous Oxide Products](https://www.fda.gov/food/alerts-advisories-safety-information/fda-advises-consumers-not-inhale-nitrous-oxide-products) (2025)
- <sub>`toxico-173`, checked by an AI acting as a specialist</sub>

**Order an urgent spine MRI for numb or weak legs after nitrous oxide use?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* spine MRI now with treatment started / treat first and MRI if unclear or worse / nerve conduction tests plus treatment
- *It depends on:* speed of onset, bladder or bowel trouble, sensory level, reflexes, back pain or fever, walking ability
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`toxico-174`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Novel opioids and sedative mixtures</b> (8)</summary>

**Give antibiotics for a deep wound in a xylazine user, or wound care alone?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* wound care without antibiotics / wound care plus antibiotics / urgent surgical review plus antibiotics
- *It depends on:* spreading redness, pus, fever, exposed bone or tendon, pain out of proportion, blood flow to limb
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`toxico-175`, checked by an AI acting as a specialist</sub>

**Operate on a xylazine wound with exposed bone or tendon, or keep dressing it?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* dressings and enzyme cleaning plus addiction care / surgical cleaning and graft / amputation
- *It depends on:* wound trend, bone infection, limb function, continued drug use, nutrition, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`toxico-176`, checked by an AI acting as a specialist</sub>

**Start long-term seizure medicine after a first seizure linked to kratom?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* no long-term drug and stop kratom / EEG and imaging, then decide / start antiseizure drug now
- *It depends on:* number of seizures, amount and strength used, other drugs, EEG, brain imaging, plan to stop
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`toxico-177`, checked by an AI acting as a specialist</sub>

**Try naloxone in a drowsy, slow-breathing patient who took tianeptine?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* naloxone plus airway support and ECG monitoring / airway support and ECG monitoring alone / intubate
- *It depends on:* breathing rate, pupils, QT and QRS width, seizures, other drugs taken, opioid dependence
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: tianeptine products; Local policy
- *Documents:* [New "Gas Station Heroin" Tianeptine Product Trend](https://www.fda.gov/consumers/health-fraud-scams/new-gas-station-heroin-tianeptine-product-trend) (2025)
- <sub>`toxico-178`, checked by an AI acting as a specialist</sub>

**Start with a larger naloxone dose when a nitazene is suspected, or repeat usual doses?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* usual doses repeated to effect with ventilation / larger first dose with ventilation / ventilation then infusion
- *It depends on:* breathing or cardiac arrest, response so far, local drug alerts, opioid dependence, ventilation available
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: opioid-associated emergencies
- *Documents:* [Are high doses of naloxone required for nitazene overdoses?](https://doi.org/10.1136/emermed-2026-216211) (2026)
- <sub>`toxico-179`, checked by an AI acting as a specialist</sub>

**Give more naloxone when breathing has recovered but the patient still will not wake?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* hold naloxone, watch breathing and look for another cause / give one more dose / head CT now
- *It depends on:* breathing rate, oxygen and carbon dioxide, naloxone already given, glucose, head injury signs, local sedative adulterants
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: medetomidine in the illegal drug supply; AHA: opioid-associated emergencies
- *Documents:* [Medetomidine in the U.S. Illegal Fentanyl Supply Increasing Risk for Overdose and Severe…](https://www.cdc.gov/han/php/notices/han00527.html) (2026)
- <sub>`toxico-180`, checked by an AI acting as a specialist</sub>

**Keep a patient overnight after naloxone when an unusually long-acting opioid is suspected?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* usual watch then home with naloxone / extended or overnight monitoring / ICU with naloxone infusion
- *It depends on:* naloxone doses needed, sleepiness returning, oxygen level, local drug alerts, other sedatives taken, someone at home
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: opioid-associated emergencies
- *Documents:* [Letter to North Carolina Clinicians on cychlorphine (formal title not shown)](https://www.darenc.gov/home/showpublisheddocument/17435/639166088097300000) (2026)
- <sub>`toxico-181`, checked by an AI acting as a specialist</sub>

**Treat a slow heart rate after suspected medetomidine, or watch it?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* monitor with fluids and no drugs / atropine / fluids plus vasopressor / temporary pacing
- *It depends on:* blood pressure, skin and urine output, ECG rhythm, alertness, other heart-slowing drugs, oxygen level
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASAM: medetomidine intoxication and withdrawal; CDC: medetomidine in the illegal drug supply
- *Documents:* [Medetomidine in the U.S. Illegal Fentanyl Supply Increasing Risk for Overdose and Severe…](https://www.cdc.gov/han/php/notices/han00527.html) (2026)
- <sub>`toxico-182`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Opioid overdose</b> (6)</summary>

**Supply take-home naloxone before discharge to someone who uses any street drug?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* hand over naloxone now / prescribe naloxone / hand over naloxone plus drug-checking supplies
- *It depends on:* drug use pattern, past overdose, prescribed opioids, people at home, access to a pharmacy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: overdose prevention; ASAM: opioid use disorder
- *Documents:* [The ASAM/AAAP Clinical Practice Guideline on the Management of Stimulant Use Disorder](https://doi.org/10.1097/adm.0000000000001299) (2024)
- <sub>`toxico-032`, checked by an AI acting as a specialist</sub>

**Is repeat overdose likely enough to start close outreach after a nonfatal opioid overdose?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* naloxone kit, offer of buprenorphine or methadone, and standard referral / the same plus a clinic visit within days / the same plus frequent peer outreach through the first month / addiction care in hospital before discharge
- *It depends on:* past overdoses, treatment accepted today, naloxone at home, opioid use disorder medication started or not, sedative or alcohol use, recent jail or hospital release, housing and mental illness
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASAM: opioid use disorder
- *Documents:* [Predicting Mortality Risk After a Hospital or Emergency Department Visit for Nonfatal Opioid…](https://doi.org/10.1007/s11606-020-06405-w) (2021); [One-Year Mortality of Patients After Emergency Department Treatment for Nonfatal Opioid…](https://doi.org/10.1016/j.annemergmed.2019.04.020) (2020)
- <sub>`toxico-256`, draft</sub>

**Reverse this overdose with naloxone or with longer-acting nalmefene?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* ventilation support plus naloxone / ventilation support plus nalmefene / ventilation support alone while reversal drug comes
- *It depends on:* breathing or cardiac arrest, opioid likely involved, opioid dependence, naloxone already given, time to hospital, observation capacity
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACMT: nalmefene for opioid overdose; FDA: nalmefene label
- <sub>`toxico-033`, checked by an AI acting as a specialist</sub>

**Repeat naloxone when breathing stays slow, or support breathing and seek another cause?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* repeat naloxone / start a naloxone infusion / assisted ventilation and search for another cause / intubate
- *It depends on:* breathing rate, oxygen level, response to first dose, long-acting opioid or sedative adulterant, head injury, glucose
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: opioid-associated emergencies; CDC: medetomidine in the illegal drug supply
- *Documents:* [Medetomidine in the U.S. Illegal Fentanyl Supply Increasing Risk for Overdose and Severe…](https://www.cdc.gov/han/php/notices/han00527.html) (2026)
- <sub>`toxico-034`, checked by an AI acting as a specialist</sub>

**Stop the naloxone infusion now, or wean it first?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop and watch closely / Lower in steps / Continue until morning
- *It depends on:* breathing rate, carbon dioxide trace, hours on infusion, opioid type and duration, kidney function, withdrawal signs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACMT: opioid overdose
- <sub>`toxico-292`, draft</sub>

**Start buprenorphine before discharge after an opioid overdose?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* start under the tongue or by weekly injection now / supply for home start / refer for methadone / follow-up visit only
- *It depends on:* withdrawal score, time since last opioid, methadone use, sedative use, naloxone or nalmefene given, patient preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACEP: opioids in the emergency department; ASAM: opioid use disorder
- *Documents:* [Clinical Policy: Critical Issues Related to Opioids in Adult Patients Presenting to the…](https://doi.org/10.1016/j.annemergmed.2020.06.049) (2020); [The ASAM National Practice Guideline for the Treatment of Opioid Use Disorder: 2020 Focused…](https://doi.org/10.1097/adm.0000000000000633) (2020)
- <sub>`toxico-035`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Opioid withdrawal</b> (5)</summary>

**How to calm severe agitation in an opioid user just after naloxone?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* reassure and wait for naloxone to fade / buprenorphine / antipsychotic or small sedative dose with monitoring
- *It depends on:* oxygen level, stimulant or sedative co-use, heart rate and pressure, vomiting, time since naloxone, danger to staff
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`toxico-183`, checked by an AI acting as a specialist</sub>

**Start buprenorphine at standard, high or gradual low doses in a fentanyl user?**

- *When:* Choose treatment · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* standard start / high-dose start / low-dose start with continued opioid
- *It depends on:* withdrawal score, time since last use, past precipitated withdrawal, methadone use, setting
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASAM: buprenorphine for people using high-potency opioids
- *Documents:* [ASAM Clinical Considerations: Buprenorphine Treatment of Opioid Use Disorder for Individuals…](https://doi.org/10.1097/adm.0000000000001202) (2023)
- <sub>`toxico-036`, checked by an AI acting as a specialist</sub>

**Which breathing support for lung fluid that appears after naloxone?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* oxygen by mask / pressure mask / intubate and ventilate
- *It depends on:* oxygen level, alertness, vomiting, blood pressure, chest imaging, aspiration signs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`toxico-184`, checked by an AI acting as a specialist</sub>

**Which opioid plan for a ward patient with acute pain and fentanyl withdrawal?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* short-acting opioid plus methadone / short-acting opioid plus low-dose buprenorphine start / split buprenorphine doses / nerve block added
- *It depends on:* pain source, withdrawal score, recent fentanyl amount, QT interval, breathing risk, surgery planned
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASAM: opioid use disorder
- *Documents:* [The ASAM National Practice Guideline for the Treatment of Opioid Use Disorder: 2020 Focused…](https://doi.org/10.1097/adm.0000000000000633) (2020)
- <sub>`toxico-185`, checked by an AI acting as a specialist</sub>

**Which treatment for a patient in withdrawal who refuses buprenorphine?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* methadone / clonidine or lofexidine plus symptom drugs / short-acting opioid while in hospital
- *It depends on:* reason for refusal, blood pressure, QT interval, last opioid use, treatment goal, setting
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASAM: opioid use disorder; FDA: lofexidine label
- *Documents:* [The ASAM National Practice Guideline for the Treatment of Opioid Use Disorder: 2020 Focused…](https://doi.org/10.1097/adm.0000000000000633) (2020)
- <sub>`toxico-186`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Overdose ECG checks</b> (1)</summary>

**Repeat the ECG soon, in a few hours, or not at all after this overdose?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat within the hour / Repeat at the expected peak / Stop after this normal one
- *It depends on:* drug taken, first QRS and QT, time since swallowing, slow-release form, potassium, symptoms
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACMT: poisoning with heart effects
- <sub>`toxico-279`, draft</sub>

</details>

<details>
<summary><b>Overdose monitoring</b> (1)</summary>

**Take this overdose patient off the heart monitor?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Take off now / Keep until the next ECG / Keep overnight
- *It depends on:* drug taken, hours since swallowing, last ECG, symptoms, electrolytes, slow-release form
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACMT: poisoning with heart effects; AHA: in-hospital ECG monitoring
- <sub>`toxico-293`, draft</sub>

</details>

<details>
<summary><b>Overdose prevention supplies</b> (1)</summary>

**Offer drug test strips with naloxone when this patient goes home?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Give strips and naloxone / Give naloxone and a program address / Arrange a visit from a peer worker
- *It depends on:* drug use pattern, past overdose, state law, interest, ability to use them, supply in the department
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: overdose prevention
- <sub>`toxico-305`, draft</sub>

</details>

<details>
<summary><b>Oxygen reading after exposure</b> (1)</summary>

**Order co-oximetry when the finger oxygen reading looks normal after smoke or a numbing spray?**

- *When:* Diagnose · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Send a co-oximetry blood gas now / Use a finger device first then confirm / Treat with oxygen while sending out
- *It depends on:* type of exposure, headache or confusion, skin color, blood color, reading that won't rise on oxygen, test on site
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACEP: carbon monoxide poisoning; ACMT: methemoglobinemia
- <sub>`toxico-308`, draft</sub>

</details>

<details>
<summary><b>Pesticide poisoning</b> (5)</summary>

**Decontaminate a sick pesticide-exposed patient first, or start treatment at the same time?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* decontaminate and treat together / decontaminate first / lifesaving treatment first in protective gear
- *It depends on:* breathing, secretions, clothing contamination, staff protection, number of patients
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATSDR: medical management guidelines for chemical exposures; CDC: chemical emergencies
- <sub>`toxico-037`, checked by an AI acting as a specialist</sub>

**ICU or monitored ward for an adult with mild signs after organophosphate exposure?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* monitored ward with repeated strength and breathing checks / ICU now / discharge after a symptom-free watch for small skin contact
- *It depends on:* consciousness, QT interval, oxygen level and secretions, muscle strength, product stored in fat, swallowed or skin contact
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* EPA: recognition and management of pesticide poisonings
- *Documents:* [Recognition and Management of Pesticide Poisonings: Sixth Edition](https://epa.gov/pesticide-worker-safety/recognition-and-management-pesticide-poisonings) (2013); [Glasgow Coma Scale score and QTc interval in the prognosis of organophosphate poisoning](https://doi.org/10.1197/j.aem.2004.03.018) (2004)
- <sub>`toxico-255`, draft</sub>

**Add pralidoxime to atropine for organophosphate poisoning?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* atropine plus pralidoxime / atropine alone with ventilation support
- *It depends on:* weakness, breathing, time since exposure, product type, secretions, response to atropine
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: life-threatening toxicity due to poisoning; FDA: pralidoxime label
- *Documents:* [Part 10: Adult and Pediatric Special Circumstances of Resuscitation: 2025 American Heart…](https://doi.org/10.1161/cir.0000000000001380) (2025)
- <sub>`toxico-038`, checked by an AI acting as a specialist</sub>

**Keep raising atropine in organophosphate poisoning, or slow down?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* keep doubling until the chest is clear / change to an infusion / lower the dose for atropine excess
- *It depends on:* chest secretions and wheeze, heart rate, blood pressure, sweating, confusion with fever, bowel sounds
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: life-threatening toxicity due to poisoning
- *Documents:* [Part 10: Adult and Pediatric Special Circumstances of Resuscitation: 2025 American Heart…](https://doi.org/10.1161/cir.0000000000001380) (2025)
- <sub>`toxico-187`, checked by an AI acting as a specialist</sub>

**Remove the breathing tube once organophosphate secretions settle, or wait?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* extubate now with close watch / keep ventilated until neck strength returns / nerve stimulation test first
- *It depends on:* neck and shoulder strength, breathing capacity, days since poisoning, secretions, product stored in fat, consciousness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* EPA: recognition and management of pesticide poisonings
- *Documents:* [Recognition and Management of Pesticide Poisonings: Sixth Edition](https://epa.gov/pesticide-worker-safety/recognition-and-management-pesticide-poisonings) (2013)
- <sub>`toxico-188`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Pill identification</b> (1)</summary>

**Trust a phone photo or pill imprint to name a swallowed tablet?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Accept the match / Have a pharmacist check the real tablet / Treat as unknown and observe
- *It depends on:* clear imprint, legal or street source, match to household medicines, symptoms, child or adult, tablet in hand
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* America's Poison Centers: poison center standards
- <sub>`toxico-316`, draft</sub>

</details>

<details>
<summary><b>Poison center calls</b> (5)</summary>

**Which waiting call should the poison center answer first?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Caller with a sick patient first / Hospital call about treatment first / Callback queue for well patients
- *It depends on:* caller type, symptoms now, substance named, patient age, minutes on hold, staff free
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* America's Poison Centers: poison center standards
- <sub>`toxico-274`, draft</sub>

**Which hospital should the poison center send this patient to?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Nearest emergency department / Children's hospital / Center with dialysis and toxicology
- *It depends on:* age, symptoms, likely antidote, need for dialysis or child ICU, travel time, ambulance rules
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* America's Poison Centers: out-of-hospital poisoning guidelines
- <sub>`toxico-298`, draft</sub>

**Send this poisoned caller in by ambulance, or by family car?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Call an ambulance / Family car with a second adult / Stay home with callbacks
- *It depends on:* symptoms now, drug that acts suddenly, self-harm intent, calm driver available, distance, age
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* America's Poison Centers: out-of-hospital poisoning guidelines
- <sub>`toxico-299`, draft</sub>

**Put this poison center call through to the on-call toxicologist?**

- *When:* Choose treatment · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Connect the toxicologist now / Handle by protocol and recheck soon / Ask a senior specialist first
- *It depends on:* severity, rare poison, antidote or dialysis question, child or pregnancy, doctor asks, outside the written protocol
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* America's Poison Centers: poison center standards
- <sub>`toxico-285`, draft</sub>

**Which open poison center cases should the toxicologist review first?**

- *When:* Monitor · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Worsening patient first / Late-danger drug first / Case with an antidote question first
- *It depends on:* severity now, drug with late effects, antidote in use, hospital's request, hours since last update, age
- *AI:* ● recommends. Today: early research
- *Guidance to check:* America's Poison Centers: poison center standards; ACMT: medical toxicology consultation
- <sub>`toxico-275`, draft</sub>

</details>

<details>
<summary><b>Product poisoning</b> (1)</summary>

**Which agency should hear about a product that poisoned this patient?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* FDA safety report / Consumer product agency report / State health department / Poison center record only
- *It depends on:* product type, severity of harm, sample kept, other cases, label and lot, work exposure
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: MedWatch; CPSC: product injury reports
- <sub>`toxico-306`, draft</sub>

</details>

<details>
<summary><b>Radiation exposure</b> (5)</summary>

**Operate first or decontaminate first for a radiation-contaminated trauma patient?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* lifesaving surgery first with staff protected / undress and wipe during resuscitation / full decontamination before non-urgent surgery
- *It depends on:* airway and bleeding, blood pressure, survey reading, contaminated wound or shrapnel, staff protection and dose badges
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* HHS: Radiation Emergency Medical Management
- *Documents:* [Management Modifiers for Treating Radiation Exposure and Contamination](https://remm.hhs.gov/exposurecontam_modifiers.htm) (2022)
- <sub>`toxico-189`, checked by an AI acting as a specialist</sub>

**Admit tonight or repeat counts at home after possible high-dose radiation?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* admit to a center with blood cancer or transplant care / observe with blood counts several times a day / home with next-day counts
- *It depends on:* hours to first vomiting, lymphocyte count trend, location and shielding, burns or trauma, age, pregnancy
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* HHS: Radiation Emergency Medical Management
- *Documents:* [Management Modifiers for Treating Radiation Exposure and Contamination](https://remm.hhs.gov/exposurecontam_modifiers.htm) (2022); [Radiation Exposure: Diagnose and Manage Acute Radiation Syndrome (ARS)](https://remm.hhs.gov/exposureonly.htm) (2026)
- <sub>`toxico-190`, checked by an AI acting as a specialist</sub>

**Reassure or refer a pregnant patient after exposure in a radiation accident?**

- *When:* Risk and prognosis · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* routine care with reassurance / formal fetal dose estimate and specialist review / counseling on continuing or ending the pregnancy
- *It depends on:* weeks of pregnancy, estimated dose to the fetus, internal contamination, mother's blood counts, patient wishes, state law
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: radiation and pregnancy
- <sub>`toxico-191`, checked by an AI acting as a specialist</sub>

**Start growth factors after high-dose radiation before blood counts fall?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* white cell growth factor now / white cell plus platelet growth factor now / serial counts first / early transplant center referral
- *It depends on:* estimated dose, lymphocyte trend, burns or trauma, age, pregnancy, drug supply
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* HHS: Radiation Emergency Medical Management; FDA: romiplostim label
- *Documents:* [Radiation Exposure: Diagnose and Manage Acute Radiation Syndrome (ARS)](https://remm.hhs.gov/exposureonly.htm) (2026)
- <sub>`toxico-192`, checked by an AI acting as a specialist</sub>

**Which blocking or removal drug to start before the swallowed or inhaled isotope is confirmed?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* potassium iodide for likely radioactive iodine / Prussian blue for likely cesium / DTPA for likely plutonium, americium or curium / urine and body counting first
- *It depends on:* likely isotope, body survey after washing, nose swabs, wound contamination, kidney function, pregnancy or child
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* HHS: Radiation Emergency Medical Management; FDA: potassium iodide in radiation emergencies
- *Documents:* [Managing Internal Radiation Contamination](https://remm.hhs.gov/int_contamination.htm) (2026)
- <sub>`toxico-193`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Rat poison exposure</b> (5)</summary>

**Isolate a patient who swallowed phosphide pellets to protect staff from gas?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* negative-pressure room with vomit sealed / treat outdoors or in the decontamination area / usual resuscitation room with staff respirators and extra airflow
- *It depends on:* product name, vomiting, garlic or fishy smell, staff with headache or cough, room airflow, patient stability
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATSDR: medical management guidelines for chemical exposures
- <sub>`toxico-194`, checked by an AI acting as a specialist</sub>

**Keep home, book a later INR or send in now after swallowing long-acting rat poison?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* home watch without blood tests / INR two to three days later / emergency department now with repeat INR
- *It depends on:* active ingredient and amount, self-harm intent, bleeding or bruising, already on a blood thinner, repeated intake, pregnancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* America's Poison Centers: long-acting anticoagulant rodenticides
- *Documents:* [Long-acting anticoagulant rodenticide poisoning: an evidence-based consensus guideline for…](https://doi.org/10.1080/15563650600795487) (2007)
- <sub>`toxico-195`, checked by an AI acting as a specialist</sub>

**Send home a well person after swallowing bromethalin or strychnine bait?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* home watch after a tiny accidental taste / hospital observation for nerve signs / charcoal plus admission
- *It depends on:* which poison and strength, amount for body weight, self-harm intent, tremor or muscle spasms, hours since swallowing, child
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* EPA: recognition and management of pesticide poisonings
- *Documents:* [Recognition and Management of Pesticide Poisonings: Sixth Edition](https://epa.gov/pesticide-worker-safety/recognition-and-management-pesticide-poisonings) (2013)
- <sub>`toxico-196`, checked by an AI acting as a specialist</sub>

**Which reversal for a patient bleeding from long-acting rat poison?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* clotting factor concentrate plus intravenous vitamin K / plasma plus intravenous vitamin K / intravenous vitamin K alone for minor bleeding
- *It depends on:* bleeding site, blood pressure, INR, fluid tolerance, past clots, factor products on site
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* EPA: recognition and management of pesticide poisonings
- *Documents:* [Recognition and Management of Pesticide Poisonings: Sixth Edition](https://epa.gov/pesticide-worker-safety/recognition-and-management-pesticide-poisonings) (2013)
- <sub>`toxico-197`, checked by an AI acting as a specialist</sub>

**Stop high-dose oral vitamin K weeks or months after rat poison, or continue?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* continue the same dose / step down with frequent INR / trial stop with INR within days
- *It depends on:* INR trend, INR days after a missed dose, rat poison blood level, tablets taken reliably, repeat exposure risk, cost and supply
- *AI:* ● recommends. Today: early research
- *Guidance to check:* EPA: recognition and management of pesticide poisonings
- *Documents:* [Recognition and Management of Pesticide Poisonings: Sixth Edition](https://epa.gov/pesticide-worker-safety/recognition-and-management-pesticide-poisonings) (2013)
- <sub>`toxico-198`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Salicylate poisoning</b> (7)</summary>

**Send a woman in late pregnancy to the emergency department after a small accidental aspirin excess?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* same-day obstetric or clinic review / emergency department / home watch with callback
- *It depends on:* amount for weight, week of pregnancy, symptoms, self-harm intent, bleeding, fetal movement
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* America's Poison Centers: salicylate poisoning
- *Documents:* [Salicylate poisoning: an evidence-based consensus guideline for out-of-hospital management](https://doi.org/10.1080/15563650600907140) (2007)
- <sub>`toxico-199`, checked by an AI acting as a specialist</sub>

**Send a young child who tasted oil of wintergreen to the emergency department?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* emergency department / wash skin and watch at home with callbacks / ambulance
- *It depends on:* amount beyond a taste, product strength, age and weight, vomiting, breathing, skin or mouth exposure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* America's Poison Centers: salicylate poisoning
- *Documents:* [Salicylate poisoning: an evidence-based consensus guideline for out-of-hospital management](https://doi.org/10.1080/15563650600907140) (2007)
- <sub>`toxico-200`, checked by an AI acting as a specialist</sub>

**Keep repeating salicylate levels when the first one is low?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* repeat levels and blood gas until clearly falling / one repeat level / no repeat if the history is firm
- *It depends on:* coated tablets, amount taken, time since ingestion, fast breathing or ringing ears, acid-base pattern
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACMT: salicylate toxicity
- *Documents:* [Guidance document: management priorities in salicylate toxicity](https://doi.org/10.1007/s13181-013-0362-3) (2015)
- <sub>`toxico-201`, checked by an AI acting as a specialist</sub>

**Test an older adult with confusion and fast breathing for salicylate poisoning?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* salicylate level plus sepsis workup / sepsis workup and blood gas, level only if unexplained
- *It depends on:* aspirin or topical salicylate use, acid-base pattern, fever, hearing change, kidney function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACMT: salicylate toxicity
- *Documents:* [Guidance document: management priorities in salicylate toxicity](https://doi.org/10.1007/s13181-013-0362-3) (2015)
- <sub>`toxico-039`, checked by an AI acting as a specialist</sub>

**Intubate a tiring patient with severe salicylate poisoning, or avoid it and dialyze first?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* bicarbonate and urgent dialysis while breathing unaided / intubate with matched high ventilation, bicarbonate and dialysis
- *It depends on:* breathing effort, oxygen level and lung fluid, blood pH and carbon dioxide, consciousness, time to dialysis, operator skill
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACMT: salicylate toxicity
- *Documents:* [Guidance document: management priorities in salicylate toxicity](https://doi.org/10.1007/s13181-013-0362-3) (2015)
- <sub>`toxico-041`, checked by an AI acting as a specialist</sub>

**Start dialysis for salicylate poisoning now, or continue urine alkalinization?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* dialysis plus alkalinization / alkalinization with frequent levels
- *It depends on:* mental state, blood pH, level trend, kidney function, fluid in the lungs, older age
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* EXTRIP: salicylates; ACMT: salicylate toxicity
- *Documents:* [Extracorporeal Treatment for Salicylate Poisoning: Systematic Review and Recommendations From…](https://doi.org/10.1016/j.annemergmed.2015.03.031) (2015); [Guidance document: management priorities in salicylate toxicity](https://doi.org/10.1007/s13181-013-0362-3) (2015)
- <sub>`toxico-040`, checked by an AI acting as a specialist</sub>

**Give potassium with bicarbonate for salicylate poisoning while potassium is still normal?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* add potassium from the start / bicarbonate alone with frequent potassium checks / hold potassium and arrange dialysis for kidney failure
- *It depends on:* potassium trend, kidney function, urine pH, urine output, ECG, vomiting
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACMT: salicylate toxicity
- *Documents:* [Guidance document: management priorities in salicylate toxicity](https://doi.org/10.1007/s13181-013-0362-3) (2015)
- <sub>`toxico-202`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Scorpion sting</b> (1)</summary>

**Give antivenom to a child with nerve signs after a scorpion sting, or sedate and observe?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* give antivenom / sedation and pain relief with monitoring / transfer for antivenom
- *It depends on:* eye movements, limb jerking, secretions, breathing, age, antivenom supply
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: scorpion antivenom label
- <sub>`toxico-042`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Seafood and food toxins</b> (5)</summary>

**Label flushing after tuna as fish allergy for life, or as spoiled-fish histamine poisoning?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* call it histamine poisoning and allow fish again / allergy testing before eating fish again / avoid fish and carry epinephrine until tested
- *It depends on:* minutes to onset, others ill from the same fish, past meals of that fish without trouble, wheeze or low blood pressure, tryptase result, asthma
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: food poisoning from marine toxins; AAAAI/ACAAI: anaphylaxis
- *Documents:* [Food Poisoning from Marine Toxins, CDC Yellow Book, 2026 edition](https://pubmed.ncbi.nlm.nih.gov/41818498/) (2025)
- <sub>`toxico-203`, checked by an AI acting as a specialist</sub>

**Admit to ICU for tingling lips after shellfish or puffer fish, or observe?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* ICU with repeated breathing tests / monitored bed with frequent checks / early intubation before transfer
- *It depends on:* spread of weakness, breathing capacity trend, swallowing and voice, hours since eating, blood pressure, amount eaten
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: food poisoning from marine toxins
- *Documents:* [Food Poisoning from Marine Toxins, CDC Yellow Book, 2026 edition](https://pubmed.ncbi.nlm.nih.gov/41818498/) (2025)
- <sub>`toxico-204`, checked by an AI acting as a specialist</sub>

**Give mannitol for nerve symptoms of ciguatera, or treat symptoms only?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* fluids and symptom relief / mannitol after fluids are replaced / gabapentin or amitriptyline for lasting symptoms
- *It depends on:* hours since the fish meal, severity of nerve signs, dehydration, blood pressure and heart rate, kidney function
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: food poisoning from marine toxins
- *Documents:* [Food Poisoning from Marine Toxins, CDC Yellow Book, 2026 edition](https://pubmed.ncbi.nlm.nih.gov/41818498/) (2025)
- <sub>`toxico-205`, checked by an AI acting as a specialist</sub>

**Request botulism antitoxin before laboratory confirmation?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* call the health department and give antitoxin now / admit and test first when signs are doubtful / infant antitoxin product for babies
- *It depends on:* drooping eyelids and double vision, descending weakness, breathing capacity, home-canned food or injection drug use, infant or adult, others ill
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: botulism clinical guidelines
- *Documents:* [Clinical Guidelines for Diagnosis and Treatment of Botulism, 2021](https://doi.org/10.15585/mmwr.rr7002a1) (2021)
- *Also faced in:* [Neurology and stroke](neurology-and-stroke.md), [Public health, travel and occupational medicine](public-health-travel-and-occupational-medicine.md)
- <sub>`toxico-206`, checked by an AI acting as a specialist</sub>

**Report one suspected seafood poisoning tonight, or wait for proof?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* phone the health department now and freeze leftovers / routine report next working day / report after the toxin result
- *It depends on:* toxin suspected, others who ate the same meal, leftover fish available, restaurant or lot known, state reporting rule
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* CDC: marine toxin outbreaks; State or provincial law: reportable diseases
- <sub>`toxico-207`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Sedative overdose</b> (3)</summary>

**Give flumazenil to a deeply sedated patient after benzodiazepine exposure?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* supportive care without flumazenil / flumazenil / intubate and ventilate
- *It depends on:* long-term benzodiazepine use, seizure history, co-ingested drugs, ECG, breathing, child or procedural sedation
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: life-threatening toxicity due to poisoning
- *Documents:* [Part 10: Adult and Pediatric Special Circumstances of Resuscitation: 2025 American Heart…](https://doi.org/10.1161/cir.0000000000001380) (2025); [2023 American Heart Association Focused Update on the Management of Patients With Cardiac…](https://doi.org/10.1161/cir.0000000000001161) (2023)
- <sub>`toxico-066`, checked by an AI acting as a specialist</sub>

**Dialyze for long coma from phenobarbital poisoning, or continue repeat charcoal and support?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* repeat charcoal and ventilator support / dialysis plus repeat charcoal / transfer to a dialysis center
- *It depends on:* length of coma, need for a ventilator, shock, level trend despite charcoal, bowel function, kidney function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* EXTRIP: barbiturates
- *Documents:* [Extracorporeal treatment for barbiturate poisoning: recommendations from the EXTRIP Workgroup](https://doi.org/10.1053/j.ajkd.2014.04.031) (2014)
- <sub>`toxico-264`, draft</sub>

**Remove the breathing tube from this waking overdose patient now?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Remove now / Do a breathing trial first / Wait until morning
- *It depends on:* follows commands, cough and secretions, drug half-life, rhythm and blood pressure, aspiration, agitation, staff on hand
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCCM: liberation from ventilation
- <sub>`toxico-294`, draft</sub>

</details>

<details>
<summary><b>Sedative withdrawal</b> (4)</summary>

**Treat fever and new spasticity in a patient with a baclofen pump as withdrawal?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* give replacement drug and check the pump now / treat for withdrawal and infection together / look first for infection or drug-induced rigidity
- *It depends on:* pump refill date, alarm, muscle tone, itching, mental state, infection signs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: intrathecal baclofen label
- <sub>`toxico-043`, checked by an AI acting as a specialist</sub>

**Restart gabapentin or pregabalin when agitation follows its sudden stop in hospital?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* restart at a kidney-adjusted dose then taper / treat with a benzodiazepine / look for another cause first
- *It depends on:* dose and length of use, days stopped, kidney function, seizures, opioid or alcohol use, other causes of delirium
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: gabapentin label; FDA: pregabalin label
- <sub>`toxico-208`, checked by an AI acting as a specialist</sub>

**Restart the benzodiazepine or use phenobarbital for severe withdrawal in hospital?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* restart the usual drug / long-acting benzodiazepine / phenobarbital / benzodiazepine infusion in ICU
- *It depends on:* seizure or delirium, drug and dose, last use, opioids on board, breathing risk, swallowing
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASAM: benzodiazepine tapering
- *Documents:* [Joint Clinical Practice Guideline on Benzodiazepine Tapering: Considerations When Risks…](https://doi.org/10.1007/s11606-025-09499-2) (2025)
- <sub>`toxico-209`, checked by an AI acting as a specialist</sub>

**Which drug to replace phenibut in a patient with withdrawal agitation?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* baclofen / benzodiazepine / baclofen plus benzodiazepine / phenobarbital
- *It depends on:* daily amount, last use, hallucinations, seizures, kidney function, other sedatives
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`toxico-210`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Self-harm overdose</b> (7)</summary>

**Which step when an overdose caller hangs up or stops talking?**

- *When:* Triage · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Send ambulance and police now / Keep calling back while tracing / Reach a family contact nearby
- *It depends on:* stated intent, drug and amount, symptoms heard, address or phone trace, others at home, past calls
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* America's Poison Centers: poison center standards; SAMHSA: crisis care
- <sub>`toxico-286`, draft</sub>

**Accept organs for transplant from a person who died of poisoning?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* refer and use organs the poison spares / wait for clearance and retest function / decline the organs at risk
- *It depends on:* poison taken, organs it is known to damage, time since exposure, trend in organ function tests, biopsy or scan findings, recipient urgency
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* OPTN: deceased donor evaluation; Local policy
- <sub>`toxico-259`, draft</sub>

**Treat a self-harm patient who refuses the antidote?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* treat under emergency or mental health law / keep persuading and reassess capacity / respect refusal
- *It depends on:* decision-making capacity, intoxication, suicidal intent, time left for benefit, local law
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* State or provincial law: consent and emergency treatment; Local policy
- <sub>`toxico-044`, checked by an AI acting as a specialist</sub>

**Honor an existing do-not-resuscitate order after a deliberate overdose?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* treat the reversible poisoning fully / time-limited treatment with urgent ethics and family review / comfort care in line with the order
- *It depends on:* date and reason for the order, chance of full reversal, underlying illness, decision-maker's view, past capacity, state or provincial law
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* State or provincial law: advance directives; Local policy
- <sub>`toxico-268`, draft</sub>

**Which step when a caller refuses advice to go to hospital?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Explain the danger and solve the barrier / Bring in a trusted person / Send emergency help anyway
- *It depends on:* self-harm or accident, danger of the drug, clear thinking, age, reason for refusal, someone with them
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* America's Poison Centers: poison center standards
- <sub>`toxico-318`, draft</sub>

**Clear an overdose patient for psychiatric care now, or keep medical observation?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* clear for psychiatric care / extend observation / admit medically
- *It depends on:* time since ingestion, slow-release product, mental state, repeat ECG, acetaminophen level, vital signs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACEP: adult psychiatric patient in the emergency department
- *Documents:* [Clinical Policy: Critical Issues in the Diagnosis and Management of the Adult Psychiatric…](https://doi.org/10.1016/j.annemergmed.2017.01.036) (2017)
- <sub>`toxico-045`, checked by an AI acting as a specialist</sub>

**Give a patient's own pills back at discharge after an overdose?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Return to a trusted person / Return a small essential supply / Destroy with the patient's consent
- *It depends on:* suicide risk now, which drugs, still prescribed or not, family able to hold them, state law on property
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* Joint Commission: suicide risk reduction
- <sub>`toxico-303`, draft</sub>

</details>

<details>
<summary><b>Serotonin toxicity</b> (4)</summary>

**Add cyproheptadine to sedation for moderate serotonin toxicity?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* stop the drugs and give a benzodiazepine alone / add cyproheptadine by mouth or tube / escalate to intubation and cooling
- *It depends on:* clonus and tremor, temperature, agitation after benzodiazepine, able to swallow or tube in place, drugs taken, urine retention
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`toxico-211`, checked by an AI acting as a specialist</sub>

**Paralyze and intubate a rigid, overheated patient with severe serotonin toxicity?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* sedation and active cooling with close recheck / sedation, paralysis, intubation and active cooling
- *It depends on:* core temperature, muscle rigidity, consciousness, response to benzodiazepine, acidosis, muscle enzymes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`toxico-212`, checked by an AI acting as a specialist</sub>

**Stop linezolid or a needed opioid when tremor and clonus appear alongside an antidepressant?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* stop the trigger and switch / hold the antidepressant and keep the needed drug under watch / stop both and monitor
- *It depends on:* which opioid or antibiotic, other choices for the infection or pain, temperature, clonus, antidepressant half-life
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: linezolid and serotonin drugs warning; FDA: opioid class warnings on serotonin syndrome
- *Documents:* [FDA Drug Safety Communication: Serious CNS reactions possible when linezolid (Zyvox) is given…](https://www.fda.gov/Drugs/DrugSafety/ucm265305.htm) (2011)
- <sub>`toxico-213`, checked by an AI acting as a specialist</sub>

**Send home tonight a symptom-free patient after an overdose of several serotonin drugs?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* clear for psychiatric care after a set watch / extend monitored observation / admit overnight
- *It depends on:* drugs taken, monoamine oxidase inhibitor, slow-release product, time since ingestion, clonus and temperature, self-harm risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* America's Poison Centers: selective serotonin reuptake inhibitor poisoning; Local policy
- *Documents:* [Selective serotonin reuptake inhibitor poisoning: An evidence-based consensus guideline for…](https://doi.org/10.1080/15563650701285289) (2007)
- <sub>`toxico-214`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Slow-release overdose</b> (2)</summary>

**Give charcoal before bowel irrigation, or go straight to irrigation?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Charcoal first then irrigation / Irrigation alone / Charcoal alone / Neither with close monitoring
- *It depends on:* drug that binds charcoal or not, time since swallowing, airway safety, bowel sounds, tablets seen on X-ray
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* AACT: whole bowel irrigation; AACT: single-dose activated charcoal
- <sub>`toxico-284`, draft</sub>

**Stop bowel irrigation now, or keep it running?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop now / Continue until clear / Pause and take an X-ray
- *It depends on:* color of the output, tablets still on X-ray, drug levels rising, belly swelling, vomiting, blood pressure
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AACT: whole bowel irrigation
- *Documents:* [Position paper update: whole bowel irrigation for gastrointestinal decontamination of overdose…](https://doi.org/10.3109/15563650.2014.989326) (2015)
- <sub>`toxico-291`, draft</sub>

</details>

<details>
<summary><b>Smoke and cyanide poisoning</b> (4)</summary>

**Give hydroxocobalamin to a fire victim before cyanide can be confirmed?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* give now / oxygen and airway care then reassess / give only if shock or high lactate appears
- *It depends on:* soot in the airway, consciousness, blood pressure, lactate, cardiac arrest, burn size
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: life-threatening toxicity due to poisoning; FDA: hydroxocobalamin label
- *Documents:* [Part 10: Adult and Pediatric Special Circumstances of Resuscitation: 2025 American Heart…](https://doi.org/10.1161/cir.0000000000001380) (2025)
- <sub>`toxico-046`, checked by an AI acting as a specialist</sub>

**Draw blood before hydroxocobalamin goes in, or give it at once?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Draw while the drug is mixed / Give at once without waiting / Give, then warn the lab about color effects
- *It depends on:* shock or arrest, line in place, minutes the draw would take, need for carbon monoxide result, staff free
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: hydroxocobalamin labeling
- <sub>`toxico-283`, draft</sub>

**Repeat hydroxocobalamin when shock persists after the first dose?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* second dose now / add sodium thiosulfate through another line / treat bleeding, burns or heart failure first
- *It depends on:* blood pressure and lactate trend, arrest at the scene, carbon monoxide level, burns or trauma bleeding, second kit on site
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: life-threatening toxicity due to poisoning; FDA: hydroxocobalamin label
- *Documents:* [Part 10: Adult and Pediatric Special Circumstances of Resuscitation: 2025 American Heart…](https://doi.org/10.1161/cir.0000000000001380) (2025)
- <sub>`toxico-215`, checked by an AI acting as a specialist</sub>

**Stop nitroprusside for possible cyanide build-up, or lower the rate?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* stop and switch blood pressure drug / stop and give a cyanide antidote / lower the rate and repeat blood gas soon when stable
- *It depends on:* infusion rate and hours, rising lactate or acidosis, new confusion, kidney and liver function, blood pressure needs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: nitroprusside label
- <sub>`toxico-216`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Snakebite</b> (14)</summary>

**Which way to get antivenom for a bite from a captive foreign snake?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* bring zoo antivenom to the patient / move the patient to the antivenom / pressure wrap and early ventilation for nerve venom while it comes
- *It depends on:* exact species, nerve weakness, bleeding, hours since bite, nearest zoo stock, transfer time
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`toxico-217`, checked by an AI acting as a specialist</sub>

**Treat a bite as venomous when nobody saw the snake?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Treat as venomous and watch / Repeat exam and blood tests over hours / Clean the wound and watch for a set time
- *It depends on:* puncture marks, swelling and pain, region and season, numbness or weakness, clotting tests, time since bite
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Expert panel: pit viper envenomation
- <sub>`toxico-317`, draft</sub>

**Discharge a person with a pit viper bite and no swelling, or watch longer?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* discharge after a full watch with normal repeat tests / overnight observation / longer stay for rattlesnakes with nerve venom
- *It depends on:* hours since bite, snake species, repeat clotting tests, bite site, small child or pregnancy, rattlesnake region with nerve venom
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Wilderness Medical Society: pit viper bites
- *Documents:* [Wilderness Medical Society Clinical Practice Guidelines for the Treatment of Pit Viper…](https://doi.org/10.1177/10806032261451823) (2026); [Guidelines for the Management of Pit Viper Envenomations in the United States and Canada](https://doi.org/10.1016/j.annemergmed.2026.10.019) (2026)
- <sub>`toxico-218`, checked by an AI acting as a specialist</sub>

**Give antivenom after a coral snake bite before weakness appears?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* give early / admit and give at first sign / transfer to a center holding antivenom / ICU with ventilation ready when no antivenom can be found
- *It depends on:* snake identification, fang marks, bite region, bulbar signs, breathing capacity, antivenom supply and expiry date
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: coral snake antivenin label
- *Documents:* [Notification of Emergency Date Extension for North American Coral Snake Antivenin (Equine) 10…](https://www.pfizerhospitalus.com/sites/default/files/news_announcements/Antivenin%20Emergency%20Date%20Extension%20Customer%20Letter%20FINAL%203-2-26.pdf) (2026)
- <sub>`toxico-048`, checked by an AI acting as a specialist</sub>

**Give antivenom for a pit viper bite now, or observe for progression?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* give antivenom / observe with repeat examinations and labs / transfer for antivenom
- *It depends on:* spread of swelling, clotting tests, platelets, blood pressure, bite site, snake region
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Wilderness Medical Society: pit viper bites
- *Documents:* [Wilderness Medical Society Clinical Practice Guidelines for the Treatment of Pit Viper…](https://doi.org/10.1177/10806032261451823) (2026); [Guidelines for the Management of Pit Viper Envenomations in the United States and Canada](https://doi.org/10.1016/j.annemergmed.2026.10.019) (2026)
- <sub>`toxico-047`, checked by an AI acting as a specialist</sub>

**Give antivenom in pregnancy when a pit viper bite causes only limb swelling?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* antivenom plus fetal monitoring / fetal monitoring with repeat limb checks and labs / transfer to a center with obstetric care
- *It depends on:* spread of swelling, clotting tests, weeks of pregnancy, fetal heart tracing, bleeding or contractions, antivenom allergy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Wilderness Medical Society: pit viper bites
- *Documents:* [Wilderness Medical Society Clinical Practice Guidelines for the Treatment of Pit Viper…](https://doi.org/10.1177/10806032261451823) (2026); [Guidelines for the Management of Pit Viper Envenomations in the United States and Canada](https://doi.org/10.1016/j.annemergmed.2026.10.019) (2026)
- <sub>`toxico-219`, checked by an AI acting as a specialist</sub>

**Perform fasciotomy for a tense swollen limb after snakebite, or give more antivenom first?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* more antivenom and remeasure / fasciotomy / surgical review with serial pressures
- *It depends on:* measured compartment pressure, pain, pulses, antivenom given, clotting, child or adult
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Wilderness Medical Society: pit viper bites; ACMT/AACT: Choosing Wisely on snakebite fasciotomy
- *Documents:* [Wilderness Medical Society Clinical Practice Guidelines for the Treatment of Pit Viper…](https://doi.org/10.1177/10806032261451823) (2026); [Guidelines for the Management of Pit Viper Envenomations in the United States and Canada](https://doi.org/10.1016/j.annemergmed.2026.10.019) (2026); [Ten Things Physicians and Patients Should Question (Choosing Wisely)](https://www.clintox.org/wp-content/uploads/2016/04/Choosing-Wisely-Recommendations_AACT_ACMT.pdf) (2015)
- <sub>`toxico-049`, checked by an AI acting as a specialist</sub>

**Schedule more antivenom after control of a pit viper bite, or give only if swelling returns?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* scheduled maintenance doses / extra doses only for recurrence / switch to a longer-lasting antivenom
- *It depends on:* antivenom product, snake species and region, vials needed for control, swelling trend, clotting tests, distance from hospital
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Wilderness Medical Society: pit viper bites
- *Documents:* [Wilderness Medical Society Clinical Practice Guidelines for the Treatment of Pit Viper…](https://doi.org/10.1177/10806032261451823) (2026); [Guidelines for the Management of Pit Viper Envenomations in the United States and Canada](https://doi.org/10.1016/j.annemergmed.2026.10.019) (2026)
- <sub>`toxico-220`, checked by an AI acting as a specialist</sub>

**Release a tourniquet on a snakebitten limb now, or get antivenom ready first?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Release now with monitoring / Prepare antivenom then release / Loosen in stages with expert advice
- *It depends on:* time the tourniquet has been on, limb color and pulse, snake type, symptoms, antivenom on hand, monitoring
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* Expert panel: pit viper envenomation; WMS: pit viper envenomation
- <sub>`toxico-282`, draft</sub>

**Mix antivenom now, or wait for the treatment decision?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Mix now / Bring vials to the bedside unmixed / Keep in the pharmacy until ordered
- *It depends on:* speed of swelling, low blood pressure or bleeding, mixing time, vials on hand, cost of waste, doctor on the way
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Expert panel: pit viper envenomation
- <sub>`toxico-289`, draft</sub>

**Give more antivenom when clotting tests worsen days later without bleeding?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* close watch with repeat tests / more antivenom / antivenom plus blood products only if bleeding starts
- *It depends on:* platelets, fibrinogen and INR, bleeding, antivenom product, blood thinner use, fall risk, repeat test access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Wilderness Medical Society: pit viper bites
- *Documents:* [Wilderness Medical Society Clinical Practice Guidelines for the Treatment of Pit Viper…](https://doi.org/10.1177/10806032261451823) (2026); [Guidelines for the Management of Pit Viper Envenomations in the United States and Canada](https://doi.org/10.1016/j.annemergmed.2026.10.019) (2026)
- <sub>`toxico-221`, checked by an AI acting as a specialist</sub>

**Restart antivenom after an allergic reaction during the infusion?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* treat the reaction and restart slowly / switch to another antivenom / stop and give supportive care
- *It depends on:* airway swelling or low blood pressure, speed of infusion, venom effects still present, antivenom product, asthma, epinephrine response
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Wilderness Medical Society: pit viper bites; FDA: crotalidae antivenom label
- *Documents:* [Wilderness Medical Society Clinical Practice Guidelines for the Treatment of Pit Viper…](https://doi.org/10.1177/10806032261451823) (2026); [Guidelines for the Management of Pit Viper Envenomations in the United States and Canada](https://doi.org/10.1016/j.annemergmed.2026.10.019) (2026)
- <sub>`toxico-222`, checked by an AI acting as a specialist</sub>

**Which interval for remeasuring swelling after a pit viper bite?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Frequent checks until spread stops / Hourly checks / Wider spacing before discharge
- *It depends on:* time since bite, speed of spread, antivenom given, bite on hand or face, blood results, age
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Expert panel: pit viper envenomation
- *Documents:* [Guidelines for the Management of Pit Viper Envenomations in the United States and Canada](https://doi.org/10.1016/j.annemergmed.2026.10.019) (2026)
- <sub>`toxico-280`, draft</sub>

**Repeat clotting tests after discharge from a treated rattlesnake bite?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* repeat tests twice in the first week / one early repeat / test only for symptoms
- *It depends on:* low platelets or fibrinogen in hospital, antivenom product, blood thinner use, planned surgery, home distance, new bruising
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Wilderness Medical Society: pit viper bites
- *Documents:* [Wilderness Medical Society Clinical Practice Guidelines for the Treatment of Pit Viper…](https://doi.org/10.1177/10806032261451823) (2026); [Guidelines for the Management of Pit Viper Envenomations in the United States and Canada](https://doi.org/10.1016/j.annemergmed.2026.10.019) (2026)
- <sub>`toxico-223`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Spider bite</b> (2)</summary>

**Treat a necrotic skin sore blamed on a spider as a recluse bite or as infection?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* treat as skin infection with drainage or antibiotics / wound care as recluse bite with blood tests / biopsy and wider workup
- *It depends on:* recluse native range, spider seen, number of sores, pus or abscess, fever, dark urine or anemia
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`toxico-067`, checked by an AI acting as a specialist</sub>

**Give antivenom for severe black widow bite pain, or use pain and muscle relaxant drugs alone?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* opioid plus benzodiazepine alone / antivenom after failed pain control / antivenom early
- *It depends on:* pain despite opioids, blood pressure, age, pregnancy, horse serum allergy or asthma, antivenom supply
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: black widow spider antivenin label
- <sub>`toxico-068`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Stimulant poisoning</b> (6)</summary>

**Treat high blood pressure in a pregnant stimulant user as preeclampsia?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* treat as both while tests run / treat as preeclampsia with magnesium / sedate and repeat pressure and tests
- *It depends on:* weeks pregnant, urine protein, platelets and liver tests, headache or vision change, hours since use, fetal status
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: preeclampsia; ASAM: stimulant use disorder
- *Documents:* [The ASAM/AAAP Clinical Practice Guideline on the Management of Stimulant Use Disorder](https://doi.org/10.1097/adm.0000000000001299) (2024)
- <sub>`toxico-224`, checked by an AI acting as a specialist</sub>

**Release a well person who swallowed a drug bag into police custody, or keep watching?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* watch in hospital for a set symptom-free period / admit until bag passes / CT first, then decide
- *It depends on:* drug and wrapping, time swallowed, heart rate and temperature, imaging result, observation possible in custody, reliability
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASAM: stimulant use disorder
- *Documents:* [The ASAM/AAAP Clinical Practice Guideline on the Management of Stimulant Use Disorder](https://doi.org/10.1097/adm.0000000000001299) (2024)
- <sub>`toxico-225`, checked by an AI acting as a specialist</sub>

**Use ice-water immersion or another cooling method for stimulant overheating?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* sedation plus ice-water immersion / sedation plus evaporative cooling and ice packs / intubation and paralysis plus rapid cooling
- *It depends on:* core temperature, mental state, rhythm, airway, equipment, staffing
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: life-threatening toxicity due to poisoning; ASAM: stimulant use disorder
- *Documents:* [The ASAM/AAAP Clinical Practice Guideline on the Management of Stimulant Use Disorder](https://doi.org/10.1097/adm.0000000000001299) (2024)
- <sub>`toxico-050`, checked by an AI acting as a specialist</sub>

**Which drug next when a benzodiazepine fails to calm stimulant agitation?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* repeat benzodiazepine / add an antipsychotic / ketamine with airway monitoring / phenobarbital or propofol in ICU
- *It depends on:* danger to patient and staff, temperature, psychosis, breathing, QT interval, vein access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASAM: stimulant use disorder
- *Documents:* [The ASAM/AAAP Clinical Practice Guideline on the Management of Stimulant Use Disorder](https://doi.org/10.1097/adm.0000000000001299) (2024)
- <sub>`toxico-226`, checked by an AI acting as a specialist</sub>

**Which drug next when fast heart rate and high pressure outlast sedation in stimulant toxicity?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* more sedation / labetalol or carvedilol / short-acting vasodilator or nitroglycerin / dexmedetomidine
- *It depends on:* organ damage signs, chest pain, heart rate, asthma or heart failure, cocaine or methamphetamine, sedation level
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASAM: stimulant use disorder
- *Documents:* [The ASAM/AAAP Clinical Practice Guideline on the Management of Stimulant Use Disorder](https://doi.org/10.1097/adm.0000000000001299) (2024)
- <sub>`toxico-227`, checked by an AI acting as a specialist</sub>

**Which step next when the QRS stays wide after bicarbonate in cocaine toxicity?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* concentrated saline or more bicarbonate / lidocaine / lipid emulsion / heart-lung support
- *It depends on:* blood pressure, rhythm, blood pH, sodium and potassium, seizures, amount taken or leaking packet
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: life-threatening toxicity due to poisoning; ASAM: stimulant use disorder
- *Documents:* [The ASAM/AAAP Clinical Practice Guideline on the Management of Stimulant Use Disorder](https://doi.org/10.1097/adm.0000000000001299) (2024)
- <sub>`toxico-228`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Thyroid hormone overdose</b> (2)</summary>

**Watch at home a well child who swallowed someone's thyroid tablets?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* home watch with callbacks over several days / clinic visit with thyroid level / emergency department
- *It depends on:* amount and strength, hormone type, age and weight, heart disease, time since ingestion, reliable caregiver
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`toxico-229`, checked by an AI acting as a specialist</sub>

**Treat palpitations and agitation days after a thyroid hormone overdose, or watch?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* beta blocker / watch with repeat vital signs / beta blocker plus a bile acid binder
- *It depends on:* heart rate, temperature, age, heart disease, asthma, hormone type and thyroid level
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATA: hyperthyroidism
- *Documents:* [2016 American Thyroid Association Guidelines for Diagnosis and Management of Hyperthyroidism…](https://doi.org/10.1089/thy.2016.0229) (2016)
- <sub>`toxico-230`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Toxic alcohol poisoning</b> (12)</summary>

**Send in a toddler who swallowed hand sanitizer, or watch at home?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* watch at home with food and callback / hospital for glucose and alcohol level / hospital with methanol tests too
- *It depends on:* lick or gulp, product alcohol type and recall, weight, drowsiness, vomiting, time since swallowed
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Characterizing Exposures to Methanol-based Hand Sanitizers During the COVID-19 Pandemic: Use…](https://doi.org/10.1017/dmp.2024.346) (2025)
- <sub>`toxico-231`, checked by an AI acting as a specialist</sub>

**Call in well drinking companions after one confirmed methanol poisoning?**

- *When:* Choose tests · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* bring all in for blood gas and levels / test only those with symptoms / phone check with repeat calls
- *It depends on:* same bottle or source, amount and time, vision or stomach symptoms, ethanol taken too, ability to trace
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`toxico-232`, checked by an AI acting as a specialist</sub>

**Rule out methanol or antifreeze poisoning when the osmol gap is normal?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* treat anyway and send specific levels / send levels and repeat blood gas soon / look for another cause of acidosis
- *It depends on:* hours since drinking, anion gap and pH, lactate, vision change, kidney function, ethanol level
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`toxico-233`, checked by an AI acting as a specialist</sub>

**Continue full treatment or turn to comfort care in deep coma after methanol poisoning?**

- *When:* Risk and prognosis · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* full treatment for a set period then repeat examination / add brain imaging and specialist outlook review first / comfort care now
- *It depends on:* depth of coma without sedation, brainstem reflexes, blood pH, brain imaging, breathing arrest, known patient wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Prognostic Factors of Outcome in Methanol Poisoning; an 8-year Retrospective Cross-sectional…](https://pubmed.ncbi.nlm.nih.gov/33134965/) (2020)
- <sub>`toxico-253`, draft</sub>

**Add dialysis to fomepizole for methanol or ethylene glycol poisoning?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* fomepizole plus dialysis / fomepizole alone with frequent blood gases
- *It depends on:* blood pH, anion gap, vision, kidney function, alcohol level, coma or seizures
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* EXTRIP: methanol; EXTRIP: ethylene glycol
- *Documents:* [Extracorporeal treatment for ethylene glycol poisoning: systematic review and recommendations…](https://doi.org/10.1186/s13054-022-04227-2) (2023)
- <sub>`toxico-052`, checked by an AI acting as a specialist</sub>

**Add folinic acid, thiamine or pyridoxine to fomepizole in toxic alcohol poisoning?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* folinic acid for methanol / thiamine and pyridoxine for ethylene glycol / all three until identified / fomepizole without vitamins
- *It depends on:* methanol or ethylene glycol suspected, acidosis, vision change, heavy drinking or poor diet, dialysis planned
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AACT: methanol poisoning; AACT: ethylene glycol poisoning
- <sub>`toxico-234`, checked by an AI acting as a specialist</sub>

**Give ethanol when fomepizole is not in the hospital?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* ethanol while obtaining fomepizole / transfer at once for fomepizole and dialysis / ethanol plus dialysis here
- *It depends on:* time to get fomepizole, pH and vision, ethanol already on board, alertness, liver disease, child or adult
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AACT: methanol poisoning; AACT: ethylene glycol poisoning
- <sub>`toxico-235`, checked by an AI acting as a specialist</sub>

**Give fomepizole before methanol or ethylene glycol levels are back?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* give now / repeat blood gas and gaps in an hour
- *It depends on:* unexplained acidosis, osmolar gap, visual symptoms, kidney injury, history, result turnaround
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: fomepizole label; AACT: methanol poisoning
- <sub>`toxico-051`, checked by an AI acting as a specialist</sub>

**Add a steroid or erythropoietin for sight loss after methanol, or standard treatment alone?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* fomepizole, dialysis and folinic acid alone / add high-dose steroid / add erythropoietin with steroid
- *It depends on:* hours since drinking, visual acuity, optic disc appearance, pH corrected, dialysis done, clot and infection risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`toxico-267`, draft</sub>

**Change the fomepizole timing when dialysis starts or stops?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Dose again at dialysis start / Shorten the interval during dialysis / Return to the usual interval
- *It depends on:* time of the last dose, dialysis start and length, type of dialysis, alcohol level, acid level
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: fomepizole labeling; EXTRIP: dialysis for toxic alcohols
- <sub>`toxico-310`, draft</sub>

**Stop fomepizole when the toxic alcohol level is low but still detectable?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* stop and recheck blood gas / continue until undetectable / continue only while acidosis lasts
- *It depends on:* last level and trend, blood pH, kidney function, dialysis running or stopped, symptoms, level turnaround time
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: fomepizole label
- <sub>`toxico-236`, checked by an AI acting as a specialist</sub>

**Who acts on a toxic alcohol level that returns from a distant lab overnight?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Treating doctor by direct call / Poison center relays it / ICU charge nurse pages the night doctor
- *It depends on:* antidote running, expected result time, night cover, dialysis plan, lab phone numbers, patient moved or not
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* Joint Commission: critical result communication
- <sub>`toxico-307`, draft</sub>

</details>

<details>
<summary><b>Toxic plant exposure</b> (5)</summary>

**Send in a child who chewed a houseplant, berry or pokeweed, or watch at home?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* home watch with poison center callback / emergency visit today / ambulance now
- *It depends on:* plant name and how sure, part and amount swallowed, drooling or mouth swelling, vomiting or drowsiness, age, caregiver able to watch
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* America's Poison Centers: out-of-hospital management
- <sub>`toxico-237`, checked by an AI acting as a specialist</sub>

**Act on a phone app's name for an eaten wild plant, or get an expert to check it?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* send photos and the plant to an expert through the poison center / treat as the most dangerous look-alike until named / use the app's name only to guide questions while watching in hospital
- *It depends on:* photo quality, whole plant or fragment available, deadly look-alikes in the region, symptoms now, time since eating, foraged or garden plant
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* America's Poison Centers: out-of-hospital management
- <sub>`toxico-238`, checked by an AI acting as a specialist</sub>

**Admit a well person who swallowed castor or rosary pea beans?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* home watch with callback after whole beans / emergency observation with repeat blood tests / admission with fluids and bowel clearing
- *It depends on:* beans chewed or whole, number swallowed, self-harm intent, vomiting or bloody diarrhea, hours since swallowing, home distance
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: ricin poisoning
- <sub>`toxico-239`, checked by an AI acting as a specialist</sub>

**Which next drug for repeated seizures after eating water hemlock?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* more benzodiazepine / phenobarbital / propofol or midazolam infusion with intubation and EEG
- *It depends on:* number and length of seizures, benzodiazepine already given, airway, muscle breakdown and acidosis, temperature, EEG access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AES: convulsive status epilepticus
- *Documents:* [Evidence-Based Guideline: Treatment of Convulsive Status Epilepticus in Children and Adults:…](https://doi.org/10.5698/1535-7597-16.1.48) (2016)
- <sub>`toxico-240`, checked by an AI acting as a specialist</sub>

**Which treatment for dangerous heart rhythms after aconite root or monkshood?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* amiodarone with electrolyte correction / flecainide / early heart-lung support while the toxin clears
- *It depends on:* rhythm on ECG, blood pressure, potassium and magnesium, response to shocks, time since swallowing, heart-lung support nearby
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`toxico-241`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Unknown poisoning</b> (11)</summary>

**Give an antidote now or wait for test results when the poison is unknown?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* give the likely antidote now / supportive care while results come / poison center or toxicologist advice first
- *It depends on:* vital signs, pupils and skin, ECG, anion gap, bedside glucose, antidote risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: life-threatening toxicity due to poisoning
- *Documents:* [2023 American Heart Association Focused Update on the Management of Patients With Cardiac…](https://doi.org/10.1161/cir.0000000000001161) (2023)
- <sub>`toxico-053`, checked by an AI acting as a specialist</sub>

**Order a full laboratory drug screen, or only targeted drug levels?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* acetaminophen and targeted levels only / targeted levels plus full screen
- *It depends on:* toxic syndrome on examination, history reliability, self-harm intent, ECG, acid-base result, time to result
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`toxico-054`, checked by an AI acting as a specialist</sub>

**Start brain death testing when a sedative overdose could still explain the coma?**

- *When:* Diagnose · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* wait for drug clearance and re-examine / measure drug levels, adding a brain blood-flow test if needed / continue support and seek toxicology advice
- *It depends on:* drugs taken and levels, kidney and liver function, body temperature, brain imaging, time since ingestion, paralysis
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAN/AAP/CNS/SCCM: brain death determination
- *Documents:* [Pediatric and Adult Brain Death/Death by Neurologic Criteria Consensus Guideline](https://doi.org/10.1212/wnl.0000000000207740) (2023)
- <sub>`toxico-242`, checked by an AI acting as a specialist</sub>

**Which toxic syndrome should guide treatment of an agitated patient with unknown exposure?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* treat as anticholinergic / treat as stimulant / treat as serotonin toxicity / treat as sedative withdrawal
- *It depends on:* temperature, skin moisture, pupils, muscle tone and clonus, bowel sounds, medicine list
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: life-threatening toxicity due to poisoning; Local policy
- <sub>`toxico-055`, checked by an AI acting as a specialist</sub>

**Admit this overdose patient to ICU, or observe on a monitored ward?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* ICU / monitored ward / emergency observation unit
- *It depends on:* consciousness, breathing, blood pressure, heart rate and ECG intervals, substance and release type, age and illnesses
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* SCCM: ICU admission, discharge and triage
- *Documents:* [Does the ICU Requirement Score allow the poisoned patient to be safely managed without…](https://doi.org/10.1080/15563650.2021.1961145) (2022); [Independent validation of the ICU requirement score in a cohort of acutely poisoned adults](https://doi.org/10.1080/15563650.2017.1401635) (2018)
- <sub>`toxico-056`, checked by an AI acting as a specialist</sub>

**Believe the amount a patient says they swallowed, or plan for the worst case?**

- *When:* Risk and prognosis · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Plan for the largest possible amount / Use the count from packets / Use the reported amount with repeat levels
- *It depends on:* empty packets and refill date, witness, intent, mental state, symptoms fitting the amount, drug danger
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* America's Poison Centers: out-of-hospital poisoning guidelines
- <sub>`toxico-315`, draft</sub>

**Give activated charcoal to a patient arriving after an overdose?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* give one dose / give repeated doses / withhold charcoal
- *It depends on:* time since ingestion, substance, airway protection, vomiting, slow-release product, antidote available
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AACT: single-dose activated charcoal; AACT: multiple-dose activated charcoal
- *Documents:* [Position paper: Single-dose activated charcoal](https://doi.org/10.1081/clt-200051867) (2005)
- <sub>`toxico-057`, checked by an AI acting as a specialist</sub>

**Intubate a deeply drowsy poisoned patient who is still breathing well, or observe?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* observe closely without intubation / intubate now / give a reversal drug first
- *It depends on:* consciousness trend, oxygen and carbon dioxide, vomiting, expected course, substance, staffing
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Effect of Noninvasive Airway Management of Comatose Patients With Acute Poisoning: A…](https://doi.org/10.1001/jama.2023.24391) (2023)
- <sub>`toxico-058`, checked by an AI acting as a specialist</sub>

**Start bowel irrigation in a patient who arrives hours after a slow-release overdose?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* bowel irrigation / charcoal alone / withhold both and monitor / bowel irrigation after securing the airway
- *It depends on:* drug and release type, time since ingestion, blood pressure, bowel sounds, airway, tablets on X-ray
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AACT: whole-bowel irrigation
- *Documents:* [Position paper update: whole bowel irrigation for gastrointestinal decontamination of overdose…](https://doi.org/10.3109/15563650.2014.989326) (2015)
- <sub>`toxico-243`, checked by an AI acting as a specialist</sub>

**Try lipid emulsion in a collapsing patient poisoned by a drug that is not a local anesthetic?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* lipid emulsion as last resort / heart-lung support instead / continue standard treatment without lipid
- *It depends on:* suspected drug, treatments already tried, rhythm, heart-lung support access, blood tests still needed
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AACT: lipid emulsion in poisoning; AHA: poisoning in special circumstances of resuscitation
- *Documents:* [Evidence-based recommendations on the use of intravenous lipid emulsion therapy in poisoning](https://doi.org/10.1080/15563650.2016.1214275) (2016); [Part 10: Adult and Pediatric Special Circumstances of Resuscitation: 2025 American Heart…](https://cpr.heart.org/en/resuscitation-science/cpr-and-ecc-guidelines/adult-and-pediatric-special-circumstances-of-resuscitation) (2025)
- <sub>`toxico-244`, checked by an AI acting as a specialist</sub>

**Continue resuscitation longer than usual in a cardiac arrest caused by poisoning?**

- *When:* Monitor · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* prolonged resuscitation with antidotes / move to heart-lung support / stop at the usual point
- *It depends on:* witnessed arrest, suspected drug, antidote available, time without circulation, heart-lung support access, body temperature
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: poisoning in special circumstances of resuscitation
- *Documents:* [Part 10: Adult and Pediatric Special Circumstances of Resuscitation: 2025 American Heart…](https://cpr.heart.org/en/resuscitation-science/cpr-and-ecc-guidelines/adult-and-pediatric-special-circumstances-of-resuscitation) (2025)
- <sub>`toxico-245`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Unusual overdose cluster</b> (1)</summary>

**Call the health department tonight about several strange overdoses?**

- *When:* Hand over and follow up · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Call tonight / Call the poison center to compare cases / Report next working day
- *It depends on:* number of cases, shared symptoms, shared supply or place, poor response to usual antidote, deaths, lab samples saved
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: overdose outbreak response; CSTE: overdose surveillance
- <sub>`toxico-287`, draft</sub>

</details>

<details>
<summary><b>Weedkiller poisoning</b> (6)</summary>

**Refer a paraquat survivor with scarring lungs for lung transplant?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* refer once paraquat has cleared / heart-lung support as a bridge while assessed / supportive or comfort care without referral
- *It depends on:* weeks since swallowing, paraquat cleared from blood and urine, kidney and liver recovery, oxygen need, psychiatric state and support, age
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Indian Society of Critical Care Medicine Position Statement on the Management of Paraquat…](https://doi.org/10.5005/jp-journals-10071-25250) (2026)
- <sub>`toxico-258`, draft</sub>

**Add charcoal blood filtering or immune suppression early after paraquat?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* early blood filtering / steroid plus cyclophosphamide / both together / supportive care alone
- *It depends on:* hours since swallowing, urine test color, blood paraquat level, kidney injury, infection risk, filter availability
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* EPA: recognition and management of pesticide poisonings
- *Documents:* [Recognition and Management of Pesticide Poisonings: Sixth Edition](https://epa.gov/pesticide-worker-safety/recognition-and-management-pesticide-poisonings) (2013); [Indian Society of Critical Care Medicine Position Statement on the Management of Paraquat…](https://doi.org/10.5005/jp-journals-10071-25250) (2026)
- <sub>`toxico-246`, checked by an AI acting as a specialist</sub>

**Add dialysis or lipid emulsion for shock after glyphosate weedkiller?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* vasopressors and ventilation alone / add dialysis / add lipid emulsion / heart-lung support when all else fails
- *It depends on:* vasopressor needs, blood pH and lactate, potassium, kidney function, lung injury, surfactant in the product
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* EPA: recognition and management of pesticide poisonings
- *Documents:* [Recognition and Management of Pesticide Poisonings: Sixth Edition](https://epa.gov/pesticide-worker-safety/recognition-and-management-pesticide-poisonings) (2013)
- <sub>`toxico-247`, checked by an AI acting as a specialist</sub>

**Alkalinize the urine or dialyze for 2,4-D weedkiller poisoning?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* urine alkalinization / dialysis / fluids and close monitoring
- *It depends on:* consciousness, muscle breakdown, blood pH, potassium, kidney function, fluid tolerance
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AACT: urine alkalinization; EPA: recognition and management of pesticide poisonings
- *Documents:* [Recognition and Management of Pesticide Poisonings: Sixth Edition](https://epa.gov/pesticide-worker-safety/recognition-and-management-pesticide-poisonings) (2013)
- <sub>`toxico-248`, checked by an AI acting as a specialist</sub>

**Shift to comfort care after a large paraquat overdose?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* comfort care now / full treatment for a set trial period / discuss with a poison center and transplant center first
- *It depends on:* blood paraquat level against time, amount swallowed, lactate and kidney injury, organ failures, patient and family wishes, psychiatric state
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* EPA: recognition and management of pesticide poisonings
- *Documents:* [Indian Society of Critical Care Medicine Position Statement on the Management of Paraquat…](https://doi.org/10.5005/jp-journals-10071-25250) (2026)
- <sub>`toxico-249`, checked by an AI acting as a specialist</sub>

**Give oxygen to a patient with paraquat poisoning whose oxygen level is falling?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* hold oxygen while the low level is tolerated / lowest flow to a reduced target / oxygen freely for comfort care
- *It depends on:* oxygen saturation and trend, breathlessness, certainty that it is paraquat, lung changes on CT, survival chance, comfort goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* EPA: recognition and management of pesticide poisonings
- *Documents:* [Recognition and Management of Pesticide Poisonings: Sixth Edition](https://epa.gov/pesticide-worker-safety/recognition-and-management-pesticide-poisonings) (2013); [Indian Society of Critical Care Medicine Position Statement on the Management of Paraquat…](https://doi.org/10.5005/jp-journals-10071-25250) (2026)
- <sub>`toxico-250`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Workplace drug testing</b> (1)</summary>

**Verify a positive workplace urine opiate or amphetamine test, or accept a medical explanation?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* report as negative with a valid prescription / order isomer or metabolite testing / report as verified positive
- *It depends on:* confirmed drug and level, valid prescription, isomer or metabolite result, poppy seed or other food claim, signs of misuse, safety-sensitive job
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* HHS: mandatory guidelines for federal workplace drug testing; DOT: drug testing rules
- <sub>`toxico-251`, checked by an AI acting as a specialist</sub>

</details>

## Documents behind this page

164 of 316 decisions name a document. When one of these changes, the decisions that use it need another look.

<details>
<summary>See all 101 documents</summary>

| Document | From | Decisions | How far AI read it |
| :--- | :--- | ---: | :--- |
| [Part 10: Adult and Pediatric Special Circumstances of Resuscitation: 2025 American Heart Association Guidelines](https://cpr.heart.org/en/resuscitation-science/cpr-and-ecc-guidelines/adult-and-pediatric-special-circumstances-of-resuscitation) (2025) | AHA | 16 | AI opened the full text |
| [Management of Acetaminophen Poisoning in the US and Canada: A Consensus Statement](https://doi.org/10.1001/jamanetworkopen.2023.27739) (2023) | America's Poison Centers, AACT, ACMT, CAPCC | 12 | AI read the summary |
| [Part 10: Adult and Pediatric Special Circumstances of Resuscitation: 2025 American Heart Association Guidelines for Cardiopulmonary Resuscitation and Emergency Cardiovascular Care](https://doi.org/10.1161/cir.0000000000001380) (2025) | AHA | 10 | AI read the summary |
| [Guidelines for the Management of Pit Viper Envenomations in the United States and Canada](https://doi.org/10.1016/j.annemergmed.2026.10.019) (2026) | Expert panel, US and Canada (Annals of Emergency Medicine) | 9 | AI read the summary |
| [Recognition and Management of Pesticide Poisonings: Sixth Edition](https://epa.gov/pesticide-worker-safety/recognition-and-management-pesticide-poisonings) (2013) | EPA | 9 | AI saw it only in search results |
| [The ASAM/AAAP Clinical Practice Guideline on the Management of Stimulant Use Disorder](https://doi.org/10.1097/adm.0000000000001299) (2024) | ASAM/AAAP | 8 | AI opened the full text |
| [Wilderness Medical Society Clinical Practice Guidelines for the Treatment of Pit Viper Envenomations in the United States and Canada: 2026 Update](https://doi.org/10.1177/10806032261451823) (2026) | WMS | 8 | AI read the summary |
| [Guidance document: management priorities in salicylate toxicity](https://doi.org/10.1007/s13181-013-0362-3) (2015) | ACMT | 5 | AI saw it only in search results |
| [Medetomidine in the U.S. Illegal Fentanyl Supply Increasing Risk for Overdose and Severe Withdrawal Syndrome (CDCHAN-00527)](https://www.cdc.gov/han/php/notices/han00527.html) (2026) | CDC | 5 | AI saw it only in search results |
| [Position paper update: whole bowel irrigation for gastrointestinal decontamination of overdose patients](https://doi.org/10.3109/15563650.2014.989326) (2015) | AACT and EAPCCT | 5 | AI read the summary |
| [Indian Society of Critical Care Medicine Position Statement on the Management of Paraquat Poisoning](https://doi.org/10.5005/jp-journals-10071-25250) (2026) | ISCCM (India) | 4 | AI read the summary |
| [The ASAM Clinical Practice Guideline on Alcohol Withdrawal Management](https://doi.org/10.1097/adm.0000000000000668) (2020) | ASAM | 4 | AI saw it only in search results |
| [Acute Liver Failure Guidelines](https://doi.org/10.14309/ajg.0000000000002340) (2023) | ACG | 3 | AI read the summary |
| [Evidence-based recommendations on the use of intravenous lipid emulsion therapy in poisoning](https://doi.org/10.1080/15563650.2016.1214275) (2016) | AACT lipid workgroup | 3 | AI read the summary |
| [Extracorporeal Treatment for Lithium Poisoning: Systematic Review and Recommendations from the EXTRIP Workgroup](https://doi.org/10.2215/cjn.10021014) (2015) | EXTRIP | 3 | AI read the summary |
| [Food Poisoning from Marine Toxins, CDC Yellow Book, 2026 edition](https://pubmed.ncbi.nlm.nih.gov/41818498/) (2025) | CDC | 3 | AI saw it only in search results |
| [Ten Things Physicians and Patients Should Question (Choosing Wisely)](https://www.clintox.org/wp-content/uploads/2016/04/Choosing-Wisely-Recommendations_AACT_ACMT.pdf) (2015) | ACMT and AACT | 3 | AI opened the full text |
| [The ASAM National Practice Guideline for the Treatment of Opioid Use Disorder: 2020 Focused Update](https://doi.org/10.1097/adm.0000000000000633) (2020) | ASAM | 3 | AI saw it only in search results |
| [2023 American Heart Association Focused Update on the Management of Patients With Cardiac Arrest or Life-Threatening Toxicity Due to Poisoning: An Update to the American Heart Association Guidelines for Cardiopulmonary Resuscitation and Emergency Cardiovascular Care](https://doi.org/10.1161/cir.0000000000001161) (2023) | AHA | 2 | AI read the summary |
| [2026 Health Advisory #2: Medetomidine Withdrawal](https://www.nyc.gov/assets/doh/downloads/pdf/han/advisory/2026/han-advisory-2-medetomidine-withdrawal.pdf) (2026) | New York City Health Department | 2 | AI saw it only in search results |
| [American Society of Regional Anesthesia and Pain Medicine Local Anesthetic Systemic Toxicity checklist: 2020 version](https://doi.org/10.1136/rapm-2020-101986) (2021) | ASRA | 2 | AI read the summary |
| [DigiFab, Digoxin Immune Fab (Ovine) prescribing information](https://fda.gov/media/74693/download) | FDA | 2 | AI saw it only in search results |
| [Extracorporeal treatment for carbamazepine poisoning: systematic review and recommendations from the EXTRIP workgroup](https://doi.org/10.3109/15563650.2014.973572) (2014) | EXTRIP | 2 | AI read the summary |
| [Management Modifiers for Treating Radiation Exposure and Contamination](https://remm.hhs.gov/exposurecontam_modifiers.htm) (2022) | HHS REMM | 2 | AI saw it only in search results |
| [Medical Management Guidelines for Hydrogen Fluoride](https://wwwn.cdc.gov/TSp/MMG/MMGDetails.aspx?mmgid=1142&toxid=250) | ATSDR | 2 | AI saw it only in search results |
| [New Clinical Policy for Adult Patients with Acute Carbon Monoxide Poisoning (ACEP Now article)](https://www.acepnow.com/article/new-clinical-policy-for-adult-patients-with-acute-carbon-monoxide-poisoning/) (2025) | ACEP | 2 | AI saw it only in search results |
| [Practical Recommendations for the Evaluation and Management of Cardiac Injury Due to Carbon Monoxide Poisoning](https://doi.org/10.1016/j.jchf.2024.01.001) (2024) | Expert authors (JACC Heart Failure) | 2 | AI read the summary |
| [Pyridoxine](https://www.ciusss-capitalenationale.gouv.qc.ca/en/antidotes/pyridoxine) | Quebec antidote guide (CIUSSS Capitale-Nationale) | 2 | AI saw it only in search results |
| [Radiation Exposure: Diagnose and Manage Acute Radiation Syndrome (ARS)](https://remm.hhs.gov/exposureonly.htm) (2026) | HHS REMM | 2 | AI saw it only in search results |
| [Salicylate poisoning: an evidence-based consensus guideline for out-of-hospital management](https://doi.org/10.1080/15563650600907140) (2007) | America's Poison Centers | 2 | AI read the summary |
| [Selective serotonin reuptake inhibitor poisoning: An evidence-based consensus guideline for out-of-hospital management](https://doi.org/10.1080/15563650701285289) (2007) | America's Poison Centers | 2 | AI read the summary |
| [The Third American Society of Regional Anesthesia and Pain Medicine Practice Advisory on Local Anesthetic Systemic Toxicity: Executive Summary 2017](https://doi.org/10.1097/aap.0000000000000720) (2018) | ASRA | 2 | AI read the summary |
| [2016 American Thyroid Association Guidelines for Diagnosis and Management of Hyperthyroidism and Other Causes of Thyrotoxicosis](https://doi.org/10.1089/thy.2016.0229) (2016) | ATA | 1 | AI read the summary |
| [A non-inferiority randomised controlled trial of a shorter acetylcysteine regimen for paracetamol overdose - the SARPO trial](https://doi.org/10.1016/j.jhep.2025.05.008) (2025) | J Hepatol trial | 1 | AI read the summary |
| [AASLD practice guidance on drug, herbal, and dietary supplement-induced liver injury](https://doi.org/10.1002/hep.32689) (2023) | AASLD | 1 | AI opened the full text |
| [ACG Clinical Guideline: Diagnosis and Management of Idiosyncratic Drug-Induced Liver Injury](https://doi.org/10.14309/ajg.0000000000001259) (2021) | ACG | 1 | AI read the summary |
| [ACMT Position Statement: Duration of Intravenous Acetylcysteine Therapy Following Acetaminophen Overdose](https://doi.org/10.1007/s13181-016-0542-z) (2017) | ACMT | 1 | AI saw it only in search results |
| [ACMT and AACT Position Statement: Preventing Occupational Fentanyl and Fentanyl Analog Exposure to Emergency Responders](https://doi.org/10.1007/s13181-017-0628-2) (2017) | ACMT/AACT | 1 | AI saw it only in search results |
| [ASAM Clinical Considerations: Buprenorphine Treatment of Opioid Use Disorder for Individuals Using High-potency Synthetic Opioids](https://doi.org/10.1097/adm.0000000000001202) (2023) | ASAM | 1 | AI read the summary |
| [Acetaminophen poisoning: an evidence-based consensus guideline for out-of-hospital management](https://doi.org/10.1080/15563650500394571) (2006) | America's Poison Centers | 1 | AI read the summary |
| [Acute chloroquine poisoning: A comprehensive experimental toxicology assessment of the role of diazepam](https://doi.org/10.1111/bph.15101) (2020) | Br J Pharmacol | 1 | AI read the summary |
| [Are high doses of naloxone required for nitazene overdoses?](https://doi.org/10.1136/emermed-2026-216211) (2026) | Emergency Medicine Journal (review) | 1 | AI read the summary |
| [Arsenic Exposure, Assessment, Toxicity, Diagnosis, and Management: Guidance for Occupational and Environmental Physicians](https://doi.org/10.1097/jom.0000000000001485) (2018) | ACOEM | 1 | AI read the summary |
| [Atypical antipsychotic medication poisoning: an evidence-based consensus guideline for out-of-hospital management](https://doi.org/10.1080/15563650701665142) (2007) | America's Poison Centers | 1 | AI read the summary |
| [Battery Ingestion Triage and Treatment Guideline](https://www.poison.org:443/battery/guideline) (2018) | National Capital Poison Center | 1 | AI saw it only in search results |
| [Button battery ingestion clinical practice guidelines: An APSA Quality and Safety Committee appraisal](https://doi.org/10.1016/j.jpedsurg.2026.163128) (2026) | APSA | 1 | AI saw it only in search results |
| [COLCRYS (colchicine) prescribing information](https://www.accessdata.fda.gov/drugsatfda_docs/label/2019/022352s022lbl.pdf) (2019) | FDA | 1 | AI saw it only in search results |
| [Calcium channel blocker ingestion: an evidence-based consensus guideline for out-of-hospital management](https://doi.org/10.1080/15563650500357404) (2005) | America's Poison Centers | 1 | AI read the summary |
| [Caustic Ingestion: A Risk-Based Algorithm](https://doi.org/10.14309/ajg.0000000000001953) (2022) | American Journal of Gastroenterology (cohort) | 1 | AI read the summary |
| [Characterizing Exposures to Methanol-based Hand Sanitizers During the COVID-19 Pandemic: Use of the National Poison Data System (NPDS) to Conduct Enhanced Surveillance During Response](https://doi.org/10.1017/dmp.2024.346) (2025) | CDC and America's Poison Centers | 1 | AI read the summary |
| [Clinical Guidelines for Diagnosis and Treatment of Botulism, 2021](https://doi.org/10.15585/mmwr.rr7002a1) (2021) | CDC | 1 | AI opened the full text |
| [Clinical Policy: Critical Issues Related to Opioids in Adult Patients Presenting to the Emergency Department](https://doi.org/10.1016/j.annemergmed.2020.06.049) (2020) | ACEP | 1 | AI read the summary |
| [Clinical Policy: Critical Issues in the Diagnosis and Management of the Adult Psychiatric Patient in the Emergency Department](https://doi.org/10.1016/j.annemergmed.2017.01.036) (2017) | ACEP | 1 | AI saw it only in search results |
| [Clinical impact of fomepizole as an adjunct therapy in high-risk acetaminophen overdose](https://doi.org/10.1016/j.ajem.2026.03.014) (2026) | Am J Emerg Med cohort | 1 | AI read the summary |
| [Derivation and Validation of a Score for Predicting Poor Neurocognitive Outcomes in Acute Carbon Monoxide Poisoning](https://doi.org/10.1001/jamanetworkopen.2022.10552) (2022) | JAMA Netw Open | 1 | AI read the summary |
| [Digoxin-specific antibodies](https://www.ciusss-capitalenationale.gouv.qc.ca/en/antidotes/digoxin-specific-antibodies) | Quebec antidote guide (CIUSSS Capitale-Nationale) | 1 | AI saw it only in search results |
| [Diphenhydramine and dimenhydrinate poisoning: an evidence-based consensus guideline for out-of-hospital management](https://doi.org/10.1080/15563650600585920) (2006) | America's Poison Centers | 1 | AI read the summary |
| [Does the ICU Requirement Score allow the poisoned patient to be safely managed without admission to the intensive care unit? - a validation cohort study](https://doi.org/10.1080/15563650.2021.1961145) (2022) | Clin Toxicol (Phila) | 1 | AI read the summary |
| [Drug Shortage Alert: Physostigmine](https://lms.sccm.org/AssetListing/SCCM-Resource-Library-69122/Drug-Shortage-Alert-Physostigmine-17819) | SCCM | 1 | AI saw it only in search results |
| [Early Cessation of Acetylcysteine Treatment After Paracetamol Overdose (NACSTOP 2): A Non-Inferiority Randomised Controlled Trial](https://doi.org/10.5694/mja2.70114) (2026) | Med J Aust trial | 1 | AI read the summary |
| [Effect of Noninvasive Airway Management of Comatose Patients With Acute Poisoning: A Randomized Clinical Trial](https://doi.org/10.1001/jama.2023.24391) (2023) | JAMA trial | 1 | AI saw it only in search results |
| [Evidence-Based Guideline: Treatment of Convulsive Status Epilepticus in Children and Adults: Report of the Guideline Committee of the American Epilepsy Society](https://doi.org/10.5698/1535-7597-16.1.48) (2016) | AES | 1 | AI read the summary |
| [Expert Consensus Guidelines for Stocking of Antidotes in Hospitals That Provide Emergency Care](https://doi.org/10.1016/j.annemergmed.2017.05.021) (2018) | Expert panel (Annals of Emergency Medicine) | 1 | AI read the summary |
| [Extracorporeal Treatment for Metformin Poisoning: Systematic Review and Recommendations From the Extracorporeal Treatments in Poisoning Workgroup](https://doi.org/10.1097/ccm.0000000000001002) (2015) | EXTRIP | 1 | AI read the summary |
| [Extracorporeal Treatment for Salicylate Poisoning: Systematic Review and Recommendations From the EXTRIP Workgroup](https://doi.org/10.1016/j.annemergmed.2015.03.031) (2015) | EXTRIP | 1 | AI read the summary |
| [Extracorporeal treatment for acetaminophen poisoning: recommendations from the EXTRIP workgroup](https://doi.org/10.3109/15563650.2014.946994) (2014) | EXTRIP | 1 | AI read the summary |
| [Extracorporeal treatment for barbiturate poisoning: recommendations from the EXTRIP Workgroup](https://doi.org/10.1053/j.ajkd.2014.04.031) (2014) | EXTRIP | 1 | AI read the summary |
| [Extracorporeal treatment for ethylene glycol poisoning: systematic review and recommendations from the EXTRIP workgroup](https://doi.org/10.1186/s13054-022-04227-2) (2023) | EXTRIP | 1 | AI read the summary |
| [Extracorporeal treatment for poisoning to beta-adrenergic antagonists: systematic review and recommendations from the EXTRIP workgroup](https://doi.org/10.1186/s13054-021-03585-7) (2021) | EXTRIP | 1 | AI read the summary |
| [Extracorporeal treatment for theophylline poisoning: systematic review and recommendations from the EXTRIP workgroup](https://doi.org/10.3109/15563650.2015.1014907) (2015) | EXTRIP | 1 | AI read the summary |
| [Extracorporeal treatment for valproic acid poisoning: systematic review and recommendations from the EXTRIP workgroup](https://doi.org/10.3109/15563650.2015.1035441) (2015) | EXTRIP | 1 | AI read the summary |
| [Extracorporeal treatments for isoniazid poisoning: Systematic review and recommendations from the EXTRIP workgroup](https://doi.org/10.1002/phar.2519) (2021) | EXTRIP | 1 | AI read the summary |
| [FDA Advises Consumers Not to Inhale Nitrous Oxide Products](https://www.fda.gov/food/alerts-advisories-safety-information/fda-advises-consumers-not-inhale-nitrous-oxide-products) (2025) | FDA | 1 | AI saw it only in search results |
| [FDA Drug Safety Communication: Serious CNS reactions possible when linezolid (Zyvox) is given to patients taking certain psychiatric medications](https://www.fda.gov/Drugs/DrugSafety/ucm265305.htm) (2011) | FDA | 1 | AI saw it only in search results |
| [FDA Issues Warning About Certain Products Containing Toxic Yellow Oleander](https://www.fda.gov/food/alerts-advisories-safety-information/fda-issues-warning-about-certain-products-containing-toxic-yellow-oleander) (2026) | FDA | 1 | AI saw it only in search results |
| [FDA alerts health care providers, compounders and patients of dosing errors associated with compounded injectable semaglutide products](https://www.fda.gov/drugs/human-drug-compounding/fda-alerts-health-care-providers-compounders-and-patients-dosing-errors-associated-compounded) | FDA | 1 | AI saw it only in search results |
| [Glasgow Coma Scale score and QTc interval in the prognosis of organophosphate poisoning](https://doi.org/10.1197/j.aem.2004.03.018) (2004) | Acad Emerg Med | 1 | AI read the summary |
| [Guidelines for Reasonable and Appropriate Care in the Emergency Department (GRACE-4): Alcohol use disorder and cannabinoid hyperemesis syndrome management in the emergency department](https://doi.org/10.1111/acem.14911) (2024) | SAEM | 1 | AI read the summary |
| [Haemodialysis for lithium poisoning: Translating EXTRIP recommendations into practical guidelines](https://doi.org/10.1111/bcp.14212) (2020) | Br J Clin Pharmacol cohort | 1 | AI read the summary |
| [Health Advisory: Increase in Nicotine Pouch-Related Cases Reported to U.S. Poison Centers](https://poisoncenters.org/news-alerts/13543426) (2025) | America's Poison Centers | 1 | AI saw it only in search results |
| [Independent validation of the ICU requirement score in a cohort of acutely poisoned adults](https://doi.org/10.1080/15563650.2017.1401635) (2018) | Clin Toxicol (Phila) | 1 | AI read the summary |
| [Joint Clinical Practice Guideline on Benzodiazepine Tapering: Considerations When Risks Outweigh Benefits](https://doi.org/10.1007/s11606-025-09499-2) (2025) | ASAM and nine partner societies | 1 | AI opened the full text |
| [Letter to North Carolina Clinicians on cychlorphine (formal title not shown)](https://www.darenc.gov/home/showpublisheddocument/17435/639166088097300000) (2026) | North Carolina health department | 1 | AI saw it only in search results |
| [Long-acting anticoagulant rodenticide poisoning: an evidence-based consensus guideline for out-of-hospital management](https://doi.org/10.1080/15563650600795487) (2007) | America's Poison Centers | 1 | AI read the summary |
| [Magnetic resonance imaging for predicting delayed neurologic sequelae caused by carbon monoxide poisoning: A systematic review and meta-analysis](https://doi.org/10.1097/MD.0000000000031981) (2022) | Medicine (Baltimore) | 1 | AI read the summary |
| [Managing Internal Radiation Contamination](https://remm.hhs.gov/int_contamination.htm) (2026) | HHS REMM | 1 | AI saw it only in search results |
| [New "Gas Station Heroin" Tianeptine Product Trend](https://www.fda.gov/consumers/health-fraud-scams/new-gas-station-heroin-tianeptine-product-trend) (2025) | FDA | 1 | AI saw it only in search results |
| [Notification of Emergency Date Extension for North American Coral Snake Antivenin (Equine) 10 mL Vial](https://www.pfizerhospitalus.com/sites/default/files/news_announcements/Antivenin%20Emergency%20Date%20Extension%20Customer%20Letter%20FINAL%203-2-26.pdf) (2026) | Pfizer with FDA | 1 | AI saw it only in search results |
| [One-Year Mortality of Patients After Emergency Department Treatment for Nonfatal Opioid Overdose](https://doi.org/10.1016/j.annemergmed.2019.04.020) (2020) | Ann Emerg Med | 1 | AI read the summary |
| [Part 9: Adult Advanced Life Support: 2025 American Heart Association Guidelines for Cardiopulmonary Resuscitation and Emergency Cardiovascular Care](https://doi.org/10.1161/cir.0000000000001376) (2025) | AHA | 1 | AI read the summary |
| [Pediatric and Adult Brain Death/Death by Neurologic Criteria Consensus Guideline](https://doi.org/10.1212/wnl.0000000000207740) (2023) | AAN/AAP/CNS/SCCM | 1 | AI read the summary |
| [Physostigmine Salicylate Injection shortage detail](https://www.ashp.org/drug-shortages/current-shortages/drug-shortage-detail.aspx?id=721) (2026) | ASHP | 1 | AI saw it only in search results |
| [Position paper: Single-dose activated charcoal](https://doi.org/10.1081/clt-200051867) (2005) | AACT and EAPCCT | 1 | AI read the summary |
| [Predicting Mortality Risk After a Hospital or Emergency Department Visit for Nonfatal Opioid Overdose](https://doi.org/10.1007/s11606-020-06405-w) (2021) | J Gen Intern Med | 1 | AI read the summary |
| [Prognostic Factors of Outcome in Methanol Poisoning; an 8-year Retrospective Cross-sectional Study](https://pubmed.ncbi.nlm.nih.gov/33134965/) (2020) | Arch Acad Emerg Med | 1 | AI read the summary |
| [QRS interval in tricyclic antidepressant overdosage: inaccuracy as a toxicity indicator in emergency settings](https://doi.org/10.1016/s0196-0644%2887%2980006-9) (1987) | Ann Emerg Med | 1 | AI read the summary |
| [Radiation Countermeasures for Treatment of Internal Radiation Contamination](https://remm.hhs.gov/Countermeasures.pdf) | HHS REMM | 1 | AI saw it only in search results |
| [Retrospective evaluation of management guidelines for extracorporeal treatment of metformin poisoning](https://doi.org/10.1080/15563650.2022.2156880) (2023) | Clin Toxicol cohort | 1 | AI read the summary |
| [The predictive value of heart rate in determining clinical course after a bupropion overdose](https://doi.org/10.1080/15563650.2024.2347514) (2024) | Clin Toxicol cohort | 1 | AI read the summary |
| [Tricyclic antidepressant poisoning: an evidence-based consensus guideline for out-of-hospital management](https://doi.org/10.1080/15563650701226192) (2007) | America's Poison Centers | 1 | AI read the summary |
| [Variations in Octreotide Dosing in Published Reports of Sulfonylurea Toxicity: A Systematic Review, 1988-Present](https://doi.org/10.1007/s13181-024-01054-5) (2025) | J Med Toxicol review | 1 | AI read the summary |

</details>

## Shared with other specialties

These decisions come up here too. Each is kept once, on the page of the specialty that usually makes it.

- Give lipid emulsion for a seizure or odd heart rhythm after a nerve block? ([Anesthesia and pain](anesthesia-and-pain.md))
- Discharge, keep observing or start an infusion after a person wakes with naloxone? ([Emergency medicine](emergency-medicine.md))
- Start acetylcysteine before the drug level is back or when the time of ingestion is unknown? ([Emergency medicine](emergency-medicine.md))
- Start chelation, or remove the source and retest, for a child with a raised blood lead level? ([Pediatrics and newborn care](pediatrics-and-newborn-care.md))
- Is fever with stiffness neuroleptic malignant syndrome, serotonin syndrome or infection? ([Psychiatry and addiction](psychiatry-and-addiction.md))
- Send to emergency a patient who becomes drowsy or confused after a long-acting olanzapine injection? ([Psychiatry and addiction](psychiatry-and-addiction.md))
- Remove a pesticide handler from spraying when the cholinesterase level falls? ([Public health, travel and occupational medicine](public-health-travel-and-occupational-medicine.md))
- Remove a worker from lead work at this blood lead level? ([Public health, travel and occupational medicine](public-health-travel-and-occupational-medicine.md))
- Treat new shadows in both lungs in a person who vapes as vaping injury or as infection? ([Pulmonology and sleep](pulmonology-and-sleep.md))
