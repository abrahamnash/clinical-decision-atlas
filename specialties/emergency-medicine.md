# Emergency medicine

[← Primary care and prevention](primary-care-and-prevention.md) · [All specialties](README.md) · [Pediatrics and newborn care →](pediatrics-and-newborn-care.md)

[Studies, code and data for this specialty](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/library/landscape/specialties/emergency-medicine.md)

**439 decisions across 174 clinical problems.** Open a problem to see its decisions, in order of care.

■ AI acts, a clinician checks samples: 1 · ● AI recommends, the clinician decides: 126 · ▲ AI informs, the clinician decides: 312

AI might help with 419 of these. The other 20 rest on human judgment.

> **Research only. No clinician has reviewed it. Never use it for patient care.** AI wrote it. Each decision says how far it has been checked.

<details>
<summary><b>Abdominal pain</b> (7)</summary>

**Do a bedside aortic ultrasound before treating an older adult's flank pain as a kidney stone?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Bedside aortic ultrasound first / CT angiography now / Stone CT without contrast
- *It depends on:* age and smoking, fainting or low blood pressure, first ever stone pain, known aneurysm, family history, pulsing mass
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACEP: Emergency ultrasound; ACR: Acute onset flank pain
- <sub>`emerge-138`, checked by an AI acting as a specialist</sub>

**Order abdominal CT in an older adult with vague pain and normal blood tests?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* CT with contrast now / CT angiography / Observe with repeat exam
- *It depends on:* age, exam findings, atrial fibrillation, prior surgery, kidney function, pain out of proportion
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: Acute nonlocalized abdominal pain; ACEP: Geriatric emergency department care
- <sub>`emerge-001`, checked by an AI acting as a specialist</sub>

