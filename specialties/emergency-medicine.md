# Emergency medicine

[← Primary care and prevention](primary-care-and-prevention.md) · [All specialties](../README.md#explore-the-37-specialties) · [Pediatrics and newborn care →](pediatrics-and-newborn-care.md)

[Who is working on this: hospitals, code and data](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/landscape/specialties/emergency-medicine.md)

**137 decisions across 107 clinical problems.** Open a problem to see its decisions, in order of care.

🟦 AI acts, clinician audits: 1 · 🟡 AI suggests, clinician confirms: 75 · 🔺 Clinician decides: 61

> Drafted and checked by AI agents. No clinician has reviewed this page. Don't use it for patient care.

<details>
<summary><b>Abdominal pain</b> (1)</summary>

**🟡 Order abdominal CT in an older adult with vague pain and normal blood tests?**

- *When:* Choose tests
- *Options:* CT with contrast now / CT angiography / Observe with repeat exam
- *It depends on:* age, exam findings, atrial fibrillation, prior surgery, kidney function, pain out of proportion
- *AI today:* Early research
- *Guidance to check:* ACR: Acute nonlocalized abdominal pain; ACEP: Geriatric emergency department care
- <sub>`emerge-001`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Acetaminophen overdose</b> (1)</summary>

**🟡 Start acetylcysteine before the drug level is back or when the time of ingestion is unknown?**

- *When:* Choose treatment
- *Options:* Start now / Wait for level and use treatment chart / Do not treat
- *It depends on:* time of ingestion, amount taken, single or repeated dosing, drug level, liver enzymes, extended-release product
- *AI today:* Validated tools
- *Guidance to check:* ACEP: Acetaminophen overdose; ACMT: Acetaminophen poisoning management
- *Also faced in:* [Toxicology and poisoning](toxicology-and-poisoning.md)
- <sub>`emerge-123`, draft</sub>

</details>

<details>
<summary><b>Acute back pain</b> (1)</summary>

**🔺 Order emergency spine MRI for possible cord or nerve root compression or infection?**

- *When:* Choose tests
- *Options:* Emergency MRI / Urgent outpatient MRI / No imaging
- *It depends on:* bladder residual, saddle numbness, leg weakness, fever, injection drug use, cancer
- *AI today:* Early research
- *Guidance to check:* ACR: Low back pain; ACP: Low back pain
- <sub>`emerge-017`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Acute breathlessness</b> (1)</summary>

**🟡 Treat as heart failure, airway disease or pneumonia when the picture is mixed?**

- *When:* Diagnose
- *Options:* Diuretic and nitrate / Bronchodilator and steroid / Antibiotics / Combined treatment
- *It depends on:* lung ultrasound, natriuretic peptide, wheeze, fever, chest X-ray, past history
- *AI today:* Validated tools
- *Guidance to check:* ACEP: Acute heart failure syndromes; ATS/IDSA: Community-acquired pneumonia
- <sub>`emerge-002`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Acute dizziness</b> (1)</summary>

**🔺 Is continuous vertigo from the inner ear or a brainstem stroke?**

- *When:* Diagnose
- *Options:* Treat as inner ear cause / MRI and stroke consult / CT angiography
- *It depends on:* eye movement exam, gait, hearing loss, vascular risk, duration, neurologic signs
- *AI today:* Validated tools
- *Guidance to check:* SAEM: Acute dizziness and vertigo; AHA/ASA: Early management of ischemic stroke
- *Also faced in:* [Ear, nose and throat](ear-nose-and-throat.md)
- <sub>`emerge-018`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Acute heart failure</b> (1)</summary>

**🟡 Discharge from observation or admit after symptoms improve with diuretics?**

- *When:* Hand over and follow up
- *Options:* Discharge with early clinic visit / Observation unit / Admit
- *It depends on:* oxygen need, blood pressure, kidney function, troponin, urine response, home support
- *AI today:* Validated tools
- *Guidance to check:* ACEP: Acute heart failure syndromes; ACC/AHA: Heart failure
- <sub>`emerge-019`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Acute red eye</b> (1)</summary>

**🟡 Treat as conjunctivitis or send a painful red eye for same-day eye care?**

- *When:* Triage
- *Options:* Treat as conjunctivitis / Treat raised eye pressure now / Same-day ophthalmology
- *It depends on:* vision, light sensitivity, eye pressure, contact lens use, pupil reaction, corneal staining
- *AI today:* Early research
- *Guidance to check:* AAO: Conjunctivitis; AAO: Primary angle-closure disease
- <sub>`emerge-020`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Adrenal crisis</b> (1)</summary>

**🟡 Give stress-dose steroid before cortisol results when low blood pressure persists?**

- *When:* Choose treatment
- *Options:* Hydrocortisone now / Draw cortisol then treat / Pursue other shock causes
- *It depends on:* long-term steroid use, known adrenal or pituitary disease, sodium and potassium, glucose, vomiting, sepsis likelihood
- *AI today:* Early research
- *Guidance to check:* Endocrine Society: Primary adrenal insufficiency; Endocrine Society: Glucocorticoid-induced adrenal insufficiency
- *Also faced in:* [Endocrinology and diabetes](endocrinology-and-diabetes.md)
- <sub>`emerge-021`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Alcohol withdrawal</b> (1)</summary>

**🟡 Treat alcohol withdrawal at home, in observation or in hospital, and with which sedative?**

- *When:* Choose treatment
- *Options:* Discharge with short benzodiazepine course / Observe with symptom-triggered treatment / Admit with phenobarbital or ICU care
- *It depends on:* withdrawal score, prior withdrawal seizures or delirium, vital signs, other sedatives, liver disease, home support
- *AI today:* Validated tools
- *Guidance to check:* ASAM: Alcohol withdrawal management
- <sub>`emerge-124`, draft</sub>

</details>

<details>
<summary><b>Altered mental state</b> (1)</summary>

**🟡 Do head CT or lumbar puncture in a confused older adult before blaming a urine infection?**

- *When:* Choose tests
- *Options:* Medical delirium workup only / Head CT / Head CT and lumbar puncture
- *It depends on:* fall, anticoagulant use, fever, neck stiffness, focal signs, usual cognition
- *AI today:* Early research
- *Guidance to check:* ACEP: Geriatric emergency department care; ACR: Altered mental status imaging
- <sub>`emerge-022`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Anaphylaxis</b> (2)</summary>

**🔺 Give epinephrine when only two mild body systems are involved or the trigger is uncertain?**

- *When:* Diagnose
- *Options:* Epinephrine now / Monitored observation with epinephrine ready / Seek another diagnosis
- *It depends on:* skin signs, gut symptoms, blood pressure, exposure timing, previous reactions, asthma
- *AI today:* Early research
- *Guidance to check:* AAAAI/ACAAI: Anaphylaxis practice parameter
- <sub>`emerge-003`, reviewed by an AI specialist</sub>

**🟡 How long to observe after symptoms resolve before discharge?**

- *When:* Monitor
- *Options:* Discharge after one hour / Observe six hours or more / Admit
- *It depends on:* epinephrine doses, initial severity, asthma, distance from care, autoinjector access
- *AI today:* Validated tools
- *Guidance to check:* AAAAI/ACAAI: Anaphylaxis practice parameter
- *Also faced in:* [Allergy and immunology](allergy-and-immunology.md)
- <sub>`emerge-023`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Animal bite</b> (1)</summary>

**🟡 Start rabies prevention now or wait for animal observation or testing?**

- *When:* Prevent and screen
- *Options:* Start now / Wait for animal result / No treatment
- *It depends on:* animal species, animal availability, bite or bat exposure, local rabies pattern, prior vaccination
- *AI today:* Validated tools
- *Guidance to check:* CDC: Rabies postexposure prophylaxis
- *Also faced in:* [Infectious disease](infectious-disease.md), [Primary care and prevention](primary-care-and-prevention.md), [Public health, travel and occupational medicine](public-health-travel-and-occupational-medicine.md)
- <sub>`emerge-024`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Ankle injury</b> (1)</summary>

**🟦 Order an X-ray for this twisted ankle?**

- *When:* Choose tests
- *Options:* No X-ray / Ankle X-ray / Foot X-ray
- *It depends on:* bone tenderness site, weight bearing, age, altered sensation, time since injury
- *AI today:* Validated tools
- *Guidance to check:* ACR: Acute trauma to the ankle; Ottawa Hospital Research Institute: Ottawa ankle rules
- <sub>`emerge-025`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Aortic dissection</b> (2)</summary>

**🟡 Order CT angiography of the aorta in chest or back pain with a normal chest X-ray?**

- *When:* Choose tests
- *Options:* CT angiography now / D-dimer first / Pursue other diagnosis
- *It depends on:* pain onset and character, pulse or pressure difference, neurologic deficit, connective tissue disease, D-dimer, known aneurysm
- *AI today:* Validated tools
- *Guidance to check:* ACEP: Thoracic aortic dissection; ACC/AHA: Aortic disease
- *Also faced in:* [Cardiology](cardiology.md)
- <sub>`emerge-026`, challenged by a second AI</sub>

**🔺 Start heart rate control before a vasodilator, or give fluid or blood first?**

- *When:* Dose and deliver
- *Options:* Beta-blocker first / Calcium channel blocker for rate / Resuscitate and call surgery
- *It depends on:* blood pressure, heart rate, tamponade signs, dissection type, asthma, limb or organ ischemia
- *AI today:* Early research
- *Guidance to check:* ACC/AHA: Aortic disease; ACEP: Thoracic aortic dissection
- <sub>`emerge-027`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Appendicitis</b> (2)</summary>

**🟡 In a child with possible appendicitis, use ultrasound, CT, MRI or observation?**

- *When:* Choose tests
- *Options:* Ultrasound first / MRI or CT / Observe and re-examine / Surgical consult without imaging
- *It depends on:* risk score, symptom duration, ultrasound availability, body size, white cell count
- *AI today:* Validated tools
- *Guidance to check:* ACEP: Suspected appendicitis; ACR: Suspected appendicitis in children
- <sub>`emerge-028`, challenged by a second AI</sub>

**🟡 Act on or observe when ultrasound does not show the appendix?**

- *When:* Diagnose
- *Options:* Discharge with next-day recheck / CT or MRI / Surgical observation
- *It depends on:* risk score, white cell count, exam change, secondary ultrasound signs, pain duration
- *AI today:* Validated tools
- *Guidance to check:* ACEP: Suspected appendicitis; ACR: Suspected appendicitis in children
- <sub>`emerge-029`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Asthma attack</b> (3)</summary>

**🟡 Add intravenous magnesium when a severe asthma attack persists after initial inhaled treatment and steroids?**

- *When:* Dose and deliver
- *Options:* Continue inhaled treatment / Add magnesium / Escalate to ICU support
- *It depends on:* lung function or severity score, oxygen level, blood pressure, age, treatment response, prior intubation
- *AI today:* Validated tools
- *Guidance to check:* NIH: Asthma management; CPS: Acute asthma in children
- <sub>`emerge-030`, challenged by a second AI</sub>

**🔺 Intubate or keep trying other support when a patient with severe asthma is tiring?**

- *When:* Monitor
- *Options:* Maximize drugs and observe closely / Noninvasive ventilation / Intubate with expert team
- *It depends on:* mental state, carbon dioxide trend, breath sounds, exhaustion, oxygen level, noninvasive ventilation tolerance
- *AI today:* Early research
- *Guidance to check:* NIH: Asthma management; ATS: Noninvasive ventilation for acute respiratory failure
- *Also faced in:* [Pulmonology and sleep](pulmonology-and-sleep.md)
- <sub>`emerge-031`, challenged by a second AI</sub>

**🟡 Discharge a child whose wheeze improved, or observe longer for relapse?**

- *When:* Hand over and follow up
- *Options:* Discharge with steroid and action plan / Observe longer / Admit
- *It depends on:* time since last bronchodilator, oxygen level, severity score, prior ICU stay, home medicines, caregiver confidence
- *AI today:* Validated tools
- *Guidance to check:* NIH: Asthma management; CPS: Acute asthma in children
- <sub>`emerge-004`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Atrial fibrillation</b> (3)</summary>

**🔺 Is rapid atrial fibrillation causing the low blood pressure or responding to another illness?**

- *When:* Diagnose
- *Options:* Treat underlying illness first / Control rate cautiously / Emergency cardioversion
- *It depends on:* heart rate, fever or sepsis signs, bleeding, chronic or new rhythm, bedside heart ultrasound, volume status
- *AI today:* Early research
- *Guidance to check:* ACC/AHA/ACCP/HRS: Atrial fibrillation
- <sub>`emerge-032`, challenged by a second AI</sub>

**🔺 Cardiovert atrial fibrillation that clearly began within two days, or control the rate and recheck?**

- *When:* Choose treatment
- *Options:* Electrical or drug cardioversion now / Rate control with early recheck / Image for clot before cardioversion
- *It depends on:* current anticoagulation, stroke risk, symptoms, heart function, earlier episodes that stopped by themselves, follow-up access
- *AI today:* Validated tools
- *Guidance to check:* ACC/AHA/ACCP/HRS: Atrial fibrillation; CAEP: Acute atrial fibrillation and flutter best practices
- <sub>`emerge-033`, challenged by a second AI</sub>

**🟡 Start an oral anticoagulant before discharge or leave it to the follow-up clinic?**

- *When:* Hand over and follow up
- *Options:* Start before discharge / Defer to early clinic / Withhold because of bleeding risk
- *It depends on:* stroke risk score, bleeding risk, kidney function, cardioversion done, follow-up access, drug cost
- *AI today:* Validated tools
- *Guidance to check:* ACC/AHA/ACCP/HRS: Atrial fibrillation; CAEP: Acute atrial fibrillation and flutter best practices
- <sub>`emerge-034`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Bacterial meningitis</b> (1)</summary>

**🔺 Give antibiotics before lumbar puncture in suspected bacterial meningitis?**

- *When:* Choose treatment
- *Options:* Antibiotics now then puncture / Puncture first / Treat without puncture
- *It depends on:* expected delay, need for CT, shock, rash, immune status, bleeding risk
- *AI today:* Early research
- *Guidance to check:* IDSA: Bacterial meningitis
- <sub>`emerge-035`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Bleeding on blood thinners</b> (1)</summary>

**🔺 Reverse a direct oral anticoagulant or stop it and support when bleeding is serious?**

- *When:* Choose treatment
- *Options:* Stop drug and support / Clotting factor concentrate / Idarucizumab if the drug is dabigatran
- *It depends on:* which anticoagulant, bleeding site, blood pressure, last dose time, kidney function, clot risk
- *AI today:* Early research
- *Guidance to check:* ACC: Bleeding on oral anticoagulants; FDA: andexanet safety communication
- *Also faced in:* [Hematology and transfusion](hematology-and-transfusion.md)
- <sub>`emerge-005`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Blunt abdominal trauma</b> (2)</summary>

**🟡 Order abdominal CT in a child after blunt trauma with a mild belly exam?**

- *When:* Choose tests
- *Options:* No CT and discharge / Observe with repeat exam and blood tests / Abdominal CT
- *It depends on:* belly wall bruising, mental state, tenderness, vomiting, liver tests, injury mechanism
- *AI today:* Validated tools
- *Guidance to check:* PECARN: Pediatric abdominal trauma rule; ACR: Major blunt trauma
- *Also faced in:* [General surgery and trauma](general-surgery-and-trauma.md)
- <sub>`emerge-036`, challenged by a second AI</sub>

**🔺 Go to surgery or CT when bedside ultrasound shows free fluid after blunt trauma?**

- *When:* Diagnose
- *Options:* Operating room now / CT with contrast / Repeat ultrasound with resuscitation
- *It depends on:* blood pressure, response to blood, fluid amount, pelvic fracture, pregnancy, scan quality
- *AI today:* Validated tools
- *Guidance to check:* ACS: Trauma initial assessment; EAST: Blunt abdominal trauma evaluation
- <sub>`emerge-037`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Boarding patients</b> (1)</summary>

**🔺 Upgrade the planned ward bed when a patient waiting in the emergency department changes?**

- *When:* Monitor
- *Options:* Keep ward bed / Request step-down or ICU / Emergency reassessment before moving
- *It depends on:* vital sign trend, warning score, oxygen need, wait time, nurse concern, treatment response
- *AI today:* Validated tools
- *Guidance to check:* ACEP: Boarding of admitted patients; SCCM: ICU admission, discharge and triage
- <sub>`emerge-006`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Brain hemorrhage</b> (1)</summary>

**🔺 Lower blood pressure and reverse anticoagulation at once for bleeding inside the brain?**

- *When:* Choose treatment
- *Options:* Blood pressure lowering and reversal now / Urgent neurosurgical transfer / Comfort-focused care after family discussion
- *It depends on:* blood pressure, anticoagulant type and last dose, alertness, bleed size and site, blood in ventricles, neurosurgery access
- *AI today:* Validated tools
- *Guidance to check:* AHA/ASA: Spontaneous intracerebral hemorrhage
- <sub>`emerge-125`, draft</sub>

</details>

<details>
<summary><b>Bronchiolitis</b> (2)</summary>

**🟡 Admit or send home an infant with bronchiolitis who is feeding less than usual?**

- *When:* Judge risk and stage
- *Options:* Home with return advice / Short observation / Admit
- *It depends on:* age, prematurity, oxygen level, feeding and wet diapers, day of illness, pauses in breathing
- *AI today:* Validated tools
- *Guidance to check:* AAP: Bronchiolitis; CPS: Bronchiolitis
- *Also faced in:* [Pediatrics and newborn care](pediatrics-and-newborn-care.md)
- <sub>`emerge-038`, challenged by a second AI</sub>

**🔺 Step up from low-flow to high-flow oxygen in an infant tiring with bronchiolitis?**

- *When:* Monitor
- *Options:* Continue low-flow oxygen / Trial high-flow oxygen / Pressure support in pediatric ICU
- *It depends on:* work of breathing trend, oxygen level, breathing rate, pauses in breathing, age, prematurity
- *AI today:* Early research
- *Guidance to check:* AAP: Bronchiolitis; CPS: Bronchiolitis
- <sub>`emerge-039`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Cardiac arrest</b> (1)</summary>

**🔺 Stop resuscitation or continue in the emergency department?**

- *When:* Dose and deliver
- *Options:* Continue / Refer for extracorporeal support / Stop resuscitation
- *It depends on:* witnessed collapse, first rhythm, time without flow, exhaled carbon dioxide, reversible cause, known wishes
- *AI today:* Validated tools
- *Guidance to check:* AHA: Cardiopulmonary resuscitation and emergency cardiovascular care
- <sub>`emerge-040`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Cellulitis</b> (1)</summary>

**🟡 Treat cellulitis at home with tablets or admit for intravenous antibiotics?**

- *When:* Judge risk and stage
- *Options:* Oral treatment at home / Long-acting or outpatient intravenous treatment / Admit
- *It depends on:* fever and heart rate, spread rate, diabetes, immune status, failed oral treatment, home support
- *AI today:* Validated tools
- *Guidance to check:* IDSA: Skin and soft tissue infections
- <sub>`emerge-041`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Chest pain</b> (3)</summary>

**🟡 Activate the cath lab for an ECG that suggests a blocked artery without classic ST elevation?**

- *When:* Triage
- *Options:* Activate cath lab / Urgent cardiology call with repeat ECG / Continue troponin pathway
- *It depends on:* ECG pattern, ongoing pain, serial ECG change, posterior leads, old ECG, shock
- *AI today:* Authorized product, such as Powerful Medical Queen of Hearts
- *Guidance to check:* ACC/AHA: Acute coronary syndromes; ACEP: ST-elevation myocardial infarction
- <sub>`emerge-042`, challenged by a second AI</sub>

**🟡 Repeat troponin or rule out a heart attack on a single early sample?**

- *When:* Choose tests
- *Options:* Rule out on one sample / Repeat at 1 to 3 hours / Observe for longer serial testing
- *It depends on:* time since pain onset, assay type, first troponin value, ECG, kidney function
- *AI today:* Validated tools
- *Guidance to check:* ACC/AHA: Chest pain evaluation; ACEP: Non-ST-elevation acute coronary syndromes
- <sub>`emerge-043`, challenged by a second AI</sub>

**🟡 Discharge without stress testing or coronary CT when troponins are negative?**

- *When:* Judge risk and stage
- *Options:* Discharge with clinic follow-up / Observation unit testing / Admit to cardiology
- *It depends on:* HEART score, age, ECG, recent cardiac testing, known coronary disease, follow-up access
- *AI today:* Validated tools
- *Guidance to check:* ACC/AHA: Chest pain evaluation; ACEP: Non-ST-elevation acute coronary syndromes
- <sub>`emerge-044`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Community-acquired pneumonia</b> (1)</summary>

**🟡 Treat at home, on the ward or in ICU?**

- *When:* Judge risk and stage
- *Options:* Home treatment / Ward admission / ICU or step-down
- *It depends on:* severity score, oxygen level, age, confusion, comorbidities, ability to take tablets
- *AI today:* Validated tools
- *Guidance to check:* ATS/IDSA: Community-acquired pneumonia; ACEP: Community-acquired pneumonia
- *Also faced in:* [Pulmonology and sleep](pulmonology-and-sleep.md)
- <sub>`emerge-045`, challenged by a second AI</sub>

</details>

<details>
<summary><b>COPD attack</b> (2)</summary>

**🟡 Add an antibiotic to bronchodilators and steroids for this COPD attack?**

- *When:* Choose treatment
- *Options:* No antibiotic / Oral antibiotic / Intravenous antibiotic
- *It depends on:* sputum color and volume, breathlessness, chest X-ray, ventilation need, inflammatory markers, prior resistant bacteria
- *AI today:* Validated tools
- *Guidance to check:* VA/DoD: COPD; ATS: COPD exacerbations
- <sub>`emerge-046`, challenged by a second AI</sub>

**🔺 Start noninvasive ventilation or adjust controlled oxygen first when carbon dioxide is high?**

- *When:* Dose and deliver
- *Options:* Controlled oxygen and bronchodilators / Noninvasive ventilation / Intubate / Comfort-focused care
- *It depends on:* blood pH, carbon dioxide level, breathing rate, alertness, oxygen given before arrival, treatment wishes
- *AI today:* Validated tools
- *Guidance to check:* ATS: Noninvasive ventilation for acute respiratory failure; VA/DoD: COPD
- *Also faced in:* [Pulmonology and sleep](pulmonology-and-sleep.md)
- <sub>`emerge-047`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Croup</b> (1)</summary>

**🟡 Add nebulized epinephrine to a steroid in a child with croup?**

- *When:* Choose treatment
- *Options:* Steroid alone / Steroid plus nebulized epinephrine / Call airway team
- *It depends on:* noisy breathing at rest, chest retractions, agitation or drowsiness, oxygen level, response to steroid, prior airway problem
- *AI today:* Validated tools
- *Guidance to check:* CPS: Croup management in the emergency department
- <sub>`emerge-048`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Defibrillator shock</b> (1)</summary>

**🔺 Discharge after a single implanted defibrillator shock when the patient now feels well?**

- *When:* Hand over and follow up
- *Options:* Discharge with device clinic visit / Device check before deciding / Admit to cardiology
- *It depends on:* number of shocks, device readout, ischemia symptoms, electrolytes, heart failure signs, missed medicines
- *AI today:* Early research
- *Guidance to check:* ACC/AHA/HRS: Ventricular arrhythmias
- <sub>`emerge-049`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Dehydration in children</b> (1)</summary>

**🟡 Rehydrate by mouth, feeding tube or vein in a vomiting child with dehydration?**

- *When:* Choose treatment
- *Options:* Oral fluids after ondansetron / Nasogastric fluids / Intravenous fluids
- *It depends on:* dehydration score, mental state, vomiting after ondansetron, glucose, sodium, age
- *AI today:* Validated tools
- *Guidance to check:* CDC: Acute gastroenteritis in children; CPS: Oral rehydration and ondansetron
- <sub>`emerge-050`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Diabetic ketoacidosis</b> (3)</summary>

**🟡 Diagnose ketoacidosis when glucose is near normal but the patient is vomiting or acidotic?**

- *When:* Diagnose
- *Options:* Start ketoacidosis treatment / Treat starvation or alcoholic ketosis / Search for another acidosis cause
- *It depends on:* blood ketones, pH, SGLT2 inhibitor use, pregnancy, recent fasting or surgery, alcohol use
- *AI today:* Early research
- *Guidance to check:* ADA: Hyperglycemic crises in adults; FDA: SGLT2 inhibitor ketoacidosis warning
- <sub>`emerge-051`, challenged by a second AI</sub>

**🟡 Manage mild ketoacidosis with injected insulin outside the ICU or admit for an insulin infusion?**

- *When:* Judge risk and stage
- *Options:* Observation unit with subcutaneous insulin / Ward or step-down / ICU infusion
- *It depends on:* pH, alertness, trigger illness, pregnancy, kidney or heart disease, nurse staffing
- *AI today:* Validated tools
- *Guidance to check:* ADA: Hyperglycemic crises in adults
- <sub>`emerge-052`, challenged by a second AI</sub>

**🟡 Delay insulin until potassium is replaced in ketoacidosis?**

- *When:* Dose and deliver
- *Options:* Start insulin with potassium / Replace potassium before insulin / Start insulin without potassium
- *It depends on:* potassium level, ECG, kidney function, urine output, acidosis severity, time to replacement
- *AI today:* Early research
- *Guidance to check:* ADA: Hyperglycemic crises in adults
- *Also faced in:* [Endocrinology and diabetes](endocrinology-and-diabetes.md)
- <sub>`emerge-053`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Early pregnancy bleeding</b> (2)</summary>

**🟡 Do pelvic ultrasound now when the pregnancy hormone level is below the usual visible range?**

- *When:* Choose tests
- *Options:* Ultrasound now / Repeat hormone in 48 hours / Gynecology consult
- *It depends on:* pain, vital signs, hormone level, ectopic risk factors, bedside ultrasound, weeks since last period
- *AI today:* Early research
- *Guidance to check:* ACEP: Early pregnancy; ACOG: Tubal ectopic pregnancy
- <sub>`emerge-054`, challenged by a second AI</sub>

**🟡 Discharge a stable patient with a pregnancy of unknown location?**

- *When:* Hand over and follow up
- *Options:* Discharge with 48-hour recheck / Gynecology review now / Admit for observation
- *It depends on:* pain, free fluid, hormone level, ability to return, ectopic risk factors
- *AI today:* Validated tools
- *Guidance to check:* ACOG: Tubal ectopic pregnancy; ACEP: Early pregnancy
- <sub>`emerge-055`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Emergency airway</b> (1)</summary>

**🔺 Use rapid sequence intubation, an awake technique or a surgical airway when a hard airway is predicted?**

- *When:* Dose and deliver
- *Options:* Rapid sequence intubation with rescue plan / Awake intubation / Surgical airway first / Call anesthesia or surgical backup
- *It depends on:* airway anatomy, oxygen reserve, blood pressure, neck swelling or trauma, cooperation, time available
- *AI today:* Early research
- *Guidance to check:* ASA: Difficult airway management; ACEP: Emergency airway management
- *Also faced in:* [Critical care](critical-care.md)
- <sub>`emerge-126`, draft</sub>

</details>

<details>
<summary><b>Eye injury</b> (1)</summary>

**🔺 Treat as a ruptured eyeball after injury when the exam is limited by swelling?**

- *When:* Diagnose
- *Options:* Shield eye and call ophthalmology / Orbital CT first / Treat as surface injury
- *It depends on:* mechanism, vision, pupil shape, bleeding inside the eye, metal striking metal, CT findings
- *AI today:* Early research
- *Guidance to check:* AAO: Open globe injury; ACR: Orbital imaging and vision loss
- <sub>`emerge-056`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Eyelid and orbital infection</b> (1)</summary>

**🟡 Order orbital CT for a child with a red, swollen eyelid and fever?**

- *When:* Choose tests
- *Options:* Oral antibiotics with recheck / Orbital CT with contrast / Admit and observe before CT
- *It depends on:* pain with eye movement, bulging eye, vision, ability to open eye, age, response to antibiotics
- *AI today:* Validated tools
- *Guidance to check:* AAP: Acute bacterial sinusitis; ACR: Orbital imaging and vision loss
- *Also faced in:* [Ophthalmology](ophthalmology.md)
- <sub>`emerge-057`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Falls in older adults</b> (1)</summary>

**🟡 Send an older adult home after a fall when tests find no serious injury?**

- *When:* Hand over and follow up
- *Options:* Home with fall prevention referral / Physical therapy or geriatric review first / Observation or admission
- *It depends on:* walking test, reason for fall, home support, cognition, medicines, previous falls
- *AI today:* Validated tools
- *Guidance to check:* ACEP: Geriatric emergency department care; CDC: STEADI fall prevention
- <sub>`emerge-007`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Febrile seizure</b> (1)</summary>

**🟡 Do a lumbar puncture in a young child after a febrile seizure?**

- *When:* Choose tests
- *Options:* No lumbar puncture / Observe and re-examine / Lumbar puncture
- *It depends on:* age, vaccine status, prior antibiotics, neck stiffness, seizure duration, return to baseline
- *AI today:* Early research
- *Guidance to check:* AAP: Simple febrile seizure evaluation
- *Also faced in:* [Neurology and stroke](neurology-and-stroke.md)
- <sub>`emerge-058`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Fever in young infants</b> (2)</summary>

**🔺 Do a lumbar puncture in a well-looking infant aged 22 to 60 days with fever?**

- *When:* Choose tests
- *Options:* Lumbar puncture and antibiotics / Blood and urine tests only / Observe without puncture
- *It depends on:* exact age, inflammatory markers, urine result, prematurity, virus test, parental preference
- *AI today:* Validated tools
- *Guidance to check:* AAP: Well-appearing febrile infants 8 to 60 days old
- *Also faced in:* [Infectious disease](infectious-disease.md)
- <sub>`emerge-059`, challenged by a second AI</sub>

**🔺 Send home while blood and urine cultures are pending?**

- *When:* Hand over and follow up
- *Options:* Home with next-day review / Observe in hospital / Admit on antibiotics
- *It depends on:* age, inflammatory markers, urine result, appearance, reliable return within 24 hours
- *AI today:* Validated tools
- *Guidance to check:* AAP: Well-appearing febrile infants 8 to 60 days old
- <sub>`emerge-060`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Fever with low white cells</b> (1)</summary>

**🟡 Give antibiotics at once and admit, or send home a low-risk chemotherapy patient with fever?**

- *When:* Judge risk and stage
- *Options:* Antibiotics within the hour and admit / First dose then outpatient oral antibiotics / Await blood count before antibiotics
- *It depends on:* neutrophil count, risk score, blood pressure, cancer type, central line, distance from hospital
- *AI today:* Validated tools
- *Guidance to check:* IDSA: Fever and neutropenia in cancer; ASCO/IDSA: Outpatient management of fever and neutropenia
- <sub>`emerge-127`, draft</sub>

</details>

<details>
<summary><b>First seizure</b> (1)</summary>

**🟡 Order emergency head imaging in a child after a first seizure without fever?**

- *When:* Choose tests
- *Options:* No emergency imaging / Outpatient MRI / Emergency MRI or CT
- *It depends on:* age, focal onset, return to baseline, head injury, neurologic exam, shunt or cancer history
- *AI today:* Early research
- *Guidance to check:* ACR: Seizures in children; AAN: First nonfebrile seizure in children
- <sub>`emerge-061`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Hand infection</b> (1)</summary>

**🔺 Send a swollen, painful finger for emergency hand surgery or treat with antibiotics?**

- *When:* Triage
- *Options:* Emergency hand surgery / Intravenous antibiotics and recheck / Oral antibiotics at home
- *It depends on:* finger held bent, pain on straightening, tendon sheath tenderness, puncture or fight bite, diabetes, time course
- *AI today:* Early research
- *Guidance to check:* ASSH: Hand infections; IDSA: Skin and soft tissue infections
- <sub>`emerge-062`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Heart attack with ST elevation</b> (1)</summary>

**🔺 Give a clot-dissolving drug or transfer for emergency angioplasty from a hospital without a cath lab?**

- *When:* Choose treatment
- *Options:* Thrombolysis then transfer / Transfer for primary angioplasty / Stabilize shock and get cardiology advice
- *It depends on:* expected transfer time, symptom duration, bleeding risk, shock, age, ECG territory
- *AI today:* Validated tools
- *Guidance to check:* ACC/AHA: Acute coronary syndromes
- <sub>`emerge-128`, draft</sub>

</details>

<details>
<summary><b>Heat stroke</b> (1)</summary>

**🔺 Immerse in ice water or use evaporative cooling when heat illness causes confusion?**

- *When:* Choose treatment
- *Options:* Ice water immersion / Evaporative cooling with ice packs / Intubate and cool in parallel
- *It depends on:* core temperature, exertional or classic type, age, airway status, seizures, staff and equipment
- *AI today:* Early research
- *Guidance to check:* Wilderness Medical Society: Heat illness; CDC: Heat-related illness
- <sub>`emerge-063`, challenged by a second AI</sub>

</details>

<details>
<summary><b>High potassium</b> (2)</summary>

**🟡 Give intravenous calcium when potassium is high but the ECG looks normal?**

- *When:* Choose treatment
- *Options:* Calcium now / Shift potassium and monitor / Repeat sample first
- *It depends on:* potassium level, rate of rise, kidney failure, hemolyzed sample, ongoing tissue breakdown, rate-slowing drugs
- *AI today:* Validated tools
- *Guidance to check:* AHA: Cardiac arrest in special circumstances, hyperkalemia
- <sub>`emerge-064`, challenged by a second AI</sub>

**🔺 Call for emergency dialysis or continue medical treatment for high potassium?**

- *When:* Choose treatment
- *Options:* Medical treatment with repeat tests / Urgent dialysis / Transfer for dialysis
- *It depends on:* response to treatment, urine output, ECG changes, missed dialysis, fluid overload, acidosis
- *AI today:* Early research
- *Guidance to check:* AHA: Cardiac arrest in special circumstances, hyperkalemia; KDIGO: Acute kidney injury
- <sub>`emerge-065`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Hip fracture pain</b> (1)</summary>

**🟡 Give a nerve block instead of relying on opioids for hip fracture pain?**

- *When:* Dose and deliver
- *Options:* Nerve block / Low-dose opioid / Combined approach
- *It depends on:* anticoagulant use, delirium risk, kidney function, breathing reserve, operator skill, ability to consent
- *AI today:* Early research
- *Guidance to check:* AAOS: Hip fractures in older adults; ACEP: Ultrasound-guided nerve blocks
- <sub>`emerge-066`, challenged by a second AI</sub>

</details>

<details>
<summary><b>HIV screening</b> (1)</summary>

**🟡 Offer an HIV test during an emergency visit for an unrelated problem?**

- *When:* Prevent and screen
- *Options:* Offer opt-out test / Offer only if risk factors / Refer for outpatient testing
- *It depends on:* age, previous test date, risk exposure, local prevalence, ability to receive results
- *AI today:* Validated tools
- *Guidance to check:* USPSTF: HIV screening; CDC: HIV testing in health care settings
- <sub>`emerge-067`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Hot swollen joint</b> (1)</summary>

**🟡 Aspirate a hot swollen joint when gout seems the likely cause?**

- *When:* Choose tests
- *Options:* Aspirate now / Treat as gout with close recheck / Orthopedic aspiration of artificial joint
- *It depends on:* fever, gout history, immune status, joint replacement, overlying skin infection, inflammatory markers
- *AI today:* Early research
- *Guidance to check:* IDSA: Prosthetic joint infection; ACR: Suspected septic arthritis imaging
- *Also faced in:* [Rheumatology](rheumatology.md)
- <sub>`emerge-068`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Hypothermia</b> (1)</summary>

**🔺 Rewarm externally or refer for extracorporeal rewarming in severe hypothermia?**

- *When:* Choose treatment
- *Options:* External and warmed fluid rewarming / Extracorporeal rewarming / Stop resuscitation
- *It depends on:* core temperature, pulse and rhythm, blood pressure, potassium, asphyxia before cooling, distance to center
- *AI today:* Validated tools
- *Guidance to check:* AHA: Cardiac arrest in special circumstances, hypothermia; Wilderness Medical Society: Accidental hypothermia
- <sub>`emerge-069`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Imminent delivery</b> (1)</summary>

**🔺 Deliver in the emergency department or move a laboring patient to an obstetric unit?**

- *When:* Triage
- *Options:* Deliver here / Move to in-house labor unit / Transfer to another hospital
- *It depends on:* urge to push, cervical dilation, contraction frequency, previous births, distance to unit, weeks pregnant
- *AI today:* Early research
- *Guidance to check:* CMS: EMTALA; ACOG: Hospital-based triage of obstetric patients
- <sub>`emerge-070`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Interhospital transfer</b> (1)</summary>

**🔺 Transfer now or stabilize further when the needed specialist is elsewhere?**

- *When:* Hand over and follow up
- *Options:* Transfer now / Stabilize then transfer / Treat locally with remote advice
- *It depends on:* airway and blood pressure stability, time-critical diagnosis, distance, transport crew, accepting bed
- *AI today:* Early research
- *Guidance to check:* CMS: EMTALA; ACEP: Interfacility transfer
- <sub>`emerge-071`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Intussusception</b> (1)</summary>

**🟡 Order bowel ultrasound in a young child with episodes of crying or unexplained drowsiness?**

- *When:* Choose tests
- *Options:* Ultrasound now / Observe and re-examine / Surgical consult without waiting for imaging
- *It depends on:* age, pain pattern, vomiting, blood in stool, abdominal mass, recent viral illness
- *AI today:* Early research
- *Guidance to check:* ACR: suspected intussusception
- <sub>`emerge-008`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Kidney stone</b> (2)</summary>

**🟡 Use ultrasound rather than CT for suspected kidney stone pain?**

- *When:* Choose tests
- *Options:* Bedside or formal ultrasound / Low-dose CT / No imaging now
- *It depends on:* age, prior stones, fever, pregnancy, single kidney, aneurysm risk
- *AI today:* Validated tools
- *Guidance to check:* ACR: Acute onset flank pain; AUA: Surgical management of stones
- <sub>`emerge-072`, challenged by a second AI</sub>

**🔺 Call urology for urgent drainage when a blocking stone comes with possible infection?**

- *When:* Choose treatment
- *Options:* Emergency drainage with antibiotics / Antibiotics and urgent urology review / Admit and observe with repeat tests
- *It depends on:* fever, urinalysis, blood pressure and lactate, stone size and kidney swelling on imaging, single kidney, immune status or pregnancy
- *AI today:* Early research
- *Guidance to check:* AUA: Surgical management of stones
- <sub>`emerge-009`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Knee dislocation</b> (1)</summary>

**🔺 Order CT angiography when pulses are normal after a dislocated knee is reduced?**

- *When:* Choose tests
- *Options:* Repeat pulse checks in hospital / CT angiography / Vascular surgery without imaging
- *It depends on:* ankle to arm pressure ratio, pulse exam, nerve deficit, injury energy, body weight, time since injury
- *AI today:* Early research
- *Guidance to check:* Local policy
- *Also faced in:* [Orthopedics and sports medicine](orthopedics-and-sports-medicine.md)
- <sub>`emerge-010`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Knocked-out tooth</b> (1)</summary>

**🟡 Replant a knocked-out tooth in the emergency department?**

- *When:* Choose treatment
- *Options:* Replant and splint now / Store tooth and send to dentist / Do not replant
- *It depends on:* baby or adult tooth, time out of mouth, storage liquid, root damage, socket fracture, inhalation risk
- *AI today:* Early research
- *Guidance to check:* AAPD: Acute dental trauma; AAE: Traumatic dental injuries
- <sub>`emerge-073`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Late pregnancy bleeding</b> (1)</summary>

**🔺 Get an ultrasound first or move straight to delivery care for bleeding in late pregnancy?**

- *When:* Choose tests
- *Options:* Ultrasound with no digital exam until placenta located / Observe with fetal monitoring / Immediate obstetric transfer or delivery
- *It depends on:* placenta location on prior scan, blood loss, pain and uterine firmness, blood pressure, fetal heart rate, weeks pregnant
- *AI today:* Early research
- *Guidance to check:* SOGC: Placenta previa; ACR: Second and third trimester vaginal bleeding
- <sub>`emerge-074`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Leaving against advice</b> (1)</summary>

**🔺 Can this patient refuse care and leave despite a serious possible diagnosis?**

- *When:* Hand over and follow up
- *Options:* Respect refusal with safety plan / Reassess when sober / Hold under local law
- *It depends on:* understanding, reasoning, intoxication, cognitive impairment, suicide risk, language barrier
- *AI today:* Human judgment
- *Guidance to check:* ACEP: Informed refusal; CMS: EMTALA
- <sub>`emerge-075`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Limb fracture</b> (1)</summary>

**🟡 Treat as fractured when the X-ray looks normal but the bone is tender?**

- *When:* Diagnose
- *Options:* Splint and repeat imaging / CT or MRI now / Treat as sprain
- *It depends on:* tenderness site, mechanism, growth plate age, X-ray views, function, osteoporosis
- *AI today:* Authorized product, such as Gleamer BoneView
- *Guidance to check:* ACR: Acute hand and wrist trauma; AAOS: Distal radius fractures
- <sub>`emerge-076`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Limping child</b> (1)</summary>

**🔺 Aspirate the hip or observe when a limping child might have a joint infection?**

- *When:* Choose tests
- *Options:* Observe with next-day recheck / Hip ultrasound and aspiration / MRI and orthopedic consult
- *It depends on:* fever, weight bearing, inflammatory markers and white cell count, hip ultrasound fluid, age, Lyme disease exposure
- *AI today:* Validated tools
- *Guidance to check:* PIDS/IDSA: Acute bacterial arthritis in children; ACR: Acutely limping child
- <sub>`emerge-011`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Low blood sugar</b> (1)</summary>

**🟡 Observe overnight or discharge once glucose recovers after a severe low?**

- *When:* Hand over and follow up
- *Options:* Discharge after a meal / Observe with serial glucose / Admit
- *It depends on:* sulfonylurea or long-acting insulin use, kidney function, age, food intake, cause found, home supervision
- *AI today:* Early research
- *Guidance to check:* ADA: Standards of care, hypoglycemia; Endocrine Society: Management of hypoglycemia in diabetes
- <sub>`emerge-077`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Low sodium</b> (2)</summary>

**🔺 Give concentrated saline for low sodium with confusion or a seizure?**

- *When:* Choose treatment
- *Options:* Concentrated saline bolus / Fluid restriction and workup / Isotonic saline
- *It depends on:* symptom severity, sodium level, speed of onset, fluid status, liver disease or alcohol use, other causes of confusion
- *AI today:* Early research
- *Guidance to check:* US expert panel: Hyponatremia evaluation and treatment
- *Also faced in:* [Endocrinology and diabetes](endocrinology-and-diabetes.md), [Nephrology](nephrology.md)
- <sub>`emerge-078`, challenged by a second AI</sub>

**🔺 Actively re-lower sodium when it has risen faster than planned in the emergency department?**

- *When:* Monitor
- *Options:* Stop sodium and recheck / Give free water with or without desmopressin / Continue current plan
- *It depends on:* size and speed of rise, starting sodium, alcohol use, malnutrition, low potassium, urine output
- *AI today:* Validated tools
- *Guidance to check:* US expert panel: Hyponatremia evaluation and treatment
- <sub>`emerge-079`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Lower GI bleeding</b> (1)</summary>

**🟡 Order CT angiography or plan colonoscopy for heavy rectal bleeding?**

- *When:* Choose tests
- *Options:* CT angiography now / Upper endoscopy first / Inpatient colonoscopy / Outpatient follow-up
- *It depends on:* blood pressure, ongoing bleeding, kidney function, anticoagulant use, possible upper source, recent polyp removal
- *AI today:* Validated tools
- *Guidance to check:* ACG: Lower gastrointestinal bleeding; ACR: Lower gastrointestinal tract bleeding
- *Also faced in:* [Gastroenterology and liver](gastroenterology-and-liver.md), [Radiology](radiology.md)
- <sub>`emerge-080`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Major trauma</b> (1)</summary>

**🔺 Order whole-body CT or targeted imaging after blunt trauma?**

- *When:* Choose tests
- *Options:* Whole-body CT / Targeted CT / X-ray and observation / Operating room without CT
- *It depends on:* mechanism, blood pressure, exam reliability, age, pregnancy, bedside ultrasound
- *AI today:* Validated tools
- *Guidance to check:* ACR: Major blunt trauma; ACS: Imaging in trauma
- <sub>`emerge-129`, draft</sub>

</details>

<details>
<summary><b>Middle ear infection</b> (1)</summary>

**🟡 Give antibiotics now or watch and wait for a child's middle ear infection?**

- *When:* Choose treatment
- *Options:* Antibiotics now / Delayed prescription / Observe with pain relief
- *It depends on:* age, one or both ears, ear drainage, fever, pain severity, follow-up access
- *AI today:* Validated tools
- *Guidance to check:* AAP: Acute otitis media; CDC: Outpatient antibiotic stewardship
- <sub>`emerge-081`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Minor head injury</b> (3)</summary>

**🟡 Does this adult with a minor head injury need a CT?**

- *When:* Choose tests
- *Options:* Head CT / Observe / Discharge with advice
- *It depends on:* age, coma score, vomiting, memory loss, signs of skull fracture, blood thinners, intoxication or seizure
- *AI today:* Validated tools
- *Guidance to check:* ACEP: Mild traumatic brain injury
- <sub>`emerge-012`, reviewed by an AI specialist</sub>

**🟡 Scan or observe a young child after a fall with a normal exam?**

- *When:* Choose tests
- *Options:* Discharge without CT / Observe several hours / Head CT
- *It depends on:* age, fall height, loss of consciousness, vomiting, scalp swelling, parent report of behavior
- *AI today:* Validated tools
- *Guidance to check:* CDC: Pediatric mild traumatic brain injury; PECARN: Pediatric head injury rule
- <sub>`emerge-082`, challenged by a second AI</sub>

**🟡 Observe or repeat CT after a normal first scan in a patient on an anticoagulant?**

- *When:* Hand over and follow up
- *Options:* Discharge with return advice / Observe / Repeat head CT
- *It depends on:* drug type, age, injury mechanism, symptoms, INR, home supervision
- *AI today:* Validated tools
- *Guidance to check:* ACEP: Mild traumatic brain injury
- <sub>`emerge-083`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Neck injury</b> (1)</summary>

**🟡 Clear the neck on examination alone or order CT in an older adult after a low fall?**

- *When:* Choose tests
- *Options:* Clear clinically / Neck CT / Collar and MRI
- *It depends on:* age, midline tenderness, neurologic signs, alertness, distracting injury, neck movement
- *AI today:* Validated tools
- *Guidance to check:* ACR: Suspected spine trauma; Ottawa Hospital Research Institute: Canadian C-spine rule
- <sub>`emerge-084`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Necrotizing infection</b> (1)</summary>

**🔺 Call for surgical exploration when pain is severe but the skin looks nearly normal?**

- *When:* Diagnose
- *Options:* Surgical exploration now / CT while surgeon is called / Mark margins and re-examine
- *It depends on:* pain out of proportion, spread rate, shock, lactate and sodium, gas on imaging, diabetes
- *AI today:* Validated tools
- *Guidance to check:* IDSA: Skin and soft tissue infections; ACR: Soft tissue infection imaging
- <sub>`emerge-085`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Nosebleed</b> (1)</summary>

**🟡 Pack the nose or keep trying pressure, cautery and topical medicine?**

- *When:* Choose treatment
- *Options:* Further pressure and topical medicine / Cautery / Nasal packing / Specialist or artery procedure
- *It depends on:* visible bleeding site, bleeding duration, anticoagulant use, blood pressure, bleeding disorder, prior packing
- *AI today:* Early research
- *Guidance to check:* AAO-HNS: Nosebleed
- <sub>`emerge-086`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Opioid overdose</b> (1)</summary>

**🟡 Discharge, keep observing or start an infusion after a person wakes with naloxone?**

- *When:* Monitor
- *Options:* Discharge with take-home naloxone / Observe longer / Naloxone infusion and admission
- *It depends on:* opioid type and duration, repeat sedation, oxygen level, breathing rate, other sedatives taken, safe company at home
- *AI today:* Validated tools
- *Guidance to check:* ACEP: Opioids; ACMT: Naloxone and opioid toxicity
- *Also faced in:* [Toxicology and poisoning](toxicology-and-poisoning.md)
- <sub>`emerge-130`, draft</sub>

</details>

<details>
<summary><b>Opioid use disorder</b> (1)</summary>

**🟡 Start buprenorphine in the emergency department?**

- *When:* Choose treatment
- *Options:* Start in department / Prescribe home start / Refer without starting
- *It depends on:* withdrawal severity, last opioid and type, methadone use, pregnancy, patient readiness, follow-up access
- *AI today:* Validated tools
- *Guidance to check:* ACEP: Opioids; ASAM: Opioid use disorder treatment
- <sub>`emerge-131`, draft</sub>

</details>

<details>
<summary><b>Pneumothorax</b> (2)</summary>

**🟡 Is this dark lung edge on a portable chest X-ray a collapsed lung or an artifact?**

- *When:* Diagnose
- *Options:* Treat as pneumothorax / Lung ultrasound or CT / Repeat X-ray
- *It depends on:* symptoms, lung ultrasound, skin fold pattern, ventilation status, recent procedure
- *AI today:* Authorized product, such as GE HealthCare Critical Care Suite
- *Guidance to check:* ACR: Acute respiratory illness imaging
- <sub>`emerge-087`, challenged by a second AI</sub>

**🟡 Observe, aspirate or drain a first spontaneous pneumothorax in a stable patient?**

- *When:* Choose treatment
- *Options:* Observe without drainage / Needle aspiration / Ambulatory valve device / Small-bore chest tube
- *It depends on:* breathlessness, size, oxygen level, underlying lung disease, follow-up access
- *AI today:* Early research
- *Guidance to check:* CHEST: Spontaneous pneumothorax management
- *Also faced in:* [Pulmonology and sleep](pulmonology-and-sleep.md)
- <sub>`emerge-013`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Poisoning</b> (1)</summary>

**🔺 Which tests, decontamination and observation time for an overdose of an unknown substance?**

- *When:* Choose tests
- *Options:* Supportive care and timed observation / Activated charcoal / Antidote and ICU / Poison center advice first
- *It depends on:* mental state, vital signs and pupils, ECG intervals, time since ingestion, medicines in the home, acetaminophen and salicylate levels
- *AI today:* Early research
- *Guidance to check:* America's Poison Centers: Poison center consultation; ACEP: Acute toxic ingestion
- <sub>`emerge-132`, draft</sub>

</details>

<details>
<summary><b>Possible abuse</b> (1)</summary>

**🔺 Does this injury in a child or dependent older adult warrant a protective services report?**

- *When:* Diagnose
- *Options:* Report and keep safe / Specialist abuse evaluation first / Document and no report
- *It depends on:* injury pattern, developmental or functional ability, story consistency, delay in care, past visits, home safety
- *AI today:* Early research
- *Guidance to check:* AAP: Suspected child physical abuse; ACEP: Geriatric emergency department care
- <sub>`emerge-088`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Postpartum hemorrhage</b> (1)</summary>

**🔺 What next when bleeding continues after the first uterus-contracting drug in an emergency birth?**

- *When:* Choose treatment
- *Options:* Second uterotonic and tranexamic acid / Uterine balloon or vacuum device / Massive transfusion and operating room
- *It depends on:* measured blood loss, uterine tone, retained placenta, vaginal tears, blood pressure, clotting tests
- *AI today:* Early research
- *Guidance to check:* ACOG: Postpartum hemorrhage; SOGC: Postpartum hemorrhage
- <sub>`emerge-089`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Preeclampsia</b> (1)</summary>

**🔺 Start magnesium for headache and high blood pressure in late pregnancy or after birth?**

- *When:* Choose treatment
- *Options:* Magnesium and blood pressure treatment now / Blood pressure treatment and obstetric review / Seek another cause
- *It depends on:* blood pressure, headache or visual symptoms, weeks pregnant or days since birth, platelets and liver tests, kidney function, reflexes
- *AI today:* Validated tools
- *Guidance to check:* ACOG: Gestational hypertension and preeclampsia; ACEP: Late pregnancy and postpartum emergencies
- <sub>`emerge-090`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Procedural sedation</b> (1)</summary>

**🔺 Proceed with sedation in the emergency department or move to the operating room?**

- *When:* Dose and deliver
- *Options:* Sedate here / Regional block instead / Operating room anesthesia
- *It depends on:* airway anatomy, comorbidities, procedure urgency, last meal, age, staffing
- *AI today:* Early research
- *Guidance to check:* ACEP: Procedural sedation and analgesia; ASA: Moderate procedural sedation
- <sub>`emerge-091`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Pulmonary embolism</b> (3)</summary>

**🟡 Use D-dimer, go straight to CT angiography, or do neither when a lung clot is possible?**

- *When:* Choose tests
- *Options:* No testing / D-dimer with adjusted threshold / CT angiography now
- *It depends on:* pretest probability, clinical rule-out criteria, age, pregnancy, cancer, oxygen level
- *AI today:* Validated tools
- *Guidance to check:* ACEP: Acute venous thromboembolic disease; ASH: Venous thromboembolism diagnosis
- <sub>`emerge-092`, challenged by a second AI</sub>

**🟡 Is this small or single branch filling defect on CT a real clot that needs treatment?**

- *When:* Diagnose
- *Options:* Treat as clot / Leg ultrasound and radiology re-read / Withhold anticoagulation with follow-up
- *It depends on:* clot location, image quality, symptoms, leg ultrasound, cancer, bleeding risk
- *AI today:* Validated tools
- *Guidance to check:* CHEST: Antithrombotic therapy for venous thromboembolism; ACR: Suspected pulmonary embolism
- <sub>`emerge-093`, challenged by a second AI</sub>

**🟡 Send home on an oral anticoagulant or admit?**

- *When:* Judge risk and stage
- *Options:* Discharge on oral anticoagulant / Observation stay / Admit monitored or ICU bed
- *It depends on:* risk score, right heart strain, troponin, oxygen need, bleeding risk, home support
- *AI today:* Validated tools
- *Guidance to check:* ACEP: Acute venous thromboembolic disease; CHEST: Antithrombotic therapy for venous thromboembolism
- *Also faced in:* [Pulmonology and sleep](pulmonology-and-sleep.md)
- <sub>`emerge-094`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Respiratory failure</b> (1)</summary>

**🔺 Delay intubation to correct low blood pressure or severe acidosis first?**

- *When:* Dose and deliver
- *Options:* Resuscitate then intubate / Awake or sedative-only approach / Intubate immediately
- *It depends on:* blood pressure, pH, oxygen reserve, airway threat, right heart failure, predicted difficulty
- *AI today:* Early research
- *Guidance to check:* SCCM: Rapid sequence intubation in critically ill adults; ACEP: Emergency airway management
- <sub>`emerge-095`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Seizure in pregnancy</b> (1)</summary>

**🔺 Treat a seizure in late pregnancy or after birth as eclampsia before tests are back?**

- *When:* Diagnose
- *Options:* Treat as eclampsia and call obstetrics / Treat as epilepsy / Head imaging alongside treatment
- *It depends on:* weeks of pregnancy or days since birth, blood pressure, epilepsy history, headache, focal signs, platelets
- *AI today:* Early research
- *Guidance to check:* ACOG: Gestational hypertension and preeclampsia
- <sub>`emerge-096`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Sepsis</b> (4)</summary>

**🟡 Treat this fever with a fast heart rate as sepsis or as a simple infection?**

- *When:* Diagnose
- *Options:* Start sepsis bundle / Targeted tests and early recheck / Treat simple infection
- *It depends on:* lactate, organ dysfunction, mental state, immune status, suspected source, blood pressure
- *AI today:* Authorized product, such as Prenosis Sepsis ImmunoScore
- *Guidance to check:* SCCM: Surviving Sepsis Campaign adult guidelines; CDC: Hospital Sepsis Program Core Elements
- <sub>`emerge-097`, challenged by a second AI</sub>

**🟡 Give broad antibiotics immediately or finish a rapid workup first when shock is absent?**

- *When:* Choose treatment
- *Options:* Antibiotics now / Rapid workup then decide / Withhold and monitor
- *It depends on:* likelihood of infection, blood pressure, lactate, time since arrival, alternative diagnosis
- *AI today:* Validated tools
- *Guidance to check:* SCCM: Surviving Sepsis Campaign adult guidelines; CMS: SEP-1 sepsis measure
- <sub>`emerge-098`, challenged by a second AI</sub>

**🔺 Give the full initial fluid volume in septic shock with heart failure or dialysis?**

- *When:* Dose and deliver
- *Options:* Full volume / Small boluses with reassessment / Early vasopressor with less fluid
- *It depends on:* heart function, lung congestion on ultrasound, blood pressure, lactate, dialysis status, oxygen need
- *AI today:* Validated tools
- *Guidance to check:* SCCM: Surviving Sepsis Campaign adult guidelines; CMS: SEP-1 sepsis measure
- <sub>`emerge-099`, challenged by a second AI</sub>

**🔺 Is this patient responding to initial treatment, or is ICU care needed despite improved blood pressure?**

- *When:* Monitor
- *Options:* Ward with planned recheck / Step-down unit / ICU
- *It depends on:* repeat lactate, urine output, mental state, breathing rate, vasopressor need, source control
- *AI today:* Validated tools
- *Guidance to check:* SCCM: Surviving Sepsis Campaign adult guidelines
- <sub>`emerge-100`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Serious illness</b> (1)</summary>

**🔺 Intubate or start comfort-focused care when a dying patient's wishes are unclear on arrival?**

- *When:* Choose treatment
- *Options:* Full treatment / Time-limited trial / Comfort-focused care
- *It depends on:* advance directive or portable medical order, surrogate availability, usual function, reversibility, prognosis, stated values
- *AI today:* Human judgment
- *Guidance to check:* ACEP: Ethical issues at the end of life; National POLST: Portable medical orders
- <sub>`emerge-133`, draft</sub>

</details>

<details>
<summary><b>Severe agitation</b> (1)</summary>

**🔺 Use medication or restraint when an agitated patient does not calm with talking?**

- *When:* Choose treatment
- *Options:* Continue de-escalation / Offer oral medication / Injected sedation / Physical restraint with monitoring
- *It depends on:* immediate danger, likely cause, age, oxygen level, QT interval, pregnancy
- *AI today:* Human judgment
- *Guidance to check:* ACEP: Severe agitation; CMS: Restraint and seclusion rules
- <sub>`emerge-101`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Severe anemia</b> (1)</summary>

**🟡 Transfuse red cells or treat the cause when anemia is long-standing and the patient is stable?**

- *When:* Choose treatment
- *Options:* Transfuse now / Intravenous iron and clinic follow-up / Admit for workup without transfusion
- *It depends on:* hemoglobin, symptoms, heart disease, active bleeding, iron deficiency, transfusion wishes
- *AI today:* Validated tools
- *Guidance to check:* AABB: Red blood cell transfusion; AGA: Iron deficiency anemia
- <sub>`emerge-102`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Severe high blood pressure</b> (1)</summary>

**🟡 Treat very high blood pressure now when there are no signs of organ damage?**

- *When:* Choose treatment
- *Options:* No emergency treatment and clinic follow-up / Restart or start oral medicine / Look for organ damage
- *It depends on:* symptoms, repeat readings, pain or anxiety, missed medicines, kidney function, follow-up access
- *AI today:* Early research
- *Guidance to check:* ACEP: Asymptomatic elevated blood pressure; ACC/AHA: High blood pressure in adults
- <sub>`emerge-103`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Sexual assault</b> (1)</summary>

**🔺 Start HIV prevention drugs and emergency contraception after a sexual assault?**

- *When:* Prevent and screen
- *Options:* Start HIV prevention course / Emergency contraception and infection treatment only / Forensic exam and advocate first
- *It depends on:* hours since assault, type of exposure, assailant HIV status if known, pregnancy test, kidney function, patient wishes
- *AI today:* Early research
- *Guidance to check:* CDC: Nonoccupational HIV postexposure prophylaxis; CDC: Sexually transmitted infections treatment, sexual assault
- <sub>`emerge-134`, draft</sub>

</details>

<details>
<summary><b>Shift handover</b> (1)</summary>

**🔺 Accept the outgoing team's diagnosis or restart the assessment at shift change?**

- *When:* Hand over and follow up
- *Options:* Follow the stated plan / Re-examine and confirm / Reopen the diagnosis and tests
- *It depends on:* diagnostic certainty, pending results, vital sign trend, time since last exam, repeat visit, handover quality
- *AI today:* Early research
- *Guidance to check:* ACEP: Transitions of care; AHRQ: Handoffs and signouts
- <sub>`emerge-104`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Shock</b> (1)</summary>

**🔺 Is undifferentiated low blood pressure due to fluid loss, pump failure, obstruction or vessel dilation?**

- *When:* Diagnose
- *Options:* Treat as fluid or blood loss / Treat as cardiac / Relieve obstruction / Treat as sepsis or anaphylaxis
- *It depends on:* bedside ultrasound, skin temperature, neck veins, bleeding clues, ECG, lactate
- *AI today:* Early research
- *Guidance to check:* ACEP: Emergency ultrasound; AHA: Cardiogenic shock
- <sub>`emerge-014`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Shoulder dislocation</b> (1)</summary>

**🟡 Try to reduce a dislocated shoulder without sedation or prior X-ray?**

- *When:* Dose and deliver
- *Options:* Reduce without sedation / Joint injection or nerve block first / X-ray first / Sedated reduction
- *It depends on:* first or repeat dislocation, injury mechanism, age, nerve or pulse deficit, muscle spasm, patient preference
- *AI today:* Early research
- *Guidance to check:* ACR: Acute shoulder pain; ACEP: Procedural sedation and analgesia
- <sub>`emerge-105`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Sickle cell pain</b> (1)</summary>

**🟡 Repeat opioid doses quickly or search for chest syndrome, stroke or infection in a sickle cell crisis?**

- *When:* Dose and deliver
- *Options:* Rapid repeat opioid dosing / Add workup for chest syndrome / Hematology consult and transfusion / Admit
- *It depends on:* time since arrival, individual pain plan, oxygen level, fever, chest X-ray, hemoglobin against usual
- *AI today:* Early research
- *Guidance to check:* ASH: Sickle cell disease acute and chronic pain; NIH: Sickle cell disease management
- <sub>`emerge-135`, draft</sub>

</details>

<details>
<summary><b>Skin abscess</b> (1)</summary>

**🟡 Add antibiotics after draining a simple skin abscess?**

- *When:* Choose treatment
- *Options:* Drainage alone / Drainage plus oral antibiotic / Intravenous antibiotic and admission
- *It depends on:* abscess size, surrounding redness, fever, immune status, prior resistant staph, body site
- *AI today:* Validated tools
- *Guidance to check:* IDSA: Skin and soft tissue infections; CDC: MRSA skin infections
- <sub>`emerge-106`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Slow heart rate</b> (1)</summary>

**🔺 Start pacing now or trial medication when a slow heart rate causes low blood pressure?**

- *When:* Dose and deliver
- *Options:* Atropine and observe / Epinephrine or dopamine infusion / Transcutaneous pacing / Transvenous pacing
- *It depends on:* heart block type, mental state, response to atropine, potassium, rate-slowing drugs, ischemia on ECG
- *AI today:* Early research
- *Guidance to check:* ACC/AHA/HRS: Bradycardia and conduction delay; AHA: Adult bradycardia algorithm
- <sub>`emerge-107`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Smoke inhalation</b> (1)</summary>

**🔺 Intubate early after a facial burn or smoke exposure when breathing is still comfortable?**

- *When:* Choose treatment
- *Options:* Observe with repeat airway checks / Look with a flexible scope / Intubate now
- *It depends on:* hoarseness, stridor, burn size, soot or swelling in throat, enclosed space, transfer time
- *AI today:* Early research
- *Guidance to check:* ABA: Inhalation injury; ACS: Trauma airway management
- *Also faced in:* [General surgery and trauma](general-surgery-and-trauma.md), [Plastic surgery and burns](plastic-surgery-and-burns.md)
- <sub>`emerge-108`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Status epilepticus</b> (2)</summary>

**🟡 Is a patient who stays drowsy after shaking stops still having hidden seizures on rapid EEG?**

- *When:* Diagnose
- *Options:* Treat as ongoing seizures / Keep recording and get expert EEG review / Look for another cause of drowsiness
- *It depends on:* rapid EEG pattern and seizure burden, time since shaking stopped, sedatives given, eye or facial twitching, usual mental state, head CT
- *AI today:* Authorized product, such as Ceribell Clarity
- *Guidance to check:* AES: Convulsive status epilepticus; ACEP: Seizures
- <sub>`emerge-109`, challenged by a second AI</sub>

**🔺 Give a second-line drug or intubate when a seizure continues after a benzodiazepine?**

- *When:* Dose and deliver
- *Options:* Repeat benzodiazepine / Second-line antiseizure drug / Intubate with anesthetic infusion
- *It depends on:* benzodiazepine dose given, seizure duration, airway and oxygen level, glucose, pregnancy, known epilepsy drugs
- *AI today:* Validated tools
- *Guidance to check:* AES: Convulsive status epilepticus; ACEP: Seizures
- <sub>`emerge-015`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Stroke symptoms</b> (2)</summary>

**🔺 Activate the stroke team for mild, fluctuating or wake-up symptoms?**

- *When:* Triage
- *Options:* Activate stroke code / Urgent MRI without activation / Mimic workup
- *It depends on:* last known well time, disabling deficit, glucose, anticoagulant use, seizure at onset
- *AI today:* Validated tools
- *Guidance to check:* AHA/ASA: Early management of ischemic stroke; ACEP: Acute ischemic stroke
- <sub>`emerge-110`, challenged by a second AI</sub>

**🔺 Give clot-dissolving treatment when stroke symptoms are mild or the onset time is unclear?**

- *When:* Choose treatment
- *Options:* Thrombolysis now / Advanced imaging then decide / Antiplatelet treatment without thrombolysis / Clot removal referral
- *It depends on:* disabling deficit, last known well time, MRI or perfusion findings, anticoagulant use, blood pressure, recent surgery or bleeding
- *AI today:* Validated tools
- *Guidance to check:* AHA/ASA: Early management of ischemic stroke; ACEP: Acute ischemic stroke
- <sub>`emerge-136`, draft</sub>

</details>

<details>
<summary><b>Sudden vision loss</b> (1)</summary>

**🔺 Activate a stroke pathway for sudden painless loss of vision in one eye?**

- *When:* Triage
- *Options:* Activate stroke pathway / Same-day ophthalmology / Treat as giant cell arteritis
- *It depends on:* time of onset, retinal exam, jaw pain or scalp tenderness, age, vascular risk, anticoagulant use
- *AI today:* Early research
- *Guidance to check:* AHA: Central retinal artery occlusion; AAO: Retinal and ophthalmic artery occlusions
- *Also faced in:* [Ophthalmology](ophthalmology.md)
- <sub>`emerge-111`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Suicide risk</b> (1)</summary>

**🔺 Discharge with a safety plan or arrange psychiatric admission?**

- *When:* Judge risk and stage
- *Options:* Discharge with safety plan / Emergency psychiatric evaluation / Voluntary admission / Involuntary hold
- *It depends on:* current intent, plan, access to firearms, prior attempts, support, intoxication
- *AI today:* Validated tools
- *Guidance to check:* VA/DoD: Suicide risk assessment and management; ACEP: Adult psychiatric patient
- <sub>`emerge-016`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Swallowed object</b> (1)</summary>

**🔺 Remove a swallowed button battery or magnet that has already reached the stomach?**

- *When:* Choose treatment
- *Options:* Emergency endoscopy / Repeat X-ray and observe / Surgical consult
- *It depends on:* object type and number, age, battery size, time since swallowing, symptoms, position on repeat X-ray
- *AI today:* Early research
- *Guidance to check:* NASPGHAN: Foreign body ingestion in children; National Capital Poison Center: Button battery ingestion
- <sub>`emerge-112`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Syncope</b> (1)</summary>

**🟡 Discharge, observe or admit after a faint with no clear cause?**

- *When:* Judge risk and stage
- *Options:* Discharge / Observation with monitoring / Admit
- *It depends on:* ECG, heart disease, exertional onset, troponin, blood pressure, injury
- *AI today:* Validated tools
- *Guidance to check:* ACC/AHA/HRS: Syncope; ACEP: Syncope
- *Also faced in:* [Cardiology](cardiology.md)
- <sub>`emerge-113`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Tetanus-prone wound</b> (1)</summary>

**🟡 Add tetanus immune globulin to the vaccine for this wound?**

- *When:* Choose treatment
- *Options:* No treatment / Vaccine only / Vaccine and immune globulin
- *It depends on:* vaccine doses, last booster date, wound contamination, immune status, record reliability
- *AI today:* Validated tools
- *Guidance to check:* CDC: Tetanus wound management
- <sub>`emerge-114`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Thunderclap headache</b> (1)</summary>

**🟡 Do a lumbar puncture or CT angiogram after a normal early head CT?**

- *When:* Choose tests
- *Options:* Stop testing / Lumbar puncture / CT angiography
- *It depends on:* hours since onset, scanner quality, neck stiffness, anemia, family aneurysm history
- *AI today:* Validated tools
- *Guidance to check:* ACEP: Acute headache; AHA/ASA: Aneurysmal subarachnoid hemorrhage
- *Also faced in:* [Neurology and stroke](neurology-and-stroke.md)
- <sub>`emerge-115`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Transient ischemic attack</b> (1)</summary>

**🟡 Discharge with rapid clinic follow-up or admit after stroke symptoms that fully resolved?**

- *When:* Hand over and follow up
- *Options:* Discharge on antiplatelet treatment with rapid clinic / Observation unit pathway / Admit to stroke unit
- *It depends on:* risk score, brain and vessel imaging, atrial fibrillation, symptom type and duration, rapid clinic access, repeat events
- *AI today:* Validated tools
- *Guidance to check:* ACEP: Suspected transient ischemic attack; AHA/ASA: Secondary stroke prevention
- *Also faced in:* [Neurology and stroke](neurology-and-stroke.md)
- <sub>`emerge-137`, draft</sub>

</details>

<details>
<summary><b>Trauma in pregnancy</b> (1)</summary>

**🔺 Extend fetal monitoring or discharge after minor abdominal trauma in later pregnancy?**

- *When:* Monitor
- *Options:* Discharge after short monitoring / Prolonged monitoring / Admit to obstetrics
- *It depends on:* weeks pregnant, contractions, bleeding, uterine tenderness, fetal heart tracing, injury mechanism
- *AI today:* Early research
- *Guidance to check:* EAST: Pregnancy and trauma; SOGC: Trauma in pregnancy
- <sub>`emerge-116`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Triage acuity</b> (2)</summary>

**🟡 Upgrade the triage level when vital signs look normal but the story sounds high risk?**

- *When:* Triage
- *Options:* Keep assigned level / Upgrade to immediate bed / Senior clinician review at triage
- *It depends on:* age, presenting complaint, immune status, beta-blocker use, pain severity, nurse concern
- *AI today:* Validated tools
- *Guidance to check:* ENA: Emergency Severity Index; CAEP: Canadian Triage and Acuity Scale
- <sub>`emerge-117`, challenged by a second AI</sub>

**🟡 Send this patient to fast track rather than a monitored main department bed?**

- *When:* Triage
- *Options:* Fast track / Main department / Resuscitation room
- *It depends on:* expected tests, mobility, vital signs, age, comorbidities
- *AI today:* Validated tools
- *Guidance to check:* ENA: Emergency Severity Index; ACEP: Emergency department crowding
- <sub>`emerge-118`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Upper GI bleeding</b> (1)</summary>

**🟡 Discharge or admit after vomiting blood when the patient is now stable?**

- *When:* Judge risk and stage
- *Options:* Discharge with outpatient endoscopy / Observation / Admit for early endoscopy
- *It depends on:* bleeding score, hemoglobin, urea, liver disease, anticoagulant use, melena
- *AI today:* Validated tools
- *Guidance to check:* ACG: Upper gastrointestinal and ulcer bleeding
- *Also faced in:* [Gastroenterology and liver](gastroenterology-and-liver.md)
- <sub>`emerge-119`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Variceal bleeding</b> (1)</summary>

**🔺 Intubate before endoscopy when a patient with cirrhosis is vomiting blood?**

- *When:* Dose and deliver
- *Options:* Endoscopy without intubation / Resuscitate then intubate / Balloon tamponade as bridge
- *It depends on:* alertness, rate of bleeding, blood pressure, oxygen level, aspiration risk, endoscopy timing
- *AI today:* Early research
- *Guidance to check:* AASLD: Portal hypertension and varices; ACG: Upper gastrointestinal and ulcer bleeding
- <sub>`emerge-120`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Wide complex tachycardia</b> (1)</summary>

**🔺 Shock electrically or try an antiarrhythmic drug first when ventricular tachycardia is stable?**

- *When:* Choose treatment
- *Options:* Synchronized cardioversion / Intravenous antiarrhythmic / Correct electrolytes and call cardiology
- *It depends on:* blood pressure trend, heart function, QT interval, symptom duration, sedation risk, potassium
- *AI today:* Early research
- *Guidance to check:* ACC/AHA/HRS: Ventricular arrhythmias; AHA: Adult tachycardia algorithm
- <sub>`emerge-121`, challenged by a second AI</sub>

</details>

<details>
<summary><b>Wound care</b> (1)</summary>

**🟡 Close this wound now, delay closure or leave it open?**

- *When:* Choose treatment
- *Options:* Close now / Delayed closure / Leave open / Surgical exploration
- *It depends on:* time since injury, contamination, bite source, body site, diabetes, tendon or joint involvement
- *AI today:* Early research
- *Guidance to check:* IDSA: Skin and soft tissue infections
- <sub>`emerge-122`, challenged by a second AI</sub>

</details>

## Shared with other specialties

These decisions come up here too. Each is kept once, on the page of the specialty that usually makes it.

- Take a resuscitated cardiac arrest patient without ST elevation straight to angiography? ([Cardiology](cardiology.md))
- Activate massive transfusion now, or give red cells guided by tests? ([Critical care](critical-care.md))
- Give full-dose clot-dissolving drug in pulmonary embolism with low blood pressure? ([Critical care](critical-care.md))
- Intubate now, or continue high-flow oxygen or mask ventilation a little longer? ([Critical care](critical-care.md))
- Start an anesthetic infusion for seizures continuing after two drugs, or try a third drug first? ([Critical care](critical-care.md))
- Treat suspected brain swelling in a child with diabetic ketoacidosis before any imaging? ([Critical care](critical-care.md))
- Drain a suspected peritonsillar abscess, or treat with antibiotics and recheck? ([Ear, nose and throat](ear-nose-and-throat.md))
- Take a child with a choking episode but normal X-ray for bronchoscopy? ([Ear, nose and throat](ear-nose-and-throat.md))
- Tap the ascites on admission in a patient with cirrhosis, even without fever? ([Gastroenterology and liver](gastroenterology-and-liver.md))
- Transfer now to a transplant center for acute liver injury with confusion or raised INR? ([Gastroenterology and liver](gastroenterology-and-liver.md))
- Admit an older adult with several rib fractures to ICU, a ward or send home? ([General surgery and trauma](general-surgery-and-trauma.md))
- Send the patient home with an opioid or non-opioid pain relief only? ([General surgery and trauma](general-surgery-and-trauma.md))
- Give vitamin K for a very high INR without bleeding? ([Medication safety and care transitions](medication-safety-and-care-transitions.md))
- Start an antiseizure drug after one unprovoked seizure? ([Neurology and stroke](neurology-and-stroke.md))
- Deliver the baby at once during maternal cardiac arrest? ([Obstetrics and gynecology](obstetrics-and-gynecology.md))
- Give a clot-dissolving drug for frostbite with no blood flow after rewarming? ([Plastic surgery and burns](plastic-surgery-and-burns.md))
- Transfer this burn to a burn center now, or treat locally with remote burn advice? ([Plastic surgery and burns](plastic-surgery-and-burns.md))
- Swab for strep throat, treat, or do neither? ([Primary care and prevention](primary-care-and-prevention.md))
- Take a boy with sudden testicular pain straight to surgery without ultrasound? ([Urology](urology.md))
