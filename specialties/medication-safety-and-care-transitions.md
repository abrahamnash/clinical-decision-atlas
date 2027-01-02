# Medication safety and care transitions

[← Genetics and rare disease](genetics-and-rare-disease.md) · [All specialties](README.md) · [Nutrition and obesity medicine →](nutrition-and-obesity-medicine.md)

[Studies, code and data for this specialty](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/library/landscape/specialties/medication-safety-and-care-transitions.md)

**292 decisions across 60 clinical problems.** Open a problem to see its decisions, in order of care.

■ AI acts, a clinician checks samples: 0 · ● AI recommends, the clinician decides: 191 · ▲ AI informs, the clinician decides: 101

AI might help with 257 of these. The other 35 rest on human judgment.

> **Research only. No clinician has reviewed it. Never use it for patient care.** AI wrote it. Each decision says how far it has been checked.

<details>
<summary><b>Admission medication list</b> (13)</summary>

**Which new admissions should the pharmacist take a full drug history from first?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* See within hours / See by tomorrow / Leave to the nurse or technician history
- *It depends on:* number of drugs, high-risk drugs, age, unclear or missing list, kidney function, planned surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASHP: medication reconciliation; Joint Commission: medication reconciliation
- <sub>`medica-263`, draft</sub>

**Seek a second source when the admission medication list looks unreliable?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Pharmacy fill history plus caregiver call / Full pharmacist interview / Accept the list and recheck next day
- *It depends on:* number of medicines, high-risk drugs on the list, confusion or language barrier, last fill dates, recent hospital stay, who manages the pills
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Joint Commission: medication reconciliation; ASHP: pharmacist role in medication reconciliation
- <sub>`medica-001`, checked by an AI acting as a specialist</sub>

**Continue, hold or replace a patient's medical cannabis in hospital?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Hold and watch for withdrawal / Replace with an approved cannabinoid or other drug / Continue own non-smoked supply where allowed
- *It depends on:* reason and amount used, smoked or swallowed, state law and hospital policy, drowsiness or psychosis, heart disease, interacting drugs, withdrawal signs
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* Local policy
- <sub>`medica-067`, checked by an AI acting as a specialist</sub>

**Give a weekly or monthly injection that falls due during an acute illness?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Hold until the illness settles / Give on time / Call the clinic that prescribes it first
- *It depends on:* which drug such as methotrexate, GLP-1 drug or long-acting antipsychotic, active infection, vomiting, blood counts and kidney function, relapse risk, days it can safely slip
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: methotrexate and GLP-1 drug labels
- <sub>`medica-068`, checked by an AI acting as a specialist</sub>

**Hold home blood pressure drugs in an acutely ill patient on admission?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Hold selected drugs / Continue all / Hold all except those with rebound risk
- *It depends on:* blood pressure trend, kidney injury, infection or bleeding, potassium, heart failure, rebound risk with beta-blocker or clonidine
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: ACE inhibitor and clonidine labels
- <sub>`medica-002`, checked by an AI acting as a specialist</sub>

**Remove an unlisted skin patch found on admission, or leave it on?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Remove and observe / Leave on and confirm with the pharmacy / Remove and give the drug another way
- *It depends on:* drug and strength printed on it, date applied, drowsiness and breathing rate, fever or heat pad, MRI planned, long-term opioid use, harm of sudden stopping
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: fentanyl transdermal label
- <sub>`medica-069`, checked by an AI acting as a specialist</sub>

**What to order when the pharmacy record and the patient disagree about a drug?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Order what the patient takes / Order the prescribed dose / Hold or give a lower dose until confirmed
- *It depends on:* last fill date and supply, what is truly taken and why not, high-risk drug or not, pulse, glucose, INR or drug level, memory, prescriber reachable
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Joint Commission: medication reconciliation; ASHP: pharmacist role in medication reconciliation
- <sub>`medica-070`, checked by an AI acting as a specialist</sub>

**Let an inpatient keep taking their own vitamins or herbal products?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Stop during the stay with an explanation / Order and give it as a listed drug / Send it home with family
- *It depends on:* product and ingredients, bleeding risk, interactions, surgery planned, label intact, how much it matters to the patient
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* Joint Commission: patient's own medications; Local policy
- <sub>`medica-265`, draft</sub>

**Give an HIV, transplant or seizure drug tonight from the patient's own supply?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Own supply after a pharmacist check / Urgent stock from another pharmacy / Equivalent stocked product with specialist advice
- *It depends on:* hours until the next dose is due, hospital stock, labeled bottle and tablet identity, able to swallow, new interacting drug, kidney function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ISMP: timely administration of scheduled medications; ASHP: pharmacist role in medication reconciliation
- <sub>`medica-071`, checked by an AI acting as a specialist</sub>

**Give an essential home drug by another route when the patient cannot swallow tonight?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Same drug by feeding tube / Intravenous or patch equivalent / Urgent swallow test then usual tablet
- *It depends on:* drug such as Parkinson or seizure medicine or steroid, time since last dose, feeding tube in place, crushable or not, swallow test timing
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ISMP: timely administration of scheduled medications
- <sub>`medica-003`, checked by an AI acting as a specialist</sub>

**Let a capable patient manage their own inhalers, eye drops or Parkinson tablets on the ward?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Self-manage with nurse recording / Nurse gives every dose / Self-manage selected medicines only
- *It depends on:* alertness and memory, correct technique shown, dose timing that matters, controlled drug or not, safe storage, record of doses taken
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CMS: patient self-administration of hospital medicines
- <sub>`medica-072`, checked by an AI acting as a specialist</sub>

**Resume clozapine at the usual dose, or retitrate, after missed days?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Retitrate from a starting dose / Resume the usual dose / Pause and call psychiatry
- *It depends on:* hours since last dose, usual dose, neutrophil count, blood pressure on standing, bowel function, smoking change
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: clozapine label
- *Documents:* [CLOZAPINE tablet prescribing information](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=7c748f8a-73ce-4bd3-aa30-9c66657f06ec) (2025)
- <sub>`medica-004`, checked by an AI acting as a specialist</sub>

**Order home drugs tonight from an unchecked list, or wait until it is confirmed?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Order only the time-critical drugs tonight / Order the full list and check it in the morning / Hold all until confirmed today
- *It depends on:* harm from missing a dose, harm from a wrong dose, last dose taken, blood pressure and kidney function, source of the list, pharmacy hours
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Joint Commission: medication reconciliation; ISMP: targeted best practices
- <sub>`medica-264`, draft</sub>

</details>

<details>
<summary><b>Admission status</b> (1)</summary>

**Is the expected stay and risk enough to keep an inpatient order when a case reviewer objects?**