**Repeat CT for familiar recurring belly pain when a scan within the past year was normal?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* No scan, treat and refer / Repeat CT with contrast / Pelvic or biliary ultrasound
- *It depends on:* change from usual pain, fever or weight loss, age, blood test change, number of past scans, new surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SAEM: Low-risk recurrent abdominal pain
- *Documents:* [Guidelines for Reasonable and Appropriate Care in the Emergency Department 2 (GRACE-2):…](https://doi.org/10.1111/acem.14495) (2022)
- <sub>`emerge-139`, checked by an AI acting as a specialist</sub>

**Start with ultrasound or CT for lower belly pain in a nonpregnant woman of childbearing age?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Pelvic ultrasound with Doppler / CT with contrast / Pelvic MRI
- *It depends on:* sudden onset, vomiting, side of pain, cervical tenderness or discharge, known cyst, fever
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: Acute pelvic pain in the reproductive age group
- *Documents:* [ACR Appropriateness Criteria® Acute Pelvic Pain in the Reproductive Age Group: 2023 Update](https://doi.org/10.1016/j.jacr.2024.02.014) (2024)
- <sub>`emerge-140`, checked by an AI acting as a specialist</sub>

**Which pain relief while the cause of severe belly pain is still unknown?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Intravenous opioid in small steps / Acetaminophen or anti-inflammatory by vein / Low-dose ketamine
- *It depends on:* blood pressure, kidney function, bleeding risk, age, breathing risk, regular opioid use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACEP: Acute pain in the emergency department
- <sub>`emerge-141`, checked by an AI acting as a specialist</sub>

**Discharge again a patient who returns within days with the same unexplained belly pain?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Discharge with next-day recheck / Repeat tests and CT / Surgical review and observation
- *It depends on:* exam change, age, fever, blood test trend, what was scanned before, weak immunity
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`emerge-142`, checked by an AI acting as a specialist</sub>

**Book a recheck tomorrow for unexplained belly pain, or return only if it worsens?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Booked recheck within a day / Return only for listed warning signs / Keep in observation for repeat exams
- *It depends on:* age, immune status, exam now, scan done or not, hours since pain began, access to a clinic
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACEP: abdominal pain and appendicitis
- <sub>`emerge-416`, draft</sub>

</details>

<details>
<summary><b>Acetaminophen overdose</b> (1)</summary>

**Start acetylcysteine before the drug level is back or when the time of ingestion is unknown?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start now / Wait for level and use treatment chart / Do not treat
- *It depends on:* time of ingestion, amount taken, single or repeated dosing, drug level, liver enzymes, extended-release product
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACMT: Acetaminophen poisoning management; America's Poison Centers: Acetaminophen poisoning
- *Documents:* [Management of Acetaminophen Poisoning in the US and Canada: A Consensus Statement](https://doi.org/10.1001/jamanetworkopen.2023.27739) (2023)
- *Also faced in:* [Toxicology and poisoning](toxicology-and-poisoning.md)
- <sub>`emerge-123`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Acute back pain</b> (1)</summary>

**Order emergency spine MRI for possible cord or nerve root compression or infection?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Emergency MRI / Urgent outpatient MRI / No imaging
- *It depends on:* bladder residual, saddle numbness, leg weakness, fever, injection drug use, cancer
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: Low back pain; ACP: Low back pain
- *Documents:* [ACR Appropriateness Criteria® Low Back Pain: 2021 Update](https://doi.org/10.1016/j.jacr.2021.08.002) (2021)
- <sub>`emerge-017`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Acute breathlessness</b> (1)</summary>

**Treat as heart failure, airway disease or pneumonia when the picture is mixed?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Diuretic and nitrate / Bronchodilator and steroid / Antibiotics / Combined treatment
- *It depends on:* lung ultrasound, natriuretic peptide, wheeze, fever, chest X-ray, past history
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACEP: Acute heart failure syndromes; ATS/IDSA: Community-acquired pneumonia
- *Documents:* [Critical Issues in the Evaluation and Management of Adult Patients Presenting to the Emergency…](https://guidelinecentral.com/guideline/1971959) (2022)
- <sub>`emerge-002`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Acute dizziness</b> (1)</summary>

**Is continuous vertigo from the inner ear or a brainstem stroke?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Treat as inner ear cause without imaging / Confirm with MRI and call stroke team / Activate stroke code at once if within the treatment window
- *It depends on:* eye movement exam by a trained clinician, new hearing loss, ability to sit or walk unaided, nystagmus, vascular risk, neurologic signs
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* SAEM: Acute dizziness and vertigo; AHA/ASA: Early management of ischemic stroke
- *Documents:* [Guidelines for reasonable and appropriate care in the emergency department 3 (GRACE-3): Acute…](https://doi.org/10.1111/acem.14728) (2023)
- *Also faced in:* [Ear, nose and throat](ear-nose-and-throat.md)
- <sub>`emerge-018`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Acute heart failure</b> (3)</summary>

**Give a vasopressor, inotrope or small fluid trial for heart failure with cold limbs and low pressure?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Vasopressor / Inotrope / Small fluid trial if lungs are clear / Urgent transfer to a shock center
- *It depends on:* lung congestion on ultrasound, heart function, right heart failure, lactate, heart attack on ECG, rhythm
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: Heart failure; ACC: Cardiogenic shock
- *Documents:* [2025 Concise Clinical Guidance: An ACC Expert Consensus Statement on the Evaluation and…](https://doi.org/10.1016/j.jacc.2025.02.018) (2025)
- <sub>`emerge-143`, checked by an AI acting as a specialist</sub>

**Which treatment first for sudden lung flooding with very high blood pressure?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Mask pressure support with high-dose nitrate / Diuretic first / Intubate
- *It depends on:* systolic pressure, oxygen level, alertness, heart attack on ECG, narrow aortic valve, recent erectile dysfunction drug
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACEP: Acute heart failure syndromes
- *Documents:* [Critical Issues in the Evaluation and Management of Adult Patients Presenting to the Emergency…](https://guidelinecentral.com/guideline/1971959) (2022)
- <sub>`emerge-144`, checked by an AI acting as a specialist</sub>

**Discharge from observation or admit after symptoms improve with diuretics?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Discharge with early clinic visit / Observation unit / Admit
- *It depends on:* oxygen need, blood pressure, kidney function, troponin, urine response, home support
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACEP: Acute heart failure syndromes; ACC/AHA: Heart failure
- *Documents:* [Critical Issues in the Evaluation and Management of Adult Patients Presenting to the Emergency…](https://guidelinecentral.com/guideline/1971959) (2022)
- <sub>`emerge-019`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Acute red eye</b> (1)</summary>

**Treat as conjunctivitis or send a painful red eye for same-day eye care?**

- *When:* Triage · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Treat as conjunctivitis / Treat raised eye pressure now / Same-day ophthalmology
- *It depends on:* vision, light sensitivity, eye pressure, contact lens use, pupil reaction, corneal staining
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO: Conjunctivitis; AAO: Primary angle-closure disease
- *Documents:* [Conjunctivitis Preferred Practice Pattern](https://doi.org/10.1016/j.ophtha.2023.12.037) (2024)
- <sub>`emerge-020`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Acute weakness</b> (6)</summary>

**Call the health department about possible botulism before any test is back?**

- *When:* Triage · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Call now and admit with breathing checks / Urgent neurology exam first, then call if it fits / Brain stem imaging and call in parallel
- *It depends on:* drooping eyelids and double vision, downward spread of weakness, wound or injected drug use, home-canned food, recent cosmetic toxin, other cases
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: Botulism
- *Documents:* [Clinical Guidelines for Diagnosis and Treatment of Botulism, 2021](https://doi.org/10.15585/mmwr.rr7002a1) (2021)
- <sub>`emerge-145`, checked by an AI acting as a specialist</sub>

**Which breathing checks, and how often, for spreading weakness when oxygen still looks normal?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Repeat vital capacity every few hours in ICU or step-down / Vital capacity once then ward checks / Breath count and blood gas when spirometry fails
- *It depends on:* swallowing or voice change, neck strength, speed of spread, carbon dioxide level, ability to seal lips, distance from ICU
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Peripheral Nerve Society: Guillain-Barre syndrome
- *Documents:* [European Academy of Neurology/Peripheral Nerve Society Guideline on diagnosis and treatment of…](https://doi.org/10.1111/ene.16073) (2023)
- <sub>`emerge-146`, checked by an AI acting as a specialist</sub>

**Is new spreading weakness coming from the cord, the nerves, the nerve-muscle junction or the muscles?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Emergency spine MRI / Breathing checks and nerve workup / Breathing checks and junction or toxin workup / Correct potassium on a monitor and recheck
- *It depends on:* reflexes, level of numbness, bladder function, eye or swallowing weakness, direction of spread, potassium level
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: Myelopathy; CDC: Botulism
- <sub>`emerge-147`, checked by an AI acting as a specialist</sub>

**Replace potassium fully when sudden weakness and low potassium may come from an overactive thyroid?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Small cautious replacement on a monitor / Add a nonselective beta-blocker / Full replacement as true potassium loss
- *It depends on:* potassium level, ECG, fast heart rate or tremor, past attacks, kidney function, urine potassium
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`emerge-148`, checked by an AI acting as a specialist</sub>

**Which antibiotic is safe for an infection in a patient with myasthenia gravis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Beta-lactam or other drug with little known risk / Riskier drug with close breathing checks / Call neurology before choosing
- *It depends on:* infection site, breathing and swallowing strength, allergy, kidney function, culture history, recent change in myasthenia drugs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: fluoroquinolone labels, myasthenia gravis warning; MGFA: Cautionary drugs in myasthenia gravis
- <sub>`emerge-149`, checked by an AI acting as a specialist</sub>

**Send home an older adult with vague general weakness when the first tests are normal?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home with early review / Observation with therapy and medicine review / Admit for further tests
- *It depends on:* walking test, change from usual function, vital signs, new medicines, ECG and troponin, who is at home
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACEP: Geriatric emergency department care
- <sub>`emerge-150`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Adrenal crisis</b> (1)</summary>

**Give stress-dose steroid before cortisol results when low blood pressure persists?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Hydrocortisone now, cortisol drawn only if no delay / Hydrocortisone together with treatment for other shock causes / Treat other causes first when no steroid or adrenal history
- *It depends on:* long-term steroid use, known adrenal or pituitary disease, sodium and potassium, glucose, vomiting, sepsis likelihood
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Endocrine Society: Primary adrenal insufficiency; Endocrine Society: Glucocorticoid-induced adrenal insufficiency
- *Documents:* [European Society of Endocrinology and Endocrine Society Joint Clinical Guideline: Diagnosis…](https://doi.org/10.1210/clinem/dgae250) (2024)
- *Also faced in:* [Endocrinology and diabetes](endocrinology-and-diabetes.md)
- <sub>`emerge-021`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Alcohol withdrawal</b> (4)</summary>

**Order a head CT after a seizure in a heavy drinker, or accept it as withdrawal?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Head CT now / Observe with benzodiazepine and no CT / Head CT plus EEG or lumbar puncture
- *It depends on:* hours since last drink, first seizure, focal signs, head injury, blood thinner or liver disease, return to usual state
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASAM: Alcohol withdrawal management; ACR: Seizures and epilepsy
- *Documents:* [The ASAM Clinical Practice Guideline on Alcohol Withdrawal Management](https://doi.org/10.1097/adm.0000000000000668) (2020)
- <sub>`emerge-151`, checked by an AI acting as a specialist</sub>

**Treat alcohol withdrawal at home, in observation, on a ward or in ICU?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home with a short benzodiazepine or gabapentin course / Observation with symptom-triggered treatment / Ward admission / ICU with phenobarbital added
- *It depends on:* withdrawal score, prior withdrawal seizures or delirium, vital signs, other sedatives, liver disease, home support
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ASAM: Alcohol withdrawal management; SAEM: Alcohol withdrawal in the emergency department
- *Documents:* [The ASAM Clinical Practice Guideline on Alcohol Withdrawal Management](https://doi.org/10.1097/adm.0000000000000668) (2020); [Guidelines for Reasonable and Appropriate Care in the Emergency Department (GRACE-4): Alcohol…](https://doi.org/10.1111/acem.14911) (2024)
- <sub>`emerge-124`, checked by an AI acting as a specialist</sub>

**Discharge an intoxicated patient by behavior, or wait for the alcohol level to fall?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Discharge when safe to walk and decide / Wait for a lower level / Stay until withdrawal risk is clear
- *It depends on:* walking and speech, head injury, other drugs, withdrawal signs, sober adult, driving plans
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`emerge-152`, checked by an AI acting as a specialist</sub>

**Prescribe a craving-reducing drug at an emergency discharge, or leave it to the clinic?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Naltrexone now / Acamprosate or gabapentin if naltrexone is unsuitable / Refer without starting
- *It depends on:* wish to cut down, opioid use, liver disease, kidney function, withdrawal treated, follow-up access
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SAEM: Alcohol use disorder in the emergency department
- *Documents:* [Guidelines for Reasonable and Appropriate Care in the Emergency Department (GRACE-4): Alcohol…](https://doi.org/10.1111/acem.14911) (2024)
- <sub>`emerge-153`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Altered mental state</b> (3)</summary>

**Do head CT or lumbar puncture in a confused older adult before blaming a urine infection?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Medical delirium workup only / Head CT / Head CT and lumbar puncture, antibiotics first if meningitis is likely
- *It depends on:* fall, anticoagulant use, fever, neck stiffness, focal signs, usual cognition
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACEP: Geriatric emergency department care; ACR: Altered mental status imaging
- *Documents:* [ACR Appropriateness Criteria® Altered Mental Status, Coma, Delirium, and Psychosis: 2024 Update](https://doi.org/10.1016/j.jacr.2024.08.018) (2024)
- <sub>`emerge-022`, checked by an AI acting as a specialist</sub>

**Is confusion in a patient on cancer immunotherapy a drug effect, infection or spread to the brain?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Hormone and calcium tests with steroid ready / Brain MRI and lumbar puncture / Treat as infection while tests run
- *It depends on:* drug and last dose, sodium and calcium, blood pressure, fever, headache or focal sign, cortisol and thyroid tests
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: Immune-related adverse events
- *Documents:* [Management of Immune-Related Adverse Events in Patients Treated With Immune Checkpoint…](https://doi.org/10.1200/jco.21.01440) (2021)
- <sub>`emerge-154`, checked by an AI acting as a specialist</sub>

**Send an older adult home with family when delirium has a clear, treatable cause?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home with next-day review / Observation unit / Admit, with delirium care
- *It depends on:* cause found, night-time safety, round-the-clock supervision, walking, swallowing tablets, usual cognition
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACEP: Geriatric emergency department care
- <sub>`emerge-155`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Ambulance arrival</b> (2)</summary>

**Ready the resuscitation room and full team on this ambulance call, or a usual bed?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Call the full team in advance / Ready the room with a small team / Assign a usual bed and recheck at the door
- *It depends on:* reported vital signs, crew concern, mechanism or complaint, minutes away, age, treatment under way
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NAEMSP: prehospital to hospital communication; ACS: trauma team activation
- <sub>`emerge-409`, draft</sub>

**Move this ambulance arrival to the waiting room, or hold for a bed?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Waiting room with set rechecks / Chair or hallway with a nurse / Direct to a room
- *It depends on:* vital signs, able to sit and walk, confusion, lines or oxygen, companion, crews waiting to leave
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NAEMSP: ambulance patient offload
- <sub>`emerge-435`, draft</sub>

</details>

<details>
<summary><b>Ambulance care</b> (9)</summary>

**Drive past the nearest hospital to a cath lab when the ambulance ECG shows a blocked artery?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Direct to cath lab hospital with early activation / Nearest hospital for thrombolysis / Meet air or critical care crew
- *It depends on:* ECG certainty, symptom time, extra travel time, shock or arrest, thrombolysis at nearest hospital, weather and crew
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: Acute coronary syndromes; AHA: Mission Lifeline
- *Documents:* [2025 ACC/AHA/ACEP/NAEMSP/SCAI Guideline for the Management of Patients With Acute Coronary…](https://doi.org/10.1161/cir.0000000000001309) (2025)
- <sub>`emerge-156`, checked by an AI acting as a specialist</sub>

**Send a helicopter or a ground ambulance for a critically ill or injured patient?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Ground ambulance / Helicopter / Ground crew meets the helicopter
- *It depends on:* road and flight time, time-critical treatment needed, care the ground crew can't give, weather, landing site, injury severity
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* NAEMSP/ACEP: Air medical services use
- *Documents:* [Appropriate Air Medical Services Utilization and Recommendations for Integration of Air…](https://doi.org/10.1080/10903127.2021.1967534) (2021)
- <sub>`emerge-157`, checked by an AI acting as a specialist</sub>

**Send a low-urgency emergency caller to a nurse line, clinic or home visit instead of an ambulance?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Ambulance / Nurse or doctor by phone / Community paramedic visit / Ride to clinic or urgent care
- *It depends on:* main complaint, age, breathing or chest symptoms, repeat calls, language or hearing barrier, someone with the patient
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* NAEMSP: Mobile integrated health care
- <sub>`emerge-158`, checked by an AI acting as a specialist</sub>

**Take a sexual assault survivor to the nearest hospital or to one with a forensic examiner?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Hospital with forensic examiner / Trauma center for serious injury / Nearest hospital with remote examiner
- *It depends on:* serious injury or strangulation, survivor's choice, extra travel time, age, hours since assault, examiner on duty
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NAEMSP: Ambulance care of sexual assault survivors
- *Documents:* [EMS Care of Survivors of Sexual Assault - A Position Statement and Resource Document of NAEMSP](https://doi.org/10.1080/10903127.2025.2579074) (2026)
- <sub>`emerge-159`, checked by an AI acting as a specialist</sub>

**Take a hospice patient in crisis to hospital, or treat symptoms at home?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Treat at home with hospice by phone / Transport to inpatient hospice / Hospital for comfort or a reversible problem
- *It depends on:* medical order on file, patient or family wish today, symptom cause, hospice nurse arrival time, comfort drugs at home, caregiver coping
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* NAEMSP/AAHPM: Ambulance care of hospice patients
- *Documents:* [EMS Care of Adult Hospice Patients- a Position Statement and Resource Document of NAEMSP and…](https://doi.org/10.1080/10903127.2023.2193978) (2023)
- <sub>`emerge-160`, checked by an AI acting as a specialist</sub>

**Stop resuscitation on scene for a medical cardiac arrest, or transport with compressions?**

- *When:* Dose and deliver · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Stop on scene after physician contact / Continue on scene / Transport early for heart-lung bypass or a reversible cause
- *It depends on:* witnessed collapse, shock given, pulse regained at any time, exhaled carbon dioxide, overdose or cold or pregnancy, heart-lung bypass within reach
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* NAEMSP: Termination of resuscitation; AHA: Ethics of resuscitation
- *Documents:* [Termination of resuscitation in nontraumatic cardiopulmonary arrest](https://doi.org/10.3109/10903127.2011.598621) (2011); [Part 3: Ethics: 2025 American Heart Association Guidelines for Cardiopulmonary Resuscitation…](https://doi.org/10.1161/cir.0000000000001371) (2025)
- <sub>`emerge-161`, checked by an AI acting as a specialist</sub>

**Use lights and siren on the way to hospital?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Normal driving / Lights and siren / Stop or meet another crew for treatment
- *It depends on:* treatment needed within minutes, airway or bleeding control, minutes saved, traffic and weather, crew working unbelted
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NAEMSP: Lights and siren vehicle operations
- *Documents:* [Joint Statement on Lights &amp; Siren Vehicle Operations on Emergency Medical Services Responses](https://doi.org/10.1080/10903127.2022.2044417) (2022)
- <sub>`emerge-162`, checked by an AI acting as a specialist</sub>

**Leave a patient at home who refuses ambulance transport?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Respect refusal with advice and callback / Physician speaks with patient by phone / Transport under emergency or mental health law
- *It depends on:* understanding of the risk, alcohol or drugs, head injury or low sugar, vital signs, suicide risk, adult staying with them
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ACEP: Informed refusal
- <sub>`emerge-163`, checked by an AI acting as a specialist</sub>

**Transport an older adult who only asked for help getting up after a fall?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Transport to emergency department / Stay home with next-day clinic or falls referral / Community paramedic visit
- *It depends on:* reason for fall, head strike or blood thinner, walking now, new confusion, repeat calls, help at home
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NAEMSP: Older adults after low-acuity falls
- *Documents:* [Prehospital Care of Older Adults Following Perceived Low-Acuity Falls and Related "Lift…](https://doi.org/10.1080/10903127.2026.2748380) (2026)
- <sub>`emerge-164`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Anaphylaxis</b> (2)</summary>

**Give epinephrine when only two mild body systems are involved or the trigger is uncertain?**

- *When:* Diagnose · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Epinephrine now / Monitored observation with epinephrine ready / Seek another diagnosis
- *It depends on:* skin signs, gut symptoms, blood pressure, exposure timing, previous reactions, asthma
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAAAI/ACAAI: Anaphylaxis practice parameter
- *Documents:* [Anaphylaxis: A 2023 practice parameter update](https://doi.org/10.1016/j.anai.2023.09.015) (2024)
- <sub>`emerge-003`, checked by an AI acting as a specialist</sub>

**Observe how long after anaphylaxis symptoms resolve before discharge?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Discharge after one hour / Observe six hours or more / Admit
- *It depends on:* epinephrine doses, initial severity, asthma, distance from care, autoinjector access
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: Anaphylaxis practice parameter
- *Documents:* [Anaphylaxis: A 2023 practice parameter update](https://doi.org/10.1016/j.anai.2023.09.015) (2024)
- *Also faced in:* [Allergy and immunology](allergy-and-immunology.md)
- <sub>`emerge-023`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Animal bite</b> (4)</summary>

**Give preventive antibiotics for a cat bite or a hand bite that is not infected?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Short oral antibiotic / Wound washing and recheck without antibiotics / Hand surgeon when joint or tendon may be entered
- *It depends on:* animal, depth, hand or joint site, immune status or liver disease, crush injury, hours since bite
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: Skin and soft tissue infections
- *Documents:* [Practice Guidelines for the Diagnosis and Management of Skin and Soft Tissue Infections](https://academic.oup.com/cid/article/59/2/e10/2895845) (2014)
- <sub>`emerge-165`, checked by an AI acting as a specialist</sub>

**Offer HIV or hepatitis B prevention after a human bite that broke the skin?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Neither, with wound care and advice / Hepatitis B vaccine with or without immune globulin / HIV prevention drugs plus baseline tests / Both HIV and hepatitis B protection
- *It depends on:* blood in the biter's mouth, biter's infection status, within 72 hours or not, hepatitis B vaccine response, wound depth
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: Nonoccupational HIV postexposure prophylaxis; CDC: Hepatitis B postexposure prophylaxis
- *Documents:* [Antiretroviral Postexposure Prophylaxis After Sexual, Injection Drug Use, or Other…](https://doi.org/10.15585/mmwr.rr7401a1) (2025)
- <sub>`emerge-166`, checked by an AI acting as a specialist</sub>

**Start rabies prevention now or wait for animal observation or testing?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start vaccine and immune globulin now / Vaccine alone if previously vaccinated / Wait for animal observation or test / No treatment
- *It depends on:* animal species, animal availability, bite or bat exposure, local rabies pattern, prior vaccination
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: Rabies postexposure prophylaxis
- *Documents:* [Health Alert Network CDCHAN-00533: increase in rabies exposures and post-exposure prophylaxis…](https://www.cdc.gov/han/php/notices/han00533.html) (2026); [Rabies Post-exposure Prophylaxis Guidance](https://www.cdc.gov/rabies/hcp/clinical-care/post-exposure-prophylaxis.html) (2026)
- *Also faced in:* [Infectious disease](infectious-disease.md), [Primary care and prevention](primary-care-and-prevention.md), [Public health, travel and occupational medicine](public-health-travel-and-occupational-medicine.md)
- <sub>`emerge-024`, checked by an AI acting as a specialist</sub>

**Treat a small dog bite at once in a person without a working spleen?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Preventive oral antibiotic now / Blood cultures and intravenous antibiotics for any fever / Wound care with next-day review
- *It depends on:* spleen status, fever or chills, blood pressure, hours since bite, vaccine history, penicillin allergy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: Skin and soft tissue infections; CDC: Capnocytophaga
- *Documents:* [Practice Guidelines for the Diagnosis and Management of Skin and Soft Tissue Infections](https://academic.oup.com/cid/article/59/2/e10/2895845) (2014)
- <sub>`emerge-167`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Ankle injury</b> (1)</summary>

**Order an X-ray for this twisted ankle?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* No X-ray / Ankle X-ray / Foot X-ray
- *It depends on:* bone tenderness site, weight bearing, age, altered sensation, time since injury
- *AI:* ■ acts. Today: validated tools
- *Guidance to check:* ACR: Acute trauma to the ankle; Ottawa Hospital Research Institute: Ottawa ankle rules
- <sub>`emerge-025`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Aortic dissection</b> (2)</summary>

**Order CT angiography of the aorta in chest or back pain with a normal chest X-ray?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* CT angiography now / D-dimer first when clinical risk is low / Esophageal heart ultrasound or MRI / Pursue other diagnosis
- *It depends on:* pain onset and character, pulse or pressure difference, neurologic deficit, connective tissue disease, D-dimer, known aneurysm
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACEP: Thoracic aortic dissection; ACC/AHA: Aortic disease
- *Documents:* [Clinical policy: critical issues in the evaluation and management of adult patients with…](https://doi.org/10.1016/j.annemergmed.2014.11.002) (2015); [2022 ACC/AHA Guideline for the Diagnosis and Management of Aortic Disease: A Report of the…](https://doi.org/10.1161/cir.0000000000001106) (2022)
- *Also faced in:* [Cardiology](cardiology.md)
- <sub>`emerge-026`, checked by an AI acting as a specialist</sub>

**Start heart rate control before a vasodilator, or give fluid or blood first?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Beta-blocker first / Calcium channel blocker for rate / Resuscitate and call surgery
- *It depends on:* blood pressure, heart rate, tamponade signs, dissection type, asthma, limb or organ ischemia
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: Aortic disease; ACEP: Thoracic aortic dissection
- *Documents:* [2022 ACC/AHA Guideline for the Diagnosis and Management of Aortic Disease: A Report of the…](https://doi.org/10.1161/cir.0000000000001106) (2022)
- <sub>`emerge-027`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Appendicitis</b> (2)</summary>

**Use ultrasound, CT, MRI or observation for a child with possible appendicitis?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Ultrasound first / MRI or CT / Observe and re-examine / Surgical consult without imaging
- *It depends on:* risk score, symptom duration, ultrasound availability, body size, white cell count
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACEP: Suspected appendicitis; ACR: Suspected appendicitis in children
- *Documents:* [Clinical Policy: Critical Issues in the Evaluation and Management of Emergency Department…](https://doi.org/10.1016/j.annemergmed.2023.01.015) (2023)
- <sub>`emerge-028`, checked by an AI acting as a specialist</sub>

**Act on or observe when ultrasound does not show the appendix?**

- *When:* Diagnose · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Discharge with next-day recheck / CT or MRI / Surgical observation
- *It depends on:* risk score, white cell count, exam change, secondary ultrasound signs, pain duration
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACEP: Suspected appendicitis; ACR: Suspected appendicitis in children
- *Documents:* [Clinical Policy: Critical Issues in the Evaluation and Management of Emergency Department…](https://doi.org/10.1016/j.annemergmed.2023.01.015) (2023)
- <sub>`emerge-029`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Asthma attack</b> (6)</summary>

**Add fetal monitoring or early admission for an asthma attack in pregnancy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Standard treatment and usual discharge rules / Longer observation with fetal monitoring / Admit to high-care bed with obstetrics
- *It depends on:* weeks of pregnancy, oxygen level, carbon dioxide level, response to first hour, fetal movement, past severe attacks
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NIH: Asthma management
- <sub>`emerge-168`, checked by an AI acting as a specialist</sub>

**Add intravenous magnesium when a severe asthma attack persists after initial inhaled treatment and steroids?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue inhaled treatment / Add magnesium / Escalate to ICU support
- *It depends on:* lung function or severity score, oxygen level, blood pressure, age, treatment response, prior intubation
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* NIH: Asthma management; CPS: Acute asthma in children
- *Documents:* [AARC and PALISI Clinical Practice Guideline: Pediatric Critical Asthma](https://doi.org/10.1089/respcare.12897) (2025)
- <sub>`emerge-030`, checked by an AI acting as a specialist</sub>

**Which rescue drug when a near-silent chest cannot draw in inhaled treatment?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Epinephrine into muscle / Magnesium by vein / Ketamine
- *It depends on:* air entry, alertness, blood pressure, magnesium already given, heart disease, possible anaphylaxis
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NIH: Asthma management
- <sub>`emerge-169`, checked by an AI acting as a specialist</sub>

**Intubate or keep trying other support when a patient with severe asthma is tiring?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Maximize drugs and observe closely / Noninvasive ventilation / Intubate with expert team
- *It depends on:* mental state, carbon dioxide trend, breath sounds, exhaustion, oxygen level, noninvasive ventilation tolerance
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NIH: Asthma management; ATS: Noninvasive ventilation for acute respiratory failure
- *Also faced in:* [Pulmonology and sleep](pulmonology-and-sleep.md)
- <sub>`emerge-031`, checked by an AI acting as a specialist</sub>

**Discharge a child whose wheeze improved, or observe longer for relapse?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Discharge with steroid and action plan / Observe longer / Admit
- *It depends on:* time since last bronchodilator, oxygen level, severity score, prior ICU stay, home medicines, caregiver confidence
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* NIH: Asthma management; CPS: Acute asthma in children
- <sub>`emerge-004`, checked by an AI acting as a specialist</sub>

**Which inhaler plan to start at discharge alongside steroid tablets after an adult asthma attack?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Restart or start daily inhaled steroid / Steroid-formoterol for control and relief / Steroid-albuterol reliever
- *It depends on:* current controller, reliever overuse, past ICU stay, cost and coverage, inhaler skill, follow-up access
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NIH: Asthma management; ATS: As-needed inhaled corticosteroids in asthma
- *Documents:* [2020 Focused Updates to the Asthma Management Guidelines: A Report from the National Asthma…](https://doi.org/10.1016/j.jaci.2020.10.003) (2020); [As-needed inhaled corticosteroids in asthma: an official American Thoracic Society Clinical…](https://doi.org/10.1093/ajrccm/aamag577) (2027)
- <sub>`emerge-170`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Atrial fibrillation</b> (5)</summary>

**Is rapid atrial fibrillation causing the low blood pressure or responding to another illness?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Treat underlying illness first / Control rate cautiously / Emergency cardioversion
- *It depends on:* heart rate, fever or sepsis signs, bleeding, chronic or new rhythm, bedside heart ultrasound, volume status
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA/ACCP/HRS: Atrial fibrillation
- *Documents:* [2023 ACC/AHA/ACCP/HRS Guideline for the Diagnosis and Management of Atrial Fibrillation: A…](https://doi.org/10.1161/cir.0000000000001193) (2024)
- <sub>`emerge-032`, checked by an AI acting as a specialist</sub>

**Send home or admit a patient with atrial fibrillation once the heart rate is controlled?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home with early heart clinic / Observation unit / Admit to a monitored bed
- *It depends on:* heart rate after two hours, blood pressure, heart failure, oxygen level, acute illness behind it, clinic access within days
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACC/AHA/ACCP/HRS: Atrial fibrillation; CAEP: Acute atrial fibrillation and flutter best practices
- *Documents:* [Implementation of an Atrial Fibrillation Decision Aid Care Pathway in the Emergency Department…](https://doi.org/10.1161/CIRCOUTCOMES.122.009808) (2023)
- <sub>`emerge-380`, draft</sub>

**Cardiovert atrial fibrillation that clearly began within two days, or control the rate and recheck?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Electrical or drug cardioversion now / Rate control with early recheck / Image for clot before cardioversion
- *It depends on:* hours since onset, stroke risk score, current anticoagulation, heart function, earlier episodes that stopped by themselves, follow-up access
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACC/AHA/ACCP/HRS: Atrial fibrillation; CAEP: Acute atrial fibrillation and flutter best practices
- *Documents:* [2023 ACC/AHA/ACCP/HRS Guideline for the Diagnosis and Management of Atrial Fibrillation: A…](https://doi.org/10.1161/cir.0000000000001193) (2024)
- <sub>`emerge-033`, checked by an AI acting as a specialist</sub>

**Which drug slows rapid atrial fibrillation when the heart is failing?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Amiodarone / Digoxin / Low-dose beta-blocker once stable / Electrical cardioversion
- *It depends on:* ejection fraction, blood pressure, lung congestion, anticoagulation, thyroid disease, beta-blocker already taken
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA/ACCP/HRS: Atrial fibrillation
- *Documents:* [2023 ACC/AHA/ACCP/HRS Guideline for the Diagnosis and Management of Atrial Fibrillation: A…](https://doi.org/10.1161/cir.0000000000001193) (2024)
- <sub>`emerge-171`, checked by an AI acting as a specialist</sub>

**Start an oral anticoagulant before discharge or leave it to the follow-up clinic?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start before discharge / Defer to early clinic / Withhold because of bleeding risk
- *It depends on:* stroke risk score, bleeding risk, kidney function, cardioversion done, follow-up access, drug cost
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACC/AHA/ACCP/HRS: Atrial fibrillation; CAEP: Acute atrial fibrillation and flutter best practices
- *Documents:* [2023 ACC/AHA/ACCP/HRS Guideline for the Diagnosis and Management of Atrial Fibrillation: A…](https://doi.org/10.1161/cir.0000000000001193) (2024)
- <sub>`emerge-034`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Bacterial meningitis</b> (1)</summary>

**Give antibiotics before lumbar puncture in suspected bacterial meningitis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Antibiotics with steroid now, then puncture / Puncture first / Treat without puncture
- *It depends on:* expected delay, need for CT, shock, rash, immune status, bleeding risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: Bacterial meningitis
- *Documents:* [Practice guidelines for the management of bacterial meningitis](https://doi.org/10.1086/425368) (2004)
- <sub>`emerge-035`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Bleeding limb injury</b> (2)</summary>

**Use a tourniquet, wound packing or direct pressure for this bleeding limb?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Direct pressure / Packing with pressure / Tourniquet above the wound
- *It depends on:* spurting blood, wound site, amputation, response to pressure, shock, rescuer training
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACS: Stop the Bleed hemorrhage control
- <sub>`emerge-172`, checked by an AI acting as a specialist</sub>

**Convert a tourniquet to a pressure dressing, or leave it on until surgery?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Loosen under direct watch with packing ready / Leave on until the operating room / Move it closer to the wound
- *It depends on:* hours in place, shock, amputation, wound can be watched, time to surgery, reason it was placed
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* DoD: Joint Trauma System limb bleeding
- *Documents:* [Standardizing Tourniquet Reassessment and Conversion Across TCCC Tiers: TCCC Guidelines…](https://doi.org/10.55460/j.spec.oper.med.2026.m4v1-o3y7) (2026)
- *Also faced in:* [General surgery and trauma](general-surgery-and-trauma.md)
- <sub>`emerge-173`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Bleeding on blood thinners</b> (1)</summary>

**Reverse a direct oral anticoagulant or stop it and support when bleeding is serious?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stop drug and support / Clotting factor concentrate / Idarucizumab if the drug is dabigatran
- *It depends on:* which anticoagulant, bleeding site, blood pressure, last dose time, kidney function, clot risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC: Bleeding on oral anticoagulants; FDA: andexanet safety communication
- *Documents:* [2020 ACC Expert Consensus Decision Pathway on Management of Bleeding in Patients on Oral…](https://doi.org/10.1016/j.jacc.2020.04.053) (2020); [Update on the Safety of Andexxa](https://www.fda.gov/vaccines-blood-biologics/safety-availability-biologics/update-safety-andexxa) (2025)
- *Also faced in:* [Hematology and transfusion](hematology-and-transfusion.md)
- <sub>`emerge-005`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Blood cultures</b> (1)</summary>

**Draw blood cultures before the first antibiotic, or give the drug without waiting?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Draw cultures then give at once / Give now and draw as soon as possible / Skip cultures for a simple infection
- *It depends on:* shock or not, minutes lost to access, likely source, antibiotic already given, suspected heart valve infection
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCCM: sepsis management
- *Documents:* [Surviving Sepsis Campaign International Guidelines for the Management of Sepsis and Septic…](https://doi.org/10.1097/pcc.0000000000003927) (2026)
- <sub>`emerge-419`, draft</sub>

</details>

<details>
<summary><b>Blunt abdominal trauma</b> (2)</summary>

**Order abdominal CT in a child after blunt trauma with a mild belly exam?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* No CT and discharge / Observe with repeat exam and blood tests / Abdominal CT
- *It depends on:* belly wall bruising, mental state, tenderness, vomiting, liver tests, injury mechanism
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* PECARN: Pediatric abdominal trauma rule
- *Also faced in:* [General surgery and trauma](general-surgery-and-trauma.md)
- <sub>`emerge-036`, checked by an AI acting as a specialist</sub>

**Go to surgery or CT when bedside ultrasound shows free fluid after blunt trauma?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Operating room now / CT with contrast / Repeat ultrasound with resuscitation
- *It depends on:* blood pressure, response to blood, fluid amount, pelvic fracture, pregnancy, scan quality
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACS: Trauma initial assessment; EAST: Blunt abdominal trauma evaluation
- <sub>`emerge-037`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Boarding patients</b> (6)</summary>

**Is admission likely enough at triage to ask for a ward bed now?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Request a bed now / Alert the bed manager only / Wait for first results
- *It depends on:* age, arrival by ambulance, triage level, early warning score, recent admission, main complaint
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACEP: boarding of admitted patients
- *Documents:* [Validation of the Glasgow Admission Prediction Score in a Japanese Emergency Setting](https://doi.org/10.1002/ams2.70097) (2025)
- <sub>`emerge-437`, draft</sub>

**Order a boarding patient's usual medicines now, or leave them for the ward team?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Order time-critical drugs now / Order the full checked list / Ask the admitting team to write orders within the hour
- *It depends on:* time-critical drugs on the list, hours until a ward bed, blood pressure, kidney function, swallowing, list reliability
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ISMP: timely administration of scheduled medications; ACEP: boarding of admitted patients
- <sub>`emerge-410`, draft</sub>

**Who orders the second antibiotic dose when an infected patient is still waiting for a bed?**

- *When:* Dose and deliver · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Emergency doctor orders it now / Admitting team orders it now / Pharmacist schedules it under protocol
- *It depends on:* first dose time, drug half-life, kidney function, admitting orders in place, who is responsible, expected wait
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SCCM: sepsis antibiotic timing; ASHP: emergency medicine pharmacist services
- <sub>`emerge-411`, draft</sub>

**Upgrade the planned ward bed when a patient waiting in the emergency department changes?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Keep ward bed / Request step-down or ICU / Emergency reassessment before moving
- *It depends on:* vital sign trend, warning score, oxygen need, wait time, nurse concern, treatment response
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACEP: Boarding of admitted patients; SCCM: ICU admission, discharge and triage
- <sub>`emerge-006`, checked by an AI acting as a specialist</sub>

**Which boarding patient should the emergency doctor recheck first?**

- *When:* Monitor · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Patient with worsening signs / Patient longest without review / Patient on a high-risk infusion
- *It depends on:* early warning score trend, hours since last review, diagnosis, infusions running, nurse concern, overdue results
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACEP: boarding of admitted patients
- <sub>`emerge-400`, draft</sub>

**Which patient waiting on a stretcher should get a real hospital bed first?**

- *When:* Monitor · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Highest skin risk first / Longest on a stretcher first / Add a pressure-relief surface until a bed comes
- *It depends on:* skin risk score, hours on the stretcher, age, mobility, existing sore, expected wait for a ward
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ENA: crowding, boarding and patient flow; NPIAP: pressure injury prevention
- <sub>`emerge-406`, draft</sub>

</details>

<details>
<summary><b>Brain hemorrhage</b> (1)</summary>

**Start blood pressure lowering, reversal and a neurosurgery call together for bleeding in the brain?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* All together now / Blood pressure lowering and neurosurgery call when no blood thinner is active / Treat, then transfer to a neurosurgical center / Comfort-focused care after family discussion
- *It depends on:* blood pressure, blood thinner type and last dose, alertness, bleed size and site, blood in ventricles, known care wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: Spontaneous intracerebral hemorrhage
- *Documents:* [2026 Guideline for the Management of Spontaneous Intracerebral Hemorrhage: A Guideline From…](https://doi.org/10.1161/str.0000000000000541) (2026)
- <sub>`emerge-125`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Bronchiolitis</b> (1)</summary>

**Admit or send home an infant with bronchiolitis who is feeding less than usual?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home with return advice / Short observation / Admit
- *It depends on:* age, prematurity, oxygen level, feeding and wet diapers, day of illness, pauses in breathing
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: Bronchiolitis; CPS: Bronchiolitis
- *Documents:* [Clinical practice guideline: the diagnosis, management, and prevention of bronchiolitis](https://doi.org/10.1542/peds.2014-2742) (2014); [Bronchiolitis: Recommendations for diagnosis, monitoring and management of children one to 24…](https://cps.ca/en/documents/position/bronchiolitis) (2021)
- *Also faced in:* [Pediatrics and newborn care](pediatrics-and-newborn-care.md)
- <sub>`emerge-038`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Cardiac arrest</b> (9)</summary>

**Start resuscitation on arrival when a do-not-resuscitate order is reported but not seen?**

- *When:* Triage · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Start while the order is checked / Withhold resuscitation / Stop early once wishes are confirmed
- *It depends on:* order found or not, who reports it, relationship to the patient, signs of irreversible death, time since collapse, advanced illness
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AHA: Ethics of resuscitation
- *Documents:* [Highlights of the 2025 American Heart Association Guidelines for CPR and ECC](https://cpr.heart.org/-/media/CPR-Files/2025-documents-for-cpr-heart-edits-posting/Resuscitation-Science/252500_Hghlghts_2025ECCGuidelines.pdf?sc_lang=en) (2025); [Part 3: Ethics: 2025 American Heart Association Guidelines for Cardiopulmonary Resuscitation…](https://doi.org/10.1161/cir.0000000000001371) (2025)
- <sub>`emerge-174`, checked by an AI acting as a specialist</sub>

**Change pad position, add a second defibrillator or give a drug when shocks keep failing?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue standard shocks with an antiarrhythmic drug / Move pads to front and back / Double sequential shocks / Short-acting beta-blocker
- *It depends on:* pad position, number of shocks, epinephrine doses given, second defibrillator at hand, suspected blocked artery, heart-lung bypass access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: Adult advanced life support
- *Documents:* [Highlights of the 2025 American Heart Association Guidelines for CPR and ECC](https://cpr.heart.org/-/media/CPR-Files/2025-documents-for-cpr-heart-edits-posting/Resuscitation-Science/252500_Hghlghts_2025ECCGuidelines.pdf?sc_lang=en) (2025); [Part 9: Adult Advanced Life Support: 2025 American Heart Association Guidelines for…](https://doi.org/10.1161/cir.0000000000001376) (2025)
- <sub>`emerge-175`, checked by an AI acting as a specialist</sub>

**Disconnect the ventilator or decompress the chest when a patient with asthma arrests?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Disconnect and let trapped air out / Decompress both sides of the chest / Replace or reposition the tube
- *It depends on:* breath stacking, airway pressure, breath sounds, lung sliding on ultrasound, tube position, chest rise
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: Special circumstances of resuscitation
- *Documents:* [Part 10: Adult and Pediatric Special Circumstances of Resuscitation: 2025 American Heart…](https://doi.org/10.1161/cir.0000000000001380) (2025)
- <sub>`emerge-176`, checked by an AI acting as a specialist</sub>

**Give a clot-dissolving drug during cardiac arrest when a lung clot is suspected?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Clot-dissolving drug with continued compressions / Heart-lung bypass or clot removal / Standard resuscitation only
- *It depends on:* proven or suspected clot, right heart size on ultrasound, leg swelling, first rhythm, recent surgery or bleeding, bypass access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: Special circumstances of resuscitation; AHA/ACC: Acute pulmonary embolism
- *Documents:* [Part 10: Adult and Pediatric Special Circumstances of Resuscitation: 2025 American Heart…](https://doi.org/10.1161/cir.0000000000001380) (2025); [2026 AHA/ACC/ACCP/ACEP/CHEST/SCAI/SHM/SIR/SVM/SVN Guideline for the Evaluation and Management…](https://doi.org/10.1161/cir.0000000000001415) (2026)
- <sub>`emerge-177`, checked by an AI acting as a specialist</sub>

**Give calcium during cardiac arrest when high potassium is suspected but not confirmed?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Calcium plus potassium-lowering drugs now / Standard resuscitation until the result / Dialysis or bypass during resuscitation
- *It depends on:* dialysis or kidney failure, last ECG, bedside potassium result, potassium-raising drugs, muscle breakdown, time to result
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: Special circumstances of resuscitation
- *Documents:* [Highlights of the 2025 American Heart Association Guidelines for CPR and ECC](https://cpr.heart.org/-/media/CPR-Files/2025-documents-for-cpr-heart-edits-posting/Resuscitation-Science/252500_Hghlghts_2025ECCGuidelines.pdf?sc_lang=en) (2025); [Part 10: Adult and Pediatric Special Circumstances of Resuscitation: 2025 American Heart…](https://doi.org/10.1161/cir.0000000000001380) (2025)
- <sub>`emerge-178`, checked by an AI acting as a specialist</sub>

**Invite family into the room during resuscitation?**

- *When:* Dose and deliver · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Invite with a support person / Regular updates outside the room / Bring in briefly before stopping
- *It depends on:* family wish, trained staff to support them, room safety, age of the patient, family distress, cultural needs
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AHA: Ethics of resuscitation
- *Documents:* [Highlights of the 2025 American Heart Association Guidelines for CPR and ECC](https://cpr.heart.org/-/media/CPR-Files/2025-documents-for-cpr-heart-edits-posting/Resuscitation-Science/252500_Hghlghts_2025ECCGuidelines.pdf?sc_lang=en) (2025); [Part 3: Ethics: 2025 American Heart Association Guidelines for Cardiopulmonary Resuscitation…](https://doi.org/10.1161/cir.0000000000001371) (2025)
- <sub>`emerge-179`, checked by an AI acting as a specialist</sub>

**Stop resuscitation or continue in the emergency department?**

- *When:* Dose and deliver · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Continue / Refer for extracorporeal support / Stop resuscitation
- *It depends on:* witnessed collapse, first rhythm, time without flow, exhaled carbon dioxide, reversible cause, known wishes
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AHA: Cardiopulmonary resuscitation and emergency cardiovascular care
- *Documents:* [Highlights of the 2025 American Heart Association Guidelines for CPR and ECC](https://cpr.heart.org/-/media/CPR-Files/2025-documents-for-cpr-heart-edits-posting/Resuscitation-Science/252500_Hghlghts_2025ECCGuidelines.pdf?sc_lang=en) (2025); [Part 9: Adult Advanced Life Support: 2025 American Heart Association Guidelines for…](https://doi.org/10.1161/cir.0000000000001376) (2025)
- <sub>`emerge-040`, checked by an AI acting as a specialist</sub>

**Continue, refer for heart-lung bypass or stop after a long resuscitation in a child?**

- *When:* Monitor · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Continue / Heart-lung bypass / Stop with family present
- *It depends on:* witnessed collapse, first rhythm, duration, cold or poisoning, exhaled carbon dioxide trend, bypass access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/AAP: Pediatric advanced life support
- *Documents:* [Part 8: Pediatric Advanced Life Support: 2025 American Heart Association and American Academy…](https://doi.org/10.1161/cir.0000000000001368) (2025)
- <sub>`emerge-180`, checked by an AI acting as a specialist</sub>

**Stop resuscitation when bedside ultrasound shows no heart movement?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue and rescan at next rhythm check / Stop resuscitation / Treat a reversible cause seen on the scan
- *It depends on:* heart rhythm, exhaled carbon dioxide, time since collapse, reversible cause, image quality, length of pause for the scan
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: Adult advanced life support; ACEP: Emergency ultrasound
- *Documents:* [Part 9: Adult Advanced Life Support: 2025 American Heart Association Guidelines for…](https://doi.org/10.1161/cir.0000000000001376) (2025)
- <sub>`emerge-181`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Cardiac tamponade</b> (4)</summary>

**Is fluid around the heart on bedside ultrasound the cause of this patient's low blood pressure?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Treat as tamponade and prepare drainage / Urgent formal echocardiogram / Treat another cause of shock
- *It depends on:* right heart collapse, inferior vena cava size, pulse change with breathing, heart rate, speed of fluid build-up, other causes of shock
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACEP: Emergency ultrasound
- <sub>`emerge-182`, checked by an AI acting as a specialist</sub>

**Drain a tamponade in the department now, or support with fluid and transfer?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Ultrasound-guided drainage now / Small fluid bolus and urgent transfer / Surgical drainage
- *It depends on:* blood pressure trend, risk of arrest, operator skill, transfer time, blood thinners or clotting problem, likely cause
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`emerge-183`, checked by an AI acting as a specialist</sub>

**Use a needle or go straight to surgery for tamponade from chest injury or aortic dissection?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Straight to operating room / Open the chest in the department / Drain a small volume as a bridge to surgery
- *It depends on:* cause, blood pressure, signs of life, clot seen on ultrasound, time to operating room, surgeon on site
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: Aortic disease; ACS: Advanced Trauma Life Support
- *Documents:* [2022 ACC/AHA Guideline for the Diagnosis and Management of Aortic Disease: A Report of the…](https://doi.org/10.1161/cir.0000000000001106) (2022)
- <sub>`emerge-184`, checked by an AI acting as a specialist</sub>

**Delay intubation until the fluid is drained in a breathless patient with tamponade?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Drain awake first / Oxygen and spontaneous breathing while preparing / Intubate with vasopressor running and drainage ready
- *It depends on:* blood pressure, oxygen level, mental state, how soon drainage can start, airway threat, cooperation
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`emerge-185`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Cellulitis</b> (1)</summary>

**Treat cellulitis at home with tablets or admit for intravenous antibiotics?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Oral treatment at home / Long-acting or outpatient intravenous treatment / Admit
- *It depends on:* fever and heart rate, spread rate, diabetes, immune status, failed oral treatment, home support
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: Skin and soft tissue infections
- *Documents:* [Practice Guidelines for the Diagnosis and Management of Skin and Soft Tissue Infections](https://academic.oup.com/cid/article/59/2/e10/2895845) (2014)
- <sub>`emerge-041`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Chest pain</b> (11)</summary>

**Add right-sided or back leads when the first chest pain ECG is unclear?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Back leads / Right-sided leads / Both sets / Repeat standard ECG only
- *It depends on:* inferior lead changes, ST depression in front leads, low blood pressure, ongoing pain, old ECG, time since onset
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: Chest pain evaluation; ACC/AHA: Acute coronary syndromes
- *Documents:* [2021 AHA/ACC/ASE/CHEST/SAEM/SCCT/SCMR Guideline for the Evaluation and Diagnosis of Chest…](https://doi.org/10.1161/cir.0000000000001029) (2021)
- <sub>`emerge-186`, checked by an AI acting as a specialist</sub>

**Repeat troponin or rule out a heart attack on a single early sample?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Rule out on one sample / Repeat at 1 to 3 hours / Observe for longer serial testing
- *It depends on:* time since pain onset, assay type, first troponin value, ECG, kidney function
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACC/AHA: Chest pain evaluation; ACEP: Non-ST-elevation acute coronary syndromes
- *Documents:* [2021 AHA/ACC/ASE/CHEST/SAEM/SCCT/SCMR Guideline for the Evaluation and Diagnosis of Chest…](https://doi.org/10.1161/cir.0000000000001029) (2021); [Clinical Policy: Critical Issues in the Evaluation and Management of Emergency Department…](https://doi.org/10.1016/j.annemergmed.2018.07.045) (2018)
- <sub>`emerge-043`, checked by an AI acting as a specialist</sub>

**Repeat the ECG within minutes, or only if pain changes, when the first one is normal?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat in a short series / Repeat only on a change / Start continuous ST monitoring
- *It depends on:* ongoing pain, time since onset, past heart disease, old ECG, troponin result, sweating or faintness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ACC: chest pain evaluation
- *Documents:* [2021 AHA/ACC/ASE/CHEST/SAEM/SCCT/SCMR Guideline for the Evaluation and Diagnosis of Chest…](https://doi.org/10.1161/cir.0000000000001029) (2021)
- <sub>`emerge-414`, draft</sub>

**Which time gap before the second troponin sample in this chest pain patient?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Early repeat by the fast pathway / Later repeat by the standard pathway / Add one more late sample
- *It depends on:* troponin assay in use, time since pain began, first value, ECG, kidney disease, local pathway
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AHA/ACC: chest pain evaluation
- *Documents:* [2021 AHA/ACC/ASE/CHEST/SAEM/SCCT/SCMR Guideline for the Evaluation and Diagnosis of Chest…](https://doi.org/10.1161/cir.0000000000001029) (2021)
- <sub>`emerge-415`, draft</sub>

**Activate the cath lab for an ECG that suggests a blocked artery without classic ST elevation?**

- *When:* Diagnose · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Activate cath lab / Urgent cardiology call with repeat ECG / Continue troponin pathway
- *It depends on:* ECG pattern, ongoing pain, serial ECG change, posterior leads, old ECG, shock
- *AI:* ▲ informs. Today: authorized product, such as Powerful Medical Queen of Hearts
- *Guidance to check:* ACC/AHA: Acute coronary syndromes; ACC/AHA: Chest pain evaluation
- *Documents:* [2025 ACC/AHA/ACEP/NAEMSP/SCAI Guideline for the Management of Patients With Acute Coronary…](https://doi.org/10.1161/cir.0000000000001309) (2025); [DEN250044 Queen of Hearts (ACS AI ECG Model)](https://www.accessdata.fda.gov/cdrh_docs/pdf25/DEN250044.pdf) (2026)
- *Also faced in:* [Cardiology](cardiology.md)
- <sub>`emerge-042`, checked by an AI acting as a specialist</sub>

**Activate the cath lab when a paced rhythm or left bundle branch block hides the chest pain ECG?**

- *When:* Diagnose · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Activate cath lab / Urgent cardiology call with repeat ECG and ultrasound / Troponin pathway
- *It depends on:* ST change against QRS direction, ongoing pain, shock, old ECG, wall motion on ultrasound, serial change
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACC/AHA: Acute coronary syndromes
- *Documents:* [2025 ACC/AHA/ACEP/NAEMSP/SCAI Guideline for the Management of Patients With Acute Coronary…](https://doi.org/10.1161/cir.0000000000001309) (2025)
- <sub>`emerge-187`, checked by an AI acting as a specialist</sub>

**Is a raised troponin in kidney failure a new heart attack or this patient's usual level?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Repeat and act on the change / Treat as heart attack now / Treat fluid overload or other cause
- *It depends on:* change on repeat test, earlier troponin values, ECG, symptom timing, fluid overload, missed dialysis
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: Chest pain evaluation
- *Documents:* [2021 AHA/ACC/ASE/CHEST/SAEM/SCCT/SCMR Guideline for the Evaluation and Diagnosis of Chest…](https://doi.org/10.1161/cir.0000000000001029) (2021)
- <sub>`emerge-188`, checked by an AI acting as a specialist</sub>

**Discharge without stress testing or coronary CT when troponins are negative?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Discharge with clinic follow-up / Observation unit testing / Admit to cardiology
- *It depends on:* HEART score, age, ECG, recent cardiac testing, known coronary disease, follow-up access
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACC/AHA: Chest pain evaluation; ACEP: Non-ST-elevation acute coronary syndromes
- *Documents:* [2021 AHA/ACC/ASE/CHEST/SAEM/SCCT/SCMR Guideline for the Evaluation and Diagnosis of Chest…](https://doi.org/10.1161/cir.0000000000001029) (2021); [Clinical Policy: Critical Issues in the Evaluation and Management of Emergency Department…](https://doi.org/10.1016/j.annemergmed.2018.07.045) (2018)
- <sub>`emerge-044`, checked by an AI acting as a specialist</sub>

**Let a recent normal stress test or coronary CT shorten this chest pain workup?**

- *When:* Risk and prognosis · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Discharge once troponins are negative / New coronary CT or stress imaging / Admit to cardiology
- *It depends on:* test type and date, image quality, earlier plaque or narrowing, troponin, ECG, change in symptoms
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: Chest pain evaluation
- *Documents:* [2021 AHA/ACC/ASE/CHEST/SAEM/SCCT/SCMR Guideline for the Evaluation and Diagnosis of Chest…](https://doi.org/10.1161/cir.0000000000001029) (2021)
- <sub>`emerge-189`, checked by an AI acting as a specialist</sub>

**Which first treatment for chest pain after cocaine or methamphetamine?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Benzodiazepine, aspirin and nitrate / Emergency angiography / CT angiography for dissection first
- *It depends on:* ECG, heart rate and blood pressure, agitation, time since use, tearing pain, troponin
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: Chest pain evaluation
- *Documents:* [2021 AHA/ACC/ASE/CHEST/SAEM/SCCT/SCMR Guideline for the Evaluation and Diagnosis of Chest…](https://doi.org/10.1161/cir.0000000000001029) (2021)
- <sub>`emerge-190`, checked by an AI acting as a specialist</sub>

**Take a chest pain patient off the heart monitor while tests are still running?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Remove the monitor and recheck on a timer / Keep monitoring / Repeat ECG, then decide
- *It depends on:* pain gone or not, ECG normal or unchanged, blood pressure, first troponin, fainting, monitored beds free
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACC/AHA: Chest pain evaluation
- *Documents:* [Prospective validation of a clinical decision rule to identify patients presenting to the…](https://doi.org/10.1503/cmaj.160742) (2017)
- <sub>`emerge-394`, draft</sub>

</details>

<details>
<summary><b>Cold injury to skin</b> (3)</summary>

**Image blood flow tonight after thawing deep frostbite, or examine again tomorrow?**

- *When:* Risk and prognosis · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Bone scan or angiography tonight / Transfer tonight to a frostbite center / Repeat exam for shallow injury
- *It depends on:* color and feeling after thaw, blister type, extent beyond fingertips or toes, hours since thaw, scanner access, bleeding risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Wilderness Medical Society: Frostbite; ABA: Frostbite
- *Documents:* [Clinical Practice Guidelines for the Prevention and Treatment of Frostbite: 2024 Update](https://journals.sagepub.com/doi/full/10.1177/10806032231222359) (2024)
- <sub>`emerge-191`, checked by an AI acting as a specialist</sub>

**Start iloprost before transfer for severe frostbite, or transfer first?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Iloprost here, then transfer / Transfer first for iloprost or a clot-dissolving drug / Supportive care when too late to help
- *It depends on:* depth after rewarming, hours since thaw, blood pressure, bleeding or trauma, drug on hand, transfer time
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Wilderness Medical Society: Frostbite; FDA: iloprost label
- *Documents:* [Clinical Practice Guidelines for the Prevention and Treatment of Frostbite: 2024 Update](https://journals.sagepub.com/doi/full/10.1177/10806032231222359) (2024)
- <sub>`emerge-192`, checked by an AI acting as a specialist</sub>

**Thaw frostbitten feet in the field now, or protect them until hospital?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Warm water thaw with pain relief now / Pad, keep dry and evacuate, allowing slow thaw / Warm the core first
- *It depends on:* risk of refreezing, travel time, need to walk out, core temperature, warm water and pain relief on hand, shelter
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Wilderness Medical Society: Frostbite
- *Documents:* [Clinical Practice Guidelines for the Prevention and Treatment of Frostbite: 2024 Update](https://journals.sagepub.com/doi/full/10.1177/10806032231222359) (2024)
- <sub>`emerge-193`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Collapsed newborn at home</b> (6)</summary>

**Order a head CT in a collapsed baby when no infection or heart cause is clear?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Head CT now / Bedside head ultrasound while stabilizing, then CT or MRI / Treat for sepsis and reassess
- *It depends on:* bruising or mouth injury, soft spot and head size, seizures, story that changes, blood count drop, vitamin K at birth
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: Abusive head trauma in infants and children
- <sub>`emerge-194`, checked by an AI acting as a specialist</sub>

**Send ammonia and metabolic samples at once in a sleepy, vomiting newborn, or treat as sepsis first?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Metabolic samples with sepsis tests now, then glucose / Sepsis tests first, metabolic samples if no response / Phone metabolic specialist before sampling
- *It depends on:* age in days, feeding before illness, blood gas and glucose, newborn screen result, family history of infant death, breathing rate
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACMG: Newborn screening and acute metabolic illness
- <sub>`emerge-195`, checked by an AI acting as a specialist</sub>

**Treat a grey, floppy baby in the first month for infection alone, or for several causes at once?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Antibiotics and careful fluid alone / Antibiotics plus prostaglandin for a closing heart duct / Antibiotics plus steroid or metabolic treatment
- *It depends on:* age in days, foot pulses and arm to leg oxygen gap, liver size, glucose, sodium and potassium, temperature
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: Neonatal resuscitation and emergency care; AHA: Pediatric advanced life support
- <sub>`emerge-196`, checked by an AI acting as a specialist</sub>

**Give hydrocortisone to a shocked newborn before hormone tests are back?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Hydrocortisone now after drawing blood / Glucose and saline while calling endocrinology / Pursue sepsis or heart disease without steroid
- *It depends on:* sodium and potassium, glucose, genital exam, age in days, newborn screen result, response to fluid
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Endocrine Society: Congenital adrenal hyperplasia
- <sub>`emerge-197`, checked by an AI acting as a specialist</sub>

**Intubate a newborn on a prostaglandin infusion before transfer, or let the baby breathe unaided?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Transfer breathing unaided with airway team ready / Mask pressure support / Intubate before leaving
- *It depends on:* pauses in breathing, infusion rate, travel time, work of breathing, blood pressure, crew airway skill
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: Congenital heart disease in the newborn; AAP: Neonatal and pediatric transport
- <sub>`emerge-198`, checked by an AI acting as a specialist</sub>

**Wait for the newborn transport team, or send a sick baby at once with the local crew?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Wait and stabilize with remote specialist advice / Local crew now with hospital nurse or doctor / Meet the team part way
- *It depends on:* diagnosis and time limit, airway stability, infusions running, travel time, crew newborn experience, transport team arrival time
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: Neonatal and pediatric transport; CMS: EMTALA
- *Documents:* [Development of consensus guidelines for classification of emergent neonatal transports using a…](https://doi.org/10.1038/s41372-026-02900-w) (2026)
- <sub>`emerge-199`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Collapsed patient with heart pump</b> (2)</summary>

**Shock ventricular tachycardia in a patient with a heart pump who is still awake?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Sedate and shock / Antiarrhythmic drug with pump team advice / Correct electrolytes and fluid while monitoring
- *It depends on:* perfusion, pump flow, time in the rhythm, implanted defibrillator, potassium, right heart failure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA/HRS: Ventricular arrhythmias
- <sub>`emerge-200`, checked by an AI acting as a specialist</sub>

**Start chest compressions in an unresponsive patient with an implanted heart pump and no pulse?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Chest compressions while power and cables are checked / Restore pump power first if perfusion looks adequate / Treat another cause of coma
- *It depends on:* pump hum and alarms, skin color and capillary refill, exhaled carbon dioxide, blood pressure by Doppler, breathing, known treatment limits
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: Special circumstances of resuscitation
- *Documents:* [Highlights of the 2025 American Heart Association Guidelines for CPR and ECC](https://cpr.heart.org/-/media/CPR-Files/2025-documents-for-cpr-heart-edits-posting/Resuscitation-Science/252500_Hghlghts_2025ECCGuidelines.pdf?sc_lang=en) (2025); [Part 10: Adult and Pediatric Special Circumstances of Resuscitation: 2025 American Heart…](https://doi.org/10.1161/cir.0000000000001380) (2025)
- <sub>`emerge-201`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Community-acquired pneumonia</b> (1)</summary>

**Treat at home, on the ward or in ICU?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home treatment / Ward admission / ICU or step-down
- *It depends on:* severity score, oxygen level, age, confusion, comorbidities, ability to take tablets
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ATS/IDSA: Community-acquired pneumonia; ACEP: Community-acquired pneumonia
- *Also faced in:* [Pulmonology and sleep](pulmonology-and-sleep.md)
- <sub>`emerge-045`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Consultant not answering</b> (1)</summary>

**Which next step when the specialist on call does not answer?**

- *When:* Choose treatment · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Call the backup or department chief / Start transfer to another hospital / Treat for now and call again at a set time
- *It depends on:* urgency of the problem, minutes since the first call, backup list, transfer options, temporary treatment available
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* CMS: EMTALA on-call duties
- <sub>`emerge-422`, draft</sub>

</details>

<details>
<summary><b>COPD attack</b> (2)</summary>

**Add an antibiotic to bronchodilators and steroids for this COPD attack?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No antibiotic / Oral antibiotic / Intravenous antibiotic
- *It depends on:* sputum color and volume, breathlessness, chest X-ray, ventilation need, inflammatory markers, prior resistant bacteria
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* VA/DoD: COPD; ATS: COPD exacerbations
- <sub>`emerge-046`, checked by an AI acting as a specialist</sub>

**Start noninvasive ventilation or adjust controlled oxygen first when carbon dioxide is high?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Controlled oxygen and bronchodilators / Noninvasive ventilation / Intubate / Comfort-focused care
- *It depends on:* blood pH, carbon dioxide level, breathing rate, alertness, oxygen given before arrival, treatment wishes
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ATS: Noninvasive ventilation for acute respiratory failure; VA/DoD: COPD
- *Also faced in:* [Pulmonology and sleep](pulmonology-and-sleep.md)
- <sub>`emerge-047`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Corneal scratch or splash</b> (4)</summary>

**Give numbing eye drops to take home for a simple corneal scratch?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* One day's supply of numbing drops / Oral pain relief only / Anti-inflammatory eye drops
- *It depends on:* scratch size and depth, contact lens wear, time since injury, foreign body or infection, past eye surgery, ability to follow limits
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACEP: Topical anesthetics for corneal abrasion
- *Documents:* [Use of Topical Anesthetics in the Management of Patients With Simple Corneal Abrasions:…](https://doi.org/10.1016/j.annemergmed.2024.01.004) (2024)
- <sub>`emerge-202`, checked by an AI acting as a specialist</sub>

**Remove a metal fragment from the cornea here, or send it to an eye specialist?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Remove here and recheck next day / Same-day eye specialist / Shield the eye and get orbital CT before any removal
- *It depends on:* depth, position over the pupil, high-speed injury, leak on dye test, vision, operator skill
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`emerge-203`, checked by an AI acting as a specialist</sub>

**Which antibiotic eye drop or ointment, if any, for a corneal scratch?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Standard antibiotic ointment or drops / Drops that cover Pseudomonas, next-day recheck / Same-day eye specialist and cultures / No antibiotic
- *It depends on:* contact lens wear, plant or soil injury, white spot on the cornea, scratch depth, allergy, eye clinic access
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: Bacterial keratitis
- <sub>`emerge-204`, checked by an AI acting as a specialist</sub>

**Stop rinsing a chemical splash once the eye surface pH reads normal?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Pause and recheck pH before stopping / Sweep under the lids and rinse again / Keep rinsing during urgent eye specialist transfer
- *It depends on:* acid or alkali, pH after a few minutes' pause, particles under the lids, time rinsed, corneal clouding, pain
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`emerge-205`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Croup</b> (3)</summary>

**Suspect bacterial tracheitis when croup is not improving after epinephrine?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Airway team, operating room scope and antibiotics / Repeat epinephrine with close watching / Neck imaging for abscess or object if stable
- *It depends on:* high fever, ill look, drooling or neck stiffness, thick secretions, oxygen need, vaccine record
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CPS: Croup management in the emergency department
- *Documents:* [Acute management of croup in the emergency department](https://cps.ca/en/documents/position/acute-management-of-croup) (2017)
- <sub>`emerge-206`, checked by an AI acting as a specialist</sub>

**Add nebulized epinephrine to a steroid in a child with croup?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Steroid alone / Steroid plus nebulized epinephrine / Call airway team
- *It depends on:* noisy breathing at rest, chest retractions, agitation or drowsiness, oxygen level, response to steroid, prior airway problem
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* CPS: Croup management in the emergency department
- *Documents:* [Acute management of croup in the emergency department](https://cps.ca/en/documents/position/acute-management-of-croup) (2017)
- <sub>`emerge-048`, checked by an AI acting as a specialist</sub>

**Send a child with croup home after nebulized epinephrine, or keep watching?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home after several quiet hours / Repeat epinephrine and observe / Admit
- *It depends on:* hours since epinephrine, noisy breathing at rest, doses needed, age under six months, distance from hospital, earlier intubation
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* CPS: Croup management in the emergency department
- *Documents:* [Acute management of croup in the emergency department](https://cps.ca/en/documents/position/acute-management-of-croup) (2017)
- <sub>`emerge-207`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Defibrillator shock</b> (1)</summary>

**Discharge after a single implanted defibrillator shock when the patient now feels well?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Discharge with device clinic visit / Device check before deciding / Admit to cardiology
- *It depends on:* number of shocks, device readout, ischemia symptoms, electrolytes, heart failure signs, missed medicines
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA/HRS: Ventricular arrhythmias
- <sub>`emerge-049`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Dehydration in children</b> (1)</summary>

**Rehydrate by mouth, feeding tube or vein in a vomiting child with dehydration?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Oral fluids after ondansetron / Nasogastric fluids / Intravenous fluids
- *It depends on:* dehydration score, mental state, vomiting after ondansetron, glucose, sodium, age
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* CPS: Oral rehydration and ondansetron; IDSA: Infectious diarrhea
- *Documents:* [2017 Infectious Diseases Society of America Clinical Practice Guidelines for the Diagnosis and…](https://doi.org/10.1093/cid/cix669) (2017)
- <sub>`emerge-050`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Department surge</b> (1)</summary>

**Open the surge plan now, or hold off, as the department fills?**

- *When:* Triage · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Open the surge plan now / Call the bed manager and recheck soon / Add staff and a fast-track area only
- *It depends on:* waiting count, boarders, crowding score, ambulances due, staff on shift, ward discharges expected
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACEP: emergency department crowding
- <sub>`emerge-424`, draft</sub>

</details>

<details>
<summary><b>Diabetic ketoacidosis</b> (7)</summary>

**Diagnose ketoacidosis when glucose is near normal but the patient is vomiting or acidotic?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Start ketoacidosis treatment / Treat starvation or alcoholic ketosis / Search for another acidosis cause
- *It depends on:* blood ketones, pH, SGLT2 inhibitor use, pregnancy, recent fasting or surgery, alcohol use
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ADA: Hyperglycemic crises in adults; FDA: SGLT2 inhibitor ketoacidosis warning
- *Documents:* [Hyperglycemic Crises in Adults With Diabetes: A Consensus Report](https://doi.org/10.2337/dci24-0032) (2024)
- <sub>`emerge-051`, checked by an AI acting as a specialist</sub>

**Manage mild ketoacidosis with injected insulin outside the ICU or admit for an insulin infusion?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Observation unit with subcutaneous insulin / Ward or step-down / ICU infusion
- *It depends on:* pH, alertness, trigger illness, pregnancy, kidney or heart disease, nurse staffing
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ADA: Hyperglycemic crises in adults
- *Documents:* [Hyperglycemic Crises in Adults With Diabetes: A Consensus Report](https://doi.org/10.2337/dci24-0032) (2024)
- <sub>`emerge-052`, checked by an AI acting as a specialist</sub>

**Treat a pregnant patient with ketoacidosis in ICU, on the labor unit or after transfer?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* ICU with obstetric team / Labor unit with critical care support / Stabilize then transfer to a higher-level center
- *It depends on:* weeks pregnant, blood pH and ketones, fetal heart tracing, blood pressure, trigger illness, local obstetric and ICU cover
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: Pregestational diabetes; ADA: Hyperglycemic crises in adults
- <sub>`emerge-208`, checked by an AI acting as a specialist</sub>

**Give bicarbonate for very low blood pH in ketoacidosis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No bicarbonate, continue fluid and insulin / Bicarbonate infusion with potassium checks / Dialysis for kidney failure
- *It depends on:* blood pH, potassium level, blood pressure on treatment, breathing effort, kidney failure, response to insulin
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ADA: Hyperglycemic crises in adults
- *Documents:* [Hyperglycemic Crises in Adults With Diabetes: A Consensus Report](https://doi.org/10.2337/dci24-0032) (2024)
- <sub>`emerge-209`, checked by an AI acting as a specialist</sub>

**Use a balanced fluid or saline first in ketoacidosis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Balanced fluid / Saline / Saline first then switch
- *It depends on:* chloride and sodium level, potassium level, kidney function, brain injury, blood pressure, expected volume
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: Hyperglycemic crises in adults
- *Documents:* [Hyperglycemic Crises in Adults With Diabetes: A Consensus Report](https://doi.org/10.2337/dci24-0032) (2024)
- <sub>`emerge-210`, checked by an AI acting as a specialist</sub>

**Delay insulin until potassium is replaced in ketoacidosis?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Start insulin with potassium in the fluid / Replace potassium before insulin / Start insulin and hold potassium while it is high
- *It depends on:* potassium level, ECG, kidney function, urine output, acidosis severity, time to replacement
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ADA: Hyperglycemic crises in adults
- *Documents:* [Hyperglycemic Crises in Adults With Diabetes: A Consensus Report](https://doi.org/10.2337/dci24-0032) (2024)
- *Also faced in:* [Critical care](critical-care.md), [Endocrinology and diabetes](endocrinology-and-diabetes.md)
- <sub>`emerge-053`, checked by an AI acting as a specialist</sub>

**Give the usual fluid and potassium for ketoacidosis in a patient on dialysis?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Insulin with little fluid and no routine potassium / Small boluses for low pressure / Insulin plus urgent dialysis
- *It depends on:* lung findings, blood pressure, potassium and ECG, usual dry weight, last dialysis, urine output
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ADA: Hyperglycemic crises in adults
- *Documents:* [Hyperglycemic Crises in Adults With Diabetes: A Consensus Report](https://doi.org/10.2337/dci24-0032) (2024)
- <sub>`emerge-211`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Dialysis patient emergencies</b> (6)</summary>

**Which cause to treat first when blood pressure stays low after dialysis?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Small fluid bolus and recheck / Drain or refer for fluid around the heart / Treat as sepsis / Heart attack or bleeding pathway
- *It depends on:* fluid removed, bedside heart ultrasound, fever or catheter, ECG, black stools or access bleeding, usual pressure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NKF: Hemodialysis emergencies
- *Documents:* [Hemodialysis Emergencies: Core Curriculum 2021](https://doi.org/10.1053/j.ajkd.2020.11.024) (2021)
- <sub>`emerge-212`, checked by an AI acting as a specialist</sub>

**Give antibiotics at once for fever in a patient with a dialysis catheter and no other source?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Blood cultures, broad antibiotics and admit / Cultures, dose given at dialysis and home with a firm recall / Cultures, antibiotics and urgent catheter removal if unstable
- *It depends on:* blood pressure, chills during dialysis, exit site, past resistant staph, new back pain or murmur, ability to return
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* KDOQI: Vascular access; IDSA: Intravascular catheter infection
- *Documents:* [Clinical practice guidelines for the diagnosis and management of intravascular…](https://doi.org/10.1086/599376) (2009); [KDOQI Clinical Practice Guideline for Vascular Access: 2019 Update](https://doi.org/10.1053/j.ajkd.2019.12.001) (2020)
- <sub>`emerge-213`, checked by an AI acting as a specialist</sub>

**Which bridge to dialysis when lungs flood after missed sessions?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Mask ventilation and nitrate while dialysis is called in / Intubate then dialyze / Transfer with ventilation support to a dialysis center / Add loop diuretic if urine is still passed
- *It depends on:* blood pressure, oxygen level, alertness, potassium and ECG, remaining urine output, time to dialysis
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`emerge-214`, checked by an AI acting as a specialist</sub>

**Which step next when a dialysis fistula keeps bleeding despite direct pressure?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Longer fingertip pressure with a clotting dressing / Skin stitch at the puncture site / Tourniquet or clamp and emergency surgeon / Reverse dialysis heparin
- *It depends on:* thin or ulcerated skin over the site, bleeding rate, blood pressure, last heparin and blood thinner use, aneurysm of the fistula, surgeon access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* KDOQI: Vascular access; NKF: Hemodialysis emergencies
- *Documents:* [Hemodialysis Emergencies: Core Curriculum 2021](https://doi.org/10.1053/j.ajkd.2020.11.024) (2021)
- <sub>`emerge-215`, checked by an AI acting as a specialist</sub>

**Dialyze tonight or send home a patient who missed a session but looks well?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Dialyze tonight / Home with potassium binder and confirmed next-day slot / Observe on a monitor until morning dialysis
- *It depends on:* potassium and ECG, breathlessness, oxygen level, confirmed next slot, transport, working access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`emerge-216`, checked by an AI acting as a specialist</sub>

**Keep giving emergency-only dialysis or find a regular place for a patient without coverage?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Treat as emergency-only again / Social work referral for a regular place / Admit until a place is arranged
- *It depends on:* state emergency coverage rules, immigration status, number of emergency visits, clinic willing to accept, patient wishes, access type
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* CMS: EMTALA; CMS: Emergency Medicaid
- <sub>`emerge-217`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Diving injury</b> (5)</summary>

**Treat dizziness or weakness after a dive as bubble disease, ear pressure injury or stroke?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Oxygen and call a dive physician for recompression / Ear exam and urgent ear specialist / Stroke imaging while oxygen runs
- *It depends on:* minutes from surfacing to symptoms, depth and dive time, trouble clearing ears, hearing loss, limb weakness, stroke risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* UHMS: Decompression sickness; Divers Alert Network: Decompression illness
- *Documents:* [Consensus guideline: Pre-hospital management of decompression illness: expert review of key…](https://pubmed.ncbi.nlm.nih.gov/30028914/) (2018); [Hyperbaric treatment for decompression sickness: current recommendations](https://pubmed.ncbi.nlm.nih.gov/31683368/) (2019)
- <sub>`emerge-218`, checked by an AI acting as a specialist</sub>

**Recompress a diver with only mild pain, rash or tiredness, or treat with oxygen locally?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Transfer to a chamber / Oxygen and observation on dive physician advice / In-water recompression by a trained team when no chamber can be reached
- *It depends on:* neurologic exam, symptom progress, hours since dive, response to oxygen, distance to chamber, dive physician advice
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* UHMS: Decompression illness; Divers Alert Network: Decompression illness
- *Documents:* [Consensus guideline: Pre-hospital management of decompression illness: expert review of key…](https://pubmed.ncbi.nlm.nih.gov/30028914/) (2018)
- <sub>`emerge-219`, checked by an AI acting as a specialist</sub>

**Recompress a diver with stroke-like signs on surfacing when brain imaging is normal?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Recompress now / Drain a collapsed lung, then recompress / Stroke treatment when bubbles are unlikely
- *It depends on:* time from surfacing, rapid ascent, chest pain or lung collapse, neurologic exam, other stroke causes, chamber access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* UHMS: Air or gas embolism; AHA: Gas embolism in cardiac arrest
- *Documents:* [Hyperbaric Treatment of Air or Gas Embolism: Current Recommendations](https://pubmed.ncbi.nlm.nih.gov/40249721/) (2025)
- <sub>`emerge-220`, checked by an AI acting as a specialist</sub>

**Send a diver to a distant chamber by road or by air?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Road with continuous oxygen / Low-altitude or sea-level cabin aircraft / Treat at a nearer hospital chamber with remote advice
- *It depends on:* road time, highest altitude on route, cabin pressure, symptom severity, collapsed lung, oxygen supply
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* UHMS: Decompression illness
- *Documents:* [Consensus guideline: Pre-hospital management of decompression illness: expert review of key…](https://pubmed.ncbi.nlm.nih.gov/30028914/) (2018)
- <sub>`emerge-221`, checked by an AI acting as a specialist</sub>

**Clear a treated diver to dive again, or advise waiting or stopping for good?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Return to diving after a set symptom-free break / Dive physician clearance and shunt tests first / Stop diving for good
- *It depends on:* remaining symptoms, days since treatment, severity and number of past episodes, lung or heart shunt risk, dive profile, job needs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* UHMS: Decompression sickness; Divers Alert Network: Decompression illness
- <sub>`emerge-222`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Driving home</b> (1)</summary>

**Let this patient drive home from the emergency department?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Drive after a set wait / Go home with someone else / Arrange a taxi or hospital ride / Stay until safe
- *It depends on:* sedating drugs given, eye drops or patch, faint or seizure, limb splint, alertness now, other ride
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACEP: discharge safety
- <sub>`emerge-429`, draft</sub>

</details>

<details>
<summary><b>Drowning</b> (5)</summary>

**Protect the neck with a collar after drowning, or put breathing first without one?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No collar without signs of injury / Hand support of the neck while breaths are given / Collar and neck CT after breathing is secure
- *It depends on:* witnessed dive or fall, neck pain, limb weakness, facial injury, alcohol, alertness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Wilderness Medical Society: Drowning
- *Documents:* [Wilderness Medical Society Clinical Practice Guidelines for the Treatment and Prevention of…](https://doi.org/10.1177/10806032241227460) (2024)
- <sub>`emerge-223`, checked by an AI acting as a specialist</sub>

**Give antibiotics after drowning when fever or chest shadows appear?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Hold antibiotics and re-examine / Cultures and antibiotics for likely pneumonia / Early antibiotics after heavily contaminated water
- *It depends on:* hours since event, water contamination, fever pattern, sputum, ventilator use, immune status
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Wilderness Medical Society: Drowning
- *Documents:* [Wilderness Medical Society Clinical Practice Guidelines for the Treatment and Prevention of…](https://doi.org/10.1177/10806032241227460) (2024)
- <sub>`emerge-224`, checked by an AI acting as a specialist</sub>

**Use mask ventilation or intubate when oxygen stays low after drowning?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* High-flow oxygen / Mask ventilation / Intubate with lung-protective settings
- *It depends on:* oxygen level, alertness, vomiting, breathing effort, foam in the airway, blood pressure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Wilderness Medical Society: Drowning; AHA: Drowning resuscitation
- *Documents:* [Wilderness Medical Society Clinical Practice Guidelines for the Treatment and Prevention of…](https://doi.org/10.1177/10806032241227460) (2024)
- <sub>`emerge-225`, checked by an AI acting as a specialist</sub>

**Keep resuscitating a cold drowned patient, or stop?**

- *When:* Monitor · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Continue while rewarming / Transfer for extracorporeal rewarming / Stop
- *It depends on:* water temperature, minutes under water, core temperature, potassium, age, distance to extracorporeal support
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* Wilderness Medical Society: Drowning; AHA: Cardiac arrest in special circumstances
- *Documents:* [Part 10: Adult and Pediatric Special Circumstances of Resuscitation: 2025 American Heart…](https://doi.org/10.1161/cir.0000000000001380) (2025); [Wilderness Medical Society Clinical Practice Guidelines for the Treatment and Prevention of…](https://doi.org/10.1177/10806032241227460) (2024)
- <sub>`emerge-226`, checked by an AI acting as a specialist</sub>

**Send home a person rescued from the water who now looks well?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home after several hours of normal checks / Observe longer / Admit
- *It depends on:* hours since rescue, oxygen level on room air, lung sounds, alertness, cough or foam, home supervision
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* Wilderness Medical Society: Drowning
- *Documents:* [Wilderness Medical Society Clinical Practice Guidelines for the Treatment and Prevention of…](https://doi.org/10.1177/10806032241227460) (2024)
- <sub>`emerge-227`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Early pregnancy bleeding</b> (2)</summary>

**Do pelvic ultrasound now when the pregnancy hormone level is below the usual visible range?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Ultrasound now / Repeat hormone in 48 hours / Gynecology consult
- *It depends on:* pain, vital signs, hormone level, ectopic risk factors, bedside ultrasound, weeks since last period
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACEP: Early pregnancy; ACOG: Tubal ectopic pregnancy
- *Documents:* [Clinical Policy: Critical Issues in the Initial Evaluation and Management of Patients…](https://doi.org/10.1016/j.annemergmed.2016.11.002) (2017)
- <sub>`emerge-054`, checked by an AI acting as a specialist</sub>

**Discharge a stable patient with a pregnancy of unknown location?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Discharge with 48-hour recheck / Gynecology review now / Admit for observation
- *It depends on:* pain, free fluid, hormone level, ability to return, ectopic risk factors
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACOG: Tubal ectopic pregnancy; ACEP: Early pregnancy
- *Documents:* [Clinical Policy: Critical Issues in the Initial Evaluation and Management of Patients…](https://doi.org/10.1016/j.annemergmed.2016.11.002) (2017)
- <sub>`emerge-055`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Eating while waiting</b> (1)</summary>

**Let this patient eat or drink while tests are still pending?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Eat freely / Clear drinks only / Nothing by mouth with fluid and glucose plan
- *It depends on:* likely surgery or sedation, swallowing safety, diabetes drugs, vomiting, hours without food, scan planned
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASA: preoperative fasting
- <sub>`emerge-426`, draft</sub>

</details>

<details>
<summary><b>Electrical and lightning injury</b> (4)</summary>

**Treat the pulseless first when lightning strikes several people?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Pulseless and breathless people first / Usual disaster triage order / Move everyone to shelter before care
- *It depends on:* number struck, breathing and pulse, rescuers present, continuing storm danger, time since strike, defibrillator nearby
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Wilderness Medical Society: Lightning injuries
- *Documents:* [Wilderness Medical Society practice guidelines for the prevention and treatment of lightning…](https://doi.org/10.1016/j.wem.2014.08.011) (2014)
- <sub>`emerge-228`, checked by an AI acting as a specialist</sub>

**Is a cold, blue, weak limb after lightning a passing nerve effect or a blocked artery?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Observe with hourly pulse checks / CT angiography or vascular surgeon / Spine MRI or CT
- *It depends on:* hours since strike, pulses by Doppler, skin color, feeling, back pain, limb swelling
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Wilderness Medical Society: Lightning injuries
- *Documents:* [Wilderness Medical Society practice guidelines for the prevention and treatment of lightning…](https://doi.org/10.1016/j.wem.2014.08.011) (2014)
- <sub>`emerge-229`, checked by an AI acting as a specialist</sub>

**Monitor the fetus after an electric shock in the second half of pregnancy?**

- *When:* Monitor · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Fetal heart check then home / Several hours of fetal monitoring / Admit under obstetrics
- *It depends on:* weeks of pregnancy, current path, voltage, fainting, contractions or bleeding, fetal movement
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SOGC: Trauma in pregnancy
- <sub>`emerge-230`, checked by an AI acting as a specialist</sub>

**Send home a toddler with a mouth burn from biting an electric cord?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home with bleeding instructions and early burn clinic / Admit for observation / Transfer to a burn center
- *It depends on:* burn depth, corner of mouth involved, bleeding, able to drink, caregiver reliability, distance to hospital
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ABA: Burn center referral
- *Documents:* [Guidelines for Burn Patient Referral](https://ameriburn.org/burnreferral) (2025)
- <sub>`emerge-231`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Emergency airway</b> (8)</summary>

**Which cause to treat first when oxygen falls suddenly in a newly intubated patient?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Disconnect and ventilate by hand / Pull back or replace the tube / Clear a blocked tube / Decompress a collapsed lung
- *It depends on:* carbon dioxide trace, tube depth, airway pressure, breath sounds, lung sliding on ultrasound, ventilator and oxygen supply
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASA: Difficult airway management
- <sub>`emerge-232`, checked by an AI acting as a specialist</sub>

**Use rapid sequence intubation, an awake technique or a surgical airway when a hard airway is predicted?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Rapid sequence intubation with rescue plan / Awake intubation / Surgical airway first / Call anesthesia or surgical backup
- *It depends on:* airway anatomy, oxygen reserve, blood pressure, neck swelling or trauma, cooperation, time available
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASA: Difficult airway management; ACEP: Emergency airway management
- *Documents:* [2022 American Society of Anesthesiologists Practice Guidelines for Management of the Difficult…](https://doi.org/10.1097/aln.0000000000004002) (2022)
- *Also faced in:* [Critical care](critical-care.md)
- <sub>`emerge-126`, checked by an AI acting as a specialist</sub>

**Which approach when vomit or blood floods the airway during intubation?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Suction ahead of the scope throughout / Turn or tilt the patient and clear / Block the gullet with a first tube then intubate / Front-of-neck access
- *It depends on:* volume and speed of flow, oxygen level, suction power, view of the cords, mask ventilation possible, spine injury risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASA: Difficult airway management
- <sub>`emerge-233`, checked by an AI acting as a specialist</sub>

**Which first-hour ventilator plan suits this newly intubated emergency patient?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Small breaths sized by height / Slow rate with long breath out / Fast rate to match severe acidosis / Normal carbon dioxide for brain injury
- *It depends on:* asthma or COPD, blood acidity before intubation, height, airway pressure, oxygen need, brain injury
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATS/SCCM: Acute respiratory distress syndrome ventilation
- <sub>`emerge-234`, checked by an AI acting as a specialist</sub>

**Which front-of-neck route when a small child cannot be ventilated or intubated?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Needle through the neck membrane / Surgical tracheostomy / Scalpel and small tube in an older child
- *It depends on:* age, neck landmarks felt, supraglottic airway tried, route for breathing out, surgeon on site, equipment for children
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASA: Difficult airway management
- *Documents:* [2022 American Society of Anesthesiologists Practice Guidelines for Management of the Difficult…](https://doi.org/10.1097/aln.0000000000004002) (2022)
- <sub>`emerge-235`, checked by an AI acting as a specialist</sub>

**Which oxygen method before intubating a patient whose oxygen level is already low?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Mask pressure support / High-flow nasal oxygen / Bag and mask with pressure valve / Slow sedation to allow mask oxygen
- *It depends on:* vomiting risk, alertness and cooperation, face injury, body weight, collapsed lung, blood pressure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACEP: Endotracheal intubation; SCCM: Rapid sequence intubation in critically ill adults
- *Documents:* [Clinical Policy: Critical Issues in the Management of Adult Patients Requiring Endotracheal…](https://www.acep.org/patient-care/clinical-policies/endotracheal-intubation) (2025); [Society of Critical Care Medicine Clinical Practice Guidelines for Rapid Sequence Intubation…](https://doi.org/10.1097/ccm.0000000000006000) (2023)
- <sub>`emerge-236`, checked by an AI acting as a specialist</sub>

**Which rescue step after a first intubation attempt fails but oxygen level is holding?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Change position, blade or operator and try once more / Supraglottic airway / Mask ventilation while expert help comes / Front-of-neck access early if oxygen starts to fall
- *It depends on:* oxygen level trend, view obtained, ease of mask ventilation, blood or swelling, operator experience, paralytic given
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASA: Difficult airway management
- *Documents:* [2022 American Society of Anesthesiologists Practice Guidelines for Management of the Difficult…](https://doi.org/10.1097/aln.0000000000004002) (2022)
- <sub>`emerge-237`, checked by an AI acting as a specialist</sub>

**Which sedation plan after a long-acting paralytic when blood pressure is low?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Opioid with light sedative now / Ketamine / Raise vasopressor to allow sedation
- *It depends on:* paralytic and time given, induction drug and its duration, blood pressure, vasopressor running, painful injury, seizure
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SCCM: Pain, agitation and sedation in the ICU
- <sub>`emerge-238`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Emergency vascular access</b> (5)</summary>

**Keep trying for a vein or switch to a bone needle during adult cardiac arrest?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* One more vein attempt / Bone needle now / Central line by a second operator
- *It depends on:* failed attempts, expected delay, first rhythm, team size, limb injury or earlier bone needle, access site quality
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: Adult advanced life support
- *Documents:* [Highlights of the 2025 American Heart Association Guidelines for CPR and ECC](https://cpr.heart.org/-/media/CPR-Files/2025-documents-for-cpr-heart-edits-posting/Resuscitation-Science/252500_Hghlghts_2025ECCGuidelines.pdf?sc_lang=en) (2025); [Part 9: Adult Advanced Life Support: 2025 American Heart Association Guidelines for…](https://doi.org/10.1161/cir.0000000000001376) (2025)
- <sub>`emerge-239`, checked by an AI acting as a specialist</sub>

**Place a bone needle at once or try for a vein in a child in shock?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Bone needle now / One quick vein attempt then bone needle / Ultrasound-guided vein by a second operator
- *It depends on:* perfusion, visible veins, attempts so far, age and bone size, limb fracture, team skill
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/AAP: Pediatric advanced life support; SCCM: Pediatric sepsis
- *Documents:* [Part 8: Pediatric Advanced Life Support: 2025 American Heart Association and American Academy…](https://doi.org/10.1161/cir.0000000000001368) (2025)
- <sub>`emerge-240`, checked by an AI acting as a specialist</sub>

**Which access next when vein attempts fail in an adult in shock who still has a pulse?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Bone needle / Ultrasound-guided arm vein / Central line / Use the existing port or dialysis catheter
- *It depends on:* drugs needed now, visible veins on ultrasound, limb fracture or infection, existing port or dialysis catheter, operator skill, blood pressure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACEP: Emergency ultrasound
- <sub>`emerge-241`, checked by an AI acting as a specialist</sub>

**Which site for an urgent central line: neck, below the collarbone or groin?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Internal jugular vein / Subclavian vein / Femoral vein
- *It depends on:* clotting problem, lung disease, neck collar or injury, ability to lie flat, dialysis need, infection risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASA: Central venous access; CDC: Intravascular catheter infection prevention
- *Documents:* [ACR Appropriateness Criteria® Central Venous Access Device and Site Selection](https://doi.org/10.1016/j.jacr.2023.02.021) (2023)
- <sub>`emerge-242`, checked by an AI acting as a specialist</sub>

**Leave in place, remove or repair when a large central line is found in an artery?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Leave in place and call vascular surgery / Endovascular or open repair / Remove and press if small and compressible
- *It depends on:* catheter size, artery entered, new neurologic signs, neck swelling, blood thinners, surgeon availability
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASA: Central venous access
- <sub>`emerge-243`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Eye injury</b> (2)</summary>

**Treat as a ruptured eyeball after injury when the exam is limited by swelling?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Shield eye and call ophthalmology / Orbital CT first / Treat as surface injury
- *It depends on:* mechanism, vision, pupil shape, bleeding inside the eye, metal striking metal, CT findings
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: Orbital imaging and vision loss
- <sub>`emerge-056`, checked by an AI acting as a specialist</sub>

**Cut the outer eyelid tendon at the bedside for a tense, bulging eye after injury?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Cut now at the bedside / Eye specialist to the bedside at once / Orbital CT first when vision and pressure are safe
- *It depends on:* vision, pupil reaction, eye pressure, hardness of the eyelids, minutes of vision loss, time to eye specialist
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- *Also faced in:* [Ophthalmology](ophthalmology.md)
- <sub>`emerge-244`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Eyelid and orbital infection</b> (1)</summary>

**Order orbital CT for a child with a red, swollen eyelid and fever?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Oral antibiotics with next-day recheck / Orbital CT with contrast / Admit on intravenous antibiotics and observe before CT
- *It depends on:* pain with eye movement, bulging eye, vision, ability to open eye, age, response to antibiotics
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: Acute bacterial sinusitis; ACR: Orbital imaging and vision loss
- *Documents:* [Clinical practice guideline for the diagnosis and management of acute bacterial sinusitis in…](https://doi.org/10.1542/peds.2013-1071) (2013)
- *Also faced in:* [Ophthalmology](ophthalmology.md)
- <sub>`emerge-057`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Falls in older adults</b> (1)</summary>

**Send an older adult home after a fall when tests find no serious injury?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home with fall prevention referral / Physical therapy or geriatric review first / Observation or admission
- *It depends on:* walking test, reason for fall, home support, cognition, medicines, previous falls
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACEP: Geriatric emergency department care; CDC: STEADI fall prevention
- *Documents:* [Physical and Occupational Therapist Evaluations for Fall Prevention in the Emergency…](https://doi.org/10.1111/acem.70201) (2026)
- <sub>`emerge-007`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Febrile seizure</b> (3)</summary>

**Do a lumbar puncture in a young child after a febrile seizure?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* No lumbar puncture / Observe and re-examine / Lumbar puncture with antibiotics
- *It depends on:* age, vaccine status, prior antibiotics, neck stiffness or rash, seizure duration, return to baseline
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: Simple febrile seizure evaluation
- *Also faced in:* [Neurology and stroke](neurology-and-stroke.md)
- <sub>`emerge-058`, checked by an AI acting as a specialist</sub>

**Order imaging or an EEG after a long, one-sided or repeated febrile seizure?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Observe without imaging / Outpatient MRI or EEG through neurology / Emergency MRI or CT
- *It depends on:* seizure length, focal signs, return to usual state, repeat within a day, development, head injury or shunt
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: Seizures in children
- <sub>`emerge-245`, checked by an AI acting as a specialist</sub>

**Prescribe a rescue drug to take home after a febrile seizure?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* First-aid advice only / Rectal or nasal benzodiazepine with training / Neurology referral before prescribing
- *It depends on:* longest seizure, repeat seizures, distance from ambulance help, breathing problems, age, caregiver able to give it
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: Febrile seizures
- <sub>`emerge-246`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Fever in young infants</b> (3)</summary>

**Do a lumbar puncture in a well-looking infant aged 22 to 60 days with fever?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Lumbar puncture and antibiotics / No puncture when blood and urine markers are low / Antibiotics without puncture / Hospital observation without either
- *It depends on:* exact age, inflammatory markers, urine result, prematurity, herpes exposure or skin blisters, parental preference
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AAP: Well-appearing febrile infants 8 to 60 days old
- *Documents:* [Evaluation and Management of Well-Appearing Febrile Infants 8 to 60 Days Old](https://doi.org/10.1542/peds.2021-052228) (2021)
- *Also faced in:* [Infectious disease](infectious-disease.md)
- <sub>`emerge-059`, checked by an AI acting as a specialist</sub>

**Take blood as well as urine from a well-looking baby aged 61 to 90 days with fever?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Urine test only / Urine and blood tests / No tests with next-day review
- *It depends on:* vaccines given and when, height and length of fever, urine result, virus test, prematurity, next-day review
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: Urinary tract infection in children
- <sub>`emerge-392`, draft</sub>

**Send home while blood and urine cultures are pending?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home without antibiotics and next-day review / Home on antibiotics for urine infection with next-day review / Observe in hospital / Admit on antibiotics
- *It depends on:* age, inflammatory markers, urine result, appearance, reliable return within 24 hours
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AAP: Well-appearing febrile infants 8 to 60 days old
- *Documents:* [Evaluation and Management of Well-Appearing Febrile Infants 8 to 60 Days Old](https://doi.org/10.1542/peds.2021-052228) (2021); [Clinical Practice Guideline for the Diagnosis and Treatment of Urinary Tract Infection in…](https://doi.org/10.1542/peds.2026-078565) (2026)
- <sub>`emerge-060`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Fever on immune-suppressing drugs</b> (4)</summary>

**Order chest CT for fever on strong immune suppression when the chest X-ray is clear?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Chest CT now / Virus tests and early recheck / Chest CT plus fungal and Pneumocystis tests
- *It depends on:* oxygen level on walking, cough, white cell count, preventive drugs taken, mold or tuberculosis exposure, virus test
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: Acute respiratory illness in immunocompromised patients
- <sub>`emerge-247`, checked by an AI acting as a specialist</sub>

**Send home a well-looking patient on a biologic or steroid who has a fever?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home with next-day review / Observe until first results / Cultures, antibiotics and admit
- *It depends on:* which drug and dose, combination treatment, white cell count, localized symptoms, tuberculosis exposure, next-day access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`emerge-248`, checked by an AI acting as a specialist</sub>

**Give antibiotics before a source is found in a well-looking transplant recipient with fever?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Cultures then broad antibiotics now / Targeted tests first while transplant team is called / Observe without antibiotics if a virus explains it
- *It depends on:* organ and time since transplant, rejection treatment, white cell count, blood pressure, central line or stent, virus test
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AST: Infection after organ transplant
- <sub>`emerge-249`, checked by an AI acting as a specialist</sub>

**Inject steroid for a long-term steroid user who is feverish and vomiting but has normal pressure?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Inject hydrocortisone now / Raise the oral dose and watch it stay down / Keep the usual dose and observe
- *It depends on:* steroid dose and duration, doses missed, vomiting after tablets, sodium and glucose, lightheadedness, infection severity
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Endocrine Society: Glucocorticoid-induced adrenal insufficiency
- *Documents:* [European Society of Endocrinology and Endocrine Society Joint Clinical Guideline: Diagnosis…](https://doi.org/10.1210/clinem/dgae250) (2024)
- <sub>`emerge-250`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Fever with low white cells</b> (1)</summary>

**Admit, or send home after a first antibiotic dose, a chemotherapy patient with fever?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Antibiotics within the hour and admit / Antibiotics within the hour, watch for hours, then tablets at home / Antibiotics within the hour and observation unit
- *It depends on:* neutrophil count, risk score, blood pressure, cancer type, central line, distance from hospital
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* IDSA: Fever and neutropenia in cancer; ASCO/IDSA: Outpatient management of fever and neutropenia
- *Documents:* [Outpatient Management of Fever and Neutropenia in Adults Treated for Malignancy: American…](https://doi.org/10.1200/jco.2017.77.6211) (2018)
- <sub>`emerge-127`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Firearm and assault injury</b> (1)</summary>

**Link an injured young person to a violence prevention program when more violence looks likely?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Bedside visit by a violence prevention worker before discharge / Phone referral after discharge / Hold discharge until a safe place is found
- *It depends on:* recent serious fights, threats with a gun, friends who carry weapons, unsafe neighborhood, plans to retaliate, wish for help
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACEP: Firearm safety and injury prevention; ACS: Hospital violence intervention programs
- *Documents:* [Development of the SaFETy Score: A Clinical Screening Tool for Predicting Future Firearm…](https://doi.org/10.7326/M16-1927) (2017)
- <sub>`emerge-382`, draft</sub>

</details>

<details>
<summary><b>First hospital bed</b> (1)</summary>

**Send a newly admitted patient to a ward bed, or to step-down or ICU in case of early decline?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Ward bed / Ward bed with early senior review / Step-down bed / ICU review before leaving
- *It depends on:* warning score trend, oxygen need, lactate, age and other illnesses, nurse checks needed, treatment limits
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* SCCM: ICU admission, discharge and triage
- <sub>`emerge-383`, draft</sub>

</details>

<details>
<summary><b>First seizure</b> (1)</summary>

**Order emergency head imaging in a child after a first seizure without fever?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* No emergency imaging / Outpatient MRI / Emergency MRI or CT
- *It depends on:* age, focal onset, return to baseline, head injury, neurologic exam, shunt or cancer history
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: Seizures in children
- <sub>`emerge-061`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Frailty in emergency care</b> (1)</summary>

**Start a full geriatric assessment during the visit when a quick frailty check is positive?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Geriatric team assessment now / Observation stay for assessment next morning / Usual care with clinic referral
- *It depends on:* frailty score, usual function, confusion, falls, number of medicines, geriatric team on duty
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACEP: Geriatric emergency department care
- *Documents:* [Frailty assessment tools in the emergency department: A geriatric emergency department…](https://doi.org/10.1002/emp2.13084) (2024)
- <sub>`emerge-386`, draft</sub>

</details>

<details>
<summary><b>Hallway care</b> (1)</summary>

**Which patient can be safely cared for in a hallway bed?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Move a low-risk patient to the hallway / Use a chair area instead / Keep everyone in rooms and ask for ward beds
- *It depends on:* fall risk, infection risk, need for monitoring, private exam or toilet needs, confusion, suicide risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACEP: emergency department crowding; ENA: crowding, boarding and patient flow
- <sub>`emerge-405`, draft</sub>

</details>

<details>
<summary><b>Hand infection</b> (1)</summary>

**Send a swollen, painful finger for emergency hand surgery or treat with antibiotics?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Emergency hand surgery / Intravenous antibiotics and recheck / Oral antibiotics at home
- *It depends on:* finger held bent, pain on straightening, tendon sheath tenderness, puncture or fight bite, diabetes, time course
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASSH/ACEP: Hand surgery consultation and transfer; IDSA: Skin and soft tissue infections
- <sub>`emerge-062`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Hand laceration</b> (3)</summary>

**Explore, scan or refer for a hidden tendon cut when the finger still moves?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Explore under local anesthetic through full movement / Ultrasound / Close skin, splint and hand surgeon within days
- *It depends on:* pain or weakness against resistance, wound site and depth, finger position when cut, numbness, glass, cooperation
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASSH/ACEP: Hand surgery consultation and transfer
- <sub>`emerge-251`, checked by an AI acting as a specialist</sub>

**Drain blood under a nail, remove the nail and repair the bed, or leave it?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Drain through the nail / Remove nail and repair bed / Leave alone with pain relief
- *It depends on:* nail still attached, nail fold cut, share of nail affected, fingertip fracture, pain, hours since injury
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`emerge-252`, checked by an AI acting as a specialist</sub>

**Dress, trim and close, or call a hand surgeon for a fingertip with lost tissue?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Moist dressings and natural healing / Trim bone and close / Hand surgeon for a flap or graft
- *It depends on:* bone showing, size and angle of loss, nail bed damage, which finger, age, work and hobbies
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASSH/ACEP: Hand surgery consultation and transfer
- <sub>`emerge-253`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Heart attack with ST elevation</b> (2)</summary>

**Cancel the cath lab call when the story or ECG no longer fits?**

- *When:* Diagnose · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Cancel the call / Keep the team coming while rechecking / Let the heart specialist decide on arrival
- *It depends on:* repeat ECG, ongoing pain, old ECG, bedside echo, other diagnosis found, blood pressure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: acute coronary syndromes
- <sub>`emerge-433`, draft</sub>

**Give a clot-dissolving drug or transfer for emergency angioplasty from a hospital without a cath lab?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Thrombolysis then transfer / Transfer for primary angioplasty / Stabilize shock and get cardiology advice
- *It depends on:* expected transfer time, symptom duration, bleeding risk, shock, age, ECG territory
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: Acute coronary syndromes
- *Documents:* [2025 ACC/AHA/ACEP/NAEMSP/SCAI Guideline for the Management of Patients With Acute Coronary…](https://doi.org/10.1161/cir.0000000000001309) (2025)
- <sub>`emerge-128`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Heat stroke</b> (2)</summary>

**Send home, observe or admit to ICU after heat stroke has been cooled?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* ICU / Ward or observation with repeat blood tests / Home with next-day blood tests
- *It depends on:* mental state after cooling, time above danger temperature, liver and kidney tests, creatine kinase, clotting tests, exertional or classic type
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Wilderness Medical Society: Heat illness
- <sub>`emerge-385`, draft</sub>

**Immerse in cold water or use evaporative cooling when heat illness causes confusion?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Cold or ice water immersion, including a tarp bath / Evaporative cooling with fans and ice packs / Cooling blankets or catheter when others are not possible
- *It depends on:* core temperature, exertional or classic type, age, airway status, seizures, staff and equipment
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Wilderness Medical Society: Heat illness; AHA: Life-threatening hyperthermia
- *Documents:* [Part 10: Adult and Pediatric Special Circumstances of Resuscitation: 2025 American Heart…](https://doi.org/10.1161/cir.0000000000001380) (2025); [Wilderness Medical Society Clinical Practice Guidelines for the Prevention and Treatment of…](https://doi.org/10.1177/10806032241227924) (2024)
- <sub>`emerge-063`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>High blood sugar without crisis</b> (1)</summary>

**Start or change diabetes medicine at discharge for very high glucose without ketoacidosis?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Discharge on new or adjusted medicine with early clinic visit / Discharge unchanged with early clinic visit / Observe or admit to start insulin
- *It depends on:* glucose and ketones, known or new diabetes, current medicines, kidney function, infection or steroid trigger, follow-up access
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: Standards of care, hyperglycemia treatment
- <sub>`emerge-254`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>High potassium</b> (2)</summary>

**Call for emergency dialysis or continue medical treatment for high potassium?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Medical treatment with repeat tests / Urgent dialysis / Transfer for dialysis
- *It depends on:* potassium level and trend after treatment, urine output, ECG changes, missed dialysis, fluid overload, acidosis
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: Cardiac arrest in special circumstances, hyperkalemia; KDIGO: Acute kidney injury
- <sub>`emerge-065`, checked by an AI acting as a specialist</sub>

**Give intravenous calcium when potassium is high but the ECG looks normal?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Calcium now / Shift potassium on a monitor and repeat ECG / Repeat sample at once on a monitor when hemolysis is likely
- *It depends on:* potassium level, rate of rise, kidney failure, hemolyzed sample, ongoing tissue breakdown, rate-slowing drugs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: Cardiac arrest in special circumstances, hyperkalemia
- *Documents:* [Part 10: Adult and Pediatric Special Circumstances of Resuscitation: 2025 American Heart…](https://doi.org/10.1161/cir.0000000000001380) (2025)
- <sub>`emerge-064`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Hip fracture pain</b> (1)</summary>

**Give a nerve block instead of relying on opioids for hip fracture pain?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Nerve block / Low-dose opioid / Combined approach
- *It depends on:* anticoagulant use, delirium risk, kidney function, breathing reserve, operator skill, ability to consent
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAOS: Hip fractures in older adults; ACEP: Ultrasound-guided nerve blocks
- *Documents:* [Management of Hip Fractures in Older Adults](https://guidelinecentral.com/guideline/9553) (2021)
- <sub>`emerge-066`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>HIV screening</b> (1)</summary>

**Offer an HIV test during an emergency visit for an unrelated problem?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Offer opt-out test / Offer only if risk factors / Refer for outpatient testing
- *It depends on:* age, previous test date, risk exposure, local prevalence, ability to receive results
- *AI:* ● recommends. Today: early research
- *Guidance to check:* USPSTF: HIV screening; CDC: HIV testing in health care settings
- <sub>`emerge-067`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Hot swollen joint</b> (1)</summary>

**Aspirate a hot swollen joint when gout seems the likely cause?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Aspirate now / Treat as gout with close recheck / Orthopedic aspiration of artificial joint
- *It depends on:* fever, gout history, immune status, joint replacement, overlying skin infection, inflammatory markers
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: Prosthetic joint infection; ACR: Suspected septic arthritis imaging
- *Also faced in:* [Rheumatology](rheumatology.md)
- <sub>`emerge-068`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Human trafficking and partner violence</b> (4)</summary>

**Separate a patient from a controlling companion before asking about violence or trafficking?**

- *When:* Triage · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Ask alone now with a professional interpreter / Find a clinical reason to separate first / Defer questions and arrange a safe return
- *It depends on:* companion answers or won't leave, injury pattern, fear, language barrier, documents held by others, staff safety
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ENA: Human trafficking awareness; USPSTF: Intimate partner violence screening
- *Documents:* [Human Trafficking Awareness in the Emergency Care Setting: Joint Position Statement](https://doi.org/10.1097/jfn.0000000000000504) (2024)
- <sub>`emerge-255`, checked by an AI acting as a specialist</sub>

**Call an advocate, a hotline or the police when an adult discloses trafficking?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Advocate or hotline with consent / Safe follow-up plan without outside contact / Police or required report with patient told first
- *It depends on:* adult's wish, immediate danger, state reporting law, children at risk, phone safety, immigration fear
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ENA: Human trafficking awareness
- *Documents:* [Human Trafficking Awareness in the Emergency Care Setting: Joint Position Statement](https://doi.org/10.1097/jfn.0000000000000504) (2024)
- <sub>`emerge-256`, checked by an AI acting as a specialist</sub>

**Report suspected trafficking of a teenager who asks you not to?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Report now and keep safe in hospital / Child abuse team tonight with report / Clarify facts with a private interview first
- *It depends on:* age, state law, danger tonight, who is waiting outside, suicide or running-away risk, urgent medical needs
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAP: Child trafficking and exploitation
- *Documents:* [Human Trafficking and Exploitation of Children and Adolescents: Policy Statement](https://doi.org/10.1542/peds.2025-072214) (2025)
- <sub>`emerge-257`, checked by an AI acting as a specialist</sub>

**Let a patient go home tonight when a partner has been violent?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home with safety plan and advocate contact / Shelter or safe address tonight / Stay in hospital until safe
- *It depends on:* strangulation or gun threat, rising violence, pregnancy, children at home, patient's own fear, safe place available
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* CAEP: Intimate partner violence in the emergency department; USPSTF: Intimate partner violence screening
- *Documents:* [CAEP Position Statement Executive Summary : Where is the love? Intimate partner violence (IPV)…](https://doi.org/10.1007/s43678-022-00386-x) (2022)
- <sub>`emerge-258`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Hyperosmolar diabetic crisis</b> (3)</summary>

**Treat very high glucose with some ketones as hyperosmolar crisis, ketoacidosis or both?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Fluids first and delay insulin / Ketoacidosis treatment with early insulin / Mixed plan with insulin started alongside fluids
- *It depends on:* blood ketones, pH and bicarbonate, calculated osmolality, potassium level, alertness, kidney function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ADA: Hyperglycemic crises in adults
- *Documents:* [Hyperglycemic Crises in Adults With Diabetes: A Consensus Report](https://doi.org/10.2337/dci24-0032) (2024)
- <sub>`emerge-259`, checked by an AI acting as a specialist</sub>

**Place a patient in hyperosmolar crisis in ICU, step-down or a ward bed?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* ICU / Step-down unit / Ward with frequent tests
- *It depends on:* alertness, osmolality, blood pressure, kidney injury, trigger illness, staff for hourly tests
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ADA: Hyperglycemic crises in adults
- *Documents:* [Hyperglycemic Crises in Adults With Diabetes: A Consensus Report](https://doi.org/10.2337/dci24-0032) (2024)
- <sub>`emerge-260`, checked by an AI acting as a specialist</sub>

**Slow the first-hour fluid in hyperosmolar crisis with heart or kidney failure?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Usual first-hour rate / Small boluses with recheck after each / Slow fluid with early ICU and blood pressure drugs
- *It depends on:* blood pressure, lung crackles or ultrasound lines, urine output, heart pumping strength, usual dialysis, sodium level
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ADA: Hyperglycemic crises in adults
- *Documents:* [Hyperglycemic Crises in Adults With Diabetes: A Consensus Report](https://doi.org/10.2337/dci24-0032) (2024)
- <sub>`emerge-261`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Hypothermia</b> (3)</summary>

**Look for infection, low thyroid or drugs in an older person found cold indoors?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Rewarm with glucose and toxicology tests / Add cultures and early antibiotics / Add thyroid and cortisol tests with treatment if likely
- *It depends on:* failure to warm as expected, blood pressure, glucose, sedatives or alcohol, thyroid history, infection signs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`emerge-262`, checked by an AI acting as a specialist</sub>

**Keep giving shocks when a very cold heart stays in ventricular fibrillation, or rewarm first?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue standard shocks while rewarming / Pause shocks until warmer / Go straight to extracorporeal rewarming with compressions
- *It depends on:* core temperature, shocks already given, cause of cold, potassium, rewarming method, distance to extracorporeal support
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: Cardiac arrest in special circumstances; Wilderness Medical Society: Accidental hypothermia
- *Documents:* [Part 10: Adult and Pediatric Special Circumstances of Resuscitation: 2025 American Heart…](https://doi.org/10.1161/cir.0000000000001380) (2025); [Wilderness Medical Society Clinical Practice Guidelines for the Out-of-Hospital Evaluation and…](https://doi.org/10.1016/j.wem.2019.10.002) (2019)
- <sub>`emerge-263`, checked by an AI acting as a specialist</sub>

**Rewarm externally or refer for extracorporeal rewarming in severe hypothermia?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* External and warmed fluid rewarming / Extracorporeal rewarming / Stop resuscitation
- *It depends on:* core temperature, pulse and rhythm, blood pressure, potassium, asphyxia before cooling, distance to center
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AHA: Cardiac arrest in special circumstances, hypothermia; Wilderness Medical Society: Accidental hypothermia
- *Documents:* [Part 10: Adult and Pediatric Special Circumstances of Resuscitation: 2025 American Heart…](https://doi.org/10.1161/cir.0000000000001380) (2025); [Wilderness Medical Society Clinical Practice Guidelines for the Out-of-Hospital Evaluation and…](https://doi.org/10.1016/j.wem.2019.10.002) (2019)
- <sub>`emerge-069`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Imminent delivery</b> (4)</summary>

**Deliver in the emergency department or move a laboring patient to an obstetric unit?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Deliver here / Move to in-house labor unit / Transfer to another hospital
- *It depends on:* urge to push, cervical dilation, contraction frequency, previous births, distance to unit, weeks pregnant
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CMS: EMTALA; ACOG: Hospital-based triage of obstetric patients
- <sub>`emerge-070`, checked by an AI acting as a specialist</sub>

**Deliver a breech baby in the emergency department, or move for cesarean?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Hands-off delivery here with help for arms and head / Move now for cesarean / Slow contractions during transfer
- *It depends on:* how much of the baby is out, foot or bottom first, cord showing, weeks pregnant, minutes to operating room, skilled help
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SOGC: Vaginal breech birth
- <sub>`emerge-264`, checked by an AI acting as a specialist</sub>

**Keep warming and drying, or start mask breaths for a newborn not breathing after sudden birth?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Warm, dry and stimulate / Mask breaths / Mask breaths plus chest compressions if the heart rate stays very low
- *It depends on:* breathing and tone, heart rate, seconds since birth, weeks pregnant, meconium, mask size at hand
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/AAP: Neonatal resuscitation
- *Documents:* [Part 5: Neonatal Resuscitation: 2025 American Heart Association and American Academy of…](https://doi.org/10.1161/cir.0000000000001367) (2025)
- <sub>`emerge-265`, checked by an AI acting as a specialist</sub>

**Which step buys time when the cord comes out before the baby far from an operating room?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Lift baby's head by hand and go for cesarean / Add bladder filling and contraction-stopping drug for transfer / Deliver vaginally now
- *It depends on:* cord pulsation, fetal heart rate, how open the cervix is, baby's position, weeks pregnant, travel time
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`emerge-266`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Inconsolable crying infant</b> (3)</summary>

**Which tests for a crying infant whose full undressed exam looks normal?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Feed, soothe and re-examine without tests / Urine test and eye stain / Belly ultrasound / Head imaging and injury evaluation
- *It depends on:* age, fever or vomiting, crying length and pattern, bruises, eye redness, urine infection risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: Abusive head trauma in infants and children
- <sub>`emerge-267`, checked by an AI acting as a specialist</sub>

**Release a hair wrapped round a baby's toe with cream, by cutting or in surgery?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Unwrap or cut at the bedside / Hair-removal cream if skin is intact / Surgical release tonight
- *It depends on:* toe color and refill, depth in the skin, strand visible, broken skin, time present, toe or genital site
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`emerge-268`, checked by an AI acting as a specialist</sub>

**Send home an infant whose crying has stopped, or observe longer?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home with safe-soothing advice and next-day review / Observe through a feed and sleep / Admit
- *It depends on:* repeat exam, feeding, age under three months, caregiver exhaustion or fear of harm, vomiting, clinic access
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: Abusive head trauma in infants and children
- <sub>`emerge-269`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Inhaled object in a child</b> (2)</summary>

**Move an awake child with noisy breathing after choking, or bring the airway team to the child?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Keep upright and calm for airway team here / Move to operating room with airway team / Transfer to children's hospital with airway crew
- *It depends on:* stridor at rest, voice or cry, oxygen level, position of comfort, distance to scope, skilled crew
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: Pediatric transport; AHA: Pediatric basic life support
- <sub>`emerge-270`, checked by an AI acting as a specialist</sub>

**Which step next when back blows and thrusts fail and a choking child goes limp?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* CPR with mouth check before breaths / Laryngoscopy and forceps removal / Tube to push object past the windpipe fork / Front-of-neck airway
- *It depends on:* age, visible object, chest rise with mask breaths, pulse, laryngoscope and forceps at hand, staff skill
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: Pediatric basic life support
- *Documents:* [Part 6: Pediatric Basic Life Support: 2025 American Heart Association and American Academy of…](https://doi.org/10.1161/cir.0000000000001370) (2025)
- <sub>`emerge-271`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Interhospital transfer</b> (3)</summary>

**Repeat a CT that already came with a transferred patient?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Use the outside images with a fresh reading / Repeat all / Scan only the missing or changed part
- *It depends on:* image quality, images open on local system, hours since scan, change in condition, missing body part, kidney function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACS: trauma transfer imaging
- <sub>`emerge-436`, draft</sub>

**Is this transfer ready to leave the emergency department?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Leave now / Fix the missing step first / Ask for a higher-level crew / Hold and call the accepting doctor again
- *It depends on:* accepting doctor named, airway and blood pressure, crew skill, infusions, records and images sent, consent
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CMS: EMTALA transfers; ACEP: interfacility transfer
- <sub>`emerge-425`, draft</sub>

**Transfer now or stabilize further when the needed specialist is elsewhere?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Transfer now / Stabilize then transfer / Treat locally with remote advice
- *It depends on:* airway and blood pressure stability, time-critical diagnosis, distance, transport crew, accepting bed
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CMS: EMTALA; ACEP: Interfacility transfer
- <sub>`emerge-071`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Intravenous access</b> (1)</summary>

**Keep trying for a vein in a stable patient, or call for help?**

- *When:* Choose treatment · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Call someone trained in ultrasound access / One more try at a better site / Give treatment by mouth or injection
- *It depends on:* failed attempts, visible veins, drugs needed by vein, past hard access, kidney disease, patient distress
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ENA: difficult intravenous access; INS: infusion therapy standards
- <sub>`emerge-421`, draft</sub>

</details>

<details>
<summary><b>Intussusception</b> (1)</summary>

**Order bowel ultrasound in a young child with episodes of crying or unexplained drowsiness?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Ultrasound now / Observe and re-examine / Surgical consult without waiting for imaging
- *It depends on:* age, pain pattern, vomiting, blood in stool, abdominal mass, recent viral illness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: Vomiting in infants; AAP: Imaging of children in the emergency department
- <sub>`emerge-008`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Joint dislocation</b> (7)</summary>

**Order another view or CT for a locked shoulder when the front X-ray looks normal?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Side or armpit view X-ray / CT / Bedside ultrasound
- *It depends on:* seizure or electric shock, arm stuck turned inward, views already taken, age, hours since injury, nerve function
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: Acute shoulder pain
- *Documents:* [ACR Appropriateness Criteria® Acute Shoulder Pain: 2024 Update](https://doi.org/10.1016/j.jacr.2025.02.015) (2025)
- <sub>`emerge-272`, checked by an AI acting as a specialist</sub>

**Reduce a dislocated artificial hip in the emergency department, or call orthopedics first?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Reduce under sedation / Orthopedic reduction in the operating room / Reduce, then admit for revision planning
- *It depends on:* fracture around the implant, weeks since surgery, number of past dislocations, nerve function, sedation risk, implant type
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`emerge-273`, checked by an AI acting as a specialist</sub>

**Reduce a dislocated natural hip here, or move to the operating room or a trauma center?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Reduce under sedation now / Operating room reduction / Transfer when it cannot be reduced here
- *It depends on:* hours since injury, fracture of the thigh bone neck, nerve function, other injuries, sedation risk, team skill
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`emerge-274`, checked by an AI acting as a specialist</sub>

**Reduce a toddler's pulled elbow without an X-ray?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Reduce now / X-ray first / Splint and recheck next day after failed attempts
- *It depends on:* pull on the arm or a fall, swelling, bone tenderness, age, hand pulse and movement, hours since injury
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`emerge-275`, checked by an AI acting as a specialist</sub>

**Straighten a deformed ankle before X-ray?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Straighten and splint now / X-ray first when skin and pulse are safe / Cover, give antibiotics and go to surgery when open
- *It depends on:* tight or white skin, foot pulse, feeling, open wound, wait for X-ray, pain control
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`emerge-276`, checked by an AI acting as a specialist</sub>

**Try to reduce a dislocated shoulder without sedation or prior X-ray?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Reduce without sedation / Joint injection or nerve block first / X-ray first / Sedated reduction
- *It depends on:* first or repeat dislocation, injury mechanism, age, nerve or pulse deficit, muscle spasm, patient preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: Acute shoulder pain; ACEP: Procedural sedation and analgesia
- *Documents:* [ACR Appropriateness Criteria® Acute Shoulder Pain: 2024 Update](https://doi.org/10.1016/j.jacr.2025.02.015) (2025)
- <sub>`emerge-105`, checked by an AI acting as a specialist</sub>

**Discharge after an elbow dislocation is reduced, or keep for repeat checks?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Splint and early orthopedic visit / Observe with repeat pulse and nerve checks / CT angiography or orthopedic admission
- *It depends on:* wrist pulse, nerve function, stability on movement, fracture, forearm tightness, injury energy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`emerge-277`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Kidney infection</b> (5)</summary>

**Scan the kidneys now for a suspected kidney infection, or treat first?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* No scan / Ultrasound / CT with contrast / MRI if pregnant
- *It depends on:* diabetes or weak immunity, stone history, creatinine rise, pregnancy, shock, no response after about three days
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: Acute pyelonephritis
- *Documents:* [ACR Appropriateness Criteria® Acute Pyelonephritis: 2022 Update](https://doi.org/10.1016/j.jacr.2022.09.017) (2022)
- <sub>`emerge-278`, checked by an AI acting as a specialist</sub>

**Is fever with a urine infection in a man from the kidney or the prostate?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Short antibiotic course / Longer course that reaches the prostate / Drain retention and call urology
- *It depends on:* pelvic or rectal pain, tender prostate, slow stream or retention, flank pain, recent biopsy or catheter, blood pressure
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: Complicated urinary tract infection
- *Documents:* [Clinical Practice Guidelines by Infectious Diseases Society of America (IDSA): 2025 Guidelines…](https://doi.org/10.1093/cid/ciaf462) (2026)
- <sub>`emerge-279`, checked by an AI acting as a specialist</sub>

**Admit a pregnant patient with a kidney infection who looks well?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Admit for intravenous antibiotics / Observe through first doses, then tablets / Injected dose with next-day obstetric review
- *It depends on:* weeks pregnant, vomiting, breathing rate and oxygen level, contractions, past preterm birth, ability to return daily
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: Urinary tract infection in pregnancy
- *Documents:* [Urinary Tract Infections in Pregnant Individuals](https://doi.org/10.1097/aog.0000000000005269) (2023)
- <sub>`emerge-280`, checked by an AI acting as a specialist</sub>

**Treat a kidney infection at home, in observation or in hospital?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home on tablets / First injected dose, observe then home / Admit for intravenous treatment
- *It depends on:* blood pressure and heart rate, vomiting, diabetes or weak immunity, single kidney or stent, past resistant organism, home support
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: Complicated urinary tract infection
- <sub>`emerge-281`, checked by an AI acting as a specialist</sub>

**Cover an old resistant urine organism in the first antibiotic dose?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Carbapenem now / Other drug matched to the old culture / Usual first choice with early culture review
- *It depends on:* sepsis signs, months since that culture, organism and sensitivities, recent antibiotics, allergy, local resistance
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: Complicated urinary tract infection
- *Documents:* [Clinical Practice Guidelines by Infectious Diseases Society of America: 2025 Guideline on…](https://doi.org/10.1093/cid/ciaf460) (2026)
- <sub>`emerge-282`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Kidney stone</b> (2)</summary>

**Use ultrasound rather than CT for suspected kidney stone pain?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Bedside or formal ultrasound / Low-dose CT / No imaging now
- *It depends on:* age, prior stones, fever, pregnancy, single kidney, aneurysm risk
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACR: Acute onset flank pain; AUA: Surgical management of stones
- *Documents:* [ACR Appropriateness Criteria® Acute Onset Flank Pain-Suspicion of Stone Disease (Urolithiasis)](https://doi.org/10.1016/j.jacr.2023.08.020) (2023); [Surgical Management of Kidney and Ureteral Stones: AUA Guideline (2026) Part I: Evaluation and…](https://doi.org/10.1097/ju.0000000000004842) (2026)
- *Also faced in:* [Urology](urology.md)
- <sub>`emerge-072`, checked by an AI acting as a specialist</sub>

**Call urology for urgent drainage when a blocking stone comes with possible infection?**

- *When:* Choose treatment · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Emergency drainage with antibiotics / Antibiotics and urgent urology review / Admit and observe with repeat tests
- *It depends on:* fever, urinalysis, blood pressure and lactate, stone size and kidney swelling on imaging, single kidney, immune status or pregnancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AUA: Surgical management of stones
- *Documents:* [Surgical Management of Kidney and Ureteral Stones: AUA Guideline (2026) Part I: Evaluation and…](https://doi.org/10.1097/ju.0000000000004842) (2026)
- <sub>`emerge-009`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Knee dislocation</b> (1)</summary>

**Order CT angiography when pulses are normal after a dislocated knee is reduced?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Repeat pulse checks in hospital / CT angiography / Vascular surgery without imaging
- *It depends on:* ankle to arm pressure ratio, pulse exam, nerve deficit, injury energy, body weight, time since injury
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- *Also faced in:* [Orthopedics and sports medicine](orthopedics-and-sports-medicine.md)
- <sub>`emerge-010`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Knocked-out tooth</b> (1)</summary>

**Replant a knocked-out tooth in the emergency department?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Replant and splint now / Store tooth and send to dentist / Do not replant
- *It depends on:* baby or adult tooth, time out of mouth, storage liquid, root damage, socket fracture, inhalation risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAPD: Acute dental trauma; AAE: Traumatic dental injuries
- *Documents:* [Recommended Guidelines of the American Association of Endodontists for the Treatment of…](https://doi.org/10.1016/j.joen.2026.04.002) (2026); [International Association of Dental Traumatology guidelines for the management of traumatic…](https://doi.org/10.1111/edt.12573) (2020)
- <sub>`emerge-073`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Late pregnancy bleeding</b> (1)</summary>

**Get an ultrasound first or move straight to delivery care for bleeding in late pregnancy?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Ultrasound with no digital exam until placenta located / Observe with fetal monitoring / Immediate obstetric transfer or delivery
- *It depends on:* placenta location on prior scan, blood loss, pain and uterine firmness, blood pressure, fetal heart rate, weeks pregnant
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SOGC: Placenta previa; ACR: Second and third trimester vaginal bleeding
- <sub>`emerge-074`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Leaving against advice</b> (1)</summary>

**Can this patient refuse care and leave despite a serious possible diagnosis?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Respect refusal with safety plan / Reassess when sober / Hold under local law
- *It depends on:* understanding, reasoning, intoxication, cognitive impairment, suicide risk, language barrier
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ACEP: Informed refusal; CMS: EMTALA
- <sub>`emerge-075`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Limb fracture</b> (4)</summary>

**Treat as fractured when the X-ray looks normal but the bone is tender?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Splint and repeat imaging / CT or MRI now / Treat as sprain
- *It depends on:* tenderness site, mechanism, growth plate age, X-ray views, function, osteoporosis
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: Acute hand and wrist trauma; ACR: Acute hip pain
- *Documents:* [ACR Appropriateness Criteria® Acute Hip Pain: 2024 Update](https://doi.org/10.1016/j.jacr.2025.02.039) (2025); [ACR Appropriateness Criteria® Acute Hand and Wrist Trauma](https://doi.org/10.1016/j.jacr.2019.02.029) (2019)
- <sub>`emerge-076`, checked by an AI acting as a specialist</sub>

**Reduce a displaced wrist fracture in a frail older adult, or splint it as it lies?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Reduce under local block and splint / Splint without reduction / Same-day orthopedic review
- *It depends on:* function before injury, numb thumb or fingers, tight skin, degree of displacement, bleeding and sedation risk, patient goals
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAOS: Distal radius fractures; ASSH: Distal radius fractures
- *Documents:* [American Academy of Orthopaedic Surgeons/American Society for Surgery of the Hand Clinical…](https://doi.org/10.5435/jaaos-d-21-00719) (2022)
- <sub>`emerge-283`, checked by an AI acting as a specialist</sub>

**Set a child's bent forearm or wrist fracture tonight, or splint it and let it remodel?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Reduce under sedation or block / Splint and orthopedic clinic within days / Operating room
- *It depends on:* age, degree of bend, distance from growth plate, nerve or pulse deficit, open skin, sedation risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`emerge-284`, checked by an AI acting as a specialist</sub>

**Send a child with a buckle fracture of the wrist home in a removable splint without clinic visits?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Removable splint or bandage and advice / Cast and clinic / Orthopedic review for a full break
- *It depends on:* both bone edges intact, age, tenderness site, pain, abuse concern, parent confidence
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- *Also faced in:* [Orthopedics and sports medicine](orthopedics-and-sports-medicine.md)
- <sub>`emerge-285`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Limping child</b> (1)</summary>

**Aspirate the hip or observe when a limping child might have a joint infection?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Observe with next-day recheck / Hip ultrasound and aspiration / MRI and orthopedic consult
- *It depends on:* fever, weight bearing, inflammatory markers and white cell count, hip ultrasound fluid, age, Lyme disease exposure
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* PIDS/IDSA: Acute bacterial arthritis in children; ACR: Acutely limping child
- *Documents:* [Clinical Practice Guideline by the Pediatric Infectious Diseases Society (PIDS) and the…](https://doi.org/10.1093/jpids/piad089) (2024)
- *Also faced in:* [Orthopedics and sports medicine](orthopedics-and-sports-medicine.md)
- <sub>`emerge-011`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Low blood sugar</b> (1)</summary>

**Observe overnight or discharge once glucose recovers after a severe low?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Discharge after a meal / Observe with serial glucose / Admit
- *It depends on:* sulfonylurea or long-acting insulin use, kidney function, age, food intake, cause found, home supervision
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: Standards of care, hypoglycemia; Endocrine Society: Management of hypoglycemia in diabetes
- <sub>`emerge-077`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Low potassium or magnesium</b> (3)</summary>

**Which tests for repeated low potassium with no clear cause?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Urine potassium and acid-base tests / Aldosterone and renin tests / Thyroid tests / Stop the likely drug and retest
- *It depends on:* blood pressure, acid-base result, diuretic or laxative use, vomiting or diarrhea, family history, weakness attacks
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Endocrine Society: Primary aldosteronism
- <sub>`emerge-286`, checked by an AI acting as a specialist</sub>

**Give magnesium alongside potassium before the magnesium result is back?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Give both now / Potassium now, magnesium when the result is back / Potassium by mouth only when mild
- *It depends on:* potassium level, QT interval or rhythm change, alcohol or diuretic use, diarrhea, kidney function
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`emerge-287`, checked by an AI acting as a specialist</sub>

**Replace low potassium by mouth, by arm vein or through a central line?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* By mouth / Arm vein on a monitor / By mouth and vein together / Central line in a high-care area
- *It depends on:* potassium level, ECG change or weakness, vomiting, kidney function, digoxin use, bed with a monitor
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: potassium chloride injection label
- <sub>`emerge-288`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Low sodium</b> (2)</summary>

**Give concentrated saline for low sodium with confusion or a seizure?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Concentrated saline bolus / Fluid restriction and workup / Isotonic saline
- *It depends on:* symptom severity, sodium level, speed of onset, fluid status, liver disease or alcohol use, other causes of confusion
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* US expert panel: Hyponatremia evaluation and treatment
- *Documents:* [Diagnosis, evaluation, and treatment of hyponatremia: expert panel recommendations](https://doi.org/10.1016/j.amjmed.2013.07.006) (2013)
- *Also faced in:* [Endocrinology and diabetes](endocrinology-and-diabetes.md), [Nephrology](nephrology.md)
- <sub>`emerge-078`, checked by an AI acting as a specialist</sub>

**Actively re-lower sodium when it has risen faster than planned in the emergency department?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stop sodium and recheck / Give free water with or without desmopressin / Continue current plan
- *It depends on:* size and speed of rise, starting sodium, alcohol use, malnutrition, low potassium, urine output
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* US expert panel: Hyponatremia evaluation and treatment
- *Documents:* [Diagnosis, evaluation, and treatment of hyponatremia: expert panel recommendations](https://doi.org/10.1016/j.amjmed.2013.07.006) (2013)
- <sub>`emerge-079`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Lower GI bleeding</b> (1)</summary>

**Order CT angiography or plan colonoscopy for heavy rectal bleeding?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* CT angiography now / Upper endoscopy first / Inpatient colonoscopy / Outpatient follow-up
- *It depends on:* blood pressure, ongoing bleeding, kidney function, anticoagulant use, possible upper source, recent polyp removal
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACG: Lower gastrointestinal bleeding; ACR: Lower gastrointestinal tract bleeding
- *Documents:* [Management of Patients With Acute Lower Gastrointestinal Bleeding: An Updated ACG Guideline](https://doi.org/10.14309/ajg.0000000000002130) (2023)
- *Also faced in:* [Gastroenterology and liver](gastroenterology-and-liver.md), [Radiology](radiology.md)
- <sub>`emerge-080`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Major trauma</b> (7)</summary>

**Call the full trauma team for an older adult after a low fall with near-normal vital signs?**

- *When:* Triage · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Full trauma team / Limited team with early senior review / Emergency physician review with early CT
- *It depends on:* usual and current blood pressure, pulse, blood thinner, alertness, suspected injuries, frailty
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACS: Geriatric trauma management; ACS: Field triage of injured patients
- *Documents:* [Best Practices Guidelines: Geriatric Trauma Management](https://ww2.facs.org/media/ubyj2ubl/best-practices-guidelines-geriatric-trauma.pdf) (2023); [Geriatric trauma triage: A Western Trauma Association critical decisions algorithm](https://doi.org/10.1097/ta.0000000000005181) (2026)
- *Also faced in:* [General surgery and trauma](general-surgery-and-trauma.md)
- <sub>`emerge-289`, checked by an AI acting as a specialist</sub>

**Put a neck collar on this injured person before transport?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Collar with limited movement / Stretcher and self-protection without a collar / Support in the position found
- *It depends on:* neurologic signs, neck pain, alertness, penetrating wound, agitation or airway trouble, stiff fused spine
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NAEMSP: Spinal cord injury care; ACS: Spinal motion restriction
- *Documents:* [Prehospital Trauma Compendium: Prehospital Management of Spinal Cord Injuries - A NAEMSP…](https://doi.org/10.1080/10903127.2025.2541258) (2025)
- <sub>`emerge-290`, checked by an AI acting as a specialist</sub>

**Stand the trauma team down after the first survey?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stand all down / Keep a smaller team / Keep the full team until scans are read
- *It depends on:* vital signs, injuries found, scans pending, age and blood thinners, mechanism, other patients waiting
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACS: trauma team activation
- <sub>`emerge-431`, draft</sub>

**Order whole-body CT or targeted imaging after blunt trauma?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Whole-body CT / Targeted CT / X-ray and observation / Operating room without CT
- *It depends on:* mechanism, blood pressure, exam reliability, age, pregnancy, bedside ultrasound
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: Major blunt trauma; ACS: Imaging in trauma
- *Documents:* [ACR Appropriateness Criteria® Major Blunt Trauma: Update 2025](https://doi.org/10.1016/j.jacr.2026.01.030) (2026)
- <sub>`emerge-129`, checked by an AI acting as a specialist</sub>

**Apply a pelvic binder before imaging after a high-energy crash with low blood pressure?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Binder now before any imaging / Pelvis X-ray first when pressure is stable / No binder when the pattern suggests an isolated hip fracture
- *It depends on:* blood pressure, pelvic pain or instability, mechanism, leg length or rotation, bedside ultrasound, age
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACS: Trauma initial assessment; WTA: Pelvic fracture
- <sub>`emerge-291`, checked by an AI acting as a specialist</sub>

**Give tranexamic acid to a bleeding trauma patient before hospital or on arrival?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Give now after lifesaving steps / Give on arrival if still bleeding / Withhold when more than three hours have passed
- *It depends on:* hours since injury, blood pressure and pulse, suspected bleeding site, head injury, clot history, transport time
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NAEMSP/ACEP/ACS: Tranexamic acid in trauma; AAST/ACS: Damage-control resuscitation
- *Documents:* [American Association for the Surgery of Trauma/American College of Surgeons Committee on…](https://doi.org/10.1097/ta.0000000000004088) (2024)
- <sub>`emerge-292`, checked by an AI acting as a specialist</sub>

**Send home after a high-energy crash when all scans are clean?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home after repeat exam / Observe several hours / Admit
- *It depends on:* repeat head-to-toe exam, belly wall bruising, alcohol or drugs, pain control, walking, age and support
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACS: Trauma initial assessment; EAST: Blunt abdominal trauma evaluation
- *Also faced in:* [General surgery and trauma](general-surgery-and-trauma.md)
- <sub>`emerge-293`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Medical clearance before psychiatric care</b> (3)</summary>

**Accept new psychosis in an older adult as psychiatric, or search for a medical cause first?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Delirium workup with drug review, blood tests and head imaging / Add EEG or lumbar puncture / Psychiatric referral after focused exam
- *It depends on:* speed of onset, attention and alertness, drug changes, fever, focal signs, seeing things rather than hearing voices
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACEP: Adult psychiatric patient; ACEP: Geriatric emergency department care
- *Documents:* [Clinical Policy: Critical Issues in the Diagnosis and Management of the Adult Psychiatric…](https://doi.org/10.1016/j.annemergmed.2017.01.036) (2017)
- <sub>`emerge-294`, checked by an AI acting as a specialist</sub>

**Order more tests because the psychiatric hospital asks for them before accepting?**

- *When:* Hand over and follow up · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Doctor-to-doctor call before testing / Order tests only if they change care / Do tests while transfer goes ahead
- *It depends on:* history and exam findings, first or known illness, medical care at receiving unit, drug levels needed, delay caused
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACEP: Adult psychiatric patient
- *Documents:* ['Medical Clearance' of Patients With Acute Mental Health Needs in the Emergency Department: A…](https://pubmed.ncbi.nlm.nih.gov/31978283/) (2019); [Clinical Policy: Critical Issues in the Diagnosis and Management of the Adult Psychiatric…](https://doi.org/10.1016/j.annemergmed.2017.01.036) (2017)
- <sub>`emerge-295`, checked by an AI acting as a specialist</sub>

**Stop a psychiatric transfer for a fast pulse, fever or high blood pressure that persists?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Hold and investigate / Treat withdrawal or pain, then recheck / Transfer with a monitoring plan
- *It depends on:* temperature, alcohol or drug withdrawal, antipsychotic with stiffness, overdose, pain or fear, usual blood pressure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACEP: Adult psychiatric patient
- <sub>`emerge-296`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Middle ear infection</b> (1)</summary>

**Give antibiotics now or watch and wait for a child's middle ear infection?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Antibiotics now / Delayed prescription / Observe with pain relief
- *It depends on:* age, one or both ears, ear drainage, fever, pain severity, follow-up access
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: Acute otitis media; CDC: Outpatient antibiotic stewardship
- *Documents:* [The diagnosis and management of acute otitis media](https://doi.org/10.1542/peds.2012-3488) (2013)
- <sub>`emerge-081`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Minor head injury</b> (7)</summary>

**Does this adult with a minor head injury need a CT?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Head CT / Observe / Discharge with advice
- *It depends on:* age, coma score, vomiting or seizure, memory loss, signs of skull fracture, blood thinners
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACEP: Mild traumatic brain injury
- *Documents:* [Clinical Policy: Critical Issues in the Management of Adult Patients Presenting to the…](https://doi.org/10.1016/j.annemergmed.2023.01.014) (2023)
- <sub>`emerge-012`, checked by an AI acting as a specialist</sub>

**Scan again when headache or confusion worsens days after a normal head CT?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Repeat head CT / MRI or neck vessel imaging / Concussion care without imaging
- *It depends on:* days since injury, blood thinner, vomiting, neurologic change, age, neck pain
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: Head trauma; ACEP: Mild traumatic brain injury
- *Documents:* [ACR Appropriateness Criteria® Head Trauma: 2021 Update](https://doi.org/10.1016/j.jacr.2021.01.006) (2021)
- <sub>`emerge-297`, checked by an AI acting as a specialist</sub>

**Scan an intoxicated person with a head injury now, or watch until sober?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Head CT now / Hourly checks, then decide when sober / Head and neck CT together
- *It depends on:* coma score trend, signs of skull fracture, vomiting, blood thinner or liver disease, age, time since last drink
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACEP: Mild traumatic brain injury
- *Documents:* [Clinical Policy: Critical Issues in the Management of Adult Patients Presenting to the…](https://doi.org/10.1016/j.annemergmed.2023.01.014) (2023)
- <sub>`emerge-298`, checked by an AI acting as a specialist</sub>

**Scan or observe a young child after a fall with a normal exam?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Discharge without CT / Observe several hours / Head CT
- *It depends on:* age, fall height, loss of consciousness, vomiting, scalp swelling, parent report of behavior
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* CDC: Pediatric mild traumatic brain injury; PECARN: Pediatric head injury rule
- *Documents:* [Centers for Disease Control and Prevention Guideline on the Diagnosis and Management of Mild…](https://doi.org/10.1001/jamapediatrics.2018.2853) (2018)
- <sub>`emerge-082`, checked by an AI acting as a specialist</sub>

**Use a blood test for brain proteins to decide on head CT in an adult with a mild injury?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Blood test, then CT if raised / CT directly / Clinical rule without the blood test
- *It depends on:* hours since injury, coma score, age, clinical rule result, blood thinner, neurologic signs
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* DoD: Brain injury blood test; ACEP: Mild traumatic brain injury
- *Documents:* [Analyzer TBI Test Information Sheet](https://health.mil/Reference-Center/Technical-Documents/2025/07/24/Analyzer-TBI-Test-Information-Sheet) (2025)
- <sub>`emerge-299`, checked by an AI acting as a specialist</sub>

**Book early concussion clinic for a child when lasting symptoms look likely?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Advice and family doctor review / Concussion clinic within two weeks / Phone check at one week, then decide
- *It depends on:* age and sex, past concussion with long symptoms, migraine history, headache, slow answers, balance test
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* CDC: Pediatric mild traumatic brain injury
- *Documents:* [Centers for Disease Control and Prevention Guideline on the Diagnosis and Management of Mild…](https://doi.org/10.1001/jamapediatrics.2018.2853) (2018)
- *Also faced in:* [Rehabilitation medicine](rehabilitation-medicine.md)
- <sub>`emerge-388`, draft</sub>

**Observe or repeat CT after a normal first scan in a patient on an anticoagulant?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Discharge with return advice / Observe / Repeat head CT
- *It depends on:* blood thinner type and INR, antiplatelet use, age, injury mechanism, symptoms and neurologic exam, home supervision
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACEP: Mild traumatic brain injury
- *Documents:* [Clinical Policy: Critical Issues in the Management of Adult Patients Presenting to the…](https://doi.org/10.1016/j.annemergmed.2023.01.014) (2023)
- <sub>`emerge-083`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Narrow complex tachycardia</b> (4)</summary>

**Is a fixed regular rate near 150 in a sick adult sinus rhythm, flutter or another arrhythmia?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Treat fever, bleeding, pain or sepsis / Vagal maneuver or adenosine to unmask flutter / Synchronized cardioversion if the rhythm is causing shock
- *It depends on:* rate variation over time, P or flutter waves, fever or bleeding, oxygen level, blood pressure, old ECG
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA/HRS: Supraventricular tachycardia
- *Documents:* [2015 ACC/AHA/HRS Guideline for the Management of Adult Patients With Supraventricular…](https://doi.org/10.1161/cir.0000000000000311) (2016)
- <sub>`emerge-300`, checked by an AI acting as a specialist</sub>

**Is a very fast heart rate in an infant sinus rhythm or supraventricular tachycardia?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Treat fever, fluid loss or pain / Ice to the face / Adenosine / Synchronized cardioversion
- *It depends on:* rate for age, beat-to-beat variation, visible P waves, sudden or gradual onset, fever or fluid loss, perfusion
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/AAP: Pediatric advanced life support
- *Documents:* [Part 8: Pediatric Advanced Life Support: 2025 American Heart Association and American Academy…](https://doi.org/10.1161/cir.0000000000001368) (2025)
- *Also faced in:* [Pediatrics and newborn care](pediatrics-and-newborn-care.md)
- <sub>`emerge-301`, checked by an AI acting as a specialist</sub>

**Try a modified Valsalva, adenosine or an electric shock first for a narrow fast regular rhythm?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Modified Valsalva first / Adenosine / Synchronized cardioversion
- *It depends on:* blood pressure and mental state, chest pain or lung edema, rhythm regularity, earlier response to adenosine, severe wheeze, vein access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA/HRS: Supraventricular tachycardia; AHA: Adult advanced life support
- *Documents:* [2015 ACC/AHA/HRS Guideline for the Management of Adult Patients With Supraventricular…](https://doi.org/10.1161/cir.0000000000000311) (2016)
- <sub>`emerge-302`, checked by an AI acting as a specialist</sub>

**Which drug next when a narrow fast regular rhythm returns or persists after adenosine?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Repeat adenosine through a better vein / Calcium channel blocker / Beta-blocker / Synchronized cardioversion
- *It depends on:* blood pressure, heart function, rhythm seen during adenosine, injection site and speed, beta-blocker or calcium channel blocker taken today, earlier ECG
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA/HRS: Supraventricular tachycardia
- *Documents:* [2015 ACC/AHA/HRS Guideline for the Management of Adult Patients With Supraventricular…](https://doi.org/10.1161/cir.0000000000000311) (2016)
- <sub>`emerge-303`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Neck injury</b> (2)</summary>

**Clear the neck on examination alone or order CT in an older adult after a low fall?**

- *When:* Choose tests · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Clear clinically / Neck CT / Neck CT then MRI for neurologic signs
- *It depends on:* age, midline tenderness, neurologic signs, alertness, distracting injury, stiff or fused spine
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACR: Acute spinal trauma; Ottawa Hospital Research Institute: Canadian C-spine rule
- *Documents:* [ACR Appropriateness Criteria® Acute Spinal Trauma: 2024 Update](https://doi.org/10.1016/j.jacr.2025.02.013) (2025)
- <sub>`emerge-084`, checked by an AI acting as a specialist</sub>

**Image the neck of a child after a crash or fall, or clear it by examination?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Clear without imaging / Neck X-ray / Neck CT / Neck MRI for neurologic signs or lasting concern after X-ray or CT, neck protected meanwhile
- *It depends on:* alertness, neurologic signs, neck pain or midline tenderness, major head or body injury, breathing or circulation problem, age
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACR: Suspected spine trauma in children; PECARN: cervical spine injury prediction rule
- *Documents:* [PECARN prediction rule for cervical spine imaging of children presenting to the emergency…](https://doi.org/10.1016/S2352-4642%2824%2900104-4) (2024)
- <sub>`emerge-391`, draft</sub>

</details>

<details>
<summary><b>Necrotizing infection</b> (1)</summary>

**Call for surgical exploration when pain is severe but the skin looks nearly normal?**

- *When:* Diagnose · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Surgical exploration now / CT while surgeon is called / Mark margins and re-examine
- *It depends on:* pain out of proportion, spread rate, shock, lactate and sodium, gas on imaging, diabetes
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* IDSA: Skin and soft tissue infections; ACR: Soft tissue infection imaging
- *Documents:* [Practice Guidelines for the Diagnosis and Management of Skin and Soft Tissue Infections](https://academic.oup.com/cid/article/59/2/e10/2895845) (2014)
- <sub>`emerge-085`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Nosebleed</b> (1)</summary>

**Pack the nose or keep trying pressure, cautery and topical medicine?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Further pressure and topical medicine / Cautery / Nasal packing / Specialist or artery procedure
- *It depends on:* visible bleeding site, bleeding duration, anticoagulant use, blood pressure, bleeding disorder, prior packing
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO-HNS: Nosebleed
- *Documents:* [Clinical Practice Guideline: Nosebleed (Epistaxis)](https://doi.org/10.1177/0194599819890327) (2020)
- <sub>`emerge-086`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Object in nose or ear</b> (2)</summary>

**Try to remove a button battery from a child's nose or ear here, or send to a specialist now?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* One attempt here at once under direct view / Sedate and remove here / Immediate specialist transfer
- *It depends on:* battery visible, time in place, discharge or bleeding, swelling, cooperation, distance to specialist
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* National Capital Poison Center: Button battery ingestion
- <sub>`emerge-304`, checked by an AI acting as a specialist</sub>

**Which removal method first for an object in a young child's nose or ear?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Parent's blown breath or suction / Hook, forceps or balloon catheter / Water rinse of the ear / Sedated removal or specialist clinic
- *It depends on:* object shape and material, how deep, eardrum intact, bleeding or swelling, earlier attempts, cooperation
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`emerge-305`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Observation unit</b> (2)</summary>

**Use observation or full admission for a patient who needs more hours of care?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Observation unit / Inpatient admission / Home with next-day visit
- *It depends on:* single clear question to answer, expected hours, vital sign stability, nursing needs, age and walking, other active illnesses
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACEP: Observation medicine; CMS: Two-midnight rule
- <sub>`emerge-306`, checked by an AI acting as a specialist</sub>

**Convert to admission when an observation patient has not met the goal by the time limit?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Admit / Extend a few hours with a set endpoint / Discharge with next-day follow-up
- *It depends on:* goal set at entry, symptom trend, test still pending, new problem, oxygen or drip need, home support
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACEP: Observation medicine; CMS: Two-midnight rule
- <sub>`emerge-307`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Opioid overdose</b> (1)</summary>

**Discharge, keep observing or start an infusion after a person wakes with naloxone?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Discharge with take-home naloxone / Observe longer / Naloxone infusion and admission
- *It depends on:* opioid type and duration, repeat sedation, oxygen level, breathing rate, alcohol or sedatives such as medetomidine, safe company at home
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACEP: Opioids; ACMT: Naloxone and opioid toxicity
- *Also faced in:* [Toxicology and poisoning](toxicology-and-poisoning.md)
- <sub>`emerge-130`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Opioid use disorder</b> (1)</summary>

**Start buprenorphine in the emergency department?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start in department / Prescribe home start / Give long-acting injection / Refer without starting
- *It depends on:* withdrawal severity, last opioid and type, methadone use, pregnancy, patient readiness, follow-up access
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACEP: Opioids; ASAM: Opioid use disorder treatment
- *Documents:* [Clinical Policy: Critical Issues Related to Opioids in Adult Patients Presenting to the…](https://doi.org/10.1016/j.annemergmed.2020.06.049) (2020)
- <sub>`emerge-131`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Pain at triage</b> (1)</summary>

**Give pain relief by triage protocol now, or wait until a doctor has seen the patient?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Give protocol tablets now / Use ice, splint and position / Ask a doctor for a stronger drug now
- *It depends on:* pain score, allergy, kidney disease, bleeding risk, possible surgery, medicines already taken
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ENA: nurse-initiated pain protocols; ACEP: acute pain management
- <sub>`emerge-408`, draft</sub>

</details>

<details>
<summary><b>Pain relief at discharge</b> (1)</summary>

**Send an adult home with a short opioid supply for a fracture or other acute pain?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No opioid, other pain relief only / A few days' supply with safe storage advice / Nerve block or splint, then review
- *It depends on:* injury and expected pain days, kidney or ulcer disease, past opioid or alcohol problem, sedatives taken, sleep apnea, children at home
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACEP: Opioids; CDC: Opioid prescribing for pain
- *Documents:* [Clinical Policy: Critical Issues Related to Opioids in Adult Patients Presenting to the…](https://doi.org/10.1016/j.annemergmed.2020.06.049) (2020)
- <sub>`emerge-397`, draft</sub>

</details>

<details>
<summary><b>Patient who walked out</b> (1)</summary>

**Which step when a patient walks out mid-treatment without telling anyone?**

- *When:* Choose treatment · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Search the site with security / Phone the patient and family / Ask police for a welfare check
- *It depends on:* suicide risk or legal hold, confusion, line still in the arm, pending results, phone contact, weather and transport
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ACEP: patients who leave before care is complete
- <sub>`emerge-423`, draft</sub>

</details>

<details>
<summary><b>Pharmacist order review</b> (1)</summary>

**Which emergency drug orders should the pharmacist check before the rest?**

- *When:* Dose and deliver · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* High-risk drug first / Time-critical order first / Child or kidney patient first
- *It depends on:* drug risk class, patient age and weight, kidney function, allergy record, time-critical need, interaction alerts
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASHP: emergency medicine pharmacist services; ISMP: high-alert medications
- <sub>`emerge-403`, draft</sub>

</details>

<details>
<summary><b>Pneumothorax</b> (2)</summary>

**Is this dark lung edge on a portable chest X-ray a collapsed lung or an artifact?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Treat as pneumothorax / Lung ultrasound or CT / Repeat X-ray
- *It depends on:* symptoms, lung ultrasound, skin fold pattern, ventilation status, recent procedure
- *AI:* ● recommends. Today: authorized product, such as GE HealthCare Critical Care Suite
- *Guidance to check:* ACR: Acute respiratory illness imaging
- *Documents:* [K223491 Critical Care Suite with Pneumothorax Detection AI Algorithm, Critical Care Suite 2.1](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfPMN/pmn.cfm?ID=K223491) (2023)
- <sub>`emerge-087`, checked by an AI acting as a specialist</sub>

**Observe, aspirate or drain a first spontaneous pneumothorax in a stable patient?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Observe without drainage / Needle aspiration / Ambulatory valve device / Small-bore chest tube
- *It depends on:* breathlessness, size, oxygen level, underlying lung disease, follow-up access
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CHEST: Spontaneous pneumothorax management
- *Also faced in:* [Pulmonology and sleep](pulmonology-and-sleep.md)
- <sub>`emerge-013`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Police requests</b> (1)</summary>

**Draw blood from a patient when police ask for it?**

- *When:* Triage · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Draw with consent or a valid order / Decline and record why / Call the supervisor or hospital lawyer
- *It depends on:* patient consent, warrant or court order, awake or not, medical need for blood, state law, effect on care
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ACEP: law enforcement in the emergency department
- <sub>`emerge-430`, draft</sub>

</details>

<details>
<summary><b>Possible abuse</b> (1)</summary>

**Does this injury in a child or dependent older adult warrant a protective services report?**

- *When:* Diagnose · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Report and keep safe / Specialist abuse evaluation first / Document and no report
- *It depends on:* injury pattern, developmental or functional ability, story consistency, delay in care, past visits, home safety
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: Suspected child physical abuse; ACEP: Geriatric emergency department care
- *Documents:* [The evaluation of suspected child physical abuse](https://doi.org/10.1542/peds.2015-0356) (2015)
- <sub>`emerge-088`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Postpartum hemorrhage</b> (1)</summary>

**Which step next when bleeding continues after the first uterus-contracting drug in an emergency birth?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Second uterotonic and tranexamic acid / Uterine balloon or vacuum device / Massive transfusion and operating room
- *It depends on:* measured blood loss, uterine tone, retained placenta, vaginal tears, blood pressure, clotting tests
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: Postpartum hemorrhage; SOGC: Postpartum hemorrhage
- *Documents:* [ACOG Clinical Practice Update: Use of Nonsurgical Hemorrhage-Control Devices for Postpartum…](https://doi.org/10.1097/aog.0000000000006024) (2025); [Guideline No. 431: Postpartum Hemorrhage and Hemorrhagic Shock](https://doi.org/10.1016/j.jogc.2022.10.002) (2022)
- <sub>`emerge-089`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Preeclampsia</b> (1)</summary>

**Start magnesium for headache and high blood pressure in late pregnancy or after birth?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Magnesium and blood pressure treatment now / Blood pressure treatment and obstetric review / Seek another cause
- *It depends on:* blood pressure, headache or visual symptoms, weeks pregnant or days since birth, platelets and liver tests, kidney function, reflexes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: Gestational hypertension and preeclampsia; SOGC: Hypertensive disorders of pregnancy
- *Documents:* [Gestational Hypertension and Preeclampsia: ACOG Practice Bulletin, Number 222](https://doi.org/10.1097/aog.0000000000003891) (2020)
- <sub>`emerge-090`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Pregnancy and scans</b> (1)</summary>

**Scan now, or wait for the pregnancy test result first?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Scan now / Wait for the result / Use ultrasound first
- *It depends on:* age and chance of pregnancy, danger of the suspected illness, body part scanned, minutes to result, other scan options
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: imaging of pregnant or potentially pregnant patients
- <sub>`emerge-418`, draft</sub>

</details>

<details>
<summary><b>Procedural sedation</b> (6)</summary>

**Go ahead, wait or change the plan when an urgent sedation patient has just eaten?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Sedate now / Nerve block or lighter sedation / Wait / Breathing tube in the operating room
- *It depends on:* limb or life at risk, last meal, GLP-1 drug use, vomiting or bowel blockage, airway risk, depth of sedation needed
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACEP: Unscheduled procedural sedation
- *Documents:* [Unscheduled Procedural Sedation Multidisciplinary Delphi Consensus Guidelines, Part 2:…](https://www.acmt.net/wp-content/uploads/2026/08/Part-2-Unscheduled-Procedural-Sedation.pdf) (2026)
- <sub>`emerge-308`, checked by an AI acting as a specialist</sub>

**Which method for a frightened child who needs stitches or a bone set?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Numbing gel with distraction / Nasal pain relief or sedative / Nitrous oxide / Ketamine
- *It depends on:* age, pain and length of procedure, distress, sleep apnea or airway problem, vein access, parent wishes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACEP: Unscheduled procedural sedation; AAP: Sedation of children for procedures
- *Documents:* [Unscheduled Procedural Sedation Multidisciplinary Delphi Consensus Guidelines, Part 2:…](https://www.acmt.net/wp-content/uploads/2026/08/Part-2-Unscheduled-Procedural-Sedation.pdf) (2026)
- <sub>`emerge-309`, checked by an AI acting as a specialist</sub>

**Proceed with sedation in the emergency department or move to the operating room?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Sedate here / Regional block instead / Operating room anesthesia
- *It depends on:* airway anatomy, other illnesses, urgency, sedation depth needed, age and frailty, trained staff
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACEP: Unscheduled procedural sedation; ASA: Moderate procedural sedation
- *Documents:* [Unscheduled Procedural Sedation Multidisciplinary Delphi Consensus Guidelines, Part 2:…](https://www.acmt.net/wp-content/uploads/2026/08/Part-2-Unscheduled-Procedural-Sedation.pdf) (2026)
- <sub>`emerge-091`, checked by an AI acting as a specialist</sub>

**Which sedative for an adult having a short painful procedure in the department?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Propofol with an opioid / Ketamine / Propofol with ketamine / Etomidate
- *It depends on:* blood pressure, expected pain and length, muscle relaxation needed, heart and lung disease, age and frailty, psychosis
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACEP: Unscheduled procedural sedation
- *Documents:* [Unscheduled Procedural Sedation Multidisciplinary Delphi Consensus Guidelines, Part 2:…](https://www.acmt.net/wp-content/uploads/2026/08/Part-2-Unscheduled-Procedural-Sedation.pdf) (2026)
- *Also faced in:* [Anesthesia and pain](anesthesia-and-pain.md)
- <sub>`emerge-310`, checked by an AI acting as a specialist</sub>

**Which step next when a sedated patient's chest moves but no air enters?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Jaw thrust and suction / Oxygen by mask with steady pressure / Deepen with propofol / Paralyze and intubate
- *It depends on:* carbon dioxide trace, noisy breathing, oxygen level trend, secretions, drug given, vein access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASA: Moderate procedural sedation
- <sub>`emerge-311`, checked by an AI acting as a specialist</sub>

**Discharge or keep watching when a sedated patient is still drowsy, vomiting or has no escort?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Discharge with responsible adult / Observe longer / Keep overnight
- *It depends on:* alertness against usual, oxygen level without oxygen, repeated vomiting, responsible adult, time since last dose, reversal drug given
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACEP: Unscheduled procedural sedation
- *Documents:* [Unscheduled Procedural Sedation Multidisciplinary Delphi Consensus Guidelines, Part 2:…](https://www.acmt.net/wp-content/uploads/2026/08/Part-2-Unscheduled-Procedural-Sedation.pdf) (2026)
- <sub>`emerge-312`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Pulmonary embolism</b> (6)</summary>

**Use D-dimer, go straight to CT angiography, or do neither when a lung clot is possible?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* No testing / D-dimer with adjusted threshold / CT angiography now
- *It depends on:* pretest probability, clinical rule-out criteria, age, pregnancy, cancer, oxygen level
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AHA/ACC: Acute pulmonary embolism; ACEP: Acute venous thromboembolic disease
- *Documents:* [2026 AHA/ACC/ACCP/ACEP/CHEST/SCAI/SHM/SIR/SVM/SVN Guideline for the Evaluation and Management…](https://doi.org/10.1161/cir.0000000000001415) (2026); [2026 guideline updates for acute pulmonary embolism](https://doi.org/10.1016/j.ajem.2026.11.033) (2026)
- <sub>`emerge-092`, checked by an AI acting as a specialist</sub>

**Which test for a possible lung clot when contrast allergy or kidney failure makes CT risky?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Lung ventilation-perfusion scan / Leg ultrasound first / CT angiography with precautions / Anticoagulate and image later
- *It depends on:* type of earlier contrast reaction, eGFR and dialysis, chest X-ray, leg symptoms, blood pressure, clot likelihood
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ACC: Acute pulmonary embolism; ACR: Suspected pulmonary embolism
- *Documents:* [2026 AHA/ACC/ACCP/ACEP/CHEST/SCAI/SHM/SIR/SVM/SVN Guideline for the Evaluation and Management…](https://doi.org/10.1161/cir.0000000000001415) (2026)
- <sub>`emerge-313`, checked by an AI acting as a specialist</sub>

**Is this small or single branch filling defect on CT a real clot that needs treatment?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Treat as clot / Leg ultrasound and radiology re-read / Withhold anticoagulation with follow-up
- *It depends on:* clot location, image quality, symptoms, leg ultrasound, cancer, bleeding risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CHEST: Antithrombotic therapy for venous thromboembolism; ACR: Suspected pulmonary embolism
- <sub>`emerge-093`, checked by an AI acting as a specialist</sub>

**Send home on an oral anticoagulant or admit?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Discharge on oral anticoagulant / Observation stay / Admit monitored or ICU bed
- *It depends on:* clinical severity category, right heart strain, troponin and lactate, oxygen need, bleeding risk, home support
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AHA/ACC: Acute pulmonary embolism; ACEP: Acute venous thromboembolic disease
- *Documents:* [2026 AHA/ACC/ACCP/ACEP/CHEST/SCAI/SHM/SIR/SVM/SVN Guideline for the Evaluation and Management…](https://doi.org/10.1161/cir.0000000000001415) (2026); [2026 guideline updates for acute pulmonary embolism](https://doi.org/10.1016/j.ajem.2026.11.033) (2026)
- *Also faced in:* [Pulmonology and sleep](pulmonology-and-sleep.md)
- <sub>`emerge-094`, checked by an AI acting as a specialist</sub>

**Which first anticoagulant once a lung clot is confirmed in the emergency department?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Oral anticoagulant alone / Low-molecular-weight heparin / Unfractionated heparin infusion
- *It depends on:* blood pressure and right heart strain, planned clot procedure, kidney function, bleeding risk, pregnancy, body weight
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA/ACC: Acute pulmonary embolism; CHEST: Antithrombotic therapy for venous thromboembolism
- *Documents:* [2026 AHA/ACC/ACCP/ACEP/CHEST/SCAI/SHM/SIR/SVM/SVN Guideline for the Evaluation and Management…](https://doi.org/10.1161/cir.0000000000001415) (2026); [2026 guideline updates for acute pulmonary embolism](https://doi.org/10.1016/j.ajem.2026.11.033) (2026)
- <sub>`emerge-314`, checked by an AI acting as a specialist</sub>

**Intubate or avoid it when a patient with a large lung clot is tiring and near collapse?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* High-flow oxygen and vasopressor without a tube / Clot-dissolving drug first / Intubate with vasopressor running / Bypass support first
- *It depends on:* blood pressure, right heart function, oxygen level, mental state, vasopressor running, clot team or bypass access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ACC: Acute pulmonary embolism
- *Documents:* [2026 AHA/ACC/ACCP/ACEP/CHEST/SCAI/SHM/SIR/SVM/SVN Guideline for the Evaluation and Management…](https://doi.org/10.1161/cir.0000000000001415) (2026); [2026 guideline updates for acute pulmonary embolism](https://doi.org/10.1016/j.ajem.2026.11.033) (2026)
- <sub>`emerge-315`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Research without consent</b> (1)</summary>

**Enter an unconscious emergency patient in an approved trial when no family can be reached?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Enroll and tell the family soon after / Wait for a relative within the time limit / Give usual care outside the trial
- *It depends on:* trial approval for waived consent, time limit for treatment, trial entry criteria, opt-out bracelet or known objection, family arrival time, usual treatment available
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* FDA: Exception from informed consent in emergency research
- *Documents:* [Uninformed refusals: objections to enrolment in clinical trials conducted under an Exception…](https://doi.org/10.1136/medethics-2017-104736) (2019)
- <sub>`emerge-393`, draft</sub>

</details>

<details>
<summary><b>Respiratory failure</b> (2)</summary>

**Delay intubation to correct low blood pressure or severe acidosis first?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Resuscitate then intubate / Awake or sedative-only approach / Intubate immediately
- *It depends on:* blood pressure, pH, oxygen reserve, airway threat, right heart failure, predicted difficulty
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCCM: Rapid sequence intubation in critically ill adults; ACEP: Emergency airway management
- *Documents:* [Clinical Policy: Critical Issues in the Management of Adult Patients Requiring Endotracheal…](https://www.acep.org/patient-care/clinical-policies/endotracheal-intubation) (2025); [Society of Critical Care Medicine Clinical Practice Guidelines for Rapid Sequence Intubation…](https://doi.org/10.1097/ccm.0000000000006000) (2023)
- <sub>`emerge-095`, checked by an AI acting as a specialist</sub>

**Take a patient off mask ventilation in the department, or keep it on for the move upstairs?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Trial off on nasal oxygen with close checks / Keep on and move to a unit that can run it / Switch to high-flow oxygen
- *It depends on:* breathing rate and effort, carbon dioxide and pH trend, oxygen need, cause improving, alertness, receiving unit skills
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATS: Noninvasive ventilation for acute respiratory failure
- <sub>`emerge-396`, draft</sub>

</details>

<details>
<summary><b>Results after discharge</b> (2)</summary>

**Which positive culture results should be called back first this morning?**

- *When:* Hand over and follow up · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Call the high-risk result now / Call untreated infections next / Message patients already on a matching drug
- *It depends on:* organism and body site, antibiotic given or none, age, immune status, symptoms at the visit, hours since result
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACEP: follow-up of results after discharge; IDSA: antimicrobial stewardship
- <sub>`emerge-402`, draft</sub>

**Which next step when a patient sent home with a dangerous result does not answer?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Try family, clinic and pharmacy now / Ask police for a welfare check / Keep calling on a set schedule and send a letter
- *It depends on:* danger of the result, hours since discharge, other contacts, known address, living alone, clinic or pharmacy on file
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* Joint Commission: critical result communication
- <sub>`emerge-412`, draft</sub>

</details>

<details>
<summary><b>Resuscitating a sick child</b> (5)</summary>

**Treat a child's fast pulse with normal blood pressure as early shock, or as fever and distress?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Start shock treatment / Treat fever and pain, then recheck within the hour / Get blood gas and lactate while watching closely
- *It depends on:* skin refill time and temperature, alertness, pulse rate for age, urine output, lactate, change after fever falls
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AHA: Pediatric advanced life support; AAP: Pediatric sepsis
- *Documents:* [Part 8: Pediatric Advanced Life Support: 2025 American Heart Association and American Academy…](https://doi.org/10.1161/cir.0000000000001368) (2025)
- <sub>`emerge-316`, checked by an AI acting as a specialist</sub>

**Keep a sick child in a general hospital, or transfer early before the child gets worse?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stay with set review times / Transfer now to a children's hospital / Stay with remote children's specialist review
- *It depends on:* diagnosis and expected course, breathing effort, oxygen or fluid need, age and long-term illness, local children's cover at night, travel time
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: Pediatric readiness in the emergency department; AAP: Neonatal and pediatric transport
- <sub>`emerge-387`, draft</sub>

**Intubate a child in shock now, or resuscitate first and keep the child breathing?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Resuscitate with fluid and vasoactive drug, then intubate / High-flow or mask pressure support / Intubate now for airway or breathing failure
- *It depends on:* blood pressure and pulses, alertness, exhaustion, oxygen level, heart muscle function, senior help available
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: Pediatric advanced life support; SCCM: Surviving Sepsis Campaign children's guidelines
- *Documents:* [Part 8: Pediatric Advanced Life Support: 2025 American Heart Association and American Academy…](https://doi.org/10.1161/cir.0000000000001368) (2025)
- <sub>`emerge-317`, checked by an AI acting as a specialist</sub>

**Give smaller fluid boluses to a shocked child with possible heart failure, ketoacidosis or malnutrition?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Standard boluses with recheck after each / Small slow boluses with recheck / Vasoactive drug with little fluid
- *It depends on:* liver size and lung crackles, heart ultrasound, glucose and ketones, nutrition state, bleeding or stool loss, response to first bolus
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: Pediatric advanced life support; SCCM: Surviving Sepsis Campaign children's guidelines
- *Documents:* [Part 8: Pediatric Advanced Life Support: 2025 American Heart Association and American Academy…](https://doi.org/10.1161/cir.0000000000001368) (2025); [Surviving Sepsis Campaign International Guidelines for the Management of Sepsis and Septic…](https://doi.org/10.1097/pcc.0000000000003927) (2026)
- <sub>`emerge-318`, checked by an AI acting as a specialist</sub>

**Which weight to use for drug doses when a sick child can't be weighed?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Length-based tape adjusted for build / Parent's recent weight / Age-based formula / Bed scale as soon as possible
- *It depends on:* age, body length, body build, parent's recent weight, drug type, time available
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AHA: Pediatric advanced life support; AAP: Pediatric readiness in the emergency department
- *Documents:* [Part 8: Pediatric Advanced Life Support: 2025 American Heart Association and American Academy…](https://doi.org/10.1161/cir.0000000000001368) (2025)
- <sub>`emerge-319`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Resuscitation bay</b> (1)</summary>

**Who gets the last resuscitation bay when two critical patients arrive together?**

- *When:* Choose treatment · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Patient needing an immediate airway or bleeding procedure / Share the bay and split the team / Set up a second critical space
- *It depends on:* airway and breathing, blood pressure, likely procedure, arrival times, staff on hand, other usable spaces
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ACEP: emergency department crowding
- <sub>`emerge-404`, draft</sub>

</details>

<details>
<summary><b>Rhabdomyolysis</b> (5)</summary>

**Measure muscle compartment pressure in a drowsy patient found lying on a swollen limb?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Measure pressure now / Surgeon to bedside now without measuring / Hourly repeat exam
- *It depends on:* limb firmness, time on the limb, pain on stretch, sensation, blood pressure, surgeon access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAOS: Acute compartment syndrome; AAST: Rhabdomyolysis
- *Documents:* [(Interpretation of 2025 American Academy of Orthopaedic Surgeons (AAOS) on Management of Acute…](https://doi.org/10.7507/1002-1892.202603087) (2026)
- <sub>`emerge-320`, checked by an AI acting as a specialist</sub>

**Order a creatine kinase after a long time on the floor, a seizure or hard exercise?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Creatine kinase with kidney tests and ECG / Kidney tests and potassium first / No blood tests
- *It depends on:* time on floor, muscle pain or swelling, dark urine, creatinine, potassium, stimulant or statin use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAST: Rhabdomyolysis
- *Documents:* [Rhabdomyolysis: an American Association for the Surgery of Trauma Critical Care Committee…](https://doi.org/10.1136/tsaco-2021-000836) (2022)
- <sub>`emerge-321`, checked by an AI acting as a specialist</sub>

**Send home a fit adult with muscle breakdown after exercise?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home with oral fluids and next-day blood test / Observe on intravenous fluid / Admit
- *It depends on:* creatinine, creatine kinase level and trend, potassium and phosphate, dark urine, heat illness, sickle cell trait
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AAST: Rhabdomyolysis
- *Documents:* [Rhabdomyolysis: an American Association for the Surgery of Trauma Critical Care Committee…](https://doi.org/10.1136/tsaco-2021-000836) (2022)
- <sub>`emerge-322`, checked by an AI acting as a specialist</sub>

**Add bicarbonate to the fluids for muscle breakdown?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Saline or balanced fluid alone / Bicarbonate for severe acidosis or dangerous potassium only / Dialysis instead
- *It depends on:* blood pH, potassium and ECG, calcium level, urine output, kidney function
- *AI:* ● recommends. Today: early research
- *Guidance to check:* EAST: Rhabdomyolysis; AAST: Rhabdomyolysis
- *Documents:* [Rhabdomyolysis: an American Association for the Surgery of Trauma Critical Care Committee…](https://doi.org/10.1136/tsaco-2021-000836) (2022); [Management of rhabdomyolysis: A practice management guideline from the Eastern Association for…](https://doi.org/10.1016/j.amjsurg.2021.11.022) (2022)
- <sub>`emerge-323`, checked by an AI acting as a specialist</sub>

**Push fluid at full rate for muscle breakdown in a patient with heart or kidney failure?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Full rate guided by urine output / Slower rate with frequent checks / Stop fluid and call for dialysis when no urine comes
- *It depends on:* urine output, creatinine and potassium trend, heart pumping strength, lung findings, creatine kinase trend, usual dialysis
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAST: Rhabdomyolysis; EAST: Rhabdomyolysis
- *Documents:* [Rhabdomyolysis: an American Association for the Surgery of Trauma Critical Care Committee…](https://doi.org/10.1136/tsaco-2021-000836) (2022)
- <sub>`emerge-324`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Rib and chest wall injury</b> (3)</summary>

**Order chest CT in an older adult with rib pain after a fall when the X-ray looks normal?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Treat as rib fracture without CT / Chest CT / Bedside ultrasound
- *It depends on:* frailty, number of tender ribs, oxygen level, injury energy, blood thinner use, breath and cough strength
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: Rib fractures; ACS: Geriatric trauma management
- *Documents:* [ACR Appropriateness Criteria® Rib Fractures](https://doi.org/10.1016/j.jacr.2019.02.019) (2019)
- <sub>`emerge-325`, checked by an AI acting as a specialist</sub>

**Cover an open chest wound with a vented seal, leave it unsealed, or place a chest tube now?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Vented seal with close watching / Loose plain dressing / Chest tube through a separate cut and wound cover
- *It depends on:* wound size, air moving through the wound, breathing effort, blood pressure, assisted ventilation, transport time
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NAEMSP: Traumatic pneumothorax; ACS: Trauma initial assessment
- *Documents:* [Prehospital Trauma Compendium: Traumatic Pneumothorax Care: Position Statement and Resource…](https://doi.org/10.1080/10903127.2024.2416978) (2024)
- <sub>`emerge-326`, checked by an AI acting as a specialist</sub>

**Try mask ventilation or intubate when an older adult with rib fractures starts to tire?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* High-flow oxygen with better pain relief / Mask ventilation / Intubate
- *It depends on:* oxygen level, carbon dioxide level, alertness, air leak in the chest, pain control, treatment wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* EAST: Rib fractures in older adults
- *Documents:* [Non-surgical management and analgesia strategies for older adults with multiple rib fractures:…](https://doi.org/10.1097/ta.0000000000003830) (2023)
- <sub>`emerge-327`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Ring stuck on finger</b> (1)</summary>

**Slide, wrap or cut a tight ring off this swollen finger?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Lubricate and slide / Wrap with string or band / Cut with a ring cutter / Call for stronger cutting tools
- *It depends on:* finger color and feeling, swelling time, ring metal, wound or fracture, pain, patient wishes for the ring
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`emerge-439`, draft</sub>

</details>

<details>
<summary><b>Routine infection screening</b> (1)</summary>

**Add syphilis and hepatitis C tests to blood already being drawn from an emergency patient?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Both tests unless the patient declines / Only when risk or symptoms are present / Refer to clinic for testing
- *It depends on:* age, pregnancy, last test dates, local infection rate, HIV status, way to reach the patient with results
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: Sexually transmitted infections treatment; USPSTF: Hepatitis C screening
- *Documents:* [An Opt-Out Emergency Department Screening Intervention Leads to Major Increases in Diagnosis…](https://doi.org/10.1093/ofid/ofae490) (2024); [Screening for Hepatitis C Virus Infection in Adolescents and Adults: US Preventive Services…](https://doi.org/10.1001/jama.2020.1123) (2020)
- <sub>`emerge-389`, draft</sub>

</details>

<details>
<summary><b>Scanner queue</b> (1)</summary>

**Which emergency patient goes to the only CT scanner next?**

- *When:* Choose tests · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Most time-critical patient / Ready patient while the sicker one is stabilized / Send one patient to another scanner
- *It depends on:* suspected diagnosis, treatment time window, stability for travel, time since order, scan length, staff to go along
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: emergency imaging; AHA/ASA: acute stroke imaging
- <sub>`emerge-401`, draft</sub>

</details>

<details>
<summary><b>Seizure in pregnancy</b> (1)</summary>

**Treat a seizure in late pregnancy or after birth as eclampsia before tests are back?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Treat as eclampsia and call obstetrics / Treat as epilepsy / Head imaging alongside treatment
- *It depends on:* weeks of pregnancy or days since birth, blood pressure, epilepsy history, headache, focal signs, platelets
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: Gestational hypertension and preeclampsia
- *Documents:* [Gestational Hypertension and Preeclampsia: ACOG Practice Bulletin, Number 222](https://doi.org/10.1097/aog.0000000000003891) (2020)
- <sub>`emerge-096`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Sepsis</b> (5)</summary>

**Treat this fever with a fast heart rate as sepsis or as a simple infection?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Start sepsis bundle / Targeted tests and early recheck / Treat simple infection
- *It depends on:* lactate, organ dysfunction, mental state, immune status, suspected source, blood pressure
- *AI:* ▲ informs. Today: authorized product, such as Prenosis Sepsis ImmunoScore
- *Guidance to check:* SCCM: Surviving Sepsis Campaign adult guidelines; CDC: Hospital Sepsis Program Core Elements
- *Documents:* [Surviving Sepsis Campaign: International Guidelines for Management of Sepsis and Septic Shock…](https://doi.org/10.1097/ccm.0000000000007075) (2026); [DEN230036 Sepsis ImmunoScore](https://www.accessdata.fda.gov/cdrh_docs/pdf23/DEN230036.pdf) (2024)
- <sub>`emerge-097`, checked by an AI acting as a specialist</sub>

**Give broad antibiotics immediately or finish a rapid workup first when shock is absent?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Antibiotics now / Rapid workup then decide / Withhold and monitor
- *It depends on:* likelihood of infection, blood pressure, lactate, time since arrival, alternative diagnosis
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCCM: Surviving Sepsis Campaign adult guidelines; CMS: SEP-1 sepsis measure
- *Documents:* [Surviving Sepsis Campaign: International Guidelines for Management of Sepsis and Septic Shock…](https://doi.org/10.1097/ccm.0000000000007075) (2026)
- <sub>`emerge-098`, checked by an AI acting as a specialist</sub>

**Give the full initial fluid volume in septic shock with heart failure or dialysis?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Full volume / Small boluses with reassessment / Early vasopressor with less fluid
- *It depends on:* heart function, lung congestion on ultrasound, blood pressure, lactate, dialysis status, oxygen need
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCCM: Surviving Sepsis Campaign adult guidelines; CMS: SEP-1 sepsis measure
- *Documents:* [Surviving Sepsis Campaign: International Guidelines for Management of Sepsis and Septic Shock…](https://doi.org/10.1097/ccm.0000000000007075) (2026)
- *Also faced in:* [Critical care](critical-care.md)
- <sub>`emerge-099`, checked by an AI acting as a specialist</sub>

**Is this patient responding to initial treatment, or is ICU care needed despite improved blood pressure?**

- *When:* Monitor · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Ward with planned recheck / Step-down unit / ICU
- *It depends on:* repeat lactate, urine output, mental state, breathing rate, vasopressor need, source control
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* SCCM: Surviving Sepsis Campaign adult guidelines
- *Documents:* [Surviving Sepsis Campaign: International Guidelines for Management of Sepsis and Septic Shock…](https://doi.org/10.1097/ccm.0000000000007075) (2026)
- <sub>`emerge-100`, checked by an AI acting as a specialist</sub>

**Stop antibiotics before ward handover when another cause now explains the illness?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop and watch / Continue until cultures and senior review / Narrow to the likely source
- *It depends on:* cause found, culture and imaging results so far, blood pressure, lactate trend, immune status, ward review time
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCCM: Surviving Sepsis Campaign adult guidelines
- <sub>`emerge-395`, draft</sub>

</details>

<details>
<summary><b>Sepsis alert at triage</b> (1)</summary>

**Is this waiting room sepsis alert real, or set off by something else?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Start the sepsis bundle now / See a doctor at once before treating / Repeat vital signs soon and record why
- *It depends on:* fever, blood pressure, breathing rate, likely source, other cause of a fast pulse, age and immunity
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCCM: sepsis screening
- <sub>`emerge-441`, draft</sub>

</details>

<details>
<summary><b>Serious illness</b> (2)</summary>

**Call palliative care from the emergency department when death within months looks likely?**

- *When:* Risk and prognosis · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Palliative care team now / Goals talk by the emergency team, then referral / Leave to the ward or home team
- *It depends on:* advanced cancer, organ failure or dementia, recent decline in function, repeat admissions, symptoms out of control, patient and family goals, team on duty
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACEP: Palliative care in the emergency department
- <sub>`emerge-384`, draft</sub>

**Intubate or start comfort-focused care when a dying patient's wishes are unclear on arrival?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Full treatment / Time-limited trial / Comfort-focused care
- *It depends on:* advance directive or portable medical order, surrogate availability, usual function, reversibility, prognosis, stated values
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ACEP: Ethical issues at the end of life; National POLST: Portable medical orders
- <sub>`emerge-133`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Severe agitation</b> (5)</summary>

**Use medication or restraint when an agitated patient does not calm with talking?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue de-escalation / Offer oral medication / Injected sedation / Physical restraint with monitoring
- *It depends on:* immediate danger, likely cause, age, oxygen level, QT interval, pregnancy
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ACEP: Severe agitation; CMS: Restraint and seclusion rules
- *Documents:* [Clinical Policy: Critical Issues in the Evaluation and Management of Adult Out-of-Hospital or…](https://doi.org/10.1016/j.annemergmed.2023.09.010) (2024)
- <sub>`emerge-101`, checked by an AI acting as a specialist</sub>

**Which calming medicine for a severely agitated child or teenager?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Calm room and sensory help without drugs / Extra dose of usual medicine / New tablet or liquid sedative / Injection
- *It depends on:* likely cause, autism or developmental delay, home medicines, earlier bad reaction, weight, will take tablets
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: Child and adolescent mental health emergencies
- *Also faced in:* [Psychiatry and addiction](psychiatry-and-addiction.md)
- <sub>`emerge-328`, checked by an AI acting as a specialist</sub>

**Move a patient sedated by injection for agitation to close airway monitoring?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Regular nurse checks in current bed / Continuous oxygen and carbon dioxide monitoring / Resuscitation room for airway support
- *It depends on:* drugs and number of doses, alcohol or opioids taken, alertness score, oxygen and exhaled carbon dioxide, body size, face-down restraint
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACEP: Severe agitation
- <sub>`emerge-329`, checked by an AI acting as a specialist</sub>

**Remove restraints now, or keep them on after sedation starts to work?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Remove all now / Step down to fewer restraints with an observer / Continue with timed reassessment
- *It depends on:* calm and follows requests, recent violence, sedation depth, limb circulation, time in restraint, staff present
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* CMS: Restraint and seclusion rules
- <sub>`emerge-330`, checked by an AI acting as a specialist</sub>

**Release a patient in police custody to jail, or keep for medical care?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Release with written care plan / Observe before release / Admit under guard
- *It depends on:* possible swallowed drugs, withdrawal risk, injury or stun gun use, suicide risk, abnormal vital signs, care available in jail
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCHC: Health services in jails
- <sub>`emerge-331`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Severe anemia</b> (1)</summary>

**Transfuse red cells or treat the cause when anemia is long-standing and the patient is stable?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Transfuse now / Intravenous iron and clinic follow-up / Admit for workup without transfusion
- *It depends on:* hemoglobin, symptoms, current heart attack or heart disease, active bleeding, iron deficiency, transfusion wishes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AABB: Red blood cell transfusion; AGA: Iron deficiency anemia
- *Documents:* [Red Blood Cell Transfusion: 2023 AABB International Guidelines](https://doi.org/10.1001/jama.2023.12914) (2023); [Red Cell Transfusion in Acute Myocardial Infarction: AABB International Clinical Practice…](https://doi.org/10.7326/annals-25-00706) (2025)
- <sub>`emerge-102`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Severe headache</b> (6)</summary>

**Image the neck arteries for new headache and neck pain after minor strain or neck manipulation?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* CT angiography of head and neck / MRI with artery views / No imaging with early recheck
- *It depends on:* sudden or tearing onset, small pupil or drooping lid, dizziness or focal sign, connective tissue disease, recent infection, similar past headaches
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: Cervical artery dissection
- *Documents:* [Treatment and Outcomes of Cervical Artery Dissection in Adults: A Scientific Statement From…](https://doi.org/10.1161/str.0000000000000457) (2024)
- <sub>`emerge-332`, checked by an AI acting as a specialist</sub>

**Scan the brain veins for a new headache in late pregnancy or the weeks after birth?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* MRI with vein scan / CT with vein scan when MRI is delayed / Blood pressure and preeclampsia tests first / Treat as migraine or puncture headache with next-day recheck
- *It depends on:* blood pressure and protein in urine, seizure or focal sign, eye nerve swelling, epidural or spinal, clot history, worse lying down
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: Cerebral venous thrombosis; ACR: Headache
- *Documents:* [Diagnosis and Management of Cerebral Venous Thrombosis: A Scientific Statement From the…](https://doi.org/10.1161/str.0000000000000456) (2024)
- <sub>`emerge-333`, checked by an AI acting as a specialist</sub>

**Is headache after a lumbar puncture or epidural just low pressure, or something dangerous?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Treat as low-pressure headache, with blood patch if severe / Brain imaging with vein scan / Blood pressure treatment and preeclampsia tests / Blood tests, antibiotics and repeat puncture for infection
- *It depends on:* relief on lying flat, days since puncture, blood pressure, fever or neck stiffness, seizure or focal sign, recent birth
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASRA: Postdural puncture headache; AHA: Cerebral venous thrombosis
- *Documents:* [Evidence-based clinical practice guidelines on postdural puncture headache: a consensus report…](https://doi.org/10.1136/rapm-2023-104817) (2024)
- <sub>`emerge-334`, checked by an AI acting as a specialist</sub>

**Which first treatment for a severe migraine attack in the emergency department?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Intravenous prochlorperazine or metoclopramide / Greater occipital nerve block / Intravenous ketorolac / Subcutaneous sumatriptan
- *It depends on:* drugs already taken, QT interval, heart or stroke history, kidney function, pregnancy, past movement side effects
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHS: Emergency treatment of migraine
- *Documents:* [2025 guideline update to acute treatment of migraine for adults in the emergency department:…](https://doi.org/10.1111/head.70016) (2026)
- *Also faced in:* [Neurology and stroke](neurology-and-stroke.md)
- <sub>`emerge-335`, checked by an AI acting as a specialist</sub>

**Which treatment next when a migraine has not settled after the first injected drug?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Nerve block / Injected drug from another class / Valproate if pregnancy is excluded / Look again for a dangerous cause
- *It depends on:* time since first dose, side effects, new features on repeat exam, QT interval, pregnancy, attack duration
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHS: Emergency treatment of migraine
- *Documents:* [2025 guideline update to acute treatment of migraine for adults in the emergency department:…](https://doi.org/10.1111/head.70016) (2026)
- <sub>`emerge-336`, checked by an AI acting as a specialist</sub>

**Add one steroid dose before discharge to stop a treated migraine from coming back?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* One steroid dose / No steroid, oral rescue plan / Nerve block before leaving
- *It depends on:* attack duration, past early return of pain, diabetes, steroid courses this year, active infection, pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHS: Emergency treatment of migraine
- *Documents:* [2025 guideline update to acute treatment of migraine for adults in the emergency department:…](https://doi.org/10.1111/head.70016) (2026)
- <sub>`emerge-337`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Severe high blood pressure</b> (3)</summary>

**Is this very high blood pressure damaging an organ now?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Treat as an emergency by vein / Targeted tests before deciding / Treat pain or anxiety and recheck
- *It depends on:* chest pain or breathlessness, neurologic signs, eye exam, creatinine and urine, ECG and troponin, pregnancy or recent birth
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: High blood pressure in adults
- *Documents:* [2025 AHA/ACC/AANP/AAPA/ABC/ACCP/ACPM/AGS/AMA/ASPC/NMA/PCNA/SGIM Guideline for the Prevention,…](https://doi.org/10.1161/cir.0000000000001356) (2025)
- <sub>`emerge-338`, checked by an AI acting as a specialist</sub>

**Treat very high blood pressure now when there are no signs of organ damage?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* No emergency treatment and clinic follow-up / Restart or start oral medicine / Look for organ damage
- *It depends on:* symptoms, repeat readings, pain or anxiety, missed medicines, kidney function, follow-up access
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACEP: Asymptomatic elevated blood pressure; ACC/AHA: High blood pressure in adults
- *Documents:* [2025 AHA/ACC/AANP/AAPA/ABC/ACCP/ACPM/AGS/AMA/ASPC/NMA/PCNA/SGIM Guideline for the Prevention,…](https://doi.org/10.1161/cir.0000000000001356) (2025); [Clinical Policy: A Critical Issue in the Outpatient Management of Adult Patients Presenting to…](https://doi.org/10.1016/j.annemergmed.2024.09.016) (2025)
- <sub>`emerge-103`, checked by an AI acting as a specialist</sub>

**Which drug by vein first when very high blood pressure is harming an organ?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Nicardipine or clevidipine / Labetalol or esmolol / Nitroglycerin for lung flooding / Labetalol or hydralazine plus magnesium in pregnancy
- *It depends on:* organ at risk, pregnancy or recent birth, heart rate, asthma or heart failure, kidney function, stimulant use
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: High blood pressure in adults
- *Documents:* [2025 AHA/ACC/AANP/AAPA/ABC/ACCP/ACPM/AGS/AMA/ASPC/NMA/PCNA/SGIM Guideline for the Prevention,…](https://doi.org/10.1161/cir.0000000000001356) (2025)
- <sub>`emerge-339`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Sexual assault</b> (1)</summary>

**Add HIV prevention drugs to emergency contraception and infection treatment after a sexual assault?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* HIV prevention course plus contraception and infection treatment / Contraception and infection treatment without HIV drugs / First HIV doses now with specialist review next day
- *It depends on:* hours since assault, type of exposure, assailant HIV status and treatment if known, pregnancy test, kidney function, patient wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: Nonoccupational HIV postexposure prophylaxis; CDC: Sexually transmitted infections treatment, sexual assault
- *Documents:* [Antiretroviral Postexposure Prophylaxis After Sexual, Injection Drug Use, or Other…](https://doi.org/10.15585/mmwr.rr7401a1) (2025)
- <sub>`emerge-134`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Shift handover</b> (1)</summary>

**Accept the outgoing team's diagnosis or restart the assessment at shift change?**

- *When:* Hand over and follow up · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Follow the stated plan / Re-examine and confirm / Reopen the diagnosis and tests
- *It depends on:* diagnostic certainty, pending results, vital sign trend, time since last exam, repeat visit, handover quality
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACEP: Transitions of care; AHRQ: Handoffs and signouts
- <sub>`emerge-104`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Shock</b> (2)</summary>

**Is undifferentiated low blood pressure due to fluid loss, pump failure, obstruction or vessel dilation?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Treat as fluid or blood loss / Treat as cardiac / Relieve obstruction / Treat as sepsis or anaphylaxis
- *It depends on:* bedside ultrasound, skin temperature, neck veins, bleeding clues, ECG, lactate
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACEP: Emergency ultrasound; AHA: Cardiogenic shock
- <sub>`emerge-014`, checked by an AI acting as a specialist</sub>

**Start a vasopressor through an arm vein, or wait for a central line?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start through a good arm vein now / Bone needle as a bridge / Central line first
- *It depends on:* blood pressure, vein size and site, expected hours of infusion, drug and strength, operator at hand, nurse able to watch the site
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCCM: Surviving Sepsis Campaign adult guidelines
- *Documents:* [Surviving Sepsis Campaign: International Guidelines for Management of Sepsis and Septic Shock…](https://doi.org/10.1097/ccm.0000000000007075) (2026)
- *Also faced in:* [Critical care](critical-care.md)
- <sub>`emerge-340`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Sickle cell pain</b> (1)</summary>

**Look for chest syndrome, stroke or infection while treating a sickle cell pain crisis?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Rapid repeat opioid doses alone / Rapid opioid doses plus chest X-ray, blood tests and cultures / Rapid opioid doses plus urgent hematology call for transfusion
- *It depends on:* oxygen level, fever, chest pain or cough, neurologic signs, hemoglobin against usual, individual pain plan
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASH: Sickle cell disease acute and chronic pain; NIH: Sickle cell disease management
- *Documents:* [American Society of Hematology 2020 guidelines for sickle cell disease: management of acute…](https://doi.org/10.1182/bloodadvances.2020001851) (2020); [Evidence-Based Management of Sickle Cell Disease: Expert Panel Report, 2014](https://www.nhlbi.nih.gov/health-topics/evidence-based-management-sickle-cell-disease) (2014)
- <sub>`emerge-135`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Skin abscess</b> (1)</summary>

**Add antibiotics after draining a simple skin abscess?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Drainage alone / Drainage plus oral antibiotic / Intravenous antibiotic and admission
- *It depends on:* abscess size, surrounding redness, fever, immune status, prior resistant staph, body site
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: Skin and soft tissue infections; CDC: MRSA skin infections
- *Documents:* [Practice Guidelines for the Diagnosis and Management of Skin and Soft Tissue Infections](https://academic.oup.com/cid/article/59/2/e10/2895845) (2014)
- <sub>`emerge-106`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Slow heart rate</b> (4)</summary>

**Admit for antibiotic by vein when new heart block may be from Lyme disease?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Admit with monitoring and antibiotic by vein / Antibiotic tablets with early repeat ECG / Temporary pacing with antibiotic
- *It depends on:* PR interval, degree of block, fainting, tick exposure or rash, season and region, other cause of block
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA/AAN/ACR: Lyme disease
- *Documents:* [Clinical Practice Guidelines by the Infectious Diseases Society of America (IDSA), American…](https://doi.org/10.1093/cid/ciaa1215) (2021)
- <sub>`emerge-341`, checked by an AI acting as a specialist</sub>

**Start pacing now or trial medication when a slow heart rate causes low blood pressure?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Atropine and observe / Epinephrine or dopamine infusion / Transcutaneous pacing / Transvenous pacing
- *It depends on:* heart block type, mental state, response to atropine, potassium, rate-slowing drugs, ischemia on ECG
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA/HRS: Bradycardia and conduction delay; AHA: Adult bradycardia algorithm
- *Documents:* [Highlights of the 2025 American Heart Association Guidelines for CPR and ECC](https://cpr.heart.org/-/media/CPR-Files/2025-documents-for-cpr-heart-edits-posting/Resuscitation-Science/252500_Hghlghts_2025ECCGuidelines.pdf?sc_lang=en) (2025); [2018 ACC/AHA/HRS Guideline on the Evaluation and Management of Patients With Bradycardia and…](https://doi.org/10.1161/cir.0000000000000628) (2019)
- <sub>`emerge-107`, checked by an AI acting as a specialist</sub>

**Which fix first when an external pacemaker fires but no pulse follows?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Raise current and move pads / Epinephrine or dopamine infusion / Transvenous pacing wire
- *It depends on:* pulse by ultrasound or artery line, pad position, pacing current, potassium and acidity, drug overdose, sedation
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA/HRS: Bradycardia and conduction delay; AHA: Adult advanced life support
- *Documents:* [Highlights of the 2025 American Heart Association Guidelines for CPR and ECC](https://cpr.heart.org/-/media/CPR-Files/2025-documents-for-cpr-heart-edits-posting/Resuscitation-Science/252500_Hghlghts_2025ECCGuidelines.pdf?sc_lang=en) (2025); [2018 ACC/AHA/HRS Guideline on the Evaluation and Management of Patients With Bradycardia and…](https://doi.org/10.1161/cir.0000000000000628) (2019)
- <sub>`emerge-342`, checked by an AI acting as a specialist</sub>

**Send home an athlete or older adult found to have a slow heart rate and no symptoms?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home without tests / Home with heart monitor and clinic / Reduce a rate-slowing drug / Admit for monitoring
- *It depends on:* rhythm and block type, QRS width, rate-slowing drugs, fitness, fainting history, heart disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA/HRS: Bradycardia and conduction delay
- *Documents:* [2018 ACC/AHA/HRS Guideline on the Evaluation and Management of Patients With Bradycardia and…](https://doi.org/10.1161/cir.0000000000000628) (2019)
- <sub>`emerge-343`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Smoke inhalation</b> (1)</summary>

**Intubate early after a facial burn or smoke exposure when breathing is still comfortable?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Observe with repeat airway checks / Look with a flexible scope / Intubate now
- *It depends on:* hoarseness, stridor, burn size, soot or swelling in throat, enclosed space, transfer time
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ABA: Inhalation injury; ACS: Trauma airway management
- *Also faced in:* [General surgery and trauma](general-surgery-and-trauma.md), [Plastic surgery and burns](plastic-surgery-and-burns.md)
- <sub>`emerge-108`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Status epilepticus</b> (2)</summary>

**Is a patient who stays drowsy after shaking stops still having hidden seizures on rapid EEG?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Treat as ongoing seizures / Keep recording and get expert EEG review / Look for another cause of drowsiness
- *It depends on:* rapid EEG pattern and seizure burden, time since shaking stopped, sedatives given, eye or facial twitching, usual mental state, head CT
- *AI:* ▲ informs. Today: authorized product, such as Ceribell Status Epilepticus Monitor
- *Guidance to check:* AES: Convulsive status epilepticus; ACEP: Seizures
- *Documents:* [510(k) K223504: Ceribell Status Epilepticus Monitor](https://www.accessdata.fda.gov/cdrh_docs/pdf22/K223504.pdf) (2023)
- <sub>`emerge-109`, checked by an AI acting as a specialist</sub>

**Give a second-line drug or intubate when a seizure continues after a benzodiazepine?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Repeat benzodiazepine / Second-line antiseizure drug / Intubate with anesthetic infusion
- *It depends on:* benzodiazepine dose given, seizure duration, airway and oxygen level, glucose, pregnancy, known epilepsy drugs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AES: Convulsive status epilepticus; ACEP: Seizures
- *Documents:* [Clinical Policy: Critical Issues in the Management of Adult Patients Presenting to the…](https://doi.org/10.1016/j.annemergmed.2024.02.018) (2024)
- <sub>`emerge-015`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Strangulation injury</b> (4)</summary>

**Order CT angiography of the neck after strangulation when the exam looks near normal?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* CT angiography / Observe without imaging / MRI and MR angiography
- *It depends on:* loss of consciousness, voice or swallowing change, neck marks or swelling, neurologic signs, ligature or hanging, loss of bladder control
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Training Institute on Strangulation Prevention: Imaging after strangulation; EAST: Blunt neck artery injury
- *Documents:* [Recommendations for the Medical/Radiographic Evaluation of Acute Adult/Adolescent Non/Near…](https://allianceforhope.com/file-downloads/616) (2022)
- <sub>`emerge-344`, checked by an AI acting as a specialist</sub>

**Judge outlook early in a person still unconscious after hanging, or give full treatment first?**

- *When:* Risk and prognosis · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Full treatment with later outlook testing / Time-limited trial agreed with family / Comfort-focused care
- *It depends on:* cardiac arrest before arrival, pupils, coma score after resuscitation, brain CT, drugs or alcohol taken, known wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCS: Devastating brain injury
- <sub>`emerge-345`, checked by an AI acting as a specialist</sub>

**Secure the airway early when the voice changes after strangulation?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Look with a flexible scope / Intubate early with neck surgery backup / Watch upright in a monitored bed
- *It depends on:* stridor, noisy or painful swallowing, neck swelling, air under the skin, oxygen level, surgical backup
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACS: Trauma airway management
- <sub>`emerge-346`, checked by an AI acting as a specialist</sub>

**Send this person home tonight after strangulation by a partner?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Safe place with return advice and advocate contact / Observe overnight / Admit under trauma or neurology
- *It depends on:* attacker's access, imaging result, new symptoms, safe adult to stay, pregnancy, children at home
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Training Institute on Strangulation Prevention: Care after strangulation; ACEP: Intimate partner violence
- *Documents:* [Recommendations for the Medical/Radiographic Evaluation of Acute Adult/Adolescent Non/Near…](https://allianceforhope.com/file-downloads/616) (2022)
- <sub>`emerge-347`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Stroke symptoms</b> (3)</summary>

**Activate the stroke team for mild, fluctuating or wake-up symptoms?**

- *When:* Triage · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Activate stroke code / Urgent MRI without activation / Mimic workup
- *It depends on:* last known well time, disabling deficit, glucose, anticoagulant use, seizure at onset
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AHA/ASA: Early management of ischemic stroke; ACEP: Acute ischemic stroke
- *Documents:* [2026 Guideline for the Early Management of Patients With Acute Ischemic Stroke: A Guideline…](https://doi.org/10.1161/str.0000000000000513) (2026)
- <sub>`emerge-110`, checked by an AI acting as a specialist</sub>

**Stand down the stroke alert when a mimic looks likely?**

- *When:* Diagnose · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stand down and treat the mimic / Finish vessel scans first / Ask the stroke doctor to decide by video
- *It depends on:* time last well, exam now, glucose, seizure or migraine history, first scan, blood thinner use
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: acute stroke management
- <sub>`emerge-432`, draft</sub>

**Give clot-dissolving treatment when stroke symptoms are mild or the onset time is unclear?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Thrombolysis now / Advanced imaging then decide / Antiplatelet treatment without thrombolysis / Clot removal referral
- *It depends on:* disabling deficit, last known well time, MRI or perfusion findings, anticoagulant use, blood pressure, recent surgery or bleeding
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AHA/ASA: Early management of ischemic stroke; ACEP: Acute ischemic stroke
- *Documents:* [2026 Guideline for the Early Management of Patients With Acute Ischemic Stroke: A Guideline…](https://doi.org/10.1161/str.0000000000000513) (2026); [Clinical Policy: Use of Thrombolytics for the Management of Acute Ischemic Stroke in the…](https://doi.org/10.1016/j.annemergmed.2024.07.023) (2024)
- <sub>`emerge-136`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Sudden death in the department</b> (1)</summary>

**Tell a relative by phone that a patient has died, or ask them to come in first?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Tell them now by phone with support arranged / Ask them to come and tell them in person / Ask police or local clinic to tell them in person
- *It depends on:* what the relative asks directly, distance and travel safety, whether they are alone, identity confirmed, language, chaplain or social worker on duty
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* Local policy
- <sub>`emerge-398`, draft</sub>

</details>

<details>
<summary><b>Sudden vision loss</b> (1)</summary>

**Activate a stroke pathway for sudden painless loss of vision in one eye?**

- *When:* Triage · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Activate stroke pathway / Same-day ophthalmology / Treat as giant cell arteritis
- *It depends on:* time of onset, retinal exam, jaw pain or scalp tenderness, age, vascular risk, anticoagulant use
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: Central retinal artery occlusion; AAO: Retinal and ophthalmic artery occlusions
- *Documents:* [Retinal and Ophthalmic Artery Occlusions Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2024.12.024) (2025)
- *Also faced in:* [Ophthalmology](ophthalmology.md)
- <sub>`emerge-111`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Suicide risk</b> (3)</summary>

**Ask every emergency patient about suicide, or only those with a mental health complaint?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Ask everyone who can answer / Ask those with mental health, overdose or injury visits / Ask when sober or settled
- *It depends on:* age, reason for visit, alcohol or drug use, past attempt, privacy, staff to act on a positive answer
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Joint Commission: Suicide risk reduction; USPSTF: Depression and suicide risk screening in adults
- *Documents:* [Implementation of Columbia Suicide Severity Rating Scale (C-SSRS) as a Universal Suicide Risk…](https://doi.org/10.1080/13811118.2022.2066495) (2023)
- <sub>`emerge-390`, draft</sub>

**Discharge with a safety plan or arrange psychiatric admission?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Discharge with safety plan / Emergency psychiatric evaluation / Voluntary admission / Involuntary hold
- *It depends on:* current intent, plan, access to firearms, prior attempts, support, intoxication
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* VA/DoD: Suicide risk assessment and management; ACEP: Adult psychiatric patient
- *Documents:* [Clinical Policy: Critical Issues in the Diagnosis and Management of the Adult Psychiatric…](https://doi.org/10.1016/j.annemergmed.2017.01.036) (2017)
- <sub>`emerge-016`, checked by an AI acting as a specialist</sub>

**Is this room safe enough for a patient with suicidal thoughts?**

- *When:* Risk and prognosis · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Use a stripped safe room / Clear this room and add constant watching / Move another patient to free the safe room
- *It depends on:* risk level, cords and sharp items, door and toilet, observer available, other free rooms, belongings searched
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Joint Commission: suicide risk reduction
- <sub>`emerge-427`, draft</sub>

</details>

<details>
<summary><b>Suspected leg clot</b> (1)</summary>

**Give one anticoagulant dose and scan tomorrow when leg ultrasound is unavailable tonight?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Bedside compression ultrasound by the emergency doctor / One dose now and scan next day / No dose and scan next day when probability is low / Transfer or CT tonight when a lung clot is possible
- *It depends on:* clinical probability score, D-dimer, bleeding risk, kidney function, breathlessness or chest pain, ability to return
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACEP: Acute venous thromboembolic disease; CHEST: Antithrombotic therapy for venous thromboembolism
- <sub>`emerge-348`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Swallowed object</b> (1)</summary>

**Remove a swallowed button battery or magnet that has already reached the stomach?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Emergency endoscopy / Repeat X-ray and observe / Surgical consult
- *It depends on:* object type and number, age, battery size, time since swallowing, symptoms, position on repeat X-ray
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NASPGHAN: Foreign body ingestion in children; National Capital Poison Center: Button battery ingestion
- *Documents:* [Battery Ingestion Triage and Treatment Guideline](https://www.poison.org:443/battery/guideline) (2018)
- <sub>`emerge-112`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Syncope</b> (1)</summary>

**Discharge, observe or admit after a faint with no clear cause?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Discharge / Observation with monitoring / Admit
- *It depends on:* age, ECG, heart disease, exertional onset, family history of sudden death, troponin, blood pressure, injury
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACC/AHA/HRS: Syncope; ACEP: Syncope
- *Documents:* [2017 ACC/AHA/HRS Guideline for the Evaluation and Management of Patients With Syncope:…](https://doi.org/10.1161/cir.0000000000000498) (2017)
- *Also faced in:* [Cardiology](cardiology.md)
- <sub>`emerge-113`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Teenager without a parent</b> (1)</summary>

**Treat a teenager who comes alone before a parent is reached?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Treat now as an emergency / Treat under minor consent law / Screen and comfort while calling the parent
- *It depends on:* danger of waiting, age, type of care sought, state consent law, maturity, attempts to call the parent
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAP: consent for emergency care of minors
- <sub>`emerge-438`, draft</sub>

</details>

<details>
<summary><b>Tetanus-prone wound</b> (1)</summary>

**Add tetanus immune globulin to the vaccine for this wound?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No treatment / Vaccine only / Vaccine and immune globulin
- *It depends on:* vaccine doses, last booster date, wound contamination, immune status, record reliability
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: Tetanus wound management
- *Documents:* [Clinical Guidance for Wound Management to Prevent Tetanus](https://www.cdc.gov/tetanus/hcp/clinical-guidance/index.html) (2026)
- <sub>`emerge-114`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Thunderclap headache</b> (1)</summary>

**Do a lumbar puncture or CT angiogram after a normal early head CT?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Stop testing / Lumbar puncture / CT angiography
- *It depends on:* hours since onset, scanner quality, neck stiffness, anemia, family aneurysm history
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACEP: Acute headache; AHA/ASA: Aneurysmal subarachnoid hemorrhage
- *Documents:* [Clinical Policy: Critical Issues in the Evaluation and Management of Adult Patients Presenting…](https://doi.org/10.1016/j.annemergmed.2019.07.009) (2019)
- *Also faced in:* [Neurology and stroke](neurology-and-stroke.md)
- <sub>`emerge-115`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Transient ischemic attack</b> (1)</summary>

**Discharge with rapid clinic follow-up or admit after stroke symptoms that fully resolved?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Discharge on antiplatelet treatment with rapid clinic / Observation unit pathway / Admit to stroke unit
- *It depends on:* risk score, brain and vessel imaging, atrial fibrillation, symptom type and duration, rapid clinic access, repeat events
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACEP: Suspected transient ischemic attack; AHA/ASA: Secondary stroke prevention
- *Documents:* [Diagnosis, Workup, Risk Reduction of Transient Ischemic Attack in the Emergency Department…](https://doi.org/10.1161/str.0000000000000418) (2023)
- *Also faced in:* [Neurology and stroke](neurology-and-stroke.md)
- <sub>`emerge-137`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Trauma in pregnancy</b> (1)</summary>

**Extend fetal monitoring or discharge after minor abdominal trauma in later pregnancy?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Discharge after short monitoring / Prolonged monitoring / Admit to obstetrics
- *It depends on:* weeks pregnant, contractions, bleeding, uterine tenderness, fetal heart tracing, injury mechanism
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* EAST: Pregnancy and trauma; SOGC: Trauma in pregnancy
- *Documents:* [Trauma in pregnancy: A systematic review, meta-analysis, and practice management guideline…](https://doi.org/10.1097/ta.0000000000004661) (2025)
- <sub>`emerge-116`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Traumatic cardiac arrest</b> (5)</summary>

**Decompress both sides of the chest after arrest from injury, or only when chest injury is suspected?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Open or needle both sides now / Decompress the suspect side / Control bleeding and airway without decompression
- *It depends on:* chest wounds or bruising, breath sounds, sliding lung on ultrasound, resistance to ventilation, mechanism, time since arrest
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NAEMSP: Traumatic circulatory arrest; ACS: Trauma initial assessment
- *Documents:* [Prehospital Trauma Compendium: Prehospital Management of Adults with Traumatic Out-of-Hospital…](https://doi.org/10.1080/10903127.2024.2428668) (2025)
- <sub>`emerge-349`, checked by an AI acting as a specialist</sub>

**Give compressions and breaths first, or fix injuries first, when a child arrests after injury?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Compressions and breaths with reversible causes treated alongside / Bleeding control or chest decompression first / Withhold when injuries cannot be survived
- *It depends on:* low oxygen or drowning, head injury, visible bleeding, chest injury, cause unclear, distance to trauma center
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NAEMSP: Pediatric traumatic circulatory arrest; AAP: Pediatric trauma
- *Documents:* [Prehospital Trauma Compendium: Prehospital Management of Pediatric Traumatic Out-of-Hospital…](https://doi.org/10.1542/peds.2026-079371) (2026)
- <sub>`emerge-350`, checked by an AI acting as a specialist</sub>

**Open the chest in the emergency department for a child who arrives pulseless after injury?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Open the chest now / Continue with blood and chest decompression only / Stop resuscitation
- *It depends on:* signs of life, penetrating or blunt injury, chest source on ultrasound, minutes without a pulse, age, surgeon available
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* EAST: Emergency department thoracotomy in children; Pediatric Trauma Society: Emergency department thoracotomy in children
- *Documents:* [Emergency department thoracotomy in children: A Pediatric Trauma Society, Western Trauma…](https://doi.org/10.1097/ta.0000000000003879) (2023)
- <sub>`emerge-351`, checked by an AI acting as a specialist</sub>

**Start with chest compressions, or with bleeding, airway and chest control, in an adult arrest after injury?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Bleeding, airway and chest control plus blood, compressions if hands allow / Standard medical arrest care when injury looks minor / All together with a full team
- *It depends on:* possible medical cause, visible bleeding, chest injury, airway status, blood available, number of rescuers
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NAEMSP: Traumatic circulatory arrest
- *Documents:* [Prehospital Trauma Compendium: Prehospital Management of Adults with Traumatic Out-of-Hospital…](https://doi.org/10.1080/10903127.2024.2428668) (2025)
- <sub>`emerge-352`, checked by an AI acting as a specialist</sub>

**Stop resuscitation after injury when ultrasound shows no heart movement?**

- *When:* Monitor · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Stop / Continue until reversible causes are treated / Open the chest or go to the operating room
- *It depends on:* heart movement, minutes without a pulse, reversible causes treated, signs of life, core temperature, mechanism
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NAEMSP: Traumatic circulatory arrest; EAST: Emergency department thoracotomy
- *Documents:* [Prehospital Trauma Compendium: Prehospital Management of Adults with Traumatic Out-of-Hospital…](https://doi.org/10.1080/10903127.2024.2428668) (2025)
- <sub>`emerge-353`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Triage acuity</b> (7)</summary>

**Send this patient to fast track rather than a monitored main department bed?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Fast track / Main department / Resuscitation room
- *It depends on:* expected tests, mobility, vital signs, age, comorbidities
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ENA: Emergency Severity Index; ACEP: Emergency department crowding
- <sub>`emerge-118`, checked by an AI acting as a specialist</sub>

**Upgrade a child whose pulse or breathing rate is high for age but who looks well?**

- *When:* Triage · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Keep level with early repeat vital signs / Upgrade to a monitored bed / Senior clinician look at triage
- *It depends on:* age-based limits, temperature, behavior and skin color, parent worry, immune problem or line, recent visit
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ENA: Emergency Severity Index; CAEP: Canadian Triage and Acuity Scale
- <sub>`emerge-354`, checked by an AI acting as a specialist</sub>

**Upgrade the triage level when vital signs look normal but the story sounds high risk?**

- *When:* Triage · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Keep assigned level / Upgrade to immediate bed / Senior clinician review at triage
- *It depends on:* age, presenting complaint, immune status, beta-blocker use, pain severity, nurse concern
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ENA: Emergency Severity Index; CAEP: Canadian Triage and Acuity Scale
- <sub>`emerge-117`, checked by an AI acting as a specialist</sub>

**Which waiting patient should get the next open monitored bed?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Patient at highest risk now / Longest waiter among equal risks / Free a bed by moving a stable patient
- *It depends on:* triage level, newest vital signs, main complaint, hours waited, age or weak immunity, need for heart monitoring
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ENA: Emergency Severity Index triage
- <sub>`emerge-399`, draft</sub>

**Move up someone who has waited for hours after an early low-risk triage?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Keep place with timed rechecks / Start tests from the waiting room / Next available bed / Resuscitation room now
- *It depends on:* repeat vital signs, new or worse symptoms, age, results already back, hours waited, staff concern
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACEP: Emergency department crowding; ENA: Emergency Severity Index
- <sub>`emerge-355`, checked by an AI acting as a specialist</sub>

**Repeat vital signs on this waiting patient now, or at the usual interval?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat now / Repeat at the usual interval / Move to a space with continuous monitoring
- *It depends on:* first vital signs, triage level, time since last check, new symptoms, age, treatment given while waiting
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ENA: Emergency Severity Index triage
- <sub>`emerge-413`, draft</sub>

**Call back tonight a patient who left before being seen?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Call now and ask to return / Welfare check by police or ambulance / Next-day call or clinic message
- *It depends on:* triage complaint and vital signs, abnormal results, age or dependence, suicide risk, working phone number
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACEP: Emergency department crowding
- <sub>`emerge-356`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Triage ECG</b> (1)</summary>

**Interrupt a doctor now to read this triage ECG, or let it wait its turn?**

- *When:* Diagnose · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Hand it to a doctor at once / Repeat a poor trace then hand over / Read it between patients
- *It depends on:* symptom, machine reading, heart rate, old ECG to compare, trace quality, patient appearance
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AHA/ACC: chest pain evaluation
- <sub>`emerge-420`, draft</sub>

</details>

<details>
<summary><b>Triage protocols</b> (1)</summary>

**Start standing-order blood tests at triage, or wait for the doctor?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Draw protocol tests now / Wait for the doctor's exam / Ask a doctor to order from triage
- *It depends on:* complaint, expected wait, vital signs, vein quality, chance tests change care, protocol match
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ENA: nurse-initiated protocols; ACEP: standardized triage protocols
- <sub>`emerge-407`, draft</sub>

</details>

<details>
<summary><b>Unidentified patient</b> (1)</summary>

**Link an unidentified patient to an old chart now, or keep the temporary name?**

- *When:* Triage · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Keep the temporary name / Link after two identifiers match / View the old chart without merging
- *It depends on:* source of the name, matching birth date or photo, blood already ordered, allergy risk, family on the way
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Joint Commission: patient identification
- <sub>`emerge-428`, draft</sub>

</details>

<details>
<summary><b>Unsafe discharge</b> (5)</summary>

**Admit an older adult who can't manage at home but has no acute illness?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home with next-day services and phone call / Observation with therapy and social work / Admit / Short-stay nursing facility
- *It depends on:* walking and toilet ability, confusion, change from last month, carer present tonight, missed injury or infection, home services
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACEP: Geriatric emergency department care
- <sub>`emerge-357`, checked by an AI acting as a specialist</sub>

**Call back a discharged patient when a culture or final imaging read differs from the plan?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Call and bring back tonight / Call and change treatment by phone / Message primary care for follow-up
- *It depends on:* result and organism, treatment given at the visit, age and immune status, symptoms by phone, working phone number, primary care access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`emerge-358`, checked by an AI acting as a specialist</sub>

**Discharge a patient whose heart rate or breathing rate is still abnormal with no cause found?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Discharge with next-day recheck / Observe and repeat vital signs / Further tests for clot, infection or bleeding
- *It depends on:* vital sign trend, age, usual values and medicines, pain or anxiety, tests done so far, ability to return
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`emerge-359`, checked by an AI acting as a specialist</sub>

**Hand over a starter supply of medicine, or rely on a prescription?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Prescription only / First doses given in hand / Full course supplied before leaving
- *It depends on:* harm if a dose is missed, pharmacy open, cost and insurance, transport, misuse risk, reading ability
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACEP: Geriatric emergency department care
- <sub>`emerge-360`, checked by an AI acting as a specialist</sub>

**Hold a patient with no home overnight, or discharge to the street or a shelter?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Shelter or medical respite with transport / Stay until morning social work / Admit for care that can't be done outside
- *It depends on:* weather, walking and wounds, medicine storage, mental state, shelter bed confirmed, time of night
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* Local policy
- <sub>`emerge-361`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Upper airway obstruction</b> (5)</summary>

**Use a bedside scope, order CT or go to the operating room for suspected adult epiglottitis?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Bedside flexible scope with airway team ready / CT neck with airway clinician present / Operating room first
- *It depends on:* stridor, drooling or muffled voice, ability to lie flat, oxygen level, speed of onset, possible abscess
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`emerge-362`, checked by an AI acting as a specialist</sub>

**Give oxygen by neck, face or both when a breathless patient has a neck opening and no history?**

- *When:* Diagnose · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Oxygen to both face and neck / Neck only with small mask or tube / Intubate by mouth if the upper airway is open
- *It depends on:* surgical records or alert bracelet, air movement at the neck, exhaled carbon dioxide at each site, oxygen level, voice prosthesis, scar pattern
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO-HNS: Tracheostomy care
- *Also faced in:* [Ear, nose and throat](ear-nose-and-throat.md)
- <sub>`emerge-363`, checked by an AI acting as a specialist</sub>

**Give nebulized epinephrine or put the tube back for stridor soon after a breathing tube is removed?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Nebulized epinephrine and steroid with close watch / High-flow oxygen or heliox as a short bridge / Reintubate with smaller tube and airway expert
- *It depends on:* breathing effort, oxygen level, time since removal, difficulty of the first intubation, secretions, alertness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`emerge-364`, checked by an AI acting as a specialist</sub>

**Suction, change or remove a blocked tracheostomy tube in a patient who cannot breathe?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Remove inner tube and suction / Change the tube / Remove the tube and give oxygen by mouth and neck / Intubate by mouth
- *It depends on:* whether a suction catheter passes, removable inner tube, days since surgery, oxygen level, whether the upper airway is open, child or adult
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO-HNS: Tracheostomy care
- *Documents:* [Clinical consensus statement: tracheostomy care](https://doi.org/10.1177/0194599812460376) (2013)
- <sub>`emerge-365`, checked by an AI acting as a specialist</sub>

**Which step next when back blows and thrusts fail to clear a choking adult?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Chest compressions with mouth checks once unresponsive / Laryngoscopy with forceps / Push the object into one lung with a tube / Front-of-neck access
- *It depends on:* still conscious or not, any air movement, object seen on laryngoscopy, object type, pregnancy or large body, equipment at hand
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: Adult basic life support
- *Documents:* [Part 7: Adult Basic Life Support: 2025 American Heart Association Guidelines for…](https://doi.org/10.1161/cir.0000000000001369) (2025)
- <sub>`emerge-366`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Upper GI bleeding</b> (3)</summary>

**Order CT angiography before endoscopy for gut bleeding in a patient with an aortic graft?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* CT angiography and vascular surgeon now / Endoscopy first / Straight to the operating room if unstable
- *It depends on:* time since graft, small warning bleed, fever or back pain, blood pressure, kidney function, vascular surgeon access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: Nonvariceal upper gastrointestinal bleeding
- <sub>`emerge-367`, checked by an AI acting as a specialist</sub>

**Discharge or admit after vomiting blood when the patient is now stable?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Discharge with outpatient endoscopy / Observation / Admit for early endoscopy
- *It depends on:* bleeding score, hemoglobin, urea, liver disease, anticoagulant use, melena
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACG: Upper gastrointestinal and ulcer bleeding
- *Documents:* [ACG Clinical Guideline: Upper Gastrointestinal and Ulcer Bleeding](https://doi.org/10.14309/ajg.0000000000001245) (2021)
- *Also faced in:* [Gastroenterology and liver](gastroenterology-and-liver.md)
- <sub>`emerge-119`, checked by an AI acting as a specialist</sub>

**Give erythromycin before endoscopy to a patient vomiting blood?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Erythromycin infusion before the scope / No prokinetic / Delay the scope for resuscitation first
- *It depends on:* time to endoscopy, QT interval, interacting drugs, fresh blood or clots, potassium level
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACG: Upper gastrointestinal and ulcer bleeding
- *Documents:* [ACG Clinical Guideline: Upper Gastrointestinal and Ulcer Bleeding](https://doi.org/10.14309/ajg.0000000000001245) (2021)
- <sub>`emerge-368`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Urinary catheter</b> (1)</summary>

**Does this older emergency patient need a bladder catheter, or will another way do?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Place a catheter with a removal date / Use an external device / Offer toilet help on a schedule / Empty the bladder once
- *It depends on:* retention on bladder scan, need for hourly urine, hip or pelvic fracture, skin wounds, confusion, mobility
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: catheter-associated urinary infection prevention
- <sub>`emerge-434`, draft</sub>

</details>

<details>
<summary><b>Variceal bleeding</b> (1)</summary>

**Intubate before endoscopy when a patient with cirrhosis is vomiting blood?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Endoscopy without intubation / Resuscitate then intubate / Balloon tamponade as bridge
- *It depends on:* alertness, rate of bleeding, blood pressure, oxygen level, aspiration risk, endoscopy timing
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AASLD: Portal hypertension and varices; ACG: Upper gastrointestinal and ulcer bleeding
- *Documents:* [AASLD Practice Guidance on risk stratification and management of portal hypertension and…](https://doi.org/10.1097/hep.0000000000000647) (2024)
- <sub>`emerge-120`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Violence toward staff</b> (1)</summary>

**Bring security or a behavior team in early when a patient shows warning signs of violence?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Usual care with a calm approach and pain relief / Move to a quiet observed room with a care plan / Behavior team or security close by now
- *It depends on:* shouting or threats, past violence here, drug or alcohol effect, confusion or pain, weapon risk, long wait or restrictions
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ENA: Workplace violence in emergency care; ACEP: Violence in the emergency department
- *Documents:* [Predictive Validity of Violence Screening Tools in Emergency and Psychiatric Services: A…](https://doi.org/10.1177/15248380251358224) (2026)
- <sub>`emerge-381`, draft</sub>

</details>

<details>
<summary><b>Vomiting in adults</b> (5)</summary>

**Order an ECG and troponin in an older or diabetic adult whose main symptom is vomiting?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* ECG alone / ECG with serial troponin / No heart tests
- *It depends on:* age, diabetes, known heart disease, sweating or breathlessness, upper belly or jaw discomfort, contacts with the same illness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: Chest pain evaluation
- <sub>`emerge-369`, checked by an AI acting as a specialist</sub>

**Scan for a blocked bowel when an adult vomits without diarrhea?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* CT now / Hernia check, treat and re-examine / Treat as stomach infection and discharge
- *It depends on:* past abdominal surgery, belly swelling, passing gas or stool, hernia, pain pattern, age
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: Suspected small bowel obstruction
- <sub>`emerge-370`, checked by an AI acting as a specialist</sub>

**Which antiemetic for an adult with a long QT interval?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Drug with little QT effect / Usual drug with ECG monitoring / Fluids and electrolytes first, then reassess
- *It depends on:* corrected QT, potassium and magnesium, other QT drugs, Parkinson disease, sedation risk, pregnancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: ondansetron label; FDA: droperidol label
- <sub>`emerge-371`, checked by an AI acting as a specialist</sub>

**Which drug for a vomiting flare in a patient with known diabetic stomach paralysis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Metoclopramide / Erythromycin / Haloperidol or droperidol
- *It depends on:* past response, QT interval, past movement side effects, ketones and glucose, opioid or weight-loss injection use, kidney function
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGA: Gastroparesis; FDA: metoclopramide label
- *Documents:* [AGA Clinical Practice Guideline on Management of Gastroparesis](https://doi.org/10.1053/j.gastro.2025.08.004) (2025)
- <sub>`emerge-372`, checked by an AI acting as a specialist</sub>

**Which drug for cannabis hyperemesis when ondansetron has not worked?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Haloperidol or droperidol / Capsaicin cream on the belly / Both together
- *It depends on:* QT interval, potassium level, past movement side effects, sedation, skin tolerance of cream, pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SAEM: Cannabinoid hyperemesis syndrome
- *Documents:* [Guidelines for Reasonable and Appropriate Care in the Emergency Department (GRACE-4): Alcohol…](https://doi.org/10.1111/acem.14911) (2024)
- <sub>`emerge-373`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Waiting for a psychiatric bed</b> (3)</summary>

**Restart all home medicines while a patient waits for a psychiatric bed?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Restart all confirmed medicines / Restart essential ones and check levels or retitrate / Hold until psychiatry or pharmacy review
- *It depends on:* confirmed medicine list, last doses taken, overdose or level results, QT interval, kidney function, clozapine or lithium use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACEP: Boarding of psychiatric patients
- <sub>`emerge-374`, checked by an AI acting as a specialist</sub>

**Keep one-to-one watching, or step down to regular checks while waiting?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continuous one-to-one / Video or shared sitter / Timed checks in a safe room
- *It depends on:* current suicidal intent, attempt in the department, room safety, agitation, leaving risk, days waiting
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Joint Commission: Suicide risk reduction
- <sub>`emerge-375`, checked by an AI acting as a specialist</sub>

**Reopen the medical workup when a patient waiting for a psychiatric bed becomes confused or feverish?**

- *When:* Monitor · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* New medical exam and tests now / Treat likely withdrawal or drug effect / Ask psychiatry to adjust treatment
- *It depends on:* new drugs given, stiffness or sweating, alcohol or sedative withdrawal, eating and drinking, vital sign trend, head injury
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACEP: Boarding of psychiatric patients; ACEP: Adult psychiatric patient
- <sub>`emerge-376`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Wide complex tachycardia</b> (1)</summary>

**Shock electrically or try an antiarrhythmic drug first when ventricular tachycardia is stable?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Synchronized cardioversion / Intravenous antiarrhythmic / Correct electrolytes and call cardiology
- *It depends on:* blood pressure trend, heart function, QT interval, symptom duration, sedation risk, potassium
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA/HRS: Ventricular arrhythmias; AHA: Adult tachycardia algorithm
- *Documents:* [Highlights of the 2025 American Heart Association Guidelines for CPR and ECC](https://cpr.heart.org/-/media/CPR-Files/2025-documents-for-cpr-heart-edits-posting/Resuscitation-Science/252500_Hghlghts_2025ECCGuidelines.pdf?sc_lang=en) (2025)
- <sub>`emerge-121`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Wound care</b> (6)</summary>

**Look further for glass, wood or plastic when the X-ray shows nothing?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Ultrasound / Explore under local anesthetic / CT or MRI / Return advice only
- *It depends on:* object material, patient feels something, wound depth, full view of the wound base, infection signs, body site
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`emerge-377`, checked by an AI acting as a specialist</sub>

**Close this wound now, delay closure or leave it open?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Close now / Delayed closure / Leave open / Surgical exploration
- *It depends on:* time since injury, contamination, bite source, body site, diabetes, tendon or joint involvement
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: Skin and soft tissue infections
- <sub>`emerge-122`, checked by an AI acting as a specialist</sub>

**Give antibiotics or explore a nail puncture of the foot?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Clean and recheck without antibiotics / Preventive antibiotic / X-ray and surgical exploration
- *It depends on:* depth, through a shoe sole, diabetes or poor blood flow, retained material, days since injury, bone or joint pain
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`emerge-378`, checked by an AI acting as a specialist</sub>

**Repair a cut ear or lip border here, or call a specialist?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Repair here / Repair here with drainage and pressure dressing / Facial surgeon tonight
- *It depends on:* cartilage showing, lip border crossed, tissue missing, blood collecting under ear skin, bite, child cooperation
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`emerge-379`, checked by an AI acting as a specialist</sub>

**Close this small clean cut with glue, strips, staples or stitches?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Glue / Adhesive strips / Staples / Stitches
- *It depends on:* body site, wound length and depth, skin tension, moisture or hair, age, cosmetic concern
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAFP: laceration repair
- <sub>`emerge-440`, draft</sub>

**Which day and place for taking out these stitches?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Early removal at a clinic / Later removal at a clinic / Wound check first, then removal / Home removal with a kit and teaching
- *It depends on:* body site, wound tension, diabetes or steroid use, signs of infection, stitch type, access to a clinic
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAFP: laceration repair
- <sub>`emerge-417`, draft</sub>

</details>

## Documents behind this page

255 of 439 decisions name a document. When one of these changes, the decisions that use it need another look.

<details>
<summary>See all 174 documents</summary>

| Document | From | Decisions | How far AI read it |
| :--- | :--- | ---: | :--- |
| [Highlights of the 2025 American Heart Association Guidelines for CPR and ECC](https://cpr.heart.org/-/media/CPR-Files/2025-documents-for-cpr-heart-edits-posting/Resuscitation-Science/252500_Hghlghts_2025ECCGuidelines.pdf?sc_lang=en) (2025) | AHA | 10 | AI read the summary |
| [Hyperglycemic Crises in Adults With Diabetes: A Consensus Report](https://doi.org/10.2337/dci24-0032) (2024) | ADA with EASD, JBDS, AACE and DTS | 9 | AI read the summary |
| [Part 10: Adult and Pediatric Special Circumstances of Resuscitation: 2025 American Heart Association Guidelines for Cardiopulmonary Resuscitation and Emergency Cardiovascular Care](https://doi.org/10.1161/cir.0000000000001380) (2025) | AHA | 9 | AI read the summary |
| [2021 AHA/ACC/ASE/CHEST/SAEM/SCCT/SCMR Guideline for the Evaluation and Diagnosis of Chest Pain: A Report of the American College of Cardiology/American Heart Association Joint Committee on Clinical Practice Guidelines](https://doi.org/10.1161/cir.0000000000001029) (2021) | AHA/ACC/ASE/CHEST/SAEM/SCCT/SCMR | 8 | AI read the summary |
| [Part 8: Pediatric Advanced Life Support: 2025 American Heart Association and American Academy of Pediatrics Guidelines for Cardiopulmonary Resuscitation and Emergency Cardiovascular Care](https://doi.org/10.1161/cir.0000000000001368) (2025) | AHA/AAP | 7 | AI read the summary |
| [2026 AHA/ACC/ACCP/ACEP/CHEST/SCAI/SHM/SIR/SVM/SVN Guideline for the Evaluation and Management of Acute Pulmonary Embolism in Adults: A Report of the American College of Cardiology/American Heart Association Joint Committee on Clinical Practice Guidelines](https://doi.org/10.1161/cir.0000000000001415) (2026) | AHA/ACC and partners | 6 | AI read the summary |
| [Practice Guidelines for the Diagnosis and Management of Skin and Soft Tissue Infections](https://academic.oup.com/cid/article/59/2/e10/2895845) (2014) | IDSA | 5 | AI saw it only in search results |
| [Surviving Sepsis Campaign: International Guidelines for Management of Sepsis and Septic Shock 2026](https://doi.org/10.1097/ccm.0000000000007075) (2026) | SCCM/ESICM | 5 | AI saw it only in search results |
| [Unscheduled Procedural Sedation Multidisciplinary Delphi Consensus Guidelines, Part 2: Clinical Practice](https://www.acmt.net/wp-content/uploads/2026/08/Part-2-Unscheduled-Procedural-Sedation.pdf) (2026) | ACEP and partners | 5 | AI opened the full text |
| [Wilderness Medical Society Clinical Practice Guidelines for the Treatment and Prevention of Drowning: 2024 Update](https://doi.org/10.1177/10806032241227460) (2024) | Wilderness Medical Society | 5 | AI read the summary |
| [2023 ACC/AHA/ACCP/HRS Guideline for the Diagnosis and Management of Atrial Fibrillation: A Report of the American College of Cardiology/American Heart Association Joint Committee on Clinical Practice Guidelines](https://doi.org/10.1161/cir.0000000000001193) (2024) | ACC/AHA/ACCP/HRS | 4 | AI opened the full text |
| [2025 ACC/AHA/ACEP/NAEMSP/SCAI Guideline for the Management of Patients With Acute Coronary Syndromes: A Report of the American College of Cardiology/American Heart Association Joint Committee on Clinical Practice Guidelines](https://doi.org/10.1161/cir.0000000000001309) (2025) | ACC/AHA | 4 | AI read the summary |
| [2026 guideline updates for acute pulmonary embolism](https://doi.org/10.1016/j.ajem.2026.11.033) (2026) | Am J Emerg Med (review) | 4 | AI read the summary |
| [Part 9: Adult Advanced Life Support: 2025 American Heart Association Guidelines for Cardiopulmonary Resuscitation and Emergency Cardiovascular Care](https://doi.org/10.1161/cir.0000000000001376) (2025) | AHA | 4 | AI read the summary |
| [Rhabdomyolysis: an American Association for the Surgery of Trauma Critical Care Committee Clinical Consensus Document](https://doi.org/10.1136/tsaco-2021-000836) (2022) | AAST | 4 | AI opened the full text |
| [2015 ACC/AHA/HRS Guideline for the Management of Adult Patients With Supraventricular Tachycardia: A Report of the American College of Cardiology/American Heart Association Task Force on Clinical Practice Guidelines and the Heart Rhythm Society](https://doi.org/10.1161/cir.0000000000000311) (2016) | ACC/AHA/HRS | 3 | AI saw it only in search results |
| [2018 ACC/AHA/HRS Guideline on the Evaluation and Management of Patients With Bradycardia and Cardiac Conduction Delay: A Report of the American College of Cardiology/American Heart Association Task Force on Clinical Practice Guidelines and the Heart Rhythm Society](https://doi.org/10.1161/cir.0000000000000628) (2019) | ACC/AHA/HRS | 3 | AI saw it only in search results |
| [2022 ACC/AHA Guideline for the Diagnosis and Management of Aortic Disease: A Report of the American Heart Association/American College of Cardiology Joint Committee on Clinical Practice Guidelines](https://doi.org/10.1161/cir.0000000000001106) (2022) | ACC/AHA | 3 | AI opened the full text |
| [2022 American Society of Anesthesiologists Practice Guidelines for Management of the Difficult Airway](https://doi.org/10.1097/aln.0000000000004002) (2022) | ASA | 3 | AI read the summary |
| [2025 AHA/ACC/AANP/AAPA/ABC/ACCP/ACPM/AGS/AMA/ASPC/NMA/PCNA/SGIM Guideline for the Prevention, Detection, Evaluation and Management of High Blood Pressure in Adults: A Report of the American College of Cardiology/American Heart Association Joint Committee on Clinical Practice Guidelines](https://doi.org/10.1161/cir.0000000000001356) (2025) | AHA/ACC | 3 | AI read the summary |
| [2025 guideline update to acute treatment of migraine for adults in the emergency department: The American Headache Society evidence assessment of parenteral pharmacotherapies](https://doi.org/10.1111/head.70016) (2026) | American Headache Society | 3 | AI read the summary |
| [Acute management of croup in the emergency department](https://cps.ca/en/documents/position/acute-management-of-croup) (2017) | CPS | 3 | AI saw it only in search results |
| [Clinical Policy: Critical Issues in the Diagnosis and Management of the Adult Psychiatric Patient in the Emergency Department](https://doi.org/10.1016/j.annemergmed.2017.01.036) (2017) | ACEP | 3 | AI saw it only in search results |
| [Clinical Policy: Critical Issues in the Management of Adult Patients Presenting to the Emergency Department With Mild Traumatic Brain Injury: Approved by ACEP Board of Directors, February 1, 2023 Clinical Policy Endorsed by the Emergency Nurses Association (April 5, 2023)](https://doi.org/10.1016/j.annemergmed.2023.01.014) (2023) | ACEP | 3 | AI read the summary |
| [Clinical Practice Guidelines for the Prevention and Treatment of Frostbite: 2024 Update](https://journals.sagepub.com/doi/full/10.1177/10806032231222359) (2024) | Wilderness Medical Society | 3 | AI opened the full text |
| [Consensus guideline: Pre-hospital management of decompression illness: expert review of key principles and controversies](https://pubmed.ncbi.nlm.nih.gov/30028914/) (2018) | UHMS/Divers Alert Network | 3 | AI read the summary |
| [Critical Issues in the Evaluation and Management of Adult Patients Presenting to the Emergency Department With Acute Heart Failure Syndromes](https://guidelinecentral.com/guideline/1971959) (2022) | ACEP | 3 | AI read the summary |
| [Guidelines for Reasonable and Appropriate Care in the Emergency Department (GRACE-4): Alcohol use disorder and cannabinoid hyperemesis syndrome management in the emergency department](https://doi.org/10.1111/acem.14911) (2024) | SAEM | 3 | AI read the summary |
| [Part 3: Ethics: 2025 American Heart Association Guidelines for Cardiopulmonary Resuscitation and Emergency Cardiovascular Care](https://doi.org/10.1161/cir.0000000000001371) (2025) | AHA | 3 | AI read the summary |
| [Prehospital Trauma Compendium: Prehospital Management of Adults with Traumatic Out-of-Hospital Circulatory Arrest - A Joint Position Statement and Resource Document of NAEMSP, ACS-COT, and ACEP](https://doi.org/10.1080/10903127.2024.2428668) (2025) | NAEMSP/ACS-COT/ACEP | 3 | AI read the summary |
| [2026 Guideline for the Early Management of Patients With Acute Ischemic Stroke: A Guideline From the American Heart Association/American Stroke Association](https://doi.org/10.1161/str.0000000000000513) (2026) | AHA/ASA | 2 | AI read the summary |
| [ACG Clinical Guideline: Upper Gastrointestinal and Ulcer Bleeding](https://doi.org/10.14309/ajg.0000000000001245) (2021) | ACG | 2 | AI read the summary |
| [ACR Appropriateness Criteria® Acute Shoulder Pain: 2024 Update](https://doi.org/10.1016/j.jacr.2025.02.015) (2025) | ACR | 2 | AI read the summary |
| [Anaphylaxis: A 2023 practice parameter update](https://doi.org/10.1016/j.anai.2023.09.015) (2024) | AAAAI/ACAAI | 2 | AI read the summary |
| [Antiretroviral Postexposure Prophylaxis After Sexual, Injection Drug Use, or Other Nonoccupational Exposure to HIV - CDC Recommendations, United States, 2025](https://doi.org/10.15585/mmwr.rr7401a1) (2025) | CDC | 2 | AI opened the full text |
| [Centers for Disease Control and Prevention Guideline on the Diagnosis and Management of Mild Traumatic Brain Injury Among Children](https://doi.org/10.1001/jamapediatrics.2018.2853) (2018) | CDC | 2 | AI saw it only in search results |
| [Clinical Policy: Critical Issues Related to Opioids in Adult Patients Presenting to the Emergency Department](https://doi.org/10.1016/j.annemergmed.2020.06.049) (2020) | ACEP | 2 | AI read the summary |
| [Clinical Policy: Critical Issues in the Evaluation and Management of Emergency Department Patients With Suspected Appendicitis: Approved by ACEP Board of Directors February 1, 2023](https://doi.org/10.1016/j.annemergmed.2023.01.015) (2023) | ACEP | 2 | AI saw it only in search results |
| [Clinical Policy: Critical Issues in the Evaluation and Management of Emergency Department Patients With Suspected Non-ST-Elevation Acute Coronary Syndromes](https://doi.org/10.1016/j.annemergmed.2018.07.045) (2018) | ACEP | 2 | AI read the summary |
| [Clinical Policy: Critical Issues in the Initial Evaluation and Management of Patients Presenting to the Emergency Department in Early Pregnancy](https://doi.org/10.1016/j.annemergmed.2016.11.002) (2017) | ACEP | 2 | AI saw it only in search results |
| [Clinical Policy: Critical Issues in the Management of Adult Patients Requiring Endotracheal Intubation in the Emergency Department](https://www.acep.org/patient-care/clinical-policies/endotracheal-intubation) (2025) | ACEP | 2 | AI opened the full text |
| [Diagnosis, evaluation, and treatment of hyponatremia: expert panel recommendations](https://doi.org/10.1016/j.amjmed.2013.07.006) (2013) | US expert panel | 2 | AI read the summary |
| [European Society of Endocrinology and Endocrine Society Joint Clinical Guideline: Diagnosis and Therapy of Glucocorticoid-induced Adrenal Insufficiency](https://doi.org/10.1210/clinem/dgae250) (2024) | European Society of Endocrinology/Endocrine Society | 2 | AI opened the full text |
| [Evaluation and Management of Well-Appearing Febrile Infants 8 to 60 Days Old](https://doi.org/10.1542/peds.2021-052228) (2021) | AAP | 2 | AI read the summary |
| [Gestational Hypertension and Preeclampsia: ACOG Practice Bulletin, Number 222](https://doi.org/10.1097/aog.0000000000003891) (2020) | ACOG | 2 | AI read the summary |
| [Hemodialysis Emergencies: Core Curriculum 2021](https://doi.org/10.1053/j.ajkd.2020.11.024) (2021) | National Kidney Foundation (AJKD core curriculum) | 2 | AI read the summary |
| [Human Trafficking Awareness in the Emergency Care Setting: Joint Position Statement](https://doi.org/10.1097/jfn.0000000000000504) (2024) | ENA and partners | 2 | AI saw it only in search results |
| [Recommendations for the Medical/Radiographic Evaluation of Acute Adult/Adolescent Non/Near Fatal Strangulation](https://allianceforhope.com/file-downloads/616) (2022) | Training Institute on Strangulation Prevention | 2 | AI saw it only in search results |
| [Society of Critical Care Medicine Clinical Practice Guidelines for Rapid Sequence Intubation in the Critically Ill Adult Patient](https://doi.org/10.1097/ccm.0000000000006000) (2023) | SCCM | 2 | AI read the summary |
| [Surgical Management of Kidney and Ureteral Stones: AUA Guideline (2026) Part I: Evaluation and Treatment of Patients With Kidney and/or Ureteral Stones](https://doi.org/10.1097/ju.0000000000004842) (2026) | AUA | 2 | AI read the summary |
| [Surviving Sepsis Campaign International Guidelines for the Management of Sepsis and Septic Shock in Children 2026](https://doi.org/10.1097/pcc.0000000000003927) (2026) | SCCM | 2 | AI read the summary |
| [The ASAM Clinical Practice Guideline on Alcohol Withdrawal Management](https://doi.org/10.1097/adm.0000000000000668) (2020) | ASAM | 2 | AI saw it only in search results |
| [Wilderness Medical Society Clinical Practice Guidelines for the Out-of-Hospital Evaluation and Treatment of Accidental Hypothermia: 2019 Update](https://doi.org/10.1016/j.wem.2019.10.002) (2019) | Wilderness Medical Society | 2 | AI read the summary |
| [Wilderness Medical Society practice guidelines for the prevention and treatment of lightning injuries: 2014 update](https://doi.org/10.1016/j.wem.2014.08.011) (2014) | Wilderness Medical Society | 2 | AI read the summary |
| ['Medical Clearance' of Patients With Acute Mental Health Needs in the Emergency Department: A Literature Review and Practice Recommendations](https://pubmed.ncbi.nlm.nih.gov/31978283/) (2019) | Wisconsin ACEP and Wisconsin Psychiatric Association | 1 | AI read the summary |
| [2017 ACC/AHA/HRS Guideline for the Evaluation and Management of Patients With Syncope: Executive Summary: A Report of the American College of Cardiology/American Heart Association Task Force on Clinical Practice Guidelines and the Heart Rhythm Society](https://doi.org/10.1161/cir.0000000000000498) (2017) | ACC/AHA/HRS | 1 | AI saw it only in search results |
| [2017 Infectious Diseases Society of America Clinical Practice Guidelines for the Diagnosis and Management of Infectious Diarrhea](https://doi.org/10.1093/cid/cix669) (2017) | IDSA | 1 | AI read the summary |
| [2020 ACC Expert Consensus Decision Pathway on Management of Bleeding in Patients on Oral Anticoagulants: A Report of the American College of Cardiology Solution Set Oversight Committee](https://doi.org/10.1016/j.jacc.2020.04.053) (2020) | ACC | 1 | AI saw it only in search results |
| [2020 Focused Updates to the Asthma Management Guidelines: A Report from the National Asthma Education and Prevention Program Coordinating Committee Expert Panel Working Group](https://doi.org/10.1016/j.jaci.2020.10.003) (2020) | NIH | 1 | AI read the summary |
| [2025 Concise Clinical Guidance: An ACC Expert Consensus Statement on the Evaluation and Management of Cardiogenic Shock: A Report of the American College of Cardiology Solution Set Oversight Committee](https://doi.org/10.1016/j.jacc.2025.02.018) (2025) | ACC | 1 | AI saw it only in search results |
| [2026 Guideline for the Management of Spontaneous Intracerebral Hemorrhage: A Guideline From the American Heart Association/American Stroke Association](https://doi.org/10.1161/str.0000000000000541) (2026) | AHA/ASA | 1 | AI read the summary |
| [510(k) K223504: Ceribell Status Epilepticus Monitor](https://www.accessdata.fda.gov/cdrh_docs/pdf22/K223504.pdf) (2023) | FDA | 1 | AI saw it only in search results |
| [AARC and PALISI Clinical Practice Guideline: Pediatric Critical Asthma](https://doi.org/10.1089/respcare.12897) (2025) | AARC/PALISI | 1 | AI read the summary |
| [AASLD Practice Guidance on risk stratification and management of portal hypertension and varices in cirrhosis](https://doi.org/10.1097/hep.0000000000000647) (2024) | AASLD | 1 | AI saw it only in search results |
| [ACOG Clinical Practice Update: Use of Nonsurgical Hemorrhage-Control Devices for Postpartum Hemorrhage Management](https://doi.org/10.1097/aog.0000000000006024) (2025) | ACOG | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Acute Hand and Wrist Trauma](https://doi.org/10.1016/j.jacr.2019.02.029) (2019) | ACR | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Acute Hip Pain: 2024 Update](https://doi.org/10.1016/j.jacr.2025.02.039) (2025) | ACR | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Acute Onset Flank Pain-Suspicion of Stone Disease (Urolithiasis)](https://doi.org/10.1016/j.jacr.2023.08.020) (2023) | ACR | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Acute Pelvic Pain in the Reproductive Age Group: 2023 Update](https://doi.org/10.1016/j.jacr.2024.02.014) (2024) | ACR | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Acute Pyelonephritis: 2022 Update](https://doi.org/10.1016/j.jacr.2022.09.017) (2022) | ACR | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Acute Spinal Trauma: 2024 Update](https://doi.org/10.1016/j.jacr.2025.02.013) (2025) | ACR | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Altered Mental Status, Coma, Delirium, and Psychosis: 2024 Update](https://doi.org/10.1016/j.jacr.2024.08.018) (2024) | ACR | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Central Venous Access Device and Site Selection](https://doi.org/10.1016/j.jacr.2023.02.021) (2023) | ACR | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Head Trauma: 2021 Update](https://doi.org/10.1016/j.jacr.2021.01.006) (2021) | ACR | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Low Back Pain: 2021 Update](https://doi.org/10.1016/j.jacr.2021.08.002) (2021) | ACR | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Major Blunt Trauma: Update 2025](https://doi.org/10.1016/j.jacr.2026.01.030) (2026) | ACR | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Rib Fractures](https://doi.org/10.1016/j.jacr.2019.02.019) (2019) | ACR | 1 | AI read the summary |
| [AGA Clinical Practice Guideline on Management of Gastroparesis](https://doi.org/10.1053/j.gastro.2025.08.004) (2025) | AGA | 1 | AI read the summary |
| [American Academy of Orthopaedic Surgeons/American Society for Surgery of the Hand Clinical Practice Guideline Summary Management of Distal Radius Fractures](https://doi.org/10.5435/jaaos-d-21-00719) (2022) | AAOS/ASSH | 1 | AI opened the full text |
| [American Association for the Surgery of Trauma/American College of Surgeons Committee on Trauma: Clinical protocol for damage-control resuscitation for the adult trauma patient](https://doi.org/10.1097/ta.0000000000004088) (2024) | AAST/ACS-COT | 1 | AI read the summary |
| [American Society of Hematology 2020 guidelines for sickle cell disease: management of acute and chronic pain](https://doi.org/10.1182/bloodadvances.2020001851) (2020) | ASH | 1 | AI opened the full text |
| [An Opt-Out Emergency Department Screening Intervention Leads to Major Increases in Diagnosis of Syphilis.](https://doi.org/10.1093/ofid/ofae490) (2024) | US emergency department study (Open Forum Infectious Diseases) | 1 | AI read the summary |
| [Analyzer TBI Test Information Sheet](https://health.mil/Reference-Center/Technical-Documents/2025/07/24/Analyzer-TBI-Test-Information-Sheet) (2025) | Traumatic Brain Injury Center of Excellence (DoD) | 1 | AI saw it only in search results |
| [Appropriate Air Medical Services Utilization and Recommendations for Integration of Air Medical Services Resources into the EMS System of Care: A Joint Position Statement and Resource Document of NAEMSP, ACEP, and AMPA](https://doi.org/10.1080/10903127.2021.1967534) (2021) | NAEMSP/ACEP/AMPA | 1 | AI read the summary |
| [As-needed inhaled corticosteroids in asthma: an official American Thoracic Society Clinical Practice Guideline](https://doi.org/10.1093/ajrccm/aamag577) (2027) | ATS | 1 | AI read the summary |
| [Battery Ingestion Triage and Treatment Guideline](https://www.poison.org:443/battery/guideline) (2018) | National Capital Poison Center | 1 | AI saw it only in search results |
| [Best Practices Guidelines: Geriatric Trauma Management](https://ww2.facs.org/media/ubyj2ubl/best-practices-guidelines-geriatric-trauma.pdf) (2023) | ACS | 1 | AI opened the full text |
| [Bronchiolitis: Recommendations for diagnosis, monitoring and management of children one to 24 months of age](https://cps.ca/en/documents/position/bronchiolitis) (2021) | CPS | 1 | AI saw it only in search results |
| [CAEP Position Statement Executive Summary : Where is the love? Intimate partner violence (IPV) in the Emergency Department (ED)](https://doi.org/10.1007/s43678-022-00386-x) (2022) | CAEP | 1 | AI saw it only in search results |
| [Clinical Guidance for Wound Management to Prevent Tetanus](https://www.cdc.gov/tetanus/hcp/clinical-guidance/index.html) (2026) | CDC | 1 | AI opened the full text |
| [Clinical Guidelines for Diagnosis and Treatment of Botulism, 2021](https://doi.org/10.15585/mmwr.rr7002a1) (2021) | CDC | 1 | AI opened the full text |
| [Clinical Policy: A Critical Issue in the Outpatient Management of Adult Patients Presenting to the Emergency Department With Asymptomatic Elevated Blood Pressure: Approved by the ACEP Board of Directors January 22, 2025](https://doi.org/10.1016/j.annemergmed.2024.09.016) (2025) | ACEP | 1 | AI saw it only in search results |
| [Clinical Policy: Critical Issues in the Evaluation and Management of Adult Out-of-Hospital or Emergency Department Patients Presenting With Severe Agitation: Approved by the ACEP Board of Directors, October 6, 2023](https://doi.org/10.1016/j.annemergmed.2023.09.010) (2024) | ACEP | 1 | AI saw it only in search results |
| [Clinical Policy: Critical Issues in the Evaluation and Management of Adult Patients Presenting to the Emergency Department With Acute Headache](https://doi.org/10.1016/j.annemergmed.2019.07.009) (2019) | ACEP | 1 | AI saw it only in search results |
| [Clinical Policy: Critical Issues in the Management of Adult Patients Presenting to the Emergency Department With Seizures: Approved by the ACEP Board of Directors, April 17, 2024](https://doi.org/10.1016/j.annemergmed.2024.02.018) (2024) | ACEP | 1 | AI saw it only in search results |
| [Clinical Policy: Use of Thrombolytics for the Management of Acute Ischemic Stroke in the Emergency Department](https://doi.org/10.1016/j.annemergmed.2024.07.023) (2024) | ACEP | 1 | AI saw it only in search results |
| [Clinical Practice Guideline by the Pediatric Infectious Diseases Society (PIDS) and the Infectious Diseases Society of America (IDSA): 2023 Guideline on Diagnosis and Management of Acute Bacterial Arthritis in Pediatrics](https://doi.org/10.1093/jpids/piad089) (2024) | PIDS/IDSA | 1 | AI read the summary |
| [Clinical Practice Guideline for the Diagnosis and Treatment of Urinary Tract Infection in Children From 8 Days to 5 Years of Age](https://doi.org/10.1542/peds.2026-078565) (2026) | AAP | 1 | AI read the summary |
| [Clinical Practice Guideline: Nosebleed (Epistaxis)](https://doi.org/10.1177/0194599819890327) (2020) | American Academy of Otolaryngology-Head and Neck Surgery | 1 | AI read the summary |
| [Clinical Practice Guidelines by Infectious Diseases Society of America (IDSA): 2025 Guidelines on Management and Treatment of Complicated Urinary Tract Infections--Duration of Antibiotics for Complicated UTI](https://doi.org/10.1093/cid/ciaf462) (2026) | IDSA | 1 | AI read the summary |
| [Clinical Practice Guidelines by Infectious Diseases Society of America: 2025 Guideline on Management and Treatment of Complicated Urinary Tract Infections-Selection of Antibiotic Therapy for Complicated Urinary Tract Infections](https://doi.org/10.1093/cid/ciaf460) (2026) | IDSA | 1 | AI read the summary |
| [Clinical Practice Guidelines by the Infectious Diseases Society of America (IDSA), American Academy of Neurology (AAN), and American College of Rheumatology (ACR): 2020 Guidelines for the Prevention, Diagnosis and Treatment of Lyme Disease](https://doi.org/10.1093/cid/ciaa1215) (2021) | IDSA/AAN/ACR | 1 | AI read the summary |
| [Clinical consensus statement: tracheostomy care](https://doi.org/10.1177/0194599812460376) (2013) | American Academy of Otolaryngology-Head and Neck Surgery | 1 | AI read the summary |
| [Clinical policy: critical issues in the evaluation and management of adult patients with suspected acute nontraumatic thoracic aortic dissection](https://doi.org/10.1016/j.annemergmed.2014.11.002) (2015) | ACEP | 1 | AI saw it only in search results |
| [Clinical practice guideline for the diagnosis and management of acute bacterial sinusitis in children aged 1 to 18 years](https://doi.org/10.1542/peds.2013-1071) (2013) | AAP | 1 | AI read the summary |
| [Clinical practice guideline: the diagnosis, management, and prevention of bronchiolitis](https://doi.org/10.1542/peds.2014-2742) (2014) | AAP | 1 | AI read the summary |
| [Clinical practice guidelines for the diagnosis and management of intravascular catheter-related infection: 2009 Update by the Infectious Diseases Society of America](https://doi.org/10.1086/599376) (2009) | IDSA | 1 | AI read the summary |
| [Conjunctivitis Preferred Practice Pattern](https://doi.org/10.1016/j.ophtha.2023.12.037) (2024) | AAO | 1 | AI saw it only in search results |
| [DEN230036 Sepsis ImmunoScore](https://www.accessdata.fda.gov/cdrh_docs/pdf23/DEN230036.pdf) (2024) | FDA | 1 | AI saw it only in search results |
| [DEN250044 Queen of Hearts (ACS AI ECG Model)](https://www.accessdata.fda.gov/cdrh_docs/pdf25/DEN250044.pdf) (2026) | FDA | 1 | AI opened the full text |
| [Development of consensus guidelines for classification of emergent neonatal transports using a Delphi process](https://doi.org/10.1038/s41372-026-02900-w) (2026) | Children's Hospitals Neonatal Consortium | 1 | AI read the summary |
| [Development of the SaFETy Score: A Clinical Screening Tool for Predicting Future Firearm Violence Risk.](https://doi.org/10.7326/M16-1927) (2017) | SaFETy score study (Annals of Internal Medicine) | 1 | AI read the summary |
| [Diagnosis and Management of Cerebral Venous Thrombosis: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/str.0000000000000456) (2024) | AHA | 1 | AI read the summary |
| [Diagnosis, Workup, Risk Reduction of Transient Ischemic Attack in the Emergency Department Setting: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/str.0000000000000418) (2023) | AHA | 1 | AI read the summary |
| [EMS Care of Adult Hospice Patients- a Position Statement and Resource Document of NAEMSP and AAHPM](https://doi.org/10.1080/10903127.2023.2193978) (2023) | NAEMSP/AAHPM | 1 | AI read the summary |
| [EMS Care of Survivors of Sexual Assault - A Position Statement and Resource Document of NAEMSP](https://doi.org/10.1080/10903127.2025.2579074) (2026) | NAEMSP | 1 | AI read the summary |
| [Emergency department thoracotomy in children: A Pediatric Trauma Society, Western Trauma Association, and Eastern Association for the Surgery of Trauma systematic review and practice management guideline](https://doi.org/10.1097/ta.0000000000003879) (2023) | Pediatric Trauma Society/WTA/EAST | 1 | AI read the summary |
| [European Academy of Neurology/Peripheral Nerve Society Guideline on diagnosis and treatment of Guillain-Barré syndrome](https://doi.org/10.1111/ene.16073) (2023) | EAN/Peripheral Nerve Society | 1 | AI read the summary |
| [Evidence-Based Management of Sickle Cell Disease: Expert Panel Report, 2014](https://www.nhlbi.nih.gov/health-topics/evidence-based-management-sickle-cell-disease) (2014) | NIH (NHLBI) | 1 | AI saw it only in search results |
| [Evidence-based clinical practice guidelines on postdural puncture headache: a consensus report from a multisociety international working group](https://doi.org/10.1136/rapm-2023-104817) (2024) | ASRA and partner societies | 1 | AI read the summary |
| [Frailty assessment tools in the emergency department: A geriatric emergency department guidelines 2.0 scoping review.](https://doi.org/10.1002/emp2.13084) (2024) | Geriatric ED Guidelines 2.0 | 1 | AI read the summary |
| [Geriatric trauma triage: A Western Trauma Association critical decisions algorithm](https://doi.org/10.1097/ta.0000000000005181) (2026) | WTA | 1 | AI saw it only in search results |
| [Guideline No. 431: Postpartum Hemorrhage and Hemorrhagic Shock](https://doi.org/10.1016/j.jogc.2022.10.002) (2022) | SOGC | 1 | AI read the summary |
| [Guidelines for Burn Patient Referral](https://ameriburn.org/burnreferral) (2025) | ABA | 1 | AI saw it only in search results |
| [Guidelines for Reasonable and Appropriate Care in the Emergency Department 2 (GRACE-2): Low-risk, recurrent abdominal pain in the emergency department](https://doi.org/10.1111/acem.14495) (2022) | SAEM (GRACE-2) | 1 | AI read the summary |
| [Guidelines for reasonable and appropriate care in the emergency department 3 (GRACE-3): Acute dizziness and vertigo in the emergency department](https://doi.org/10.1111/acem.14728) (2023) | SAEM | 1 | AI read the summary |
| [Health Alert Network CDCHAN-00533: increase in rabies exposures and post-exposure prophylaxis errors](https://www.cdc.gov/han/php/notices/han00533.html) (2026) | CDC | 1 | AI saw it only in search results |
| [Human Trafficking and Exploitation of Children and Adolescents: Policy Statement](https://doi.org/10.1542/peds.2025-072214) (2025) | AAP | 1 | AI read the summary |
| [Hyperbaric Treatment of Air or Gas Embolism: Current Recommendations](https://pubmed.ncbi.nlm.nih.gov/40249721/) (2025) | UHMS | 1 | AI read the summary |
| [Hyperbaric treatment for decompression sickness: current recommendations](https://pubmed.ncbi.nlm.nih.gov/31683368/) (2019) | UHMS | 1 | AI read the summary |
| [Implementation of Columbia Suicide Severity Rating Scale (C-SSRS) as a Universal Suicide Risk Screening tool in a High Volume Emergency Department.](https://doi.org/10.1080/13811118.2022.2066495) (2023) | Archives of Suicide Research (single-hospital study) | 1 | AI read the summary |
| [Implementation of an Atrial Fibrillation Decision Aid Care Pathway in the Emergency Department Reduces Atrial Fibrillation Hospitalizations.](https://doi.org/10.1161/CIRCOUTCOMES.122.009808) (2023) | North Carolina hospital study (Circulation: Cardiovascular Quality and Outcomes) | 1 | AI read the summary |
| [International Association of Dental Traumatology guidelines for the management of traumatic dental injuries: 2. Avulsion of permanent teeth](https://doi.org/10.1111/edt.12573) (2020) | IADT | 1 | AI read the summary |
| [Joint Statement on Lights &amp; Siren Vehicle Operations on Emergency Medical Services Responses](https://doi.org/10.1080/10903127.2022.2044417) (2022) | NAEMSP and partners | 1 | AI saw it only in search results |
| [K223491 Critical Care Suite with Pneumothorax Detection AI Algorithm, Critical Care Suite 2.1](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfPMN/pmn.cfm?ID=K223491) (2023) | FDA | 1 | AI saw it only in search results |
| [KDOQI Clinical Practice Guideline for Vascular Access: 2019 Update](https://doi.org/10.1053/j.ajkd.2019.12.001) (2020) | NKF | 1 | AI read the summary |
| [Management of Acetaminophen Poisoning in the US and Canada: A Consensus Statement](https://doi.org/10.1001/jamanetworkopen.2023.27739) (2023) | America's Poison Centers, AACT, ACMT, CAPCC | 1 | AI read the summary |
| [Management of Hip Fractures in Older Adults](https://guidelinecentral.com/guideline/9553) (2021) | AAOS | 1 | AI saw it only in search results |
| [Management of Immune-Related Adverse Events in Patients Treated With Immune Checkpoint Inhibitor Therapy: ASCO Guideline Update](https://doi.org/10.1200/jco.21.01440) (2021) | ASCO | 1 | AI read the summary |
| [Management of Patients With Acute Lower Gastrointestinal Bleeding: An Updated ACG Guideline](https://doi.org/10.14309/ajg.0000000000002130) (2023) | ACG | 1 | AI read the summary |
| [Management of rhabdomyolysis: A practice management guideline from the Eastern Association for the Surgery of Trauma](https://doi.org/10.1016/j.amjsurg.2021.11.022) (2022) | EAST | 1 | AI read the summary |
| [Non-surgical management and analgesia strategies for older adults with multiple rib fractures: A systematic review, meta-analysis, and joint practice management guideline from the Eastern Association for the Surgery of Trauma and the Chest Wall Injury Society](https://doi.org/10.1097/ta.0000000000003830) (2023) | EAST/Chest Wall Injury Society | 1 | AI read the summary |
| [Outpatient Management of Fever and Neutropenia in Adults Treated for Malignancy: American Society of Clinical Oncology and Infectious Diseases Society of America Clinical Practice Guideline Update](https://doi.org/10.1200/jco.2017.77.6211) (2018) | ASCO/IDSA | 1 | AI read the summary |
| [PECARN prediction rule for cervical spine imaging of children presenting to the emergency department with blunt trauma: a multicentre prospective observational study.](https://doi.org/10.1016/S2352-4642%2824%2900104-4) (2024) | PECARN | 1 | AI read the summary |
| [Part 5: Neonatal Resuscitation: 2025 American Heart Association and American Academy of Pediatrics Guidelines for Cardiopulmonary Resuscitation and Emergency Cardiovascular Care](https://doi.org/10.1161/cir.0000000000001367) (2025) | AHA/AAP | 1 | AI read the summary |
| [Part 6: Pediatric Basic Life Support: 2025 American Heart Association and American Academy of Pediatrics Guidelines for Cardiopulmonary Resuscitation and Emergency Cardiovascular Care](https://doi.org/10.1161/cir.0000000000001370) (2025) | AHA/AAP | 1 | AI read the summary |
| [Part 7: Adult Basic Life Support: 2025 American Heart Association Guidelines for Cardiopulmonary Resuscitation and Emergency Cardiovascular Care](https://doi.org/10.1161/cir.0000000000001369) (2025) | AHA | 1 | AI read the summary |
| [Physical and Occupational Therapist Evaluations for Fall Prevention in the Emergency Department: A Geriatric ED Guidelines 2.0 Systematic Review](https://doi.org/10.1111/acem.70201) (2026) | Geriatric ED Guidelines 2.0 | 1 | AI opened the full text |
| [Practice guidelines for the management of bacterial meningitis](https://doi.org/10.1086/425368) (2004) | IDSA | 1 | AI saw it only in search results |
| [Predictive Validity of Violence Screening Tools in Emergency and Psychiatric Services: A Systematic Review.](https://doi.org/10.1177/15248380251358224) (2026) | Systematic review (Trauma, Violence and Abuse) | 1 | AI read the summary |
| [Prehospital Care of Older Adults Following Perceived Low-Acuity Falls and Related "Lift Assist" Encounters: An NAEMSP Position Statement and Resource Document](https://doi.org/10.1080/10903127.2026.2748380) (2026) | NAEMSP | 1 | AI read the summary |
| [Prehospital Trauma Compendium: Prehospital Management of Pediatric Traumatic Out-of-Hospital Circulatory Arrest - A Joint Position Statement and Resource Document of NAEMSP, ACS-COT, ACEP, and AAP](https://doi.org/10.1542/peds.2026-079371) (2026) | NAEMSP/ACS-COT/ACEP/AAP | 1 | AI read the summary |
| [Prehospital Trauma Compendium: Prehospital Management of Spinal Cord Injuries - A NAEMSP Comprehensive Review and Analysis of the Literature](https://doi.org/10.1080/10903127.2025.2541258) (2025) | NAEMSP | 1 | AI read the summary |
| [Prehospital Trauma Compendium: Traumatic Pneumothorax Care: Position Statement and Resource Document of NAEMSP](https://doi.org/10.1080/10903127.2024.2416978) (2024) | NAEMSP | 1 | AI read the summary |
| [Prospective validation of a clinical decision rule to identify patients presenting to the emergency department with chest pain who can safely be removed from cardiac monitoring.](https://doi.org/10.1503/cmaj.160742) (2017) | Ottawa research group (CMAJ) | 1 | AI read the summary |
| [Rabies Post-exposure Prophylaxis Guidance](https://www.cdc.gov/rabies/hcp/clinical-care/post-exposure-prophylaxis.html) (2026) | CDC | 1 | AI opened the full text |
| [Recommended Guidelines of the American Association of Endodontists for the Treatment of Traumatic Dental Injuries](https://doi.org/10.1016/j.joen.2026.04.002) (2026) | AAE | 1 | AI saw it only in search results |
| [Red Blood Cell Transfusion: 2023 AABB International Guidelines](https://doi.org/10.1001/jama.2023.12914) (2023) | AABB | 1 | AI read the summary |
| [Red Cell Transfusion in Acute Myocardial Infarction: AABB International Clinical Practice Guidelines](https://doi.org/10.7326/annals-25-00706) (2025) | AABB | 1 | AI read the summary |
| [Retinal and Ophthalmic Artery Occlusions Preferred Practice Pattern®](https://doi.org/10.1016/j.ophtha.2024.12.024) (2025) | AAO | 1 | AI saw it only in search results |
| [Screening for Hepatitis C Virus Infection in Adolescents and Adults: US Preventive Services Task Force Recommendation Statement](https://doi.org/10.1001/jama.2020.1123) (2020) | USPSTF | 1 | AI read the summary |
| [Standardizing Tourniquet Reassessment and Conversion Across TCCC Tiers: TCCC Guidelines Proposed Change 25-2](https://doi.org/10.55460/j.spec.oper.med.2026.m4v1-o3y7) (2026) | Committee on Tactical Combat Casualty Care | 1 | AI read the summary |
| [Termination of resuscitation in nontraumatic cardiopulmonary arrest](https://doi.org/10.3109/10903127.2011.598621) (2011) | NAEMSP | 1 | AI read the summary |
| [The diagnosis and management of acute otitis media](https://doi.org/10.1542/peds.2012-3488) (2013) | AAP | 1 | AI read the summary |
| [The evaluation of suspected child physical abuse](https://doi.org/10.1542/peds.2015-0356) (2015) | AAP | 1 | AI read the summary |
| [Trauma in pregnancy: A systematic review, meta-analysis, and practice management guideline from the Eastern Association for the Surgery of Trauma](https://doi.org/10.1097/ta.0000000000004661) (2025) | EAST | 1 | AI read the summary |
| [Treatment and Outcomes of Cervical Artery Dissection in Adults: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/str.0000000000000457) (2024) | AHA | 1 | AI read the summary |
| [Uninformed refusals: objections to enrolment in clinical trials conducted under an Exception from Informed Consent for emergency research.](https://doi.org/10.1136/medethics-2017-104736) (2019) | Journal of Medical Ethics | 1 | AI read the summary |
| [Update on the Safety of Andexxa](https://www.fda.gov/vaccines-blood-biologics/safety-availability-biologics/update-safety-andexxa) (2025) | FDA | 1 | AI opened the full text |
| [Urinary Tract Infections in Pregnant Individuals](https://doi.org/10.1097/aog.0000000000005269) (2023) | ACOG | 1 | AI read the summary |
| [Use of Topical Anesthetics in the Management of Patients With Simple Corneal Abrasions: Consensus Guidelines From the American College of Emergency Physicians](https://doi.org/10.1016/j.annemergmed.2024.01.004) (2024) | ACEP | 1 | AI read the summary |
| [Validation of the Glasgow Admission Prediction Score in a Japanese Emergency Setting](https://doi.org/10.1002/ams2.70097) (2025) | Japanese emergency cohort (Acute Medicine and Surgery) | 1 |  |
| [Wilderness Medical Society Clinical Practice Guidelines for the Prevention and Treatment of Heat Illness: 2024 Update](https://doi.org/10.1177/10806032241227924) (2024) | Wilderness Medical Society | 1 | AI read the summary |
| [(Interpretation of 2025 American Academy of Orthopaedic Surgeons (AAOS) on Management of Acute Compartment Syndrome Evidence-Based Clinical Practice Guideline)](https://doi.org/10.7507/1002-1892.202603087) (2026) | AAOS (summary by others) | 1 | AI read the summary |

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
- Put back a tracheostomy tube that fell out, or intubate through the mouth? ([Ear, nose and throat](ear-nose-and-throat.md))
- Take a child with a choking episode but normal X-ray for bronchoscopy? ([Ear, nose and throat](ear-nose-and-throat.md))
- Tap the ascites on admission in a patient with cirrhosis, even without fever? ([Gastroenterology and liver](gastroenterology-and-liver.md))
- Transfer now to a transplant center for acute liver injury with confusion or raised INR? ([Gastroenterology and liver](gastroenterology-and-liver.md))
- Admit an older adult with several rib fractures to ICU, a ward or send home? ([General surgery and trauma](general-surgery-and-trauma.md))
- Go straight to surgery or get CT angiography for an injured limb with a weak pulse? ([General surgery and trauma](general-surgery-and-trauma.md))
- Hold blood pressure low until bleeding is controlled, or raise it toward normal after injury? ([General surgery and trauma](general-surgery-and-trauma.md))
- Send the patient home with an opioid or non-opioid pain relief only? ([General surgery and trauma](general-surgery-and-trauma.md))
- Treat a new leg vein clot at home, or admit? ([Hematology and transfusion](hematology-and-transfusion.md))
- Give vitamin K for a very high INR without bleeding? ([Medication safety and care transitions](medication-safety-and-care-transitions.md))
- Start an antiseizure drug after one unprovoked seizure? ([Neurology and stroke](neurology-and-stroke.md))
- Deliver the baby at once during maternal cardiac arrest? ([Obstetrics and gynecology](obstetrics-and-gynecology.md))
- Which step next when leg bending and pressure above the pubic bone have not freed the shoulders? ([Obstetrics and gynecology](obstetrics-and-gynecology.md))
- Start high-flow oxygen on the ward for an infant with bronchiolitis whose breathing is harder? ([Pediatrics and newborn care](pediatrics-and-newborn-care.md))
- Give a clot-dissolving drug for frostbite with no blood flow after rewarming? ([Plastic surgery and burns](plastic-surgery-and-burns.md))
- Transfer this burn to a burn center now, or treat locally with remote burn advice? ([Plastic surgery and burns](plastic-surgery-and-burns.md))
- Swab for strep throat, treat, or do neither? ([Primary care and prevention](primary-care-and-prevention.md))
- Take a boy with sudden testicular pain straight to surgery without ultrasound? ([Urology](urology.md))
