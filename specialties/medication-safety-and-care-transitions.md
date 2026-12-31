# Medication safety and care transitions

[← Genetics and rare disease](genetics-and-rare-disease.md) · [All specialties](../README.md#explore-the-37-specialties) · [Nutrition and obesity medicine →](nutrition-and-obesity-medicine.md)

[Who is working on this: hospitals, code and data](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/landscape/specialties/medication-safety-and-care-transitions.md)

**66 decisions across 25 clinical problems.** Open a problem to see its decisions, in order of care.

🟦 AI acts, clinician audits: 0 · 🟡 AI suggests, clinician confirms: 46 · 🔺 Clinician decides: 20

> Drafted and checked by AI agents. No clinician has reviewed this page. Don't use it for patient care.

<details>
<summary><b>Admission medication list</b> (4)</summary>

**🟡 Seek a second source when the admission medication list looks unreliable?**

- *When:* Choose tests
- *Options:* Pharmacy fill history plus caregiver call / Full pharmacist interview / Accept the list and recheck next day
- *It depends on:* number of medicines, high-risk drugs on the list, confusion or language barrier, last fill dates, recent hospital stay, who manages the pills
- *AI today:* Early research
- *Guidance to check:* Joint Commission: medication reconciliation; ASHP: pharmacist role in medication reconciliation
- <sub>`medica-001`, reviewed by an AI specialist</sub>

**🟡 Hold home blood pressure drugs in an acutely ill patient on admission?**

- *When:* Choose treatment
- *Options:* Hold selected drugs / Continue all / Hold all except those with rebound risk
- *It depends on:* blood pressure trend, kidney injury, infection or bleeding, potassium, heart failure, rebound risk with beta-blocker or clonidine
- *AI today:* Early research
- *Guidance to check:* AHA: elevated blood pressure in the acute care setting
- <sub>`medica-002`, reviewed by an AI specialist</sub>

**🔺 Give an essential home drug by another route when the patient cannot swallow tonight?**

- *When:* Dose and deliver
- *Options:* Same drug by feeding tube / Intravenous or patch equivalent / Urgent swallow test then usual tablet
- *It depends on:* drug such as Parkinson or seizure medicine or steroid, time since last dose, feeding tube in place, crushable or not, swallow test timing
- *AI today:* Early research
- *Guidance to check:* ISMP: timely administration of scheduled medications
- <sub>`medica-003`, reviewed by an AI specialist</sub>

**🟡 Resume clozapine at the usual dose, or retitrate, after missed days?**

- *When:* Dose and deliver
- *Options:* Retitrate from a starting dose / Resume the usual dose / Pause and call psychiatry
- *It depends on:* hours since last dose, usual dose, neutrophil count, blood pressure on standing, bowel function, smoking change
- *AI today:* Early research
- *Guidance to check:* FDA: clozapine label
- <sub>`medica-004`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Alcohol withdrawal</b> (1)</summary>

**🟡 Which drug plan for an inpatient at risk of severe alcohol withdrawal?**

- *When:* Choose treatment
- *Options:* Symptom-triggered benzodiazepine / Early loading doses / Phenobarbital in a monitored setting
- *It depends on:* past withdrawal seizure or delirium, current symptom score, time since last drink, liver disease, lung disease or sedatives, age
- *AI today:* Validated tools
- *Guidance to check:* ASAM: alcohol withdrawal management
- <sub>`medica-005`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Anticoagulant safety</b> (3)</summary>

**🟡 Lower the dose of a direct oral anticoagulant in an older adult with weak kidneys?**

- *When:* Dose and deliver
- *Options:* Standard dose / Label-reduced dose / Switch to another anticoagulant
- *It depends on:* which drug and reason, creatinine clearance, age, body weight, interacting drugs, past bleeding
- *AI today:* Early research
- *Guidance to check:* FDA: direct oral anticoagulant labels; ACC/AHA/ACCP/HRS: atrial fibrillation
- <sub>`medica-006`, reviewed by an AI specialist</sub>

**🔺 Remove an epidural catheter now, or wait after the last anticoagulant dose?**

- *When:* Dose and deliver
- *Options:* Delay to the safe interval / Remove now / Check clotting tests then decide
- *It depends on:* drug and dose, hours since last dose, kidney function, platelets and clotting tests, new leg weakness or back pain, next dose time
- *AI today:* Early research
- *Guidance to check:* ASRA: regional anesthesia in patients on antithrombotic therapy
- <sub>`medica-007`, reviewed by an AI specialist</sub>

**🟡 Give vitamin K for a very high INR without bleeding?**

- *When:* Monitor
- *Options:* Hold warfarin and recheck / Hold plus oral vitamin K / Lower the weekly dose
- *It depends on:* INR level, bleeding risk, mechanical valve, liver disease or poor eating, new interacting drug, planned procedure
- *AI today:* Early research
- *Guidance to check:* ASH: optimal management of anticoagulation therapy; CHEST: antithrombotic therapy management
- *Also faced in:* [Emergency medicine](emergency-medicine.md)
- <sub>`medica-008`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Bleeding on anticoagulants</b> (2)</summary>

**🔺 Measure a drug level before urgent surgery in a patient on a direct oral anticoagulant?**

- *When:* Choose tests
- *Options:* Operate now with reversal ready / Level first then decide / Wait for the drug to clear
- *It depends on:* hours since last dose, kidney function, hours surgery can wait, bleeding risk of the operation, assay turnaround, spinal anesthesia planned
- *AI today:* Early research
- *Guidance to check:* ACC: bleeding on oral anticoagulants; CHEST: perioperative antithrombotic therapy
- <sub>`medica-009`, reviewed by an AI specialist</sub>

**🔺 Give prothrombin complex for major bleeding on apixaban or rivaroxaban?**

- *When:* Choose treatment
- *Options:* Concentrate plus source control / Hold drug and control the source alone / Add charcoal when the dose was very recent
- *It depends on:* bleeding site, blood pressure and hemoglobin fall, hours since last dose, kidney function, recent clot or stent, procedure able to stop bleeding
- *AI today:* Early research
- *Guidance to check:* ACC: bleeding on oral anticoagulants; FDA: Andexxa safety communication
- <sub>`medica-010`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Blood sugar in hospital</b> (2)</summary>

**🟡 Start scheduled long-acting insulin in an inpatient with high glucose?**

- *When:* Dose and deliver
- *Options:* Long-acting plus correction insulin / Add mealtime insulin as well / Correction insulin only / Non-insulin drug
- *It depends on:* diabetes type, home treatment, glucose trend and A1c, eating or not, kidney function, body weight
- *AI today:* Early research
- *Guidance to check:* ADA: diabetes care in the hospital; Endocrine Society: high blood sugar in hospitalized adults
- <sub>`medica-011`, reviewed by an AI specialist</sub>

**🔺 Cut insulin when tube feeding stops unexpectedly?**

- *When:* Monitor
- *Options:* Start glucose infusion and recheck hourly / Hold feeding insulin and keep reduced long-acting / Restart feeding quickly
- *It depends on:* type and time of last insulin, diabetes type, current glucose, expected gap in feeding, vein access, kidney function
- *AI today:* Early research
- *Guidance to check:* ADA: diabetes care in the hospital
- <sub>`medica-012`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Children's medicines</b> (4)</summary>

**🟡 Add an opioid for a child in pain after tonsil removal?**

- *When:* Choose treatment
- *Options:* Ibuprofen plus acetaminophen / Add a few doses of an opioid other than codeine or tramadol / Return for assessment
- *It depends on:* age, sleep apnea severity, obesity, pain despite usual drugs, drinking, monitoring at home
- *AI today:* Early research
- *Guidance to check:* AAO-HNS: tonsillectomy in children; FDA: codeine and tramadol labels
- <sub>`medica-013`, reviewed by an AI specialist</sub>

**🟡 Which weight to use when dosing a drug for a child with obesity?**

- *When:* Dose and deliver
- *Options:* Actual weight capped at adult maximum / Adjusted weight / Ideal weight
- *It depends on:* actual and ideal weight, height and age, how the drug spreads in fat, adult maximum dose, safety margin, drug level available
- *AI today:* Early research
- *Guidance to check:* Pediatric Pharmacy Association: dosing in children with obesity
- <sub>`medica-014`, reviewed by an AI specialist</sub>

**🟡 Which maintenance intravenous fluid for a child admitted to hospital?**

- *When:* Dose and deliver
- *Options:* Isotonic fluid with glucose and potassium / Fluid tailored by a specialist / Oral or tube fluids instead
- *It depends on:* age, sodium level, kidney or heart or liver disease, brain injury or burns, glucose need, expected days without eating
- *AI today:* Early research
- *Guidance to check:* AAP: maintenance intravenous fluids in children
- <sub>`medica-058`, draft</sub>

**🟡 Query a child's dose that falls outside the usual range for weight?**

- *When:* Dose and deliver
- *Options:* Hold and call the prescriber / Correct after reweighing the child / Dispense when the reason supports the dose
- *It depends on:* recorded weight and its date, dose per weight, age band, reason for treatment, tenfold or unit slip, adult maximum dose
- *AI today:* Early research
- *Guidance to check:* ISMP: targeted medication safety best practices; AAP: medication errors in pediatric inpatients
- <sub>`medica-059`, draft</sub>

</details>

<details>
<summary><b>Clot prevention in hospital</b> (3)</summary>

**🟡 Give a medical inpatient heparin injections to prevent clots?**

- *When:* Prevent and screen
- *Options:* Heparin-type injection / Compression device / Walking and no drug
- *It depends on:* past clot, active cancer, reduced mobility, age, active bleeding or low platelets, kidney function
- *AI today:* Validated tools
- *Guidance to check:* ASH: clot prevention in hospitalized medical patients
- *Also faced in:* [Hematology and transfusion](hematology-and-transfusion.md)
- <sub>`medica-015`, reviewed by an AI specialist</sub>

**🟡 Change the preventive heparin dose for extreme body weight or kidney failure?**

- *When:* Dose and deliver
- *Options:* Standard dose / Weight-adjusted dose / Unfractionated heparin instead
- *It depends on:* body weight and body mass index, creatinine clearance, surgery or trauma, bleeding risk, spinal catheter, platelet count
- *AI today:* Early research
- *Guidance to check:* FDA: enoxaparin label
- <sub>`medica-016`, reviewed by an AI specialist</sub>

**🟡 Continue clot prevention after discharge?**

- *When:* Hand over and follow up
- *Options:* Stop at discharge / Continue for a set number of weeks / Aspirin after joint replacement
- *It depends on:* cancer surgery or joint replacement, past clot, mobility at home, D-dimer, bleeding risk, kidney function
- *AI today:* Validated tools
- *Guidance to check:* ASH: clot prevention in hospitalized medical patients; ASH: clot prevention in surgical patients
- <sub>`medica-017`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Dangerous electrolytes</b> (1)</summary>

**🔺 Treat a high potassium result now, or repeat the sample first?**

- *When:* Choose treatment
- *Options:* Heart protection and potassium-lowering drugs now / Repeat sample with ECG / Binder and stop causes / Urgent dialysis
- *It depends on:* potassium level, ECG changes, damaged sample, kidney function, drugs that raise potassium, speed of rise
- *AI today:* Early research
- *Guidance to check:* AHA: life-threatening electrolyte abnormalities
- <sub>`medica-018`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Delirium in hospital</b> (3)</summary>

**🔺 Order a head CT for new confusion in hospital, or treat common causes first?**

- *When:* Choose tests
- *Options:* Treat common causes and recheck / CT now / CT plus brain wave recording
- *It depends on:* recent fall, anticoagulant, new focal weakness, level of alertness, new sedating drugs, fever or low oxygen
- *AI today:* Early research
- *Guidance to check:* ACR: altered mental status and delirium; APA: delirium
- <sub>`medica-019`, reviewed by an AI specialist</sub>

**🟡 Give an antipsychotic to an agitated older inpatient with delirium?**

- *When:* Choose treatment
- *Options:* Non-drug care and treat causes / Short low-dose course / Treat withdrawal or pain instead
- *It depends on:* danger to self or others, untreated pain or urine retention, QT interval, Parkinson or Lewy body disease, alcohol withdrawal, response to calm care
- *AI today:* Early research
- *Guidance to check:* APA: delirium; AGS: Beers Criteria
- <sub>`medica-020`, reviewed by an AI specialist</sub>

**🟡 Stop an antipsychotic or sleeping pill that was started in hospital before discharge?**

- *When:* Hand over and follow up
- *Options:* Stop before discharge / Taper with a stop date on the discharge list / Continue with psychiatry follow-up
- *It depends on:* original reason, delirium cleared, days of use, mental illness before admission, falls, who will review it
- *AI today:* Early research
- *Guidance to check:* APA: delirium; AGS: Beers Criteria
- <sub>`medica-021`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Discharge planning</b> (5)</summary>

**🟡 Send home today, or keep in hospital until vital signs settle?**

- *When:* Hand over and follow up
- *Options:* Home with early follow-up / Stay another day / Hospital-at-home program
- *It depends on:* unstable vital signs in last day, oxygen need, walking and eating, home support, early visit available, pending key results
- *AI today:* Early research
- *Guidance to check:* CMS: discharge planning; CMS: Acute Hospital Care at Home
- <sub>`medica-022`, reviewed by an AI specialist</sub>

**🔺 Discharge home with services, or to a rehabilitation or nursing facility?**

- *When:* Hand over and follow up
- *Options:* Home with home health care / Skilled nursing facility / Inpatient rehabilitation
- *It depends on:* mobility score, function before illness, caregiver at home, thinking and memory, nursing needs, patient preference
- *AI today:* Validated tools
- *Guidance to check:* CMS: discharge planning; CMS: inpatient rehabilitation facility coverage
- *Also faced in:* [Geriatrics and palliative care](geriatrics-and-palliative-care.md)
- <sub>`medica-023`, reviewed by an AI specialist</sub>

**🟡 Restart home drugs held in hospital at discharge, or later?**

- *When:* Hand over and follow up
- *Options:* Restart at discharge / Restart on a set date after tests / Leave stopped and explain why
- *It depends on:* reason held, latest blood pressure and kidney tests, harm of going without, new interacting drugs, date of first visit, who will check
- *AI today:* Early research
- *Guidance to check:* Joint Commission: medication reconciliation; ASHP: pharmacist role in care transitions
- <sub>`medica-024`, reviewed by an AI specialist</sub>

**🟡 Swap a discharge drug that the insurer will not cover or the patient cannot afford?**

- *When:* Hand over and follow up
- *Options:* Covered equivalent / Bridge supply while authorization is sought / Patient assistance program
- *It depends on:* coverage rules, copay, harm of a missed dose, equivalent covered drug, supply on hand, prior authorization time
- *AI today:* Early research
- *Guidance to check:* CMS: Part D coverage determinations
- <sub>`medica-025`, reviewed by an AI specialist</sub>

**🔺 Let a patient leave against advice, or act on doubtful capacity?**

- *When:* Hand over and follow up
- *Options:* Discharge with medicines and follow-up / Fix the reason and agree a short stay / Hold and use surrogate when capacity is lacking
- *It depends on:* understanding of risks, reason for leaving, delirium or intoxication, danger of leaving, withdrawal or pain untreated, legal surrogate
- *AI today:* Human judgment
- *Guidance to check:* Local policy
- <sub>`medica-026`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Drug allergy</b> (3)</summary>

**🔺 Give epinephrine for a sudden reaction during an infusion?**

- *When:* Triage
- *Options:* Stop infusion and give epinephrine / Stop, treat and restart slower for flushing alone / Stop and observe closely
- *It depends on:* blood pressure, breathing or throat signs, skin and gut signs, drug and infusion rate, minutes since start, beta-blocker use
- *AI today:* Early research
- *Guidance to check:* AAAAI/ACAAI: anaphylaxis
- <sub>`medica-027`, reviewed by an AI specialist</sub>

**🟡 Give a cephalosporin despite a recorded penicillin allergy?**

- *When:* Choose treatment
- *Options:* Usual full dose / Test dose with monitoring / Antibiotic from another class
- *It depends on:* past reaction and severity, which cephalosporin, side chain similarity, cephalosporins tolerated before, infection severity, strength of alternatives
- *AI today:* Early research
- *Guidance to check:* AAAAI/ACAAI: drug allergy
- <sub>`medica-028`, reviewed by an AI specialist</sub>

**🔺 Desensitize when the best drug for a serious disease caused an immediate reaction before?**

- *When:* Choose treatment
- *Options:* Use an alternative drug / Desensitize in a monitored unit / Allergy testing first
- *It depends on:* reaction severity, blistering skin reaction ever, disease severity, quality of alternatives, monitored bed, asthma or beta-blocker
- *AI today:* Early research
- *Guidance to check:* AAAAI/ACAAI: drug allergy
- <sub>`medica-029`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Drug interactions</b> (1)</summary>

**🟡 Go ahead, adjust or switch when an interaction alert fires on a new order?**

- *When:* Choose treatment
- *Options:* Proceed with a monitoring plan / Adjust the dose / Choose another drug
- *It depends on:* severity and evidence for the alert, duration together, kidney and liver function, age, other risk drugs, monitoring available
- *AI today:* Early research
- *Guidance to check:* FDA: drug interaction labeling
- <sub>`medica-030`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Drug levels</b> (2)</summary>

**🟡 Change the vancomycin dose after the first levels?**

- *When:* Dose and deliver
- *Options:* Keep the dose / Change dose or interval / Switch to another antibiotic / Stop when cultures are negative
- *It depends on:* estimated daily exposure, kidney function trend, infection site, organism sensitivity, body weight, other kidney-toxic drugs
- *AI today:* Validated tools
- *Guidance to check:* ASHP: vancomycin therapeutic monitoring
- *Also faced in:* [Infectious disease](infectious-disease.md)
- <sub>`medica-031`, reviewed by an AI specialist</sub>

**🟡 Raise the phenytoin dose for a low total level when albumin is low?**

- *When:* Monitor
- *Options:* Measure the free level first / Keep the dose / Raise the dose cautiously
- *It depends on:* albumin, kidney failure, seizures or side effects, time since dose, valproate use, missed doses
- *AI today:* Validated tools
- *Guidance to check:* FDA: phenytoin label
- <sub>`medica-032`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Drug shortages</b> (3)</summary>

**🔺 Which patients get a scarce drug first when supply cannot cover everyone?**

- *When:* Choose treatment
- *Options:* Reserve for patients with no alternative / Lower or less frequent doses for all / Transfer stock or patients between hospitals
- *It depends on:* chance of benefit, alternatives for each patient, urgency, stock and resupply date, cure or comfort as the aim, children with no alternative
- *AI today:* Human judgment
- *Guidance to check:* ASHP: managing drug product shortages
- <sub>`medica-060`, draft</sub>

**🟡 Give fluids and medicines by mouth instead of by vein during an intravenous fluid shortage?**

- *When:* Choose treatment
- *Options:* Oral fluids and tablets / Intravenous push instead of a bag / Keep intravenous fluids for this patient
- *It depends on:* able to drink and absorb, blood pressure and urine output, sodium level, surgery or bowel rest, drug available as tablets, stock on hand
- *AI today:* Early research
- *Guidance to check:* ASHP: fluid shortage management and conservation
- <sub>`medica-061`, draft</sub>

**🟡 Substitute a different strength or product when the usual one is unavailable?**

- *When:* Dose and deliver
- *Options:* Alternative strength in pharmacy-prepared doses / Different drug of the same class / Delay treatment until supply returns
- *It depends on:* concentration difference, pump library and barcode ready, staff familiarity, high-alert drug, child or adult doses, expected length of shortage
- *AI today:* Early research
- *Guidance to check:* ASHP: managing drug product shortages; ISMP: drug shortage safety
- <sub>`medica-062`, draft</sub>

</details>

<details>
<summary><b>High blood pressure in hospital</b> (1)</summary>

**🟡 Give an extra drug for high blood pressure without symptoms on the ward?**

- *When:* Choose treatment
- *Options:* Treat the trigger and recheck / Restart missed home drugs / Adjust tablets for discharge
- *It depends on:* repeat reading, signs of organ damage, pain or anxiety, missed home drugs, age, recent stroke or surgery
- *AI today:* Early research
- *Guidance to check:* AHA: elevated blood pressure in the acute care setting
- <sub>`medica-033`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Kidney dosing</b> (4)</summary>

**🟡 Add a cystatin C test before dosing a drug with a narrow safety margin?**

- *When:* Choose tests
- *Options:* Creatinine estimate alone / Creatinine plus cystatin C / Timed urine clearance / Direct drug level
- *It depends on:* muscle mass, amputation or frailty, creatinine-based eGFR, steroid use, thyroid disease, drug toxicity risk
- *AI today:* Validated tools
- *Guidance to check:* NKF: estimating kidney function
- <sub>`medica-034`, reviewed by an AI specialist</sub>

**🟡 Cut an antibiotic dose now in new kidney injury, or keep full dose for the first days?**

- *When:* Dose and deliver
- *Options:* Full dose and recheck within a day or two / Reduce now / Switch to a drug not cleared by the kidney
- *It depends on:* creatinine trend, urine output, infection severity, drug safety margin, volume status, baseline kidney function
- *AI today:* Early research
- *Guidance to check:* FDA: antibiotic labels on kidney dosing
- *Also faced in:* [Critical care](critical-care.md), [Nephrology](nephrology.md)
- <sub>`medica-035`, reviewed by an AI specialist</sub>

**🟡 Pause metformin or an SGLT2 inhibitor during acute illness?**

- *When:* Monitor
- *Options:* Pause both / Pause only the drug at risk / Continue with daily checks
- *It depends on:* eGFR trend, lactate, eating and drinking, planned contrast scan or surgery, ketones, heart failure
- *AI today:* Early research
- *Guidance to check:* FDA: metformin and SGLT2 inhibitor labels; ADA: diabetes care in the hospital
- <sub>`medica-036`, reviewed by an AI specialist</sub>

**🟡 Stop a suspected kidney-toxic drug when creatinine rises in hospital?**

- *When:* Monitor
- *Options:* Substitute another drug / Continue at adjusted dose with daily tests / Stop without replacement
- *It depends on:* size and timing of the rise, drug started and level, other kidney-toxic drugs, volume status, urine sediment, how essential the drug is
- *AI today:* Early research
- *Guidance to check:* FDA: drug labels on kidney toxicity; ASHP: vancomycin therapeutic monitoring
- <sub>`medica-037`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Liver dosing</b> (2)</summary>

**🟡 Which pain reliever for moderate pain in a patient with cirrhosis?**

- *When:* Choose treatment
- *Options:* Acetaminophen at a lowered daily limit / Local or topical treatment / Low-dose short-acting opioid with a laxative
- *It depends on:* Child-Pugh class, past encephalopathy, ascites or varices, kidney function, alcohol use, bowel habit
- *AI today:* Early research
- *Guidance to check:* AASLD: palliative care and symptoms in decompensated cirrhosis
- <sub>`medica-038`, reviewed by an AI specialist</sub>

**🟡 Stop a suspected drug when liver enzymes rise on treatment?**

- *When:* Monitor
- *Options:* Continue and repeat tests soon / Stop and follow to recovery / Stop and refer urgently to hepatology
- *It depends on:* enzyme rise and pattern, bilirubin, INR, symptoms, time since drug started, viral hepatitis or alcohol
- *AI today:* Validated tools
- *Guidance to check:* ACG: drug-induced liver injury; FDA: drug-induced liver injury
- <sub>`medica-039`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Medication harm</b> (2)</summary>

**🟡 Query a daily methotrexate order before dispensing?**

- *When:* Dose and deliver
- *Options:* Hold and call the prescriber / Change to weekly after confirmation / Dispense for verified cancer treatment
- *It depends on:* reason for treatment, dose, weekly use at home, kidney function, blood counts, who wrote the order
- *AI today:* Early research
- *Guidance to check:* ISMP: targeted medication safety best practices; FDA: methotrexate label
- <sub>`medica-040`, reviewed by an AI specialist</sub>

**🔺 Give an antidote when an irritant drug leaks from a vein into the skin?**

- *When:* Monitor
- *Options:* Drug-specific antidote now / Stop, draw back and warm or cool / Urgent surgical review
- *It depends on:* drug and concentration, volume leaked, hours since leak, blisters or pale skin, limb circulation, central or small line
- *AI today:* Early research
- *Guidance to check:* Oncology Nursing Society and ASCO: antineoplastic extravasation; Infusion Nurses Society: infusion therapy standards
- <sub>`medica-041`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Medicines around surgery</b> (4)</summary>

**🔺 Postpone elective surgery when a GLP-1 drug was not held?**

- *When:* Choose treatment
- *Options:* Proceed as planned / Stomach ultrasound then decide / Proceed with full-stomach precautions / Postpone
- *It depends on:* current nausea or bloating, dose build-up phase, weekly or daily drug, other causes of slow stomach, liquid diet followed, urgency of surgery
- *AI today:* Early research
- *Guidance to check:* ASA: GLP-1 drugs before elective surgery
- <sub>`medica-042`, reviewed by an AI specialist</sub>

**🟡 Continue antiplatelet drugs through surgery in a patient with a coronary stent?**

- *When:* Choose treatment
- *Options:* Continue aspirin and pause the second drug / Continue both / Postpone surgery until the stent is older
- *It depends on:* months since stent, stent placed for heart attack or stable disease, bleeding risk of the operation, urgency of surgery, surgery in a closed space, cardiologist advice
- *AI today:* Early research
- *Guidance to check:* ACC/AHA: perioperative cardiovascular management for noncardiac surgery
- <sub>`medica-043`, reviewed by an AI specialist</sub>

**🟡 Stop an oral anticoagulant before surgery with or without heparin cover?**

- *When:* Choose treatment
- *Options:* Stop for a set interval without cover / Stop and cover with heparin / Continue through a minor procedure
- *It depends on:* bleeding risk of the operation, which anticoagulant, kidney function, mechanical heart valve, recent clot or stroke, spinal anesthesia planned
- *AI today:* Early research
- *Guidance to check:* CHEST: perioperative antithrombotic therapy
- <sub>`medica-063`, draft</sub>

**🟡 Give extra steroid cover at surgery to a patient on long-term steroids?**

- *When:* Dose and deliver
- *Options:* Usual daily dose only / Usual dose plus extra cover for the operation / Test adrenal function first when surgery can wait
- *It depends on:* steroid dose and months of use, size of the operation, steroids stopped within the past year, low blood pressure, known adrenal disease, able to take tablets
- *AI today:* Early research
- *Guidance to check:* Endocrine Society: glucocorticoid-induced adrenal insufficiency
- <sub>`medica-064`, draft</sub>

</details>

<details>
<summary><b>Older adult medicines</b> (1)</summary>

**🟡 Which medicine to cut first in an older adult with falls and many drugs?**

- *When:* Monitor
- *Options:* Taper a sedative first / Reduce a blood pressure drug first / Stop an anticholinergic first
- *It depends on:* sedatives, blood pressure on standing, anticholinergic load, original reason, withdrawal risk, goals and life expectancy
- *AI today:* Early research
- *Guidance to check:* AGS: Beers Criteria; CDC: STEADI fall prevention
- <sub>`medica-044`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Opioid safety</b> (5)</summary>

**🟡 Use continuous breathing monitoring for an inpatient starting strong opioids?**

- *When:* Prevent and screen
- *Options:* Scheduled nurse checks / Continuous oxygen monitor / Oxygen plus exhaled carbon dioxide monitor
- *It depends on:* age, sex, opioid-naive or not, sleep apnea, heart failure, other sedatives
- *AI today:* Validated tools
- *Guidance to check:* American Society for Pain Management Nursing: opioid-induced sedation and respiratory depression
- *Also faced in:* [Anesthesia and pain](anesthesia-and-pain.md)
- <sub>`medica-045`, reviewed by an AI specialist</sub>

**🟡 Allow a fentanyl patch or long-acting opioid, or first prove opioid tolerance?**

- *When:* Choose treatment
- *Options:* Short-acting opioid only / Long-acting after tolerance is verified / Non-opioid plan
- *It depends on:* daily opioid dose in the past week, acute or chronic pain, prescription monitoring record, kidney and liver function, sleep apnea, fever
- *AI today:* Early research
- *Guidance to check:* FDA: fentanyl transdermal label; ISMP: targeted medication safety best practices
- <sub>`medica-046`, reviewed by an AI specialist</sub>

**🟡 Give methadone tonight when the clinic dose cannot be confirmed?**

- *When:* Dose and deliver
- *Options:* Small dose tonight and confirm in the morning / Short-acting opioid for withdrawal or pain / Offer buprenorphine
- *It depends on:* last dose taken, withdrawal signs, sedation, QT interval, other sedatives, clinic opening time
- *AI today:* Early research
- *Guidance to check:* ASAM: treatment of opioid use disorder
- <sub>`medica-047`, reviewed by an AI specialist</sub>

**🔺 Give naloxone to a drowsy inpatient on opioids?**

- *When:* Monitor
- *Options:* Naloxone now with airway support / Hold opioid, stimulate and watch one to one / Support breathing and seek another cause
- *It depends on:* breathing rate and depth, how easily roused, oxygen and carbon dioxide, other sedatives, last dose and kidney function, long-term opioid use
- *AI today:* Early research
- *Guidance to check:* American Society for Pain Management Nursing: opioid-induced sedation and respiratory depression
- <sub>`medica-048`, reviewed by an AI specialist</sub>

**🟡 Switch from morphine to another opioid when kidney function falls?**

- *When:* Monitor
- *Options:* Lower dose with longer gaps / Switch to hydromorphone or fentanyl / Non-opioid or nerve block and taper
- *It depends on:* eGFR trend, drowsiness or jerking, current dose, pain control, dialysis, liver function
- *AI today:* Early research
- *Guidance to check:* FDA: morphine label; CDC: opioid prescribing for pain
- <sub>`medica-049`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Pregnancy and breastfeeding</b> (4)</summary>

**🔺 Change a harmful long-term drug on the day a pregnancy test is positive?**

- *When:* Choose treatment
- *Options:* Stop and switch today / Continue until urgent specialist advice / Stop without replacement
- *It depends on:* drug and dose, weeks of pregnancy, danger of stopping suddenly, safer alternative, past response, patient wishes
- *AI today:* Early research
- *Guidance to check:* FDA: pregnancy and lactation labeling
- <sub>`medica-050`, reviewed by an AI specialist</sub>

**🟡 Keep breastfeeding while taking a newly prescribed drug?**

- *When:* Choose treatment
- *Options:* Continue breastfeeding / Switch to a safer drug / Pump and discard for a set time
- *It depends on:* amount reaching milk, infant age and prematurity, infant illness, length of treatment, safer alternative, milk supply
- *AI today:* Early research
- *Guidance to check:* NIH: LactMed; AAP: breastfeeding and medicines
- <sub>`medica-051`, reviewed by an AI specialist</sub>

**🔺 Stop a magnesium infusion and give calcium when a pregnant patient becomes drowsy?**

- *When:* Monitor
- *Options:* Stop infusion, give calcium and support breathing / Stop infusion and check the level / Lower the rate when reflexes and breathing are normal
- *It depends on:* reflexes, breathing rate, urine output, creatinine, magnesium level, infusion rate and pump check
- *AI today:* Early research
- *Guidance to check:* ACOG: gestational hypertension and preeclampsia
- <sub>`medica-065`, draft</sub>

**🟡 Raise an antiseizure drug dose as pregnancy lowers the blood level?**

- *When:* Monitor
- *Options:* Raise the dose to hold the pre-pregnancy level / Keep the dose and recheck the level monthly / Refer to an epilepsy pregnancy clinic
- *It depends on:* which drug, level before pregnancy, current level, seizures or warning auras, weeks of pregnancy, side effects
- *AI today:* Early research
- *Guidance to check:* FDA: lamotrigine label; AAN: epilepsy in pregnancy
- <sub>`medica-066`, draft</sub>

</details>

<details>
<summary><b>Readmission risk</b> (2)</summary>

**🟡 Give a high-risk patient intensive follow-up in the first week home?**

- *When:* Hand over and follow up
- *Options:* Usual appointment / Call within days plus early clinic visit / Transitional care team with home visits
- *It depends on:* admissions in past year, length of stay, number of illnesses, hemoglobin and sodium at discharge, high-risk drugs, home support
- *AI today:* Validated tools
- *Guidance to check:* CMS: transitional care management; AHRQ: Re-Engineered Discharge
- <sub>`medica-052`, reviewed by an AI specialist</sub>

**🟡 Who acts on test results still pending at discharge?**

- *When:* Hand over and follow up
- *Options:* Hospital team keeps the task / Named clinic accepts it / Delay discharge for the result
- *It depends on:* what the result could change, expected date, harm of a missed result, clinic access, patient reachable, drug started on a guess
- *AI today:* Early research
- *Guidance to check:* AHRQ: Re-Engineered Discharge
- <sub>`medica-053`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Severe drug reaction</b> (2)</summary>

**🟡 Order an HLA gene test before starting carbamazepine or allopurinol?**

- *When:* Choose tests
- *Options:* Test and wait / Use a different drug / Start without testing when risk is low
- *It depends on:* which drug, family ancestry linked to the risk gene, past drug rash, kidney function, months already tolerated, urgency of treatment
- *AI today:* Early research
- *Guidance to check:* FDA: carbamazepine label; ACR (rheumatology): gout management
- *Also faced in:* [Dermatology](dermatology.md)
- <sub>`medica-054`, reviewed by an AI specialist</sub>

**🔺 Act on a new drug rash as a dangerous reaction needing urgent transfer?**

- *When:* Diagnose
- *Options:* Stop suspects and transfer to burn or specialist unit / Stop suspects and get same-day dermatology / Treat symptoms for a mild rash and recheck
- *It depends on:* blisters or skin pain, mouth or eye sores, fever, facial swelling, eosinophils and liver tests, weeks since drug started
- *AI today:* Early research
- *Guidance to check:* Society of Dermatology Hospitalists: Stevens-Johnson syndrome and toxic epidermal necrolysis
- <sub>`medica-055`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Ward deterioration</b> (2)</summary>

**🔺 Call the rapid response team for a ward patient whose risk score is rising?**

- *When:* Triage
- *Options:* Call the team now / Senior bedside review within minutes / Agree comfort-focused limits and treat symptoms
- *It depends on:* breathing rate trend, blood pressure and heart rate, oxygen need, alertness, nurse concern, treatment limits
- *AI today:* Authorized product, such as eCARTv5 Clinical Deterioration Suite
- *Guidance to check:* SCCM: recognizing deterioration outside the ICU
- <sub>`medica-056`, reviewed by an AI specialist</sub>

**🔺 Start sepsis treatment when a continuous monitor flags a patient nobody suspected?**

- *When:* Triage
- *Options:* Cultures and antibiotics now / Urgent bedside review and rapid tests first / Treat another cause and recheck
- *It depends on:* temperature, blood pressure, lactate, white cells, possible infection source, recent surgery or immune suppression
- *AI today:* Authorized product, such as Bayesian Health Sepsis Flagging Device
- *Guidance to check:* SCCM: Surviving Sepsis Campaign adult guidelines; CDC: hospital sepsis program
- <sub>`medica-057`, reviewed by an AI specialist</sub>

</details>

## Shared with other specialties

These decisions come up here too. Each is kept once, on the page of the specialty that usually makes it.

- Give an oral penicillin challenge without skin testing first? ([Allergy and immunology](allergy-and-immunology.md))
- Continue buprenorphine at full dose through major surgery? ([Anesthesia and pain](anesthesia-and-pain.md))
- Postpone elective surgery when an SGLT2 inhibitor was not stopped in time? ([Anesthesia and pain](anesthesia-and-pain.md))
- Continue, change or stop a QT-prolonging drug when the corrected QT interval lengthens? ([Cardiology](cardiology.md))
- Send the patient home with an opioid or non-opioid pain relief only? ([General surgery and trauma](general-surgery-and-trauma.md))
- Stop heparin and send antibody tests when platelets fall in hospital? ([Hematology and transfusion](hematology-and-transfusion.md))
- When to restart the anticoagulant after a major bleed? ([Hematology and transfusion](hematology-and-transfusion.md))
- Switch from intravenous to oral antibiotics today? ([Infectious disease](infectious-disease.md))
- Is fever with stiffness neuroleptic malignant syndrome, serotonin syndrome or infection? ([Psychiatry and addiction](psychiatry-and-addiction.md))