- *When:* Risk and prognosis · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Keep inpatient and record the reason / Change to observation and tell the patient / Ask a physician advisor to call the insurer
- *It depends on:* expected nights of hospital care, severity and chance of sudden decline, tests and treatment needed, insurer type and rules, cost to the patient, time since the order
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CMS: two-midnight rule for inpatient admission
- *Documents:* [Medicare Two-Midnight Rule Accelerated Shift To Observation Stays](https://doi.org/10.1377/hlthaff.2021.00094) (2021)
- <sub>`medica-251`, draft</sub>

</details>

<details>
<summary><b>Alcohol withdrawal</b> (2)</summary>

**Is severe alcohol withdrawal likely enough to treat before symptoms start?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Symptom scores and treat only if they rise / Preventive dose now / Closely monitored bed with early treatment
- *It depends on:* past withdrawal seizure or delirium, past withdrawal episodes, recent heavy drinking, blood alcohol level, pulse and blood pressure, other sedatives used
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ASAM: alcohol withdrawal management
- *Documents:* [Prospective Validation Study of the Prediction of Alcohol Withdrawal Severity Scale (PAWSS) in…](https://doi.org/10.1093/alcalc/agv043) (2015); [The ASAM Clinical Practice Guideline on Alcohol Withdrawal Management](https://doi.org/10.1097/adm.0000000000000668) (2020)
- <sub>`medica-250`, draft</sub>

**Which drug plan for an inpatient at risk of severe alcohol withdrawal?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Symptom-triggered benzodiazepine / Early loading doses / Phenobarbital added to a benzodiazepine / Phenobarbital alone in a monitored setting
- *It depends on:* past withdrawal seizure or delirium, current symptom score, time since last drink, liver disease, lung disease or sedatives, age
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ASAM: alcohol withdrawal management; SAEM: alcohol withdrawal in the emergency department
- *Documents:* [The ASAM Clinical Practice Guideline on Alcohol Withdrawal Management](https://doi.org/10.1097/adm.0000000000000668) (2020); [Guidelines for Reasonable and Appropriate Care in the Emergency Department (GRACE-4): Alcohol…](https://doi.org/10.1111/acem.14911) (2024)
- <sub>`medica-005`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Anticoagulant safety</b> (11)</summary>

**Change the oral anticoagulant when rifampin, an azole or an antiseizure drug is added?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Change the new drug / Switch to warfarin with closer INR checks / Switch to injections for the course / Keep it at an adjusted dose
- *It depends on:* both drugs and planned length together, reason for the anticoagulant, kidney and liver function, past clot or bleed, INR monitoring access, another option for the new drug
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC: direct oral anticoagulants; FDA: direct oral anticoagulant labels
- *Documents:* [Direct Oral Anticoagulants in Primary and Secondary Prevention of Thrombotic Events: 2026 ACC…](https://doi.org/10.1016/j.jacc.2026.05.033) (2026)
- <sub>`medica-073`, checked by an AI acting as a specialist</sub>

**Lower the dose of a direct oral anticoagulant in an older adult with weak kidneys?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Standard dose / Label-reduced dose / Switch to another anticoagulant
- *It depends on:* which drug and reason, creatinine clearance, age, body weight, interacting drugs, past bleeding
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: direct oral anticoagulant labels; ACC/AHA/ACCP/HRS: atrial fibrillation
- *Documents:* [Direct Oral Anticoagulants in Primary and Secondary Prevention of Thrombotic Events: 2026 ACC…](https://doi.org/10.1016/j.jacc.2026.05.033) (2026)
- <sub>`medica-006`, checked by an AI acting as a specialist</sub>

**Remove an epidural catheter now, or wait after the last anticoagulant dose?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Delay to the safe interval / Remove now / Check clotting tests then decide
- *It depends on:* drug and dose, hours since last dose, kidney function, platelets and clotting tests, new leg weakness or back pain, next dose time
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASRA: regional anesthesia in patients on antithrombotic therapy
- *Documents:* [Regional anesthesia in the patient receiving antithrombotic or thrombolytic therapy: American…](https://doi.org/10.1136/rapm-2024-105766) (2026)
- <sub>`medica-007`, checked by an AI acting as a specialist</sub>

**Shorten the higher-dose first phase of apixaban or rivaroxaban after days on heparin?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Give the full first phase / Subtract the heparin days / Stay on injections longer before changing
- *It depends on:* full-dose heparin days already given, clot size and site, bleeding risk, kidney function, drug chosen, cancer
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: apixaban and rivaroxaban labels
- <sub>`medica-074`, checked by an AI acting as a specialist</sub>

**Start warfarin at a lower dose than usual in a frail or poorly nourished patient?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Lower starting dose / Usual starting dose with early INR / Gene-guided dose / Direct oral anticoagulant instead
- *It depends on:* age and weight, albumin and eating, liver disease or heart failure, interacting drugs, baseline INR, known gene result
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* FDA: warfarin label
- <sub>`medica-075`, checked by an AI acting as a specialist</sub>

**Use a full-dose direct oral anticoagulant in a person of very low body weight?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Label dose for the indication / Reduced dose where the label allows / Weight-based injection or warfarin / Measure a drug level and review
- *It depends on:* body weight and recent loss, age, kidney function, reason for treatment, interacting drugs, past bleeding
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: direct oral anticoagulant labels
- *Documents:* [Direct Oral Anticoagulants in Primary and Secondary Prevention of Thrombotic Events: 2026 ACC…](https://doi.org/10.1016/j.jacc.2026.05.033) (2026)
- <sub>`medica-076`, checked by an AI acting as a specialist</sub>

**When to start the new drug when changing between warfarin and a direct oral anticoagulant?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop warfarin and start once INR falls to the label limit / Overlap both until INR is in range / Bridge with injections during the change
- *It depends on:* direction of the change, INR now and trend, kidney function, clot risk such as a recent clot or valve, last dose time, which drug
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: direct oral anticoagulant labels
- <sub>`medica-077`, checked by an AI acting as a specialist</sub>

**Give vitamin K for a very high INR without bleeding?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Hold warfarin and recheck / Hold plus oral vitamin K / Lower the weekly dose
- *It depends on:* INR level, bleeding risk, mechanical valve, liver disease or poor eating, new interacting drug, planned procedure
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASH: optimal management of anticoagulation therapy; CHEST: antithrombotic therapy management
- *Documents:* [American Society of Hematology 2018 guidelines for management of venous thromboembolism:…](https://doi.org/10.1182/bloodadvances.2018024893) (2018)
- *Also faced in:* [Emergency medicine](emergency-medicine.md)
- <sub>`medica-008`, checked by an AI acting as a specialist</sub>

**What to advise after a missed or doubled dose of a direct oral anticoagulant?**

- *When:* Monitor · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Take it now and return to the usual times / Skip and take the next dose / Send for assessment and blood tests
- *It depends on:* drug and once or twice daily, hours late, size of the extra dose, reason for treatment, kidney function, bleeding or a planned procedure
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: direct oral anticoagulant labels
- <sub>`medica-078`, checked by an AI acting as a specialist</sub>

**What to change when INR keeps swinging on warfarin?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Fix doses, diet and interactions / Refer to an anticoagulation clinic / Switch to a direct oral anticoagulant
- *It depends on:* missed doses and pill mix-ups, diet and alcohol, drug changes, mechanical valve or severe mitral stenosis, kidney function, time in range
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ASH: optimal management of anticoagulation therapy; ACC: direct oral anticoagulants
- *Documents:* [American Society of Hematology 2018 guidelines for management of venous thromboembolism:…](https://doi.org/10.1182/bloodadvances.2018024893) (2018); [Direct Oral Anticoagulants in Primary and Secondary Prevention of Thrombotic Events: 2026 ACC…](https://doi.org/10.1016/j.jacc.2026.05.033) (2026)
- <sub>`medica-079`, checked by an AI acting as a specialist</sub>

**Which test guides a heparin infusion soon after apixaban or rivaroxaban?**

- *When:* Monitor · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Follow the clotting time until the tablet clears / Follow the anti-Xa level from the start / Use weight-based injections instead of the infusion
- *It depends on:* last tablet time and dose, kidney function, baseline clotting tests, tests the laboratory offers, bleeding, urgency of heparin
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADLM: coagulation testing in patients using direct oral anticoagulants
- *Documents:* [ADLM Guidance Document on Coagulation Testing in Patients Using Direct Oral Anticoagulants](https://doi.org/10.1093/jalm/jfaf155) (2025)
- <sub>`medica-080`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Biologic and biosimilar switches</b> (4)</summary>

**Start an urgent biologic before tuberculosis and hepatitis B results are back?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Hold until results are back / Start now while tests run / Choose a drug with lower reactivation risk
- *It depends on:* drug class risk, tuberculosis exposure or birthplace, past test results, steroids that blunt the test, disease urgency, chest X-ray
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: latent tuberculosis testing; FDA: TNF blocker labels
- <sub>`medica-081`, checked by an AI acting as a specialist</sub>

**Switch a stable patient to a biosimilar when the insurer requires it?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Switch with usual follow-up / Appeal to stay on the present product / Change to another drug when disease is not controlled
- *It depends on:* disease control now, past failed switches, interchangeable status and state law, device or latex or citrate differences, pregnancy, cost to the patient
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: biosimilar and interchangeable products
- *Documents:* [Advancing the Development of Interchangeable Products: Identifying Future Needs](https://www.fda.gov/media/188971/download) (2025)
- <sub>`medica-082`, checked by an AI acting as a specialist</sub>

**Give or delay a biologic dose when the patient has an infection or is on antibiotics?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Delay until the infection clears / Give during a mild cold without fever / Send for same-day assessment before deciding
- *It depends on:* fever and vital signs, site of infection, days on antibiotics, neutrophil count, disease severity if delayed, steroids or other immune drugs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: biologic drug labels on serious infection
- <sub>`medica-083`, checked by an AI acting as a specialist</sub>

**Give the next dose or repeat the loading doses after a gap in biologic treatment?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Give now and reset the schedule / Repeat the loading doses / Check drug level and antibodies first / Change to another drug
- *It depends on:* drug and dosing interval, weeks overdue, disease flare, reason for the gap, past infusion reaction or antibodies, recent infection
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: biologic drug labels on missed doses
- <sub>`medica-084`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Bleeding on anticoagulants</b> (5)</summary>

**Measure a drug level before urgent surgery in a patient on a direct oral anticoagulant?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Operate now with reversal ready / Level first then decide / Wait for the drug to clear
- *It depends on:* hours since last dose, kidney function, hours surgery can wait, bleeding risk of the operation, assay turnaround, spinal anesthesia planned
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CHEST: serious bleeding and urgent surgery on oral anticoagulants; ACC: bleeding on oral anticoagulants
- *Documents:* [Management of Serious/Life-threatening Bleeding and Urgent Surgery in Patients Taking Oral…](https://doi.org/10.1016/j.chest.2026.11.048) (2026); [2020 ACC Expert Consensus Decision Pathway on Management of Bleeding in Patients on Oral…](https://doi.org/10.1016/j.jacc.2020.04.053) (2020)
- <sub>`medica-009`, checked by an AI acting as a specialist</sub>

**Give prothrombin complex for major bleeding on apixaban or rivaroxaban?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Concentrate plus source control / Hold drug and control the source alone / Add charcoal when the dose was very recent
- *It depends on:* bleeding site, blood pressure and hemoglobin fall, hours since last dose, kidney function, recent clot or stent, procedure able to stop bleeding
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CHEST: serious bleeding and urgent surgery on oral anticoagulants; ACC: bleeding on oral anticoagulants
- *Documents:* [Management of Serious/Life-threatening Bleeding and Urgent Surgery in Patients Taking Oral…](https://doi.org/10.1016/j.chest.2026.11.048) (2026); [2020 ACC Expert Consensus Decision Pathway on Management of Bleeding in Patients on Oral…](https://doi.org/10.1016/j.jacc.2020.04.053) (2020)
- <sub>`medica-010`, checked by an AI acting as a specialist</sub>

**Skip the next anticoagulant dose for a small bleed that pressure can stop?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue with local care / Delay or skip one dose / Continue and stop the aspirin or anti-inflammatory
- *It depends on:* bleeding site and whether it stopped, reason and clot risk, once or twice daily drug, INR or kidney function, aspirin or anti-inflammatory use, hemoglobin
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC: bleeding on oral anticoagulants
- *Documents:* [2020 ACC Expert Consensus Decision Pathway on Management of Bleeding in Patients on Oral…](https://doi.org/10.1016/j.jacc.2020.04.053) (2020)
- <sub>`medica-085`, checked by an AI acting as a specialist</sub>

**Restart the anticoagulant now or later after a major gut bleed has been controlled?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Restart within about a week once bleeding is controlled / Delay longer for a high rebleed risk / Do not restart and consider a non-drug option such as appendage closure
- *It depends on:* bleed source found and treated, reason for the drug such as mechanical valve or recent clot, hemoglobin trend, kidney function, antiplatelet drug also taken, patient wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC: bleeding on oral anticoagulants; ACG: gastrointestinal bleeding on antithrombotic drugs
- *Documents:* [2020 ACC Expert Consensus Decision Pathway on Management of Bleeding in Patients on Oral…](https://doi.org/10.1016/j.jacc.2020.04.053) (2020); [Management of Serious/Life-threatening Bleeding and Urgent Surgery in Patients Taking Oral…](https://doi.org/10.1016/j.chest.2026.11.048) (2026)
- <sub>`medica-086`, checked by an AI acting as a specialist</sub>

**Who sets the restart date when a patient goes home with the anticoagulant on hold?**

- *When:* Hand over and follow up · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Agree a date with the specialist and write it on the discharge list / Specialist visit within days decides / Usual prescriber decides from a direct call
- *It depends on:* reason for the drug and clot risk, bleed site and whether fixed, date of the last scan or scope, usual prescriber, follow-up date, patient understanding
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC: bleeding on oral anticoagulants; ASHP: pharmacist role in care transitions
- *Documents:* [2020 ACC Expert Consensus Decision Pathway on Management of Bleeding in Patients on Oral…](https://doi.org/10.1016/j.jacc.2020.04.053) (2020)
- <sub>`medica-087`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Blood sugar in hospital</b> (7)</summary>

**Is a severe low glucose at home likely enough to cut insulin or a sulfonylurea at discharge?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Return to the home plan / Lower the dose at discharge / Switch to a drug with less risk of lows / Keep the plan and add a glucose sensor
- *It depends on:* past severe lows, age and memory, kidney function, A1c before admission, eating and steroid plans, insulin or sulfonylurea use
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ADA: glucose goals and hypoglycemia; AGS: Beers Criteria
- *Documents:* [6. Glycemic Goals, Hypoglycemia, and Hyperglycemic Crises: Standards of Care in Diabetes—2027](https://diabetesjournals.org/care/article/50/Supplement_1/S144/173032/6-Glycemic-Goals-Hypoglycemia-and-Hyperglycemic) (2027); [American Geriatrics Society 2023 updated AGS Beers Criteria® for potentially inappropriate…](https://doi.org/10.1111/jgs.18372) (2023); [Intensification of Diabetes Medications at Hospital Discharge and Clinical Outcomes in Older…](https://doi.org/10.1001/jamanetworkopen.2021.28998) (2021)
- <sub>`medica-248`, draft</sub>

**Give mealtime insulin before or after food when a patient may not eat the meal?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Before the meal once the tray arrives / Straight after, by the amount eaten / Skip it and give correction only
- *It depends on:* share of recent meals eaten, nausea or vomiting, tray at the bedside, glucose before the meal, diabetes type, insulin type
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Endocrine Society: high blood sugar in hospitalized adults; ISMP: subcutaneous insulin use in adults
- *Documents:* [Management of Hyperglycemia in Hospitalized Adult Patients in Non-Critical Care Settings: An…](https://doi.org/10.1210/clinem/dgac278) (2022); [Guidelines for Optimizing Safe Subcutaneous Insulin Use in Adults](https://home.ecri.org/blogs/ismp-resources/guidelines-for-optimizing-safe-subcutaneous-insulin-use-in-adults) (2017)
- <sub>`medica-088`, checked by an AI acting as a specialist</sub>

**Let an inpatient keep running their own insulin pump and glucose sensor?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue self-management with recorded doses and bedside glucose checks / Remove the pump and start injected long-acting and mealtime insulin / Insulin infusion when critically ill
- *It depends on:* alertness and ability to manage the device, reason for admission, ketoacidosis or critical illness, supplies and settings on hand, MRI or surgery planned, staff familiar with the device
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: diabetes care in the hospital; Endocrine Society: high blood sugar in hospitalized adults
- *Documents:* [Management of Hyperglycemia in Hospitalized Adult Patients in Non-Critical Care Settings: An…](https://doi.org/10.1210/clinem/dgac278) (2022); [16. Diabetes Care in the Hospital: Standards of Care in Diabetes-2027](https://doi.org/10.2337/dc27-s016) (2027)
- *Also faced in:* [Endocrinology and diabetes](endocrinology-and-diabetes.md)
- <sub>`medica-089`, checked by an AI acting as a specialist</sub>

**Start scheduled long-acting insulin in an inpatient with high glucose?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Long-acting plus correction insulin / Add mealtime insulin as well / Correction insulin only / Non-insulin drug
- *It depends on:* diabetes type, home treatment, glucose trend and A1c, eating or not, kidney function, body weight
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: diabetes care in the hospital; Endocrine Society: high blood sugar in hospitalized adults
- *Documents:* [Management of Hyperglycemia in Hospitalized Adult Patients in Non-Critical Care Settings: An…](https://doi.org/10.1210/clinem/dgac278) (2022); [16. Diabetes Care in the Hospital: Standards of Care in Diabetes-2027](https://doi.org/10.2337/dc27-s016) (2027)
- <sub>`medica-011`, checked by an AI acting as a specialist</sub>

**Cut insulin on the same day as the steroid dose falls, or wait for glucose to drop?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Cut in step with the steroid the same day / Wait for lower readings, then cut / Stop the steroid-related insulin and keep long-acting
- *It depends on:* size of the steroid cut, steroid type and time given, insulin type and dose, glucose pattern over the day, diabetes before admission, eating
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Endocrine Society: high blood sugar in hospitalized adults; ADA: diabetes care in the hospital
- *Documents:* [Management of Hyperglycemia in Hospitalized Adult Patients in Non-Critical Care Settings: An…](https://doi.org/10.1210/clinem/dgac278) (2022); [16. Diabetes Care in the Hospital: Standards of Care in Diabetes-2027](https://doi.org/10.2337/dc27-s016) (2027)
- <sub>`medica-090`, checked by an AI acting as a specialist</sub>

**Cut insulin when tube feeding stops unexpectedly?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Start glucose infusion and recheck hourly / Hold feeding insulin and keep reduced long-acting / Restart feeding quickly
- *It depends on:* type and time of last insulin, diabetes type, current glucose, expected gap in feeding, vein access, kidney function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ADA: diabetes care in the hospital
- *Documents:* [16. Diabetes Care in the Hospital: Standards of Care in Diabetes-2027](https://doi.org/10.2337/dc27-s016) (2027)
- <sub>`medica-012`, checked by an AI acting as a specialist</sub>

**Cut the insulin dose after one low glucose on the ward?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Lower the insulin responsible today / Keep the dose and fix the missed meal / Review all insulin and other glucose-lowering drugs
- *It depends on:* how low and symptoms, missed meal or late tray, which insulin was acting, kidney function, age, diabetes type
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: diabetes care in the hospital
- *Documents:* [16. Diabetes Care in the Hospital: Standards of Care in Diabetes-2027](https://doi.org/10.2337/dc27-s016) (2027)
- <sub>`medica-091`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Body weight for dosing</b> (2)</summary>

**Round this costly weight-based dose to the nearest whole vial?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Round down / Round up / Give the exact dose
- *It depends on:* size of the change, treatment goal, drug type, vial sizes, toxicity so far, body weight trend
- *AI:* ● recommends. Today: early research
- *Guidance to check:* HOPA: dose rounding of biologic and cytotoxic drugs
- <sub>`medica-270`, draft</sub>

**Dose from a stated weight, or weigh the patient first?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Weigh now and then dose / Use a recent measured weight / Use an estimate for the emergency dose only
- *It depends on:* drug safety margin, urgency, age, recent weight change or swelling, working bed scale, last measured weight and date
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* ISMP: targeted best practices
- <sub>`medica-271`, draft</sub>

</details>

<details>
<summary><b>Care goals in hospital</b> (1)</summary>

**Is death within a year likely enough to start a care goals talk before discharge?**

- *When:* Risk and prognosis · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Goals talk this admission / Palliative care visit before discharge / Flag to the usual doctor for an early visit / Name a health care agent only
- *It depends on:* age and sex, admissions in past year, main illnesses and cancer stage, urgency of this admission, function and weight loss, wishes already recorded
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* NCP: quality palliative care
- *Documents:* [External validation of the Hospital-patient One-year Mortality Risk (HOMR) model for…](https://doi.org/10.1503/cmaj.150209) (2015)
- <sub>`medica-243`, draft</sub>

</details>

<details>
<summary><b>Chemotherapy errors</b> (5)</summary>

**Continue a home oral cancer drug during an unplanned hospital stay?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Hold until the oncology team replies / Continue at the same dose from checked own supply / Continue at a reduced dose
- *It depends on:* drug and day of the cycle, infection or low blood counts, kidney and liver function, new interacting drugs, able to swallow, planned surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO/ONS: antineoplastic therapy administration safety; FDA: oral cancer drug labels
- *Documents:* [Antineoplastic Therapy Administration Safety Standards for Adult and Pediatric Oncology:…](https://doi.org/10.1200/op.24.00216) (2024)
- <sub>`medica-092`, checked by an AI acting as a specialist</sub>

**Give chemotherapy today when the weight, consent or blood tests are missing or out of date?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Hold until the check is complete / Measure and test now, then treat the same day / Proceed on recent stable values after pharmacist and oncologist agree
- *It depends on:* which check is missing, date of last weight and counts, weight change since the order, curative or palliative aim, organ function trend, how fast results can be had
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO/ONS: antineoplastic therapy administration safety
- *Documents:* [Antineoplastic Therapy Administration Safety Standards for Adult and Pediatric Oncology:…](https://doi.org/10.1200/op.24.00216) (2024)
- <sub>`medica-093`, checked by an AI acting as a specialist</sub>

**Give spinal and vein chemotherapy at the same visit when the vein drug is a vinca drug?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Separate the two by place and time, with the vinca drug in a small bag / Give them on different days / Delay the spinal dose until specialist staff are present
- *It depends on:* vinca drug due, small bag or syringe supplied, separate room and staff available, sedation for the spinal procedure, child or adult, urgency of the cycle
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ISMP: targeted medication safety best practices; ASCO/ONS: antineoplastic therapy administration safety
- *Documents:* [Targeted Medication Safety Best Practices for Hospitals](https://home.ecri.org/blogs/ismp-resources/targeted-medication-safety-best-practices-for-hospitals) (2026); [Antineoplastic Therapy Administration Safety Standards for Adult and Pediatric Oncology:…](https://doi.org/10.1200/op.24.00216) (2024)
- <sub>`medica-094`, checked by an AI acting as a specialist</sub>

**Give tissue-damaging chemotherapy through an arm vein, or place a central line first?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* New arm vein with a nurse watching throughout / Central line threaded from the arm / Implanted port
- *It depends on:* drug and how damaging it is if it leaks, infusion length, vein quality, number of cycles planned, lymph node surgery or arm swelling, past line clot or infection
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Oncology Nursing Society: access device standards; ACR: central venous access device and site selection
- *Documents:* [ACR Appropriateness Criteria® Central Venous Access Device and Site Selection](https://doi.org/10.1016/j.jacr.2023.02.021) (2023)
- <sub>`medica-095`, checked by an AI acting as a specialist</sub>

**Admit a patient who took a cyclic oral cancer drug daily without the planned break?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stop, repeat counts often and stay home / Admit for daily counts and support / Give a rescue drug where one exists
- *It depends on:* drug and extra doses taken, days since the last dose, blood counts, mouth sores or diarrhea, kidney function, fever
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: oral cancer drug labels
- <sub>`medica-096`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Children's medicines</b> (7)</summary>

**Alternate acetaminophen and ibuprofen for a child's fever, or keep to one drug?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Fluids and comfort without a drug / One drug as needed / Alternate with a written schedule / Same-day assessment
- *It depends on:* age in months, discomfort rather than temperature, drinking and urine output, kidney disease, caregiver able to follow a schedule, signs of serious illness
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: fever and antipyretic use in children
- *Documents:* [Fever and antipyretic use in children](https://doi.org/10.1542/peds.2010-3852) (2011)
- <sub>`medica-097`, checked by an AI acting as a specialist</sub>

**Lengthen the gap between gentamicin doses in a newborn?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Gap set by age and maturity / Longer gap guided by level / Switch to an antibiotic safer for kidneys and hearing / Stop when cultures are negative
- *It depends on:* weeks at birth, days since birth, urine output and creatinine, cooling for brain injury, indomethacin or ibuprofen use, level before next dose
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AAP: Red Book dosing of antibacterial drugs in newborns
- <sub>`medica-098`, checked by an AI acting as a specialist</sub>

**Query a child's dose that falls outside the usual range for weight?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Hold and call the prescriber / Correct after reweighing the child / Dispense when the reason supports the dose
- *It depends on:* recorded weight and its date, dose per weight, age band, reason for treatment, tenfold or unit slip, adult maximum dose
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ISMP: targeted medication safety best practices; AAP: medication errors in pediatric inpatients
- *Documents:* [Targeted Medication Safety Best Practices for Hospitals](https://home.ecri.org/blogs/ismp-resources/targeted-medication-safety-best-practices-for-hospitals) (2026); [Prevention of medication errors in the pediatric inpatient setting](https://doi.org/10.1542/peds.112.2.431) (2003)
- <sub>`medica-059`, checked by an AI acting as a specialist</sub>

**Split or crush an adult tablet for a child when no child form is sold?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Pharmacy-made liquid / Split or crushed tablet / Similar drug with a child form / Teach tablet swallowing
- *It depends on:* long-acting or coated form, hazardous to handle, dose accuracy needed, narrow safety margin, child's age and swallowing, compounded liquid available and stable, similar drug with a child form
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASHP: standardized concentrations for compounded oral liquids
- <sub>`medica-099`, checked by an AI acting as a specialist</sub>

**Which weight to use when dosing a drug for a child with obesity?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Actual weight capped at adult maximum / Adjusted weight / Ideal weight
- *It depends on:* actual and ideal weight, height and age, how the drug spreads in fat, adult maximum dose, safety margin, drug level available
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Pediatric Pharmacy Association: dosing in children with obesity
- <sub>`medica-014`, checked by an AI acting as a specialist</sub>

**Hide a teenager's confidential prescription from the parent portal and insurance notices?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Block portal entry and avoid insurance billing / Usual record with the teenager's agreement / Help the teenager involve a parent
- *It depends on:* state consent law, risk of harm at home, teenager's wishes, who holds the insurance, need for home monitoring, drug and side effects
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAP: confidentiality in the care of adolescents
- *Documents:* [Confidentiality in the Care of Adolescents: Policy Statement](https://doi.org/10.1542/peds.2024-066326) (2024)
- <sub>`medica-100`, checked by an AI acting as a specialist</sub>

**Send a child's liquid medicine home with a marked syringe or in premeasured doses?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Oral syringe marked in milliliters / Premeasured single doses / Different strength for a measurable volume / Home nurse visit
- *It depends on:* dose volume, high-risk drug, strength different from the hospital product, caregiver language and literacy, number of caregivers, teach-back result
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: metric units and dosing devices for oral liquid medicines; ISMP: targeted medication safety best practices
- *Documents:* [Targeted Medication Safety Best Practices for Hospitals](https://home.ecri.org/blogs/ismp-resources/targeted-medication-safety-best-practices-for-hospitals) (2026)
- <sub>`medica-101`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Clot prevention in hospital</b> (6)</summary>

**Give a medical inpatient heparin injections to prevent clots?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Heparin-type injection / Compression device / Walking and no drug
- *It depends on:* past clot, active cancer, reduced mobility, age, active bleeding or low platelets, kidney function
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ASH: clot prevention in hospitalized medical patients
- *Documents:* [American Society of Hematology 2018 guidelines for management of venous thromboembolism:…](https://doi.org/10.1182/bloodadvances.2018022954) (2018)
- *Also faced in:* [Hematology and transfusion](hematology-and-transfusion.md)
- <sub>`medica-015`, checked by an AI acting as a specialist</sub>

**Give preventive heparin to a hospital patient with cancer when platelets are low?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Heparin at the usual dose / Reduced dose above a set count / Compression only until platelets recover / Test for heparin-caused low platelets first
- *It depends on:* platelet count and trend, bleeding, recent heparin exposure, cancer type and past clot, planned procedures, mobility
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO: venous thromboembolism in patients with cancer; ASH: clot prevention in patients with cancer
- *Documents:* [American Society of Hematology 2021 guidelines for management of venous thromboembolism:…](https://doi.org/10.1182/bloodadvances.2020003442) (2021)
- <sub>`medica-102`, checked by an AI acting as a specialist</sub>

**Change the preventive heparin dose for extreme body weight or kidney failure?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Standard dose / Higher dose for high body weight / Lower dose for low weight or weak kidneys / Unfractionated heparin instead
- *It depends on:* body weight and body mass index, creatinine clearance, surgery or trauma, bleeding risk, spinal catheter, platelet count
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: enoxaparin label
- <sub>`medica-016`, checked by an AI acting as a specialist</sub>

**What to do when an inpatient keeps refusing clot prevention injections?**

- *When:* Monitor · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Explain again and offer fewer daily injections / Compression devices instead / Respect the refusal and encourage walking
- *It depends on:* clot risk score, reason for refusal, number of doses missed, walking, bleeding risk, understanding of the risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASH: clot prevention in hospitalized medical patients
- *Documents:* [American Society of Hematology 2018 guidelines for management of venous thromboembolism:…](https://doi.org/10.1182/bloodadvances.2018022954) (2018)
- <sub>`medica-103`, checked by an AI acting as a specialist</sub>

**When to add preventive heparin to compression devices as bleeding risk falls?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Compression alone and review daily / Start heparin once stable for a set time / Start now and drop compression
- *It depends on:* time since bleeding stopped, hemoglobin trend, planned procedure, platelets and clotting tests, clot risk such as cancer or past clot, kidney function
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASH: clot prevention in hospitalized medical patients
- *Documents:* [American Society of Hematology 2018 guidelines for management of venous thromboembolism:…](https://doi.org/10.1182/bloodadvances.2018022954) (2018)
- <sub>`medica-104`, checked by an AI acting as a specialist</sub>

**Continue clot prevention after discharge?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop at discharge / Continue for a set number of weeks / Aspirin after joint replacement
- *It depends on:* cancer surgery or joint replacement, past clot, mobility at home, D-dimer, bleeding risk, kidney function
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ASH: clot prevention in hospitalized medical patients; ASH: clot prevention in surgical patients
- *Documents:* [American Society of Hematology 2018 guidelines for management of venous thromboembolism:…](https://doi.org/10.1182/bloodadvances.2018022954) (2018); [American Society of Hematology 2019 guidelines for management of venous thromboembolism:…](https://doi.org/10.1182/bloodadvances.2019000975) (2019)
- <sub>`medica-017`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Costly and restricted drugs</b> (1)</summary>

**Give a very costly drug during this stay, or arrange it at an infusion clinic?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Give now with pharmacy approval / Clinic infusion with approval and date before discharge / Equivalent drug on the hospital list
- *It depends on:* harm of waiting, expected benefit, label and insurer rules, clinic date available, cheaper equivalent, patient able to travel
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ASHP: formulary system management
- <sub>`medica-260`, draft</sub>

</details>

<details>
<summary><b>Dangerous electrolytes</b> (5)</summary>

**Treat a low total calcium when albumin is also low, or measure ionized calcium first?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Measure ionized calcium before treating / Give calcium now for symptoms / Leave it when the corrected value is normal and the patient well
- *It depends on:* cramps, tingling or seizure, QT interval, albumin, kidney failure or recent transfusion, magnesium, blood acidity
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`medica-105`, checked by an AI acting as a specialist</sub>

**Replace a mildly low potassium, magnesium or phosphate in a stable inpatient, or leave it?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Leave it and recheck / Replace by mouth / Replace by vein when heart risk is high
- *It depends on:* level and trend, heart disease or rhythm drug, continuing losses, kidney function, starting to eat after starvation, symptoms
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`medica-106`, checked by an AI acting as a specialist</sub>

**Treat a high potassium result now, or repeat the sample first?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Heart protection and potassium-lowering drugs now / Repeat sample with ECG / Binder and stop causes / Urgent dialysis
- *It depends on:* potassium level, ECG changes, damaged sample, kidney function, drugs that raise potassium, speed of rise
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: life-threatening electrolyte abnormalities
- *Documents:* [Part 10: Adult and Pediatric Special Circumstances of Resuscitation: 2025 American Heart…](https://doi.org/10.1161/cir.0000000000001380) (2025)
- <sub>`medica-018`, checked by an AI acting as a specialist</sub>

**Give a faster potassium infusion on the ward, or move to a monitored bed first?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Standard-rate infusion plus tablets on the ward / Faster infusion in a monitored bed / Start on the ward with a portable monitor while a bed is found
- *It depends on:* potassium level, ECG changes or rhythm problem, weakness, arm vein or central line, kidney function, able to swallow
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: potassium chloride injection label
- <sub>`medica-107`, checked by an AI acting as a specialist</sub>

**Stop trimethoprim or heparin when potassium climbs in hospital?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Switch to another antibiotic or anticoagulant / Hold the ACE inhibitor or spironolactone and keep the drug / Keep all and recheck daily with a binder
- *It depends on:* potassium level and speed of rise, ECG, kidney function, ACE inhibitor or spironolactone use, reason for the drug and days left, other drug options
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: trimethoprim-sulfamethoxazole label
- <sub>`medica-108`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Delirium in hospital</b> (7)</summary>

**Screen every older patient for delirium on arrival, or only those who seem confused?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Brief test for all older patients / Risk score first, then test those at risk / Test only when staff or family see a change
- *It depends on:* age, known dementia, quiet or sleepy behavior, hearing and vision, language, severe illness or hip fracture, staff time
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* Geriatric Emergency Department Guidelines: delirium; APA: delirium
- *Documents:* [GRADE-Based Clinical Practice Guidelines for Emergency Department Delirium Risk…](https://doi.org/10.1111/acem.70167) (2026); [The American Psychiatric Association Practice Guideline for the Prevention and Treatment of…](https://doi.org/10.1176/appi.ajp.25182013) (2025)
- <sub>`medica-109`, checked by an AI acting as a specialist</sub>

**Order a head CT for new confusion in hospital, or treat common causes first?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Treat common causes and recheck / CT now / Stroke call with CT and vessel scan / CT plus brain wave recording
- *It depends on:* recent fall, anticoagulant, new focal weakness and time last well, level of alertness, new sedating drugs, fever or low oxygen
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: altered mental status and delirium; APA: delirium
- *Documents:* [The American Psychiatric Association Practice Guideline for the Prevention and Treatment of…](https://doi.org/10.1176/appi.ajp.25182013) (2025)
- <sub>`medica-019`, checked by an AI acting as a specialist</sub>

**Is delirium likely enough to start a full prevention program for this new inpatient?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Full program of walking, sleep, hearing and fluids / Usual ward care with daily checks / Remove risky drugs and add family support
- *It depends on:* age, known memory problem, severity of illness, vision and hearing, dehydration, hip fracture or surgery, sedating drugs
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* APA: delirium; AGS: postoperative delirium
- *Documents:* [The American Psychiatric Association Practice Guideline for the Prevention and Treatment of…](https://doi.org/10.1176/appi.ajp.25182013) (2025)
- <sub>`medica-246`, draft</sub>

**Give an antipsychotic to an agitated older inpatient with delirium?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Non-drug care and treat causes / Short low-dose course / Treat withdrawal or pain instead
- *It depends on:* danger to self or others, untreated pain or urine retention, QT interval, Parkinson or Lewy body disease, alcohol withdrawal, response to calm care
- *AI:* ● recommends. Today: early research
- *Guidance to check:* APA: delirium; AGS: Beers Criteria
- *Documents:* [The American Psychiatric Association Practice Guideline for the Prevention and Treatment of…](https://doi.org/10.1176/appi.ajp.25182013) (2025); [American Geriatrics Society 2023 updated AGS Beers Criteria® for potentially inappropriate…](https://doi.org/10.1111/jgs.18372) (2023)
- <sub>`medica-020`, checked by an AI acting as a specialist</sub>

**Move a delirious patient to a quieter or closer room, or keep the same room and staff?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Keep the room and add family or a sitter / Move once to a room near the nurses / Move to a specialist delirium unit
- *It depends on:* danger of falling or wandering, noise and light now, familiar nurses, number of moves already, isolation need, family able to stay
- *AI:* ● recommends. Today: early research
- *Guidance to check:* APA: delirium; AGS: postoperative delirium
- *Documents:* [The American Psychiatric Association Practice Guideline for the Prevention and Treatment of…](https://doi.org/10.1176/appi.ajp.25182013) (2025)
- <sub>`medica-110`, checked by an AI acting as a specialist</sub>

**Stop an antipsychotic or sleeping pill that was started in hospital before discharge?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop before discharge / Taper with a stop date on the discharge list / Continue with psychiatry follow-up
- *It depends on:* original reason, delirium cleared, days of use, mental illness before admission, falls, who will review it
- *AI:* ● recommends. Today: early research
- *Guidance to check:* APA: delirium; AGS: Beers Criteria
- *Documents:* [The American Psychiatric Association Practice Guideline for the Prevention and Treatment of…](https://doi.org/10.1176/appi.ajp.25182013) (2025); [American Geriatrics Society 2023 updated AGS Beers Criteria® for potentially inappropriate…](https://doi.org/10.1111/jgs.18372) (2023)
- <sub>`medica-021`, checked by an AI acting as a specialist</sub>

**Where should a patient go when delirium has not cleared by discharge?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home with round-the-clock family and early review / Nursing facility / Stay until the cause is treated / Inpatient rehabilitation
- *It depends on:* safety tonight, trend over days, cause still untreated, caregiver able to stay day and night, walking and eating, function before illness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* APA: delirium; CMS: discharge planning
- *Documents:* [The American Psychiatric Association Practice Guideline for the Prevention and Treatment of…](https://doi.org/10.1176/appi.ajp.25182013) (2025); [Medicare and Medicaid Programs; Revisions to Requirements for Discharge Planning for Hospitals](https://www.federalregister.gov/documents/2019/09/30/2019-20732/medicare-and-medicaid-programs-revisions-to-requirements-for-discharge-planning-for-hospitals) (2019)
- <sub>`medica-111`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Discharge planning</b> (19)</summary>

**Order blood tests on the morning of discharge in a stable patient?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Skip the tests / Order only the test that could change the plan / Book tests at the clinic instead
- *It depends on:* last results and trend, drug that changes potassium or creatinine, bleeding or transfusion, diuretic by vein, INR due, follow-up test already booked
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SHM: Choosing Wisely in hospital medicine
- *Documents:* [Choosing Wisely in adult hospital medicine: Five opportunities for improved healthcare value](https://www.pubmed.gov/23956231/) (2013)
- <sub>`medica-112`, checked by an AI acting as a specialist</sub>

**Discharge home with services, or to a rehabilitation or nursing facility?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home with home health care / Skilled nursing facility / Inpatient rehabilitation
- *It depends on:* mobility score, function before illness, caregiver at home, thinking and memory, nursing needs, patient preference
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* CMS: discharge planning; CMS: inpatient rehabilitation facility coverage
- *Documents:* [Medicare and Medicaid Programs; Revisions to Requirements for Discharge Planning for Hospitals](https://www.federalregister.gov/documents/2019/09/30/2019-20732/medicare-and-medicaid-programs-revisions-to-requirements-for-discharge-planning-for-hospitals) (2019)
- *Also faced in:* [Geriatrics and palliative care](geriatrics-and-palliative-care.md)
- <sub>`medica-023`, checked by an AI acting as a specialist</sub>

**Hand new medicines over before discharge, or send prescriptions to a pharmacy?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Bedside delivery of the full supply / Bridge supply for a few days / Prescription to the usual pharmacy
- *It depends on:* drug that cannot be missed such as an anticoagulant, pharmacy open and stocked, cost, transport, weekend discharge, insurer approval still pending
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASHP: pharmacist role in care transitions
- <sub>`medica-113`, checked by an AI acting as a specialist</sub>

**Hold discharge until home oxygen or other vital equipment arrives?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Stay until it is delivered and checked / Go with a portable supply and same-day set-up / Retest because it may no longer be needed
- *It depends on:* oxygen saturation at rest and walking today, hours until delivery, portable supply for the trip, smoking or open flame, power at home, caregiver taught
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CMS: home oxygen coverage; ATS: home oxygen therapy
- *Documents:* [Home Oxygen Therapy for Adults with Chronic Lung Disease. An Official American Thoracic…](https://doi.org/10.1164/rccm.202009-3608st) (2020)
- <sub>`medica-114`, checked by an AI acting as a specialist</sub>

**Let a patient leave against advice, or act on doubtful capacity?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Discharge with medicines and follow-up / Fix the reason and agree a short stay / Hold and use surrogate when capacity is lacking / Offer partial treatment the patient accepts
- *It depends on:* understanding of risks, reason for leaving, delirium or intoxication, danger of leaving, withdrawal or pain untreated, legal surrogate
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AMA: Code of Medical Ethics on adults who lack capacity
- <sub>`medica-026`, checked by an AI acting as a specialist</sub>

**Restart home drugs held in hospital at discharge, or later?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Restart at discharge / Restart on a set date after tests / Leave stopped and explain why
- *It depends on:* reason held, latest blood pressure and kidney tests, harm of going without, new interacting drugs, date of first visit, who will check
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Joint Commission: medication reconciliation; ASHP: pharmacist role in care transitions
- <sub>`medica-024`, checked by an AI acting as a specialist</sub>

**Send a ready patient home late in the evening, or wait for morning?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Go tonight with medicines in hand / Leave in the morning / Go tonight with a next-day call
- *It depends on:* who is at home tonight, transport, pharmacy open or drugs in hand, falls or memory problems, equipment and nurse start time, patient wish
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CMS: discharge planning
- *Documents:* [Medicare and Medicaid Programs; Revisions to Requirements for Discharge Planning for Hospitals](https://www.federalregister.gov/documents/2019/09/30/2019-20732/medicare-and-medicaid-programs-revisions-to-requirements-for-discharge-planning-for-hospitals) (2019)
- <sub>`medica-115`, checked by an AI acting as a specialist</sub>

**Send home today, or keep in hospital until vital signs settle?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Home with early follow-up / Stay another day / Hospital-at-home program
- *It depends on:* unstable vital signs in last day, oxygen need, walking and eating, home support, early visit available, pending key results
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CMS: discharge planning; CMS: Acute Hospital Care at Home
- *Documents:* [Medicare and Medicaid Programs; Revisions to Requirements for Discharge Planning for Hospitals](https://www.federalregister.gov/documents/2019/09/30/2019-20732/medicare-and-medicaid-programs-revisions-to-requirements-for-discharge-planning-for-hospitals) (2019); [Acute Hospital Care at Home Data Release Fact Sheet](https://www.cms.gov/newsroom/fact-sheets/acute-hospital-care-home-data-release-fact-sheet-0) (2026)
- <sub>`medica-022`, checked by an AI acting as a specialist</sub>

**Stop an acid blocker started in hospital before the patient goes home?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop before discharge / Continue with a stop date on the discharge list / Continue long term for a recorded reason
- *It depends on:* reason it was started, ICU stay and breathing machine now ended, anticoagulant, antiplatelet or anti-inflammatory use, past ulcer or bleed, reflux symptoms, steroid course length
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGA: de-prescribing of proton pump inhibitors; AGS: Beers Criteria
- *Documents:* [American Geriatrics Society 2023 updated AGS Beers Criteria® for potentially inappropriate…](https://doi.org/10.1111/jgs.18372) (2023); [SCCM and ASHP Guideline for the Prevention of Stress-Related Gastrointestinal Bleeding in…](https://www.sccm.org/clinical-resources/guidelines/guidelines/sccm-ashp-guideline-prevention-of-ugib) (2024)
- <sub>`medica-116`, checked by an AI acting as a specialist</sub>

**Swap a discharge drug that the insurer will not cover or the patient cannot afford?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Covered equivalent / Bridge supply while authorization is sought / Patient assistance program
- *It depends on:* coverage rules, copay, harm of a missed dose, equivalent covered drug, supply on hand, prior authorization time
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CMS: Part D coverage determinations
- <sub>`medica-025`, checked by an AI acting as a specialist</sub>

**Where should a homeless patient go who no longer needs a hospital bed?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Medical respite bed / Shelter or street with outreach follow-up / Nursing facility / Stay until a safe place is found
- *It depends on:* wound, oxygen or injection needs, walking and self-care, substance use treatment, safe storage for drugs, respite bed available, patient wish
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* National Health Care for the Homeless Council: medical respite care; CMS: discharge planning
- *Documents:* [Medicare and Medicaid Programs; Revisions to Requirements for Discharge Planning for Hospitals](https://www.federalregister.gov/documents/2019/09/30/2019-20732/medicare-and-medicaid-programs-revisions-to-requirements-for-discharge-planning-for-hospitals) (2019)
- <sub>`medica-117`, checked by an AI acting as a specialist</sub>

**Who takes over when a patient going home has no family doctor?**

- *When:* Hand over and follow up · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Hospital-run follow-up clinic / Booked visit at a community health center / Video visits by the hospital team until a clinic accepts
- *It depends on:* tests or dose changes due in the first weeks, high-risk drugs, insurance and transport, language, phone access, clinic openings
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHRQ: Re-Engineered Discharge; CMS: discharge planning
- *Documents:* [Medicare and Medicaid Programs; Revisions to Requirements for Discharge Planning for Hospitals](https://www.federalregister.gov/documents/2019/09/30/2019-20732/medicare-and-medicaid-programs-revisions-to-requirements-for-discharge-planning-for-hospitals) (2019)
- <sub>`medica-118`, checked by an AI acting as a specialist</sub>

**Who qualifies for a long-term acute care hospital rather than a nursing facility?**

- *When:* Hand over and follow up · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Long-term acute care hospital / Skilled nursing facility / Stay on the present ward / Comfort-focused care
- *It depends on:* breathing machine or complex wound needs, days in ICU, chance of recovery, daily doctor visits needed, patient goals, insurer rules
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CMS: long-term care hospital payment rules
- <sub>`medica-261`, draft</sub>

**Tell a patient not to drive after starting an opioid or sedating drug in hospital?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* No driving until the dose is steady and alert / No driving for the whole course / Change to a less sedating drug
- *It depends on:* drug and dose, days at a steady dose, alertness now, other sedatives or alcohol, past crash or sleep apnea, job that needs driving
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: opioid and sedative labels
- <sub>`medica-262`, draft</sub>

**Who gets pharmacist teaching before discharge when there is time for only a few?**

- *When:* Hand over and follow up · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Full bedside teaching today / Phone call after discharge / Nurse teaching with written sheet
- *It depends on:* number of new or changed drugs, blood thinner or insulin, reading and language, past readmission, memory, helper at home
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASHP: pharmacy services in care transitions; AHRQ: RED toolkit
- <sub>`medica-289`, draft</sub>

**How soon to repeat blood tests after discharge on a new or changed drug?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Within two to three days / Within one week / At the routine visit
- *It depends on:* drug started, kidney function, potassium or sodium trend, INR, age, first clinic date
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHRQ: care transitions; Local policy
- <sub>`medica-290`, draft</sub>

**Phone the family doctor as well as sending the discharge summary?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Phone today / Send a flagged summary only / Ask a nurse to arrange the visit and confirm receipt
- *It depends on:* tests pending, urgent action within days, new high-risk drug, social worry, doctor reachable, summary ready
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Joint Commission: discharge summary requirements; Society of Hospital Medicine: care transitions
- <sub>`medica-291`, draft</sub>

**How many days of medicine to supply when a patient leaves hospital?**

- *When:* Hand over and follow up · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Bridge supply to the visit / Full month / Exact course only
- *It depends on:* date of the next visit, drug misuse or overdose risk, pharmacy access and cost, dose still changing, course end date, old supply at home
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASHP: pharmacy services in care transitions; Local policy
- <sub>`medica-298`, draft</sub>

**Who cancels old prescriptions when a drug is stopped or changed in hospital?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Prescriber sends an electronic cancel / Pharmacist phones the pharmacy / Nurse tells the patient and family doctor as well
- *It depends on:* refills left, automatic refill or mail order, harm if both are taken, electronic cancel available, pharmacy known, helper at home
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ISMP: discontinued prescriptions; Joint Commission: medication reconciliation
- <sub>`medica-299`, draft</sub>

</details>

<details>
<summary><b>Drug allergy</b> (6)</summary>

**Give epinephrine for a sudden reaction during an infusion?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stop infusion and give epinephrine / Stop, treat and restart slower for flushing alone / Stop and observe closely
- *It depends on:* blood pressure, breathing or throat signs, skin and gut signs, drug and infusion rate, minutes since start, beta-blocker use
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAAAI/ACAAI: anaphylaxis
- *Documents:* [Anaphylaxis in Practice: A Guide to the 2023 Practice Parameter Update](https://doi.org/10.1016/j.jaip.2024.06.036) (2024)
- <sub>`medica-027`, checked by an AI acting as a specialist</sub>

**Remove or rewrite an allergy label that sounds like a side effect or was tolerated since?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Rewrite as a side effect / Remove the label / Supervised challenge first / Keep the label and refer
- *It depends on:* what happened and how soon, severity, years since, drug tolerated since, who recorded it, patient agreement
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: drug allergy
- *Documents:* [Drug allergy: A 2022 practice parameter update](https://doi.org/10.1016/j.jaci.2022.08.028) (2022); [Pearls for practice from the 2022 joint task force drug allergy practice parameter](https://doi.org/10.1097/mop.0000000000001240) (2023)
- <sub>`medica-119`, checked by an AI acting as a specialist</sub>

**Desensitize when the best drug for a serious disease caused an immediate reaction before?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Use an alternative drug / Desensitize in a monitored unit / Allergy testing first
- *It depends on:* reaction severity, blistering skin reaction ever, disease severity, quality of alternatives, monitored bed, asthma or beta-blocker
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAAAI/ACAAI: drug allergy
- *Documents:* [Drug allergy: A 2022 practice parameter update](https://doi.org/10.1016/j.jaci.2022.08.028) (2022); [Pearls for practice from the 2022 joint task force drug allergy practice parameter](https://doi.org/10.1097/mop.0000000000001240) (2023)
- <sub>`medica-029`, checked by an AI acting as a specialist</sub>

**Give a cephalosporin despite a recorded penicillin allergy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Usual full dose / Test dose with monitoring / Clear the label by test or challenge then use a penicillin / Antibiotic from another class
- *It depends on:* past reaction and severity, blistering or organ damage, side chain similarity, cephalosporins or penicillins tolerated since, infection severity, strength of alternatives
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: drug allergy
- *Documents:* [Drug allergy: A 2022 practice parameter update](https://doi.org/10.1016/j.jaci.2022.08.028) (2022); [Pearls for practice from the 2022 joint task force drug allergy practice parameter](https://doi.org/10.1097/mop.0000000000001240) (2023)
- <sub>`medica-028`, checked by an AI acting as a specialist</sub>

**Give a sulfa-type water pill or celecoxib to a patient with a sulfa antibiotic allergy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Give as usual / First dose under watch / Drug without a sulfa group
- *It depends on:* past reaction and severity, blistering or organ damage, antibiotic or other sulfa drug involved, sulfa-type drugs tolerated since, need for this drug, alternatives
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: drug allergy
- *Documents:* [Drug allergy: A 2022 practice parameter update](https://doi.org/10.1016/j.jaci.2022.08.028) (2022); [Pearls for practice from the 2022 joint task force drug allergy practice parameter](https://doi.org/10.1097/mop.0000000000001240) (2023)
- <sub>`medica-120`, checked by an AI acting as a specialist</sub>

**Use a local anesthetic for a patient who reports being allergic to one?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Usual drug when the story fits a faint / Supervised graded challenge first / Preservative-free drug from another class
- *It depends on:* symptoms and timing, faint or palpitations from added epinephrine, drug name and class, preservative or latex exposed, urgency, procedure planned
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: drug allergy
- *Documents:* [Drug allergy: A 2022 practice parameter update](https://doi.org/10.1016/j.jaci.2022.08.028) (2022); [Pearls for practice from the 2022 joint task force drug allergy practice parameter](https://doi.org/10.1097/mop.0000000000001240) (2023)
- <sub>`medica-121`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Drug fever</b> (1)</summary>

**Is lasting fever in a recovering patient from a drug, a hidden infection or another cause?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Stop the likeliest drug and watch / Repeat cultures and look for a hidden source first / Look for a clot, gout or a transfusion reaction / Broaden treatment when the patient is unstable
- *It depends on:* days on each drug, pulse and general state, rash or eosinophils, culture and scan results, lines and drains, steroid or immune drugs, leg swelling or joint pain or recent transfusion
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`medica-254`, draft</sub>

</details>

<details>
<summary><b>Drug interactions</b> (9)</summary>

**Ask a patient to stop St John's wort or another supplement because of a prescribed drug?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Stop it and recheck level or effect / Keep it with monitoring / Change the prescribed drug / Swap for a proven treatment
- *It depends on:* exact product and contents, prescribed drug with narrow margin, weeks used, reason for use, latest level or INR, surgery planned
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NIH: herb and drug interactions; FDA: drug labels on St John's wort
- <sub>`medica-122`, checked by an AI acting as a specialist</sub>

**Change paroxetine, fluoxetine or bupropion in a patient taking tamoxifen?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Switch to an antidepressant that blocks less / Keep both after a shared talk / Aromatase inhibitor instead of tamoxifen
- *It depends on:* which antidepressant, stability of mood and past relapse, used for mood or hot flashes, years of tamoxifen left, menopause status, alternatives tried
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CPIC: CYP2D6 and tamoxifen; FDA: paroxetine label
- *Documents:* [Clinical Pharmacogenetics Implementation Consortium (CPIC) Guideline for CYP2D6 and Tamoxifen…](https://doi.org/10.1002/cpt.1007) (2018)
- <sub>`medica-123`, checked by an AI acting as a specialist</sub>

**Give Paxlovid to a patient on interacting heart drugs or a blood thinner?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Remdesivir or another antiviral / Paxlovid with the heart drug paused or reduced / Paxlovid with closer monitoring / No antiviral when risk is low
- *It depends on:* which heart drug, safe to pause or not, recent stent or clot, risk of severe COVID-19, days since symptoms began, kidney function
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: Paxlovid label
- <sub>`medica-124`, checked by an AI acting as a specialist</sub>

**Go ahead, adjust or switch when an interaction alert fires on a new order?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Proceed with a monitoring plan / Adjust the dose / Choose another drug
- *It depends on:* severity and evidence for the alert, duration together, kidney and liver function, age, other risk drugs, monitoring available
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: drug interaction labeling
- <sub>`medica-030`, checked by an AI acting as a specialist</sub>

**Pause the statin during a short course of clarithromycin, or change one of them?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Different antibiotic / Pause the statin for the course / Switch to a statin that does not interact
- *It depends on:* which statin and dose, days of antibiotic, azithromycin or another antibiotic suitable, recent heart attack, kidney function, past muscle pain
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA: statin drug interactions; FDA: clarithromycin label
- *Documents:* [Recommendations for Management of Clinically Significant Drug-Drug Interactions With Statins…](https://doi.org/10.1161/cir.0000000000000456) (2016)
- <sub>`medica-125`, checked by an AI acting as a specialist</sub>

**Give trimethoprim-sulfamethoxazole to a patient taking weekly methotrexate?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Different antibiotic / Use it with methotrexate held and blood counts / Specialist advice when no other drug works
- *It depends on:* kidney function, methotrexate dose and last date, blood counts, age, infection and germ, other antibiotics that would work
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: methotrexate label
- *Documents:* [Co-prescription of low-dose methotrexate and trimethoprim-sulfamethoxazole and the 30-day risk…](https://doi.org/10.1111/bcp.16365) (2025)
- <sub>`medica-255`, draft</sub>

**Allow a short anti-inflammatory course for a patient on an ACE inhibitor and a water pill?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Acetaminophen or gel instead / Short course with a kidney and potassium check / Steroid or injection for the flare / Pause the water pill first
- *It depends on:* kidney function, age, fluid loss or poor drinking, heart failure, past ulcer or blood thinner, days of treatment needed
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: ibuprofen label; AGS: Beers Criteria
- *Documents:* [American Geriatrics Society 2023 updated AGS Beers Criteria® for potentially inappropriate…](https://doi.org/10.1111/jgs.18372) (2023)
- <sub>`medica-256`, draft</sub>

**Give meropenem to a patient whose seizures are controlled by valproate?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Different class of antibiotic / Meropenem plus another seizure drug / Change valproate for good with neurology advice
- *It depends on:* germ and its sensitivity, severity of infection, last seizure, other antibiotics that would work, liver function, days of treatment
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: meropenem label
- <sub>`medica-257`, draft</sub>

**Cut warfarin in advance when starting an interacting antibiotic, or only check the INR early?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Antibiotic with less interaction / Same warfarin dose with an early INR / Lower warfarin dose now with an early INR
- *It depends on:* which antibiotic, current INR and stability, days of treatment, age and bleeding risk, poor eating or diarrhea, INR test access
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGS: Beers Criteria; FDA: warfarin label
- *Documents:* [American Geriatrics Society 2023 updated AGS Beers Criteria® for potentially inappropriate…](https://doi.org/10.1111/jgs.18372) (2023)
- <sub>`medica-126`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Drug levels</b> (5)</summary>

**Measure a heparin level to guide treatment-dose enoxaparin in obesity, pregnancy or weak kidneys?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Dose by actual weight without a level / Check a peak level and adjust / Switch to an unfractionated heparin infusion
- *It depends on:* body weight, creatinine clearance and trend, pregnancy stage, bleeding or new clot, expected length, test turnaround
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASH: optimal management of anticoagulation therapy
- *Documents:* [American Society of Hematology 2018 guidelines for management of venous thromboembolism:…](https://doi.org/10.1182/bloodadvances.2018024893) (2018)
- <sub>`medica-127`, checked by an AI acting as a specialist</sub>

**Act on a high digoxin, lithium, tacrolimus or vancomycin level taken too soon after the dose?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Hold the next dose and repeat at the right time / Keep the dose and repeat / Treat as toxicity because the patient has signs
- *It depends on:* hours between dose and sample, drawn from the infusion line or not, signs of toxicity, kidney function, last stable level, next dose time
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: digoxin and lithium labels
- <sub>`medica-128`, checked by an AI acting as a specialist</sub>

**Change the vancomycin dose after the first levels?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Keep the dose / Change dose or interval / Switch to another antibiotic / Stop when cultures are negative
- *It depends on:* estimated daily exposure, kidney function trend, infection site, organism sensitivity, body weight, other kidney-toxic drugs
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ASHP: vancomycin therapeutic monitoring
- *Documents:* [Therapeutic monitoring of vancomycin for serious methicillin-resistant Staphylococcus aureus…](https://doi.org/10.1093/ajhp/zxaa036) (2020)
- *Also faced in:* [Infectious disease](infectious-disease.md)
- <sub>`medica-031`, checked by an AI acting as a specialist</sub>

**Dose an aminoglycoside once daily by level, or in divided doses?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Large once-daily dose guided by a level / Divided doses with peak and trough / Choose another antibiotic
- *It depends on:* kidney function and trend, infection and germ, pregnancy, burns or cystic fibrosis, heart valve infection, hearing loss
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* FDA: gentamicin label
- <sub>`medica-129`, checked by an AI acting as a specialist</sub>

**Raise the phenytoin dose for a low total level when albumin is low?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Measure the free level first / Keep the dose / Raise the dose cautiously
- *It depends on:* albumin, kidney failure, seizures or side effects, time since dose, valproate use, missed doses
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* FDA: phenytoin label
- <sub>`medica-032`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Drug shortages</b> (3)</summary>

**Give fluids and medicines by mouth instead of by vein during an intravenous fluid shortage?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Oral fluids and tablets / Intravenous push instead of a bag / Keep intravenous fluids for this patient
- *It depends on:* able to drink and absorb, blood pressure and urine output, sodium level, surgery or bowel rest, drug available as tablets, stock on hand
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASHP: fluid shortage management and conservation
- <sub>`medica-061`, checked by an AI acting as a specialist</sub>

**Which patients get a scarce drug first when supply cannot cover everyone?**

- *When:* Choose treatment · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Reserve for patients with no alternative / Lower or less frequent doses for all / Transfer stock or patients between hospitals
- *It depends on:* chance of benefit, alternatives for each patient, urgency, stock and resupply date, cure or comfort as the aim, children with no alternative
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ASHP: managing drug product shortages
- <sub>`medica-060`, checked by an AI acting as a specialist</sub>

**Substitute a different strength or product when the usual one is unavailable?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Alternative strength in pharmacy-prepared doses / FDA-permitted imported or outsourced product / Different drug of the same class / Delay treatment when waiting is safe
- *It depends on:* concentration difference, pump library and barcode ready, staff familiarity, high-alert drug, child or adult doses, expected length of shortage
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASHP: managing drug product shortages; ISMP: drug shortage safety
- <sub>`medica-062`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Drug supply and mixing</b> (5)</summary>

**Use, hold or discard drugs after the pharmacy refrigerator ran warm?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Hold in quarantine and call the maker / Return to use with a shortened expiry / Discard and replace
- *It depends on:* highest and lowest temperature, hours out of range, maker's stability data, past excursions, drug scarcity, doses already given
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* USP: drug storage standards; CDC: vaccine storage and handling
- <sub>`medica-287`, draft</sub>

**Mix this injection on the ward, or wait for the pharmacy to prepare it?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Mix now and use at once / Wait for the pharmacy product / Use a ready-made alternative
- *It depends on:* harm from delay, number of mixing steps, hazardous drug or not, ready-made product in stock, staff trained, pharmacy delivery time
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* USP: sterile compounding; ISMP: safe preparation of injectable drugs
- <sub>`medica-296`, draft</sub>

**Use a drug shipped by the insurer's outside pharmacy for today's infusion?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Use after full pharmacy checks / Use hospital stock and settle payment later / Reject and rebook
- *It depends on:* shipping temperature record, label matches patient and dose, dose changed since ordering, seal intact, hospital policy, harm from delay
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* ASHP: payer-mandated drug distribution
- <sub>`medica-297`, draft</sub>

**How to store two look-alike products that were nearly mixed up?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Separate the shelves and add warning labels / Buy one from another maker / Remove one from ward stock
- *It depends on:* drug risk, label and package likeness, number of near misses, other suppliers, storage space, units that stock them
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* ISMP: look-alike drug names and packaging
- <sub>`medica-300`, draft</sub>

**Which patients must be contacted after a drug lot is recalled?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Call every exposed patient today / Write to patients and family doctors / Remove stock only
- *It depends on:* recall class, lot records, dates given, drug still at home, harm expected, other supply available
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* FDA: drug recalls
- <sub>`medica-286`, draft</sub>

</details>

<details>
<summary><b>Drug-caused confusion</b> (1)</summary>

**Blame cefepime for new confusion in a patient with weak kidneys, or look for another cause?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Switch the antibiotic and watch / Switch and get an EEG the same day / Keep it at a kidney dose while other causes are checked / CT for new focal signs
- *It depends on:* kidney function and dose given, days since the first dose, jerking or speech trouble, infection still active, past brain injury, other sedating drugs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: cefepime label
- *Documents:* [Cefepime-induced neurotoxicity: systematic review](https://doi.org/10.1093/jac/dkac271) (2022)
- <sub>`medica-253`, draft</sub>

</details>

<details>
<summary><b>Drug-caused low sodium</b> (2)</summary>

**Stop or continue desmopressin when it has caused severe low sodium?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue while sodium is raised in a controlled way / Hold and test sodium every few hours / Stop for good when it was only for night urination
- *It depends on:* sodium level and symptoms, reason for the drug, urine output, last dose, alcohol use or poor nutrition, time since sodium fell
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: desmopressin label
- <sub>`medica-130`, checked by an AI acting as a specialist</sub>

**Stop, switch or keep a thiazide when sodium falls?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop and recheck within days / Stop and admit for controlled correction / Switch to a drug less likely to lower sodium / Keep it for a mild stable fall and recheck
- *It depends on:* sodium level and speed of fall, confusion or seizures, weeks since the drug started, fluid status, how well the drug works, antidepressant or other drugs that lower sodium
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: thiazide labels
- <sub>`medica-131`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Falls in hospital</b> (3)</summary>

**Let a patient walk again after a ward fall, or image the hip and spine first?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Walk with staff after a normal exam / Bed rest and X-ray first / CT or MRI when X-ray is normal but pain persists
- *It depends on:* new pain on moving the hip or back, able to bear weight, leg length or rotation, blood pressure on standing, bone disease or cancer, delirium hiding pain
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: acute hip pain and suspected fracture; American Academy of Nursing: Choosing Wisely
- <sub>`medica-134`, checked by an AI acting as a specialist</sub>

**Order a head CT after an unwitnessed ward fall, or observe with timed checks?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* CT now / Timed neurological checks with CT if anything changes / CT now and repeat if worse / No scan when results would not change care
- *It depends on:* head strike or unknown, anticoagulant or antiplatelet drug, alertness compared with before, headache or vomiting, platelets and INR, age and treatment goals
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACEP: mild traumatic brain injury; ACR: head trauma imaging
- *Documents:* [Clinical Policy: Critical Issues in the Management of Adult Patients Presenting to the…](https://doi.org/10.1016/j.annemergmed.2023.01.014) (2023); [ACR Appropriateness Criteria® Head Trauma: 2021 Update](https://doi.org/10.1016/j.jacr.2021.01.006) (2021)
- <sub>`medica-132`, checked by an AI acting as a specialist</sub>

**Give the next blood thinner dose after a ward fall with a possible head strike?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Hold until the scan is read / Give when head strike is excluded and the exam is unchanged / Hold and prepare reversal when bleeding is likely
- *It depends on:* which drug and hours since last dose, neurological exam, CT result, reason for the drug such as valve or recent clot, kidney function, other bleeding or fracture
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACEP: mild traumatic brain injury; ACC: bleeding on oral anticoagulants
- *Documents:* [2020 ACC Expert Consensus Decision Pathway on Management of Bleeding in Patients on Oral…](https://doi.org/10.1016/j.jacc.2020.04.053) (2020)
- <sub>`medica-133`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Food, fluids and activity orders</b> (4)</summary>

**Feed a patient whose test or procedure keeps being delayed?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Clear fluids until the usual cutoff / Feed now and restart the fast / Keep fasting with glucose by vein
- *It depends on:* new procedure time and sedation plan, hours without food, insulin or other glucose-lowering drug, malnutrition, slow stomach or aspiration risk, child or pregnant
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASA: preoperative fasting
- <sub>`medica-135`, checked by an AI acting as a specialist</sub>

**Get this ward patient walking today, or keep bed rest?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Walk with staff today / Therapist assessment first / Chair for meals only / Bed rest with a review date
- *It depends on:* reason for the bed rest order, blood pressure on standing, fracture or spine limits, oxygen need, walking before admission, lines and pain control
- *AI:* ● recommends. Today: early research
- *Guidance to check:* American Academy of Nursing: Choosing Wisely
- *Documents:* [Choosing Wisely: American Academy of Nursing highlights unnecessary nursing practices](https://ajnoffthecharts.com/choosing-wisely-american-academy-of-nursing-highlights-unnecessary-nursing-practices/)
- <sub>`medica-136`, checked by an AI acting as a specialist</sub>

**Keep a low-salt or thickened diet when a ward patient is hardly eating?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Relax the diet and add supplements / Keep the diet and get dietitian help / Repeat the swallow test / Accept the risk and eat for comfort
- *It depends on:* food and fluid intake, weight loss, swelling or ascites, swallow test findings, repeated chest infection, patient wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASPEN: malnutrition in hospital; ASHA: adult swallowing problems
- <sub>`medica-137`, checked by an AI acting as a specialist</sub>

**Stop maintenance fluid by vein in a ward adult who has started to drink?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop and encourage drinking / Lower the rate and review tonight / Continue with daily sodium and weight / Fluid by feeding tube
- *It depends on:* amount drunk, ongoing losses, sodium and creatinine trend, heart, liver or kidney failure, weight and swelling, urine output
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`medica-138`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Giving drugs at the bedside</b> (2)</summary>

**Ask a second nurse to check this dose independently, or go ahead alone?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Full independent double check / Barcode and single check / Call the pharmacist to check
- *It depends on:* drug on the high-risk list, pump programming, dose calculation needed, child or pregnant patient, barcode check done, staff nearby
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* ISMP: independent double checks
- <sub>`medica-274`, draft</sub>

**Which as-needed pain drug to give when two active orders both fit?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Give the milder drug first / Give the stronger drug / Ask the prescriber to clarify the orders
- *It depends on:* pain score and function, sleepiness, breathing rate, last doses given, ability to swallow, order instructions
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* Joint Commission: range and as-needed orders; ASPMN: as-needed range orders
- <sub>`medica-276`, draft</sub>

</details>

<details>
<summary><b>High blood pressure in hospital</b> (4)</summary>

**Give an extra drug for high blood pressure without symptoms on the ward?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Treat the trigger and recheck / Restart missed home drugs / Adjust tablets for discharge
- *It depends on:* repeat reading, signs of organ damage, pain or anxiety, missed home drugs, age, recent stroke or surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA: elevated blood pressure in the acute care setting
- *Documents:* [The Management of Elevated Blood Pressure in the Acute Care Setting: A Scientific Statement…](https://doi.org/10.1161/hyp.0000000000000238) (2024)
- *Also faced in:* [Cardiology](cardiology.md)
- <sub>`medica-033`, checked by an AI acting as a specialist</sub>

**Restart home clonidine or a beta blocker tonight after missed doses in hospital?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Restart at the usual dose / Restart lower and build up / Use a patch or vein form / Hold while pressure or pulse is low
- *It depends on:* days missed, blood pressure and pulse now, shaking, sweating or chest pain, usual dose, heart failure or slow pulse, able to swallow
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: clonidine and beta blocker labels
- <sub>`medica-139`, checked by an AI acting as a specialist</sub>

**Cancel a standing order for as-needed blood pressure injections on the ward?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Cancel and ask for a bedside check at set limits / Replace with regular tablets / Keep it for a condition with a set target
- *It depends on:* reason it was written, doses given and pressure falls after them, signs of organ damage, missed home tablets, stroke or recent surgery target, age
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA: elevated blood pressure in the acute care setting
- *Documents:* [The Management of Elevated Blood Pressure in the Acute Care Setting: A Scientific Statement…](https://doi.org/10.1161/hyp.0000000000000238) (2024)
- <sub>`medica-140`, checked by an AI acting as a specialist</sub>

**Stop blood pressure tablets added in hospital before the patient goes home?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Return to the home tablets / Keep the new tablet with an early check / Keep it and stop another tablet
- *It depends on:* home readings before admission, readings in the last days, pain, fever or steroids now settled, age and falls, stroke, heart failure or kidney disease, early visit available
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA: elevated blood pressure in the acute care setting
- *Documents:* [The Management of Elevated Blood Pressure in the Acute Care Setting: A Scientific Statement…](https://doi.org/10.1161/hyp.0000000000000238) (2024)
- <sub>`medica-141`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Hospital care at home</b> (3)</summary>

**Treat an acutely ill patient with hospital-level care at home instead of on a ward?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Ward admission / Home hospital care straight from the emergency department / Short ward stay then home hospital care
- *It depends on:* diagnosis and expected course, vital sign stability, oxygen need, distance and emergency response time, safe home with power and phone, patient and caregiver wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CMS: Acute Hospital Care at Home
- *Documents:* [Acute Hospital Care at Home Data Release Fact Sheet](https://www.cms.gov/newsroom/fact-sheets/acute-hospital-care-home-data-release-fact-sheet-0) (2026)
- <sub>`medica-142`, checked by an AI acting as a specialist</sub>

**How to give an intravenous drug at home when there is no caregiver?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Switch to tablets when equal / Nurse visits for each dose / Teach self-infusion / Daily infusion center visits
- *It depends on:* doses per day, first dose tolerated, memory, vision and hand function, line type, drug needing levels or watching, nurse or infusion center within reach
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: outpatient parenteral antimicrobial therapy; Infusion Nurses Society: infusion therapy standards
- <sub>`medica-143`, checked by an AI acting as a specialist</sub>

**Bring a patient receiving hospital care at home back to the ward?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Return now by ambulance / Urgent home visit with video doctor and tests / Change treatment and check more often / Comfort care at home
- *It depends on:* breathing rate and oxygen trend, blood pressure, new confusion, response to treatment, home visit time, caregiver coping, treatment goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CMS: Acute Hospital Care at Home
- *Documents:* [Acute Hospital Care at Home Data Release Fact Sheet](https://www.cms.gov/newsroom/fact-sheets/acute-hospital-care-home-data-release-fact-sheet-0) (2026)
- <sub>`medica-144`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Infusion pump problems</b> (7)</summary>

**Which treatment when a vasopressor or calcium infusion leaks into the arm?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stop, draw back, raise the arm and watch / Inject an antidote around the site / Call a surgeon now
- *It depends on:* drug and amount leaked, minutes since the leak, skin color and blisters, pulse and feeling in the hand, line still in place, need for the infusion
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: norepinephrine label; Infusion Nurses Society: infusion therapy standards
- <sub>`medica-145`, checked by an AI acting as a specialist</sub>

**Keep a critical infusion on its own pump, or change pumps, when moving between units?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Travel on the same pump and change after settling / Start the new pump on a second line and overlap / Change pumps quickly before leaving
- *It depends on:* drug and how fast it wears off, blood pressure dependence, pump and drug library match, spare line and pump, travel time, battery life
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ISMP: smart infusion pumps
- *Documents:* [Guidelines for Optimizing Safe Implementation and Use of Smart Infusion Pumps](https://home.ecri.org/blogs/ismp-resources/guidelines-for-optimizing-safe-implementation-and-use-of-smart-infusion-pumps) (2020)
- <sub>`medica-146`, checked by an AI acting as a specialist</sub>

**Override the pump's dose limit alert for an urgent infusion?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stop and recheck the order, weight and drug entry / Override a soft limit after a second person agrees / Give a hand-controlled dose while the entry is fixed
- *It depends on:* size of the breach and hard or soft limit, how unstable the patient is, weight entered, drug concentration and library entry, order recheck, second nurse available
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ISMP: smart infusion pumps
- *Documents:* [Guidelines for Optimizing Safe Implementation and Use of Smart Infusion Pumps](https://home.ecri.org/blogs/ismp-resources/guidelines-for-optimizing-safe-implementation-and-use-of-smart-infusion-pumps) (2020)
- <sub>`medica-147`, checked by an AI acting as a specialist</sub>

**Run two drugs through one line when it is not known whether they mix safely?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Place another line / Give them one after the other with a flush between / Run together once a pharmacist confirms
- *It depends on:* both drugs and fluids, urgency of each, number of lines, newborn or adult, calcium, phenytoin or feeding solution involved, pharmacist reply time
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Infusion Nurses Society: infusion therapy standards; FDA: ceftriaxone label
- <sub>`medica-148`, checked by an AI acting as a specialist</sub>

**Which unit may run this high-risk infusion: ward, step-down or ICU?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Ward with extra checks / Step-down unit / ICU
- *It depends on:* drug and dose range, monitoring needed, nurse training, vital signs, line type, bed availability
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* Local policy; ISMP: high-alert medications
- <sub>`medica-282`, draft</sub>

**Stop an infusion at once, or bring it down in steps, when the wrong rate or line is found?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop and treat the effect / Return to the ordered rate and watch closely / Step down while a replacement line runs
- *It depends on:* drug infused, amount given in excess or missed, blood pressure and alertness, dependence on a vasopressor or insulin, time running, antidote available
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ISMP: smart infusion pumps
- *Documents:* [Guidelines for Optimizing Safe Implementation and Use of Smart Infusion Pumps](https://home.ecri.org/blogs/ismp-resources/guidelines-for-optimizing-safe-implementation-and-use-of-smart-infusion-pumps) (2020)
- <sub>`medica-149`, checked by an AI acting as a specialist</sub>

**Flush, reposition or replace the line when the pump keeps sounding a blockage alarm?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Straighten the arm and tubing / Check blood return and flush if the drug allows / Stop and place a new line
- *It depends on:* site pain or swelling, blood return, arm position, kinks, drug in the line, harm from interruption
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* INS: infusion therapy standards
- <sub>`medica-281`, draft</sub>

</details>

<details>
<summary><b>Insulin errors</b> (4)</summary>

**Order the home insulin dose as listed when it looks too high for a newly admitted patient?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Confirm with family and pharmacy, then order / Order a reduced share of the listed dose tonight / Start afresh from body weight
- *It depends on:* listed dose for body weight, concentrated insulin or pump at home, how often doses are really taken, A1c and glucose now, eating or not, kidney function
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ISMP: subcutaneous insulin use in adults; ADA: diabetes care in the hospital
- *Documents:* [Guidelines for Optimizing Safe Subcutaneous Insulin Use in Adults](https://home.ecri.org/blogs/ismp-resources/guidelines-for-optimizing-safe-subcutaneous-insulin-use-in-adults) (2017); [16. Diabetes Care in the Hospital: Standards of Care in Diabetes-2027](https://doi.org/10.2337/dc27-s016) (2027)
- <sub>`medica-150`, checked by an AI acting as a specialist</sub>

**Still give tonight's long-acting insulin after rapid insulin was given in its place by mistake?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Treat the rapid insulin first and give long-acting later tonight / Give a reduced long-acting dose now / Skip it and use a glucose and insulin infusion
- *It depends on:* diabetes type, dose of rapid insulin given, glucose now and trend, hours until the rapid insulin wears off, able to eat, kidney function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ISMP: subcutaneous insulin use in adults
- *Documents:* [Guidelines for Optimizing Safe Subcutaneous Insulin Use in Adults](https://home.ecri.org/blogs/ismp-resources/guidelines-for-optimizing-safe-subcutaneous-insulin-use-in-adults) (2017)
- <sub>`medica-151`, checked by an AI acting as a specialist</sub>

**Move to a closely monitored bed, or stay on the ward, after a large insulin dosing error?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Food or glucose by vein with frequent checks on the ward / Step-down or ICU with a concentrated glucose infusion / Short watch when only a small rapid-acting excess was given
- *It depends on:* insulin type and dose given, hours since the dose, glucose trend and potassium, able to eat, kidney and liver function, vein access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`medica-152`, checked by an AI acting as a specialist</sub>

**Tell and test patients after one insulin pen may have been used on two people?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Tell both patients and offer hepatitis and HIV tests / Tell, test and start HIV prevention by exposure risk / Confirm the facts first, then tell the same day
- *It depends on:* whether a needle or only the pen was shared, infection status of the first patient, hours since the event, hepatitis B vaccination, pregnancy, record of who received it
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* CDC: injection safety; FDA: insulin pen label
- <sub>`medica-153`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Kidney dosing</b> (8)</summary>

**Add a cystatin C test before dosing a drug with a narrow safety margin?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Creatinine estimate alone / Creatinine plus cystatin C / Timed urine clearance / Direct drug level
- *It depends on:* muscle mass, amputation or frailty, creatinine-based eGFR, steroid use, thyroid disease, drug toxicity risk
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* NKF: estimating kidney function
- *Documents:* [KDIGO 2024 clinical practice guideline on evaluation and management of chronic kidney disease:…](https://doi.org/10.1093/ajhp/zxaf044) (2025)
- <sub>`medica-034`, checked by an AI acting as a specialist</sub>

**Cut an antibiotic dose now in new kidney injury, or keep full dose for the first days?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Full dose and recheck within a day or two / Reduce now / Dose by measured drug levels / Switch to a drug not cleared by the kidney
- *It depends on:* creatinine trend, urine output, infection severity, drug safety margin, drug level available, volume status, baseline kidney function
- *AI:* ● recommends. Today: early research
- *Guidance to check:* KDIGO: drug dosing in acute kidney injury; ASHP/IDSA: vancomycin monitoring
- *Also faced in:* [Critical care](critical-care.md), [Nephrology](nephrology.md)
- <sub>`medica-035`, checked by an AI acting as a specialist</sub>

**Move or add a drug dose around hemodialysis days?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Give after each dialysis session / Usual time plus an extra dose after dialysis / Choose a drug that dialysis does not remove
- *It depends on:* how much dialysis removes the drug, dialysis schedule and missed sessions, urine still made, reason for the drug, level before dialysis, vein access
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: drug labels on hemodialysis dosing
- <sub>`medica-154`, checked by an AI acting as a specialist</sub>

**Raise antibiotic doses for very high kidney clearance in a young critically ill patient?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Standard dose / Higher or more frequent doses / Prolonged infusion of the same daily dose / Dose by drug level
- *It depends on:* measured urine clearance, age, trauma or burn or brain injury, organism sensitivity, response so far, drug level available
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* SCCM: Surviving Sepsis Campaign adult guidelines
- *Documents:* [Antimicrobial therapeutic drug monitoring in critically ill adult patients: a Position Paper](https://doi.org/10.1007/s00134-020-06050-1) (2020)
- <sub>`medica-155`, checked by an AI acting as a specialist</sub>

**Raise antibiotic doses when continuous dialysis starts in a patient with sepsis?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Raise to a continuous-dialysis dose / Keep the kidney-failure dose / Dose by drug level
- *It depends on:* dialysis fluid rate, urine still made, organism sensitivity, hours of circuit downtime, drug safety margin, level available
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SCCM: Surviving Sepsis Campaign adult guidelines; FDA: antibiotic labels on dialysis dosing
- *Documents:* [Antimicrobial therapeutic drug monitoring in critically ill adult patients: a Position Paper](https://doi.org/10.1007/s00134-020-06050-1) (2020)
- <sub>`medica-156`, checked by an AI acting as a specialist</sub>

**Which kidney estimate to dose by when creatinine clearance and eGFR disagree?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Creatinine clearance as the label states / eGFR adjusted to body size / Creatinine plus cystatin C estimate / Measured clearance or drug level
- *It depends on:* formula named in the drug label, body size, muscle mass, creatinine stable or changing, narrow safety margin, age
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* KDIGO: chronic kidney disease; FDA: kidney function in drug labeling
- *Documents:* [KDIGO 2024 clinical practice guideline on evaluation and management of chronic kidney disease:…](https://doi.org/10.1093/ajhp/zxaf044) (2025)
- <sub>`medica-157`, checked by an AI acting as a specialist</sub>

**Pause metformin or an SGLT2 inhibitor during acute illness?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Pause both / Pause only the drug at risk / Continue with daily checks
- *It depends on:* eGFR trend, lactate, eating and drinking, planned contrast scan or surgery, ketones, heart failure
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: metformin and SGLT2 inhibitor labels; ADA: diabetes care in the hospital
- *Documents:* [16. Diabetes Care in the Hospital: Standards of Care in Diabetes-2027](https://doi.org/10.2337/dc27-s016) (2027); [KDIGO 2024 clinical practice guideline on evaluation and management of chronic kidney disease:…](https://doi.org/10.1093/ajhp/zxaf044) (2025)
- <sub>`medica-036`, checked by an AI acting as a specialist</sub>

**Stop a suspected kidney-toxic drug when creatinine rises in hospital?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Substitute another drug / Continue at adjusted dose with daily tests / Stop without replacement
- *It depends on:* size and timing of the rise, drug that only blocks creatinine release such as trimethoprim, drug level, other kidney-toxic drugs, volume status and urine sediment, how essential the drug is
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: drug labels on kidney toxicity; ASHP: vancomycin therapeutic monitoring
- *Documents:* [Therapeutic monitoring of vancomycin for serious methicillin-resistant Staphylococcus aureus…](https://doi.org/10.1093/ajhp/zxaa036) (2020)
- <sub>`medica-037`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Late, missed or refused doses</b> (5)</summary>

**Give the first dose of a new daily drug tonight, or start at the usual morning time?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Give now / Start at the next standard time / Give now and move to standard times in steps
- *It depends on:* urgency of effect, last home dose, monitoring at night, sleep effects, overlap with another drug, food needed
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* ISMP: timely administration of scheduled medications; Local policy
- <sub>`medica-275`, draft</sub>

**Repeat a dose when the tablet is vomited, spat out or found in the bed?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Do not repeat and watch / Repeat the full dose / Call the pharmacist before deciding
- *It depends on:* minutes since the dose, tablet seen whole, drug safety margin, symptoms, blood level or effect measurable, next dose time
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* Local policy
- <sub>`medica-278`, draft</sub>

**Replace a medicated skin patch that fell off now, or wait for the usual change day?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Replace now and keep the change day / Replace now and restart the schedule / Wait and call the prescriber
- *It depends on:* drug in the patch, hours since it fell off, days it was worn, symptoms, skin condition, patch found or not
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* FDA: transdermal patch labeling; ISMP: patch safety
- <sub>`medica-279`, draft</sub>

**Give a due drug before the patient leaves for a test, or after the return?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Give before leaving / Give on return / Send a nurse to give it on time
- *It depends on:* drug and harm from delay, test length, effect on the test, sedation or low blood pressure risk, fasting, nurse escort
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* ISMP: timely administration of scheduled medications; Local policy
- <sub>`medica-280`, draft</sub>

**Call the prescriber after a patient refuses a dose, or try again later?**

- *When:* Monitor · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Talk and offer again within the hour / Call now / Record and raise at the morning round
- *It depends on:* drug and harm from missing it, reason for refusal, doses refused so far, ability to decide, other forms available, time of day
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* Local policy
- <sub>`medica-277`, draft</sub>

</details>

<details>
<summary><b>Lines, tubes and monitors</b> (7)</summary>

**Which line for a ward patient who needs vein access beyond a few days?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Ultrasound-guided arm vein line / Midline / Long arm line (PICC) / Tablets and no line
- *It depends on:* days of treatment, drug safe for an arm vein or not, kidney disease, vein quality, past clot or line infection, tablet option
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* Infusion Nurses Society: infusion therapy standards
- *Documents:* [The Michigan Appropriateness Guide for Intravenous Catheters (MAGIC): Results From a…](https://doi.org/10.7326/M15-0744) (2015)
- <sub>`medica-258`, draft</sub>

**Skip overnight vital sign checks in a stable ward patient?**

- *When:* Monitor · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Skip checks tonight / Lengthen the gap between checks / Keep usual checks
- *It depends on:* warning score trend over a day, new opioid or sedative, day of surgery or transfusion, infection under treatment, delirium or poor sleep, continuous monitor in place
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* American Academy of Nursing: Choosing Wisely; SHM: Choosing Wisely in hospital medicine
- *Documents:* [Choosing Wisely: American Academy of Nursing highlights unnecessary nursing practices](https://ajnoffthecharts.com/choosing-wisely-american-academy-of-nursing-highlights-unnecessary-nursing-practices/)
- <sub>`medica-158`, checked by an AI acting as a specialist</sub>

**Stop continuous heart monitoring on the ward?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop now / Continue for a set time then review / Stop and repeat a single ECG
- *It depends on:* reason it was started, rhythm trouble in the last day, cause of fainting or chest pain settled, QT-prolonging drug, potassium and magnesium, hours monitored
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA: electrocardiographic monitoring in hospital; SHM: Choosing Wisely in hospital medicine
- *Documents:* [Update to Practice Standards for Electrocardiographic Monitoring in Hospital Settings: A…](https://doi.org/10.1161/cir.0000000000000527) (2017); [Choosing Wisely in adult hospital medicine: Five opportunities for improved healthcare value](https://www.pubmed.gov/23956231/) (2013)
- <sub>`medica-159`, checked by an AI acting as a specialist</sub>

**Take out the bladder catheter today, or keep it for a stated reason?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Remove and watch for passing urine / Change to an external device or in-and-out catheter / Keep with a daily review
- *It depends on:* reason it was placed, hourly urine needed for treatment, retention or blockage, open sacral wound with leakage, recent pelvic or urologic surgery, comfort care
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SHM: Choosing Wisely in hospital medicine; CDC: catheter-associated urinary tract infection prevention
- *Documents:* [The Ann Arbor Criteria for Appropriate Urinary Catheter Use in Hospitalized Medical Patients:…](https://doi.org/10.7326/m14-1304) (2015); [Choosing Wisely in adult hospital medicine: Five opportunities for improved healthcare value](https://www.pubmed.gov/23956231/) (2013); [Choosing Wisely: American Academy of Nursing highlights unnecessary nursing practices](https://ajnoffthecharts.com/choosing-wisely-american-academy-of-nursing-highlights-unnecessary-nursing-practices/)
- <sub>`medica-160`, checked by an AI acting as a specialist</sub>

**Turn down or stop oxygen in a ward patient whose saturation is above target?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Step down and recheck / Stop and test at rest and walking / Keep the flow for a stated reason
- *It depends on:* saturation on present flow, risk of retaining carbon dioxide, breathing rate, home oxygen use, saturation when walking, carbon monoxide poisoning or collapsed lung
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SHM: Choosing Wisely in hospital medicine
- *Documents:* [Choosing Wisely in Adult Hospital Medicine: Co-creation of New Recommendations for Improved…](https://doi.org/10.1007/s11606-021-07269-4) (2022)
- <sub>`medica-161`, checked by an AI acting as a specialist</sub>

**Which step when a patient cannot pass urine hours after the catheter came out?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Help to the toilet, stop culprit drugs and rescan / Drain once and recheck / Replace the catheter and plan a later trial / Urgent spine assessment
- *It depends on:* bladder scan volume, pain or urge, hours since removal, opioid or anticholinergic use, constipation or enlarged prostate, new leg weakness or saddle numbness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: catheter-associated urinary tract infection prevention
- *Documents:* [The Ann Arbor Criteria for Appropriate Urinary Catheter Use in Hospitalized Medical Patients:…](https://doi.org/10.7326/m14-1304) (2015)
- <sub>`medica-162`, checked by an AI acting as a specialist</sub>

**Send a patient home with a surgical drain, or wait until it can come out?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Home with teaching and a booked removal date / Remove before discharge / Home with nurse visits / Stay for leak or infection
- *It depends on:* daily drain volume and color, fever or leak, who will empty it, vision and hand function, nurse visits available, clinic date for removal
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`medica-163`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Liver dosing</b> (6)</summary>

**Start, continue or stop a statin in a patient with cirrhosis?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Usual dose in compensated disease / Low dose with early blood tests / Avoid or stop in advanced disease
- *It depends on:* Child-Pugh class, bilirubin, past heart attack or stroke, muscle pain or high creatine kinase, alcohol use, interacting drugs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AASLD: portal hypertension and varices in cirrhosis; FDA: statin labels
- *Documents:* [AASLD Practice Guidance on risk stratification and management of portal hypertension and…](https://doi.org/10.1097/hep.0000000000000647) (2024)
- <sub>`medica-164`, checked by an AI acting as a specialist</sub>

**Which anticoagulant for a clot or atrial fibrillation in a patient with cirrhosis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Direct oral anticoagulant suited to liver class / Heparin-type injection / Warfarin / No anticoagulant
- *It depends on:* Child-Pugh class, varices checked and treated, platelet count, kidney function, INR already raised, reason for treatment
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AASLD: vascular liver disorders; FDA: direct oral anticoagulant labels
- *Documents:* [Vascular Liver Disorders, Portal Vein Thrombosis, and Procedural Bleeding in Patients With…](https://doi.org/10.1002/hep.31646) (2021); [Anticoagulation for stroke prevention in atrial fibrillation and treatment of venous…](https://doi.org/10.1016/j.jtha.2024.05.023) (2024)
- <sub>`medica-165`, checked by an AI acting as a specialist</sub>

**Which pain reliever for moderate pain in a patient with cirrhosis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Acetaminophen at a lowered daily limit / Local or topical treatment / Low-dose short-acting opioid with a laxative
- *It depends on:* Child-Pugh class, past encephalopathy, ascites or varices, kidney function, alcohol use, bowel habit
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AASLD: palliative care and symptoms in decompensated cirrhosis
- *Documents:* [AASLD Practice Guidance: Palliative care and symptom-based management in decompensated…](https://doi.org/10.1002/hep.32378) (2022)
- <sub>`medica-038`, checked by an AI acting as a specialist</sub>

**Which sedative, if any, for agitation or a procedure in a patient with cirrhosis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No sedative and treat encephalopathy / Short-acting drug in a monitored setting / Benzodiazepine for alcohol withdrawal / Anesthesia team with airway protection
- *It depends on:* encephalopathy now or before, alcohol withdrawal, airway and bleeding risk, Child-Pugh class, kidney function, urgency of the procedure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AASLD: hepatic encephalopathy; ASAM: alcohol withdrawal management
- <sub>`medica-166`, checked by an AI acting as a specialist</sub>

**Restart a needed drug after liver injury from it has settled?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Never restart / Use an unrelated drug / Supervised restart with frequent liver tests
- *It depends on:* jaundice or liver failure during the injury, fever or rash or eosinophils, how essential the drug is, alternatives, other suspects, tests possible every week
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACG: drug-induced liver injury; AASLD: drug-induced liver injury
- *Documents:* [ACG Clinical Guideline: Diagnosis and Management of Idiosyncratic Drug-Induced Liver Injury](https://doi.org/10.14309/ajg.0000000000001259) (2021); [AASLD practice guidance on drug, herbal, and dietary supplement-induced liver injury](https://doi.org/10.1002/hep.32689) (2023)
- <sub>`medica-167`, checked by an AI acting as a specialist</sub>

**Stop a suspected drug when liver enzymes rise on treatment?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue and repeat tests soon / Stop and follow to recovery / Stop and refer urgently to hepatology
- *It depends on:* enzyme rise and pattern, bilirubin, INR, symptoms, time since drug started, viral hepatitis or alcohol
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACG: drug-induced liver injury; FDA: drug-induced liver injury
- *Documents:* [ACG Clinical Guideline: Diagnosis and Management of Idiosyncratic Drug-Induced Liver Injury](https://doi.org/10.14309/ajg.0000000000001259) (2021)
- <sub>`medica-039`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Loss of function in hospital</b> (1)</summary>

**Is loss of independence likely enough to choose a geriatric ward for an older inpatient?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Geriatric ward / Usual ward with daily therapy and walking / Usual ward with geriatric team visits
- *It depends on:* age, memory test score, daily tasks managed before illness, walking now, main illness needs, bed on the unit
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* Local policy
- *Documents:* [Hospital admission risk profile (HARP): identifying older patients at risk for functional…](https://doi.org/10.1111/j.1532-5415.1996.tb00910.x) (1996); [Effectiveness of acute geriatric unit care using acute care for elders components: a…](https://doi.org/10.1111/jgs.12028) (2012)
- <sub>`medica-244`, draft</sub>

</details>

<details>
<summary><b>Medication harm</b> (4)</summary>

**Is drug harm after discharge likely enough to arrange pharmacist follow-up at home?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Pharmacist call and follow-up with the clinic / Home visit by a pharmacist or nurse / Teaching before discharge only
- *It depends on:* number of medicines, changes made this stay, anticoagulant or insulin or opioid, kidney function, memory and help at home, past drug-related admission
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASHP: pharmacist role in care transitions
- *Documents:* [Effect of an In-Hospital Multifaceted Clinical Pharmacist Intervention on the Risk of…](https://doi.org/10.1001/jamainternmed.2017.8274) (2018)
- <sub>`medica-245`, draft</sub>

**Is kidney injury likely enough to avoid vancomycin with piperacillin-tazobactam?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Pair vancomycin with another broad antibiotic / Replace vancomycin / Use both briefly with daily creatinine / Leave vancomycin out when resistant staph is unlikely
- *It depends on:* baseline kidney function, fluid status and blood pressure, other kidney-toxic drugs, resistant germ risk, planned days together, allergy to alternatives
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASHP/IDSA: vancomycin therapeutic monitoring
- *Documents:* [Vancomycin combined with piperacillin/tazobactam increases the risk of acute kidney injury…](https://doi.org/10.1093/jac/dkae410) (2025)
- <sub>`medica-247`, draft</sub>

**Query a daily methotrexate order before dispensing?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Hold and call the prescriber / Change to weekly after confirmation / Dispense for verified cancer treatment
- *It depends on:* reason for treatment, dose, weekly use at home, kidney function, blood counts, who wrote the order
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ISMP: targeted medication safety best practices; FDA: methotrexate label
- *Documents:* [Targeted Medication Safety Best Practices for Hospitals](https://home.ecri.org/blogs/ismp-resources/targeted-medication-safety-best-practices-for-hospitals) (2026)
- <sub>`medica-040`, checked by an AI acting as a specialist</sub>

**Add an antidote or surgical review when a chemotherapy drug leaks from a vein?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stop, draw back and warm or cool only / Same steps plus a drug-specific antidote / Same steps plus urgent surgical review
- *It depends on:* drug and concentration, volume leaked, hours since leak, blisters or pale skin, limb circulation, central or small line
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Oncology Nursing Society/ASCO: antineoplastic extravasation; Infusion Nurses Society: infusion therapy standards
- *Documents:* [ONS/ASCO Guideline on the Management of Antineoplastic Extravasation](https://doi.org/10.1188/25.cjon.384-399) (2025)
- <sub>`medica-041`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Medication system review</b> (5)</summary>

**Which drugs are given first when the computer system goes down?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Time-critical drugs first from paper records / All due drugs after a pharmacist confirms / Delay low-risk drugs until the system returns
- *It depends on:* last printed drug record, time-critical drugs due, allergies known, cabinet access, expected downtime, ward staffing
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ONC: SAFER contingency planning guide; ISMP: timely administration of scheduled medications
- <sub>`medica-288`, draft</sub>

**Change a pump dose limit that staff override many times a week?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Widen the limit / Keep it and retrain staff / Add a separate entry for that unit
- *It depends on:* override count, doses actually given, harm reports, hard or soft limit, unit type, references for the range
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ISMP: smart infusion pumps
- *Documents:* [Guidelines for Optimizing Safe Implementation and Use of Smart Infusion Pumps](https://home.ecri.org/blogs/ismp-resources/guidelines-for-optimizing-safe-implementation-and-use-of-smart-infusion-pumps) (2020)
- <sub>`medica-283`, draft</sub>

**Turn off, soften or keep a drug alert that is nearly always dismissed?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Keep as it is / Limit it to high-risk patients / Turn it off and track harm
- *It depends on:* override rate, harm prevented or missed, severity of the interaction, patient groups, alerts per order, duplicate alerts
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ISMP: computerized order entry; ONC: SAFER guides
- <sub>`medica-284`, draft</sub>

**Which step when the controlled drug count is short at shift change?**

- *When:* Monitor · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Recount and trace records with a witness / Call the charge nurse and pharmacy now / Lock the cabinet and start a formal review
- *It depends on:* size of the gap, last correct count, waste records, staff on duty, past gaps on this unit, patient effect
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* DEA: controlled substance loss reporting; ASHP: preventing controlled substance diversion
- <sub>`medica-295`, draft</sub>

**Which reported drug errors need a full investigation first?**

- *When:* Hand over and follow up · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Full review now / Short local review / Add to trend tracking
- *It depends on:* harm caused, possible harm, drug involved, repeat pattern, number of patients exposed, system fault suspected
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Joint Commission: sentinel events; NCC MERP: error harm index
- <sub>`medica-285`, draft</sub>

</details>

<details>
<summary><b>Medicines around surgery</b> (6)</summary>

**Continue a serotonin antidepressant before surgery with high bleeding risk?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue / Continue and stop other bleeding-risk drugs / Taper or switch weeks ahead with psychiatry
- *It depends on:* severity of depression and past relapse, withdrawal risk of the drug, aspirin or anti-inflammatory use, bleeding risk of the operation, weeks until surgery, methylene blue or linezolid planned
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SPAQI: psychiatric medicines before surgery
- *Documents:* [Preoperative Management of Medications for Psychiatric Diseases: Society for Perioperative…](https://doi.org/10.1016/j.mayocp.2021.11.011) (2022)
- <sub>`medica-168`, checked by an AI acting as a specialist</sub>

**Go ahead with elective surgery in a patient still taking a GLP-1 drug?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Proceed as planned / Stomach ultrasound then decide / Proceed with full-stomach precautions / Postpone
- *It depends on:* current nausea or bloating, dose build-up phase, dose and drug, other causes of slow stomach, day-long liquid diet followed, urgency of surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASA/AGA/ASMBS: GLP-1 drugs before elective surgery
- *Documents:* [Most patients can continue diabetes, weight loss GLP-1 drugs before surgery, those at highest…](https://www.eurekalert.org/news-releases/1063110) (2024)
- <sub>`medica-042`, checked by an AI acting as a specialist</sub>

**Postpone an operation when a patient took a herbal supplement this week?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stop it and go ahead / Go ahead with a clotting check or general anesthesia / Postpone for high-bleeding surgery
- *It depends on:* which product and last dose, bleeding or sedation effect, surgery in a closed space, anticoagulant or antiplatelet use, spinal anesthesia planned, urgency
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SPAQI: dietary supplements before surgery
- *Documents:* [Preoperative Management of Surgical Patients Using Dietary Supplements: Society for…](https://doi.org/10.1016/j.mayocp.2020.08.016) (2021)
- <sub>`medica-169`, checked by an AI acting as a specialist</sub>

**Stop an estrogen birth control pill before major surgery with long bed rest?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue with clot prevention / Stop weeks before and use other contraception / Change to a progestin-only method
- *It depends on:* days of reduced walking, past clot or clotting disorder, smoking and body weight, weeks until surgery, pregnancy risk, cancer surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SPAQI: endocrine and hormonal medicines before surgery; ACOG: hormonal contraception with coexisting conditions
- *Documents:* [Preoperative Management of Endocrine, Hormonal, and Urologic Medications: Society for…](https://doi.org/10.1016/j.mayocp.2020.10.002) (2021)
- <sub>`medica-170`, checked by an AI acting as a specialist</sub>

**Stop low-dose aspirin before noncardiac surgery in a patient without a stent?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop about a week before / Continue through surgery / Stop for good when there is no past vascular disease
- *It depends on:* reason for aspirin, past heart attack, stroke or bypass, bleeding risk of the operation, surgery in a closed space, days until surgery, other blood thinner
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CHEST: perioperative antithrombotic therapy; AHA/ACC: perioperative cardiovascular management for noncardiac surgery
- *Documents:* [Perioperative Management of Antithrombotic Therapy: An American College of Chest Physicians…](https://doi.org/10.1016/j.chest.2022.07.025) (2022); [2026 AHA/ACC/ACS/ASNC/HRS/SCA/SCCT/SCMR/SVM Guideline for Perioperative Cardiovascular…](https://doi.org/10.1161/cir.0000000000001472) (2026)
- <sub>`medica-171`, checked by an AI acting as a specialist</sub>

**Which plan for Parkinson drugs when surgery means a long fast?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Usual tablets with a sip up to anesthesia / Dose by feeding tube during and after surgery / Dopamine patch bridge with neurology advice
- *It depends on:* dose times and off periods, hours of fasting, length of operation, gut surgery or no absorption after, brain stimulator or infusion pump, past confusion on dopamine drugs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SPAQI: neurologic medicines before surgery
- *Documents:* [Preoperative Management of Medications for Neurologic Diseases: Society for Perioperative…](https://doi.org/10.1016/j.mayocp.2021.11.010) (2022)
- <sub>`medica-172`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Moves between units</b> (3)</summary>

**Move a ward patient to another unit overnight, or wait until morning?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Wait until morning / Move now with full spoken handover / Move a more stable patient instead
- *It depends on:* warning score, delirium risk, infusions or oxygen, urgency of the patient needing the bed, receiving nurse and doctor ready for handover, family told
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`medica-173`, checked by an AI acting as a specialist</sub>

**Send a patient to another hospital now, before records and images are complete?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Go now and phone the key facts, files to follow / Brief hold for drug list and images / Delay until stable and complete
- *It depends on:* time-critical treatment waiting, airway and blood pressure stability, last doses of blood thinner, sedative and antibiotic, images shared electronically, treatment limits, crew skills
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CMS: hospital transfer and discharge planning rules; SCCM: transport of critically ill patients
- *Documents:* [Medicare and Medicaid Programs; Revisions to Requirements for Discharge Planning for Hospitals](https://www.federalregister.gov/documents/2019/09/30/2019-20732/medicare-and-medicaid-programs-revisions-to-requirements-for-discharge-planning-for-hospitals) (2019)
- <sub>`medica-174`, checked by an AI acting as a specialist</sub>

**Which level of watch for a patient just moved from ICU to a ward?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Usual ward checks / Extra checks plus a visit from the critical care outreach team / Step-down bed / Return to ICU
- *It depends on:* hours since breathing tube removed, breathing rate and oxygen need, secretions and cough, delirium, days of organ support, nurse staffing on the ward
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* SCCM: ICU admission, discharge and triage
- <sub>`medica-175`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Nursing facility handover</b> (5)</summary>

**Which list to follow when a facility's drug orders differ from the hospital's on arrival?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Call the hospital before giving the drugs in doubt / Give agreed essential drugs and clarify the rest / Follow the new hospital list
- *It depends on:* drugs that differ, insulin, anticoagulant, opioid or seizure drug involved, last dose times, reason for change recorded, hospital prescriber reachable tonight
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CMS: nursing facility pharmacy services rules; Joint Commission: medication reconciliation
- *Documents:* [42 CFR 483.45 Pharmacy services](https://www.law.cornell.edu/cfr/text/42/483.45)
- <sub>`medica-176`, checked by an AI acting as a specialist</sub>

**Keep a patient in hospital while the insurer decides on nursing facility cover?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Stay and file an urgent appeal / Go home with more services / Use another covered facility
- *It depends on:* therapy and nursing needs, days waiting so far, harm from a longer stay, caregiver at home, other covered facility, appeal deadline
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CMS: Medicare Advantage prior authorization and appeals
- <sub>`medica-177`, checked by an AI acting as a specialist</sub>

**Send a short opioid prescription with a patient going to a nursing facility tonight?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Short signed supply with stop date and bowel plan / Non-opioid plan only / Delay transfer until the supply is confirmed
- *It depends on:* opioid use in the last day, pain on moving, drowsiness and other sedatives, kidney function, signed prescription ready, facility pharmacy delivery time
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: opioid prescribing for pain
- *Documents:* [CDC Clinical Practice Guideline for Prescribing Opioids for Pain - United States, 2022](https://doi.org/10.15585/mmwr.rr7103a1) (2022)
- <sub>`medica-178`, checked by an AI acting as a specialist</sub>

**Send an as-needed sedative or antipsychotic order to the nursing facility?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Cancel before transfer / Send with a reason and short stop date / Change to a scheduled dose with early review
- *It depends on:* doses used in the last two days, diagnosis recorded, delirium cleared or not, falls, hospice care, who will review it
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CMS: nursing facility pharmacy services rules; AGS: Beers Criteria
- *Documents:* [42 CFR 483.45 Pharmacy services](https://www.law.cornell.edu/cfr/text/42/483.45); [American Geriatrics Society 2023 updated AGS Beers Criteria® for potentially inappropriate…](https://doi.org/10.1111/jgs.18372) (2023)
- <sub>`medica-179`, checked by an AI acting as a specialist</sub>

**Stop an antibiotic before nursing facility transfer, or send it with a stop date?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop now because the course is complete / Continue with a written stop date / Switch to tablets with a stop date
- *It depends on:* infection confirmed or not, days already given, source drained, culture results still due, able to swallow, kidney function
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: antibiotic stewardship in nursing homes; CDC: hospital antibiotic stewardship
- <sub>`medica-180`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Off-label or AI-suggested order</b> (4)</summary>

**Follow an AI-suggested drug order that conflicts with the label or local protocol?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Follow the label or protocol / Accept after checking the source / Ask a pharmacist or specialist first
- *It depends on:* source shown and checkable, patient facts the tool did not have, size of the conflict, possible harm, tool's intended use, time available
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* FDA: clinical decision support software
- <sub>`medica-181`, checked by an AI acting as a specialist</sub>

**Prescribe a drug off label when approved choices have failed or do not exist?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Off-label use with recorded reason and consent / Remaining approved option / Refer to a trial or expanded access / No drug and watch
- *It depends on:* quality of evidence, guideline or compendium support, disease severity, approved options tried, child or pregnancy, insurer coverage
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: unapproved use of approved drugs; AAP: off-label use of drugs in children
- *Documents:* [Off-label use of drugs in children](https://doi.org/10.1542/peds.2013-4060) (2014)
- <sub>`medica-182`, checked by an AI acting as a specialist</sub>

**Dispense or refuse when the prescriber insists on an order the pharmacist thinks unsafe?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Refuse and escalate to a senior reviewer / Dispense with agreed monitoring and record / Agree a safer dose or drug
- *It depends on:* likely harm, evidence the prescriber offers, urgency, patient informed or not, senior reviewer available, state pharmacy law
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ISMP: resolving conflict over unsafe orders; ASHP: preventing medication errors in hospitals
- *Documents:* [ASHP Guidelines on Preventing Medication Errors in Hospitals](https://doi.org/10.2146/ajhp170811) (2018)
- <sub>`medica-183`, checked by an AI acting as a specialist</sub>

**Which dose to use when two trusted dosing references disagree?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Label dose / Specialty reference dose with the reason recorded / Lower starting dose and adjust by effect or level / Drug information center advice first
- *It depends on:* size of the gap, patient group each reference covers, label date, reason for treatment, safety margin, harm of underdosing
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: dosage sections of drug labels
- <sub>`medica-184`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Older adult medicines</b> (4)</summary>

**Which medicines to stop when care turns to comfort near the end of life?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stop preventive drugs such as statins and keep symptom drugs / Taper drugs with withdrawal risk / Keep a drug the patient values after a shared talk
- *It depends on:* expected weeks or months of life, patient and family goals, drug purpose as prevention or symptom relief, swallowing, withdrawal or rebound risk, pill burden
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* NCP: quality palliative care
- <sub>`medica-185`, checked by an AI acting as a specialist</sub>

**Start a new drug at a low dose or the usual adult dose in a frail older adult?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Low dose and raise slowly / Usual adult dose adjusted for kidneys / Usual first dose then lower doses / Non-drug treatment
- *It depends on:* urgency of effect, infection or clot where underdosing harms, kidney function, body weight, sedating or blood pressure effect, interacting drugs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: geriatric use sections of drug labels
- <sub>`medica-186`, checked by an AI acting as a specialist</sub>

**Keep a drug on the avoid list for older adults when it seems to be working?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Keep with a recorded reason and review date / Lower the dose / Taper and stop / Swap for a safer treatment
- *It depends on:* benefit seen, side effects or falls, length of use and withdrawal risk, safer alternative tried, patient's priorities, other sedating or anticholinergic drugs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGS: Beers Criteria; AGS: alternatives to Beers Criteria medications
- *Documents:* [American Geriatrics Society 2023 updated AGS Beers Criteria® for potentially inappropriate…](https://doi.org/10.1111/jgs.18372) (2023); [Alternative Treatments to Selected Medications in the 2023 American Geriatrics Society Beers…](https://doi.org/10.1111/jgs.19500) (2025)
- <sub>`medica-187`, checked by an AI acting as a specialist</sub>

**Which change first when an older adult misses doses of a complicated drug schedule?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stop drugs no longer needed / Once-daily or combined tablets / Pill packs with reminders / Caregiver or nurse gives doses
- *It depends on:* cost, memory and eyesight, number of dosing times, side effects or doubts, caregiver help, drugs that could stop
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CMS: medication therapy management
- <sub>`medica-188`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Opioid safety</b> (12)</summary>

**Use continuous breathing monitoring for an inpatient starting strong opioids?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Scheduled nurse checks / Continuous oxygen monitor / Oxygen plus exhaled carbon dioxide monitor
- *It depends on:* age, sex, opioid-naive or not, sleep apnea, heart failure, other sedatives
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* American Society for Pain Management Nursing: opioid-induced sedation and respiratory depression
- *Documents:* [American Society for Pain Management Nursing Guidelines on Monitoring for Opioid-Induced…](https://doi.org/10.1016/j.pmn.2019.06.007) (2020)
- *Also faced in:* [Anesthesia and pain](anesthesia-and-pain.md)
- <sub>`medica-045`, checked by an AI acting as a specialist</sub>

**Which bowel plan when starting regular opioids in hospital?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stimulant laxative from the first dose / Osmotic laxative or both / As-needed laxative only / No laxative until bowel obstruction is ruled out
- *It depends on:* last bowel movement, usual laxative use, bowel obstruction or recent bowel surgery, kidney function, able to drink, expected days of opioid
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGA: opioid-induced constipation
- <sub>`medica-189`, checked by an AI acting as a specialist</sub>

**What to do first when a staff member may be diverting opioids?**

- *When:* Triage · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Remove the person from patient care and secure records now / Audit records quietly for a short time first / Test exposed patients and notify authorities as well
- *It depends on:* patient harm or impairment on shift, dispensing and waste records, missing amount, tampered vials and infection risk, witness account, state reporting rules
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASHP: preventing diversion of controlled substances
- <sub>`medica-190`, checked by an AI acting as a specialist</sub>

**Which ward setting for an inpatient needing opioids who has untreated sleep apnea?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Ordinary ward with continuous monitoring / Step-down bed / Ordinary ward on a non-opioid plan with CPAP
- *It depends on:* sleep apnea severity, brings own CPAP or not, opioid dose and other sedatives, oxygen need and carbon dioxide, obesity or heart failure, surgery type
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* American Society for Pain Management Nursing: opioid-induced sedation; SHM: opioids for acute pain in hospital
- *Documents:* [American Society for Pain Management Nursing Guidelines on Monitoring for Opioid-Induced…](https://doi.org/10.1016/j.pmn.2019.06.007) (2020); [Improving the Safety of Opioid Use for Acute Noncancer Pain in Hospitalized Adults: A…](https://doi.org/10.12788/jhm.2980) (2018)
- <sub>`medica-191`, checked by an AI acting as a specialist</sub>

**Allow a fentanyl patch or long-acting opioid, or first prove opioid tolerance?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Short-acting opioid only / Long-acting after tolerance is verified / Non-opioid plan
- *It depends on:* daily opioid dose in the past week, acute or chronic pain, prescription monitoring record, kidney and liver function, sleep apnea, fever
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: fentanyl transdermal label; ISMP: targeted medication safety best practices
- *Documents:* [Targeted Medication Safety Best Practices for Hospitals](https://home.ecri.org/blogs/ismp-resources/targeted-medication-safety-best-practices-for-hospitals) (2026)
- <sub>`medica-046`, checked by an AI acting as a specialist</sub>

**Start a patient-controlled opioid pump, or nurse-given doses, for severe acute pain?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Patient-controlled pump without a background rate / Scheduled and as-needed tablets / Nurse-given vein doses / Nerve block with non-opioids
- *It depends on:* understands and can press the button, no past opioid use, age and kidney function, sleep apnea, can take tablets, expected days of pain
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SHM: opioids for acute pain in hospital
- *Documents:* [Improving the Safety of Opioid Use for Acute Noncancer Pain in Hospitalized Adults: A…](https://doi.org/10.12788/jhm.2980) (2018)
- <sub>`medica-192`, checked by an AI acting as a specialist</sub>

**Give methadone tonight when the clinic dose cannot be confirmed?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Small dose tonight and confirm in the morning / Short-acting opioid for withdrawal or pain / Offer buprenorphine
- *It depends on:* last dose taken, withdrawal signs, sedation, QT interval, other sedatives, clinic opening time
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASAM: treatment of opioid use disorder
- *Documents:* [The ASAM National Practice Guideline for the Treatment of Opioid Use Disorder: 2020 Focused…](https://doi.org/10.1097/adm.0000000000000633) (2020)
- <sub>`medica-047`, checked by an AI acting as a specialist</sub>

**How large a safety cut when changing from one opioid to another?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Moderate cut from the equal dose / Larger cut for frail patients or high doses / Little or no cut when pain is severe / Specialist-led change for methadone
- *It depends on:* current daily dose and length of use, pain control or side effects as the reason, kidney and liver function, age, methadone or fentanyl involved, conversion table used
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: opioid labels
- <sub>`medica-193`, checked by an AI acting as a specialist</sub>

**Give naloxone to a drowsy inpatient on opioids?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Naloxone now with airway support / Hold opioid, stimulate and watch one to one / Support breathing and seek another cause
- *It depends on:* breathing rate and depth, how easily roused, oxygen and carbon dioxide, other sedatives, last dose and kidney function, long-term opioid use
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* American Society for Pain Management Nursing: opioid-induced sedation and respiratory depression
- *Documents:* [American Society for Pain Management Nursing Guidelines on Monitoring for Opioid-Induced…](https://doi.org/10.1016/j.pmn.2019.06.007) (2020)
- <sub>`medica-048`, checked by an AI acting as a specialist</sub>

**Stop a patient-controlled opioid pump when a relative has been pressing the button?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Teach and continue when the patient is alert / Change to nurse-given doses / Allow one trained agent under a formal program
- *It depends on:* sedation and breathing now, who pressed and how often, patient confused or in pain, child or disabled patient, trained agent program, other opioid routes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* American Society for Pain Management Nursing: agent-controlled analgesia
- <sub>`medica-194`, checked by an AI acting as a specialist</sub>

**Switch from morphine to another opioid when kidney function falls?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Lower dose with longer gaps / Switch to hydromorphone or fentanyl / Non-opioid or nerve block and taper
- *It depends on:* eGFR trend, drowsiness or jerking, current dose, pain control, dialysis, liver function
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: morphine label; CDC: opioid prescribing for pain
- <sub>`medica-049`, checked by an AI acting as a specialist</sub>

**Send naloxone home with an opioid prescribed at hospital discharge?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Prescribe and teach the household / Offer it and let the patient decide / Shorten the supply and give storage advice only
- *It depends on:* daily opioid dose, benzodiazepine or gabapentinoid use, sleep apnea or lung disease, past overdose or addiction, children at home, someone able to give it
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: opioid prescribing for pain; FDA: naloxone labeling for opioid pain medicines
- *Documents:* [CDC Clinical Practice Guideline for Prescribing Opioids for Pain - United States, 2022](https://doi.org/10.15585/mmwr.rr7103a1) (2022)
- <sub>`medica-195`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Order checking in the pharmacy</b> (5)</summary>

**Does this order qualify for automatic exchange to the hospital's stocked drug?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Exchange under the protocol / Call the prescriber first / Obtain the home drug
- *It depends on:* drug and dose, approved exchange list, past failure or allergy, other interactions, length of stay, patient stable on the home drug
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASHP: formulary management and therapeutic interchange
- <sub>`medica-267`, draft</sub>

**Does this patient meet the safety program rules before a restricted drug is dispensed?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Dispense now / Complete the missing step today / Hold and plan a safe bridge with the prescriber
- *It depends on:* patient enrollment, prescriber certification, required blood or pregnancy test, test date, days of supply, inpatient or outpatient
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* FDA: Risk Evaluation and Mitigation Strategies
- <sub>`medica-268`, draft</sub>

**Change this non-antibiotic drug from vein to mouth today?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Change to tablets or liquid / Keep by vein and review tomorrow / Stop the drug
- *It depends on:* eating and swallowing, gut absorption, drug available by mouth, vomiting, urgency of effect, line still needed
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASHP: intravenous to oral conversion
- <sub>`medica-273`, draft</sub>

**Stop one of two drugs from the same class found on the active list?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop the duplicate / Keep both for a dated overlap / Call the prescriber before the next dose
- *It depends on:* intended overlap or not, route of each, last doses given, home or hospital order, reason for each drug, planned switch date
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ISMP: targeted best practices; ASHP: preventing medication errors
- <sub>`medica-269`, draft</sub>

**Renew an order at its automatic stop date, or let it end?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Let it end / Renew with a new end date / Give one dose and ask the team today
- *It depends on:* reason for the drug, days given, planned course length, recent results, withdrawal risk, prescriber reachable
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASHP: preventing medication errors; Local policy
- <sub>`medica-272`, draft</sub>

</details>

<details>
<summary><b>Orders not yet checked</b> (1)</summary>

**Act on a spoken or phone order, or ask the prescriber to enter it?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Write down and read back and then give / Wait for the entered order / Refuse and seek an in-person order
- *It depends on:* emergency or not, prescriber's hands free, drug risk, similar-sounding names, computer access, allergy known
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* Joint Commission: verbal orders; ISMP: safe communication of drug information
- <sub>`medica-266`, draft</sub>

</details>

<details>
<summary><b>Patient or family worry</b> (4)</summary>

**Call the rapid response team when the family says a patient is not right but scores are normal?**

- *When:* Triage · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Call the team now / Senior bedside review within minutes / Repeat vital signs and set an early recheck
- *It depends on:* what has changed, usual behavior, breathing rate counted by hand, skin color and temperature, recent surgery or new drug, treatment limits
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCCM: recognizing deterioration outside the ICU
- *Documents:* [Society of Critical Care Medicine Guidelines on Recognizing and Responding to Clinical…](https://doi.org/10.1097/ccm.0000000000006072) (2024)
- <sub>`medica-196`, checked by an AI acting as a specialist</sub>

**Let a relative interpret tonight, or wait for a trained interpreter?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Phone or video interpreter now / Relative for emergency facts only until an interpreter joins / Wait for an in-person interpreter
- *It depends on:* life-threatening urgency, consent or bad news to discuss, phone or video interpreter available, deaf patient using sign language, relative is a child, possible abuse
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* HHS: language access under Section 1557
- <sub>`medica-197`, checked by an AI acting as a specialist</sub>

**Discharge today when the patient cannot repeat back the medicine plan?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Teach again with plain words and pictures, then recheck / Teach the caregiver and book a home nurse / Delay discharge
- *It depends on:* high-risk drug such as insulin or anticoagulant, hearing, vision and reading level, language, new confusion, caregiver able to help, nurse call or visit booked
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHRQ: health literacy universal precautions; AHRQ: Re-Engineered Discharge
- <sub>`medica-198`, checked by an AI acting as a specialist</sub>

**Hold the discharge when the patient or family says it is too soon?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Fix the problem and agree a date / Hold while an appeal is reviewed / Go ahead with early follow-up
- *It depends on:* reason for the worry, unmet care need, vital signs and walking, insurance type and appeal rights, caregiver able and willing, harm of staying
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* CMS: hospital discharge appeal rights
- <sub>`medica-199`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Pregnancy and breastfeeding</b> (8)</summary>

**Change a man's long-term drug before he and his partner try for a baby?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue the drug / Switch before trying / Stop for a set time first / Bank sperm before treatment
- *It depends on:* which drug, effect on sperm or on the fetus, disease control, time until trying, past fertility tests, safer alternative
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR (rheumatology): reproductive health in rheumatic disease; FDA: drug labels on male reproductive risk
- *Documents:* [2020 American College of Rheumatology Guideline for the Management of Reproductive Health in…](https://doi.org/10.1002/art.41191) (2020)
- <sub>`medica-200`, checked by an AI acting as a specialist</sub>

**Change a harmful long-term drug on the day a pregnancy test is positive?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stop and switch today / Continue until urgent specialist advice / Stop without replacement
- *It depends on:* drug and dose, weeks of pregnancy, danger of stopping suddenly, safer alternative, past response, patient wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: pregnancy and lactation labeling
- <sub>`medica-050`, checked by an AI acting as a specialist</sub>

**Keep breastfeeding while taking a newly prescribed drug?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue breastfeeding / Switch to a safer drug / Pump and discard for a set time
- *It depends on:* amount reaching milk, infant age and prematurity, infant illness, length of treatment, safer alternative, milk supply
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NIH: LactMed; AAP: breastfeeding and medicines
- *Documents:* [The transfer of drugs and therapeutics into human breast milk: an update on selected topics](https://doi.org/10.1542/peds.2013-1985) (2013)
- <sub>`medica-051`, checked by an AI acting as a specialist</sub>

**Start isotretinoin, mycophenolate or valproate in a patient who could become pregnant?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Safer alternative / Start with the safety program, contraception and tests / Delay until contraception is reliable
- *It depends on:* pregnancy plans, contraception now, pregnancy test result, disease severity, safer drug tried, able to follow program rules
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: isotretinoin and mycophenolate safety programs; FDA: valproate label
- *Documents:* [Questions and Answers: iPLEDGE REMS](https://www.fda.gov/drugs/postmarket-drug-safety-information-patients-and-providers/questions-and-answers-ipledge-rems) (2026); [iPLEDGE Risk Evaluation and Mitigation Strategy (REMS)](https://www.fda.gov/drugs/postmarket-drug-safety-information-patients-and-providers/ipledge-risk-evaluation-and-mitigation-strategy-rems) (2026)
- <sub>`medica-202`, checked by an AI acting as a specialist</sub>

**Treat fever or pain in pregnancy with acetaminophen, another drug or no drug?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Acetaminophen for the shortest time needed / Non-drug relief for mild pain / Short anti-inflammatory course before 20 weeks on specialist advice / Same-day assessment
- *It depends on:* height and cause of fever, weeks of pregnancy, days of use, liver disease, relief from other measures, worry about the label change
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: acetaminophen in pregnancy; FDA: acetaminophen in pregnancy
- *Documents:* [FDA Responds to Evidence of Possible Association Between Autism and Acetaminophen Use During…](https://www.fda.gov/news-events/press-announcements/fda-responds-evidence-possible-association-between-autism-and-acetaminophen-use-during-pregnancy) (2025); [New medical guidance affirms Tylenol safety during pregnancy](https://lasvegassun.com//news/2026/jun/06/new-medical-guidance-affirms-tylenol-safety-during/) (2026)
- <sub>`medica-203`, checked by an AI acting as a specialist</sub>

**Which antibiotic for a bladder infection in pregnancy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Beta-lactam such as cephalexin / Nitrofurantoin / Fosfomycin / Intravenous treatment when kidney infection is likely
- *It depends on:* weeks of pregnancy, culture and sensitivity, fever or flank pain, drug allergy, red cell enzyme deficiency, past resistant infection
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: urinary tract infections in pregnancy
- *Documents:* [Urinary Tract Infections in Pregnant Individuals](https://doi.org/10.1097/aog.0000000000005269) (2023)
- <sub>`medica-204`, checked by an AI acting as a specialist</sub>

**Which drug next for nausea and vomiting of pregnancy when diet changes fail?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Doxylamine with vitamin B6 / Metoclopramide or promethazine / Ondansetron / Intravenous fluids with thiamine and an antiemetic
- *It depends on:* weeks of pregnancy, weight loss and urine ketones, able to keep fluids down, drugs already tried, QT interval and salts, drowsiness at work or driving
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: nausea and vomiting of pregnancy
- *Documents:* [ACOG Practice Bulletin No. 189: Nausea And Vomiting Of Pregnancy](https://doi.org/10.1097/aog.0000000000002456) (2018)
- <sub>`medica-205`, checked by an AI acting as a specialist</sub>

**Stop a magnesium infusion and give calcium when a pregnant patient becomes drowsy?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop infusion, give calcium and support breathing / Stop infusion and check the level / Lower the rate when reflexes and breathing are normal
- *It depends on:* reflexes, breathing rate, urine output, creatinine, magnesium level, infusion rate and pump check
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: gestational hypertension and preeclampsia
- *Documents:* [Gestational Hypertension and Preeclampsia: ACOG Practice Bulletin, Number 222](https://doi.org/10.1097/aog.0000000000003891) (2020)
- <sub>`medica-065`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>QT-prolonging drug combinations</b> (3)</summary>

**Is a dangerous rhythm likely enough to need a heart-monitored bed before a QT drug starts?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Choose a drug without QT effect / Start in a heart-monitored bed / Start on the ward with repeat ECGs / Correct salts first
- *It depends on:* baseline QT interval, sex and age, potassium and magnesium, heart failure or heart attack, other QT drugs, sepsis
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AHA: drug-induced arrhythmias
- *Documents:* [Development and validation of a risk score to predict QT interval prolongation in hospitalized…](https://doi.org/10.1161/CIRCOUTCOMES.113.000152) (2013); [Drug-Induced Arrhythmias: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/cir.0000000000000905) (2020)
- <sub>`medica-249`, draft</sub>

**Which antibiotic for an inpatient who already takes a drug that lengthens the QT interval?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Antibiotic without QT effect / QT-lengthening antibiotic with ECG checks and corrected salts / Pause the current drug for the course
- *It depends on:* baseline QT, infection and likely germ, potassium and magnesium, heart failure or slow pulse, reason for the current drug, antibiotic allergy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA: drug-induced arrhythmias
- *Documents:* [Drug-Induced Arrhythmias: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/cir.0000000000000905) (2020)
- <sub>`medica-206`, checked by an AI acting as a specialist</sub>

**Repeat the ECG today when a QT drug dose rises or potassium falls?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* ECG today plus correct salts / Correct salts, then ECG at peak drug level / Continue without an ECG when risk is low
- *It depends on:* last QT value and date, size of the dose change, potassium and magnesium, vomiting or diarrhea, female sex and age, fainting
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AHA: drug-induced arrhythmias
- *Documents:* [Drug-Induced Arrhythmias: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/cir.0000000000000905) (2020)
- <sub>`medica-207`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Readmission risk</b> (10)</summary>

**Act tonight on a home monitor alert for low oxygen or a fast pulse after discharge?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Send to the emergency department / Phone now and repeat the reading / Same-day home or clinic visit / Follow the agreed comfort plan
- *It depends on:* repeat reading and sensor fit, breathlessness or chest pain, usual saturation, diagnosis at discharge, someone at home, treatment goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`medica-208`, checked by an AI acting as a specialist</sub>

**Book the follow-up scan now for a chance finding, or hand it to the family doctor?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Tell the patient and book it before discharge / Written handover that a named clinic accepts / Agree with the patient not to follow it
- *It depends on:* finding and cancer risk, due date, patient told, named clinic accepting it, prior scans to compare, life expectancy and wishes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: incidental findings
- <sub>`medica-209`, checked by an AI acting as a specialist</sub>

**Give a high-risk patient intensive follow-up in the first week home?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Usual appointment / Call within days plus early clinic visit / Transitional care team with home visits
- *It depends on:* admissions in past year, length of stay, number of illnesses, hemoglobin and sodium at discharge, high-risk drugs, home support
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* CMS: transitional care management; AHRQ: Re-Engineered Discharge
- <sub>`medica-052`, checked by an AI acting as a specialist</sub>

**Which first contact for a patient going home after heart failure treatment?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Early clinic visit / Nurse or pharmacist home visit / Video visit with home blood tests / Phone call then clinic
- *It depends on:* weight and swelling at discharge, kidney tests due after drug changes, past admissions, able to travel, home scale and phone, memory and support
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA/ACC/HFSA: heart failure; CMS: transitional care management
- *Documents:* [2024 ACC Expert Consensus Decision Pathway on Clinical Assessment, Management, and Trajectory…](https://doi.org/10.1016/j.jacc.2024.06.002) (2024)
- <sub>`medica-210`, checked by an AI acting as a specialist</sub>

**Which plan after a patient's third unplanned admission in a year?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Palliative care talk about goals / Social and community care plan / Both together with a named coordinator / Specialist review of treatment
- *It depends on:* main reason for each return, illness stage and expected course, patient goals, housing, food and substance use, caregiver strain, missed medicines
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCP: quality palliative care; CMS: discharge planning
- <sub>`medica-211`, checked by an AI acting as a specialist</sub>

**Which response when a patient reports new symptoms on the follow-up phone call?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Emergency department now / Clinic or home visit today or tomorrow / Change the drug by phone and call back / Advice only
- *It depends on:* chest pain, breathlessness, bleeding or confusion, days since discharge, high-risk drug changed, fever or wound change, able to travel, someone at home
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CMS: transitional care management; AHRQ: Re-Engineered Discharge
- <sub>`medica-212`, checked by an AI acting as a specialist</sub>

**Who acts on test results still pending at discharge?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Hospital team keeps the task / Named clinic accepts it / Delay discharge for the result
- *It depends on:* what the result could change, expected date, harm of a missed result, clinic access, patient reachable, drug started on a guess
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHRQ: Re-Engineered Discharge
- <sub>`medica-053`, checked by an AI acting as a specialist</sub>

**Which discharged patients get the two-day phone call first?**

- *When:* Hand over and follow up · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Call today / Call tomorrow / Send an automated check and call if it flags
- *It depends on:* readmission risk score, new blood thinner or insulin, living alone, drugs not collected, follow-up not booked, symptoms at discharge
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AHRQ: RED toolkit; CMS: transitional care management
- <sub>`medica-292`, draft</sub>

**Which step when a discharge drug was never picked up from the pharmacy?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Call the patient today / Fix cover or change the drug with the prescriber / Arrange home delivery
- *It depends on:* drug and harm from missing it, days since discharge, cost or cover problem, transport, old supply at home, phone contact
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASHP: pharmacy services in care transitions; AHRQ: care transitions
- <sub>`medica-293`, draft</sub>

**Who corrects a drug list error found after the patient has gone home?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Discharging team calls the patient now / Pharmacist cancels and replaces the prescription / Family doctor told and corrects at the next visit
- *It depends on:* drug and possible harm, doses already taken, prescriber on duty, pharmacy filled it or not, home nurse or facility involved, patient reachable
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* Joint Commission: medication reconciliation; ASHP: pharmacy services in care transitions
- <sub>`medica-294`, draft</sub>

</details>

<details>
<summary><b>Severe drug reaction</b> (5)</summary>

**Order an HLA gene test before starting carbamazepine or allopurinol?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Test and wait / Use a different drug / Start without testing when risk is low
- *It depends on:* which drug, family ancestry linked to the risk gene, past drug rash, kidney function, months already tolerated, urgency of treatment
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: carbamazepine label; ACR (rheumatology): gout management
- *Documents:* [2020 American College of Rheumatology Guideline for the Management of Gout](https://doi.org/10.1002/art.41247) (2020)
- *Also faced in:* [Dermatology](dermatology.md)
- <sub>`medica-054`, checked by an AI acting as a specialist</sub>

**Act on a new drug rash as a dangerous reaction needing urgent transfer?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Stop suspects and transfer to burn or specialist unit / Stop suspects and get same-day dermatology / Treat symptoms for a mild rash and recheck
- *It depends on:* blisters or skin pain, mouth or eye sores, fever, facial swelling, eosinophils and liver tests, weeks since drug started
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Society of Dermatology Hospitalists: Stevens-Johnson syndrome and toxic epidermal necrolysis
- *Documents:* [Society of Dermatology Hospitalists supportive care guidelines for the management of…](https://doi.org/10.1016/j.jaad.2020.02.066) (2020)
- <sub>`medica-055`, checked by an AI acting as a specialist</sub>

**Which antiseizure drug is safe after a severe rash from one of them?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Unrelated drug such as levetiracetam / Benzodiazepine bridge until the reaction settles / Related drug only after specialist review
- *It depends on:* drug that caused it, blistering or organ damage, seizure type and urgency, liver function still abnormal, risk gene result, pregnancy possible
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: carbamazepine and phenytoin labels
- <sub>`medica-213`, checked by an AI acting as a specialist</sub>

**Which drugs to stop first when several could have caused a rash with fever and organ damage?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stop every drug that is not essential / Stop the likeliest one or two / Stop suspects and bridge with unrelated drugs
- *It depends on:* start date of each drug, known high-risk drugs, eosinophils and liver and kidney tests, seizure or infection control at stake, past reactions, safe substitutes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAAAI/ACAAI: drug allergy
- *Documents:* [Drug allergy: A 2022 practice parameter update](https://doi.org/10.1016/j.jaci.2022.08.028) (2022); [Management of Adult Patients With Drug Reaction With Eosinophilia and Systemic Symptoms: A…](https://doi.org/10.1001/jamadermatol.2023.4450) (2024)
- <sub>`medica-214`, checked by an AI acting as a specialist</sub>

**Admit and give growth factor when a new drug drops the neutrophils to near zero?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stop suspects and repeat counts daily with a fever plan / Stop suspects and admit for growth factor / Stop suspects, admit and start antibiotics at once for fever
- *It depends on:* neutrophil count and trend, fever or mouth sores, likely drug and start date, age and other illness, other low blood counts, home support
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: drug labels on agranulocytosis
- *Also faced in:* [Hematology and transfusion](hematology-and-transfusion.md)
- <sub>`medica-215`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Sleep and sedation in hospital</b> (3)</summary>

**Add gabapentin or a muscle relaxant for an inpatient already taking an opioid?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Leave it out and use another non-opioid / Start low with closer breathing checks / Start it and lower the opioid
- *It depends on:* type of pain, kidney function, age, sleep apnea or lung disease, opioid dose and sedation score, monitoring available
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: gabapentinoid breathing warning; AGS: Beers Criteria
- *Documents:* [American Geriatrics Society 2023 updated AGS Beers Criteria® for potentially inappropriate…](https://doi.org/10.1111/jgs.18372) (2023)
- <sub>`medica-216`, checked by an AI acting as a specialist</sub>

**Give a sleeping medicine tonight to a hospital patient who cannot sleep?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Fix noise, timing and pain, with no drug / Melatonin / Short low-dose sleeping tablet
- *It depends on:* age and fall risk, delirium or dementia, pain, noise or night checks, steroid or diuretic timing, sleep apnea, home sleeping tablet
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Choosing Wisely Canada: hospital medicine; AGS: Beers Criteria
- *Documents:* [Hospital Medicine](https://choosingwiselycanada.org/recommendation/hospital-medicine/) (2024); [American Geriatrics Society 2023 updated AGS Beers Criteria® for potentially inappropriate…](https://doi.org/10.1111/jgs.18372) (2023)
- <sub>`medica-217`, checked by an AI acting as a specialist</sub>

**Continue a home benzodiazepine or sleeping tablet during the hospital stay?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue at the home dose / Continue at a lower dose and watch for withdrawal / Hold while drowsy, then restart
- *It depends on:* drug, dose and years of use, alcohol or opioid use, seizure history, drowsiness or delirium now, breathing problems, refill record
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASAM: benzodiazepine tapering; AGS: Beers Criteria
- *Documents:* [Joint Clinical Practice Guideline on Benzodiazepine Tapering: Considerations When Risks…](https://doi.org/10.1007/s11606-025-09499-2) (2025); [American Geriatrics Society 2023 updated AGS Beers Criteria® for potentially inappropriate…](https://doi.org/10.1111/jgs.18372) (2023)
- <sub>`medica-218`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Steroid course safety</b> (4)</summary>

**Add stomach protection when starting a steroid in hospital?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Steroid alone / Add an acid blocker with a stop date / Stop the anti-inflammatory instead
- *It depends on:* anti-inflammatory, aspirin or anticoagulant use, past ulcer or bleed, age, steroid dose and length, critical illness, past C. difficile infection
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: prednisone label
- <sub>`medica-219`, checked by an AI acting as a specialist</sub>

**Change an inhaled or injected steroid when ritonavir, cobicistat or an azole is added?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Switch to a steroid less affected / Choose a different new drug / Keep both for a short course and watch for steroid excess
- *It depends on:* which steroid and route, length of the new drug course, round face or low cortisol, asthma or joint control, other options for either drug, liver function
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: cobicistat and fluticasone labels; NIH: HIV drug interactions
- <sub>`medica-220`, checked by an AI acting as a specialist</sub>

**Give extra steroid in acute illness to a patient who finished a long steroid course in recent months?**

- *When:* Choose treatment · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Give stress-dose steroid now / Take a cortisol sample, then give it / Watch closely and test in the morning when stable
- *It depends on:* blood pressure response to fluid, total steroid exposure and date it ended, sodium and glucose, vomiting, severity of the illness, morning cortisol if known
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Endocrine Society: glucocorticoid-induced adrenal insufficiency
- *Documents:* [European Society of Endocrinology and Endocrine Society Joint Clinical Guideline: Diagnosis…](https://doi.org/10.1210/clinem/dgae250) (2024)
- <sub>`medica-221`, checked by an AI acting as a specialist</sub>

**Stop at once or taper after a steroid course of a few weeks?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop without a taper / Short taper / Taper with a morning cortisol test before the last step
- *It depends on:* days of use and daily dose, repeated courses this year, disease likely to flare, tiredness or low pressure, inhaled or injected steroid as well, planned surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Endocrine Society: glucocorticoid-induced adrenal insufficiency
- *Documents:* [European Society of Endocrinology and Endocrine Society Joint Clinical Guideline: Diagnosis…](https://doi.org/10.1210/clinem/dgae250) (2024)
- <sub>`medica-222`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Stored gene result at prescribing</b> (4)</summary>

**Avoid codeine or tramadol when a stored gene result shows abnormal activation?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Non-opioid plan / Opioid that needs no activation, such as morphine / Usual drug and dose when activation is normal or intermediate
- *It depends on:* poor or ultrarapid activator, enzyme-blocking antidepressant in use, age under 18, breastfeeding, pain severity, kidney function
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* CPIC: CYP2D6 and opioids; FDA: codeine and tramadol labels
- *Documents:* [Clinical Pharmacogenetics Implementation Consortium Guideline for CYP2D6, OPRM1, and COMT…](https://doi.org/10.1002/cpt.2149) (2021)
- *Also faced in:* [Genetics and rare disease](genetics-and-rare-disease.md)
- <sub>`medica-223`, checked by an AI acting as a specialist</sub>

**Give rasburicase or dapsone before the red cell enzyme deficiency (G6PD) result is known?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Test first and wait / Use a safer alternative now / Give now with close hemolysis checks when history is low risk
- *It depends on:* sex and ancestry and family history, past hemolysis or newborn screen result, recent transfusion or hemolysis that could mislead the test, hours treatment can wait, safer alternative
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* CPIC: G6PD deficiency and medicines; FDA: rasburicase and dapsone labels
- *Documents:* [Expanded Clinical Pharmacogenetics Implementation Consortium Guideline for Medication Use in…](https://doi.org/10.1002/cpt.2735) (2023)
- <sub>`medica-224`, checked by an AI acting as a specialist</sub>

**Replace clopidogrel when a stored gene result shows poor activation?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Prasugrel or ticagrelor / Keep clopidogrel when bleeding risk outweighs benefit / Another antiplatelet plan agreed with cardiology or neurology
- *It depends on:* heart stent or stroke as the reason, intermediate or poor activator, bleeding risk, past stroke, age and body weight, other blood thinner
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* CPIC: CYP2C19 and clopidogrel; FDA: clopidogrel label
- *Documents:* [Clinical Pharmacogenetics Implementation Consortium Guideline for CYP2C19 Genotype and…](https://doi.org/10.1002/cpt.2526) (2022)
- <sub>`medica-225`, checked by an AI acting as a specialist</sub>

**Start azathioprine or mercaptopurine at a cut dose when a gene result shows slow breakdown?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Cut starting dose with frequent blood counts / Usual dose with frequent blood counts / Different immune drug
- *It depends on:* which breakdown gene is slow, one or both genes affected, cancer or immune disease, planned starting dose, baseline blood counts, allopurinol use
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* CPIC: TPMT, NUDT15 and thiopurines; FDA: azathioprine label
- *Documents:* [Clinical Pharmacogenetics Implementation Consortium (CPIC) Guideline for Thiopurine Dosing…](https://doi.org/10.1002/cpt.70209) (2026)
- <sub>`medica-226`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Study drug in hospital</b> (1)</summary>

**Continue, hold or unblind a study drug when a trial participant is admitted?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Hold and call the study team / Continue after the investigator agrees / Emergency unblinding when treatment depends on it
- *It depends on:* reason for admission, suspected link to the drug, what the two arms are, interacting drugs, harm of stopping, investigator reachable
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* FDA: investigational drug safety reporting; ASHP: investigational drug products
- <sub>`medica-259`, draft</sub>

</details>

<details>
<summary><b>Swallowing tablets and tubes</b> (2)</summary>

**Crush this tablet or open the capsule for a patient who cannot swallow it whole?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Liquid, melting tablet or patch instead / Crush or open after a pharmacist check / Different drug that is safe to crush / Stop a drug no longer needed
- *It depends on:* long-acting or coated form, cancer or hazardous drug, narrow safety margin, liquid or patch sold, swallow test result, feeding tube size and tip
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ISMP: oral dosage forms that should not be crushed; ASPEN: enteral nutrition safe practices
- *Documents:* [ASPEN Safe Practices for Enteral Nutrition Therapy (Formula: see text)](https://doi.org/10.1177/0148607116673053) (2017)
- <sub>`medica-227`, checked by an AI acting as a specialist</sub>

**Pause tube feeds around phenytoin, levothyroxine or a quinolone, or change the drug plan?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Pause feeds around each dose / Keep feeds and adjust the dose by level / Switch to an intravenous form or another drug
- *It depends on:* which drug, continuous or timed feeds, calories lost and low sugar risk, latest drug or thyroid level, tube tip position, insulin in use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASPEN: enteral nutrition safe practices; FDA: levothyroxine label
- *Documents:* [ASPEN Safe Practices for Enteral Nutrition Therapy (Formula: see text)](https://doi.org/10.1177/0148607116673053) (2017)
- <sub>`medica-228`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Transplant drug interactions</b> (3)</summary>

**Which COVID-19 antiviral for a transplant patient taking tacrolimus or cyclosporine?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Remdesivir infusions / Paxlovid with the transplant drug held and a restart plan / Molnupiravir when neither is possible
- *It depends on:* days since symptoms began, oxygen need, tacrolimus levels available quickly, kidney function, other interacting drugs, infusion access
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: Paxlovid label; AST: anti-infective and immunosuppressant interactions
- *Documents:* [Interactions between anti-infective agents and immunosuppressants-Guidelines from the American…](https://doi.org/10.1111/ctr.13510) (2019); [Adaptative Strategy of Immunosuppressive Drugs Dosage Adjustments When Combined With…](https://doi.org/10.3389/ti.2024.12360) (2024)
- <sub>`medica-229`, checked by an AI acting as a specialist</sub>

**Repeat, skip or give another way a transplant drug dose that was vomited or missed?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat the dose / Skip and take the next dose on time / Admit for intravenous or under-the-tongue dosing with levels
- *It depends on:* minutes from dose to vomiting, number of doses missed, organ and months since transplant, vomiting or diarrhea continuing, latest level, fever or rising creatinine
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: tacrolimus label
- <sub>`medica-230`, checked by an AI acting as a specialist</sub>

**Accept a pharmacy change of tacrolimus brand or release type in a transplant patient?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Return it and supply the usual product / Accept a generic of the same type with an early level / Planned change of release type with a new dose
- *It depends on:* same or different release type, months since transplant, past rejection, level swings, cost or supply problem, level check possible
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: tacrolimus label
- <sub>`medica-231`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Vaccines before discharge</b> (1)</summary>

**Give an overdue vaccine before discharge, or leave it to the clinic?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Give before discharge / Book a clinic or pharmacy date / Delay until recovery or the end of immune treatment
- *It depends on:* vaccines due by age and illness, past doses in the registry, present fever or severe illness, immune-suppressing drugs, past vaccine reaction, chance of a clinic visit
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: adult immunization schedule
- <sub>`medica-252`, draft</sub>

</details>

<details>
<summary><b>Ward deterioration</b> (9)</summary>

**Call for urgent help when a nurse is worried but the warning score is low?**

- *When:* Triage · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Call the rapid response team now / Senior bedside review within minutes / Repeat checks and agree a trigger to call
- *It depends on:* what the nurse has noticed, breathing rate trend, new confusion or restlessness, skin color and urine output, beta blocker masking pulse, treatment limits
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCCM: recognizing deterioration outside the ICU
- *Documents:* [Society of Critical Care Medicine Guidelines on Recognizing and Responding to Clinical…](https://doi.org/10.1097/ccm.0000000000006072) (2024)
- <sub>`medica-232`, checked by an AI acting as a specialist</sub>

**Call the rapid response team for a ward patient whose risk score is rising?**

- *When:* Triage · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Call the team now / Senior bedside review within minutes / Agree comfort-focused limits and treat symptoms
- *It depends on:* breathing rate trend, blood pressure and heart rate, oxygen need, alertness, nurse concern, treatment limits
- *AI:* ▲ informs. Today: authorized product, such as eCARTv5 Clinical Deterioration Suite
- *Guidance to check:* SCCM: recognizing deterioration outside the ICU
- *Documents:* [Society of Critical Care Medicine Guidelines on Recognizing and Responding to Clinical…](https://doi.org/10.1097/ccm.0000000000006072) (2024)
- <sub>`medica-056`, checked by an AI acting as a specialist</sub>

**Start sepsis treatment when a continuous monitor flags a patient nobody suspected?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Cultures and antibiotics now / Urgent bedside review and rapid tests first / Treat another cause and recheck
- *It depends on:* temperature, blood pressure, lactate, white cells, possible infection source, recent surgery or immune suppression
- *AI:* ▲ informs. Today: authorized product, such as Bayesian Health Sepsis Flagging Device
- *Guidance to check:* SCCM: Surviving Sepsis Campaign adult guidelines; CDC: hospital sepsis program
- *Documents:* [K250680 Bayesian Health Sepsis Flagging Device](https://www.accessdata.fda.gov/cdrh_docs/pdf25/K250680.pdf) (2026)
- <sub>`medica-057`, checked by an AI acting as a specialist</sub>

**Which step first for a new fast heart rate on the ward?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* ECG and search for bleeding, infection, clot or pain / Rate or rhythm treatment once the ECG is read / Immediate shock when unstable from the rhythm
- *It depends on:* blood pressure and alertness, chest pain, regular or irregular on ECG, bleeding, fever or pain, missed beta blocker, potassium and magnesium
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: adult tachycardia with a pulse
- <sub>`medica-233`, checked by an AI acting as a specialist</sub>

**Which step first for a new rise in oxygen need on the ward?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Bedside exam with chest X-ray and ECG / Blood gas and senior help first when drowsy / CT for lung clot / Treat a clear cause now and image after
- *It depends on:* breathing effort and rate, drowsiness, wheeze, crackles or one-sided chest signs, recent surgery or bed rest, fluid balance, vomiting or choking, sedating drugs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: acute respiratory illness; ACR: suspected pulmonary embolism
- *Documents:* [ACR Appropriateness Criteria® Acute Respiratory Illness in Immunocompetent Patients: 2024…](https://doi.org/10.1016/j.jacr.2025.02.014) (2025)
- <sub>`medica-234`, checked by an AI acting as a specialist</sub>

**Which step first for low urine output on the ward tonight?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Bladder scan and catheter check / Bedside volume exam and blood tests, then fluid if dry / Diuretic when overloaded / Urgent help for shock or high potassium
- *It depends on:* bladder scan, blocked catheter, blood pressure and skin perfusion, fluid balance and swelling, creatinine and potassium, kidney-toxic drugs, bleeding or infection
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NKF: acute kidney injury
- <sub>`medica-235`, checked by an AI acting as a specialist</sub>

**Which ward treatments to try when a worsening patient has chosen not to go to ICU?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Full ward treatment with a review time / Mask breathing support on the ward as a set trial / Comfort-focused care
- *It depends on:* patient's stated goals, reversible cause, breathing distress, response so far, burden of mask or lines, who speaks for the patient
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* SCCM: recognizing deterioration outside the ICU; NCP: quality palliative care
- *Documents:* [Society of Critical Care Medicine Guidelines on Recognizing and Responding to Clinical…](https://doi.org/10.1097/ccm.0000000000006072) (2024)
- <sub>`medica-236`, checked by an AI acting as a specialist</sub>

**Change the call limits for a patient who keeps setting off the warning score?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Keep limits and review each call / Senior sets personal limits with an expiry time / Move to a higher-monitored bed
- *It depends on:* usual vital signs before illness, cause of the abnormal value known, trend today, last senior review, nurse concern, treatment limits
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCCM: recognizing deterioration outside the ICU
- *Documents:* [Society of Critical Care Medicine Guidelines on Recognizing and Responding to Clinical…](https://doi.org/10.1097/ccm.0000000000006072) (2024)
- <sub>`medica-237`, checked by an AI acting as a specialist</sub>

**Let nurses act on a night alert by protocol, or wake the doctor at once?**

- *When:* Monitor · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Call the doctor at once / Start protocol steps and call with results in a set time / Call the rapid response team
- *It depends on:* warning score and trend, which vital sign is abnormal, oxygen, blood tests or fluid allowed by protocol, nurse experience, heart or kidney failure, treatment limits
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCCM: recognizing deterioration outside the ICU
- *Documents:* [Society of Critical Care Medicine Guidelines on Recognizing and Responding to Clinical…](https://doi.org/10.1097/ccm.0000000000006072) (2024)
- <sub>`medica-238`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Wrong drug or dose given</b> (4)</summary>

**Dispense an order that could be either of two look-alike drug names?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Call the prescriber before dispensing / Dispense when reason, dose and history all agree / Give a bridging supply of the known home drug
- *It depends on:* written reason for use, dose and form typical of each drug, diagnoses on record, past fills, high-alert drug, harm of a delayed dose
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ISMP: confused drug names; FDA: medication errors from drug name confusion
- <sub>`medica-239`, checked by an AI acting as a specialist</sub>

**Drain and wash out the spinal fluid after a wrong drug was injected into the spine?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Supportive ICU care with toxicology advice / Urgent drainage and washout with neurosurgery / Washout plus a drug-specific rescue protocol
- *It depends on:* drug and volume injected, minutes since injection, leg weakness or back pain, seizures or falling blood pressure, vinca drug or tranexamic acid involved, neurosurgeon available
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: vincristine label; FDA: tranexamic acid injection label
- <sub>`medica-240`, checked by an AI acting as a specialist</sub>

**Give an antidote now, or watch, after a wrong drug or dose reached the patient?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Close monitoring with poison center advice / Antidote now with supportive care / Supportive care plus drug removal by charcoal or dialysis
- *It depends on:* drug and amount given, minutes since the dose, breathing and heart rhythm, kidney and liver function, other sedatives or interacting drugs, risks of the antidote
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: drug labels on overdosage
- <sub>`medica-241`, checked by an AI acting as a specialist</sub>

**Tell the patient about a drug error that reached them but seems to have done no harm?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Tell them now with the monitoring plan / Brief facts now and a full talk after review / Tell the surrogate when capacity is lacking
- *It depends on:* possible delayed effects, extra monitoring needed, facts confirmed so far, capacity and wish to know, state and hospital disclosure rules
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AHRQ: communication and resolution after harm; Joint Commission: patient rights
- <sub>`medica-242`, checked by an AI acting as a specialist</sub>

</details>

## Documents behind this page

158 of 292 decisions name a document. When one of these changes, the decisions that use it need another look.

<details>
<summary>See all 109 documents</summary>

| Document | From | Decisions | How far AI read it |
| :--- | :--- | ---: | :--- |
| [American Geriatrics Society 2023 updated AGS Beers Criteria® for potentially inappropriate medication use in older adults](https://doi.org/10.1111/jgs.18372) (2023) | AGS | 11 | AI opened the full text |
| [16. Diabetes Care in the Hospital: Standards of Care in Diabetes-2027](https://doi.org/10.2337/dc27-s016) (2027) | ADA | 7 | AI read the summary |
| [Medicare and Medicaid Programs; Revisions to Requirements for Discharge Planning for Hospitals](https://www.federalregister.gov/documents/2019/09/30/2019-20732/medicare-and-medicaid-programs-revisions-to-requirements-for-discharge-planning-for-hospitals) (2019) | CMS | 7 | AI saw it only in search results |
| [The American Psychiatric Association Practice Guideline for the Prevention and Treatment of Delirium](https://doi.org/10.1176/appi.ajp.25182013) (2025) | APA | 7 | AI saw it only in search results |
| [2020 ACC Expert Consensus Decision Pathway on Management of Bleeding in Patients on Oral Anticoagulants: A Report of the American College of Cardiology Solution Set Oversight Committee](https://doi.org/10.1016/j.jacc.2020.04.053) (2020) | ACC | 6 | AI saw it only in search results |
| [Drug allergy: A 2022 practice parameter update](https://doi.org/10.1016/j.jaci.2022.08.028) (2022) | AAAAI/ACAAI | 6 | AI saw it only in search results |
| [Society of Critical Care Medicine Guidelines on Recognizing and Responding to Clinical Deterioration Outside the ICU: 2023](https://doi.org/10.1097/ccm.0000000000006072) (2024) | SCCM | 6 | AI read the summary |
| [Pearls for practice from the 2022 joint task force drug allergy practice parameter](https://doi.org/10.1097/mop.0000000000001240) (2023) | Curr Opin Pediatr | 5 | AI read the summary |
| [Targeted Medication Safety Best Practices for Hospitals](https://home.ecri.org/blogs/ismp-resources/targeted-medication-safety-best-practices-for-hospitals) (2026) | ISMP | 5 | AI read the summary |
| [American Society of Hematology 2018 guidelines for management of venous thromboembolism: prophylaxis for hospitalized and nonhospitalized medical patients](https://doi.org/10.1182/bloodadvances.2018022954) (2018) | ASH | 4 | AI read the summary |
| [Direct Oral Anticoagulants in Primary and Secondary Prevention of Thrombotic Events: 2026 ACC Scientific Statement: A Report of the American College of Cardiology](https://doi.org/10.1016/j.jacc.2026.05.033) (2026) | ACC | 4 | AI read the summary |
| [Guidelines for Optimizing Safe Implementation and Use of Smart Infusion Pumps](https://home.ecri.org/blogs/ismp-resources/guidelines-for-optimizing-safe-implementation-and-use-of-smart-infusion-pumps) (2020) | ISMP | 4 | AI saw it only in search results |
| [Management of Hyperglycemia in Hospitalized Adult Patients in Non-Critical Care Settings: An Endocrine Society Clinical Practice Guideline](https://doi.org/10.1210/clinem/dgac278) (2022) | Endocrine Society | 4 | AI read the summary |
| [Acute Hospital Care at Home Data Release Fact Sheet](https://www.cms.gov/newsroom/fact-sheets/acute-hospital-care-home-data-release-fact-sheet-0) (2026) | CMS | 3 | AI saw it only in search results |
| [American Society for Pain Management Nursing Guidelines on Monitoring for Opioid-Induced Advancing Sedation and Respiratory Depression: Revisions](https://doi.org/10.1016/j.pmn.2019.06.007) (2020) | ASPMN | 3 | AI read the summary |
| [American Society of Hematology 2018 guidelines for management of venous thromboembolism: optimal management of anticoagulation therapy](https://doi.org/10.1182/bloodadvances.2018024893) (2018) | ASH | 3 | AI read the summary |
| [Antineoplastic Therapy Administration Safety Standards for Adult and Pediatric Oncology: ASCO-ONS Standards](https://doi.org/10.1200/op.24.00216) (2024) | ASCO/ONS | 3 | AI read the summary |
| [Choosing Wisely in adult hospital medicine: Five opportunities for improved healthcare value](https://www.pubmed.gov/23956231/) (2013) | SHM | 3 | AI saw it only in search results |
| [Choosing Wisely: American Academy of Nursing highlights unnecessary nursing practices](https://ajnoffthecharts.com/choosing-wisely-american-academy-of-nursing-highlights-unnecessary-nursing-practices/) | American Academy of Nursing | 3 | AI saw it only in search results |
| [Drug-Induced Arrhythmias: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/cir.0000000000000905) (2020) | AHA | 3 | AI read the summary |
| [Guidelines for Optimizing Safe Subcutaneous Insulin Use in Adults](https://home.ecri.org/blogs/ismp-resources/guidelines-for-optimizing-safe-subcutaneous-insulin-use-in-adults) (2017) | ISMP | 3 | AI saw it only in search results |
| [KDIGO 2024 clinical practice guideline on evaluation and management of chronic kidney disease: A primer on what pharmacists need to know](https://doi.org/10.1093/ajhp/zxaf044) (2025) | ASHP journal primer on KDIGO | 3 | AI opened the full text |
| [Management of Serious/Life-threatening Bleeding and Urgent Surgery in Patients Taking Oral Anticoagulant Therapy: An American College of Chest Physicians Clinical Practice Guideline](https://doi.org/10.1016/j.chest.2026.11.048) (2026) | CHEST | 3 | AI read the summary |
| [The Management of Elevated Blood Pressure in the Acute Care Setting: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/hyp.0000000000000238) (2024) | AHA | 3 | AI read the summary |
| [42 CFR 483.45 Pharmacy services](https://www.law.cornell.edu/cfr/text/42/483.45) | CMS | 2 | AI saw it only in search results |
| [ACG Clinical Guideline: Diagnosis and Management of Idiosyncratic Drug-Induced Liver Injury](https://doi.org/10.14309/ajg.0000000000001259) (2021) | ACG | 2 | AI read the summary |
| [ASPEN Safe Practices for Enteral Nutrition Therapy (Formula: see text)](https://doi.org/10.1177/0148607116673053) (2017) | ASPEN | 2 | AI read the summary |
| [Antimicrobial therapeutic drug monitoring in critically ill adult patients: a Position Paper](https://doi.org/10.1007/s00134-020-06050-1) (2020) | ESICM/ESCMID/IATDMCT/ISAC | 2 | AI read the summary |
| [CDC Clinical Practice Guideline for Prescribing Opioids for Pain - United States, 2022](https://doi.org/10.15585/mmwr.rr7103a1) (2022) | CDC | 2 | AI opened the full text |
| [European Society of Endocrinology and Endocrine Society Joint Clinical Guideline: Diagnosis and Therapy of Glucocorticoid-induced Adrenal Insufficiency](https://doi.org/10.1210/clinem/dgae250) (2024) | European Society of Endocrinology/Endocrine Society | 2 | AI opened the full text |
| [Improving the Safety of Opioid Use for Acute Noncancer Pain in Hospitalized Adults: A Consensus Statement From the Society of Hospital Medicine](https://doi.org/10.12788/jhm.2980) (2018) | SHM | 2 | AI read the summary |
| [The ASAM Clinical Practice Guideline on Alcohol Withdrawal Management](https://doi.org/10.1097/adm.0000000000000668) (2020) | ASAM | 2 | AI saw it only in search results |
| [The Ann Arbor Criteria for Appropriate Urinary Catheter Use in Hospitalized Medical Patients: Results Obtained by Using the RAND/UCLA Appropriateness Method](https://doi.org/10.7326/m14-1304) (2015) | Ann Arbor panel (Annals of Internal Medicine) | 2 | AI read the summary |
| [Therapeutic monitoring of vancomycin for serious methicillin-resistant Staphylococcus aureus infections: A revised consensus guideline and review by the American Society of Health-System Pharmacists, the Infectious Diseases Society of America, the Pediatric Infectious Diseases Society, and the Society of Infectious Diseases Pharmacists](https://doi.org/10.1093/ajhp/zxaa036) (2020) | ASHP/IDSA/PIDS/SIDP | 2 | AI saw it only in search results |
| [2020 American College of Rheumatology Guideline for the Management of Gout](https://doi.org/10.1002/art.41247) (2020) | ACR-Rheum | 1 | AI read the summary |
| [2020 American College of Rheumatology Guideline for the Management of Reproductive Health in Rheumatic and Musculoskeletal Diseases](https://doi.org/10.1002/art.41191) (2020) | ACR (rheumatology) | 1 | AI read the summary |
| [2024 ACC Expert Consensus Decision Pathway on Clinical Assessment, Management, and Trajectory of Patients Hospitalized With Heart Failure Focused Update: A Report of the American College of Cardiology Solution Set Oversight Committee](https://doi.org/10.1016/j.jacc.2024.06.002) (2024) | ACC | 1 | AI saw it only in search results |
| [2026 AHA/ACC/ACS/ASNC/HRS/SCA/SCCT/SCMR/SVM Guideline for Perioperative Cardiovascular Management for Noncardiac Surgery: A Report of the American College of Cardiology/American Heart Association Joint Committee on Clinical Practice Guidelines](https://doi.org/10.1161/cir.0000000000001472) (2026) | AHA/ACC | 1 | AI read the summary |
| [6. Glycemic Goals, Hypoglycemia, and Hyperglycemic Crises: Standards of Care in Diabetes—2027](https://diabetesjournals.org/care/article/50/Supplement_1/S144/173032/6-Glycemic-Goals-Hypoglycemia-and-Hyperglycemic) (2027) | ADA | 1 | AI saw it only in search results |
| [AASLD Practice Guidance on risk stratification and management of portal hypertension and varices in cirrhosis](https://doi.org/10.1097/hep.0000000000000647) (2024) | AASLD | 1 | AI saw it only in search results |
| [AASLD Practice Guidance: Palliative care and symptom-based management in decompensated cirrhosis](https://doi.org/10.1002/hep.32378) (2022) | AASLD | 1 | AI opened the full text |
| [AASLD practice guidance on drug, herbal, and dietary supplement-induced liver injury](https://doi.org/10.1002/hep.32689) (2023) | AASLD | 1 | AI opened the full text |
| [ACOG Practice Bulletin No. 189: Nausea And Vomiting Of Pregnancy](https://doi.org/10.1097/aog.0000000000002456) (2018) | ACOG | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Acute Respiratory Illness in Immunocompetent Patients: 2024 Update](https://doi.org/10.1016/j.jacr.2025.02.014) (2025) | ACR | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Central Venous Access Device and Site Selection](https://doi.org/10.1016/j.jacr.2023.02.021) (2023) | ACR | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Head Trauma: 2021 Update](https://doi.org/10.1016/j.jacr.2021.01.006) (2021) | ACR | 1 | AI read the summary |
| [ADLM Guidance Document on Coagulation Testing in Patients Using Direct Oral Anticoagulants](https://doi.org/10.1093/jalm/jfaf155) (2025) | ADLM | 1 | AI read the summary |
| [ASHP Guidelines on Preventing Medication Errors in Hospitals](https://doi.org/10.2146/ajhp170811) (2018) | ASHP | 1 | AI saw it only in search results |
| [Adaptative Strategy of Immunosuppressive Drugs Dosage Adjustments When Combined With Nirmatrelvir/Ritonavir in Solid Organ Transplant Recipients With COVID-19](https://doi.org/10.3389/ti.2024.12360) (2024) | French transplant and pharmacology societies, study | 1 | AI read the summary |
| [Advancing the Development of Interchangeable Products: Identifying Future Needs](https://www.fda.gov/media/188971/download) (2025) | FDA | 1 | AI saw it only in search results |
| [Alternative Treatments to Selected Medications in the 2023 American Geriatrics Society Beers Criteria®](https://doi.org/10.1111/jgs.19500) (2025) | AGS | 1 | AI opened the full text |
| [American Society of Hematology 2019 guidelines for management of venous thromboembolism: prevention of venous thromboembolism in surgical hospitalized patients](https://doi.org/10.1182/bloodadvances.2019000975) (2019) | ASH | 1 | AI read the summary |
| [American Society of Hematology 2021 guidelines for management of venous thromboembolism: prevention and treatment in patients with cancer](https://doi.org/10.1182/bloodadvances.2020003442) (2021) | ASH | 1 | AI read the summary |
| [Anaphylaxis in Practice: A Guide to the 2023 Practice Parameter Update](https://doi.org/10.1016/j.jaip.2024.06.036) (2024) | AAAAI/ACAAI authors | 1 | AI read the summary |
| [Anticoagulation for stroke prevention in atrial fibrillation and treatment of venous thromboembolism and portal vein thrombosis in cirrhosis: guidance from the SSC of the ISTH](https://doi.org/10.1016/j.jtha.2024.05.023) (2024) | ISTH | 1 | AI read the summary |
| [CLOZAPINE tablet prescribing information](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=7c748f8a-73ce-4bd3-aa30-9c66657f06ec) (2025) | FDA | 1 | AI opened the full text |
| [Cefepime-induced neurotoxicity: systematic review](https://doi.org/10.1093/jac/dkac271) (2022) | J Antimicrob Chemother, systematic review | 1 | AI read the summary |
| [Choosing Wisely in Adult Hospital Medicine: Co-creation of New Recommendations for Improved Healthcare Value by Clinicians and Patient Advocates](https://doi.org/10.1007/s11606-021-07269-4) (2022) | SHM | 1 | AI read the summary |
| [Clinical Pharmacogenetics Implementation Consortium (CPIC) Guideline for CYP2D6 and Tamoxifen Therapy](https://doi.org/10.1002/cpt.1007) (2018) | CPIC | 1 | AI read the summary |
| [Clinical Pharmacogenetics Implementation Consortium (CPIC) Guideline for Thiopurine Dosing Based on TPMT and NUDT15 Genotypes: 2025 Update](https://doi.org/10.1002/cpt.70209) (2026) | CPIC | 1 | AI opened the full text |
| [Clinical Pharmacogenetics Implementation Consortium Guideline for CYP2C19 Genotype and Clopidogrel Therapy: 2022 Update](https://doi.org/10.1002/cpt.2526) (2022) | CPIC | 1 | AI opened the full text |
| [Clinical Pharmacogenetics Implementation Consortium Guideline for CYP2D6, OPRM1, and COMT Genotypes and Select Opioid Therapy](https://doi.org/10.1002/cpt.2149) (2021) | CPIC | 1 | AI opened the full text |
| [Clinical Policy: Critical Issues in the Management of Adult Patients Presenting to the Emergency Department With Mild Traumatic Brain Injury: Approved by ACEP Board of Directors, February 1, 2023 Clinical Policy Endorsed by the Emergency Nurses Association (April 5, 2023)](https://doi.org/10.1016/j.annemergmed.2023.01.014) (2023) | ACEP | 1 | AI read the summary |
| [Co-prescription of low-dose methotrexate and trimethoprim-sulfamethoxazole and the 30-day risk of death among older adults: A cohort study](https://doi.org/10.1111/bcp.16365) (2025) | Br J Clin Pharmacol, cohort study | 1 | AI read the summary |
| [Confidentiality in the Care of Adolescents: Policy Statement](https://doi.org/10.1542/peds.2024-066326) (2024) | AAP | 1 | AI read the summary |
| [Development and validation of a risk score to predict QT interval prolongation in hospitalized patients](https://doi.org/10.1161/CIRCOUTCOMES.113.000152) (2013) | Circ Cardiovasc Qual Outcomes, validation study | 1 | AI read the summary |
| [Effect of an In-Hospital Multifaceted Clinical Pharmacist Intervention on the Risk of Readmission: A Randomized Clinical Trial](https://doi.org/10.1001/jamainternmed.2017.8274) (2018) | JAMA Intern Med, randomized trial | 1 | AI read the summary |
| [Effectiveness of acute geriatric unit care using acute care for elders components: a systematic review and meta-analysis](https://doi.org/10.1111/jgs.12028) (2012) | J Am Geriatr Soc, meta-analysis | 1 | AI read the summary |
| [Expanded Clinical Pharmacogenetics Implementation Consortium Guideline for Medication Use in the Context of G6PD Genotype](https://doi.org/10.1002/cpt.2735) (2023) | CPIC | 1 | AI opened the full text |
| [External validation of the Hospital-patient One-year Mortality Risk (HOMR) model for predicting death within 1 year after hospital admission](https://doi.org/10.1503/cmaj.150209) (2015) | CMAJ, validation study | 1 | AI read the summary |
| [FDA Responds to Evidence of Possible Association Between Autism and Acetaminophen Use During Pregnancy](https://www.fda.gov/news-events/press-announcements/fda-responds-evidence-possible-association-between-autism-and-acetaminophen-use-during-pregnancy) (2025) | FDA | 1 | AI saw it only in search results |
| [Fever and antipyretic use in children](https://doi.org/10.1542/peds.2010-3852) (2011) | AAP | 1 | AI read the summary |
| [GRADE-Based Clinical Practice Guidelines for Emergency Department Delirium Risk Stratification, Screening, and Brain Imaging in Older Patients With Suspected Delirium](https://doi.org/10.1111/acem.70167) (2026) | Geriatric Emergency Department Guidelines group | 1 | AI read the summary |
| [Gestational Hypertension and Preeclampsia: ACOG Practice Bulletin, Number 222](https://doi.org/10.1097/aog.0000000000003891) (2020) | ACOG | 1 | AI read the summary |
| [Guidelines for Reasonable and Appropriate Care in the Emergency Department (GRACE-4): Alcohol use disorder and cannabinoid hyperemesis syndrome management in the emergency department](https://doi.org/10.1111/acem.14911) (2024) | SAEM | 1 | AI read the summary |
| [Home Oxygen Therapy for Adults with Chronic Lung Disease. An Official American Thoracic Society Clinical Practice Guideline](https://doi.org/10.1164/rccm.202009-3608st) (2020) | ATS | 1 | AI opened the full text |
| [Hospital Medicine](https://choosingwiselycanada.org/recommendation/hospital-medicine/) (2024) | Choosing Wisely Canada, hospital medicine | 1 | AI saw it only in search results |
| [Hospital admission risk profile (HARP): identifying older patients at risk for functional decline following acute medical illness and hospitalization](https://doi.org/10.1111/j.1532-5415.1996.tb00910.x) (1996) | J Am Geriatr Soc, validation study | 1 | AI read the summary |
| [Intensification of Diabetes Medications at Hospital Discharge and Clinical Outcomes in Older Adults in the Veterans Administration Health System](https://doi.org/10.1001/jamanetworkopen.2021.28998) (2021) | JAMA Netw Open, cohort study | 1 | AI read the summary |
| [Interactions between anti-infective agents and immunosuppressants-Guidelines from the American Society of Transplantation Infectious Diseases Community of Practice](https://doi.org/10.1111/ctr.13510) (2019) | AST | 1 | AI read the summary |
| [Joint Clinical Practice Guideline on Benzodiazepine Tapering: Considerations When Risks Outweigh Benefits](https://doi.org/10.1007/s11606-025-09499-2) (2025) | ASAM and nine partner societies | 1 | AI opened the full text |
| [K250680 Bayesian Health Sepsis Flagging Device](https://www.accessdata.fda.gov/cdrh_docs/pdf25/K250680.pdf) (2026) | FDA | 1 | AI saw it only in search results |
| [Management of Adult Patients With Drug Reaction With Eosinophilia and Systemic Symptoms: A Delphi-Based International Consensus](https://doi.org/10.1001/jamadermatol.2023.4450) (2024) | International Delphi expert consensus | 1 | AI read the summary |
| [Medicare Two-Midnight Rule Accelerated Shift To Observation Stays](https://doi.org/10.1377/hlthaff.2021.00094) (2021) | Health Aff, policy study | 1 | AI read the summary |
| [Most patients can continue diabetes, weight loss GLP-1 drugs before surgery, those at highest risk for GI problems should follow liquid diet before procedure](https://www.eurekalert.org/news-releases/1063110) (2024) | ASA, AGA, ASMBS, ISPCOP and SAGES | 1 | AI saw it only in search results |
| [New medical guidance affirms Tylenol safety during pregnancy](https://lasvegassun.com//news/2026/jun/06/new-medical-guidance-affirms-tylenol-safety-during/) (2026) | Maternal-fetal medicine society, news report | 1 | AI saw it only in search results |
| [ONS/ASCO Guideline on the Management of Antineoplastic Extravasation](https://doi.org/10.1188/25.cjon.384-399) (2025) | ONS/ASCO | 1 | AI read the summary |
| [Off-label use of drugs in children](https://doi.org/10.1542/peds.2013-4060) (2014) | AAP | 1 | AI read the summary |
| [Part 10: Adult and Pediatric Special Circumstances of Resuscitation: 2025 American Heart Association Guidelines for Cardiopulmonary Resuscitation and Emergency Cardiovascular Care](https://doi.org/10.1161/cir.0000000000001380) (2025) | AHA | 1 | AI read the summary |
| [Perioperative Management of Antithrombotic Therapy: An American College of Chest Physicians Clinical Practice Guideline](https://doi.org/10.1016/j.chest.2022.07.025) (2022) | CHEST | 1 | AI read the summary |
| [Preoperative Management of Endocrine, Hormonal, and Urologic Medications: Society for Perioperative Assessment and Quality Improvement (SPAQI) Consensus Statement](https://doi.org/10.1016/j.mayocp.2020.10.002) (2021) | SPAQI | 1 | AI read the summary |
| [Preoperative Management of Medications for Neurologic Diseases: Society for Perioperative Assessment and Quality Improvement Consensus Statement](https://doi.org/10.1016/j.mayocp.2021.11.010) (2022) | SPAQI | 1 | AI read the summary |
| [Preoperative Management of Medications for Psychiatric Diseases: Society for Perioperative Assessment and Quality Improvement Consensus Statement](https://doi.org/10.1016/j.mayocp.2021.11.011) (2022) | SPAQI | 1 | AI read the summary |
| [Preoperative Management of Surgical Patients Using Dietary Supplements: Society for Perioperative Assessment and Quality Improvement (SPAQI) Consensus Statement](https://doi.org/10.1016/j.mayocp.2020.08.016) (2021) | SPAQI | 1 | AI read the summary |
| [Prevention of medication errors in the pediatric inpatient setting](https://doi.org/10.1542/peds.112.2.431) (2003) | AAP | 1 | AI read the summary |
| [Prospective Validation Study of the Prediction of Alcohol Withdrawal Severity Scale (PAWSS) in Medically Ill Inpatients: A New Scale for the Prediction of Complicated Alcohol Withdrawal Syndrome](https://doi.org/10.1093/alcalc/agv043) (2015) | Alcohol Alcohol, validation study | 1 | AI read the summary |
| [Questions and Answers: iPLEDGE REMS](https://www.fda.gov/drugs/postmarket-drug-safety-information-patients-and-providers/questions-and-answers-ipledge-rems) (2026) | FDA | 1 | AI saw it only in search results |
| [Recommendations for Management of Clinically Significant Drug-Drug Interactions With Statins and Select Agents Used in Patients With Cardiovascular Disease: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/cir.0000000000000456) (2016) | AHA | 1 | AI saw it only in search results |
| [Regional anesthesia in the patient receiving antithrombotic or thrombolytic therapy: American Society of Regional Anesthesia and Pain Medicine Evidence-Based Guidelines (fifth edition)](https://doi.org/10.1136/rapm-2024-105766) (2026) | ASRA | 1 | AI saw it only in search results |
| [SCCM and ASHP Guideline for the Prevention of Stress-Related Gastrointestinal Bleeding in Critically Ill Adults](https://www.sccm.org/clinical-resources/guidelines/guidelines/sccm-ashp-guideline-prevention-of-ugib) (2024) | SCCM and ASHP | 1 | AI saw it only in search results |
| [Society of Dermatology Hospitalists supportive care guidelines for the management of Stevens-Johnson syndrome/toxic epidermal necrolysis in adults](https://doi.org/10.1016/j.jaad.2020.02.066) (2020) | Society of Dermatology Hospitalists | 1 | AI read the summary |
| [The ASAM National Practice Guideline for the Treatment of Opioid Use Disorder: 2020 Focused Update](https://doi.org/10.1097/adm.0000000000000633) (2020) | ASAM | 1 | AI saw it only in search results |
| [The Michigan Appropriateness Guide for Intravenous Catheters (MAGIC): Results From a Multispecialty Panel Using the RAND/UCLA Appropriateness Method](https://doi.org/10.7326/M15-0744) (2015) | Michigan panel (Ann Intern Med) | 1 | AI read the summary |
| [The transfer of drugs and therapeutics into human breast milk: an update on selected topics](https://doi.org/10.1542/peds.2013-1985) (2013) | AAP | 1 | AI read the summary |
| [Update to Practice Standards for Electrocardiographic Monitoring in Hospital Settings: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/cir.0000000000000527) (2017) | AHA | 1 | AI read the summary |
| [Urinary Tract Infections in Pregnant Individuals](https://doi.org/10.1097/aog.0000000000005269) (2023) | ACOG | 1 | AI read the summary |
| [Vancomycin combined with piperacillin/tazobactam increases the risk of acute kidney injury compared with vancomycin plus other anti-pseudomonal beta-lactams: a systematic review and network meta-analysis](https://doi.org/10.1093/jac/dkae410) (2025) | J Antimicrob Chemother, network meta-analysis | 1 | AI read the summary |
| [Vascular Liver Disorders, Portal Vein Thrombosis, and Procedural Bleeding in Patients With Liver Disease: 2020 Practice Guidance by the American Association for the Study of Liver Diseases](https://doi.org/10.1002/hep.31646) (2021) | AASLD | 1 | AI saw it only in search results |
| [iPLEDGE Risk Evaluation and Mitigation Strategy (REMS)](https://www.fda.gov/drugs/postmarket-drug-safety-information-patients-and-providers/ipledge-risk-evaluation-and-mitigation-strategy-rems) (2026) | FDA | 1 | AI saw it only in search results |

</details>

## Shared with other specialties

These decisions come up here too. Each is kept once, on the page of the specialty that usually makes it.

- Give an oral penicillin challenge without skin testing first? ([Allergy and immunology](allergy-and-immunology.md))
- Slow the drip or stop it when vancomycin or an opioid causes flushing and itch? ([Allergy and immunology](allergy-and-immunology.md))
- Which pain reliever is safe after hives or swelling from an anti-inflammatory tablet? ([Allergy and immunology](allergy-and-immunology.md))
- Continue buprenorphine at full dose through major surgery? ([Anesthesia and pain](anesthesia-and-pain.md))
- Give extra steroid cover for surgery to a patient on long-term prednisone? ([Anesthesia and pain](anesthesia-and-pain.md))
- How many opioid tablets, if any, to send home with an opioid-naive adult after surgery? ([Anesthesia and pain](anesthesia-and-pain.md))
- Postpone elective surgery or stop antiplatelet drugs soon after a coronary stent? ([Anesthesia and pain](anesthesia-and-pain.md))
- Postpone elective surgery when an SGLT2 inhibitor was not stopped in time? ([Anesthesia and pain](anesthesia-and-pain.md))
- Which pain drug for a child going home after tonsil surgery? ([Anesthesia and pain](anesthesia-and-pain.md))
- Continue, change or stop a QT-prolonging drug when the corrected QT interval lengthens? ([Cardiology](cardiology.md))
- Send the patient home with an opioid or non-opioid pain relief only? ([General surgery and trauma](general-surgery-and-trauma.md))
- Which fall-related drug should be cut first in an older adult who keeps falling? ([Geriatrics and palliative care](geriatrics-and-palliative-care.md))
- Reverse warfarin with vitamin K alone, or add prothrombin complex concentrate or plasma? ([Hematology and transfusion](hematology-and-transfusion.md))
- Stop heparin and send antibody tests when platelets fall in hospital? ([Hematology and transfusion](hematology-and-transfusion.md))
- Stop the anticoagulant before a procedure, and is heparin bridging needed? ([Hematology and transfusion](hematology-and-transfusion.md))
- When to restart the anticoagulant after a major bleed? ([Hematology and transfusion](hematology-and-transfusion.md))
- Give linezolid to a patient taking an antidepressant or methadone? ([Infectious disease](infectious-disease.md))
- Switch from intravenous to oral antibiotics today? ([Infectious disease](infectious-disease.md))
- Dialyze a drowsy kidney patient with gabapentin, pregabalin or baclofen build-up, or wait it out? ([Nephrology](nephrology.md))
- Lower tacrolimus before the first azole dose, or wait for the next blood level? ([Nephrology](nephrology.md))
- Raise the lamotrigine dose during pregnancy as blood levels fall? ([Neurology and stroke](neurology-and-stroke.md))
- Change long-acting tablets to another form after gastric bypass? ([Nutrition and obesity medicine](nutrition-and-obesity-medicine.md))
- Offer a drug to raise a low breast milk supply? ([Nutrition and obesity medicine](nutrition-and-obesity-medicine.md))
- Which maintenance fluid by vein for a sick child who can't drink? ([Pediatrics and newborn care](pediatrics-and-newborn-care.md))
- Is fever with stiffness neuroleptic malignant syndrome, serotonin syndrome or infection? ([Psychiatry and addiction](psychiatry-and-addiction.md))
- Start methadone or buprenorphine for a hospital patient with untreated opioid use disorder? ([Psychiatry and addiction](psychiatry-and-addiction.md))
- Give digoxin antibody fragments to an older adult with long-term digoxin toxicity? ([Toxicology and poisoning](toxicology-and-poisoning.md))
