# Nephrology

[← Gastroenterology and liver](gastroenterology-and-liver.md) · [All specialties](README.md) · [Endocrinology and diabetes →](endocrinology-and-diabetes.md)

[Studies, code and data for this specialty](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/library/landscape/specialties/nephrology.md)

**314 decisions across 48 clinical problems.** Open a problem to see its decisions, in order of care.

■ AI acts, a clinician checks samples: 3 · ● AI recommends, the clinician decides: 183 · ▲ AI informs, the clinician decides: 128

AI might help with 288 of these. The other 26 rest on human judgment.

> **Research only. No clinician has reviewed it. Never use it for patient care.** AI wrote it. Each decision says how far it has been checked.

<details>
<summary><b>Acid-base disorders</b> (8)</summary>

**Test for a rare acid when the anion gap is high but lactate and ketones are normal?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Urine organic acids for oxoproline / D-lactate level / Toxic alcohol levels / Treat as kidney failure
- *It depends on:* acetaminophen use, short bowel, osmolal gap, salicylate level, malnutrition or pregnancy, kidney function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`nephro-068`, checked by an AI acting as a specialist</sub>

**Is a second acid-base problem hidden behind this blood gas?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Treat as a single disorder / Test for a hidden gap acidosis / Look for added vomiting or lung problem
- *It depends on:* pH and carbon dioxide, bicarbonate, anion gap with albumin, chloride, vomiting or diuretic use, breathing effort
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`nephro-069`, checked by an AI acting as a specialist</sub>

**Is acidosis with a normal gap from diarrhea, saline or a kidney tubule problem?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Stop saline or treat diarrhea / Test for distal tubular disease / Look for low aldosterone / Look for proximal tubule damage
- *It depends on:* urine pH, urine ammonium or osmolal gap, potassium, stool losses, saline given, autoimmune disease or drugs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`nephro-070`, checked by an AI acting as a specialist</sub>

**Give saline, acetazolamide or neither for metabolic alkalosis from diuretics or vomiting?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Saline with potassium chloride / Acetazolamide / Replace potassium and lower the diuretic / Dialysis if kidneys have failed
- *It depends on:* volume status, urine chloride, potassium, heart failure, eGFR, carbon dioxide level or lung disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`nephro-071`, checked by an AI acting as a specialist</sub>

**Start oral alkali for chronic metabolic acidosis in kidney disease?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Fruit and vegetable diet / Sodium bicarbonate / No treatment and recheck
- *It depends on:* serum bicarbonate, eGFR, blood pressure and edema, heart failure, diet, potassium
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NKF: chronic kidney disease evaluation
- *Documents:* [KDIGO 2024 Clinical Practice Guideline for the Evaluation and Management of Chronic Kidney…](https://doi.org/10.1016/j.kint.2023.10.018) (2024); [KDOQI US Commentary on the KDIGO 2024 Clinical Practice Guideline for the Evaluation and…](https://ajkd.org/article/S0272-6386%2824%2900977-6/fulltext) (2024)
- <sub>`nephro-034`, checked by an AI acting as a specialist</sub>

**Treat a high anion gap acidosis as toxic alcohol poisoning before levels are back?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Give fomepizole now and send levels / Give fomepizole and arrange dialysis / Treat as ketoacidosis or lactic acidosis
- *It depends on:* osmolar gap, lactate and ketones, ingestion history, vision or mental status, kidney function, crystals in urine
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* EXTRIP: ethylene glycol poisoning; FDA: fomepizole label
- *Documents:* [Extracorporeal treatment for ethylene glycol poisoning: systematic review and recommendations…](https://doi.org/10.1186/s13054-022-04227-2) (2023)
- <sub>`nephro-032`, checked by an AI acting as a specialist</sub>

**Which alkali for distal renal tubular acidosis in an adult or child?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Potassium citrate / Sodium bicarbonate or citrate / Both together
- *It depends on:* potassium, urine citrate and stones, age and growth, eGFR, blood pressure, dose burden
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`nephro-072`, checked by an AI acting as a specialist</sub>

**Stop topiramate or add alkali when bicarbonate falls or stones form?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Lower or stop topiramate / Add potassium citrate / Continue and recheck
- *It depends on:* bicarbonate, symptoms, seizure or migraine control, stone history, growth in a child, pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: topiramate label
- <sub>`nephro-073`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Acute kidney injury</b> (27)</summary>

**Send a patient with a sudden creatinine rise on outpatient labs to the emergency department today?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Same-day emergency care / Repeat within 48 hours / Stop drugs and recheck in a week
- *It depends on:* creatinine change, potassium, urine output, volume status, recent drugs, symptoms
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* KDIGO: acute kidney injury
- *Documents:* [KDIGO 2026 Clinical Practice Guideline for Acute Kidney Injury (AKI) and Acute Kidney Disease…](https://kdigo.org/wp-content/uploads/2026/03/KDIGO-2026-AKI-AKD-Guideline-Public-Review-Draft-March-2026.pdf) (2026)
- <sub>`nephro-001`, checked by an AI acting as a specialist</sub>

**Biopsy the kidney when acute kidney injury stays unexplained after urine tests and ultrasound?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Biopsy now / Treat the likely cause and biopsy if no recovery / Repeat urine microscopy and blood tests first
- *It depends on:* urine microscopy, urine protein and blood, antibody and complement tests, bleeding risk, kidney size, creatinine trend
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* KDIGO: acute kidney injury
- *Documents:* [KDIGO 2026 Clinical Practice Guideline for Acute Kidney Injury (AKI) and Acute Kidney Disease…](https://kdigo.org/wp-content/uploads/2026/03/KDIGO-2026-AKI-AKD-Guideline-Public-Review-Draft-March-2026.pdf) (2026)
- <sub>`nephro-075`, checked by an AI acting as a specialist</sub>

**Order a kidney ultrasound today for new acute kidney injury, or skip it when the cause is clear?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Ultrasound today / Bladder scan first and treat the clear cause / Noncontrast CT
- *It depends on:* bladder scan volume, prostate or pelvic cancer, single kidney, stone history, response to fluids, urine output
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: kidney failure imaging
- <sub>`nephro-074`, checked by an AI acting as a specialist</sub>

**Place a urinary catheter to measure output in acute kidney injury, or measure without one?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Place a catheter with a removal date / Use an external collector / Weigh pads and measure voids / Scan the bladder first
- *It depends on:* bladder scan volume, shock or ICU care, able to use a bottle or toilet, skin breakdown, infection risk, confusion
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: Catheter-associated urinary tract infection prevention
- <sub>`nephro-300`, draft</sub>

**Blame the contrast when creatinine rises after a CT or angiogram, or look for another cause?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Watch and recheck creatinine / Look for low blood flow, drugs or infection / Look for cholesterol emboli after angiogram
- *It depends on:* timing of the rise, contrast route, low blood pressure or sepsis, other kidney-toxic drugs, skin changes or eosinophils, baseline eGFR
- *AI:* ● recommends. Today: early research
- *Guidance to check:* KDIGO: acute kidney injury; ACR: contrast media manual
- *Documents:* [KDIGO 2026 Clinical Practice Guideline for Acute Kidney Injury (AKI) and Acute Kidney Disease…](https://kdigo.org/wp-content/uploads/2026/03/KDIGO-2026-AKI-AKD-Guideline-Public-Review-Draft-March-2026.pdf) (2026)
- <sub>`nephro-076`, checked by an AI acting as a specialist</sub>

**Is acute kidney injury prerenal, intrinsic or obstructive?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Trial of fluids / Diuretics for congestion / Relieve obstruction / Work up intrinsic disease
- *It depends on:* volume status and congestion, urine microscopy, bladder scan or ultrasound, recent hypotension, nephrotoxic drugs, heart failure or cirrhosis
- *AI:* ● recommends. Today: early research
- *Guidance to check:* KDIGO: acute kidney injury
- *Documents:* [KDIGO 2026 Clinical Practice Guideline for Acute Kidney Injury (AKI) and Acute Kidney Disease…](https://kdigo.org/wp-content/uploads/2026/03/KDIGO-2026-AKI-AKD-Guideline-Public-Review-Draft-March-2026.pdf) (2026)
- <sub>`nephro-003`, checked by an AI acting as a specialist</sub>

**Which test to use to judge whether early acute kidney injury will worsen?**

- *When:* Risk and prognosis · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Furosemide stress test / Urine damage biomarker / Repeat creatinine and urine output only
- *It depends on:* injury stage, volume status, urine output, recent surgery or sepsis, baseline eGFR, prior loop diuretic use
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* KDIGO: acute kidney injury
- *Documents:* [KDIGO 2026 Clinical Practice Guideline for Acute Kidney Injury (AKI) and Acute Kidney Disease…](https://kdigo.org/wp-content/uploads/2026/03/KDIGO-2026-AKI-AKD-Guideline-Public-Review-Draft-March-2026.pdf) (2026)
- <sub>`nephro-077`, checked by an AI acting as a specialist</sub>

**Act when a computer model warns of coming acute kidney injury on the ward, or wait for creatinine?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Review drugs and fluids now and repeat tests within hours / Track urine output and repeat creatinine next day / Keep routine checks
- *It depends on:* predicted risk, baseline eGFR, recent surgery or sepsis, kidney-toxic drugs, blood pressure and volume status, urine output
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* KDIGO: acute kidney injury
- <sub>`nephro-255`, draft</sub>

**Place a tunneled dialysis catheter now, or expect recovery and keep the temporary one, after acute injury?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Keep the temporary catheter and review within days / Tunneled catheter now / Remove the catheter and watch off dialysis
- *It depends on:* weeks on dialysis, daily urine volume, baseline eGFR, bloodstream infection, bleeding risk, planned discharge date
- *AI:* ● recommends. Today: early research
- *Guidance to check:* KDIGO: acute kidney injury; NKF: vascular access
- *Documents:* [Predicting Renal Recovery After Dialysis-Requiring Acute Kidney Injury](https://doi.org/10.1016/j.ekir.2019.01.015) (2019)
- <sub>`nephro-256`, draft</sub>

**Add plasma exchange or high-cutoff dialysis to myeloma drugs for light chain kidney failure?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Myeloma drugs and supportive care alone / Add plasma exchange / Add high-cutoff dialysis
- *It depends on:* free light chain level, biopsy, dialysis need, time to first myeloma drug, high blood viscosity, bleeding risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IMWG: myeloma kidney disease; ASFA: therapeutic apheresis
- *Documents:* [Management of multiple myeloma-related renal impairment: recommendations from the…](https://doi.org/10.1016/s1470-2045%2823%2900223-1) (2023); [Guidelines on the Use of Therapeutic Apheresis in Clinical Practice-Evidence-Based Approach…](https://doi.org/10.1002/jca.70141) (2026)
- <sub>`nephro-078`, checked by an AI acting as a specialist</sub>

**Give a buffered fluid or saline to a dehydrated patient with acute kidney injury and high potassium?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Buffered crystalloid / Normal saline / Bicarbonate-based fluid
- *It depends on:* potassium and ECG, blood chloride and pH, head injury, volume status, urine output, liver failure
- *AI:* ● recommends. Today: early research
- *Guidance to check:* KDIGO: acute kidney injury
- *Documents:* [KDIGO 2026 Clinical Practice Guideline for Acute Kidney Injury (AKI) and Acute Kidney Disease…](https://kdigo.org/wp-content/uploads/2026/03/KDIGO-2026-AKI-AKD-Guideline-Public-Review-Draft-March-2026.pdf) (2026); [New Perspectives from the KDIGO AKI Guidelines: Diagnosis and prevention](https://kdigo.org/wp-content/uploads/2026/09/KDIGO-AKI-diagnosis-and-prevention-to-RRT-Final.pdf) (2026)
- <sub>`nephro-079`, checked by an AI acting as a specialist</sub>

**How hard to push fluids, and add bicarbonate, for muscle breakdown with rising creatinine?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* High-volume crystalloid to a urine output goal / Fluids with bicarbonate for acidic urine / Limit fluid and start dialysis for no urine or high potassium
- *It depends on:* creatine kinase level and trend, urine output, potassium and calcium, lung congestion or heart failure, compartment syndrome, cause such as crush or drug
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* EAST: rhabdomyolysis
- *Documents:* [Management of rhabdomyolysis: A practice management guideline from the Eastern Association for…](https://doi.org/10.1016/j.amjsurg.2021.11.022) (2022)
- <sub>`nephro-080`, checked by an AI acting as a specialist</sub>

**Offer dialysis for acute kidney injury to a very frail person or someone with advanced dementia?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Time-limited trial with a set review date / Medical treatment without dialysis / Full dialysis support / Comfort-focused care
- *It depends on:* prior wishes, frailty before illness, reversible cause, other organ failure, baseline kidney function, family understanding
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* Renal Physicians Association: shared decision-making in dialysis; KDIGO: acute kidney injury
- *Documents:* [KDIGO 2026 Clinical Practice Guideline for Acute Kidney Injury (AKI) and Acute Kidney Disease…](https://kdigo.org/wp-content/uploads/2026/03/KDIGO-2026-AKI-AKD-Guideline-Public-Review-Draft-March-2026.pdf) (2026)
- <sub>`nephro-081`, checked by an AI acting as a specialist</sub>

**Start kidney support early in a critically ill child with fluid overload and falling urine output?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Increase diuretics and limit fluid / Start continuous dialysis / Start peritoneal dialysis
- *It depends on:* percent fluid overload, urine output, breathing support, diuretic response, body weight, cause such as sepsis or heart surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* KDIGO: acute kidney injury
- *Documents:* [KDIGO 2026 Clinical Practice Guideline for Acute Kidney Injury (AKI) and Acute Kidney Disease…](https://kdigo.org/wp-content/uploads/2026/03/KDIGO-2026-AKI-AKD-Guideline-Public-Review-Draft-March-2026.pdf) (2026)
- <sub>`nephro-082`, checked by an AI acting as a specialist</sub>

**Start steroids for suspected drug-caused interstitial nephritis, or stop the drug and wait?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop the drug and watch / Biopsy first, then decide / Stop the drug and start steroids
- *It depends on:* days since the drug was stopped, creatinine trend, biopsy result, active infection, diabetes, suspected drug
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`nephro-083`, checked by an AI acting as a specialist</sub>

**Start urgent dialysis tonight or continue medical treatment?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Medical treatment and recheck in hours / Start intermittent dialysis now / Start continuous or peritoneal dialysis / No dialysis, in line with goals
- *It depends on:* potassium and ECG, acidosis, fluid overload, uremic symptoms, urine output trend, goals of care
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* KDIGO: acute kidney injury
- *Documents:* [KDIGO 2026 Clinical Practice Guideline for Acute Kidney Injury (AKI) and Acute Kidney Disease…](https://kdigo.org/wp-content/uploads/2026/03/KDIGO-2026-AKI-AKD-Guideline-Public-Review-Draft-March-2026.pdf) (2026)
- <sub>`nephro-004`, checked by an AI acting as a specialist</sub>

**Transfer tonight to a hospital with dialysis, or keep treating on site, when kidney failure worsens?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Transfer now with heart monitoring / Treat on site with a set recheck time / Bring a dialysis team to the patient / No transfer, in line with goals
- *It depends on:* potassium and ECG, lung fluid and oxygen need, urine output, acidosis, stability for travel and distance, goals of care
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* KDIGO: acute kidney injury
- <sub>`nephro-265`, draft</sub>

**Stop, reduce or continue intravenous acyclovir when creatinine rises during treatment?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Slow the infusion, give fluid and adjust the dose / Stop if herpes is unlikely / Switch to another antiviral
- *It depends on:* proven or suspected brain infection, creatinine trend, infusion speed, hydration, urine crystals, new confusion
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: acyclovir injection label
- <sub>`nephro-084`, checked by an AI acting as a specialist</sub>

**Which anticoagulant for the continuous dialysis circuit in ICU?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Regional citrate / Heparin / No anticoagulant with saline flushes
- *It depends on:* bleeding risk, liver failure and lactate, platelet count or past heparin reaction, filter life so far, ionized calcium monitoring on site, systemic anticoagulant already given
- *AI:* ● recommends. Today: early research
- *Guidance to check:* KDIGO: acute kidney injury
- *Documents:* [KDIGO 2026 Clinical Practice Guideline for Acute Kidney Injury (AKI) and Acute Kidney Disease…](https://kdigo.org/wp-content/uploads/2026/03/KDIGO-2026-AKI-AKD-Guideline-Public-Review-Draft-March-2026.pdf) (2026)
- *Also faced in:* [Critical care](critical-care.md)
- <sub>`nephro-085`, checked by an AI acting as a specialist</sub>

**How much fluid to replace when urine pours out after a urinary blockage is relieved?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Drink to thirst with frequent blood tests / Replace part of the urine loss by vein / Replace more by vein for low blood pressure
- *It depends on:* urine volume each hour, blood pressure and volume status, sodium and potassium, creatinine trend, thirst and alertness, fluid overload before drainage
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`nephro-273`, draft</sub>

**Continue diuresis when creatinine rises during treatment of acute heart failure?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue or intensify diuresis / Hold diuretic and reassess volume / Look for low output and support the heart / Add ultrafiltration
- *It depends on:* congestion on exam, urine output, size of creatinine rise, blood pressure and signs of low output, urine sodium, potassium
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: heart failure; KDIGO: acute kidney injury
- *Documents:* [KDIGO 2026 Clinical Practice Guideline for Acute Kidney Injury (AKI) and Acute Kidney Disease…](https://kdigo.org/wp-content/uploads/2026/03/KDIGO-2026-AKI-AKD-Guideline-Public-Review-Draft-March-2026.pdf) (2026); [New Perspectives from the KDIGO AKI Guidelines: Diagnosis and prevention](https://kdigo.org/wp-content/uploads/2026/09/KDIGO-AKI-diagnosis-and-prevention-to-RRT-Final.pdf) (2026)
- <sub>`nephro-036`, checked by an AI acting as a specialist</sub>

**Stop dialysis in a patient recovering from acute kidney injury?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue schedule / Hold next session and watch / Stop and remove catheter
- *It depends on:* urine output, pre-dialysis creatinine trend, measured creatinine clearance, fluid balance, potassium, diuretic response
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NKF: acute kidney injury
- *Documents:* [KDIGO 2026 Clinical Practice Guideline for Acute Kidney Injury (AKI) and Acute Kidney Disease…](https://kdigo.org/wp-content/uploads/2026/03/KDIGO-2026-AKI-AKD-Guideline-Public-Review-Draft-March-2026.pdf) (2026)
- <sub>`nephro-035`, checked by an AI acting as a specialist</sub>

**Which step next when checkpoint inhibitor nephritis does not improve on steroids?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Biopsy if not yet done / Add infliximab or mycophenolate / Stop other culprit drugs and extend steroids / Taper and accept partial recovery
- *It depends on:* biopsy result, weeks and dose of steroid, creatinine trend, infection, acid-suppressing drug or other culprit still taken, cancer plan
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO: immune-related adverse events; ADQI: checkpoint inhibitor kidney injury
- *Documents:* [Immune Checkpoint Inhibitor-Associated Acute Kidney Injury: A Report from the 34th Acute…](https://doi.org/10.1681/asn.0000001232) (2026); [Management of Immune-Related Adverse Events in Patients Treated With Immune Checkpoint…](https://doi.org/10.1200/jco.21.01440) (2021)
- <sub>`nephro-086`, checked by an AI acting as a specialist</sub>

**Book a kidney clinic visit after a hospital stay with acute kidney injury, or leave it to primary care?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Kidney clinic within weeks / Primary care blood and urine tests by three months / Kidney clinic only if tests stay abnormal
- *It depends on:* injury stage, creatinine at discharge, urine albumin, baseline eGFR, heart failure or diabetes, age
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* KDIGO: acute kidney injury
- *Documents:* [KDIGO 2026 Clinical Practice Guideline for Acute Kidney Injury (AKI) and Acute Kidney Disease…](https://kdigo.org/wp-content/uploads/2026/03/KDIGO-2026-AKI-AKD-Guideline-Public-Review-Draft-March-2026.pdf) (2026)
- <sub>`nephro-087`, checked by an AI acting as a specialist</sub>

**Restart the ACE inhibitor and diuretic at follow-up after acute kidney injury?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Restart one at a time / Delay and recheck labs / Stop permanently
- *It depends on:* creatinine recovery, potassium, blood pressure, heart failure, urine albumin, cause of the injury
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NKF: acute kidney injury; ACC/AHA: heart failure
- *Documents:* [KDIGO 2026 Clinical Practice Guideline for Acute Kidney Injury (AKI) and Acute Kidney Disease…](https://kdigo.org/wp-content/uploads/2026/03/KDIGO-2026-AKI-AKD-Guideline-Public-Review-Draft-March-2026.pdf) (2026)
- <sub>`nephro-005`, checked by an AI acting as a specialist</sub>

**Which outpatient dialysis plan for someone who leaves hospital still needing dialysis after acute injury?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Standard schedule with weekly recovery tests / Fewer or shorter sessions with close checks / Plan for permanent dialysis and access
- *It depends on:* urine output, pre-dialysis creatinine trend, baseline eGFR, low pressure during sessions, fluid gain, heart function
- *AI:* ● recommends. Today: early research
- *Guidance to check:* KDIGO: acute kidney injury; CMS: dialysis for acute kidney injury
- *Documents:* [KDIGO 2026 Clinical Practice Guideline for Acute Kidney Injury (AKI) and Acute Kidney Disease…](https://kdigo.org/wp-content/uploads/2026/03/KDIGO-2026-AKI-AKD-Guideline-Public-Review-Draft-March-2026.pdf) (2026)
- <sub>`nephro-088`, checked by an AI acting as a specialist</sub>

**Certify kidney failure as permanent on the Medicare form, or keep the acute injury label?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Certify permanent kidney failure / Keep the acute label and test recovery each week / Ask for a second kidney opinion
- *It depends on:* weeks on dialysis, urine output trend, kidney function before illness, biopsy findings, blood results between sessions
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CMS: End-stage renal disease medical evidence report
- <sub>`nephro-299`, draft</sub>

</details>

<details>
<summary><b>Anemia of kidney disease</b> (5)</summary>

**Give iron alone or add an erythropoiesis-stimulating agent for anemia in kidney disease?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Oral iron / Intravenous iron / Add stimulating agent / Investigate another cause
- *It depends on:* hemoglobin, ferritin, transferrin saturation, dialysis status, stroke or cancer history, symptoms
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NKF: anemia in chronic kidney disease; FDA: epoetin alfa label
- *Documents:* [KDOQI US Commentary on the KDIGO 2026 Clinical Practice Guideline for the Management of Anemia…](https://doi.org/10.1053/j.ajkd.2026.03.036) (2026); [KDIGO 2026 Clinical Practice Guideline for Anemia in Chronic Kidney Disease (CKD): a…](https://doi.org/10.1093/ndt/gfag014) (2026)
- <sub>`nephro-006`, checked by an AI acting as a specialist</sub>

**Transfuse a patient waiting for a kidney transplant, or raise hemoglobin another way?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Transfuse now for symptoms or bleeding / Iron and stimulating agent first / Transfuse with leukocyte-reduced blood and recheck antibodies
- *It depends on:* symptoms and heart disease, hemoglobin and rate of fall, active bleeding, antibody level, time to transplant, iron and agent response
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* KDIGO: anemia in chronic kidney disease
- *Documents:* [KDIGO 2026 Clinical Practice Guideline for Anemia in Chronic Kidney Disease (CKD): a…](https://doi.org/10.1093/ndt/gfag014) (2026); [Executive Summary of the KDIGO 2026 Clinical Practice Guideline for the Management of Anemia…](https://doi.org/10.1016/j.kint.2025.06.005) (2026)
- <sub>`nephro-089`, checked by an AI acting as a specialist</sub>

**Give vein iron on a fixed schedule or only when stores fall in a hemodialysis patient?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Fixed monthly iron with upper limits / Iron only when stores fall / Hold iron during infection or when stores are high
- *It depends on:* ferritin, transferrin saturation, active infection, stimulating agent dose, hemoglobin, past iron reaction
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NKF: anemia in chronic kidney disease; KDIGO: anemia in chronic kidney disease
- *Documents:* [KDOQI US Commentary on the KDIGO 2026 Clinical Practice Guideline for the Management of Anemia…](https://doi.org/10.1053/j.ajkd.2026.03.036) (2026); [KDIGO 2026 Clinical Practice Guideline for Anemia in Chronic Kidney Disease (CKD): a…](https://doi.org/10.1093/ndt/gfag014) (2026)
- <sub>`nephro-090`, checked by an AI acting as a specialist</sub>

**Stop the stimulating agent after a new stroke, clot or cancer diagnosis?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop during the acute illness and review later / Lower the dose and hemoglobin goal / Continue at the lowest dose / Stop and transfuse for symptoms
- *It depends on:* event type and date, cancer treated for cure or not, hemoglobin and symptoms, blood pressure, transfusion risk and transplant plans, iron stores
- *AI:* ● recommends. Today: early research
- *Guidance to check:* KDIGO: anemia in chronic kidney disease; FDA: epoetin alfa label
- *Documents:* [KDIGO 2026 Clinical Practice Guideline for Anemia in Chronic Kidney Disease (CKD): a…](https://doi.org/10.1093/ndt/gfag014) (2026); [Executive Summary of the KDIGO 2026 Clinical Practice Guideline for the Management of Anemia…](https://doi.org/10.1016/j.kint.2025.06.005) (2026)
- <sub>`nephro-091`, checked by an AI acting as a specialist</sub>

**Switch a dialysis patient who responds poorly to a stimulating agent to vadadustat?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Treat the cause and keep lowest agent dose / Time-limited trial of vadadustat / Accept lower hemoglobin / Transfuse for symptoms
- *It depends on:* months on dialysis, iron stores and inflammation, stimulating agent dose, stroke or clot or access thrombosis history, cancer or polycystic kidneys, liver tests
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NKF: anemia in chronic kidney disease; FDA: vadadustat label
- *Documents:* [KDOQI US Commentary on the KDIGO 2026 Clinical Practice Guideline for the Management of Anemia…](https://doi.org/10.1053/j.ajkd.2026.03.036) (2026); [KDIGO 2026 Clinical Practice Guideline for Anemia in Chronic Kidney Disease (CKD): a…](https://doi.org/10.1093/ndt/gfag014) (2026)
- <sub>`nephro-037`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Calcium, magnesium and phosphate disorders</b> (6)</summary>

**Which cause to act on when calcium is high in advanced kidney disease or on dialysis?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Stop calcium and active vitamin D / Lower dialysate calcium / Treat overactive parathyroid glands / Search for cancer or granuloma
- *It depends on:* parathyroid hormone, vitamin D drugs and calcium binders, vitamin D levels, immobility, protein electrophoresis, dialysate calcium
- *AI:* ● recommends. Today: early research
- *Guidance to check:* KDIGO: mineral and bone disorder
- *Documents:* [KDIGO 2017 Clinical Practice Guideline Update for the Diagnosis, Evaluation, Prevention, and…](https://doi.org/10.1016/j.kisu.2017.04.001) (2017); [Chronic kidney disease-mineral and bone disorder: conclusions from a Kidney Disease: Improving…](https://doi.org/10.1016/j.kint.2024.11.013) (2025)
- <sub>`nephro-092`, checked by an AI acting as a specialist</sub>

**Start dialysis for a very high magnesium level in kidney failure?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Calcium by vein and urgent dialysis / Stop magnesium, fluids and loop diuretic / Observe with repeat levels
- *It depends on:* magnesium level, reflexes and breathing, ECG and blood pressure, urine output, laxative or infusion source, calcium
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`nephro-093`, checked by an AI acting as a specialist</sub>

**Give calcium before bicarbonate when kidney failure brings both low calcium and acidosis?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Calcium first, then bicarbonate by separate line / Bicarbonate first / Dialysis to correct both
- *It depends on:* ionized calcium, pH, QT interval, cramps or seizures, phosphate, potassium
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`nephro-094`, checked by an AI acting as a specialist</sub>

**Give phosphate by vein or by mouth for a very low level in a patient with kidney disease?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Phosphate by mouth / Reduced dose by vein with repeat levels / Feed and watch without phosphate
- *It depends on:* phosphate level, breathing or muscle weakness, eGFR, calcium, refeeding, gut function
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`nephro-095`, checked by an AI acting as a specialist</sub>

**Stop the proton pump inhibitor when magnesium is low, or keep it and give magnesium?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Switch to another acid drug / Stop acid suppression / Continue with magnesium supplements
- *It depends on:* magnesium, calcium and potassium, bleeding or reflux risk, diuretic use, QT interval, urine magnesium
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: proton pump inhibitor safety communication
- <sub>`nephro-096`, checked by an AI acting as a specialist</sub>

**Which step when phosphate falls after an iron infusion?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch and repeat the level / Vitamin D with or without phosphate / Change iron product before the next infusion
- *It depends on:* iron product, phosphate and weeks since infusion, symptoms or bone pain, eGFR, vitamin D and parathyroid hormone, need for more iron
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: ferric carboxymaltose label
- *Documents:* [Evaluating the Risk of Hypophosphatemia with Ferric Carboxymaltose and the Recommended…](https://doi.org/10.3390/jcm14144861) (2025)
- <sub>`nephro-097`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Childhood nephrotic syndrome</b> (7)</summary>

**Treat belly pain and fever in a child with nephrotic syndrome as peritonitis before results?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Blood culture, belly tap and antibiotics now / Antibiotics now if tap would delay / Surgical review and imaging first / Watch closely if pain is mild without fever
- *It depends on:* fever, belly tenderness, swelling and fluid in belly, blood pressure and urine output, vaccines, steroid use
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* KDIGO: glomerular diseases
- *Documents:* [Executive summary of the KDIGO 2021 Guideline for the Management of Glomerular Diseases](https://doi.org/10.1016/j.kint.2021.05.015) (2021)
- <sub>`nephro-098`, checked by an AI acting as a specialist</sub>

**Order genetic testing before more immunosuppression in a child with steroid-resistant nephrotic syndrome?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Genetic testing and biopsy first / Start calcineurin inhibitor while testing / Supportive care only
- *It depends on:* age at onset, family history, weeks of steroids given, biopsy result, extra-renal features, eGFR
- *AI:* ● recommends. Today: early research
- *Guidance to check:* KDIGO: childhood nephrotic syndrome; NKF: childhood nephrotic syndrome
- *Documents:* [KDOQI US Commentary on the KDIGO 2025 Clinical Practice Guideline for the Management of…](https://doi.org/10.1053/j.ajkd.2025.10.006) (2026); [Executive summary of the KDIGO 2025 Clinical Practice Guideline for the Management of…](https://doi.org/10.1016/j.kint.2024.11.006) (2025)
- <sub>`nephro-038`, checked by an AI acting as a specialist</sub>

**Give albumin by vein to a child with severe swelling from nephrotic syndrome?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Salt restriction and wait for steroids / Diuretic alone when overfilled / Albumin with a diuretic / Albumin alone for low volume or shock
- *It depends on:* low volume signs, urine sodium, blood pressure, breathlessness, genital or skin breakdown, creatinine
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* KDIGO: glomerular diseases
- *Documents:* [Executive summary of the KDIGO 2021 Guideline for the Management of Glomerular Diseases](https://doi.org/10.1016/j.kint.2021.05.015) (2021)
- <sub>`nephro-099`, checked by an AI acting as a specialist</sub>

**Treat a child with first nephrotic syndrome with steroids without a kidney biopsy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Steroids without biopsy / Biopsy first / Genetic testing first
- *It depends on:* age, blood pressure, hematuria, complement levels, creatinine, family history
- *AI:* ● recommends. Today: early research
- *Guidance to check:* KDIGO: childhood nephrotic syndrome; NKF: childhood nephrotic syndrome
- *Documents:* [KDOQI US Commentary on the KDIGO 2025 Clinical Practice Guideline for the Management of…](https://doi.org/10.1053/j.ajkd.2025.10.006) (2026); [Executive summary of the KDIGO 2025 Clinical Practice Guideline for the Management of…](https://doi.org/10.1016/j.kint.2024.11.006) (2025)
- <sub>`nephro-007`, checked by an AI acting as a specialist</sub>

**Which steroid-sparing drug for a child with frequently relapsing nephrotic syndrome?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Mycophenolate / Rituximab or obinutuzumab / Calcineurin inhibitor / Cyclophosphamide
- *It depends on:* relapses per year, steroid toxicity, age, growth, adherence, prior drugs tried
- *AI:* ● recommends. Today: early research
- *Guidance to check:* KDIGO: childhood nephrotic syndrome; FDA: obinutuzumab label
- *Documents:* [KDOQI US Commentary on the KDIGO 2025 Clinical Practice Guideline for the Management of…](https://doi.org/10.1053/j.ajkd.2025.10.006) (2026); [Executive summary of the KDIGO 2025 Clinical Practice Guideline for the Management of…](https://doi.org/10.1016/j.kint.2024.11.006) (2025); [FDA Approves Obinutuzumab as First Therapy for Membranous Nephropathy](https://www.ajmc.com/view/fda-approves-obinutuzumab-as-first-therapy-for-membranous-nephropathy) (2026)
- <sub>`nephro-039`, checked by an AI acting as a specialist</sub>

**Give extra steroid at the start of a cold in a child whose nephrotic syndrome relapses?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* No change and test urine daily / Short daily low-dose steroid course / Start or raise a steroid-sparing drug instead
- *It depends on:* current steroid schedule, past relapses with infection, relapse rate, steroid harm so far, other drugs, family ability to test urine
- *AI:* ● recommends. Today: early research
- *Guidance to check:* KDIGO: childhood nephrotic syndrome; NKF: childhood nephrotic syndrome
- *Documents:* [KDOQI US Commentary on the KDIGO 2025 Clinical Practice Guideline for the Management of…](https://doi.org/10.1053/j.ajkd.2025.10.006) (2026)
- <sub>`nephro-100`, checked by an AI acting as a specialist</sub>

**Stop the first steroid course at 8 weeks or 12 weeks in a child with nephrotic syndrome?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Eight weeks / Twelve weeks / Biopsy or change drug if no remission
- *It depends on:* days to remission, age, behavior or growth effects, weight and blood pressure, family preference, chance of follow-up
- *AI:* ● recommends. Today: early research
- *Guidance to check:* KDIGO: childhood nephrotic syndrome; NKF: childhood nephrotic syndrome
- *Documents:* [KDOQI US Commentary on the KDIGO 2025 Clinical Practice Guideline for the Management of…](https://doi.org/10.1053/j.ajkd.2025.10.006) (2026)
- <sub>`nephro-101`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Chronic kidney disease</b> (21)</summary>

**Give hepatitis B vaccine now, before a patient with falling eGFR reaches dialysis?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Vaccinate now and check the antibody response / Test immunity first and vaccinate only if not immune / Wait until dialysis starts
- *It depends on:* hepatitis B antibody and antigen, eGFR trend, expected dialysis date, past vaccine doses, immune-suppressing drugs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: hepatitis B vaccination
- <sub>`nephro-102`, checked by an AI acting as a specialist</sub>

**Screen an adult without symptoms for kidney disease with eGFR and urine albumin?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Test both now / Test eGFR only / Do not screen
- *It depends on:* diabetes, hypertension, age, family history of kidney failure, cardiovascular disease, nephrotoxic drug exposure
- *AI:* ■ acts. Today: validated tools
- *Guidance to check:* VA/DoD: chronic kidney disease; ADA: chronic kidney disease in diabetes
- *Documents:* [KDIGO 2024 Clinical Practice Guideline for the Evaluation and Management of Chronic Kidney…](https://doi.org/10.1016/j.kint.2023.10.018) (2024); [KDOQI US Commentary on the KDIGO 2024 Clinical Practice Guideline for the Evaluation and…](https://ajkd.org/article/S0272-6386%2824%2900977-6/fulltext) (2024)
- <sub>`nephro-008`, checked by an AI acting as a specialist</sub>

**Who gets the next new-patient kidney clinic slot?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Book by predicted kidney failure risk / Call the referrer and see within days / Answer by e-consult / Book the routine list
- *It depends on:* predicted kidney failure risk, speed of eGFR fall, blood and protein in urine, potassium, pregnancy, days already waiting
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* KDIGO: Chronic kidney disease
- <sub>`nephro-308`, draft</sub>

**Does an eGFR of 50 in an older adult with normal urine albumin represent true kidney disease?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Label as chronic kidney disease / Confirm with cystatin C / Repeat before labeling
- *It depends on:* age, muscle mass, cystatin C result, duration over 3 months, urine albumin, kidney imaging
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* NKF: chronic kidney disease evaluation; VA/DoD: chronic kidney disease
- *Documents:* [KDIGO 2024 Clinical Practice Guideline for the Evaluation and Management of Chronic Kidney…](https://doi.org/10.1016/j.kint.2023.10.018) (2024)
- <sub>`nephro-009`, checked by an AI acting as a specialist</sub>

**Begin dialysis teaching and access planning now from a kidney failure risk score, or wait?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Refer for teaching and access planning now / Refer for transplant first and plan access later / Recheck the score in clinic / Discuss care without dialysis
- *It depends on:* kidney failure risk score, eGFR trend, urine albumin, age and frailty, heart disease, treatment preference
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* NKF: chronic kidney disease evaluation
- *Documents:* [KDIGO 2024 Clinical Practice Guideline for the Evaluation and Management of Chronic Kidney…](https://doi.org/10.1016/j.kint.2023.10.018) (2024); [KDOQI US Commentary on the KDIGO 2024 Clinical Practice Guideline for the Evaluation and…](https://ajkd.org/article/S0272-6386%2824%2900977-6/fulltext) (2024)
- <sub>`nephro-103`, checked by an AI acting as a specialist</sub>

**Is this adult with type 2 diabetes and early kidney disease at high risk of progressive kidney decline?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Usual follow-up / Intensify drug therapy / Refer to nephrology
- *It depends on:* eGFR, urine albumin, A1c, plasma biomarker panel result, eGFR slope, blood pressure
- *AI:* ● recommends. Today: authorized product, such as KidneyIntelX.dkd
- *Guidance to check:* VA/DoD: chronic kidney disease; ADA: chronic kidney disease in diabetes
- *Documents:* [2025 U.S. Department of Veterans Affairs and U.S. Department of Defense Clinical Practice…](https://doi.org/10.7326/annals-25-03499) (2026)
- <sub>`nephro-010`, checked by an AI acting as a specialist</sub>

**Plan for dialysis, or put other illness first, when death is likelier than kidney failure?**

- *When:* Risk and prognosis · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Prepare for dialysis or transplant / Center care on heart health, symptoms and goals with kidney checks / Do both and review each year
- *It depends on:* predicted risk of kidney failure, predicted risk of death, age and frailty, heart disease or cancer, eGFR trend and urine albumin, patient goals
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* NKF: chronic kidney disease evaluation; ASN: conservative kidney management
- *Documents:* [KDIGO 2024 Clinical Practice Guideline for the Evaluation and Management of Chronic Kidney…](https://doi.org/10.1016/j.kint.2023.10.018) (2024); [Predicting the risks of kidney failure and death in adults with moderate to severe chronic…](https://doi.org/10.1136/bmj-2023-078063) (2024)
- <sub>`nephro-257`, draft</sub>

**Go ahead with heart surgery that may tip advanced kidney disease into dialysis?**

- *When:* Risk and prognosis · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Operate with a dialysis plan agreed beforehand / Choose a less invasive procedure or drugs / Delay to improve kidney and fluid state / Care without surgery
- *It depends on:* eGFR and urine albumin, type and urgency of surgery, heart function, diabetes, transplant or dialysis plans, patient goals
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* Local policy
- *Documents:* [Predicting acute kidney injury after cardiac surgery: a systematic review](https://doi.org/10.1016/j.athoracsur.2011.09.010) (2012)
- <sub>`nephro-258`, draft</sub>

**Add a second kidney drug to the ACE inhibitor for urine albumin in type 1 diabetes?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Optimize ACE inhibitor dose and glucose only / Add finerenone / Add an SGLT2 inhibitor with ketone monitoring
- *It depends on:* urine albumin, eGFR, potassium, past ketoacidosis, glucose control, pregnancy plans
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: chronic kidney disease in diabetes; FDA: finerenone label
- <sub>`nephro-104`, checked by an AI acting as a specialist</sub>

**Advise a lower-protein diet in advanced kidney disease?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Moderate protein limit with a dietitian / Very low protein diet with ketoacid supplements / No limit and protect nutrition
- *It depends on:* eGFR and rate of decline, weight loss or frailty, serum albumin, diabetes, current protein intake, access to a dietitian
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NKF: chronic kidney disease evaluation; Academy of Nutrition and Dietetics: nutrition in chronic kidney disease
- *Documents:* [KDIGO 2024 Clinical Practice Guideline for the Evaluation and Management of Chronic Kidney…](https://doi.org/10.1016/j.kint.2023.10.018) (2024); [KDOQI US Commentary on the KDIGO 2024 Clinical Practice Guideline for the Evaluation and…](https://ajkd.org/article/S0272-6386%2824%2900977-6/fulltext) (2024); [KDOQI Clinical Practice Guideline for Nutrition in CKD: 2020 Update](https://doi.org/10.1053/j.ajkd.2020.05.006) (2020)
- <sub>`nephro-105`, checked by an AI acting as a specialist</sub>

**Intensify blood pressure drugs to a systolic target under 120 in an adult with kidney disease?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Intensify to under 120 / Hold at under 130 / Relax target
- *It depends on:* standardized office or home readings, age and frailty, falls or orthostatic drop, urine albumin, diabetes, eGFR
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: high blood pressure; NKF: blood pressure in chronic kidney disease
- *Documents:* [2025 AHA/ACC/AANP/AAPA/ABC/ACCP/ACPM/AGS/AMA/ASPC/NMA/PCNA/SGIM Guideline for the Prevention,…](https://doi.org/10.1161/cir.0000000000001356) (2025); [KDOQI Commentary on the 2025 AHA/ACC Guideline for the Prevention, Detection, Evaluation, and…](https://doi.org/10.1053/j.ajkd.2026.07.006) (2026)
- <sub>`nephro-041`, checked by an AI acting as a specialist</sub>

**Offer a GLP-1 drug or weight-loss surgery to protect the kidneys in obesity without diabetes?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Diet and activity program first / Start semaglutide or tirzepatide / Refer for weight-loss surgery
- *It depends on:* body mass index, urine albumin, eGFR, heart disease, muscle loss or frailty, transplant weight limit
- *AI:* ● recommends. Today: early research
- *Guidance to check:* KDIGO: obesity and chronic kidney disease
- *Documents:* [The relationship between obesity and chronic kidney disease: conclusions from a Kidney…](https://doi.org/10.1016/j.kint.2025.09.019) (2026)
- <sub>`nephro-106`, checked by an AI acting as a specialist</sub>

**Start a statin in an adult with kidney disease not on dialysis, whatever the LDL cholesterol?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start a statin / Decide from a heart risk score / Start a statin plus ezetimibe / No statin
- *It depends on:* age, eGFR, urine albumin, diabetes, past heart attack or stroke, muscle symptoms or drug interactions
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* NKF: chronic kidney disease evaluation; ACC/AHA: blood cholesterol
- *Documents:* [KDIGO 2024 Clinical Practice Guideline for the Evaluation and Management of Chronic Kidney…](https://doi.org/10.1016/j.kint.2023.10.018) (2024)
- <sub>`nephro-107`, checked by an AI acting as a specialist</sub>

**Start an SGLT2 inhibitor in kidney disease without diabetes?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start now / Start after ACE inhibitor or ARB is optimized / Do not start
- *It depends on:* eGFR, urine albumin, heart failure, polycystic disease or recent immune-suppressing drugs, genital infection history, volume status
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NKF: chronic kidney disease evaluation; FDA: dapagliflozin label
- *Documents:* [KDIGO 2024 Clinical Practice Guideline for the Evaluation and Management of Chronic Kidney…](https://doi.org/10.1016/j.kint.2023.10.018) (2024); [KDOQI US Commentary on the KDIGO 2024 Clinical Practice Guideline for the Evaluation and…](https://ajkd.org/article/S0272-6386%2824%2900977-6/fulltext) (2024)
- <sub>`nephro-011`, checked by an AI acting as a specialist</sub>

**Which drug to add for type 2 diabetes with albuminuria despite an SGLT2 inhibitor and ACE inhibitor?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Add finerenone / Add semaglutide / Add both / Optimize current drugs and recheck
- *It depends on:* urine albumin, eGFR, potassium, A1c, body weight, heart failure or vascular disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: chronic kidney disease in diabetes; FDA: semaglutide label
- *Documents:* [Diabetes Management in Chronic Kidney Disease: Synopsis of the KDIGO 2022 Clinical Practice…](https://doi.org/10.7326/m22-2904) (2023); [GLP-1 receptor agonists and other incretin mimetics for diabetes and chronic kidney disease-a…](https://doi.org/10.1016/j.kint.2024.12.019) (2025)
- <sub>`nephro-040`, checked by an AI acting as a specialist</sub>

**Which next drug for resistant high blood pressure when eGFR is under 30?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Add chlorthalidone or strengthen the loop diuretic / Add spironolactone with a potassium binder / Add aprocitentan / Look for artery narrowing or a hormone cause first
- *It depends on:* home blood pressure, adherence, edema, potassium, current diuretic, sodium intake
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: high blood pressure; FDA: aprocitentan label
- *Documents:* [2025 AHA/ACC/AANP/AAPA/ABC/ACCP/ACPM/AGS/AMA/ASPC/NMA/PCNA/SGIM Guideline for the Prevention,…](https://doi.org/10.1161/cir.0000000000001356) (2025); [KDOQI Commentary on the 2025 AHA/ACC Guideline for the Prevention, Detection, Evaluation, and…](https://doi.org/10.1053/j.ajkd.2026.07.006) (2026)
- <sub>`nephro-108`, checked by an AI acting as a specialist</sub>

**Continue the ACE inhibitor or ARB once eGFR has fallen below 30?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue and monitor / Continue and add a potassium binder / Lower the dose / Stop and use another blood pressure drug
- *It depends on:* potassium, blood pressure, speed of eGFR decline, urine albumin, heart failure, recent acute illness
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NKF: chronic kidney disease evaluation
- *Documents:* [KDIGO 2024 Clinical Practice Guideline for the Evaluation and Management of Chronic Kidney…](https://doi.org/10.1016/j.kint.2023.10.018) (2024); [KDOQI US Commentary on the KDIGO 2024 Clinical Practice Guideline for the Evaluation and…](https://ajkd.org/article/S0272-6386%2824%2900977-6/fulltext) (2024)
- <sub>`nephro-109`, checked by an AI acting as a specialist</sub>

**Continue the SGLT2 inhibitor when eGFR falls below 20?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue until dialysis or transplant / Pause for acute illness then restart / Stop now
- *It depends on:* eGFR trend, urine albumin, heart failure, volume status, genital infection or ketoacidosis history, dialysis date
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NKF: chronic kidney disease evaluation; ADA: chronic kidney disease in diabetes
- *Documents:* [KDIGO 2024 Clinical Practice Guideline for the Evaluation and Management of Chronic Kidney…](https://doi.org/10.1016/j.kint.2023.10.018) (2024); [KDOQI US Commentary on the KDIGO 2024 Clinical Practice Guideline for the Evaluation and…](https://ajkd.org/article/S0272-6386%2824%2900977-6/fulltext) (2024)
- <sub>`nephro-110`, checked by an AI acting as a specialist</sub>

**Cut back kidney-protecting drugs in a frail older adult with falls and stable kidney disease?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Keep all drugs / Relax the blood pressure goal and drop one drug / Stop drugs whose benefit would come too late
- *It depends on:* falls and standing blood pressure, life expectancy, urine albumin, eGFR trend, heart failure, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: high blood pressure; VA/DoD: chronic kidney disease
- <sub>`nephro-111`, checked by an AI acting as a specialist</sub>

**Recheck potassium within one week or within four after raising an ACE inhibitor in kidney disease?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Recheck within a week / Recheck in two to four weeks / Recheck before raising the dose at all
- *It depends on:* current potassium, eGFR, other drugs that raise potassium, size of the dose change, recent illness, age
- *AI:* ● recommends. Today: early research
- *Guidance to check:* KDIGO: Chronic kidney disease
- *Documents:* [KDIGO 2024 Clinical Practice Guideline for the Evaluation and Management of Chronic Kidney…](https://doi.org/10.1016/j.kint.2023.10.018) (2024)
- <sub>`nephro-307`, draft</sub>

**Phone, mail a lab order or wait for the next visit when a repeat eGFR was never done?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Mail or message a lab order / Phone and book the test / Add it to a visit already booked soon
- *It depends on:* first eGFR and its fall, urine albumin known, diabetes or high blood pressure, next visit date, earlier messages unread
- *AI:* ■ acts. Today: early research
- *Guidance to check:* KDIGO: Chronic kidney disease
- <sub>`nephro-309`, draft</sub>

</details>

<details>
<summary><b>Continuous dialysis</b> (2)</summary>

**Stop continuous dialysis now for a scan, time it with the next filter change or test at the bedside?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Return the blood and go now / Go at the next planned filter change / Do a bedside test instead
- *It depends on:* urgency of the scan, filter age, potassium and acid level, vasopressor dose, bedside test available, staff for the trip
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* Local policy
- <sub>`nephro-301`, draft</sub>

**Give phosphate or change the dialysis fluid when phosphate falls on continuous dialysis?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Give phosphate by vein / Give phosphate by feeding tube / Change to fluid containing phosphate / Lower the dialysis dose
- *It depends on:* phosphate level and trend, dialysis dose, calcium, breathing weakness, feeding started, fluids stocked
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`nephro-302`, draft</sub>

</details>

<details>
<summary><b>Dialysis</b> (12)</summary>

**Which emergency to treat first when a patient suddenly cannot breathe on dialysis?**

- *When:* Triage · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Stop, do not return blood and treat as anaphylaxis / Clamp lines, lay on left side and give oxygen for air embolism / Treat as heart attack or tamponade
- *It depends on:* minutes since start, new dialyzer or drug given, air seen in the lines, hives or wheeze, chest pain and ECG, blood pressure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`nephro-112`, checked by an AI acting as a specialist</sub>

**Isolate a dialysis patient whose hepatitis B surface antigen test turns positive?**

- *When:* Diagnose · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Separate room and machine now while confirming / Repeat tests after a recent vaccine dose / Confirmed infection: stay isolated and test other patients
- *It depends on:* hepatitis B vaccine in recent weeks, core antibody, hepatitis B DNA, liver enzymes, past test results, exposure in the unit
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: hepatitis B in hemodialysis units
- <sub>`nephro-113`, checked by an AI acting as a specialist</sub>

**Move a stable patient from high-flux hemodialysis to hemodiafiltration or an expanded dialyzer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stay on high-flux hemodialysis / Hemodiafiltration / Medium cutoff dialyzer / Transplant or longer sessions instead
- *It depends on:* access blood flow, expected survival, remaining urine output, heart disease, drops in pressure, machine and water quality at the unit
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: hemodiafiltration device clearance
- *Documents:* [Hemodiafiltration poised to set new standard of care for US dialysis](https://www.healio.com/news/nephrology/20250903/hemodiafiltration-poised-to-set-new-standard-of-care-for-us-dialysis) (2025); [Q&amp;A: Recent FDA approval prompts expansion of medium cutoff dialyzers](https://www.healio.com/news/nephrology/20260924/qa-recent-fda-approval-prompts-expansion-of-medium-cutoff-dialyzers) (2026)
- <sub>`nephro-114`, checked by an AI acting as a specialist</sub>

**Start apixaban, warfarin or no anticoagulant for atrial fibrillation in a patient on dialysis?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Apixaban / No anticoagulant / Warfarin / Refer for appendage closure
- *It depends on:* stroke history, bleeding history, falls, calciphylaxis risk, access bleeding, patient preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: atrial fibrillation
- *Documents:* [2023 ACC/AHA/ACCP/HRS Guideline for the Diagnosis and Management of Atrial Fibrillation: A…](https://doi.org/10.1161/cir.0000000000001193) (2024)
- <sub>`nephro-042`, checked by an AI acting as a specialist</sub>

**Give full, low-dose or no heparin during dialysis when bleeding risk is raised?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Usual heparin / Low-dose heparin / No heparin with saline flushes / Citrate or a non-heparin drug
- *It depends on:* recent bleed or surgery and its site, platelets, past heparin-induced low platelets, other blood thinners, clotted circuits, planned procedure
- *AI:* ● recommends. Today: early research
- *Guidance to check:* KDIGO: anticoagulation for dialysis in acute kidney injury; FDA: heparin label
- <sub>`nephro-115`, checked by an AI acting as a specialist</sub>

**How gentle to make the first dialysis session when urea is very high?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Short, slow first sessions on consecutive days / Standard session for urgent potassium or fluid / Continuous dialysis in ICU
- *It depends on:* urea level, sodium, age, seizures or brain injury, time urea has been high, potassium and fluid urgency
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`nephro-116`, checked by an AI acting as a specialist</sub>

**Lengthen, add or keep sessions when a dialysis patient gains too much fluid?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Longer session / Extra weekly session / Cut salt and dialysate sodium with the same schedule / Move to home or peritoneal dialysis
- *It depends on:* fluid removal rate for body weight, drops in pressure, cramps, heart failure, salt intake and dialysate sodium, willingness to stay longer
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NKF: hemodialysis adequacy
- *Documents:* [KDOQI Clinical Practice Guideline for Hemodialysis Adequacy: 2015 update](https://doi.org/10.1053/j.ajkd.2015.07.015) (2015)
- <sub>`nephro-117`, checked by an AI acting as a specialist</sub>

**Raise the target dry weight after repeated low blood pressure during dialysis?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Keep target and cool dialysate / Raise target / Longer or more frequent sessions / Move blood pressure drugs or add midodrine
- *It depends on:* pre- and post-dialysis blood pressure, weight gain between sessions, edema and lung ultrasound, timing of blood pressure drugs, heart function, cramps
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NKF: hemodialysis adequacy
- *Documents:* [KDOQI Clinical Practice Guideline for Hemodialysis Adequacy: 2015 update](https://doi.org/10.1053/j.ajkd.2015.07.015) (2015)
- <sub>`nephro-012`, checked by an AI acting as a specialist</sub>

**Which dialysate potassium for a patient at risk of heart rhythm problems?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Keep the standard bath / Raise bath potassium and recheck / Raise it and add a binder / Lower the bath with ECG monitoring for very high potassium
- *It depends on:* potassium before dialysis, days since last session, heart disease or QT interval, digoxin, diet and binder use, dialysate calcium and bicarbonate
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* KDIGO: potassium management in kidney disease
- *Documents:* [Potassium homeostasis and management of dyskalemia in kidney diseases: conclusions from a…](https://doi.org/10.1016/j.kint.2019.09.018) (2020)
- <sub>`nephro-118`, checked by an AI acting as a specialist</sub>

**What to change first when measured hemodialysis dose stays below target?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Check access and needle placement / Lengthen the session / Add a weekly session / Accept with good urine clearance and no symptoms
- *It depends on:* clearance trend, access flow and recirculation, session time actually delivered, body size, remaining urine clearance, symptoms
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NKF: hemodialysis adequacy
- *Documents:* [KDOQI Clinical Practice Guideline for Hemodialysis Adequacy: 2015 update](https://doi.org/10.1053/j.ajkd.2015.07.015) (2015)
- <sub>`nephro-119`, checked by an AI acting as a specialist</sub>

**Lower the target weight, or add a drug, for high blood pressure between dialysis sessions?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Lower the target weight in small steps / Longer sessions with less salt and dialysate sodium / Add or retime a blood pressure drug
- *It depends on:* home blood pressure, edema or lung ultrasound, weight gain between sessions, cramps or drops in pressure, dialysate sodium, timing of current drugs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NKF: hemodialysis adequacy
- *Documents:* [KDOQI Clinical Practice Guideline for Hemodialysis Adequacy: 2015 update](https://doi.org/10.1053/j.ajkd.2015.07.015) (2015)
- <sub>`nephro-274`, draft</sub>

**Lower the target weight at the first dialysis session after a hospital stay?**

- *When:* Hand over and follow up · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Lower it in small steps from the first session / Keep it and reassess within a week / Raise it after fluid loss or weight regain
- *It depends on:* weight before and after the stay, appetite and serum albumin, edema or lung ultrasound, blood pressure, drugs changed in hospital, days in hospital
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NKF: hemodialysis adequacy
- <sub>`nephro-277`, draft</sub>

</details>

<details>
<summary><b>Dialysis access</b> (9)</summary>

**Create a fistula, graft or tunneled catheter for planned hemodialysis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Fistula / Graft / Tunneled catheter / Peritoneal dialysis catheter
- *It depends on:* life expectancy, vein quality, heart failure, time to dialysis, prior access, patient preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NKF: vascular access; SVS: hemodialysis access
- *Documents:* [KDOQI Clinical Practice Guideline for Vascular Access: 2019 Update](https://doi.org/10.1053/j.ajkd.2019.12.001) (2020)
- *Also faced in:* [Heart, chest and vascular surgery](heart-chest-and-vascular-surgery.md)
- <sub>`nephro-013`, checked by an AI acting as a specialist</sub>

**Reduce, close or keep a high-flow fistula when heart failure worsens?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Remove fluid and watch / Narrow the fistula / Close it and use a graft, catheter or peritoneal dialysis / Close it after stable transplant
- *It depends on:* fistula flow and share of cardiac output, heart scan, lung pressure, response to lower dry weight, other access options, working transplant
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NKF: vascular access
- *Documents:* [KDOQI Clinical Practice Guideline for Vascular Access: 2019 Update](https://doi.org/10.1053/j.ajkd.2019.12.001) (2020)
- <sub>`nephro-120`, checked by an AI acting as a specialist</sub>

**Remove all, part or none of an infected dialysis graft?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Antibiotics and total removal / Antibiotics and partial removal with bypass / Antibiotics alone with early recheck
- *It depends on:* sepsis or bleeding, organism, length of graft infected, wound or exposed graft, other access sites, weeks since surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NKF: vascular access
- *Documents:* [KDOQI Clinical Practice Guideline for Vascular Access: 2019 Update](https://doi.org/10.1053/j.ajkd.2019.12.001) (2020)
- <sub>`nephro-121`, checked by an AI acting as a specialist</sub>

**Remove the tunneled dialysis catheter for bloodstream infection or treat through it?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Exchange over a wire with antibiotics / Remove and replace later / Keep with antibiotic lock
- *It depends on:* organism, sepsis severity, exit or tunnel infection, other access options, fever after 72 hours, metastatic infection
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: intravascular catheter infection; NKF: vascular access
- *Documents:* [KDOQI Clinical Practice Guideline for Vascular Access: 2019 Update](https://doi.org/10.1053/j.ajkd.2019.12.001) (2020)
- <sub>`nephro-043`, checked by an AI acting as a specialist</sub>

**What to try first when a tunneled dialysis catheter will not flow?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Reposition, flush and swap lines / Clot-dissolving drug in the catheter / Exchange the catheter and open the sheath / Move to another access
- *It depends on:* days since placement, kink or tip position on X-ray, flow and pressures, bleeding risk, urgency of dialysis, past clot-dissolving use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NKF: vascular access
- *Documents:* [KDOQI Clinical Practice Guideline for Vascular Access: 2019 Update](https://doi.org/10.1053/j.ajkd.2019.12.001) (2020)
- <sub>`nephro-122`, checked by an AI acting as a specialist</sub>

**Which solution to lock in a dialysis catheter between sessions?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Heparin / Citrate / Taurolidine with heparin / Weekly clot-dissolving drug with heparin on other days
- *It depends on:* past bloodstream infections, unit infection rate, clotting history, heparin allergy or low platelets, months catheter is needed, cost and coverage
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NKF: vascular access; FDA: taurolidine and heparin label
- *Documents:* [FDA approves new drug under special pathway for patients receiving hemodialysis](https://www.fda.gov/drugs/news-events-human-drugs/fda-approves-new-drug-under-special-pathway-patients-receiving-hemodialysis)
- <sub>`nephro-123`, checked by an AI acting as a specialist</sub>

**Put needles in this new fistula for the first time today, or wait?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Use the fistula with small needles / Use the catheter and examine again next week / Send for ultrasound first
- *It depends on:* weeks since surgery, vein width and depth, strength of the thrill, arm swelling, whether a working catheter is in place
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NKF-KDOQI: Vascular access
- *Documents:* [KDOQI Clinical Practice Guideline for Vascular Access: 2019 Update](https://doi.org/10.1053/j.ajkd.2019.12.001) (2020)
- <sub>`nephro-281`, draft</sub>

**Which step next when a dialysis needle goes through the fistula and the arm swells?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Press, cool and rest the arm, and reschedule / Place a needle well away from the swelling / Use a catheter today / Send for urgent surgical review
- *It depends on:* size and growth of swelling, heparin already given, how urgent dialysis is, hand color and feeling, other access available
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* NKF-KDOQI: Vascular access
- *Documents:* [KDOQI Clinical Practice Guideline for Vascular Access: 2019 Update](https://doi.org/10.1053/j.ajkd.2019.12.001) (2020)
- <sub>`nephro-282`, draft</sub>

**Remove the tunneled dialysis catheter now that the fistula is in use, or keep it longer?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Remove it this week / Keep it for a few more sessions / Image the fistula before removal
- *It depends on:* number of full sessions with two needles, blood flow reached, missed needle attempts, catheter infection signs, bleeding risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NKF-KDOQI: Vascular access
- *Documents:* [KDOQI Clinical Practice Guideline for Vascular Access: 2019 Update](https://doi.org/10.1053/j.ajkd.2019.12.001) (2020)
- <sub>`nephro-283`, draft</sub>

</details>

<details>
<summary><b>Dialysis clinic flow</b> (3)</summary>

**Who goes first when three inpatients need dialysis and only one machine is free tonight?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Treat in order of immediate danger / Run short sessions so each gets part treatment / Call in another nurse and machine / Transfer one patient to a hospital with capacity
- *It depends on:* potassium level and ECG changes, oxygen need, blood acid level, days since last dialysis, surgery or bleeding, response to medicines so far
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`nephro-279`, draft</sub>

**Which open clinic chair should a new dialysis patient take after leaving hospital?**

- *When:* Hand over and follow up · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Take the nearest open chair / Take a farther chair that meets the care needs / Stay in hospital until a safe chair opens
- *It depends on:* distance and transport, hepatitis B status, work or care duties, need for a lift or breathing support, days until next session is due
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CMS: Dialysis facility conditions for coverage
- <sub>`nephro-280`, draft</sub>

**Discharge a dialysis patient who threatens staff, or agree a behavior plan first?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Agree a written behavior plan / Move to another shift or clinic by agreement / Begin formal discharge with notice / Call security and pause care today
- *It depends on:* immediate danger to others, mental illness or confusion, earlier written plans, another clinic willing to accept, legal notice given
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* CMS: Dialysis facility conditions for coverage
- <sub>`nephro-298`, draft</sub>

</details>

<details>
<summary><b>Dialysis dose</b> (1)</summary>

**Repeat a sudden low dialysis dose result, or change the prescription today?**

- *When:* Diagnose · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Repeat the blood test at the next session / Check access flow / Lengthen sessions now
- *It depends on:* minutes actually run, how the blood sample was drawn, needle positions, access flow trend, past results
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NKF-KDOQI: Hemodialysis adequacy
- *Documents:* [KDOQI Clinical Practice Guideline for Hemodialysis Adequacy: 2015 update](https://doi.org/10.1053/j.ajkd.2015.07.015) (2015)
- <sub>`nephro-317`, draft</sub>

</details>

<details>
<summary><b>Dialysis session problems</b> (6)</summary>

**Is chest tightness minutes into dialysis a filter reaction, a heart problem or air in the line?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Stop, do not return the blood and treat as a reaction / Clamp the lines and treat as air in the blood / Get an ECG and treat as a heart problem
- *It depends on:* minutes since start, new filter or sterilizing method, wheeze or hives, air seen in the line, ECG, blood pressure
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* FDA: Hemodialyzer reactions
- <sub>`nephro-286`, draft</sub>

**Agree to end dialysis early today when the patient asks to come off?**

- *When:* Monitor · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Treat the cramp, pain or worry and carry on / End now and book an extra session / End now and review the whole dialysis plan
- *It depends on:* reason for asking, fluid still to remove, potassium before the session, how often this happens, ability to decide
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* CMS: Dialysis facility conditions for coverage
- <sub>`nephro-284`, draft</sub>

**Call an ambulance for chest pain during clinic dialysis, or treat on site first?**

- *When:* Monitor · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Call an ambulance and return the blood / Stop fluid removal, get an ECG and call the doctor at once / End the session and send for same-day heart tests
- *It depends on:* blood pressure, ECG on site, relief when fluid removal stops, known heart disease, time into the session, doctor available
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`nephro-285`, draft</sub>

**Which check comes first when the venous pressure alarm keeps stopping dialysis?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Look at the needle site and arm / Straighten the line and turn the needle / Check the filter and chamber for clot
- *It depends on:* needle site swelling or pain, kinked line, clot in the chamber, recent needle move, pressure trend over past sessions
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`nephro-287`, draft</sub>

**Return the blood or discard the circuit when clots appear in the dialysis lines?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Return the blood and fit a new filter / Discard the circuit and start again / Return the blood and end the session
- *It depends on:* how much clot is visible, clot past the chamber, blood color, hemoglobin, time left in the session
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* Local policy
- <sub>`nephro-288`, draft</sub>

**Let a patient leave after dialysis when standing blood pressure is low?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Keep seated and recheck / Give a small amount of fluid and recheck / Let them go with an escort / Send to the emergency department
- *It depends on:* dizziness on standing, usual blood pressure after dialysis, fluid removed, bleeding from needle sites, who is taking them home, falls history
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`nephro-289`, draft</sub>

</details>

<details>
<summary><b>Dialysis water and infection safety</b> (4)</summary>

**Repeat the hepatitis B vaccine series, boost or stop when a dialysis patient's antibody stays low?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Give a second full series / Give one booster and retest / Stop and keep testing for infection
- *It depends on:* antibody level, doses already given, vaccine brand used, surface antigen result, time since last dose
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* CDC: Hepatitis B vaccination in hemodialysis
- <sub>`nephro-296`, draft</sub>

**Seat a dialysis patient with a new cough in the open room, at the end or in a closed room?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Dialyze in a closed room / Use an end chair with a mask and distance / Use the last shift of the day / Send for testing first
- *It depends on:* fever, test results, tuberculosis risk, flu or COVID-19 in the area, closed room free, neighbors with weak immunity
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* CDC: Infection prevention in dialysis settings
- <sub>`nephro-294`, draft</sub>

**Hold, move or switch to backup water for the next shift when the chlorine test fails?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Stop all treatments and test again / Switch to tested backup water / Move the most urgent patients to another unit
- *It depends on:* result of the repeat test, second carbon tank result, patients already connected, backup water supply, who cannot wait
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* CMS: Dialysis facility conditions for coverage; CDC: Dialysis water quality
- <sub>`nephro-293`, draft</sub>

**Who acts on a positive blood culture when the dialysis patient has already gone home?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* On-call kidney doctor sends the patient to the emergency department / Dialysis nurse recalls the patient today for antibiotics and repeat cultures / Ask emergency contacts or police to find the patient
- *It depends on:* germ seen on first stain, number of positive bottles, catheter or fistula, fever now, dose already given, phone contact works
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* CDC: Dialysis bloodstream infection prevention
- <sub>`nephro-295`, draft</sub>

</details>

<details>
<summary><b>Dry weight and fluid removal</b> (3)</summary>

**Trust a pre-dialysis weight that is far from usual, or weigh again another way?**

- *When:* Risk and prognosis · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Weigh again on a second scale / Set fluid removal from the examination / Accept the weight and proceed
- *It depends on:* last weight after dialysis, clothing or wheelchair, swelling and breathing, days since last session, scale check record
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`nephro-290`, draft</sub>

**Take blood pressure pills before dialysis, or hold them until after?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Take as usual before dialysis / Hold until after dialysis / Move the dose to bedtime / Change to a drug with different removal
- *It depends on:* pressure drops in past sessions, pressure before dialysis, whether dialysis removes the drug, time of day of the session, heart rhythm need
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`nephro-291`, draft</sub>

**Let this patient eat during hemodialysis, or keep food for before and after?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Allow a small high-protein snack / Give a supplement drink only / Keep food for before and after the session
- *It depends on:* pressure drops after meals, swallowing trouble, weight loss and albumin, insulin taken today, clinic infection rules
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`nephro-292`, draft</sub>

</details>

<details>
<summary><b>Glomerular disease</b> (15)</summary>

**Biopsy the kidney in diabetes when urine protein or creatinine rises fast?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Biopsy now / Treat as diabetic kidney disease and recheck in weeks / Blood tests first and biopsy if positive
- *It depends on:* speed of change, diabetes duration, eye disease, blood or casts in urine, autoimmune tests, kidney size
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: chronic kidney disease in diabetes; NKF: glomerular disease
- <sub>`nephro-124`, checked by an AI acting as a specialist</sub>

**Biopsy the kidney when a monoclonal protein is found with new urine protein or falling eGFR?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Kidney biopsy now / Fat or marrow biopsy first when amyloid is likely / Monitor protein and eGFR / Refer to hematology first
- *It depends on:* urine protein over 1 g a day, eGFR trend, free light chain ratio for eGFR, heart or nerve signs, diabetes, bleeding risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NKF: glomerular disease
- *Documents:* [Executive summary of the European consensus report on the diagnosis and treatment of…](https://doi.org/10.1093/ckj/sfag163) (2026)
- <sub>`nephro-125`, checked by an AI acting as a specialist</sub>

**Go ahead with kidney biopsy when an anticoagulant or high blood pressure raises bleeding risk?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Hold the anticoagulant, control pressure, then biopsy / Biopsy through the neck vein / Treat from blood tests without biopsy
- *It depends on:* reason for the anticoagulant, blood pressure, platelets, eGFR, single kidney, how the result would change treatment
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SIR: periprocedural bleeding risk
- <sub>`nephro-126`, checked by an AI acting as a specialist</sub>

**Order gene tests before steroids in an adult with focal segmental glomerulosclerosis?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Start steroids and test in parallel / Gene panel first / Look for a secondary cause and hold steroids
- *It depends on:* sudden or slow onset, serum albumin, family history, ancestry, obesity or low nephron number, drug or virus exposure
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NKF: glomerular disease; NKF: genetic testing in kidney disease
- *Documents:* [CARI Guidelines Commentary on the KDIGO Clinical Practice Guideline for the Management of…](https://doi.org/10.1111/nep.70119) (2025); [Advancing Genetic Testing in Kidney Diseases: Report From a National Kidney Foundation Working…](https://doi.org/10.1053/j.ajkd.2024.05.010) (2024)
- <sub>`nephro-127`, checked by an AI acting as a specialist</sub>

**Add steroids to antibiotics for infection-related nephritis with crescents?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Antibiotics and supportive care only / Add steroids once infection is controlled / Repeat cultures and look for a hidden source
- *It depends on:* ongoing infection and source control, blood cultures and echocardiogram, share of crescents, creatinine trend, diabetes, age
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NKF: glomerular disease
- *Documents:* [CARI Guidelines Commentary on the KDIGO Clinical Practice Guideline for the Management of…](https://doi.org/10.1111/nep.70119) (2025)
- <sub>`nephro-128`, checked by an AI acting as a specialist</sub>

**Start an anticoagulant before the scan for a suspected kidney vein or lung clot in nephrotic syndrome?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start heparin now and scan / Scan first / Scan now and hold the anticoagulant after recent biopsy
- *It depends on:* flank pain or breathlessness, serum albumin, vital signs, recent kidney biopsy, eGFR, time to scan
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASH: venous thromboembolism
- <sub>`nephro-129`, checked by an AI acting as a specialist</sub>

**Start iptacopan or pegcetacoplan for C3 glomerulopathy, or mycophenolate with steroids?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Supportive care with ACE inhibitor / Iptacopan or pegcetacoplan / Mycophenolate with steroids / Treat the clone if one is found
- *It depends on:* age, urine protein, eGFR, blood protein clone, vaccines for meningococcus and pneumococcus, transplant history
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NKF: glomerular disease; FDA: iptacopan label
- *Documents:* [CARI Guidelines Commentary on the KDIGO Clinical Practice Guideline for the Management of…](https://doi.org/10.1111/nep.70119) (2025); [The role of complement in kidney disease: conclusions from a Kidney Disease: Improving Global…](https://doi.org/10.1016/j.kint.2024.05.015) (2024); [6 New Kidney Disease Medications Approved in 2025](https://kidney.org/news-stories/6-new-kidney-disease-medications-approved-2025) (2026)
- <sub>`nephro-130`, checked by an AI acting as a specialist</sub>

**Start preventive anticoagulation in nephrotic syndrome with very low serum albumin?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Anticoagulate / Aspirin only / No preventive treatment
- *It depends on:* serum albumin, membranous nephropathy, bleeding risk, prior clot, immobility, urine protein
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NKF: glomerular disease
- *Documents:* [CARI Guidelines Commentary on the KDIGO Clinical Practice Guideline for the Management of…](https://doi.org/10.1111/nep.70119) (2025)
- <sub>`nephro-044`, checked by an AI acting as a specialist</sub>

**Start sparsentan for focal segmental glomerulosclerosis without nephrotic syndrome?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue maximal ACE inhibitor or ARB / Add an SGLT2 inhibitor / Switch to sparsentan / Trial of immunosuppression
- *It depends on:* urine protein, eGFR, genetic or secondary cause, liver tests, pregnancy potential, current ARB dose
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: sparsentan label
- <sub>`nephro-045`, checked by an AI acting as a specialist</sub>

**Which first treatment for adult minimal change disease when high-dose steroids are risky?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Steroids with close glucose and bone care / Calcineurin inhibitor / Rituximab / Mycophenolate with low-dose steroids
- *It depends on:* diabetes or obesity, bone or mood disorder, infection risk, eGFR, serum albumin, pregnancy plans
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NKF: glomerular disease
- *Documents:* [Executive summary of the KDIGO 2021 Guideline for the Management of Glomerular Diseases](https://doi.org/10.1016/j.kint.2021.05.015) (2021); [KDOQI US Commentary on the 2021 KDIGO Clinical Practice Guideline for the Management of…](https://doi.org/10.1053/j.ajkd.2023.02.003) (2023)
- <sub>`nephro-131`, checked by an AI acting as a specialist</sub>

**Which next step when adult focal segmental glomerulosclerosis does not respond to steroids?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Calcineurin inhibitor / Gene test and search for a secondary cause first / Kidney protection without more immune drugs / Rituximab or a clinical trial
- *It depends on:* weeks and dose of steroid, gene test result, biopsy pattern, eGFR, urine protein and serum albumin, infection risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NKF: glomerular disease
- *Documents:* [Executive summary of the KDIGO 2021 Guideline for the Management of Glomerular Diseases](https://doi.org/10.1016/j.kint.2021.05.015) (2021); [KDOQI US Commentary on the 2021 KDIGO Clinical Practice Guideline for the Management of…](https://doi.org/10.1053/j.ajkd.2023.02.003) (2023)
- <sub>`nephro-267`, draft</sub>

**Refer to a drug trial, or start an approved drug first, for glomerular disease that keeps progressing?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Screen for a trial before starting a new drug / Start the approved drug now / Start the approved drug and look for a trial that allows it
- *It depends on:* diagnosis and gene result, urine protein, eGFR against trial limits, drugs that would bar entry, travel and time, patient wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`nephro-268`, draft</sub>

**Start a complement blocker now, or wait until meningococcal vaccines have had time to work?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Vaccinate and wait / Vaccinate and start now with preventive antibiotics / Use another treatment first
- *It depends on:* speed of kidney decline, vaccine dates, penicillin allergy, spleen status, other immune drugs
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* FDA: Complement inhibitor boxed warning; CDC: Meningococcal vaccination
- <sub>`nephro-312`, draft</sub>

**Which next step when nephrotic swelling resists a loop diuretic by mouth?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Loop diuretic by vein / Add a thiazide or amiloride / Albumin with a loop diuretic / Remove fluid by ultrafiltration
- *It depends on:* serum albumin, blood pressure, creatinine trend, urine sodium, potassium, breathlessness
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NKF: glomerular disease
- *Documents:* [CARI Guidelines Commentary on the KDIGO Clinical Practice Guideline for the Management of…](https://doi.org/10.1111/nep.70119) (2025)
- <sub>`nephro-132`, checked by an AI acting as a specialist</sub>

**Which drug when adult minimal change disease keeps relapsing on or after steroids?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Rituximab or obinutuzumab / Calcineurin inhibitor / Mycophenolate / Cyclophosphamide
- *It depends on:* relapses a year, total steroid dose, childhood or adult onset, fertility plans, eGFR, hepatitis B status
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NKF: glomerular disease
- *Documents:* [Targeting B cells in immune-mediated kidney diseases: conclusions from a Kidney Disease:…](https://doi.org/10.1016/j.kint.2026.02.029) (2026); [FDA Approves Obinutuzumab as First Therapy for Membranous Nephropathy](https://www.ajmc.com/view/fda-approves-obinutuzumab-as-first-therapy-for-membranous-nephropathy) (2026)
- <sub>`nephro-133`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>HIV and the kidney</b> (2)</summary>

**Biopsy the kidney now, or treat HIV and watch, for heavy urine protein in newly found HIV?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* HIV drugs now with an early biopsy / HIV drugs and an ACE inhibitor, biopsy if no better / HIV drugs without biopsy when it is unsafe
- *It depends on:* viral load and CD4 count, eGFR trend, hepatitis B or C and syphilis tests, APOL1 result or family history, kidney size, bleeding risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NIH: antiretroviral treatment in adults
- <sub>`nephro-272`, draft</sub>

**Change tenofovir when eGFR or phosphate falls in a person with HIV?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Switch to tenofovir alafenamide / Switch to a regimen without tenofovir, adding entecavir if hepatitis B is present / Look for another cause and recheck soon
- *It depends on:* form of tenofovir, eGFR trend and cystatin C, other HIV drugs that raise creatinine without kidney injury, urine protein and glucose, phosphate, hepatitis B status, past drug resistance
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NIH: antiretroviral treatment in adults
- <sub>`nephro-275`, draft</sub>

</details>

<details>
<summary><b>Home dialysis</b> (3)</summary>

**Who gets the next home dialysis training place?**

- *When:* Dose and deliver · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Train the patient whose access and home are ready / Train the patient with the most pressing need / Keep the list order and add a training day
- *It depends on:* access ready to use, home and storage ready, helper available, job at risk, distance from clinic, days already waiting
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`nephro-303`, draft</sub>

**Admit a peritoneal dialysis patient to a trained ward, or support exchanges where they are?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Place on a ward trained in peritoneal dialysis / Stay put with a visiting dialysis nurse / Let the patient do exchanges with checks / Use hemodialysis for this stay
- *It depends on:* able to do own exchanges, reason for admission, trained nurse on shift, heart monitor or ICU need, supplies on site
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* Local policy
- <sub>`nephro-304`, draft</sub>

**Bring in a home dialysis patient tonight when the cycler keeps alarming, or guide them by phone?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Fix lines and position by phone / Switch to hand exchanges tonight / Stop and come to the clinic in the morning / Send to the emergency department
- *It depends on:* drain pain or fluid color, liters still inside, swelling or breathlessness, hand exchange bags at home, distance to the unit
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* Local policy
- <sub>`nephro-305`, draft</sub>

</details>

<details>
<summary><b>Hyperkalemia</b> (7)</summary>

**Give intravenous calcium for high potassium before the repeat sample is back?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Give calcium now / Repeat sample first / Monitor and shift potassium
- *It depends on:* potassium level, ECG changes, hemolyzed sample, kidney function, digoxin use, rate of rise
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: hyperkalemia in emergency care
- *Documents:* [Acute hyperkalemia in the emergency department: a summary from a Kidney Disease: Improving…](https://doi.org/10.1097/mej.0000000000000691) (2020)
- <sub>`nephro-015`, checked by an AI acting as a specialist</sub>

**Send a clinic patient with an unexpected high potassium to the emergency department tonight?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Emergency department now / Repeat sample and ECG the same day / Change drugs and repeat within days
- *It depends on:* potassium level and trend, eGFR, sample hemolysis, ECG access, new drugs, weakness or heart disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* KDIGO: potassium management in kidney disease
- *Documents:* [Potassium homeostasis and management of dyskalemia in kidney diseases: conclusions from a…](https://doi.org/10.1016/j.kint.2019.09.018) (2020); [Acute hyperkalemia in the emergency department: a summary from a Kidney Disease: Improving…](https://doi.org/10.1097/mej.0000000000000691) (2020)
- <sub>`nephro-134`, checked by an AI acting as a specialist</sub>

**Add an oral potassium binder during urgent treatment of high potassium?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Add a fast-acting binder / Loop diuretic if passing urine / Dialysis without a binder
- *It depends on:* potassium and ECG, time to dialysis, bowel function, edema or heart failure, urine output, other oral drugs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* KDIGO: potassium management in kidney disease; FDA: sodium zirconium cyclosilicate label
- *Documents:* [Acute hyperkalemia in the emergency department: a summary from a Kidney Disease: Improving…](https://doi.org/10.1097/mej.0000000000000691) (2020)
- <sub>`nephro-135`, checked by an AI acting as a specialist</sub>

**Tell a person with kidney disease and high potassium to avoid fruit and vegetables, or look elsewhere first?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Cut additives and salt substitutes, keep plant foods / Broad potassium restriction / Treat acidosis, constipation or drug causes
- *It depends on:* potassium trend, eGFR, salt substitutes and processed food, constipation, acidosis, blood pressure drugs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* KDIGO: potassium management in kidney disease; NKF: nutrition in kidney disease
- *Documents:* [Potassium homeostasis and management of dyskalemia in kidney diseases: conclusions from a…](https://doi.org/10.1016/j.kint.2019.09.018) (2020); [KDOQI Clinical Practice Guideline for Nutrition in CKD: 2020 Update](https://doi.org/10.1053/j.ajkd.2020.05.006) (2020)
- *Also faced in:* [Nutrition and obesity medicine](nutrition-and-obesity-medicine.md)
- <sub>`nephro-136`, checked by an AI acting as a specialist</sub>

**Which treatment for high potassium from low aldosterone or tubular resistance?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stop the culprit drug / Loop or thiazide diuretic with alkali / Potassium binder / Fludrocortisone
- *It depends on:* eGFR, blood pressure and edema, bicarbonate, diabetes, heparin, trimethoprim or tacrolimus use, cortisol
- *AI:* ● recommends. Today: early research
- *Guidance to check:* KDIGO: potassium management in kidney disease
- *Documents:* [Potassium homeostasis and management of dyskalemia in kidney diseases: conclusions from a…](https://doi.org/10.1016/j.kint.2019.09.018) (2020)
- <sub>`nephro-137`, checked by an AI acting as a specialist</sub>

**Give a smaller insulin dose with glucose for high potassium when kidneys have failed?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Reduced or weight-based insulin with glucose / Standard insulin with extra glucose / Inhaled beta agonist while arranging dialysis
- *It depends on:* starting glucose, eGFR or dialysis, body weight, diabetes, potassium and ECG, ability to check glucose hourly
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* KDIGO: potassium management in kidney disease
- *Documents:* [Acute hyperkalemia in the emergency department: a summary from a Kidney Disease: Improving…](https://doi.org/10.1097/mej.0000000000000691) (2020)
- <sub>`nephro-138`, checked by an AI acting as a specialist</sub>

**Start a potassium binder or cut the ACE inhibitor for recurrent high potassium in kidney disease?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Diet and diuretic changes / Add potassium binder and keep drug / Reduce or stop ACE inhibitor
- *It depends on:* potassium level, heart failure or albuminuria benefit, diet, acidosis, diuretic use, eGFR
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NKF: chronic kidney disease evaluation; ACC/AHA: heart failure
- *Documents:* [Potassium homeostasis and management of dyskalemia in kidney diseases: conclusions from a…](https://doi.org/10.1016/j.kint.2019.09.018) (2020)
- <sub>`nephro-046`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Hypernatremia</b> (4)</summary>

**Is high sodium in hospital from missed water, watery urine loss or solute loss from tube feeding?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Give more water and recheck / Test response to desmopressin / Cut protein or stop the osmotic drug
- *It depends on:* urine volume and osmolality, urine sodium, urea and protein feed, glucose, lithium or steroid use, access to water
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`nephro-139`, checked by an AI acting as a specialist</sub>

**Correct severe high sodium in an older adult quickly or over two days or more?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Correct over 48 hours or more / Correct faster in the first day / Add desmopressin for water loss
- *It depends on:* sodium level, onset over or under 48 hours, mental status, volume status, urine output and concentration, glucose
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`nephro-047`, checked by an AI acting as a specialist</sub>

**Raise the dialysate sodium when a patient with very high sodium needs dialysis?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Hemodialysis with raised dialysate sodium / Continuous dialysis with sodium added / Correct with water first and delay dialysis
- *It depends on:* sodium level, duration over 48 hours, brain injury or swelling, potassium, blood pressure, dialysis type on site
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`nephro-140`, checked by an AI acting as a specialist</sub>

**Replace water by feeding tube or by vein for high sodium in hospital?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Water by mouth or tube / Dextrose solution by vein / Both, with saline first if in shock
- *It depends on:* sodium level, gut function, aspiration risk, glucose, volume status, ongoing water loss
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`nephro-141`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Hypokalemia</b> (5)</summary>

**Order a gene test for Gitelman or Bartter syndrome, or rule out vomiting and diuretic use first?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Urine chloride and diuretic screen first / Gene panel now / Treat and repeat tests
- *It depends on:* blood pressure, bicarbonate, urine chloride, magnesium, urine calcium, age and family history
- *AI:* ● recommends. Today: early research
- *Guidance to check:* KDIGO: Gitelman syndrome
- *Documents:* [Gitelman syndrome: consensus and guidance from a Kidney Disease: Improving Global Outcomes…](https://doi.org/10.1016/j.kint.2016.09.046) (2017)
- <sub>`nephro-142`, checked by an AI acting as a specialist</sub>

**Which tests when low potassium and high blood pressure come with low renin and low aldosterone?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Stop licorice or the drug and retest / Cortisol testing / Gene test for Liddle or related syndromes / Trial of amiloride
- *It depends on:* licorice or antifungal drug use, cortisol signs, age and family history, bicarbonate, urine cortisol to cortisone ratio, drug effects on renin
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`nephro-143`, checked by an AI acting as a specialist</sub>

**Replace potassium fully or partly when potassium is low and the kidneys have failed?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Small doses with early repeat level / Full replacement with monitoring / Raise dialysate potassium instead
- *It depends on:* potassium and ECG, eGFR or dialysis schedule, stool losses, digoxin or QT drugs, magnesium, refeeding
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* KDIGO: potassium management in kidney disease
- *Documents:* [Potassium homeostasis and management of dyskalemia in kidney diseases: conclusions from a…](https://doi.org/10.1016/j.kint.2019.09.018) (2020)
- <sub>`nephro-144`, checked by an AI acting as a specialist</sub>

**Change the thiazide or add potassium when potassium falls on blood pressure treatment?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Lower or stop the thiazide / Add a potassium-sparing drug / Add potassium tablets / Test for aldosterone excess
- *It depends on:* potassium and magnesium, thiazide dose, eGFR, heart rhythm drugs or digoxin, blood pressure control, aldosterone screen
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: high blood pressure
- <sub>`nephro-145`, checked by an AI acting as a specialist</sub>

**Which drug to add when Gitelman syndrome stays symptomatic on salt, potassium and magnesium?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Raise supplements and accept a lower target / Add amiloride or a mineralocorticoid blocker / Add an anti-inflammatory drug
- *It depends on:* potassium and magnesium levels, blood pressure, QT interval, stomach upset or diarrhea, pregnancy plans, eGFR
- *AI:* ● recommends. Today: early research
- *Guidance to check:* KDIGO: Gitelman syndrome
- *Documents:* [Gitelman syndrome: consensus and guidance from a Kidney Disease: Improving Global Outcomes…](https://doi.org/10.1016/j.kint.2016.09.046) (2017)
- <sub>`nephro-146`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Hyponatremia</b> (12)</summary>

**Admit a patient with very low sodium but few symptoms to ICU, a ward or neither?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* ICU or step-down with frequent tests / Ward with tests every few hours / Home with drug stopped and next-day test
- *It depends on:* sodium level, speed of fall, confusion or falls, seizure risk, likely cause, prior sodium values
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* US expert panel: hyponatremia
- *Documents:* [Diagnosis, evaluation, and treatment of hyponatremia: expert panel recommendations](https://doi.org/10.1016/j.amjmed.2013.07.006) (2013)
- <sub>`nephro-147`, checked by an AI acting as a specialist</sub>

**Look for hidden cancer when inappropriate antidiuresis has no clear cause?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Chest CT / Chest CT plus brain and sinus imaging / Stop suspect drugs and recheck first / No further search
- *It depends on:* smoking history, weight loss, drugs that lower sodium, chest X-ray, duration of low sodium, age
- *AI:* ● recommends. Today: early research
- *Guidance to check:* US expert panel: hyponatremia
- *Documents:* [Diagnosis, evaluation, and treatment of hyponatremia: expert panel recommendations](https://doi.org/10.1016/j.amjmed.2013.07.006) (2013)
- <sub>`nephro-148`, checked by an AI acting as a specialist</sub>

**Which cause explains low sodium: low volume, inappropriate antidiuresis or low solute intake?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Trial of isotonic saline / Fluid restriction / Stop the drug and recheck / Treat adrenal, heart or liver cause
- *It depends on:* urine osmolality, urine sodium, volume exam, thiazide or other drugs, cortisol and thyroid tests, intake history
- *AI:* ● recommends. Today: early research
- *Guidance to check:* US expert panel: hyponatremia
- *Documents:* [Diagnosis, evaluation, and treatment of hyponatremia: expert panel recommendations](https://doi.org/10.1016/j.amjmed.2013.07.006) (2013)
- <sub>`nephro-048`, checked by an AI acting as a specialist</sub>

**Treat mild long-standing low sodium in an older adult who falls, or leave it alone?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop the culprit drug / Fluid restriction or urea / Watch and treat other fall risks
- *It depends on:* sodium trend, falls and fracture, thiazide or antidepressant use, cognition, fluid intake, bone density
- *AI:* ● recommends. Today: early research
- *Guidance to check:* US expert panel: hyponatremia
- *Documents:* [Diagnosis, evaluation, and treatment of hyponatremia: expert panel recommendations](https://doi.org/10.1016/j.amjmed.2013.07.006) (2013)
- <sub>`nephro-149`, checked by an AI acting as a specialist</sub>

**Which dialysis plan when kidney failure comes with very low sodium?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continuous dialysis with sodium-lowered fluid / Short slow session with lowest dialysate sodium / Delay dialysis and treat medically
- *It depends on:* sodium level, potassium and pH, fluid overload, seizures or confusion, duration of low sodium, dialysate choices on site
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`nephro-150`, checked by an AI acting as a specialist</sub>

**Which second-line treatment for chronic low sodium from inappropriate antidiuresis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue fluid restriction / Urea or salt tablets with loop diuretic / Tolvaptan / SGLT2 inhibitor
- *It depends on:* sodium level, urine osmolality, symptoms and falls, liver disease, fluid restriction response, cause reversibility
- *AI:* ● recommends. Today: early research
- *Guidance to check:* US expert panel: hyponatremia; FDA: tolvaptan label
- *Documents:* [Diagnosis, evaluation, and treatment of hyponatremia: expert panel recommendations](https://doi.org/10.1016/j.amjmed.2013.07.006) (2013)
- <sub>`nephro-049`, checked by an AI acting as a specialist</sub>

**Give desmopressin from the start with concentrated saline, or only if urine output surges?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Give it from the start / Give it only when urine output or sodium jumps / Correct without desmopressin
- *It depends on:* starting sodium, cause likely to reverse quickly, alcohol use or malnutrition, low potassium, heart failure, access to frequent sodium tests
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* US expert panel: hyponatremia
- *Documents:* [Treatment of hyponatremia: comprehension and best clinical practice](https://link.springer.com/article/10.1007/s10157-024-02606-3); [Diagnosis, evaluation, and treatment of hyponatremia: expert panel recommendations](https://doi.org/10.1016/j.amjmed.2013.07.006) (2013)
- <sub>`nephro-151`, checked by an AI acting as a specialist</sub>

**Give saline for low sodium from heavy beer intake or very poor diet, given the risk of a fast rise?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Food and close sodium checks without saline / Small saline amount with desmopressin ready / Saline as for low volume
- *It depends on:* urine osmolality, sodium level, alcohol use, potassium, nutrition and thiamine need, volume status
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* US expert panel: hyponatremia
- *Documents:* [Diagnosis, evaluation, and treatment of hyponatremia: expert panel recommendations](https://doi.org/10.1016/j.amjmed.2013.07.006) (2013); [Treatment of hyponatremia: comprehension and best clinical practice](https://link.springer.com/article/10.1007/s10157-024-02606-3)
- <sub>`nephro-152`, checked by an AI acting as a specialist</sub>

**Replace potassium fully or slow it when low potassium comes with very low sodium?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Replace it and count it toward the sodium rise / Slow it and check sodium often / Replace it and add desmopressin
- *It depends on:* potassium level and ECG, sodium level and rise so far, magnesium, alcohol use or malnutrition, thiazide use, urine output
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* US expert panel: hyponatremia
- *Documents:* [Diagnosis, evaluation, and treatment of hyponatremia: expert panel recommendations](https://doi.org/10.1016/j.amjmed.2013.07.006) (2013); [Treatment of hyponatremia: comprehension and best clinical practice](https://link.springer.com/article/10.1007/s10157-024-02606-3)
- <sub>`nephro-153`, checked by an AI acting as a specialist</sub>

**Continue tolvaptan after hospital for chronic low sodium, or stop it at the label limit?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop and recheck sodium / Change to urea or fluid restriction / Continue with liver and sodium tests
- *It depends on:* days on treatment, liver tests, sodium when paused, thirst and urine burden, cause such as cancer, cost
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: tolvaptan label
- <sub>`nephro-154`, checked by an AI acting as a specialist</sub>

**Re-lower sodium when correction is going too fast?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stop sodium sources and watch / Replace urine water losses / Give desmopressin plus water to lower it again
- *It depends on:* sodium rise in 24 hours, starting sodium, alcohol use or malnutrition, urine output, low potassium, new neurologic signs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* US expert panel: hyponatremia
- *Documents:* [Diagnosis, evaluation, and treatment of hyponatremia: expert panel recommendations](https://doi.org/10.1016/j.amjmed.2013.07.006) (2013); [Treatment of hyponatremia: comprehension and best clinical practice](https://link.springer.com/article/10.1007/s10157-024-02606-3)
- *Also faced in:* [Endocrinology and diabetes](endocrinology-and-diabetes.md)
- <sub>`nephro-016`, checked by an AI acting as a specialist</sub>

**Check sodium every two, four or six hours during treatment of very low sodium?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Check every two hours / Check every four hours / Check every six hours once the rise is steady
- *It depends on:* starting sodium, rise so far, urine output jump, risk of brain injury from fast rise, drug or fluid running, seizures
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* US expert panel: Hyponatremia
- *Documents:* [Diagnosis, evaluation, and treatment of hyponatremia: expert panel recommendations](https://doi.org/10.1016/j.amjmed.2013.07.006) (2013)
- <sub>`nephro-310`, draft</sub>

</details>

<details>
<summary><b>IgA nephropathy</b> (10)</summary>

**Biopsy the kidney in an adult with lasting blood in the urine and mild protein, or watch?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Biopsy now / Repeat urine and eGFR in months / Gene test first when family history fits
- *It depends on:* urine protein, eGFR trend, blood pressure, bleeding risk, family history or hearing loss, cancer work-up done
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NKF: IgA nephropathy
- *Documents:* [Executive summary of the KDIGO 2025 Clinical Practice Guideline for the Management of…](https://doi.org/10.1016/j.kint.2025.04.003) (2025)
- <sub>`nephro-155`, checked by an AI acting as a specialist</sub>

**Start immune treatment in a child with IgA nephropathy, or watch, given the predicted risk of decline?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Kidney protection and recheck in months / Steroids with kidney protection / Steroids with another immune drug when crescents are present
- *It depends on:* urine protein, eGFR and its trend, blood pressure, biopsy score, age, time since biopsy
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* KDIGO: IgA nephropathy
- *Documents:* [Executive summary of the KDIGO 2025 Clinical Practice Guideline for the Management of…](https://doi.org/10.1016/j.kint.2025.04.003) (2025); [Updating the International IgA Nephropathy Prediction Tool for use in children](https://doi.org/10.1016/j.kint.2020.10.033) (2021)
- <sub>`nephro-263`, draft</sub>

**Add a disease-targeted drug when IgA nephropathy leaks under 1 g of protein a day?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Add a drug that lowers IgA production / Optimize ACE inhibitor and SGLT2 inhibitor first / Recheck protein in months
- *It depends on:* urine protein trend, risk prediction score, biopsy score, eGFR slope, age, ACE inhibitor and SGLT2 inhibitor use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NKF: IgA nephropathy
- *Documents:* [Executive summary of the KDIGO 2025 Clinical Practice Guideline for the Management of…](https://doi.org/10.1016/j.kint.2025.04.003) (2025)
- <sub>`nephro-156`, checked by an AI acting as a specialist</sub>

**Biopsy again or wait when visible urine blood brings acute kidney injury in IgA nephropathy?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Supportive care and recheck within days / Biopsy now for crescents / Start steroid pulses while arranging biopsy
- *It depends on:* days since visible blood began, creatinine trend, urine output, past biopsy, infection, anticoagulant use
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NKF: IgA nephropathy
- *Documents:* [Executive summary of the KDIGO 2025 Clinical Practice Guideline for the Management of…](https://doi.org/10.1016/j.kint.2025.04.003) (2025)
- <sub>`nephro-157`, checked by an AI acting as a specialist</sub>

**Give cyclophosphamide with steroids when IgA nephropathy shows many crescents and eGFR is falling?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Cyclophosphamide with steroids / Steroids alone / Rituximab with steroids if ANCA is positive / Supportive care when scarring is advanced
- *It depends on:* share of glomeruli with crescents, speed of creatinine rise, scarring on biopsy, infection, fertility plans, ANCA result
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NKF: IgA nephropathy
- *Documents:* [CARI Guidelines Commentary on the KDIGO Clinical Practice Guideline for the Management of…](https://doi.org/10.1111/nep.70119) (2025); [Executive summary of the KDIGO 2025 Clinical Practice Guideline for the Management of…](https://doi.org/10.1016/j.kint.2025.04.003) (2025)
- <sub>`nephro-158`, checked by an AI acting as a specialist</sub>

**Swap the ARB for sparsentan, or keep it and add atrasentan, in IgA nephropathy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Swap to sparsentan / Keep the ARB and add atrasentan / Add an SGLT2 inhibitor first
- *It depends on:* blood pressure, liver tests, pregnancy potential, edema or heart failure, current ARB dose, urine protein
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NKF: IgA nephropathy; FDA: sparsentan label
- *Documents:* [Executive summary of the KDIGO 2025 Clinical Practice Guideline for the Management of…](https://doi.org/10.1016/j.kint.2025.04.003) (2025); [A New Era for IgA Nephropathy: Six New Treatments Bring New Hope](https://www.kidney.org/node/154212) (2026)
- <sub>`nephro-159`, checked by an AI acting as a specialist</sub>

**Treat IgA nephropathy with sudden nephrotic syndrome as minimal change disease?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* High-dose steroids as for minimal change disease / Treat as high-risk IgA nephropathy / Supportive care first
- *It depends on:* speed of onset, serum albumin, electron microscopy, cell growth and scarring on biopsy, urine blood, diabetes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NKF: IgA nephropathy
- *Documents:* [CARI Guidelines Commentary on the KDIGO Clinical Practice Guideline for the Management of…](https://doi.org/10.1111/nep.70119) (2025); [Executive summary of the KDIGO 2025 Clinical Practice Guideline for the Management of…](https://doi.org/10.1016/j.kint.2025.04.003) (2025)
- <sub>`nephro-160`, checked by an AI acting as a specialist</sub>

**Which drug to add for IgA nephropathy with persistent proteinuria despite supportive care?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Targeted-release budesonide or reduced-dose steroids / Sibeprenlimab or atacicept / Iptacopan / Sparsentan or atrasentan, alone or with one of these
- *It depends on:* urine protein, eGFR slope, biopsy activity score, blood pressure, infection risk, pregnancy potential
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NKF: IgA nephropathy; FDA: sibeprenlimab label
- *Documents:* [Executive summary of the KDIGO 2025 Clinical Practice Guideline for the Management of…](https://doi.org/10.1016/j.kint.2025.04.003) (2025); [Complement inhibitors and B cell-modifying agents for IgA nephropathy-a Kidney Disease:…](https://doi.org/10.1016/j.kint.2026.03.003) (2026); [FDA approves a new treatment for primary immunoglobulin A nephropathy](https://www.fda.gov/drugs/news-events-human-drugs/fda-approves-new-treatment-primary-immunoglobulin-nephropathy) (2025); [The FDA Grants Accelerated Approval to Atacicept for Adults with IgAN](https://nephcure.org/es/?p=38351) (2026); [A New Era for IgA Nephropathy: Six New Treatments Bring New Hope](https://www.kidney.org/node/154212) (2026)
- <sub>`nephro-050`, checked by an AI acting as a specialist</sub>

**Repeat targeted-release budesonide when protein returns after the first course?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat or extend budesonide / Switch to sibeprenlimab, atacicept or iptacopan / Add sparsentan or atrasentan / Supportive care only
- *It depends on:* urine protein trend, response to first course, steroid side effects, eGFR, diabetes, infection risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NKF: IgA nephropathy; FDA: budesonide targeted-release label
- *Documents:* [Executive summary of the KDIGO 2025 Clinical Practice Guideline for the Management of…](https://doi.org/10.1016/j.kint.2025.04.003) (2025); [Complement inhibitors and B cell-modifying agents for IgA nephropathy-a Kidney Disease:…](https://doi.org/10.1016/j.kint.2026.03.003) (2026); [A New Era for IgA Nephropathy: Six New Treatments Bring New Hope](https://www.kidney.org/node/154212) (2026)
- <sub>`nephro-161`, checked by an AI acting as a specialist</sub>

**Stop, switch or continue a targeted drug when IgA nephropathy still leaks protein after a fair trial?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue and recheck / Switch to a drug of another class / Add a second drug / Stop and keep supportive care
- *It depends on:* months on the drug, change in urine protein, eGFR slope, infections or side effects, missed doses, coverage terms
- *AI:* ● recommends. Today: early research
- *Guidance to check:* KDIGO: IgA nephropathy
- *Documents:* [Executive summary of the KDIGO 2025 Clinical Practice Guideline for the Management of…](https://doi.org/10.1016/j.kint.2025.04.003) (2025); [Complement inhibitors and B cell-modifying agents for IgA nephropathy-a Kidney Disease:…](https://doi.org/10.1016/j.kint.2026.03.003) (2026)
- <sub>`nephro-276`, draft</sub>

</details>

<details>
<summary><b>Inherited kidney disease</b> (7)</summary>

**Offer APOL1 testing to someone with African ancestry and unexplained or fast-worsening kidney disease?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Offer with counseling / Order a full gene panel that includes it / Do not test because care would not change
- *It depends on:* urine protein, eGFR slope, biopsy pattern, HIV or lupus, donor or trial plans, patient wishes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NKF: genetic testing in kidney disease
- *Documents:* [Advancing Genetic Testing in Kidney Diseases: Report From a National Kidney Foundation Working…](https://doi.org/10.1053/j.ajkd.2024.05.010) (2024); [APOL1 kidney disease: conclusions from a Kidney Disease: Improving Global Outcomes (KDIGO)…](https://doi.org/10.1016/j.kint.2025.05.017) (2025)
- <sub>`nephro-162`, checked by an AI acting as a specialist</sub>

**Order genetic testing in an adult with kidney disease of unknown cause?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Broad kidney gene panel / Kidney biopsy first / Test one suspected gene only / No testing
- *It depends on:* age at onset, family history, biopsy findings or biopsy risk, ancestry, extra-renal features, transplant or donor planning
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NKF: genetic testing in kidney disease
- *Documents:* [Advancing Genetic Testing in Kidney Diseases: Report From a National Kidney Foundation Working…](https://doi.org/10.1053/j.ajkd.2024.05.010) (2024)
- <sub>`nephro-051`, checked by an AI acting as a specialist</sub>

**Test a healthy adult relative for the family's known kidney gene variant?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Test for the family variant after counseling / Urine and blood pressure checks without gene test / No testing now
- *It depends on:* variant class, early treatment available, donor or pregnancy plans, blood pressure and urine results, insurance concerns, wishes
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* NKF: genetic testing in kidney disease
- *Documents:* [Advancing Genetic Testing in Kidney Diseases: Report From a National Kidney Foundation Working…](https://doi.org/10.1053/j.ajkd.2024.05.010) (2024)
- <sub>`nephro-163`, checked by an AI acting as a specialist</sub>

**Clear a related living donor on normal tests, or require the recipient's gene result first?**

- *When:* Risk and prognosis · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Test the recipient then the donor / Accept on clinical tests alone / Decline this donor
- *It depends on:* recipient's diagnosis, donor age, donor urine and scan results, family pattern, APOL1 risk, other donors
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NKF: genetic testing in kidney disease; OPTN: living donor evaluation
- *Documents:* [Advancing Genetic Testing in Kidney Diseases: Report From a National Kidney Foundation Working…](https://doi.org/10.1053/j.ajkd.2024.05.010) (2024)
- <sub>`nephro-164`, checked by an AI acting as a specialist</sub>

**Start an ACE inhibitor in a child with Alport syndrome who has only blood in the urine?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start now / Start when urine albumin appears / Watch yearly
- *It depends on:* age, sex and inheritance pattern, gene result, urine albumin, blood pressure, dehydration risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Clinical practice recommendations for the management of Alport syndrome: a joint statement of…](https://doi.org/10.23876/j.krcp.25.452) (2026)
- <sub>`nephro-165`, checked by an AI acting as a specialist</sub>

**Start an RNA-silencing drug for primary hyperoxaluria type 1, or try vitamin B6 first?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Vitamin B6 trial and high fluids / RNA-silencing drug now / Both together / Plan dialysis and transplant with drug cover
- *It depends on:* gene variant, urine and plasma oxalate, eGFR, age, stone burden, access to drug
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: lumasiran label
- <sub>`nephro-166`, checked by an AI acting as a specialist</sub>

**Keep a woman with one Alport gene variant and only blood in the urine under kidney follow-up?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Yearly checks for life / Discharge with advice / Start an ACE inhibitor if albumin appears
- *It depends on:* urine albumin, blood pressure, hearing, eGFR, family history of kidney failure, pregnancy plans
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Clinical practice recommendations for the management of Alport syndrome: a joint statement of…](https://doi.org/10.23876/j.krcp.25.452) (2026)
- <sub>`nephro-167`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Kidney artery narrowing</b> (1)</summary>

**Open a narrowed kidney artery with a stent, or treat with drugs alone?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Drugs alone / Stent / Balloon angioplasty without a stent for fibromuscular disease / Surgical bypass
- *It depends on:* sudden lung edema, blood pressure on several drugs, speed of eGFR loss, degree of narrowing and kidney size, single working kidney, cause such as fibromuscular disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: high blood pressure; SCAI: kidney artery stenting
- *Documents:* [2025 AHA/ACC/AANP/AAPA/ABC/ACCP/ACPM/AGS/AMA/ASPC/NMA/PCNA/SGIM Guideline for the Prevention,…](https://doi.org/10.1161/cir.0000000000001356) (2025)
- *Also faced in:* [Cardiology](cardiology.md)
- <sub>`nephro-168`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Kidney biopsy</b> (1)</summary>

**Take another sample or stop when the first kidney biopsy cores look thin?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Take one more core / Stop and send what there is / Pause for bleeding check, then decide
- *It depends on:* filters seen under the bedside microscope, cores already taken, bleeding on ultrasound, blood pressure, disease suspected
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`nephro-306`, draft</sub>

</details>

<details>
<summary><b>Kidney biopsy safety</b> (1)</summary>

**Plan a kidney biopsy as a day case or an overnight stay?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Day case with hours of watching / Overnight stay / Correct blood pressure or clotting first, then biopsy as an inpatient
- *It depends on:* reason for biopsy such as acute injury, age, body mass index, other illnesses, blood pressure and clotting, distance from hospital and help at home
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* Local policy
- *Documents:* [Creation of a Pre-biopsy Clinical Risk Score for Major Bleeding After Kidney Biopsy](https://doi.org/10.1016/j.ekir.2026.107118) (2026)
- <sub>`nephro-262`, draft</sub>

</details>

<details>
<summary><b>Kidney disease in children</b> (6)</summary>

**Investigate now or repeat the test for microscopic blood in the urine of a well child?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat the urine test over weeks / Kidney blood tests, complement and ultrasound now / Refer to a kidney specialist
- *It depends on:* repeat dipstick and microscopy, urine protein, blood pressure and swelling, dark urine or recent sore throat, family kidney or hearing disease, exercise or infection
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP/American Society of Pediatric Nephrology: blood or protein in urine
- <sub>`nephro-169`, checked by an AI acting as a specialist</sub>

**Place a feeding tube through the belly wall in a young child with kidney disease who is not growing?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Diet change and supplements / Nose tube / Gastrostomy, before peritoneal dialysis where possible
- *It depends on:* weight and height trend, calories taken by mouth, vomiting, planned peritoneal dialysis, months of tube use expected, family view
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Pediatric Renal Nutrition Taskforce: tube feeding
- *Documents:* [Delivery of a nutritional prescription by enteral tube feeding in children with chronic kidney…](https://doi.org/10.1007/s00467-020-04623-2) (2021)
- <sub>`nephro-170`, checked by an AI acting as a specialist</sub>

**Start dialysis or choose comfort care for a newborn with kidney failure?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Peritoneal dialysis / Hemodialysis or continuous dialysis / Time-limited trial / Comfort care
- *It depends on:* lung development, other organ or genetic disease, birth weight, urine output, parents' values, center experience
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* Renal Physicians Association: shared decision-making in dialysis
- <sub>`nephro-171`, checked by an AI acting as a specialist</sub>

**Start growth hormone in a child with kidney disease and poor growth?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Correct nutrition and acidosis first / Start growth hormone / Wait for transplant
- *It depends on:* height velocity, nutrition, acidosis, parathyroid hormone, bone age, hip or bone problems
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: somatropin label
- <sub>`nephro-052`, checked by an AI acting as a specialist</sub>

**Aim for a lower-than-usual blood pressure in a child with chronic kidney disease?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Raise the ACE inhibitor to a low-normal goal / Add a second drug / Keep the usual goal for age
- *It depends on:* 24-hour blood pressure, urine protein, eGFR and trend, potassium, dizziness or growth, blocker already used
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: high blood pressure in children; KDIGO: blood pressure in chronic kidney disease
- *Documents:* [Clinical Practice Guideline for Screening and Management of High Blood Pressure in Children…](https://doi.org/10.1542/peds.2017-1904) (2017)
- <sub>`nephro-172`, checked by an AI acting as a specialist</sub>

**Move a young adult with a kidney transplant or on dialysis to adult care now, or wait?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Move now with a joint visit / Delay until stable and ready / Share care between both clinics for some months
- *It depends on:* readiness score, missed doses, recent rejection, development and mental health, insurance, named adult clinic
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: transition to adult care
- <sub>`nephro-278`, draft</sub>

</details>

<details>
<summary><b>Kidney disease in pregnancy</b> (7)</summary>

**Advise a woman with advanced kidney disease to conceive now or wait until after transplant?**

- *When:* Prevent and screen · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Support pregnancy now with close care / Advise waiting until after transplant / Refer for joint obstetric counseling
- *It depends on:* eGFR, urine protein, blood pressure, age and fertility, transplant timeline, patient goals
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* KDIGO: women and kidney health; ACOG: prepregnancy counseling
- *Documents:* [Women and kidney health: conclusions from a Kidney Disease: Improving Global Outcomes (KDIGO)…](https://doi.org/10.1016/j.kint.2025.02.021) (2025)
- <sub>`nephro-017`, checked by an AI acting as a specialist</sub>

**Change mycophenolate before pregnancy in a kidney transplant recipient, and how long to wait?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Change to azathioprine and wait for stable tests / Keep mycophenolate with reliable contraception / Advise against pregnancy while function is unstable
- *It depends on:* time since transplant, recent rejection, creatinine and urine protein, current drugs, contraception in use, virus status
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: mycophenolate label; KDIGO: women and kidney health
- *Documents:* [Women and kidney health: conclusions from a Kidney Disease: Improving Global Outcomes (KDIGO)…](https://doi.org/10.1016/j.kint.2025.02.021) (2025)
- <sub>`nephro-173`, checked by an AI acting as a specialist</sub>

**Switch the ACE inhibitor before conception in a woman with proteinuric kidney disease?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Switch before conception / Continue until a positive test then switch
- *It depends on:* urine protein, cycle regularity and planning, blood pressure, eGFR, other fetal-risk drugs, prior pregnancy outcomes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: chronic hypertension in pregnancy
- *Documents:* [ACOG Practice Bulletin No. 203: Chronic Hypertension in Pregnancy](https://doi.org/10.1097/aog.0000000000003020) (2019)
- <sub>`nephro-053`, checked by an AI acting as a specialist</sub>

**Which contraceptive for a woman with advanced kidney disease, nephrotic syndrome or a transplant?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Hormonal or copper intrauterine device / Implant or progestin-only pill / Combined pill only when low risk / Permanent method if wanted
- *It depends on:* urine protein and albumin, blood pressure, clot history, potassium with drospirenone, bone disease, graft stability and antirejection drugs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: contraceptive eligibility criteria; KDIGO: women and kidney health
- *Documents:* [U.S. Medical Eligibility Criteria for Contraceptive Use, 2024](https://www.cdc.gov/mmwr/volumes/73/rr/rr7304a1.htm) (2024); [Women and kidney health: conclusions from a Kidney Disease: Improving Global Outcomes (KDIGO)…](https://doi.org/10.1016/j.kint.2025.02.021) (2025)
- <sub>`nephro-174`, checked by an AI acting as a specialist</sub>

**Biopsy the kidney during pregnancy, or treat and wait until after birth?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Biopsy now / Treat on blood tests without biopsy / Deliver first if near term / Wait until after birth
- *It depends on:* weeks of pregnancy, creatinine trend, urine protein and red cell casts, lupus or ANCA tests, blood pressure and platelets, growth factor ratio
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`nephro-175`, checked by an AI acting as a specialist</sub>

**Is new hypertension with proteinuria in a pregnant patient with kidney disease preeclampsia?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Treat as preeclampsia / Monitor as kidney flare / Test growth factor ratio
- *It depends on:* gestational age, baseline urine protein, platelets, liver enzymes, placental growth factor ratio, symptoms
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: gestational hypertension and preeclampsia
- *Documents:* [Gestational Hypertension and Preeclampsia: ACOG Practice Bulletin, Number 222](https://doi.org/10.1097/aog.0000000000003891) (2020)
- <sub>`nephro-018`, checked by an AI acting as a specialist</sub>

**Raise dialysis to near-daily sessions as soon as pregnancy is confirmed on dialysis?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Long sessions most days / Moderate increase guided by urea and urine output / Raise peritoneal dialysis or add hemodialysis / Discuss options including ending the pregnancy
- *It depends on:* weeks of pregnancy, remaining urine output, urea before dialysis, blood pressure and fluid, dialysis type, wish to continue the pregnancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NKF: hemodialysis adequacy; Canadian Society of Nephrology: intensive hemodialysis
- *Documents:* [KDOQI Clinical Practice Guideline for Hemodialysis Adequacy: 2015 update](https://doi.org/10.1053/j.ajkd.2015.07.015) (2015)
- <sub>`nephro-176`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Kidney failure</b> (10)</summary>

**Start advance care planning and palliative care now in a dialysis patient likely to die within months?**

- *When:* Risk and prognosis · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Serious illness talk and palliative care now, with dialysis continuing / Wait until a sudden illness settles, then talk / Repeat the risk check at the next monthly visit
- *It depends on:* age, serum albumin, dementia, leg artery disease, doctor would not be surprised by death, recent hospital stays
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* Renal Physicians Association: shared decision-making in dialysis
- *Documents:* [Predicting six-month mortality for patients who are on maintenance hemodialysis](https://doi.org/10.2215/CJN.03860609) (2010)
- <sub>`nephro-259`, draft</sub>

**Choose dialysis or conservative care without dialysis in a frail older adult?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Dialysis / Time-limited trial / Conservative kidney care
- *It depends on:* patient goals, frailty, cognition, comorbidity, expected survival, symptoms
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ASN: conservative kidney management; Renal Physicians Association: shared decision-making in dialysis
- *Documents:* [ASN Kidney Health Guidance on Conservative Management in People with Kidney Failure](https://scholars.duke.edu/publication/1708288) (2026)
- *Also faced in:* [Geriatrics and palliative care](geriatrics-and-palliative-care.md)
- <sub>`nephro-019`, checked by an AI acting as a specialist</sub>

**Choose home dialysis or in-center hemodialysis for a patient starting dialysis?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* In-center hemodialysis / Peritoneal dialysis / Home hemodialysis
- *It depends on:* patient goals, home setting and support, prior abdominal surgery, residual kidney function, work and travel, vision and dexterity
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* Renal Physicians Association: shared decision-making in dialysis
- *Documents:* [Home dialysis: conclusions from a Kidney Disease: Improving Global Outcomes (KDIGO)…](https://doi.org/10.1016/j.kint.2023.01.006) (2023)
- <sub>`nephro-054`, checked by an AI acting as a specialist</sub>

**How to treat breathlessness from fluid in the days after stopping dialysis?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Opioid and calming drugs at home / One comfort session to remove fluid / High-dose diuretic if urine continues / Move to inpatient hospice
- *It depends on:* stated goals, urine output, oxygen level, distress, ability to travel, hospice in place
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* Renal Physicians Association: shared decision-making in dialysis
- <sub>`nephro-177`, checked by an AI acting as a specialist</sub>

**Start maintenance dialysis now at low eGFR without uremic symptoms?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start now / Wait with close monitoring / Prepare access first
- *It depends on:* eGFR, symptoms, fluid control, potassium, nutrition, access readiness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Canadian Society of Nephrology: timing of dialysis initiation; NKF: hemodialysis adequacy
- *Documents:* [KDOQI Clinical Practice Guideline for Hemodialysis Adequacy: 2015 update](https://doi.org/10.1053/j.ajkd.2015.07.015) (2015); [Dialysis initiation, modality choice, access, and prescription: conclusions from a Kidney…](https://doi.org/10.1016/j.kint.2019.01.017) (2019)
- <sub>`nephro-020`, checked by an AI acting as a specialist</sub>

**Stop maintenance dialysis in a declining patient who asks to stop?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Continue dialysis / Time-limited trial with palliative care / Stop with hospice
- *It depends on:* stated wishes, decision capacity, depression, symptom burden, prognosis, family understanding
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* Renal Physicians Association: shared decision-making in dialysis
- <sub>`nephro-021`, checked by an AI acting as a specialist</sub>

**Which first treatment when kidney failure needs dialysis within days and no access is ready?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Hemodialysis by catheter / Urgent-start peritoneal dialysis / Short medical bridge while access is placed / Conservative care if it fits stated goals
- *It depends on:* potassium and lung fluid, hours or days available, prior abdominal surgery, surgeon or radiologist available, home support, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ISPD: peritoneal access; NKF: vascular access
- *Documents:* [KDOQI Clinical Practice Guideline for Vascular Access: 2019 Update](https://doi.org/10.1053/j.ajkd.2019.12.001) (2020); [Dialysis initiation, modality choice, access, and prescription: conclusions from a Kidney…](https://doi.org/10.1016/j.kint.2019.01.017) (2019)
- <sub>`nephro-178`, checked by an AI acting as a specialist</sub>

**Which kidney and heart drugs to stop in a patient who chose care without dialysis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Keep drugs that slow decline or ease symptoms / Stop drugs without near-term benefit / Stop routine blood tests and treat symptoms only
- *It depends on:* patient goals, symptoms from drugs, blood pressure and falls, potassium, urine albumin and rate of decline, expected survival
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASN: conservative kidney management
- *Documents:* [ASN Kidney Health Guidance on Conservative Management in People with Kidney Failure](https://scholars.duke.edu/publication/1708288) (2026)
- <sub>`nephro-179`, checked by an AI acting as a specialist</sub>

**Which treatment next for severe itch on dialysis when skin creams have failed?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Low-dose gabapentin or pregabalin / Difelikefalin injection where available / Ultraviolet light / Raise dialysis dose and correct minerals first
- *It depends on:* sleep loss and itch score, phosphate and parathyroid hormone, dialysis dose, liver or skin disease, sedation and fall risk, local supply and coverage
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: difelikefalin label
- <sub>`nephro-180`, checked by an AI acting as a specialist</sub>

**Start with two hemodialysis sessions a week, or the usual three?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start three times weekly / Start twice weekly with regular urine clearance checks / Start low-dose peritoneal dialysis
- *It depends on:* daily urine volume, measured kidney clearance, fluid gain between sessions, potassium, heart failure, patient goals
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NKF: hemodialysis adequacy; KDIGO: dialysis initiation
- *Documents:* [KDOQI Clinical Practice Guideline for Hemodialysis Adequacy: 2015 update](https://doi.org/10.1053/j.ajkd.2015.07.015) (2015); [Dialysis initiation, modality choice, access, and prescription: conclusions from a Kidney…](https://doi.org/10.1016/j.kint.2019.01.017) (2019)
- <sub>`nephro-181`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Kidney infarction</b> (1)</summary>

**Reopen the artery, or anticoagulate alone, when a kidney artery suddenly blocks?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Anticoagulate and find the source / Catheter clot removal or stent / Emergency surgery
- *It depends on:* hours since pain began, one or both kidneys affected, atrial fibrillation, artery tear or injury, eGFR, bleeding risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`nephro-270`, draft</sub>

</details>

<details>
<summary><b>Kidney stones, prevention</b> (4)</summary>

**Order metabolic tests after a first kidney stone, or give diet advice only?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Diet and fluid advice only / Blood tests and stone analysis / Add 24-hour urine tests
- *It depends on:* age, family history, stone type, single kidney or low eGFR, bowel disease or surgery, patient interest
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA: medical management of kidney stones
- *Documents:* [Medical Management of Kidney Stones: AUA Guideline (2026) Part I: Evaluation of Patients With…](https://doi.org/10.1097/ju.0000000000005227) (2026)
- *Also faced in:* [Urology](urology.md)
- <sub>`nephro-182`, checked by an AI acting as a specialist</sub>

**Which plan for oxalate stones or falling eGFR after gastric bypass or bowel resection?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Low-fat, low-oxalate diet with calcium at meals / Add citrate / Add a bile acid binder / Refer for bypass reversal
- *It depends on:* 24-hour urine oxalate, citrate and volume, stool fat, eGFR trend, biopsy crystals, calcium intake
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA: medical management of kidney stones
- *Documents:* [Medical Management of Kidney Stones: AUA Guideline (2026) Part I: Evaluation of Patients With…](https://doi.org/10.1097/ju.0000000000005227) (2026); [Medical Management of Kidney Stones: AUA Guideline (2026) Part II: Treatment and Follow-up of…](https://doi.org/10.1097/ju.0000000000005228) (2026)
- <sub>`nephro-183`, checked by an AI acting as a specialist</sub>

**Which way to alkalinize urine for uric acid stones when kidney disease limits potassium citrate?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Sodium bicarbonate / Low-dose potassium citrate with checks / Diet change and fluids / Add allopurinol
- *It depends on:* eGFR, potassium, blood pressure and edema, urine pH, gout, stone size
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA: medical management of kidney stones
- *Documents:* [Medical Management of Kidney Stones: AUA Guideline (2026) Part II: Treatment and Follow-up of…](https://doi.org/10.1097/ju.0000000000005228) (2026)
- <sub>`nephro-184`, checked by an AI acting as a specialist</sub>

**Repeat the 24-hour urine collection within six months of stone treatment, or wait for the yearly check?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Collect again within six months / Wait for the yearly check / Repeat now because the first sample was incomplete
- *It depends on:* first results, new drug started, new stones, kidney function, whether diet advice was followed
- *AI:* ■ acts. Today: early research
- *Guidance to check:* AUA: Medical management of kidney stones
- *Documents:* [Medical Management of Kidney Stones: AUA Guideline (2026) Part II: Treatment and Follow-up of…](https://doi.org/10.1097/ju.0000000000005228) (2026)
- <sub>`nephro-318`, draft</sub>

</details>

<details>
<summary><b>Kidney transplant candidacy</b> (11)</summary>

**Order a heart stress test in a kidney transplant candidate without symptoms?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* No stress test if low risk and active / Noninvasive stress imaging / Coronary CT or angiography / Cardiology visit first
- *It depends on:* diabetes, prior heart disease, walking ability, years on dialysis, ECG and echocardiogram, expected wait
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA: heart evaluation of kidney transplant candidates; KDIGO: transplant candidate evaluation
- *Documents:* [Summary of the Kidney Disease: Improving Global Outcomes (KDIGO) Clinical Practice Guideline…](https://doi.org/10.1097/tp.0000000000003137) (2020)
- <sub>`nephro-185`, checked by an AI acting as a specialist</sub>

**List now or treat severe obesity first in a kidney transplant candidate?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* List now and treat weight alongside / Weight-loss drug first / Bariatric surgery first / Refer to a center that accepts higher weight or uses robotic surgery
- *It depends on:* body mass index and belly fat, center limit, diabetes, frailty and muscle mass, expected wait, living donor ready
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* KDIGO: transplant candidate evaluation; ASMBS: bariatric surgery
- *Documents:* [Summary of the Kidney Disease: Improving Global Outcomes (KDIGO) Clinical Practice Guideline…](https://doi.org/10.1097/tp.0000000000003137) (2020)
- <sub>`nephro-186`, checked by an AI acting as a specialist</sub>

**List now or wait longer after treated cancer in a kidney transplant candidate?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* List now / Evaluate now and stay inactive until the wait ends / Do not transplant
- *It depends on:* cancer type and stage, time since cure, tumor gene profile, expected survival on dialysis, living donor ready, oncologist opinion
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* KDIGO: transplant candidate evaluation; AST: cancer before transplant
- *Documents:* [Summary of the Kidney Disease: Improving Global Outcomes (KDIGO) Clinical Practice Guideline…](https://doi.org/10.1097/tp.0000000000003137) (2020)
- <sub>`nephro-187`, checked by an AI acting as a specialist</sub>

**Refer a patient with advanced kidney disease for transplant evaluation before dialysis?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Refer now / Treat a barrier first / Do not refer
- *It depends on:* eGFR, age and frailty, cancer history, heart disease, living donor, patient preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* KDIGO: transplant candidate evaluation; NKF: transplant candidate evaluation
- *Documents:* [Summary of the Kidney Disease: Improving Global Outcomes (KDIGO) Clinical Practice Guideline…](https://doi.org/10.1097/tp.0000000000003137) (2020)
- <sub>`nephro-022`, checked by an AI acting as a specialist</sub>

**List a frail older adult for a kidney transplant, build strength first, or stay on dialysis?**

- *When:* Risk and prognosis · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* List now / Exercise and nutrition program, then reassess / Stay on dialysis without listing
- *It depends on:* walking speed and strength, age, heart disease, cognition, expected wait, living donor ready
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* KDIGO: transplant candidate evaluation
- *Documents:* [Summary of the Kidney Disease: Improving Global Outcomes (KDIGO) Clinical Practice Guideline…](https://doi.org/10.1097/tp.0000000000003137) (2020)
- <sub>`nephro-264`, draft</sub>

**Accept a high-risk deceased donor kidney offer or wait for a better one?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Accept / Decline and wait / Accept with biopsy or pump data
- *It depends on:* donor profile index, candidate age, time on dialysis, sensitization, cold ischemia time, local wait time
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* OPTN: kidney allocation
- <sub>`nephro-023`, checked by an AI acting as a specialist</sub>

**Accept a kidney from a donor with hepatitis C virus for a recipient without it?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Accept with early antiviral treatment / Decline and wait for an uninfected donor / Accept only once drug coverage is confirmed
- *It depends on:* expected wait and time on dialysis, donor virus level and kidney quality, recipient liver disease, antiviral drug coverage secured, drug interactions, patient consent
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AST: hepatitis C positive donors; OPTN: kidney allocation
- *Documents:* [Updates on management of pretransplant and peritransplant infections: Guidance from the…](https://doi.org/10.1016/j.ajt.2026.10.019) (2027)
- *Also faced in:* [Infectious disease](infectious-disease.md)
- <sub>`nephro-188`, checked by an AI acting as a specialist</sub>

**Offer a combined kidney and pancreas transplant or kidney alone in type 1 diabetes?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Living donor kidney alone / Kidney and pancreas together / Living donor kidney then pancreas later / Kidney alone from the waiting list
- *It depends on:* severe low glucose, age and heart disease, living donor ready, body mass index, insulin dose, center experience
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* KDIGO: transplant candidate evaluation; OPTN: pancreas allocation
- *Documents:* [Summary of the Kidney Disease: Improving Global Outcomes (KDIGO) Clinical Practice Guideline…](https://doi.org/10.1097/tp.0000000000003137) (2020)
- <sub>`nephro-189`, checked by an AI acting as a specialist</sub>

**Which path when a willing living donor is not a match by blood group or antibodies?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Kidney paired exchange / Remove antibodies and transplant from this donor / Wait for a compatible deceased donor
- *It depends on:* blood groups, antibody strength and match odds, time on dialysis, exchange program access, infection risk, donor willingness to travel
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* KDIGO: living kidney donor evaluation; OPTN: kidney paired donation
- *Documents:* [KDIGO Clinical Practice Guideline on the Evaluation and Care of Living Kidney Donors](https://doi.org/10.1097/tp.0000000000001769) (2017)
- <sub>`nephro-190`, checked by an AI acting as a specialist</sub>

**Offer a liver transplant alone, or liver and kidney together, when both organs are failing?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Liver alone with priority kidney listing later if needed / Liver and kidney together / Liver alone and expect kidney recovery
- *It depends on:* weeks on dialysis, eGFR before the illness, cause of kidney injury, urine protein and kidney size, inherited disease, age
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* OPTN: liver and kidney allocation
- <sub>`nephro-271`, draft</sub>

**Return a patient to active transplant listing after an illness, or keep the hold?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Return to active status now / Keep on hold with a review date / Repeat heart or fitness tests first
- *It depends on:* infection cleared, heart test results, walking ability, new antibodies or transfusion, time already on the list
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* OPTN: Kidney waiting list status
- <sub>`nephro-313`, draft</sub>

</details>

<details>
<summary><b>Kidney transplant dysfunction</b> (13)</summary>

**What to do tonight when urine suddenly stops in the first days after kidney transplant?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Flush the catheter and give fluid / Emergency Doppler ultrasound / Straight back to the operating room
- *It depends on:* catheter blocked or not, urine in the prior hours, blood pressure, graft pain or swelling, drain output, donor type and native urine output
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* KDIGO: transplant recipient care
- <sub>`nephro-191`, checked by an AI acting as a specialist</sub>

**Biopsy a new kidney transplant that still needs dialysis after the first week?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Biopsy now and repeat if still not working / Wait with ultrasound checks if urine is rising / Change drugs first and recheck
- *It depends on:* donor type and cold time, urine trend, antibody risk, tacrolimus level, ultrasound, blood thinners
- *AI:* ● recommends. Today: early research
- *Guidance to check:* KDIGO: transplant recipient care
- <sub>`nephro-192`, checked by an AI acting as a specialist</sub>

**Biopsy a transplanted kidney after a creatinine rise or adjust drugs first?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Biopsy now / Adjust tacrolimus and recheck / Ultrasound and treat obstruction
- *It depends on:* creatinine trend, tacrolimus level, donor-specific antibody, donor-derived cell-free DNA, BK virus load, ultrasound
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NKF: transplant recipient care
- <sub>`nephro-024`, checked by an AI acting as a specialist</sub>

**Biopsy a stable kidney transplant because donor DNA or donor-specific antibody has risen?**

- *When:* Diagnose · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Biopsy now / Repeat the test and check drug levels / Raise baseline drugs without biopsy / Keep routine follow-up
- *It depends on:* size and trend of the rise, new antibody strength, creatinine and urine protein, missed doses, tacrolimus levels, recent infection
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ASTS: donor-derived cell-free DNA; KDIGO: transplant recipient care
- <sub>`nephro-193`, checked by an AI acting as a specialist</sub>

**Step up care when a risk score predicts early loss of a stable-looking kidney transplant?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Closer visits with adherence and blood pressure care / Biopsy and adjust antirejection drugs / Offer a clinical trial / Keep routine follow-up
- *It depends on:* risk score, eGFR and urine protein, donor-specific antibody, scarring and inflammation on biopsy, time since transplant, missed doses
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* KDIGO: transplant recipient care
- *Documents:* [Qualified prediction system for allograft failure in real world settings: extended validation…](https://doi.org/10.1136/bmjmed-2025-002088) (2026)
- <sub>`nephro-260`, draft</sub>

**Refer for another transplant or dialysis planning now, as a kidney transplant slowly fails?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Refer for another transplant now / Plan dialysis and access alongside transplant referral / Treat the graft and recheck in months / Plan care without dialysis
- *It depends on:* eGFR and speed of its fall, scarring on biopsy, living donor ready, antibody level, age and frailty, patient goals
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AST: failing kidney transplant
- <sub>`nephro-261`, draft</sub>

**Lower antirejection drugs alone, or add rituximab, for lymphoma after transplant?**

- *When:* Choose treatment · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Lower drugs and restage in weeks / Lower drugs plus rituximab / Add chemotherapy for aggressive disease / Surgery or radiation for one site
- *It depends on:* biopsy type and CD20 status, spread and organ blockage, Epstein-Barr virus status, brain involvement, kidney function, rejection risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AST: lymphoma after transplant
- <sub>`nephro-194`, checked by an AI acting as a specialist</sub>

**Start plasma exchange when heavy urine protein returns soon after transplant for focal sclerosis?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start plasma exchange now / Biopsy first then exchange / Add rituximab to exchange / ACE inhibitor and usual drugs only
- *It depends on:* original disease and gene test, days since transplant, urine protein trend, albumin, biopsy with electron microscopy, active infection
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASFA: therapeutic apheresis
- *Documents:* [Guidelines on the Use of Therapeutic Apheresis in Clinical Practice-Evidence-Based Approach…](https://doi.org/10.1002/jca.70141) (2026)
- <sub>`nephro-195`, checked by an AI acting as a specialist</sub>

**Switch from tacrolimus to belatacept when kidney transplant function declines?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stay on tacrolimus at a lower level / Switch to belatacept / Change to a sirolimus-type drug
- *It depends on:* Epstein-Barr virus antibody status, biopsy showing drug injury, recent rejection, donor-specific antibody, infection history, infusion access
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: belatacept label
- <sub>`nephro-196`, checked by an AI acting as a specialist</sub>

**Treat long-standing antibody rejection, or only strengthen baseline antirejection drugs?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Restore tacrolimus, steroid and mycophenolate with blood pressure care / Add immunoglobulin / Clinical trial of a new antibody drug / No added drug with advanced scarring
- *It depends on:* biopsy activity and scarring, eGFR trend, urine protein, missed doses, infection history, donor-specific antibody
- *AI:* ● recommends. Today: early research
- *Guidance to check:* The Transplantation Society: antibody-mediated rejection
- *Documents:* [Recommended Treatment for Antibody-mediated Rejection After Kidney Transplantation: The 2019…](https://doi.org/10.1097/tp.0000000000003095) (2020)
- <sub>`nephro-197`, checked by an AI acting as a specialist</sub>

**Which treatment for acute rejection found on a kidney transplant biopsy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Steroid pulse and stronger baseline drugs / Antithymocyte globulin / Plasma exchange with immunoglobulin / Treat both types together when mixed
- *It depends on:* rejection type and grade, donor-specific antibody, creatinine, missed doses, time since transplant, active infection
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* KDIGO: transplant recipient care; The Transplantation Society: antibody-mediated rejection
- *Documents:* [Recommended Treatment for Antibody-mediated Rejection After Kidney Transplantation: The 2019…](https://doi.org/10.1097/tp.0000000000003095) (2020)
- <sub>`nephro-055`, checked by an AI acting as a specialist</sub>

**Keep, taper or stop antirejection drugs when a kidney transplant has failed?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Keep low-dose drugs until the next transplant / Taper in steps over months / Stop quickly for infection or cancer / Taper and remove a painful graft
- *It depends on:* chance of another transplant soon, living donor, remaining urine output, infection or cancer, antibody level, pain or fever from the graft
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AST: failing kidney transplant
- *Documents:* [The failing kidney allograft: A review and recommendations for the care and management of a…](https://doi.org/10.1111/ajt.16717) (2021)
- <sub>`nephro-198`, checked by an AI acting as a specialist</sub>

**Reduce immunosuppression when BK virus appears in blood after kidney transplant?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Repeat viral load in weeks / Reduce drugs in steps / Biopsy first when creatinine rises or rejection risk is high / Reduce drugs and add immunoglobulin
- *It depends on:* viral load and repeat result, creatinine trend, rejection history and antibody risk, time since transplant, tacrolimus level, donor-specific antibody
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* The Transplantation Society: BK virus; AST: BK virus
- *Documents:* [The Second International Consensus Guidelines on the Management of BK Polyomavirus in Kidney…](https://doi.org/10.1097/tp.0000000000004976) (2024)
- <sub>`nephro-025`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Kidney transplant immunosuppression</b> (2)</summary>

**Which induction drug at kidney transplant: a lymphocyte-depleting antibody or basiliximab?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Basiliximab / Antithymocyte globulin / Alemtuzumab / No induction for a well-matched living donor
- *It depends on:* antibody sensitization and crossmatch, donor type and cold time, recipient age and frailty, prior transplant, infection and cancer history, planned steroid withdrawal
- *AI:* ● recommends. Today: early research
- *Guidance to check:* KDIGO: transplant recipient care; FDA: antithymocyte globulin label
- <sub>`nephro-199`, checked by an AI acting as a specialist</sub>

**Withdraw steroids in the first week after kidney transplant, or keep low-dose prednisone?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Withdraw early / Keep low-dose prednisone / Taper off later if stable
- *It depends on:* immune risk and sensitization, induction drug used, original kidney disease, diabetes or bone disease, delayed graft function, growth in a child
- *AI:* ● recommends. Today: early research
- *Guidance to check:* KDIGO: transplant recipient care
- <sub>`nephro-200`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Kidney transplant infection</b> (4)</summary>

**Give due vaccines now or delay them after a kidney transplant or rejection treatment?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Give inactivated vaccines now / Delay a few months then give / Consider a live vaccine only in selected stable children / Vaccinate the household instead of a live dose
- *It depends on:* months since transplant, recent antibody or rejection treatment, live or inactivated vaccine, age, outbreak or travel, past vaccine response
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AST: vaccination in transplant recipients; CDC: vaccination in altered immunity
- *Documents:* [Vaccination and safe living strategies for solid organ transplant candidates and recipients:…](https://doi.org/10.1016/j.ajt.2026.07.033) (2027)
- <sub>`nephro-201`, checked by an AI acting as a specialist</sub>

**Admit a kidney transplant recipient with fever tonight or manage as an outpatient?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Admit and start antibiotics / Emergency evaluation then discharge / Clinic visit tomorrow
- *It depends on:* time since transplant, vital signs, white cell count, creatinine, recent rejection treatment, urinary or lung symptoms
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AST: infection after transplant
- <sub>`nephro-056`, checked by an AI acting as a specialist</sub>

**Lower, pause or keep antirejection drugs during a severe infection after kidney transplant?**

- *When:* Choose treatment · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Stop the antiproliferative drug and keep steroid / Stop all but stress-dose steroid in life-threatening infection / Keep all drugs in mild infection
- *It depends on:* sepsis severity, organism, time since transplant, past rejection and antibodies, white cell count, steroid dose
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`nephro-202`, checked by an AI acting as a specialist</sub>

**Lower tacrolimus before the first azole dose, or wait for the next blood level?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Lower the dose first and check within days / Keep the dose and check early / Use an antifungal with less interaction
- *It depends on:* which azole, current level and dose, creatinine, QT interval, rejection risk, how soon levels can be checked
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: tacrolimus label; AST: antirejection drug interactions
- *Documents:* [Interactions between anti-infective agents and immunosuppressants-Guidelines from the American…](https://doi.org/10.1111/ctr.13510) (2019)
- *Also faced in:* [Medication safety and care transitions](medication-safety-and-care-transitions.md)
- <sub>`nephro-203`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Kidney transplant surgery</b> (3)</summary>

**Is slow start of a new kidney transplant likely enough to plan dialysis and a longer stay?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Reserve a dialysis slot and keep access ready / Plan the usual stay and watch urine output
- *It depends on:* cold storage hours, donor age and creatinine, donor type, recipient weight, years on dialysis
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* Local policy
- <sub>`nephro-316`, draft</sub>

**Dialyze before kidney transplant surgery tonight, or go straight to the operating room?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Go straight to surgery / Run a short dialysis session first / Treat potassium with drugs and recheck
- *It depends on:* potassium, fluid overload, last dialysis session, hours the donor kidney has been cold, heparin effect
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* Local policy
- <sub>`nephro-314`, draft</sub>

**Remove the urinary catheter early after kidney transplant, or leave it longer?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Remove in the first few days / Leave until a set later date / Test for a leak, then remove
- *It depends on:* bladder size and past bladder trouble, leak at the join, blood clots in urine, urine output, prostate size
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`nephro-315`, draft</sub>

</details>

<details>
<summary><b>Living kidney donation</b> (4)</summary>

**Donate now or after having children in a woman who offers a kidney?**

- *When:* Prevent and screen · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Donate now with pregnancy counseling / Wait until childbearing is complete / Offer another donor or paired exchange
- *It depends on:* childbearing plans and age, past high blood pressure in pregnancy, blood pressure now, recipient urgency, other donors, time since last birth
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* KDIGO: living kidney donor evaluation
- *Documents:* [KDIGO Clinical Practice Guideline on the Evaluation and Care of Living Kidney Donors](https://doi.org/10.1097/tp.0000000000001769) (2017)
- <sub>`nephro-204`, checked by an AI acting as a specialist</sub>

**Test a donor candidate with African ancestry for APOL1 variants before deciding?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Test with counseling before approval / Discuss risk and proceed without testing / Decline without testing for strong family history
- *It depends on:* ancestry, family kidney failure, age, eGFR and urine albumin, blood pressure, candidate wishes about genetic results
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* KDIGO: living kidney donor evaluation; OPTN: living donor evaluation
- *Documents:* [KDIGO Clinical Practice Guideline on the Evaluation and Care of Living Kidney Donors](https://doi.org/10.1097/tp.0000000000001769) (2017)
- <sub>`nephro-205`, checked by an AI acting as a specialist</sub>

**Approve a living kidney donor candidate with a borderline risk factor?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Approve / Decline / Defer and retest or treat
- *It depends on:* age, measured kidney function, blood pressure, APOL1 genotype, glucose and weight, family history of kidney disease
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* OPTN: living donor evaluation
- *Documents:* [KDIGO Clinical Practice Guideline on the Evaluation and Care of Living Kidney Donors](https://doi.org/10.1097/tp.0000000000001769) (2017)
- <sub>`nephro-057`, checked by an AI acting as a specialist</sub>

**Treat a past kidney donor with eGFR in the 50s as having kidney disease?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Yearly donor check only / Manage as chronic kidney disease in primary care / Refer to nephrology for albumin or a falling trend
- *It depends on:* time since donation, eGFR trend, urine albumin, blood pressure, diabetes, age
- *AI:* ● recommends. Today: early research
- *Guidance to check:* KDIGO: living kidney donor evaluation
- *Documents:* [KDIGO Clinical Practice Guideline on the Evaluation and Care of Living Kidney Donors](https://doi.org/10.1097/tp.0000000000001769) (2017)
- <sub>`nephro-206`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Lupus nephritis</b> (8)</summary>

**Start an anticoagulant when a lupus kidney biopsy shows antiphospholipid damage?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Warfarin / Low-dose aspirin only / Immune drugs alone / Anticoagulant with plasma exchange and steroids for catastrophic disease
- *It depends on:* antiphospholipid antibody pattern, past clot or pregnancy loss, platelets, bleeding risk, ADAMTS13 and complement tests, active nephritis
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NKF: lupus nephritis
- *Documents:* [KDIGO 2024 Clinical Practice Guideline for the management of LUPUS NEPHRITIS](https://doi.org/10.1016/j.kint.2023.09.002) (2024); [Comparative analysis of lupus nephritis guidelines: ACR 2025, EULAR 2025, and KDIGO 2024](https://doi.org/10.1093/ndt/gfag106) (2026)
- <sub>`nephro-207`, checked by an AI acting as a specialist</sub>

**Start immune drugs for class V lupus nephritis without nephrotic syndrome?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Mycophenolate with a calcineurin inhibitor and steroids / Mycophenolate with steroids / Kidney protection and hydroxychloroquine only
- *It depends on:* urine protein trend, serum albumin, eGFR, lupus activity elsewhere, blood pressure, pregnancy plans
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR (rheumatology): lupus nephritis
- *Documents:* [Comparative analysis of lupus nephritis guidelines: ACR 2025, EULAR 2025, and KDIGO 2024](https://doi.org/10.1093/ndt/gfag106) (2026); [2024 American College of Rheumatology (ACR) Guideline for the Screening, Treatment, and…](https://doi.org/10.1002/art.43212) (2025)
- *Also faced in:* [Rheumatology](rheumatology.md)
- <sub>`nephro-208`, checked by an AI acting as a specialist</sub>

**Start steroid pulses for suspected lupus nephritis before the kidney biopsy?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Steroid pulses now and biopsy within days / Biopsy first / Treat without biopsy when it is unsafe
- *It depends on:* creatinine trend, urine sediment, complement and DNA antibody levels, infection, time to biopsy, platelet count
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR (rheumatology): lupus nephritis
- *Documents:* [Comparative analysis of lupus nephritis guidelines: ACR 2025, EULAR 2025, and KDIGO 2024](https://doi.org/10.1093/ndt/gfag106) (2026); [2024 American College of Rheumatology (ACR) Guideline for the Screening, Treatment, and…](https://doi.org/10.1002/art.43212) (2025)
- <sub>`nephro-209`, checked by an AI acting as a specialist</sub>

**Which drug to add to mycophenolate and steroids for active lupus nephritis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Belimumab / Voclosporin or tacrolimus / Obinutuzumab / No third drug
- *It depends on:* biopsy class and scarring, urine protein, eGFR, lupus activity outside the kidneys, blood pressure, pregnancy plans
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR (rheumatology): lupus nephritis; FDA: obinutuzumab label
- *Documents:* [Comparative analysis of lupus nephritis guidelines: ACR 2025, EULAR 2025, and KDIGO 2024](https://doi.org/10.1093/ndt/gfag106) (2026); [KDOQI US Commentary on the KDIGO 2024 Clinical Practice Guideline for the Management of Lupus…](https://doi.org/10.1053/j.ajkd.2026.05.002) (2026); [2024 American College of Rheumatology (ACR) Guideline for the Screening, Treatment, and…](https://doi.org/10.1002/art.43212) (2025)
- <sub>`nephro-058`, checked by an AI acting as a specialist</sub>

**Which first drug with steroids for lupus nephritis with crescents and fast-falling eGFR?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Mycophenolate plus belimumab / Low-dose cyclophosphamide plus belimumab / Higher-dose cyclophosphamide / Mycophenolate plus obinutuzumab
- *It depends on:* creatinine trend, crescents and cell death on biopsy, fertility plans, past cyclophosphamide, adherence, infection
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR (rheumatology): lupus nephritis
- *Documents:* [Comparative analysis of lupus nephritis guidelines: ACR 2025, EULAR 2025, and KDIGO 2024](https://doi.org/10.1093/ndt/gfag106) (2026); [2024 American College of Rheumatology (ACR) Guideline for the Screening, Treatment, and…](https://doi.org/10.1002/art.43212) (2025)
- <sub>`nephro-210`, checked by an AI acting as a specialist</sub>

**Add an SGLT2 inhibitor for leftover urine protein in quiet lupus nephritis?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Add an SGLT2 inhibitor / Maximize ACE inhibitor or ARB first / Repeat biopsy for hidden activity
- *It depends on:* eGFR, urine protein trend, months of stable disease, infection risk, steroid dose, blood pressure drugs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR (rheumatology): lupus nephritis
- *Documents:* [Comparative analysis of lupus nephritis guidelines: ACR 2025, EULAR 2025, and KDIGO 2024](https://doi.org/10.1093/ndt/gfag106) (2026)
- <sub>`nephro-211`, checked by an AI acting as a specialist</sub>

**Continue immune drugs after a patient with lupus nephritis starts dialysis?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue for months in case kidneys recover / Taper to what other organs need / Stop all but hydroxychloroquine
- *It depends on:* weeks on dialysis, urine output, scarring on biopsy, lupus activity elsewhere, infection, transplant plans
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NKF: lupus nephritis
- *Documents:* [CARI Guidelines Commentary on the KDIGO Clinical Practice Guideline for the Management of…](https://doi.org/10.1111/nep.70119) (2025); [KDIGO 2024 Clinical Practice Guideline for the management of LUPUS NEPHRITIS](https://doi.org/10.1016/j.kint.2023.09.002) (2024)
- <sub>`nephro-212`, checked by an AI acting as a specialist</sub>

**Stop maintenance immune drugs after years of remission in lupus nephritis?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue low-dose maintenance / Taper slowly and stop, keeping hydroxychloroquine / Repeat biopsy before deciding
- *It depends on:* years in complete remission, past flares, repeat biopsy activity, complement and DNA antibody levels, pregnancy plans, drug side effects
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR (rheumatology): lupus nephritis; KDIGO: lupus nephritis
- *Documents:* [KDIGO 2024 Clinical Practice Guideline for the management of LUPUS NEPHRITIS](https://doi.org/10.1016/j.kint.2023.09.002) (2024); [Comparative analysis of lupus nephritis guidelines: ACR 2025, EULAR 2025, and KDIGO 2024](https://doi.org/10.1093/ndt/gfag106) (2026); [2024 American College of Rheumatology (ACR) Guideline for the Screening, Treatment, and…](https://doi.org/10.1002/art.43212) (2025)
- *Also faced in:* [Rheumatology](rheumatology.md)
- <sub>`nephro-213`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Membranous nephropathy</b> (6)</summary>

**Which cancer search to order when membranous nephropathy is found?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Routine screening for age only / Add chest CT and targeted tests / Whole-body PET scan
- *It depends on:* age, smoking, weight loss, antibody result, antigen on biopsy, cancer screening up to date
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NKF: glomerular disease
- *Documents:* [CARI Guidelines Commentary on the KDIGO Clinical Practice Guideline for the Management of…](https://doi.org/10.1111/nep.70119) (2025)
- <sub>`nephro-214`, checked by an AI acting as a specialist</sub>

**Accept a positive anti-PLA2R antibody as the diagnosis, or biopsy the kidney?**

- *When:* Diagnose · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Diagnose without biopsy / Biopsy now / Repeat the antibody and biopsy if kidney function falls
- *It depends on:* antibody level, eGFR and its trend, diabetes, lupus tests, hepatitis or cancer clues, bleeding risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NKF: glomerular disease
- *Documents:* [CARI Guidelines Commentary on the KDIGO Clinical Practice Guideline for the Management of…](https://doi.org/10.1111/nep.70119) (2025)
- <sub>`nephro-215`, checked by an AI acting as a specialist</sub>

**Hold rituximab and treat the virus first when membranous nephropathy comes with hepatitis B?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Antiviral first and delay immune drugs / Antiviral and rituximab together / Antiviral with supportive care only
- *It depends on:* hepatitis B DNA level, liver tests, antibody result, serum albumin, speed of eGFR loss, past clot
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NKF: glomerular disease; AASLD: hepatitis B
- *Documents:* [CARI Guidelines Commentary on the KDIGO Clinical Practice Guideline for the Management of…](https://doi.org/10.1111/nep.70119) (2025)
- <sub>`nephro-216`, checked by an AI acting as a specialist</sub>

**Start an anti-CD20 drug for membranous nephropathy now or watch for spontaneous remission?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Supportive care and recheck antibody / Obinutuzumab or rituximab / Cyclophosphamide with steroids / Calcineurin inhibitor
- *It depends on:* anti-PLA2R level trend, urine protein, eGFR, serum albumin, months of supportive care, clot history
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NKF: glomerular disease; FDA: obinutuzumab label
- *Documents:* [Targeting B cells in immune-mediated kidney diseases: conclusions from a Kidney Disease:…](https://doi.org/10.1016/j.kint.2026.02.029) (2026); [CARI Guidelines Commentary on the KDIGO Clinical Practice Guideline for the Management of…](https://doi.org/10.1111/nep.70119) (2025); [FDA Approves Obinutuzumab as First Therapy for Membranous Nephropathy](https://www.ajmc.com/view/fda-approves-obinutuzumab-as-first-therapy-for-membranous-nephropathy) (2026)
- <sub>`nephro-059`, checked by an AI acting as a specialist</sub>

**Which treatment when membranous nephropathy fails to respond to rituximab?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Cyclophosphamide with steroids / Obinutuzumab / Add a calcineurin inhibitor / Refer to a trial center
- *It depends on:* antibody level, drug level or anti-drug antibodies, eGFR, serum albumin, fertility plans, infection history
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NKF: glomerular disease; FDA: obinutuzumab label
- *Documents:* [CARI Guidelines Commentary on the KDIGO Clinical Practice Guideline for the Management of…](https://doi.org/10.1111/nep.70119) (2025); [FDA Approves Obinutuzumab as First Therapy for Membranous Nephropathy](https://www.ajmc.com/view/fda-approves-obinutuzumab-as-first-therapy-for-membranous-nephropathy) (2026)
- <sub>`nephro-217`, checked by an AI acting as a specialist</sub>

**Repeat rituximab or stop when the antibody has cleared but urine protein stays high?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop and keep supportive care / Repeat rituximab / Repeat biopsy
- *It depends on:* antibody trend, months since treatment, urine protein trend, serum albumin, eGFR, scarring on biopsy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NKF: glomerular disease
- *Documents:* [CARI Guidelines Commentary on the KDIGO Clinical Practice Guideline for the Management of…](https://doi.org/10.1111/nep.70119) (2025)
- <sub>`nephro-218`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Mineral and bone disorder</b> (9)</summary>

**Do a bone biopsy before starting a bone drug in advanced kidney disease?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Use blood turnover markers / Bone biopsy / Treat without either
- *It depends on:* unexplained fracture or bone pain, parathyroid hormone, bone alkaline phosphatase, aluminum exposure, local pathology skill, drug planned
- *AI:* ● recommends. Today: early research
- *Guidance to check:* KDIGO: mineral and bone disorder
- *Documents:* [KDIGO 2017 Clinical Practice Guideline Update for the Diagnosis, Evaluation, Prevention, and…](https://doi.org/10.1016/j.kisu.2017.04.001) (2017); [Chronic kidney disease-mineral and bone disorder: conclusions from a Kidney Disease: Improving…](https://doi.org/10.1016/j.kint.2024.11.013) (2025); [Bone turnover markers in the management of CKD-associated osteoporosis-a European consensus](https://doi.org/10.1093/ndt/gfag033) (2026)
- <sub>`nephro-219`, checked by an AI acting as a specialist</sub>

**Biopsy painful skin lesions for calciphylaxis, or treat on clinical signs?**

- *When:* Diagnose · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Treat on clinical signs / Skin biopsy at the edge / Imaging and repeat exam
- *It depends on:* lesion site and look, dialysis status, warfarin use, calcium, phosphate and parathyroid hormone, infection signs, wound healing risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- *Also faced in:* [Dermatology](dermatology.md)
- <sub>`nephro-220`, checked by an AI acting as a specialist</sub>

**Refer a dialysis patient with severe hyperparathyroidism for parathyroidectomy or continue drugs?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue calcimimetic and vitamin D analog / Refer for parathyroidectomy / Switch to intravenous calcimimetic
- *It depends on:* parathyroid hormone trend, calcium, phosphate, calcimimetic response, bone pain or fracture, transplant candidacy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NKF: mineral and bone disorder
- *Documents:* [KDIGO 2017 Clinical Practice Guideline Update for the Diagnosis, Evaluation, Prevention, and…](https://doi.org/10.1016/j.kisu.2017.04.001) (2017); [Chronic kidney disease-mineral and bone disorder: conclusions from a Kidney Disease: Improving…](https://doi.org/10.1016/j.kint.2024.11.013) (2025)
- <sub>`nephro-061`, checked by an AI acting as a specialist</sub>

**Start active vitamin D for raised parathyroid hormone before dialysis, or correct other causes first?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Correct vitamin D, phosphate and calcium intake and watch / Start calcitriol or an analog / Extended-release calcifediol
- *It depends on:* parathyroid hormone trend, calcium, phosphate, vitamin D level, eGFR, bone pain
- *AI:* ● recommends. Today: early research
- *Guidance to check:* KDIGO: mineral and bone disorder; FDA: extended-release calcifediol label
- *Documents:* [KDIGO 2017 Clinical Practice Guideline Update for the Diagnosis, Evaluation, Prevention, and…](https://doi.org/10.1016/j.kisu.2017.04.001) (2017); [Chronic kidney disease-mineral and bone disorder: conclusions from a Kidney Disease: Improving…](https://doi.org/10.1016/j.kint.2024.11.013) (2025)
- <sub>`nephro-221`, checked by an AI acting as a specialist</sub>

**Which bone drug for osteoporosis when eGFR is under 30 or on dialysis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Correct mineral problems and prevent falls first / Denosumab with close calcium checks / Reduced-exposure bisphosphonate / Bone-building drug for low turnover
- *It depends on:* fracture history, parathyroid hormone and bone turnover markers, calcium and vitamin D, dialysis status, heart disease or stroke, ability to monitor calcium
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* KDIGO: mineral and bone disorder; FDA: denosumab label
- *Documents:* [KDIGO 2017 Clinical Practice Guideline Update for the Diagnosis, Evaluation, Prevention, and…](https://doi.org/10.1016/j.kisu.2017.04.001) (2017); [Chronic kidney disease-mineral and bone disorder: conclusions from a Kidney Disease: Improving…](https://doi.org/10.1016/j.kint.2024.11.013) (2025); [Bone turnover markers in the management of CKD-associated osteoporosis-a European consensus](https://doi.org/10.1093/ndt/gfag033) (2026)
- *Also faced in:* [Endocrinology and diabetes](endocrinology-and-diabetes.md)
- <sub>`nephro-222`, checked by an AI acting as a specialist</sub>

**Which phosphate-lowering drug for a dialysis patient with persistently high phosphate?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Calcium-based binder / Non-calcium binder / Add tenapanor / Diet and dialysis changes only
- *It depends on:* phosphate trend, calcium, vascular calcification, pill burden, iron stores, bowel habit
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NKF: mineral and bone disorder; FDA: tenapanor label
- *Documents:* [KDIGO 2017 Clinical Practice Guideline Update for the Diagnosis, Evaluation, Prevention, and…](https://doi.org/10.1016/j.kisu.2017.04.001) (2017); [Chronic kidney disease-mineral and bone disorder: conclusions from a Kidney Disease: Improving…](https://doi.org/10.1016/j.kint.2024.11.013) (2025)
- <sub>`nephro-060`, checked by an AI acting as a specialist</sub>

**Which treatment plan for confirmed calciphylaxis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stop warfarin, calcium and vitamin D with wound and pain care / Add sodium thiosulfate / Treat high parathyroid hormone / Comfort-focused care
- *It depends on:* warfarin need, parathyroid hormone, calcium and phosphate, wound infection, pain, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`nephro-223`, checked by an AI acting as a specialist</sub>

**Start calcium by vein or by mouth as calcium falls after parathyroid surgery in a dialysis patient?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Oral calcium with calcitriol / Calcium infusion and calcitriol / High-calcium dialysate
- *It depends on:* calcium trend, symptoms or QT interval, alkaline phosphatase before surgery, magnesium, gut absorption, next dialysis
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`nephro-224`, checked by an AI acting as a specialist</sub>

**Cut back calcium and vitamin D drugs when parathyroid hormone is very low on dialysis?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Lower active vitamin D and calcimimetic / Switch off calcium binders / Lower dialysate calcium / Leave unchanged and recheck
- *It depends on:* parathyroid hormone trend, calcium, bone alkaline phosphatase, vascular calcification, fracture, past parathyroid surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* KDIGO: mineral and bone disorder
- *Documents:* [KDIGO 2017 Clinical Practice Guideline Update for the Diagnosis, Evaluation, Prevention, and…](https://doi.org/10.1016/j.kisu.2017.04.001) (2017); [Chronic kidney disease-mineral and bone disorder: conclusions from a Kidney Disease: Improving…](https://doi.org/10.1016/j.kint.2024.11.013) (2025)
- <sub>`nephro-225`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Missed dialysis</b> (1)</summary>

**Phone, visit or send a welfare check when a dialysis patient misses a session and is silent?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Call the patient and emergency contact / Send a social worker or nurse to visit / Ask police for a welfare check today
- *It depends on:* days since last dialysis, usual potassium and fluid gain, past missed sessions, lives alone, emergency contact reached
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`nephro-297`, draft</sub>

</details>

<details>
<summary><b>Peritoneal dialysis peritonitis</b> (7)</summary>

**Give antibiotics before a colonoscopy or gynecologic procedure in a patient on peritoneal dialysis?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Antibiotic before the procedure with an empty belly / Empty the belly only / Delay a nonurgent procedure
- *It depends on:* procedure and planned biopsy, belly drained or full, past peritonitis, antibiotic allergy, valve disease, bowel preparation
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ISPD: peritonitis
- *Documents:* [ISPD peritonitis guideline recommendations: 2022 update on prevention and treatment](https://doi.org/10.1177/08968608221080586) (2022)
- <sub>`nephro-226`, checked by an AI acting as a specialist</sub>

**Give preventive antibiotics tonight after peritoneal dialysis tubing was contaminated?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Change the transfer set and give antibiotics / Change the set and watch the fluid / Bring in for cell count and treat as peritonitis
- *It depends on:* whether the clamp was open or closed, whether fluid ran in, time since event, cloudy fluid or pain, antibiotic allergy, distance from unit
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ISPD: peritonitis
- *Documents:* [ISPD peritonitis guideline recommendations: 2022 update on prevention and treatment](https://doi.org/10.1177/08968608221080586) (2022)
- <sub>`nephro-227`, checked by an AI acting as a specialist</sub>

**Start antibiotics for cloudy dialysis fluid and pain before the cell count is back?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Send fluid and start intraperitoneal antibiotics now / Hold antibiotics only if the count is back within the hour and the patient is well / Admit, treat and image abdomen
- *It depends on:* fluid clarity, abdominal pain, fever or low blood pressure, recent technique break, prior organisms, time to result
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ISPD: peritonitis
- *Documents:* [ISPD peritonitis guideline recommendations: 2022 update on prevention and treatment](https://doi.org/10.1177/08968608221080586) (2022)
- <sub>`nephro-026`, checked by an AI acting as a specialist</sub>

**Take the catheter out as soon as yeast grows from peritoneal dialysis fluid?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Remove at once and give an antifungal / Stabilize, start antifungal and remove within a day / Comfort care without surgery if that fits goals
- *It depends on:* culture or stain result, belly signs and sepsis, recent antibiotics, surgeon availability, temporary hemodialysis access, prior peritonitis
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ISPD: peritonitis
- *Documents:* [ISPD peritonitis guideline recommendations: 2022 update on prevention and treatment](https://doi.org/10.1177/08968608221080586) (2022)
- <sub>`nephro-228`, checked by an AI acting as a specialist</sub>

**What next when an exit-site or tunnel infection has not cleared with antibiotics?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Extend or change antibiotics / Shave the outer cuff or move the exit site / Remove and replace in one operation / Remove and rest on hemodialysis
- *It depends on:* organism, weeks of treatment, tunnel swelling or ultrasound, peritonitis present, exposed cuff, other dialysis options
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ISPD: catheter-related infection
- *Documents:* [ISPD Catheter-related Infection Recommendations: 2023 Update](https://doi.org/10.1177/08968608231172740) (2023)
- <sub>`nephro-229`, checked by an AI acting as a specialist</sub>

**Treat peritonitis at home or in hospital in a patient on peritoneal dialysis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* First dose in the unit, then home with a next-day check / Short observation, then decide / Admit
- *It depends on:* blood pressure and fever, pain, bowel symptoms, ability to add antibiotics to bags, fluid balance, help at home
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ISPD: peritonitis
- <sub>`nephro-266`, draft</sub>

**Remove the peritoneal dialysis catheter when peritonitis has not cleared by day 5?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Remove catheter and switch to hemodialysis / Continue adjusted antibiotics while cell count falls / Remove and operate for bowel perforation
- *It depends on:* effluent cell count trend, organism, sepsis or bowel perforation signs, tunnel infection, abdominal imaging, relapse history
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ISPD: peritonitis
- *Documents:* [ISPD peritonitis guideline recommendations: 2022 update on prevention and treatment](https://doi.org/10.1177/08968608221080586) (2022)
- <sub>`nephro-062`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Peritoneal dialysis problems</b> (5)</summary>

**Is new fluid around the right lung in a peritoneal dialysis patient a leak through the diaphragm?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Stop exchanges and drain the chest for glucose testing / Raise fluid removal as for overload / Test for infection or cancer
- *It depends on:* breathlessness, side of the fluid, poor drain volumes, pleural fluid glucose against blood glucose, heart failure signs, time since starting
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`nephro-230`, checked by an AI acting as a specialist</sub>

**Leave peritoneal dialysis when CT suggests encapsulating sclerosis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Move to hemodialysis and feed by vein if needed / Add steroid or tamoxifen / Refer to an expert bowel surgeon / Continue with close scans if no symptoms
- *It depends on:* bowel blockage or weight loss, years on peritoneal dialysis, recent peritonitis, scan findings, filtration change, transplant plans
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ISPD: encapsulating peritoneal sclerosis
- <sub>`nephro-231`, checked by an AI acting as a specialist</sub>

**Rest, lower volumes or operate for a leak or hernia on peritoneal dialysis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Small volumes lying down / Pause with temporary hemodialysis / Repair surgery then gradual restart / Permanent change to hemodialysis
- *It depends on:* weeks since catheter placement, leak site, hernia size and strangulation signs, remaining urine output, belly pressure, surgical risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ISPD: peritoneal access
- <sub>`nephro-232`, checked by an AI acting as a specialist</sub>

**What to change when peritoneal dialysis no longer removes enough fluid?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Shorter dwells on a night machine / Icodextrin for the long dwell / Diuretic and less salt / Move to hemodialysis
- *It depends on:* membrane test result, remaining urine output, dwell length, salt intake, blood glucose, catheter drainage
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ISPD: peritoneal membrane dysfunction
- <sub>`nephro-233`, checked by an AI acting as a specialist</sub>

**What to try first when peritoneal dialysis fluid will not drain?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Laxatives and position change / Flush or clot-dissolving drug / Reposition by wire or keyhole surgery / Temporary hemodialysis
- *It depends on:* constipation, days since placement, fibrin or blood in fluid, inflow or outflow problem, catheter position on X-ray, fluid retained
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ISPD: peritoneal access
- <sub>`nephro-234`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Poisoning needing dialysis</b> (5)</summary>

**Dialyze a drowsy kidney patient with gabapentin, pregabalin or baclofen build-up, or wait it out?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Hold the drug and support breathing / Dialysis now / Bring the next planned session forward
- *It depends on:* coma or breathing failure, eGFR or dialysis status, which drug, single overdose or build-up, withdrawal risk, existing dialysis access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* EXTRIP: baclofen poisoning; EXTRIP: gabapentin and pregabalin poisoning
- *Documents:* [Extracorporeal Treatment for Gabapentin and Pregabalin Poisoning: Systematic Review and…](https://doi.org/10.1053/j.ajkd.2021.06.027) (2022); [Recommendations from the EXTRIP workgroup on extracorporeal treatment for baclofen poisoning](https://doi.org/10.1016/j.kint.2021.07.014) (2021)
- *Also faced in:* [Medication safety and care transitions](medication-safety-and-care-transitions.md)
- <sub>`nephro-235`, checked by an AI acting as a specialist</sub>

**Dialyze for methotrexate toxicity with kidney injury when glucarpidase is delayed?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Folinic acid, alkaline fluids and urgent glucarpidase / Dialysis for kidney failure itself / High-flux dialysis to remove drug
- *It depends on:* methotrexate level and hours since dose, creatinine trend, folinic acid and fluids given, glucarpidase arrival time, high or low dose, blood counts
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* EXTRIP: methotrexate poisoning; FDA: glucarpidase label
- *Documents:* [Extracorporeal Treatment for Methotrexate Poisoning: Systematic Review and Recommendations…](https://doi.org/10.2215/cjn.08030621) (2022)
- <sub>`nephro-236`, checked by an AI acting as a specialist</sub>

**Start dialysis for lithium, salicylate or metformin poisoning?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start dialysis now / Repeat level in hours and treat medically / Transfer to a dialysis center
- *It depends on:* drug level and trend, kidney function, mental status, pH and lactate, breathing failure or shock, sustained-release product
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* EXTRIP: extracorporeal treatment in poisoning
- *Documents:* [Extracorporeal Treatment for Salicylate Poisoning: Systematic Review and Recommendations From…](https://doi.org/10.1016/j.annemergmed.2015.03.031) (2015); [Extracorporeal Treatment for Lithium Poisoning: Systematic Review and Recommendations from the…](https://doi.org/10.2215/cjn.10021014) (2015); [Extracorporeal Treatment for Metformin Poisoning: Systematic Review and Recommendations From…](https://doi.org/10.1097/ccm.0000000000001002) (2015); [Renal replacement therapies and adherence to EXTRIP consensus criteria in lithium poisoning:…](https://doi.org/10.55633/s3me/040.2026) (2026)
- <sub>`nephro-063`, checked by an AI acting as a specialist</sub>

**Start dialysis for severe valproate poisoning, or use carnitine and supportive care?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Dialysis with carnitine / Carnitine and repeat levels / Continuous dialysis if hemodialysis is not at hand
- *It depends on:* valproate level and trend, ammonia, coma or breathing failure, brain swelling, blood pressure, pH
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* EXTRIP: valproic acid poisoning
- *Documents:* [Extracorporeal treatment for valproic acid poisoning: systematic review and recommendations…](https://doi.org/10.3109/15563650.2015.1035441) (2015)
- <sub>`nephro-237`, checked by an AI acting as a specialist</sub>

**Intermittent or continuous dialysis for a poisoned patient with low blood pressure?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Intermittent hemodialysis with pressure support / Continuous dialysis at high dose / Intermittent then continuous / Transfer
- *It depends on:* drug and how dialyzable it is, vasopressor dose, brain swelling, machines on site, rebound risk, transfer time
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* EXTRIP: extracorporeal treatment in poisoning
- *Documents:* [Extracorporeal treatment for valproic acid poisoning: systematic review and recommendations…](https://doi.org/10.3109/15563650.2015.1035441) (2015); [Extracorporeal Treatment for Lithium Poisoning: Systematic Review and Recommendations from the…](https://doi.org/10.2215/cjn.10021014) (2015); [Extracorporeal Treatment for Metformin Poisoning: Systematic Review and Recommendations From…](https://doi.org/10.1097/ccm.0000000000001002) (2015)
- <sub>`nephro-238`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Polycystic kidney disease</b> (10)</summary>

**Screen an adult with polycystic kidney disease for brain aneurysm with MRI angiography?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Screen now / Do not screen / Screen only after discussing implications
- *It depends on:* family history of aneurysm, bleed or sudden death, own past brain bleed, life expectancy, high-risk job, planned major surgery, patient preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NKF: polycystic kidney disease; AHA: unruptured brain aneurysm
- *Documents:* [KDIGO 2025 Clinical Practice Guideline for the Evaluation, Management, and Treatment of…](https://doi.org/10.1016/j.kint.2024.07.009) (2025); [KDIGO 2025 Clinical Practice Guideline for ADPKD: a commentary on intracranial aneurysms and…](https://doi.org/10.1093/ndt/gfag096) (2026)
- <sub>`nephro-027`, checked by an AI acting as a specialist</sub>

**Test a child or young adult at risk of polycystic kidney disease with imaging or genetics?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Blood pressure checks only / Ultrasound / Genetic testing
- *It depends on:* age, family variant known, blood pressure, symptoms, living donor plans, insurance and privacy concerns
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* NKF: genetic testing in kidney disease; NKF: polycystic kidney disease
- *Documents:* [KDIGO 2025 Clinical Practice Guideline for the Evaluation, Management, and Treatment of…](https://doi.org/10.1016/j.kint.2024.07.009) (2025); [Advancing Genetic Testing in Kidney Diseases: Report From a National Kidney Foundation Working…](https://doi.org/10.1053/j.ajkd.2024.05.010) (2024)
- <sub>`nephro-064`, checked by an AI acting as a specialist</sub>

**Order gene testing when kidney cysts do not fit typical polycystic kidney disease?**

- *When:* Diagnose · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Kidney gene panel / Repeat imaging in a year / Diagnose from imaging alone
- *It depends on:* family history, kidney size, eGFR out of line with cysts, liver cysts, diabetes or gout in family, living donor plans
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NKF: polycystic kidney disease; NKF: genetic testing in kidney disease
- *Documents:* [KDIGO 2025 Clinical Practice Guideline for the Evaluation, Management, and Treatment of…](https://doi.org/10.1016/j.kint.2024.07.009) (2025); [Advancing Genetic Testing in Kidney Diseases: Report From a National Kidney Foundation Working…](https://doi.org/10.1053/j.ajkd.2024.05.010) (2024)
- <sub>`nephro-239`, checked by an AI acting as a specialist</sub>

**Remove a polycystic kidney before transplant, at transplant, or not at all?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Leave both kidneys / Remove one before or at transplant / Remove both / Block the arteries instead
- *It depends on:* space for the graft on scan, repeated infection or bleeding, pain, urine output, blood transfusion risk, living donor date
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NKF: polycystic kidney disease
- *Documents:* [KDIGO 2025 Clinical Practice Guideline for the Evaluation, Management, and Treatment of…](https://doi.org/10.1016/j.kint.2024.07.009) (2025); [KDOQI US Commentary on the KDIGO 2025 Clinical Practice Guideline for the Evaluation,…](https://doi.org/10.1053/j.ajkd.2025.11.006) (2026)
- <sub>`nephro-240`, checked by an AI acting as a specialist</sub>

**Start tolvaptan in an adult with autosomal dominant polycystic kidney disease?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start tolvaptan / Blood pressure control and monitoring / Measure kidney volume first
- *It depends on:* total kidney volume, eGFR decline, age, liver tests, ability to tolerate high urine output, pregnancy plans
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* KDIGO: polycystic kidney disease; FDA: tolvaptan label
- *Documents:* [KDIGO 2025 Clinical Practice Guideline for the Evaluation, Management, and Treatment of…](https://doi.org/10.1016/j.kint.2024.07.009) (2025); [KDOQI US Commentary on the KDIGO 2025 Clinical Practice Guideline for the Evaluation,…](https://doi.org/10.1053/j.ajkd.2025.11.006) (2026)
- <sub>`nephro-028`, checked by an AI acting as a specialist</sub>

**Treat fever and flank pain in polycystic kidney disease as a cyst infection?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Longer antibiotic course that enters cysts / Usual kidney infection course / Image and drain a large infected cyst
- *It depends on:* temperature and vital signs, urine and blood cultures, kidney transplant, stone or blockage on scan, PET result, recent instruments
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NKF: polycystic kidney disease
- *Documents:* [KDIGO 2025 Clinical Practice Guideline for the Evaluation, Management, and Treatment of…](https://doi.org/10.1016/j.kint.2024.07.009) (2025); [KDOQI US Commentary on the KDIGO 2025 Clinical Practice Guideline for the Evaluation,…](https://doi.org/10.1053/j.ajkd.2025.11.006) (2026)
- <sub>`nephro-241`, checked by an AI acting as a specialist</sub>

**Which treatment for a painful, very large polycystic liver?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Somatostatin analog / Drain and seal a dominant cyst / Partial liver removal / Liver or liver-kidney transplant
- *It depends on:* cyst size and spread, nutrition and weight loss, sex and estrogen use, eGFR, portal vein pressure, past surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NKF: polycystic kidney disease
- *Documents:* [KDIGO 2025 Clinical Practice Guideline for the Evaluation, Management, and Treatment of…](https://doi.org/10.1016/j.kint.2024.07.009) (2025); [KDOQI US Commentary on the KDIGO 2025 Clinical Practice Guideline for the Evaluation,…](https://doi.org/10.1053/j.ajkd.2025.11.006) (2026)
- <sub>`nephro-242`, checked by an AI acting as a specialist</sub>

**Aim for systolic pressure near 110 in a young adult with polycystic kidney disease?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Aim for near 110 / Aim for under 120 / Keep the usual under 130 goal
- *It depends on:* age under 50, eGFR over 60, home blood pressure, dizziness, pregnancy plans, aneurysm
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NKF: polycystic kidney disease
- *Documents:* [KDIGO 2025 Clinical Practice Guideline for the Evaluation, Management, and Treatment of…](https://doi.org/10.1016/j.kint.2024.07.009) (2025); [KDIGO 2025 Clinical Practice Guideline for ADPKD: a commentary on intracranial aneurysms and…](https://doi.org/10.1093/ndt/gfag096) (2026)
- <sub>`nephro-243`, checked by an AI acting as a specialist</sub>

**Release the next tolvaptan supply when the liver test is overdue?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Hold the supply until the result is back / Get a same-day test, then release / Call the prescriber about stopping
- *It depends on:* last liver test date and result, months on the drug, tiredness or dark urine, tablets left, past missed tests
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* FDA: Tolvaptan liver injury monitoring
- <sub>`nephro-311`, draft</sub>

**Restart tolvaptan after a rise in liver enzymes?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop for good / Hold and restart with frequent tests when mild / Continue with weekly tests
- *It depends on:* size of the rise, bilirubin, symptoms, other liver causes, months on drug, kidney risk class
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: tolvaptan label
- *Documents:* [KDIGO 2025 Clinical Practice Guideline for the Evaluation, Management, and Treatment of…](https://doi.org/10.1016/j.kint.2024.07.009) (2025); [KDOQI US Commentary on the KDIGO 2025 Clinical Practice Guideline for the Evaluation,…](https://doi.org/10.1053/j.ajkd.2025.11.006) (2026)
- <sub>`nephro-244`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Rapidly progressive nephritis</b> (9)</summary>

**Do falling eGFR with blood and protein in urine need same-day rapidly progressive nephritis workup?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Same-day admission and serology / Urgent clinic in days / Routine workup
- *It depends on:* creatinine trend, red cell casts, ANCA and anti-GBM, lung hemorrhage, rash, complement levels
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NKF: glomerular disease; ACR (rheumatology): vasculitis
- *Documents:* [Executive summary of the KDIGO 2024 Clinical Practice Guideline for the Management of…](https://doi.org/10.1016/j.kint.2023.10.009) (2024); [KDOQI US Commentary on the KDIGO 2024 Clinical Practice Guideline for the Management of…](https://doi.org/10.1053/j.ajkd.2025.12.002) (2026)
- <sub>`nephro-029`, checked by an AI acting as a specialist</sub>

**Give full, reduced or no immune treatment to a frail adult over 80 with ANCA nephritis?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Rituximab with rapid steroid taper / Low-dose cyclophosphamide with short steroids / Dialysis or symptom care without immune drugs
- *It depends on:* frailty, creatinine or dialysis need, lung bleeding, scarring on biopsy, infection risk, patient goals
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ACR (rheumatology): vasculitis; KDIGO: ANCA vasculitis
- *Documents:* [Executive summary of the KDIGO 2024 Clinical Practice Guideline for the Management of…](https://doi.org/10.1016/j.kint.2023.10.009) (2024); [KDOQI US Commentary on the KDIGO 2024 Clinical Practice Guideline for the Management of…](https://doi.org/10.1053/j.ajkd.2025.12.002) (2026)
- <sub>`nephro-245`, checked by an AI acting as a specialist</sub>

**Start plasma exchange for anti-glomerular basement membrane disease already needing dialysis?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Plasma exchange with immunosuppression / Supportive dialysis only
- *It depends on:* lung hemorrhage, crescents on biopsy, days on dialysis, antibody level, ANCA co-positivity, urine output
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* KDIGO: glomerular diseases; ASFA: therapeutic apheresis
- *Documents:* [Executive summary of the KDIGO 2021 Guideline for the Management of Glomerular Diseases](https://doi.org/10.1016/j.kint.2021.05.015) (2021); [CARI Guidelines Commentary on the KDIGO Clinical Practice Guideline for the Management of…](https://doi.org/10.1111/nep.70119) (2025); [Guidelines on the Use of Therapeutic Apheresis in Clinical Practice-Evidence-Based Approach…](https://doi.org/10.1002/jca.70141) (2026)
- <sub>`nephro-031`, checked by an AI acting as a specialist</sub>

**Start plasma exchange for suspected anti-basement membrane disease before the antibody result?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start exchange and steroids now / Steroids now and exchange once confirmed / Wait for the result
- *It depends on:* lung bleeding, creatinine trend, urine output, hours to antibody result, smoking, infection
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* KDIGO: glomerular diseases; ASFA: therapeutic apheresis
- *Documents:* [Executive summary of the KDIGO 2021 Guideline for the Management of Glomerular Diseases](https://doi.org/10.1016/j.kint.2021.05.015) (2021); [CARI Guidelines Commentary on the KDIGO Clinical Practice Guideline for the Management of…](https://doi.org/10.1111/nep.70119) (2025); [Guidelines on the Use of Therapeutic Apheresis in Clinical Practice-Evidence-Based Approach…](https://doi.org/10.1002/jca.70141) (2026)
- <sub>`nephro-246`, checked by an AI acting as a specialist</sub>

**Start steroids for suspected vasculitis nephritis before biopsy results are back?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start now / Wait for biopsy / Start and add plasma exchange
- *It depends on:* creatinine trend, ANCA or anti-GBM result, lung bleeding, active infection, time to biopsy, frailty
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR (rheumatology): vasculitis; NKF: glomerular disease
- *Documents:* [CARI Guidelines Commentary on the KDIGO Clinical Practice Guideline for the Management of…](https://doi.org/10.1111/nep.70119) (2025); [Executive summary of the KDIGO 2024 Clinical Practice Guideline for the Management of…](https://doi.org/10.1016/j.kint.2023.10.009) (2024)
- <sub>`nephro-030`, checked by an AI acting as a specialist</sub>

**Stop hydralazine alone, or add immune drugs, for suspected drug-caused ANCA nephritis?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop the drug and watch closely / Stop the drug and biopsy within days to decide / Stop and give steroids / Stop and treat as full ANCA vasculitis
- *It depends on:* months on the drug, creatinine trend, lung bleeding, crescents on biopsy, antibody pattern, infection
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`nephro-247`, checked by an AI acting as a specialist</sub>

**Which induction drug for ANCA vasculitis with kidney involvement?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Rituximab with steroids / Cyclophosphamide with steroids / Rituximab plus cyclophosphamide
- *It depends on:* creatinine, new or relapsing disease, ANCA type, lung hemorrhage, fertility plans, infection risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR (rheumatology): vasculitis
- *Documents:* [CARI Guidelines Commentary on the KDIGO Clinical Practice Guideline for the Management of…](https://doi.org/10.1111/nep.70119) (2025); [Executive summary of the KDIGO 2024 Clinical Practice Guideline for the Management of…](https://doi.org/10.1016/j.kint.2023.10.009) (2024); [KDOQI US Commentary on the KDIGO 2024 Clinical Practice Guideline for the Management of…](https://doi.org/10.1053/j.ajkd.2025.12.002) (2026)
- <sub>`nephro-065`, checked by an AI acting as a specialist</sub>

**Which treatment when ANCA kidney disease relapses during maintenance treatment?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Rituximab with steroids / Cyclophosphamide with steroids / Biopsy first to separate relapse from scarring
- *It depends on:* new red cell casts or creatinine rise, last rituximab date, B cell count, antibody trend, infection, total cyclophosphamide dose
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* KDIGO: ANCA-associated vasculitis; ACR (rheumatology): vasculitis
- *Documents:* [CARI Guidelines Commentary on the KDIGO Clinical Practice Guideline for the Management of…](https://doi.org/10.1111/nep.70119) (2025); [Executive summary of the KDIGO 2024 Clinical Practice Guideline for the Management of…](https://doi.org/10.1016/j.kint.2023.10.009) (2024); [KDOQI US Commentary on the KDIGO 2024 Clinical Practice Guideline for the Management of…](https://doi.org/10.1053/j.ajkd.2025.12.002) (2026)
- <sub>`nephro-248`, checked by an AI acting as a specialist</sub>

**Stop immune drugs when a patient with ANCA nephritis is still on dialysis after some months?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop and watch for relapse / Continue maintenance / Repeat biopsy first
- *It depends on:* months on dialysis, scarring on biopsy, disease outside the kidneys, urine output, infections, transplant plans
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NKF: ANCA vasculitis
- *Documents:* [Executive summary of the KDIGO 2024 Clinical Practice Guideline for the Management of…](https://doi.org/10.1016/j.kint.2023.10.009) (2024); [KDOQI US Commentary on the KDIGO 2024 Clinical Practice Guideline for the Management of…](https://doi.org/10.1053/j.ajkd.2025.12.002) (2026)
- <sub>`nephro-249`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Sickle cell kidney disease</b> (1)</summary>

**Start an ACE inhibitor or ARB for albumin in the urine in sickle cell disease?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start and recheck potassium and creatinine / Optimize sickle cell treatment and repeat the urine test / Biopsy first when features do not fit
- *It depends on:* repeat urine albumin, eGFR, blood pressure, potassium, pregnancy plans, hydroxyurea use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASH: sickle cell heart, lung and kidney disease
- *Documents:* [American Society of Hematology 2019 guidelines for sickle cell disease: cardiopulmonary and…](https://doi.org/10.1182/bloodadvances.2019000916) (2019)
- *Also faced in:* [Hematology and transfusion](hematology-and-transfusion.md)
- <sub>`nephro-269`, draft</sub>

</details>

<details>
<summary><b>Thrombotic microangiopathy</b> (6)</summary>

**Which cause of thrombotic microangiopathy with kidney injury should be treated first?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Plasma exchange and steroids / Complement inhibitor / Supportive care and stool testing / Lower blood pressure or stop the causing drug
- *It depends on:* platelet count, ADAMTS13 activity or a risk score, bloody diarrhea or Shiga toxin, pregnancy or drugs, blood pressure, complement tests
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ISTH: thrombotic thrombocytopenic purpura; ASFA: therapeutic apheresis
- *Documents:* [The role of complement in kidney disease: conclusions from a Kidney Disease: Improving Global…](https://doi.org/10.1016/j.kint.2024.05.015) (2024); [Guidelines on the Use of Therapeutic Apheresis in Clinical Practice-Evidence-Based Approach…](https://doi.org/10.1002/jca.70141) (2026)
- <sub>`nephro-067`, checked by an AI acting as a specialist</sub>

**Give a complement inhibitor for severe Shiga toxin hemolytic uremic syndrome in a child?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Supportive care and dialysis only / Add eculizumab / Plasma exchange
- *It depends on:* seizures or coma, heart involvement, dialysis need, stool toxin result, complement tests, meningococcal vaccination
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: eculizumab label
- *Documents:* [The role of complement in kidney disease: conclusions from a Kidney Disease: Improving Global…](https://doi.org/10.1016/j.kint.2024.05.015) (2024)
- <sub>`nephro-250`, checked by an AI acting as a specialist</sub>

**Lower blood pressure alone, or also block complement, when severe hypertension brings clotting damage?**

- *When:* Choose treatment · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Lower pressure and recheck within days / Add a complement inhibitor now / Kidney biopsy first
- *It depends on:* platelet count and red cell fragments, eye changes, past hypertension, creatinine response in days, ADAMTS13, family history
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* KDIGO: complement in kidney disease; ACC/AHA: high blood pressure
- *Documents:* [The role of complement in kidney disease: conclusions from a Kidney Disease: Improving Global…](https://doi.org/10.1016/j.kint.2024.05.015) (2024)
- <sub>`nephro-251`, checked by an AI acting as a specialist</sub>

**Start a complement inhibitor when kidney injury and low platelets worsen after delivery?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Supportive care and recheck within a day / Complement inhibitor now / Plasma exchange until ADAMTS13 is back
- *It depends on:* hours since delivery, platelet and liver enzyme trend, creatinine, ADAMTS13, blood loss or sepsis, blood pressure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: gestational hypertension and preeclampsia; FDA: eculizumab label
- *Documents:* [The role of complement in kidney disease: conclusions from a Kidney Disease: Improving Global…](https://doi.org/10.1016/j.kint.2024.05.015) (2024)
- <sub>`nephro-252`, checked by an AI acting as a specialist</sub>

**Stop the cancer drug alone, or add a complement inhibitor, for gemcitabine-linked kidney damage?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop the drug and control blood pressure / Stop and add a complement inhibitor / Stop and start plasma exchange until ADAMTS13 is back
- *It depends on:* drug and total dose, platelets and red cell fragments, creatinine trend, ADAMTS13, cancer outlook, other treatment choices
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASFA: therapeutic apheresis
- *Documents:* [The role of complement in kidney disease: conclusions from a Kidney Disease: Improving Global…](https://doi.org/10.1016/j.kint.2024.05.015) (2024)
- <sub>`nephro-253`, checked by an AI acting as a specialist</sub>

**Stop the complement inhibitor once atypical hemolytic uremic syndrome is in remission?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue for life / Stop with frequent home and lab checks / Lengthen the time between doses
- *It depends on:* complement gene result, months in remission, kidney function reserve, transplant kidney, past relapse, access to rapid blood tests
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: ravulizumab label
- *Documents:* [The role of complement in kidney disease: conclusions from a Kidney Disease: Improving Global…](https://doi.org/10.1016/j.kint.2024.05.015) (2024)
- <sub>`nephro-254`, checked by an AI acting as a specialist</sub>

</details>

## Documents behind this page

209 of 314 decisions name a document. When one of these changes, the decisions that use it need another look.

<details>
<summary>See all 99 documents</summary>

| Document | From | Decisions | How far AI read it |
| :--- | :--- | ---: | :--- |
| [CARI Guidelines Commentary on the KDIGO Clinical Practice Guideline for the Management of Glomerular Diseases](https://doi.org/10.1111/nep.70119) (2025) | CARI | 19 | AI opened the full text |
| [KDIGO 2026 Clinical Practice Guideline for Acute Kidney Injury (AKI) and Acute Kidney Disease (AKD): Public Review Draft](https://kdigo.org/wp-content/uploads/2026/03/KDIGO-2026-AKI-AKD-Guideline-Public-Review-Draft-March-2026.pdf) (2026) | KDIGO | 15 | AI opened the full text |
| [KDIGO 2024 Clinical Practice Guideline for the Evaluation and Management of Chronic Kidney Disease](https://doi.org/10.1016/j.kint.2023.10.018) (2024) | KDIGO | 11 | AI saw it only in search results |
| [Diagnosis, evaluation, and treatment of hyponatremia: expert panel recommendations](https://doi.org/10.1016/j.amjmed.2013.07.006) (2013) | US expert panel | 10 | AI read the summary |
| [Executive summary of the KDIGO 2025 Clinical Practice Guideline for the Management of Immunoglobulin A Nephropathy (IgAN) and Immunoglobulin A Vasculitis (IgAV)](https://doi.org/10.1016/j.kint.2025.04.003) (2025) | KDIGO | 10 | AI read the summary |
| [KDIGO 2025 Clinical Practice Guideline for the Evaluation, Management, and Treatment of Autosomal Dominant Polycystic Kidney Disease (ADPKD)](https://doi.org/10.1016/j.kint.2024.07.009) (2025) | KDIGO | 9 | AI saw it only in search results |
| [KDOQI Clinical Practice Guideline for Vascular Access: 2019 Update](https://doi.org/10.1053/j.ajkd.2019.12.001) (2020) | NKF | 9 | AI read the summary |
| [KDOQI Clinical Practice Guideline for Hemodialysis Adequacy: 2015 update](https://doi.org/10.1053/j.ajkd.2015.07.015) (2015) | NKF | 8 | AI read the summary |
| [Advancing Genetic Testing in Kidney Diseases: Report From a National Kidney Foundation Working Group](https://doi.org/10.1053/j.ajkd.2024.05.010) (2024) | NKF | 7 | AI opened the full text |
| [Chronic kidney disease-mineral and bone disorder: conclusions from a Kidney Disease: Improving Global Outcomes (KDIGO) Controversies Conference](https://doi.org/10.1016/j.kint.2024.11.013) (2025) | KDIGO | 7 | AI read the summary |
| [Comparative analysis of lupus nephritis guidelines: ACR 2025, EULAR 2025, and KDIGO 2024](https://doi.org/10.1093/ndt/gfag106) (2026) | Journal review | 7 | AI opened the full text |
| [KDIGO 2017 Clinical Practice Guideline Update for the Diagnosis, Evaluation, Prevention, and Treatment of Chronic Kidney Disease-Mineral and Bone Disorder (CKD-MBD)](https://doi.org/10.1016/j.kisu.2017.04.001) (2017) | KDIGO | 7 | AI saw it only in search results |
| [KDOQI US Commentary on the KDIGO 2024 Clinical Practice Guideline for the Evaluation and Management of CKD](https://ajkd.org/article/S0272-6386%2824%2900977-6/fulltext) (2024) | NKF-KDOQI | 7 | AI saw it only in search results |
| [The role of complement in kidney disease: conclusions from a Kidney Disease: Improving Global Outcomes (KDIGO) Controversies Conference](https://doi.org/10.1016/j.kint.2024.05.015) (2024) | KDIGO | 7 | AI read the summary |
| [Executive summary of the KDIGO 2021 Guideline for the Management of Glomerular Diseases](https://doi.org/10.1016/j.kint.2021.05.015) (2021) | KDIGO | 6 | AI read the summary |
| [Executive summary of the KDIGO 2024 Clinical Practice Guideline for the Management of ANCA-Associated Vasculitis](https://doi.org/10.1016/j.kint.2023.10.009) (2024) | KDIGO | 6 | AI read the summary |
| [Potassium homeostasis and management of dyskalemia in kidney diseases: conclusions from a Kidney Disease: Improving Global Outcomes (KDIGO) Controversies Conference](https://doi.org/10.1016/j.kint.2019.09.018) (2020) | KDIGO | 6 | AI read the summary |
| [Summary of the Kidney Disease: Improving Global Outcomes (KDIGO) Clinical Practice Guideline on the Evaluation and Management of Candidates for Kidney Transplantation](https://doi.org/10.1097/tp.0000000000003137) (2020) | KDIGO | 6 | AI opened the full text |
| [2024 American College of Rheumatology (ACR) Guideline for the Screening, Treatment, and Management of Lupus Nephritis](https://doi.org/10.1002/art.43212) (2025) | ACR (rheumatology) | 5 | AI read the summary |
| [Guidelines on the Use of Therapeutic Apheresis in Clinical Practice-Evidence-Based Approach From the Writing Committee of the American Society for Apheresis: The Tenth Special Issue](https://doi.org/10.1002/jca.70141) (2026) | ASFA | 5 | AI read the summary |
| [ISPD peritonitis guideline recommendations: 2022 update on prevention and treatment](https://doi.org/10.1177/08968608221080586) (2022) | ISPD | 5 | AI read the summary |
| [KDIGO 2026 Clinical Practice Guideline for Anemia in Chronic Kidney Disease (CKD): a commentary from the European Renal Best Practice (ERBP)](https://doi.org/10.1093/ndt/gfag014) (2026) | ERA (ERBP) | 5 | AI opened the full text |
| [KDIGO Clinical Practice Guideline on the Evaluation and Care of Living Kidney Donors](https://doi.org/10.1097/tp.0000000000001769) (2017) | KDIGO | 5 | AI opened the full text |
| [KDOQI US Commentary on the KDIGO 2024 Clinical Practice Guideline for the Management of Antineutrophil Cytoplasmic Antibody (ANCA)-Associated Vasculitis](https://doi.org/10.1053/j.ajkd.2025.12.002) (2026) | NKF-KDOQI | 5 | AI read the summary |
| [KDOQI US Commentary on the KDIGO 2025 Clinical Practice Guideline for the Evaluation, Management, and Treatment of Autosomal Dominant Polycystic Kidney Disease (ADPKD)](https://doi.org/10.1053/j.ajkd.2025.11.006) (2026) | NKF-KDOQI | 5 | AI read the summary |
| [KDOQI US Commentary on the KDIGO 2025 Clinical Practice Guideline for the Management of Nephrotic Syndrome in Children](https://doi.org/10.1053/j.ajkd.2025.10.006) (2026) | NKF | 5 | AI opened the full text |
| [Acute hyperkalemia in the emergency department: a summary from a Kidney Disease: Improving Global Outcomes conference](https://doi.org/10.1097/mej.0000000000000691) (2020) | KDIGO | 4 | AI read the summary |
| [FDA Approves Obinutuzumab as First Therapy for Membranous Nephropathy](https://www.ajmc.com/view/fda-approves-obinutuzumab-as-first-therapy-for-membranous-nephropathy) (2026) | AJMC news | 4 | AI saw it only in search results |
| [Treatment of hyponatremia: comprehension and best clinical practice](https://link.springer.com/article/10.1007/s10157-024-02606-3) | Review (Clin Exp Nephrol) | 4 | AI saw it only in search results |
| [2025 AHA/ACC/AANP/AAPA/ABC/ACCP/ACPM/AGS/AMA/ASPC/NMA/PCNA/SGIM Guideline for the Prevention, Detection, Evaluation and Management of High Blood Pressure in Adults: A Report of the American College of Cardiology/American Heart Association Joint Committee on Clinical Practice Guidelines](https://doi.org/10.1161/cir.0000000000001356) (2025) | AHA/ACC | 3 | AI read the summary |
| [A New Era for IgA Nephropathy: Six New Treatments Bring New Hope](https://www.kidney.org/node/154212) (2026) | NKF | 3 | AI opened the full text |
| [Complement inhibitors and B cell-modifying agents for IgA nephropathy-a Kidney Disease: Improving Global Outcomes (KDIGO) commentary](https://doi.org/10.1016/j.kint.2026.03.003) (2026) | KDIGO | 3 | AI read the summary |
| [Dialysis initiation, modality choice, access, and prescription: conclusions from a Kidney Disease: Improving Global Outcomes (KDIGO) Controversies Conference](https://doi.org/10.1016/j.kint.2019.01.017) (2019) | KDIGO | 3 | AI read the summary |
| [Executive summary of the KDIGO 2025 Clinical Practice Guideline for the Management of Nephrotic Syndrome in Children](https://doi.org/10.1016/j.kint.2024.11.006) (2025) | KDIGO | 3 | AI read the summary |
| [KDIGO 2024 Clinical Practice Guideline for the management of LUPUS NEPHRITIS](https://doi.org/10.1016/j.kint.2023.09.002) (2024) | KDIGO | 3 | AI saw it only in search results |
| [KDOQI US Commentary on the KDIGO 2026 Clinical Practice Guideline for the Management of Anemia in CKD](https://doi.org/10.1053/j.ajkd.2026.03.036) (2026) | NKF | 3 | AI read the summary |
| [Medical Management of Kidney Stones: AUA Guideline (2026) Part II: Treatment and Follow-up of Kidney Stones](https://doi.org/10.1097/ju.0000000000005228) (2026) | AUA | 3 | AI read the summary |
| [Women and kidney health: conclusions from a Kidney Disease: Improving Global Outcomes (KDIGO) Controversies Conference](https://doi.org/10.1016/j.kint.2025.02.021) (2025) | KDIGO | 3 | AI read the summary |
| [ASN Kidney Health Guidance on Conservative Management in People with Kidney Failure](https://scholars.duke.edu/publication/1708288) (2026) | ASN | 2 | AI saw it only in search results |
| [Bone turnover markers in the management of CKD-associated osteoporosis-a European consensus](https://doi.org/10.1093/ndt/gfag033) (2026) | ERA/IOF/EFLM/ESPN | 2 | AI read the summary |
| [Clinical practice recommendations for the management of Alport syndrome: a joint statement of the Korean Society of Nephrology and the Korean Society of Pediatric Nephrology](https://doi.org/10.23876/j.krcp.25.452) (2026) | Korean Society of Nephrology | 2 | AI read the summary |
| [Executive Summary of the KDIGO 2026 Clinical Practice Guideline for the Management of Anemia in Chronic Kidney Disease (CKD)](https://doi.org/10.1016/j.kint.2025.06.005) (2026) | KDIGO | 2 | AI read the summary |
| [Extracorporeal Treatment for Lithium Poisoning: Systematic Review and Recommendations from the EXTRIP Workgroup](https://doi.org/10.2215/cjn.10021014) (2015) | EXTRIP | 2 | AI read the summary |
| [Extracorporeal Treatment for Metformin Poisoning: Systematic Review and Recommendations From the Extracorporeal Treatments in Poisoning Workgroup](https://doi.org/10.1097/ccm.0000000000001002) (2015) | EXTRIP | 2 | AI read the summary |
| [Extracorporeal treatment for valproic acid poisoning: systematic review and recommendations from the EXTRIP workgroup](https://doi.org/10.3109/15563650.2015.1035441) (2015) | EXTRIP | 2 | AI read the summary |
| [Gitelman syndrome: consensus and guidance from a Kidney Disease: Improving Global Outcomes (KDIGO) Controversies Conference](https://doi.org/10.1016/j.kint.2016.09.046) (2017) | KDIGO | 2 | AI read the summary |
| [KDIGO 2025 Clinical Practice Guideline for ADPKD: a commentary on intracranial aneurysms and other vascular manifestations from the ERA Working Group Genes &amp; Kidney](https://doi.org/10.1093/ndt/gfag096) (2026) | ERA | 2 | AI opened the full text |
| [KDOQI Clinical Practice Guideline for Nutrition in CKD: 2020 Update](https://doi.org/10.1053/j.ajkd.2020.05.006) (2020) | KDOQI and Academy of Nutrition and Dietetics | 2 | AI read the summary |
| [KDOQI Commentary on the 2025 AHA/ACC Guideline for the Prevention, Detection, Evaluation, and Management of High Blood Pressure in Adults](https://doi.org/10.1053/j.ajkd.2026.07.006) (2026) | KDOQI | 2 | AI read the summary |
| [KDOQI US Commentary on the 2021 KDIGO Clinical Practice Guideline for the Management of Glomerular Diseases](https://doi.org/10.1053/j.ajkd.2023.02.003) (2023) | NKF-KDOQI | 2 | AI read the summary |
| [Medical Management of Kidney Stones: AUA Guideline (2026) Part I: Evaluation of Patients With Kidney Stones and Dietary Management of Patients With Calcium Stones](https://doi.org/10.1097/ju.0000000000005227) (2026) | AUA | 2 | AI read the summary |
| [New Perspectives from the KDIGO AKI Guidelines: Diagnosis and prevention](https://kdigo.org/wp-content/uploads/2026/09/KDIGO-AKI-diagnosis-and-prevention-to-RRT-Final.pdf) (2026) | KDIGO | 2 | AI saw it only in search results |
| [Recommended Treatment for Antibody-mediated Rejection After Kidney Transplantation: The 2019 Expert Consensus From the Transplantion Society Working Group](https://doi.org/10.1097/tp.0000000000003095) (2020) | The Transplantation Society | 2 | AI read the summary |
| [Targeting B cells in immune-mediated kidney diseases: conclusions from a Kidney Disease: Improving Global Outcomes (KDIGO) Controversies Conference](https://doi.org/10.1016/j.kint.2026.02.029) (2026) | KDIGO | 2 | AI read the summary |
| [2023 ACC/AHA/ACCP/HRS Guideline for the Diagnosis and Management of Atrial Fibrillation: A Report of the American College of Cardiology/American Heart Association Joint Committee on Clinical Practice Guidelines](https://doi.org/10.1161/cir.0000000000001193) (2024) | ACC/AHA/ACCP/HRS | 1 | AI opened the full text |
| [2025 U.S. Department of Veterans Affairs and U.S. Department of Defense Clinical Practice Guideline for the Primary Care Management of Chronic Kidney Disease](https://doi.org/10.7326/annals-25-03499) (2026) | VA/DoD | 1 | AI read the summary |
| [6 New Kidney Disease Medications Approved in 2025](https://kidney.org/news-stories/6-new-kidney-disease-medications-approved-2025) (2026) | NKF | 1 | AI saw it only in search results |
| [ACOG Practice Bulletin No. 203: Chronic Hypertension in Pregnancy](https://doi.org/10.1097/aog.0000000000003020) (2019) | ACOG | 1 | AI read the summary |
| [APOL1 kidney disease: conclusions from a Kidney Disease: Improving Global Outcomes (KDIGO) Controversies Conference](https://doi.org/10.1016/j.kint.2025.05.017) (2025) | KDIGO | 1 | AI opened the full text |
| [American Society of Hematology 2019 guidelines for sickle cell disease: cardiopulmonary and kidney disease](https://doi.org/10.1182/bloodadvances.2019000916) (2019) | ASH | 1 | AI opened the full text |
| [Clinical Practice Guideline for Screening and Management of High Blood Pressure in Children and Adolescents](https://doi.org/10.1542/peds.2017-1904) (2017) | AAP | 1 | AI read the summary |
| [Creation of a Pre-biopsy Clinical Risk Score for Major Bleeding After Kidney Biopsy](https://doi.org/10.1016/j.ekir.2026.107118) (2026) | K-BIT score study (Kidney Int Rep) | 1 | AI read the summary |
| [Delivery of a nutritional prescription by enteral tube feeding in children with chronic kidney disease stages 2-5 and on dialysis-clinical practice recommendations from the Pediatric Renal Nutrition Taskforce](https://doi.org/10.1007/s00467-020-04623-2) (2021) | Pediatric Renal Nutrition Taskforce | 1 | AI read the summary |
| [Diabetes Management in Chronic Kidney Disease: Synopsis of the KDIGO 2022 Clinical Practice Guideline Update](https://doi.org/10.7326/m22-2904) (2023) | KDIGO | 1 | AI read the summary |
| [Evaluating the Risk of Hypophosphatemia with Ferric Carboxymaltose and the Recommended Approaches for Management: A Consensus Statement](https://doi.org/10.3390/jcm14144861) (2025) | International panel | 1 | AI read the summary |
| [Executive summary of the European consensus report on the diagnosis and treatment of monoclonal gammopathy of renal significance](https://doi.org/10.1093/ckj/sfag163) (2026) | ERKNet working group | 1 | AI opened the full text |
| [Extracorporeal Treatment for Gabapentin and Pregabalin Poisoning: Systematic Review and Recommendations From the EXTRIP Workgroup](https://doi.org/10.1053/j.ajkd.2021.06.027) (2022) | EXTRIP | 1 | AI read the summary |
| [Extracorporeal Treatment for Methotrexate Poisoning: Systematic Review and Recommendations from the EXTRIP Workgroup](https://doi.org/10.2215/cjn.08030621) (2022) | EXTRIP | 1 | AI read the summary |
| [Extracorporeal Treatment for Salicylate Poisoning: Systematic Review and Recommendations From the EXTRIP Workgroup](https://doi.org/10.1016/j.annemergmed.2015.03.031) (2015) | EXTRIP | 1 | AI read the summary |
| [Extracorporeal treatment for ethylene glycol poisoning: systematic review and recommendations from the EXTRIP workgroup](https://doi.org/10.1186/s13054-022-04227-2) (2023) | EXTRIP | 1 | AI read the summary |
| [FDA approves a new treatment for primary immunoglobulin A nephropathy](https://www.fda.gov/drugs/news-events-human-drugs/fda-approves-new-treatment-primary-immunoglobulin-nephropathy) (2025) | FDA | 1 | AI saw it only in search results |
| [FDA approves new drug under special pathway for patients receiving hemodialysis](https://www.fda.gov/drugs/news-events-human-drugs/fda-approves-new-drug-under-special-pathway-patients-receiving-hemodialysis) | FDA | 1 | AI saw it only in search results |
| [GLP-1 receptor agonists and other incretin mimetics for diabetes and chronic kidney disease-a KDIGO commentary](https://doi.org/10.1016/j.kint.2024.12.019) (2025) | KDIGO | 1 | AI saw it only in search results |
| [Gestational Hypertension and Preeclampsia: ACOG Practice Bulletin, Number 222](https://doi.org/10.1097/aog.0000000000003891) (2020) | ACOG | 1 | AI read the summary |
| [Hemodiafiltration poised to set new standard of care for US dialysis](https://www.healio.com/news/nephrology/20250903/hemodiafiltration-poised-to-set-new-standard-of-care-for-us-dialysis) (2025) | Healio news | 1 | AI saw it only in search results |
| [Home dialysis: conclusions from a Kidney Disease: Improving Global Outcomes (KDIGO) Controversies Conference](https://doi.org/10.1016/j.kint.2023.01.006) (2023) | KDIGO | 1 | AI read the summary |
| [ISPD Catheter-related Infection Recommendations: 2023 Update](https://doi.org/10.1177/08968608231172740) (2023) | ISPD | 1 | AI read the summary |
| [Immune Checkpoint Inhibitor-Associated Acute Kidney Injury: A Report from the 34th Acute Disease Quality Initiative (ADQI) Consensus Conference](https://doi.org/10.1681/asn.0000001232) (2026) | ADQI | 1 | AI read the summary |
| [Interactions between anti-infective agents and immunosuppressants-Guidelines from the American Society of Transplantation Infectious Diseases Community of Practice](https://doi.org/10.1111/ctr.13510) (2019) | AST | 1 | AI read the summary |
| [KDOQI US Commentary on the KDIGO 2024 Clinical Practice Guideline for the Management of Lupus Nephritis](https://doi.org/10.1053/j.ajkd.2026.05.002) (2026) | NKF-KDOQI | 1 | AI read the summary |
| [Management of Immune-Related Adverse Events in Patients Treated With Immune Checkpoint Inhibitor Therapy: ASCO Guideline Update](https://doi.org/10.1200/jco.21.01440) (2021) | ASCO | 1 | AI read the summary |
| [Management of multiple myeloma-related renal impairment: recommendations from the International Myeloma Working Group](https://doi.org/10.1016/s1470-2045%2823%2900223-1) (2023) | IMWG | 1 | AI read the summary |
| [Management of rhabdomyolysis: A practice management guideline from the Eastern Association for the Surgery of Trauma](https://doi.org/10.1016/j.amjsurg.2021.11.022) (2022) | EAST | 1 | AI read the summary |
| [Predicting Renal Recovery After Dialysis-Requiring Acute Kidney Injury](https://doi.org/10.1016/j.ekir.2019.01.015) (2019) | Recovery model study (Kidney Int Rep) | 1 | AI read the summary |
| [Predicting acute kidney injury after cardiac surgery: a systematic review](https://doi.org/10.1016/j.athoracsur.2011.09.010) (2012) | Systematic review (Ann Thorac Surg) | 1 | AI read the summary |
| [Predicting six-month mortality for patients who are on maintenance hemodialysis](https://doi.org/10.2215/CJN.03860609) (2010) | Cohen prognostic model (CJASN) | 1 | AI read the summary |
| [Predicting the risks of kidney failure and death in adults with moderate to severe chronic kidney disease: multinational, longitudinal, population based, cohort study](https://doi.org/10.1136/bmj-2023-078063) (2024) | KDpredict study (BMJ) | 1 | AI read the summary |
| [Q&amp;A: Recent FDA approval prompts expansion of medium cutoff dialyzers](https://www.healio.com/news/nephrology/20260924/qa-recent-fda-approval-prompts-expansion-of-medium-cutoff-dialyzers) (2026) | Healio news | 1 | AI saw it only in search results |
| [Qualified prediction system for allograft failure in real world settings: extended validation study](https://doi.org/10.1136/bmjmed-2025-002088) (2026) | iBox validation study (BMJ Medicine) | 1 | AI read the summary |
| [Recommendations from the EXTRIP workgroup on extracorporeal treatment for baclofen poisoning](https://doi.org/10.1016/j.kint.2021.07.014) (2021) | EXTRIP | 1 | AI read the summary |
| [Renal replacement therapies and adherence to EXTRIP consensus criteria in lithium poisoning: the multicenter SILITOX study](https://doi.org/10.55633/s3me/040.2026) (2026) | SILITOX study | 1 | AI read the summary |
| [The FDA Grants Accelerated Approval to Atacicept for Adults with IgAN](https://nephcure.org/es/?p=38351) (2026) | NephCure | 1 | AI saw it only in search results |
| [The Second International Consensus Guidelines on the Management of BK Polyomavirus in Kidney Transplantation](https://doi.org/10.1097/tp.0000000000004976) (2024) | The Transplantation Society | 1 | AI opened the full text |
| [The failing kidney allograft: A review and recommendations for the care and management of a complex group of patients](https://doi.org/10.1111/ajt.16717) (2021) | US transplant author group | 1 | AI read the summary |
| [The relationship between obesity and chronic kidney disease: conclusions from a Kidney Disease: Improving Global Outcomes (KDIGO) Controversies Conference](https://doi.org/10.1016/j.kint.2025.09.019) (2026) | KDIGO | 1 | AI read the summary |
| [U.S. Medical Eligibility Criteria for Contraceptive Use, 2024](https://www.cdc.gov/mmwr/volumes/73/rr/rr7304a1.htm) (2024) | CDC | 1 | AI saw it only in search results |
| [Updates on management of pretransplant and peritransplant infections: Guidance from the American Society of Transplantation Infectious Diseases Community of Practice](https://doi.org/10.1016/j.ajt.2026.10.019) (2027) | AST | 1 | AI read the summary |
| [Updating the International IgA Nephropathy Prediction Tool for use in children](https://doi.org/10.1016/j.kint.2020.10.033) (2021) | International IgA Nephropathy Prediction Tool (Kidney Int) | 1 | AI read the summary |
| [Vaccination and safe living strategies for solid organ transplant candidates and recipients: Guidelines from the American Society of Transplantation Infectious Diseases Community of Practice](https://doi.org/10.1016/j.ajt.2026.07.033) (2027) | AST | 1 | AI read the summary |

</details>

## Shared with other specialties

These decisions come up here too. Each is kept once, on the page of the specialty that usually makes it.

- Give sodium bicarbonate for severe metabolic acidosis with kidney injury? ([Critical care](critical-care.md))
- Give concentrated saline for low sodium with confusion or a seizure? ([Emergency medicine](emergency-medicine.md))
- Prevent cytomegalovirus after organ transplant with daily drugs or regular blood tests? ([Infectious disease](infectious-disease.md))
- Cut an antibiotic dose now in new kidney injury, or keep full dose for the first days? ([Medication safety and care transitions](medication-safety-and-care-transitions.md))
- Hold the ACE inhibitor when creatinine or potassium rises after starting it? ([Primary care and prevention](primary-care-and-prevention.md))
- Refer to nephrology now, or keep managing in primary care? ([Primary care and prevention](primary-care-and-prevention.md))
