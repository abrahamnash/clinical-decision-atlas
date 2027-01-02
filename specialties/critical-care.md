# Critical care

[← Anesthesia and pain](anesthesia-and-pain.md) · [All specialties](README.md) · [Neurology and stroke →](neurology-and-stroke.md)

[Studies, code and data for this specialty](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/library/landscape/specialties/critical-care.md)

**305 decisions across 62 clinical problems.** Open a problem to see its decisions, in order of care.

■ AI acts, a clinician checks samples: 3 · ● AI recommends, the clinician decides: 123 · ▲ AI informs, the clinician decides: 179

AI might help with 288 of these. The other 17 rest on human judgment.

> **Research only. No clinician has reviewed it. Never use it for patient care.** AI wrote it. Each decision says how far it has been checked.

<details>
<summary><b>Abdominal compartment syndrome</b> (3)</summary>

**Start regular bladder pressure checks in this ICU patient?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* check now and every few hours / check once and recheck if worse / examine only
- *It depends on:* large-volume fluid, recent abdominal surgery or injury, severe pancreatitis or burn, falling urine output, rising ventilator pressure, tense belly
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Abdominal Compartment Society: abdominal compartment syndrome
- *Documents:* [Intra-abdominal Hypertension and the Abdominal Compartment Syndrome: Updated Consensus…](https://www.wsacs.org/wp-content/uploads/2021/04/2013-Guidelines-slide-set.pdf) (2013)
- <sub>`critic-069`, checked by an AI acting as a specialist</sub>

**Which step before surgery for rising belly pressure with early organ trouble?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* empty stomach and bowel with deeper sedation / drain fluid by catheter / short trial of paralysis / call the surgeon now
- *It depends on:* bladder pressure trend, ascites or blood on ultrasound, bowel gas, sedation depth, fluid balance, recent surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Abdominal Compartment Society: abdominal compartment syndrome
- *Documents:* [Intra-abdominal Hypertension and the Abdominal Compartment Syndrome: Updated Consensus…](https://www.wsacs.org/wp-content/uploads/2021/04/2013-Guidelines-slide-set.pdf) (2013)
- <sub>`critic-070`, checked by an AI acting as a specialist</sub>

**Raise ventilator pressures or treat the belly first when a tense abdomen drops oxygen?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* lower the belly pressure / raise end-expiratory pressure and accept a higher plateau / head-up position with paralysis / do both and call the surgeon
- *It depends on:* bladder pressure, plateau and driving pressure, oxygenation, blood pressure, body position, lung injury
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Abdominal Compartment Society: abdominal compartment syndrome
- *Documents:* [Intra-abdominal Hypertension and the Abdominal Compartment Syndrome: Updated Consensus…](https://www.wsacs.org/wp-content/uploads/2021/04/2013-Guidelines-slide-set.pdf) (2013)
- <sub>`critic-071`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Accidental tube removal</b> (1)</summary>

**Is this patient likely enough to pull out the breathing tube to change the plan tonight?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Plan extubation sooner / Closer watching with a sitter or family / Treat pain and adjust sedation / Re-secure the tube and keep the plan
- *It depends on:* agitation score, hands reaching for the tube, sedation being lowered, earlier tube removal, tube fixing, ready to extubate
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SCCM: pain, agitation and delirium; AARC: airway care
- <sub>`critic-286`, draft</sub>

</details>

<details>
<summary><b>Acute kidney injury</b> (7)</summary>

**Start a kidney protection plan when a urine marker predicts kidney injury within days?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* start the full plan of drug review, guided fluids and close checks / usual care with daily creatinine / repeat the marker in hours
- *It depends on:* urine marker result, shock or sepsis, recent major surgery, kidney-harming drugs, baseline eGFR, urine output
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* NKF: KDOQI commentary on acute kidney injury
- *Documents:* [Feasibility Assessment of a Biomarker-Guided Kidney-Sparing Sepsis Bundle: The Limiting Acute…](https://doi.org/10.1097/CCE.0000000000000961) (2023)
- <sub>`critic-245`, draft</sub>

**Start dialysis now without an emergency trigger, or watch and wait?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* start now / wait with daily triggers / diuretic challenge
- *It depends on:* potassium, pH, urea, fluid overload, urine output trend, bleeding risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NKF: KDOQI commentary on acute kidney injury
- *Documents:* [KDIGO 2026 Clinical Practice Guideline for Acute Kidney Injury (AKI) and Acute Kidney Disease…](https://kdigo.org/wp-content/uploads/2026/03/KDIGO-2026-AKI-AKD-Guideline-Public-Review-Draft-March-2026.pdf) (2026)
- <sub>`critic-001`, checked by an AI acting as a specialist</sub>

**Who gets the last dialysis machine when two ICU patients need it?**

- *When:* Choose treatment · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Run shorter shared sessions for both / Treat the more immediate threat first and hold the other with drugs / Use another dialysis method / Transfer one
- *It depends on:* potassium and acid level, lung fluid, blood pressure stability, suited to shorter shared sessions, machine due free, transfer possible
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASN: dialysis surge and disaster planning; SCCM: crisis resource allocation
- <sub>`critic-271`, draft</sub>

**Continuous or intermittent dialysis for this unstable patient?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* continuous / intermittent / prolonged intermittent
- *It depends on:* vasopressor dose, brain swelling, potassium urgency, clotting, staffing
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NKF: KDOQI commentary on acute kidney injury
- *Documents:* [KDIGO 2026 Clinical Practice Guideline for Acute Kidney Injury (AKI) and Acute Kidney Disease…](https://kdigo.org/wp-content/uploads/2026/03/KDIGO-2026-AKI-AKD-Guideline-Public-Review-Draft-March-2026.pdf) (2026)
- <sub>`critic-002`, checked by an AI acting as a specialist</sub>

**How fast to remove fluid during continuous dialysis in a patient on a vasopressor?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* slow steady removal / faster removal with more vasopressor / no net removal for now
- *It depends on:* vasopressor dose, fluid overload, body weight, oxygen need, lactate, pressure during earlier removal
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`critic-072`, checked by an AI acting as a specialist</sub>

**Which vein for a temporary dialysis catheter in ICU?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* right neck vein / groin vein / left neck vein
- *It depends on:* clotting, body mass, neck lines or tracheostomy, future fistula need, ability to lie flat, mobility
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NKF: vascular access; NKF: KDOQI commentary on acute kidney injury
- <sub>`critic-073`, checked by an AI acting as a specialist</sub>

**What to change when the dialysis circuit keeps clotting?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* move or replace the catheter / change the anticoagulant / change flow or dilution settings / switch to intermittent dialysis
- *It depends on:* filter life, catheter site and flow, access pressures, filtration fraction, platelets, current anticoagulant
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NKF: KDOQI commentary on acute kidney injury
- <sub>`critic-074`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Acute liver failure in ICU</b> (6)</summary>

**Place a brain pressure monitor in acute liver failure with deep coma?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* no monitor, use exam, CT and noninvasive tests / pressure monitor after clotting support / monitor only if transplant is planned
- *It depends on:* coma depth, pupils, clotting, platelets, transplant plan, ability to follow by exam or ultrasound
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCCM: liver failure in the ICU
- *Documents:* [Guidelines for the Management of Adult Acute and Acute-on-Chronic Liver Failure in the ICU…](https://sccm.org/Clinical-Resources/Guidelines/Guidelines/Guidelines-for-the-Management-of-Liver-Failure-2) (2023)
- <sub>`critic-075`, checked by an AI acting as a specialist</sub>

**Continue full organ support in acute-on-chronic liver failure when transplant is not an option?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* full support while a trigger is treated / time-limited trial / no new organ support / comfort-focused care
- *It depends on:* number of failing organs, trend over several days, reversible trigger, infection, firm transplant decision, patient's wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AASLD: acute-on-chronic liver failure; AASLD: palliative care in decompensated cirrhosis
- *Documents:* [AASLD Practice Guidance: Palliative care and symptom-based management in decompensated…](https://doi.org/10.1002/hep.32378) (2022)
- <sub>`critic-076`, checked by an AI acting as a specialist</sub>

**Correct a high INR before a line or procedure in liver failure?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* go ahead without plasma / give products guided by clot-strength test / fibrinogen or platelets only / plasma
- *It depends on:* procedure bleeding risk, active bleeding, platelets, fibrinogen, clot-strength test, volume overload
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SCCM: liver failure in the ICU; AASLD: vascular liver disorders and procedural bleeding
- *Documents:* [Guidelines for the Management of Adult Acute and Acute-on-Chronic Liver Failure in the ICU:…](https://doi.org/10.1097/ccm.0000000000004192) (2020)
- <sub>`critic-077`, checked by an AI acting as a specialist</sub>

**Intubate now for worsening confusion in acute liver failure?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* intubate now / hourly checks without intubation / intubate before transfer
- *It depends on:* confusion grade and pace, airway reflexes, agitation, ammonia, brain swelling signs, transfer planned
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCCM: liver failure in the ICU; ACG: acute liver failure
- *Documents:* [Guidelines for the Management of Adult Acute and Acute-on-Chronic Liver Failure in the ICU…](https://sccm.org/Clinical-Resources/Guidelines/Guidelines/Guidelines-for-the-Management-of-Liver-Failure-2) (2023)
- <sub>`critic-078`, checked by an AI acting as a specialist</sub>

**Start continuous dialysis or plasma exchange for high ammonia before kidneys fail?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* continuous dialysis now / plasma exchange / both / wait for a kidney trigger
- *It depends on:* ammonia level and trend, confusion grade, kidney function, transplant listing, blood pressure, local service
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCCM: liver failure in the ICU
- *Documents:* [Guidelines for the Management of Adult Acute and Acute-on-Chronic Liver Failure in the ICU…](https://sccm.org/Clinical-Resources/Guidelines/Guidelines/Guidelines-for-the-Management-of-Liver-Failure-2) (2023)
- <sub>`critic-079`, checked by an AI acting as a specialist</sub>

**Start hypertonic saline to prevent brain swelling in acute liver failure?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* raise sodium with hypertonic saline / keep sodium normal and watch / single dose of mannitol or saline only if signs appear
- *It depends on:* confusion grade, ammonia, sodium now, kidney failure, vasopressor need, pupils
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCCM: liver failure in the ICU
- *Documents:* [Guidelines for the Management of Adult Acute and Acute-on-Chronic Liver Failure in the ICU…](https://sccm.org/Clinical-Resources/Guidelines/Guidelines/Guidelines-for-the-Management-of-Liver-Failure-2) (2023)
- <sub>`critic-080`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Acute respiratory distress syndrome</b> (20)</summary>

**Is new shadowing in both lungs respiratory distress syndrome, heart failure, or another treatable disease?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* treat as ARDS / diurese / bronchoscopy / CT chest
- *It depends on:* onset timing, oxygenation ratio, echo, fluid balance, infection signs, drug or immune exposure
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATS: ARDS global definition
- <sub>`critic-003`, checked by an AI acting as a specialist</sub>

**Is survival likely enough to accept a referred patient for an external artificial lung (ECMO)?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* accept and send a retrieval team / advise further ventilator steps and review in hours / decline and support local talks on goals
- *It depends on:* age and function before illness, immune suppression, days ventilated and cause of lung failure, oxygen level on current settings, prone positioning and muscle relaxant already tried, other organ failure, recent brain bleed or other bar to blood thinners
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ELSO: adult respiratory failure
- *Documents:* [Predicting survival after extracorporeal membrane oxygenation for severe acute respiratory…](https://doi.org/10.1164/rccm.201311-2023OC) (2014); [Ethical Challenges of Extracorporeal Membrane Oxygenation: Enhanced Recovery After Surgery…](https://doi.org/10.1097/mat.0000000000002707) (2026)
- <sub>`critic-247`, draft</sub>

**Drain, or watch, air found around the lung of a ventilated patient?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Chest tube now / Needle or finger decompression first if collapsing / Lower airway pressure and repeat imaging
- *It depends on:* blood pressure, size on imaging, airway pressure, rise in oxygen need, air under the skin, planned transfer or prone turn
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`critic-081`, checked by an AI acting as a specialist</sub>

**Refer for an external artificial lung (veno-venous ECMO) in refractory respiratory failure?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Refer now / Prone, paralysis and higher end-expiratory pressure first / Continue ventilator care without referral
- *It depends on:* oxygenation ratio, pH, days ventilated, age, reversibility, bleeding risk
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ATS: management of ARDS; ELSO: adult respiratory failure
- *Documents:* [An Update on Management of Adult Patients with Acute Respiratory Distress Syndrome: An…](https://doi.org/10.1164/rccm.202311-2011st) (2024)
- <sub>`critic-005`, checked by an AI acting as a specialist</sub>

**Start a corticosteroid course in respiratory distress syndrome?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start a steroid course early / Withhold and treat the cause / Test for influenza and fungus before deciding
- *It depends on:* cause of lung injury, days since onset, influenza or fungal infection, shock, glucose, immune suppression
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SCCM: corticosteroids in sepsis, ARDS and pneumonia; ATS: management of ARDS
- *Documents:* [An Update on Management of Adult Patients with Acute Respiratory Distress Syndrome: An…](https://doi.org/10.1164/rccm.202311-2011st) (2024); [2024 Focused Update: Guidelines on Use of Corticosteroids in Sepsis, Acute Respiratory…](https://doi.org/10.1097/ccm.0000000000006172) (2024)
- <sub>`critic-082`, checked by an AI acting as a specialist</sub>

**Start a paralytic infusion in early severe respiratory distress syndrome?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Paralytic infusion with deep sedation / Intermittent paralytic doses / Light sedation without paralysis / Deeper sedation only
- *It depends on:* oxygenation ratio, ventilator dyssynchrony, sedation depth, plateau pressure, hours since onset
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATS: management of ARDS; SCCM: neuromuscular blockade in ARDS
- *Documents:* [An Update on Management of Adult Patients with Acute Respiratory Distress Syndrome: An…](https://doi.org/10.1164/rccm.202311-2011st) (2024); [Society of Critical Care Medicine Guidelines for the Administration of Neuromuscular Blockade…](https://doi.org/10.1097/ccm.0000000000007002) (2026)
- <sub>`critic-006`, checked by an AI acting as a specialist</sub>

**Try an inhaled lung vessel dilator in an adult whose oxygen stays dangerously low?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Short trial and stop if no response / Prone and paralysis first / Refer for external lung support without a trial
- *It depends on:* oxygenation ratio, right heart failure, prone and paralysis already tried, kidney function, time to an ECMO center, methemoglobin
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCCM: COVID-19 in critically ill adults
- <sub>`critic-083`, checked by an AI acting as a specialist</sub>

**Turn the patient prone, or optimize the ventilator longer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Prone now / Optimize pressure and sedation then reassess / Refer for ECMO when prone is unsafe
- *It depends on:* oxygenation ratio, hours since intubation, unstable spine, open abdomen, pregnancy, staffing
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATS: management of ARDS
- *Documents:* [An Update on Management of Adult Patients with Acute Respiratory Distress Syndrome: An…](https://doi.org/10.1164/rccm.202311-2011st) (2024)
- <sub>`critic-004`, checked by an AI acting as a specialist</sub>

**Which next step for a ventilated child whose severe respiratory distress syndrome is getting worse?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Optimize lung-protective ventilation with muscle relaxant / Trial of inhaled nitric oxide / Rescue prone positioning or high-frequency ventilation / Refer for ECMO
- *It depends on:* oxygenation index, driving pressure, days ventilated, air leak, heart function, immune status
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* PALICC: pediatric acute respiratory distress syndrome; ELSO: pediatric respiratory failure
- *Documents:* [Executive Summary of the Second International Guidelines for the Diagnosis and Management of…](https://doi.org/10.1097/pcc.0000000000003147) (2023)
- <sub>`critic-007`, checked by an AI acting as a specialist</sub>

**Accept high carbon dioxide from small breaths, or change treatment as blood pH falls?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Accept within pH limits / Raise breathing rate and cut dead space / Give bicarbonate selectively / Refer for external lung support
- *It depends on:* blood pH and trend, right heart strain, raised brain pressure, pregnancy, potassium, child or adult
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATS: mechanical ventilation in ARDS; PALICC: pediatric acute respiratory distress syndrome
- *Documents:* [Executive Summary of the Second International Guidelines for the Diagnosis and Management of…](https://doi.org/10.1097/pcc.0000000000003147) (2023)
- <sub>`critic-084`, checked by an AI acting as a specialist</sub>

**Lower the breath size further when plateau pressure stays high despite standard settings?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* lower tidal volume / accept / change end-expiratory pressure / prone
- *It depends on:* plateau pressure, driving pressure, predicted body weight, pH, carbon dioxide, brain injury
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATS: mechanical ventilation in ARDS; NHLBI: ARDS Network ventilator protocol
- *Documents:* [An Update on Management of Adult Patients with Acute Respiratory Distress Syndrome: An…](https://doi.org/10.1164/rccm.202311-2011st) (2024)
- <sub>`critic-008`, checked by an AI acting as a specialist</sub>

**Which way to set end-expiratory pressure in moderate to severe lung injury?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Higher-pressure table without recruitment maneuvers / Titrate to driving pressure or lung compliance / Guide by esophageal pressure / Keep pressure lower
- *It depends on:* oxygenation ratio, oxygen gain after a pressure change, driving pressure, blood pressure and right heart function, body weight, air leak
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATS: management of ARDS
- *Documents:* [An Update on Management of Adult Patients with Acute Respiratory Distress Syndrome: An…](https://doi.org/10.1164/rccm.202311-2011st) (2024)
- <sub>`critic-085`, checked by an AI acting as a specialist</sub>

**Continue external lung support when the lungs are not recovering after weeks?**

- *When:* Monitor · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Continue with a set review date / Transfer for lung transplant evaluation / Move to comfort care
- *It depends on:* days on support, lung compliance trend, scarring on CT, other organ failure, transplant eligibility, patient wishes
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ELSO: adult respiratory failure
- *Documents:* [Ethical Challenges of Extracorporeal Membrane Oxygenation: Enhanced Recovery After Surgery…](https://doi.org/10.1097/mat.0000000000002707) (2026)
- <sub>`critic-086`, checked by an AI acting as a specialist</sub>

**Lower, stop or change blood thinning when a patient on external lung support bleeds?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Lower the target / Stop and run without anticoagulant / Change to a direct thrombin inhibitor / Keep dose and treat a local site
- *It depends on:* bleeding site and rate, circuit clotting, clotting tests and platelets, blood flow through circuit, recent clot, platelet fall from heparin
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ELSO: anticoagulation in extracorporeal life support
- <sub>`critic-087`, checked by an AI acting as a specialist</sub>

**Remove fluid with a diuretic, or wait, once shock is settling?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Diuretic to a negative balance / Stop extra fluids only / Wait while shock continues / Remove fluid by dialysis if urine output fails
- *It depends on:* vasopressor need, cumulative fluid balance, oxygen need, creatinine and urine output, lactate, sodium
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NHLBI: ARDS Network fluid management
- <sub>`critic-088`, checked by an AI acting as a specialist</sub>

**Turn a prone patient back early when a complication develops?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Turn back at once / Treat in the prone position / Finish a shortened session
- *It depends on:* type of problem, breathing tube position, blood pressure and rhythm, oxygen gain since turning, hours prone, trained staff present
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`critic-089`, checked by an AI acting as a specialist</sub>

**What to change first when a patient and the ventilator are out of step?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Adjust trigger, flow or breath time / Treat pain and deepen sedation / Change ventilator mode / Give a paralytic
- *It depends on:* mismatch type on waveforms, breath stacking, delivered breath size, breathing drive and acidosis, pain or anxiety, sedation score
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AARC: patient-ventilator assessment
- <sub>`critic-090`, checked by an AI acting as a specialist</sub>

**Change treatment when a heart scan shows right heart strain in severe lung injury?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* lower airway pressure and carbon dioxide / turn prone / add a vasopressor or inhaled lung vessel dilator / scan for a lung clot first
- *It depends on:* right heart size on echo, driving and plateau pressure, carbon dioxide and pH, oxygenation ratio, vasopressor dose, chance of a lung clot
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCCM: critical care ultrasonography; ATS: management of ARDS
- <sub>`critic-256`, draft</sub>

**Stop the paralytic infusion today, or run it another day?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop now and keep deep sedation briefly / Pause as a test and restart only if needed / Continue another day with twitch checks
- *It depends on:* oxygen level and ventilator pressures, fighting the ventilator when lightened, days on it, face-down sessions, muscle risk from steroids
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SCCM: neuromuscular blockade in respiratory distress syndrome
- *Documents:* [Society of Critical Care Medicine Guidelines for the Administration of Neuromuscular Blockade…](https://doi.org/10.1097/ccm.0000000000007002) (2026)
- <sub>`critic-283`, draft</sub>

**Stop further face-down sessions now that oxygen has improved?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop and watch face up / Do one more session / Stop now and set a level to restart
- *It depends on:* oxygen level hours after turning back, ventilator pressures, how many sessions so far, pressure sores, staff for turning
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATS: respiratory distress syndrome
- <sub>`critic-284`, draft</sub>

</details>

<details>
<summary><b>Acute respiratory failure</b> (17)</summary>

**Order an arterial blood gas when the oximeter looks fine but the patient does not?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Arterial blood gas with co-oximetry / Move or change the probe and recheck / Continue and trend
- *It depends on:* skin pigmentation, blood flow to the finger, carbon monoxide or methemoglobin risk, breathing effort, lactate, waveform quality
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: pulse oximeter accuracy
- <sub>`critic-091`, checked by an AI acting as a specialist</sub>

**Delay intubation to treat shock first when collapse at induction is likely?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* start a vasopressor or fluid then intubate / intubate now with a vasopressor running / bridge with mask or high-flow oxygen while treating shock / awake intubation
- *It depends on:* blood pressure and heart rate, vasopressor need, right heart function, oxygen level, blood pH, time the airway can wait
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCCM: rapid sequence intubation in the critically ill adult
- *Documents:* [Peri-intubation Cardiovascular Collapse in Patients Who Are Critically Ill: Insights from the…](https://doi.org/10.1164/rccm.202111-2575OC) (2022)
- <sub>`critic-249`, draft</sub>

**Ask an awake patient on high-flow oxygen to lie prone, or intubate?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Awake prone sessions with a review time / High-flow oxygen without turning / Intubate now
- *It depends on:* cause such as COVID-19, oxygen need, breathing effort, alertness, ability to turn unaided, hours without improvement
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCCM: COVID-19 in critically ill adults
- <sub>`critic-092`, checked by an AI acting as a specialist</sub>

**Escalate an infant with bronchiolitis failing high-flow oxygen to mask pressure support or intubation?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* continuous airway pressure / intubate / continue high-flow with timed review
- *It depends on:* breathing rate and effort, apnea episodes, oxygen need, carbon dioxide level, age and prematurity, feeding
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: bronchiolitis; CPS: bronchiolitis
- <sub>`critic-052`, checked by an AI acting as a specialist</sub>

**Intubate a child with severe croup, or give more nebulized epinephrine?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Repeat nebulized epinephrine after steroid / High-flow oxygen or heliox as a bridge / Controlled intubation by an airway expert
- *It depends on:* stridor at rest, tiredness, alertness, oxygen level, response to doses given, toxic look with thick secretions
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CPS: croup
- *Documents:* [Acute management of croup in the emergency department](https://cps.ca/en/documents/position/acute-management-of-croup) (2017)
- <sub>`critic-093`, checked by an AI acting as a specialist</sub>

**Intubate now, or continue high-flow oxygen or mask ventilation a little longer?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* intubate / continue high-flow oxygen with a timed review / change to mask ventilation
- *It depends on:* breathing rate, oxygen saturation to inspired oxygen ratio, effort, alertness, secretions, trend
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ATS: noninvasive ventilation for acute respiratory failure; ACP: high-flow nasal oxygen
- *Also faced in:* [Emergency medicine](emergency-medicine.md)
- <sub>`critic-009`, checked by an AI acting as a specialist</sub>

**Ketamine or etomidate to induce an unstable patient for emergency intubation?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* ketamine / etomidate / resuscitate before induction
- *It depends on:* blood pressure, shock type, catecholamine exhaustion, adrenal risk, brain injury
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCCM: rapid sequence intubation in the critically ill adult
- *Documents:* [Society of Critical Care Medicine Clinical Practice Guidelines for Rapid Sequence Intubation…](https://doi.org/10.1097/ccm.0000000000006000) (2023); [Ketamine or Etomidate for Tracheal Intubation of Critically Ill Adults](https://doi.org/10.1056/nejmoa2511420) (2026)
- <sub>`critic-010`, checked by an AI acting as a specialist</sub>

**Offer mask breathing support to a patient who does not want intubation?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Time-limited trial aimed at recovery / Mask or high-flow oxygen for comfort only / Oxygen and medicine for breathlessness without a mask
- *It depends on:* reversible cause, patient's goals, distress, alertness, mask tolerance, frailty
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ATS: noninvasive ventilation for acute respiratory failure
- <sub>`critic-094`, checked by an AI acting as a specialist</sub>

**Stop mask support and intubate a child with acute lung injury after a trial?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Intubate / Continue with a timed review / Change mask, mode or light sedation
- *It depends on:* hours on mask support, breathing and heart rate trend, oxygen saturation to inspired oxygen ratio, alertness, other organ failure, immune deficiency
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* PALICC: pediatric acute respiratory distress syndrome
- *Documents:* [Executive Summary of the Second International Guidelines for the Diagnosis and Management of…](https://doi.org/10.1097/pcc.0000000000003147) (2023)
- <sub>`critic-095`, checked by an AI acting as a specialist</sub>

**Which first breathing support for low oxygen without high carbon dioxide?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* High-flow nasal oxygen / CPAP or mask pressure support / Helmet support where staff are trained / Standard oxygen with close review
- *It depends on:* likely cause such as heart failure or pneumonia, breathing effort, oxygenation ratio, alertness and secretions, immune suppression, blood pressure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATS: noninvasive respiratory support; ACP: high-flow nasal oxygen
- *Documents:* [Noninvasive respiratory support for adult patients with acute respiratory failure: an official…](https://doi.org/10.1093/ajrccm/aamag302) (2026)
- <sub>`critic-096`, checked by an AI acting as a specialist</sub>

**Use a video or a direct laryngoscope for the first intubation attempt in ICU?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* video with a stylet or bougie / direct with video ready / flexible scope with the patient awake
- *It depends on:* operator experience, difficult airway signs, blood or vomit in the airway, neck movement, oxygen reserve, devices at the bedside
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASA: difficult airway management
- <sub>`critic-258`, draft</sub>

**Scope out mucus, or try suction and physiotherapy first, when a ventilated lung lobe collapses?**

- *When:* Choose treatment · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* check the tube, then suction and physiotherapy / bronchoscopy now / physiotherapy now and bronchoscopy if no better in hours
- *It depends on:* size and speed of oxygen drop, breathing tube position, airway gas pattern on X-ray, cough strength, brain pressure, platelets
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AARC: airway clearance in hospitalized patients
- <sub>`critic-267`, draft</sub>

**Keep a patient on high-flow oxygen on the ward, in step-down or in ICU?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Ward with set call limits / Step-down unit / ICU
- *It depends on:* oxygen setting and trend, breathing rate, tiredness or confusion, nurse ratio, intubation an option, infection isolation
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATS: noninvasive respiratory support; SCCM: ICU admission and triage
- <sub>`critic-274`, draft</sub>

**Which oxygen saturation target for this adult on oxygen or a ventilator?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Middle range avoiding extremes / Lower range for carbon dioxide retainers / Highest oxygen for carbon monoxide or gas-filled spaces
- *It depends on:* carbon dioxide retention, acute brain injury or heart attack, carbon monoxide exposure, pregnancy, oximeter reliability, lung injury severity
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AARC: oxygen use in acute care
- <sub>`critic-097`, checked by an AI acting as a specialist</sub>

**Which way to give oxygen just before emergency intubation?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* mask pressure support / high-flow nasal oxygen / standard mask when neither is safe or ready
- *It depends on:* oxygenation ratio, alertness, vomiting risk, face injury or secretions, equipment at the bedside, right heart function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATS: noninvasive respiratory support
- *Documents:* [Noninvasive respiratory support for adult patients with acute respiratory failure: an official…](https://doi.org/10.1093/ajrccm/aamag302) (2026)
- <sub>`critic-257`, draft</sub>

**How to help a restless patient who keeps pulling off the breathing mask?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Change mask, settings or coaching / Light dexmedetomidine with close monitoring / Swap to high-flow oxygen / Intubate
- *It depends on:* alertness, oxygen and carbon dioxide trend, vomiting risk, mask fit and leak, pain or withdrawal, treatment limits
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATS: noninvasive ventilation for acute respiratory failure
- <sub>`critic-098`, checked by an AI acting as a specialist</sub>

**Is the breathing tube correctly placed on chest X-ray, or should it be moved?**

- *When:* Monitor · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* leave / withdraw / advance / repeat image
- *It depends on:* tip to carina distance, neck position, breath sounds, carbon dioxide trace, oxygenation
- *AI:* ● recommends. Today: authorized product, such as Critical Care Suite 2.0
- *Guidance to check:* ACR: ICU chest imaging
- <sub>`critic-011`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Alarm settings in ICU</b> (1)</summary>

**Widen this patient's alarm limits, or keep the unit default?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Adjust the limits within policy and record why / Fix the sensor and keep the default / Switch off a duplicate alert only
- *It depends on:* number of false alarms, usual heart rate or oxygen level, recent events, treatment target, sensor contact, nurse's distance
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Joint Commission: clinical alarm safety; AACN: alarm management
- <sub>`critic-298`, draft</sub>

</details>

<details>
<summary><b>Anticoagulant bleeding</b> (4)</summary>

**Give protamine for bleeding on heparin, or stop the drug and wait?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* full protamine / partial protamine for injected heparin / stop heparin and watch
- *It depends on:* heparin type, hours since last dose, bleeding site and rate, kidney function, fish or protamine allergy, clot or circuit risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCS: reversal of antithrombotics in intracranial hemorrhage; FDA: protamine sulfate label
- <sub>`critic-099`, checked by an AI acting as a specialist</sub>

**Reverse a factor Xa blocker in life-threatening bleeding now that andexanet is off the US market?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* four-factor prothrombin complex / activated prothrombin complex / charcoal if just taken plus prothrombin complex / supportive care and bleeding control only
- *It depends on:* drug and last dose time, bleeding site, kidney function, clot risk, drug level if available, urgent surgery planned
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CHEST: bleeding on oral anticoagulants; NCS/SCCM: antithrombotic-associated intracranial hemorrhage
- *Documents:* [Management of Serious/Life-threatening Bleeding and Urgent Surgery in Patients Taking Oral…](https://doi.org/10.1016/j.chest.2026.11.048) (2026); [Treatment of Antithrombotic-Associated Intracranial Hemorrhage in Adults: A Focused Guideline…](https://doi.org/10.1007/s12028-026-02601-4) (2026)
- <sub>`critic-053`, checked by an AI acting as a specialist</sub>

**Which reversal for life-threatening bleeding on dabigatran when kidneys are failing?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* idarucizumab / prothrombin complex if no antidote / antidote then dialysis for rebound / stop the drug and control bleeding
- *It depends on:* last dose time, kidney function, clotting or drug level, bleeding site, antidote in stock, clot risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CHEST: bleeding on oral anticoagulants; FDA: Praxbind label
- *Documents:* [Management of Serious/Life-threatening Bleeding and Urgent Surgery in Patients Taking Oral…](https://doi.org/10.1016/j.chest.2026.11.048) (2026)
- <sub>`critic-100`, checked by an AI acting as a specialist</sub>

**Which treatment for major bleeding after thrombolysis given for a lung clot?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* stop drugs and give fibrinogen source / antifibrinolytic drug / protamine plus fibrinogen source / transfuse and control the site only
- *It depends on:* bleeding site, minutes since drug, fibrinogen, heparin running, blood pressure and right heart strain, clot removal options
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: acute pulmonary embolism
- <sub>`critic-101`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Arterial line care</b> (2)</summary>

**Is this low arterial line reading true or a faulty line?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Treat as real and call for help / Level, flush and compare with the cuff / Replace the line
- *It depends on:* arm cuff reading, pulse and alertness, shape of the trace, transducer height, air or kink in the line, sudden or slow change
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AACN: arterial pressure monitoring
- <sub>`critic-280`, draft</sub>

**Take the arterial line out today?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Remove today / Keep another day and review / Move to another site
- *It depends on:* pressure drugs off, blood gases still needed, number of blood draws, hand or foot color, days in place, arm cuff reliable
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: intravascular catheter infection prevention; Choosing Wisely: critical care
- <sub>`critic-281`, draft</sub>

</details>

<details>
<summary><b>Blood tests in ICU</b> (3)</summary>

**Is this odd blood result real, or diluted by the infusion line?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Redraw from another site before treating / Treat now and redraw at once / Accept the result
- *It depends on:* sample taken from a line, drug or fluid running through it, other results shifted together, last values, patient's condition
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CLSI: blood collection from lines; CAP: specimen quality
- <sub>`critic-291`, draft</sub>

**Draw another blood gas after this ventilator change, or trust the monitors?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Draw in about half an hour / Use oxygen and exhaled carbon dioxide trends / Use a vein sample
- *It depends on:* size of the change, carbon dioxide risk, oximeter trace quality, lung disease severity, line in place, blood already drawn today
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AARC: blood gas analysis; Choosing Wisely: critical care
- <sub>`critic-290`, draft</sub>

**Repeat the lactate in a few hours, later or not at all?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat in a few hours / Repeat only if the patient worsens / Stop checking and follow the bedside signs
- *It depends on:* first value, skin refill and blood pressure, change in drugs or fluid, liver disease, epinephrine or albuterol use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SCCM/ESICM: Surviving Sepsis Campaign
- <sub>`critic-292`, draft</sub>

</details>

<details>
<summary><b>Breathing tube care</b> (3)</summary>

**Which fix when the breathing tube cuff keeps leaking?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Check depth and reposition the tube / Reset cuff pressure and recheck often / Repair the pilot line / Change the tube over a guide with airway help
- *It depends on:* cuff pressure now, tube depth, air needed each hour, ventilator pressures, pilot balloon damage, difficult airway
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AARC: artificial airway management
- <sub>`critic-287`, draft</sub>

**Retape a child's loose breathing tube now, or wait for a second person?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Hold the tube and call for help now / Retape with two trained staff / Settle the child first then retape
- *It depends on:* how far it has slipped, child's movement, wet or peeling tape, helper minutes away, airway difficulty, oxygen level
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AARC: artificial airway management; SCCM: pediatric critical care
- <sub>`critic-288`, draft</sub>

**Use a heated humidifier or a simple moisture filter on this ventilator?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Moisture filter / Heated humidifier / Change now and review in a day
- *It depends on:* thickness of secretions, expected days on the ventilator, body temperature, air leak, small breaths, carbon dioxide level
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AARC: humidification during ventilation
- <sub>`critic-289`, draft</sub>

</details>

<details>
<summary><b>Calling for senior help</b> (2)</summary>

**Call the ICU attending at home now, or try the agreed next step first?**

- *When:* Monitor · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Call now / Take the agreed step and call at a set time if no better / Ask the in-house senior to the bedside first
- *It depends on:* speed of change, failed first treatment, procedure or airway likely, junior's experience, written call triggers, family asking for a decision
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Joint Commission: communication and escalation; SCCM: ICU staffing
- <sub>`critic-275`, draft</sub>

**Is the remote ICU doctor's guidance enough, or must someone come to the bedside?**

- *When:* Monitor · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Manage by video / Start by video while a doctor travels in / Call the in-house emergency team now
- *It depends on:* hands-on procedure needed, camera view and data working, bedside staff skill, speed of decline, minutes until a doctor arrives
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCCM: tele-critical care; ATA: teleICU practice guidelines
- <sub>`critic-276`, draft</sub>

</details>

<details>
<summary><b>Cardiac arrest aftercare</b> (9)</summary>

**Transfer a comatose cardiac arrest survivor to a cardiac arrest center now, later or not at all?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* transfer now / stabilize then transfer / treat locally with remote specialist advice (an early guess at brain recovery alone must not block transfer)
- *It depends on:* ST elevation on ECG and likely cause, witnessed arrest and rhythm, minutes to pulse, shock, function before arrest, known treatment limits, transport time
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: cardiac arrest systems of care
- *Documents:* [Part 4: Systems of Care: 2025 American Heart Association Guidelines for Cardiopulmonary…](https://doi.org/10.1161/cir.0000000000001378) (2025)
- <sub>`critic-246`, draft</sub>

**Order head-to-pelvis CT early when the cause of cardiac arrest is unknown?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* head-to-pelvis CT now / head CT only / coronary angiography first / echo and bedside tests first
- *It depends on:* ECG, story before collapse, trauma during resuscitation, anticoagulant use, stability, catheter lab plan
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: post-cardiac arrest care
- *Documents:* [Part 11: Post-Cardiac Arrest Care: 2025 American Heart Association Guidelines for…](https://doi.org/10.1161/cir.0000000000001375) (2025)
- <sub>`critic-102`, checked by an AI acting as a specialist</sub>

**Judge the brain outlook now, or wait and test more, in coma after cardiac arrest?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* wait for sedation to clear and re-examine / complete several test types then meet the family / continue support and retest when results conflict
- *It depends on:* hours since arrest, sedative and paralytic clearance, pupil and corneal reflexes, EEG pattern, blood marker of nerve injury, CT or MRI findings
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: post-cardiac arrest care
- *Documents:* [Part 11: Post-Cardiac Arrest Care: 2025 American Heart Association Guidelines for…](https://doi.org/10.1161/cir.0000000000001375) (2025)
- <sub>`critic-103`, checked by an AI acting as a specialist</sub>

**Give preventive antibiotics to an adult in coma after cardiac arrest?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* no antibiotics and watch / short preventive course / treat proven or likely pneumonia
- *It depends on:* aspiration seen, shockable rhythm, cooling planned, chest X-ray, resistant organism risk, oxygen need
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA: post-cardiac arrest care
- *Documents:* [Part 11: Post-Cardiac Arrest Care: 2025 American Heart Association Guidelines for…](https://doi.org/10.1161/cir.0000000000001375) (2025)
- <sub>`critic-104`, checked by an AI acting as a specialist</sub>

**Cut the oxygen straight after the pulse returns, or wait for a reliable reading?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* full oxygen until a reliable reading then lower / lower at once / adjust by blood gas
- *It depends on:* pulse oximeter signal, skin perfusion, skin tone, blood gas, lung injury, transport ahead
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: post-cardiac arrest care
- *Documents:* [Part 11: Post-Cardiac Arrest Care: 2025 American Heart Association Guidelines for…](https://doi.org/10.1161/cir.0000000000001375) (2025)
- <sub>`critic-105`, checked by an AI acting as a specialist</sub>

**Which blood pressure target in the first day after the pulse returns?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* standard mean pressure target / higher target for the brain / lower target for a failing heart
- *It depends on:* usual blood pressure, heart function, brain oxygen reading, vasopressor dose, urine output, arrhythmia
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: post-cardiac arrest care
- *Documents:* [Part 11: Post-Cardiac Arrest Care: 2025 American Heart Association Guidelines for…](https://doi.org/10.1161/cir.0000000000001375) (2025)
- <sub>`critic-106`, checked by an AI acting as a specialist</sub>

**Which temperature plan for a child still in coma after cardiac arrest?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* active fever prevention at normal temperature / cooling then normal temperature / monitor and treat fever only
- *It depends on:* age, time since arrest, in or out of hospital, current temperature, bleeding, shock
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: pediatric advanced life support
- <sub>`critic-107`, checked by an AI acting as a specialist</sub>

**Which temperature target for an adult still comatose after cardiac arrest?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* cool to a low target / mild cooling / normal temperature with active fever prevention
- *It depends on:* arrest rhythm, time to pulse, bleeding, shock, current temperature, hours since arrest
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: post-cardiac arrest care
- *Documents:* [Part 11: Post-Cardiac Arrest Care: 2025 American Heart Association Guidelines for…](https://doi.org/10.1161/cir.0000000000001375) (2025)
- <sub>`critic-013`, checked by an AI acting as a specialist</sub>

**How to stop shivering during temperature control after cardiac arrest?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* skin warming and acetaminophen / magnesium or low-dose sedative / deeper sedation / muscle relaxant with EEG
- *It depends on:* severity of shivering, sedation depth, blood pressure, kidney function, EEG running, exam timing
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA: post-cardiac arrest care; NCS: targeted temperature management
- <sub>`critic-108`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Cardiogenic shock</b> (4)</summary>

**Intubate a patient in shock from left heart failure, or try mask pressure support first?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* mask pressure support / early intubation with vasopressor ready / high-flow oxygen while treating the cause
- *It depends on:* alertness, effort, blood pressure, lung fluid, right heart function, planned catheter or surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC: cardiogenic shock
- *Documents:* [2025 Concise Clinical Guidance: An ACC Expert Consensus Statement on the Evaluation and…](https://doi.org/10.1016/j.jacc.2025.02.018) (2025)
- <sub>`critic-109`, checked by an AI acting as a specialist</sub>

**Try weaning veno-arterial ECMO today, or give the heart more time?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* weaning trial with echo today / continue and retry / discuss long-term pump or transplant
- *It depends on:* pulse pressure, ejection fraction at low flow, inotrope dose, lung oxygenation, right heart function, circuit complications
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ELSO: adult cardiac failure support
- <sub>`critic-110`, checked by an AI acting as a specialist</sub>

**What to do when the lungs flood and the heart stops ejecting on veno-arterial ECMO?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* lower flow and add inotrope or vasodilator / balloon pump / microaxial pump / surgical or transseptal drain
- *It depends on:* aortic valve opening, arterial pulse, left ventricle size, lung fluid, ECMO flow, clot in the heart
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ELSO: adult cardiac failure support
- <sub>`critic-111`, checked by an AI acting as a specialist</sub>

**Which fix when the head and right arm turn blue on groin veno-arterial ECMO?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* raise ventilator support / add a venous return cannula / move the arterial cannula / switch to veno-venous ECMO
- *It depends on:* right-hand oxygen level, heart recovery, lung function, ventilator settings, cannula position, brain oxygen reading
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ELSO: adult cardiac failure support
- <sub>`critic-112`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Central lines</b> (7)</summary>

**Remove the central line today, or keep it for ongoing need?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* remove / keep / swap for midline or peripheral
- *It depends on:* current infusions, peripheral access, days in place, infection signs, dialysis need
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: prevention of intravascular catheter-related infections; SHEA: central line infection prevention
- <sub>`critic-015`, checked by an AI acting as a specialist</sub>

**Is new fever with a central line in place a line infection that needs line removal?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* remove now / keep and treat / culture and wait
- *It depends on:* paired blood cultures, exit site, organism, shock, other sources, line type
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: intravascular catheter-related infection
- *Documents:* [Clinical practice guidelines for the diagnosis and management of intravascular…](https://doi.org/10.1086/599376) (2009)
- <sub>`critic-016`, checked by an AI acting as a specialist</sub>

**Use a new neck line after an ultrasound check, or wait for the chest X-ray?**

- *When:* Diagnose · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* use after ultrasound check / wait for X-ray / pressure waveform or blood gas first
- *It depends on:* side and site, wire seen in vein, bubble test in right heart, lung sliding, drug urgency, operator skill
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASA: central venous access; SCCM: critical care ultrasonography
- <sub>`critic-113`, checked by an AI acting as a specialist</sub>

**Place a long arm line, a midline or a small neck line when kidney disease is advanced?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* small tunneled neck line / midline / long arm line / standard hand or forearm vein
- *It depends on:* eGFR, future fistula arm, days of treatment, drug type, vasopressor need, clot history
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NKF: vascular access; ASN: Choosing Wisely
- *Documents:* [ACR Appropriateness Criteria® Central Venous Access Device and Site Selection](https://doi.org/10.1016/j.jacr.2023.02.021) (2023); [KDOQI Clinical Practice Guideline for Vascular Access: 2019 Update](https://doi.org/10.1053/j.ajkd.2019.12.001) (2020)
- <sub>`critic-114`, checked by an AI acting as a specialist</sub>

**Transfer for hyperbaric oxygen or give supportive care after air enters through a central line?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* oxygen, positioning and support only / support plus drawing air out through the line / transfer for hyperbaric oxygen once stable
- *It depends on:* brain signs, pulse and blood pressure, minutes since event, air in right heart on echo, line still in place, chamber distance
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: special circumstances of resuscitation; ASA: central venous access
- *Documents:* [Part 10: Adult and Pediatric Special Circumstances of Resuscitation: 2025 American Heart…](https://doi.org/10.1161/cir.0000000000001380) (2025)
- <sub>`critic-115`, checked by an AI acting as a specialist</sub>

**Treat a blocked central line lumen with a clot-dissolving drug, or replace the line?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* reposition and flush / clot-dissolving drug in the lumen / replace the line / remove if not needed
- *It depends on:* flush or draw failure, drug precipitate, position on X-ray, arm swelling, active bleeding, need for other lumens
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: alteplase catheter clearance label; Infusion Nurses Society: infusion therapy standards
- <sub>`critic-116`, checked by an AI acting as a specialist</sub>

**Which central vein and line type for a critically ill infant or child?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* neck vein / groin vein / arm long line / bone needle until stable
- *It depends on:* age and weight, clotting, heart anatomy, expected days, vasopressor need, ultrasound skill
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: prevention of intravascular catheter-related infections; ASA: central venous access
- <sub>`critic-117`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Clot prevention</b> (4)</summary>

**Give blood thinner injections to prevent clots, or use compression devices for now?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* low-molecular-weight heparin / unfractionated heparin / compression devices only / hold all and review daily
- *It depends on:* active bleeding, platelets, recent brain bleed or surgery, kidney function, planned procedure, prior heparin reaction
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASH: venous thromboembolism prophylaxis in medical inpatients
- *Documents:* [American Society of Hematology 2018 guidelines for management of venous thromboembolism:…](https://doi.org/10.1182/bloodadvances.2018022954) (2018)
- <sub>`critic-017`, checked by an AI acting as a specialist</sub>

**Give preventive heparin when liver failure has raised the INR?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* preventive heparin / compression devices / hold and review daily
- *It depends on:* platelets, active or recent bleeding, varices, fibrinogen, kidney function, immobility
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SCCM: liver failure in the ICU; AASLD: vascular liver disorders and procedural bleeding
- *Documents:* [Guidelines for the Management of Adult Acute and Acute-on-Chronic Liver Failure in the ICU:…](https://doi.org/10.1097/ccm.0000000000004192) (2020)
- <sub>`critic-118`, checked by an AI acting as a specialist</sub>

**Hold preventive heparin before a bedside tracheostomy or other ICU procedure?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* give on time / skip one dose and restart the same day / use compression devices until safe
- *It depends on:* procedure bleeding risk, clot history, time of last dose, kidney function, platelets, doses already missed
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`critic-266`, draft</sub>

**Which change when a new clot forms despite preventive heparin in ICU?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* treatment-dose heparin / non-heparin drug and antibody test / vena cava filter if bleeding / remove the line and treat
- *It depends on:* missed doses, platelet trend, clot site and line, weight and kidney function, bleeding risk, cancer
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASH: treatment of venous thromboembolism; ASH: heparin-induced thrombocytopenia
- <sub>`critic-119`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Constipation in ICU</b> (1)</summary>

**Start a laxative for an ICU patient with no bowel movement for days?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start a laxative by tube / Give a suppository or enema / Scan the belly first / Stop constipating drugs and watch
- *It depends on:* days since last stool, opioid dose, belly swelling and bowel sounds, vomiting, recent gut surgery, rectal exam
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SCCM: ICU supportive care; Local policy
- <sub>`critic-300`, draft</sub>

</details>

<details>
<summary><b>Critically ill cancer patient</b> (4)</summary>

**Offer an ICU trial to a patient with advanced cancer and new organ failure?**

- *When:* Triage · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* time-limited ICU trial / full ICU care / ward care with limits / comfort-focused care
- *It depends on:* cancer treatment options left, function before illness, organs failing, reversible cause or drug side effect, patient's wishes, oncologist's view
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCCM: ICU admission, discharge and triage; ASCO: palliative care
- <sub>`critic-120`, checked by an AI acting as a specialist</sub>

**Test for hemophagocytic syndrome when inflammation looks out of proportion in ICU?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* send the full test set now / send ferritin first / treat sepsis and recheck in a day
- *It depends on:* ferritin, falling cell counts, liver tests, triglycerides and fibrinogen, spleen size, infection already found
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* Histiocyte Society: hemophagocytic lymphohistiocytosis in the critically ill
- *Documents:* [Consensus-Based Guidelines for the Recognition, Diagnosis, and Management of Hemophagocytic…](https://doi.org/10.1097/ccm.0000000000005361) (2022)
- <sub>`critic-121`, checked by an AI acting as a specialist</sub>

**Move a patient with worsening cell therapy side effects to ICU before organs fail?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* ICU now / monitored oncology bed with timed review / ward with oncology team review
- *It depends on:* side effect grade, blood pressure after fluid, oxygen need, alertness score, days since infusion, response to first drugs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: CAR T-cell therapy side effects; ASTCT: cell therapy toxicity grading
- *Documents:* [Management of Immune-Related Adverse Events in Patients Treated With Chimeric Antigen Receptor…](https://doi.org/10.1200/jco.21.01992) (2021); [ASTCT Consensus Grading for Toxicities after Immune Effector Cell Therapy](https://doi.org/10.1016/j.jtct.2026.05.020) (2026)
- <sub>`critic-122`, checked by an AI acting as a specialist</sub>

**Give steroids before a lymphoma biopsy in a crashing patient with hemophagocytic syndrome?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* steroids now and biopsy same day / biopsy first if within hours / infection treatment only until results
- *It depends on:* pace of organ failure, enlarged nodes or marrow target, how soon biopsy can happen, infection, clotting, earlier steroids
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Histiocyte Society: hemophagocytic lymphohistiocytosis in the critically ill
- *Documents:* [Consensus-Based Guidelines for the Recognition, Diagnosis, and Management of Hemophagocytic…](https://doi.org/10.1097/ccm.0000000000005361) (2022)
- <sub>`critic-123`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Delirium</b> (6)</summary>

**How to screen for delirium when the ICU patient is deaf, sedated or speaks another language?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Lighten sedation and retest / Interpreter, writing or picture version / Observation-based checklist over the shift / Specialist exam
- *It depends on:* sedation score, hearing or vision loss, language, dementia, aphasia, hearing aids available
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SCCM: pain, agitation, delirium, immobility and sleep (PADIS)
- <sub>`critic-124`, checked by an AI acting as a specialist</sub>

**Order head CT or EEG for an ICU patient who stays confused or fails to wake?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* head CT / EEG / both / wait for drug clearance
- *It depends on:* focal signs, anticoagulation, sedative clearance, liver or kidney failure, subtle twitching
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCCM: pain, agitation, delirium, immobility and sleep (PADIS); ACNS: critical care EEG
- <sub>`critic-018`, checked by an AI acting as a specialist</sub>

**Change sedatives, or add an antipsychotic, for delirium in a critically ill child?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Family presence, sleep and mobility / Cut or replace benzodiazepine / Short antipsychotic trial with ECG checks
- *It depends on:* benzodiazepine exposure, delirium score, withdrawal signs, pain, QT interval, danger to tubes and lines
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SCCM: pediatric pain, agitation, delirium and withdrawal; PALICC: pediatric acute respiratory distress syndrome
- *Documents:* [2022 Society of Critical Care Medicine Clinical Practice Guidelines on Prevention and…](https://doi.org/10.1097/pcc.0000000000002873) (2022); [Executive Summary of the Second International Guidelines for the Diagnosis and Management of…](https://doi.org/10.1097/pcc.0000000000003147) (2023)
- <sub>`critic-125`, checked by an AI acting as a specialist</sub>

**Give an antipsychotic for ICU delirium with distress, or rely on non-drug care?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* non-drug care / short antipsychotic trial / dexmedetomidine / treat the cause
- *It depends on:* danger to self or lines, QT interval, pain, sleep, withdrawal risk, Parkinson disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SCCM: pain, agitation, delirium, immobility and sleep (PADIS)
- *Documents:* [A Focused Update to the Clinical Practice Guidelines for the Prevention and Management of…](https://doi.org/10.1097/ccm.0000000000006574) (2025)
- <sub>`critic-019`, checked by an AI acting as a specialist</sub>

**Give melatonin for poor sleep in ICU, or change only light, noise and care timing?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Non-drug sleep care alone / Add melatonin at night / Restart a home sleep drug
- *It depends on:* liver function, night care interruptions, pain, sedatives given, home sleep drugs, delirium risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SCCM: pain, agitation, delirium, immobility and sleep (PADIS)
- *Documents:* [A Focused Update to the Clinical Practice Guidelines for the Prevention and Management of…](https://doi.org/10.1097/ccm.0000000000006574) (2025)
- <sub>`critic-126`, checked by an AI acting as a specialist</sub>

**Use wrist restraints when an agitated patient keeps reaching for the breathing tube?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Remove unneeded tubes and lines / Sitter, mitts or family presence / Short restraint with an order and regular review / Treat pain or adjust sedation
- *It depends on:* need for the tube today, danger if pulled, cause of agitation, bedside sitter or family, past trauma, other methods tried
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* CMS: patient restraint rights; SCCM: pain, agitation, delirium, immobility and sleep (PADIS)
- <sub>`critic-127`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Diabetic ketoacidosis</b> (4)</summary>

**Intubate a drowsy, tiring patient with severe ketoacidosis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* keep breathing unaided and treat the acid / short high-flow or mask support / intubate and match the high breathing rate
- *It depends on:* blood pH, carbon dioxide against expected, alertness, vomiting, potassium, cause such as pneumonia
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`critic-128`, checked by an AI acting as a specialist</sub>

**Treat suspected brain swelling in a child with diabetic ketoacidosis before any imaging?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* hyperosmolar therapy now / hyperosmolar therapy plus urgent CT / close neurological checks only
- *It depends on:* headache or falling alertness, slowing heart rate, rising blood pressure, age, sodium trend, fluid given
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CPS: diabetic ketoacidosis; ADA: children and adolescents
- *Also faced in:* [Emergency medicine](emergency-medicine.md), [Endocrinology and diabetes](endocrinology-and-diabetes.md)
- <sub>`critic-054`, checked by an AI acting as a specialist</sub>

**Keep insulin at the same rate once glucose falls but ketones remain?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* add dextrose and keep the rate / add dextrose and lower the rate / add more concentrated dextrose
- *It depends on:* ketone level, anion gap, glucose, potassium, normal-glucose form or SGLT2 drug, dextrose already running
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: hyperglycemic crises in adults
- *Documents:* [Hyperglycemic Crises in Adults With Diabetes: A Consensus Report](https://doi.org/10.2337/dci24-0032) (2024)
- <sub>`critic-129`, checked by an AI acting as a specialist</sub>

**Which rate and salt content of fluid for a child with ketoacidosis once shock is treated?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* slower even replacement / faster replacement / stop and treat brain swelling / raise fluid sodium
- *It depends on:* blood pH, urea, estimated fluid loss, sodium trend, age, headache or drowsiness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CPS: diabetic ketoacidosis; ADA: children and adolescents
- <sub>`critic-130`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Family meetings in ICU</b> (1)</summary>

**Hold a family meeting in the first days, or wait until the outlook is clearer?**

- *When:* Risk and prognosis · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Meet now and plan a second meeting / Give short daily updates and set a date / Meet with palliative care present
- *It depends on:* risk of death or lasting disability, family's understanding, conflict or distress, decisions due soon, legal decision-maker reachable, interpreter needed
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* SCCM: family-centered care in the ICU; AACN: palliative care in ICU
- <sub>`critic-307`, draft</sub>

</details>

<details>
<summary><b>Family presence in ICU</b> (1)</summary>

**Let a child or overnight relative stay at the bedside in ICU?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Allow with preparation and a support person / Offer a short or video visit / Delay until a set time and explain why
- *It depends on:* patient's wish, infection risk to either, child's preparation, procedures planned, room space, past conflict or safety concern
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* SCCM: family-centered care in the ICU
- *Documents:* [Guidelines for Family-Centered Care in the Neonatal, Pediatric, and Adult ICU](https://doi.org/10.1097/CCM.0000000000002169) (2017)
- <sub>`critic-306`, draft</sub>

</details>

<details>
<summary><b>First hour in ICU</b> (1)</summary>

**Which comes first for a crashing new admission: scan, central line or antibiotics?**

- *When:* Diagnose · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Antibiotics by arm vein then the scan / Line first then the scan / Scan first with drugs running by arm vein
- *It depends on:* blood pressure on current drugs, likely infection, working arm veins, airway safety, a finding that would change surgery, distance to the scanner
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCCM: sepsis management; ACEP: early resuscitation
- <sub>`critic-278`, draft</sub>

</details>

<details>
<summary><b>Fluid balance in ICU</b> (1)</summary>

**Cut hidden fluid from drug bags and maintenance drips when the balance keeps rising?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Stop maintenance fluid / Use standard stronger drug mixes / Move drugs to the feeding tube / Keep as is and recheck tomorrow
- *It depends on:* daily balance and swelling, volume from each infusion, sodium level, kidney function, central line for stronger mixes, tube feeding volume
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASHP: standardized infusion concentrations; SCCM: fluid management
- <sub>`critic-297`, draft</sub>

</details>

<details>
<summary><b>Glucose control</b> (6)</summary>

**Allow a higher glucose target in ICU when diabetes was poorly controlled before?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* usual ICU target / higher target / usual target with closer monitoring
- *It depends on:* A1c, current glucose range, brain injury, hypoglycemia so far, wound or infection, steroid use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SCCM: glycemic control in critically ill adults and children; ADA: diabetes care in the hospital
- *Documents:* [Guidelines on Glycemic Control for Critically Ill Children and Adults](https://www.sccm.org/clinical-resources/guidelines/guidelines/guidelines-on-glycemic-control-for-critically-ill) (2024)
- <sub>`critic-131`, checked by an AI acting as a specialist</sub>

**Change from the insulin infusion to injected insulin today?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* give basal insulin first then stop the infusion / keep the infusion / stop and use correction doses only
- *It depends on:* infusion rate over the last day, feeding route and plan, vasopressor dose, glucose stability, kidney function, steroid dose
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: diabetes care in the hospital; SCCM: glycemic control in critically ill adults and children
- *Documents:* [Guidelines on Glycemic Control for Critically Ill Children and Adults](https://www.sccm.org/clinical-resources/guidelines/guidelines/guidelines-on-glycemic-control-for-critically-ill) (2024)
- <sub>`critic-132`, checked by an AI acting as a specialist</sub>

**Give insulin to a critically ill child with high glucose, or remove the cause and watch?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* cut dextrose load and recheck / insulin infusion with a moderate target / no change and recheck
- *It depends on:* glucose level and duration, dextrose load, steroid or epinephrine use, age, diabetes or ketones, hypoglycemia risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SCCM: glycemic control in critically ill adults and children
- *Documents:* [Guidelines on Glycemic Control for Critically Ill Children and Adults](https://www.sccm.org/clinical-resources/guidelines/guidelines/guidelines-on-glycemic-control-for-critically-ill) (2024)
- <sub>`critic-133`, checked by an AI acting as a specialist</sub>

**Start an insulin infusion for high glucose in ICU, and how tight a target range?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* insulin infusion with moderate target / injections with wider target / watch and recheck
- *It depends on:* glucose readings, diabetes history, feeding plan, steroid use, hypoglycemia risk, kidney function
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* SCCM: glycemic control in critically ill adults and children; ADA: diabetes care in the hospital
- *Documents:* [Guidelines on Glycemic Control for Critically Ill Children and Adults](https://www.sccm.org/clinical-resources/guidelines/guidelines/guidelines-on-glycemic-control-for-critically-ill) (2024)
- <sub>`critic-055`, checked by an AI acting as a specialist</sub>

**Which insulin plan after a low glucose during an ICU insulin infusion?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* give dextrose, pause, restart lower / give dextrose and change to injections / give dextrose and stop insulin while testing for liver or adrenal failure
- *It depends on:* sample source, feeding or dialysis just stopped, infusion rate, liver or kidney failure, adrenal risk, mental state
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SCCM: glycemic control in critically ill adults and children
- *Documents:* [Guidelines on Glycemic Control for Critically Ill Children and Adults](https://www.sccm.org/clinical-resources/guidelines/guidelines/guidelines-on-glycemic-control-for-critically-ill) (2024)
- <sub>`critic-134`, checked by an AI acting as a specialist</sub>

**Check glucose every hour, or space it out on the insulin infusion?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Every hour / Every two hours while steady / More often for now after a low or feed change
- *It depends on:* last three readings, recent rate change, feeding started or stopped, low reading today, pressure drugs, sample from finger or line
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SCCM: glucose control in critical illness; ADA: hospital diabetes care
- <sub>`critic-293`, draft</sub>

</details>

<details>
<summary><b>Heat stroke, cold and drowning</b> (3)</summary>

**Escalate cooling when core temperature stays high despite ice water or evaporation?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* continue and stop shivering with sedation / add cold fluid by vein / cooling catheter / cool blood through dialysis or a bypass circuit
- *It depends on:* core temperature trend, minutes elapsed, shivering, blood pressure, seizures, clotting, equipment on site
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCCM: heat stroke
- *Documents:* [Society of Critical Care Medicine Guidelines for the Treatment of Heat Stroke](https://journals.lww.com/ccmjournal/fulltext/2025/02000/society_of_critical_care_medicine_guidelines_for.22.aspx) (2025)
- <sub>`critic-135`, checked by an AI acting as a specialist</sub>

**Send an avalanche victim in cardiac arrest for heart-lung rewarming, or stop?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* transfer with ongoing compressions / standard resuscitation locally / stop resuscitation
- *It depends on:* burial time, blocked airway, core temperature, potassium, fatal injury, travel time to a bypass center
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* Wilderness Medical Society: avalanche accidents; AHA: special circumstances of resuscitation
- <sub>`critic-136`, checked by an AI acting as a specialist</sub>

**Use heart-lung support for lung failure after drowning?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* protective ventilation with higher end-expiratory pressure / turn prone / refer for lung support (ECMO) / limit treatment for severe brain injury
- *It depends on:* oxygenation ratio, time under water, brain outlook, water temperature, lung-protective settings tried, infection
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ELSO: adult respiratory failure; Wilderness Medical Society: drowning
- <sub>`critic-137`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Hemorrhagic shock</b> (5)</summary>

**Scan for hidden bleeding when hemoglobin falls in an ICU patient on heparin?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* hold heparin and scan now / repeat hemoglobin within hours / endoscopy for suspected gut bleeding
- *It depends on:* size and speed of fall, blood pressure, flank or thigh pain, recent groin puncture, fluid given, heparin level
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: imaging of suspected retroperitoneal bleeding
- <sub>`critic-138`, checked by an AI acting as a specialist</sub>

**Activate massive transfusion for a bleeding child, or give weight-based blood step by step?**

- *When:* Choose treatment · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* activate massive transfusion / weight-based red cells and recheck / whole blood if available
- *It depends on:* weight, blood volume already lost, heart rate and pressure for age, mechanism, clotting tests, whole blood available
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACS: massive transfusion in trauma
- *Documents:* [Pediatric Trauma Society/American Association for the Surgery of Trauma/American College of…](https://doi.org/10.1097/ta.0000000000005262) (2026)
- <sub>`critic-139`, checked by an AI acting as a specialist</sub>

**Activate massive transfusion now, or give red cells guided by tests?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* activate massive transfusion / targeted transfusion / control bleeding and reassess
- *It depends on:* bleeding rate, blood pressure, heart rate, mechanism, lactate, clotting results
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACS: massive transfusion in trauma; AABB: patient blood management
- *Also faced in:* [Emergency medicine](emergency-medicine.md), [Hematology and transfusion](hematology-and-transfusion.md)
- <sub>`critic-020`, checked by an AI acting as a specialist</sub>

**Start a vasopressor in bleeding shock while blood is still going in?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* blood and bleeding control alone / low-dose vasopressor as a bridge / vasopressin / treat a second cause of shock
- *It depends on:* blood given so far, bleeding controlled or not, brain injury, sedation or sepsis as a second cause, heart function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACS: massive transfusion in trauma
- <sub>`critic-140`, checked by an AI acting as a specialist</sub>

**Give calcium by a fixed schedule or by measured level during massive transfusion?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* calcium after a set number of units / calcium by repeated ionized level / early calcium before the first level
- *It depends on:* units given, ionized calcium, liver function, blood warmth, QT interval, digoxin use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACS: massive transfusion in trauma
- *Also faced in:* [Anesthesia and pain](anesthesia-and-pain.md)
- <sub>`critic-141`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Hyperosmolar crisis</b> (1)</summary>

**Change the fluid when sodium climbs as glucose falls in hyperosmolar crisis?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* stay on isotonic fluid / change to a more dilute fluid / slow the infusion / add water by feeding tube
- *It depends on:* corrected sodium trend, osmolality fall per hour, mental state, volume status, urine output, heart function
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: hyperglycemic crises in adults
- *Documents:* [Hyperglycemic Crises in Adults With Diabetes: A Consensus Report](https://doi.org/10.2337/dci24-0032) (2024)
- <sub>`critic-142`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>ICU arrhythmia</b> (4)</summary>

**Control rate, restore rhythm or only treat the trigger for new atrial fibrillation in sepsis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* treat trigger and watch / rate control drug / amiodarone / electrical cardioversion
- *It depends on:* blood pressure, heart rate, vasopressor dose, heart function, electrolytes, stroke and bleeding risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: atrial fibrillation
- *Documents:* [Part 9: Adult Advanced Life Support: 2025 American Heart Association Guidelines for…](https://doi.org/10.1161/cir.0000000000001376) (2025); [Atrial Fibrillation Occurring During Acute Hospitalization: A Scientific Statement From the…](https://doi.org/10.1161/cir.0000000000001133) (2023)
- <sub>`critic-056`, checked by an AI acting as a specialist</sub>

**Start full anticoagulation for atrial fibrillation that first appeared during sepsis?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* clot prevention dose only and recheck rhythm later / full anticoagulation now / decide at ICU discharge
- *It depends on:* stroke risk score, bleeding risk, hours in rhythm, platelets, planned procedures, cardioversion planned
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA: atrial fibrillation
- *Documents:* [Atrial Fibrillation Occurring During Acute Hospitalization: A Scientific Statement From the…](https://doi.org/10.1161/cir.0000000000001133) (2023); [2023 ACC/AHA/ACCP/HRS Guideline for the Diagnosis and Management of Atrial Fibrillation: A…](https://doi.org/10.1161/cir.0000000000001193) (2024)
- <sub>`critic-143`, checked by an AI acting as a specialist</sub>

**Which drug to slow fast atrial fibrillation in a patient on a vasopressor?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* amiodarone / short-acting beta blocker / digoxin / magnesium and treat the trigger first
- *It depends on:* blood pressure, ejection fraction, vasopressor type and dose, potassium and magnesium, thyroid disease, clot risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: atrial fibrillation; AHA: adult advanced life support
- *Documents:* [Part 9: Adult Advanced Life Support: 2025 American Heart Association Guidelines for…](https://doi.org/10.1161/cir.0000000000001376) (2025); [Atrial Fibrillation Occurring During Acute Hospitalization: A Scientific Statement From the…](https://doi.org/10.1161/cir.0000000000001133) (2023)
- <sub>`critic-144`, checked by an AI acting as a specialist</sub>

**Stop dexmedetomidine when the heart rate falls, or accept the slow rate?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* lower the dose and watch / stop and change sedative / accept if well perfused / atropine or pacing for poor perfusion
- *It depends on:* blood pressure, lactate or urine output, heart block on ECG, other slowing drugs, loading dose given, sedation need
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: dexmedetomidine label
- <sub>`critic-145`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>ICU bed shortage</b> (4)</summary>

**Hold a new ICU patient in the emergency room, or use a recovery room bed?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Recovery room with an ICU nurse / Emergency room with the ICU team in charge / Move an ICU patient out first / Transfer to another hospital
- *It depends on:* ventilator or infusions, nurse skill in each area, hours until an ICU bed, isolation need, operating list demand
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SCCM: ICU boarding; ACEP: boarding of admitted patients
- <sub>`critic-273`, draft</sub>

**Which ICU patient to move out tonight when a sicker one needs the bed?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* move the lowest-risk patient to step-down / treat the new patient where they are with ICU staff / transfer the new patient to another hospital / open an extra staffed bed
- *It depends on:* readmission risk of each patient, hours off vasopressors, airway and secretion needs, ward nurse staffing, step-down beds, treatment limits
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCCM: ICU admission, discharge and triage
- <sub>`critic-253`, draft</sub>

**Use predicted survival to choose who gets the last ICU bed under crisis standards?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* independent triage team decides with a survival score / transfer or open overflow space first / first come, first served / random choice between equals
- *It depends on:* chance of surviving with ICU care, chance without it, reversible illness, patient's wishes, state crisis rules, score bias by race or disability, beds elsewhere
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCCM: allocation of critical care resources in crisis shortages
- *Documents:* [Society of Critical Care Medicine Guidelines for the Allocation of Critical Care Resources to…](https://doi.org/10.1097/CCM.0000000000006998) (2026)
- <sub>`critic-254`, draft</sub>

**Keep or reassign a ventilator when a patient is not improving and others are waiting in a crisis?**

- *When:* Monitor · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* keep with a set review time / independent triage team reviews for reassignment / transfer or find another device / move to comfort care if the patient would want it
- *It depends on:* crisis standards formally active, organ failure trend, days since start, outlook of those waiting, patient's wishes, transfer options, appeal process
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* SCCM: allocation of critical care resources in crisis shortages
- *Documents:* [Society of Critical Care Medicine Guidelines for the Allocation of Critical Care Resources to…](https://doi.org/10.1097/CCM.0000000000006998) (2026)
- <sub>`critic-255`, draft</sub>

</details>

<details>
<summary><b>ICU billing records</b> (1)</summary>

**Is today's note complete enough to bill critical care time?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Bill critical care / Return the note for missing facts / Bill an ordinary hospital visit
- *It depends on:* organ threat described, minutes recorded, procedures counted separately, trainee and attending roles, overlap with another doctor
- *AI:* ■ acts. Today: human judgment
- *Guidance to check:* CMS: critical care services payment rules
- <sub>`critic-308`, draft</sub>

</details>

<details>
<summary><b>ICU entry and exit</b> (16)</summary>

**Move a deteriorating ward patient to ICU now, or treat on the ward with early review?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* admit to ICU / step-up unit / stay on ward with timed review
- *It depends on:* early warning score trend, oxygen need, lactate, treatment limits, ward nurse staffing, response to first treatment
- *AI:* ▲ informs. Today: authorized product, such as eCARTv5
- *Guidance to check:* SCCM: ICU admission, discharge and triage; SCCM: recognizing deterioration outside the ICU
- *Documents:* [Society of Critical Care Medicine Guidelines on Recognizing and Responding to Clinical…](https://doi.org/10.1097/ccm.0000000000006072) (2024)
- <sub>`critic-021`, checked by an AI acting as a specialist</sub>

**Offer ICU to a very frail older adult with a reversible acute illness?**

- *When:* Triage · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* full ICU care / time-limited ICU trial / ward care with limits / comfort-focused care
- *It depends on:* frailty before illness, reversibility, patient's stated wishes, organs failing, expected function afterward
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCCM: ICU admission, discharge and triage; ATS: palliative care for respiratory diseases and critical illness
- <sub>`critic-022`, checked by an AI acting as a specialist</sub>

**Transfer to a higher-level center tonight, or stabilize locally first?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* transfer now / stabilize then transfer / stay with remote specialist support
- *It depends on:* specialist treatment needed, ventilator settings, vasopressor dose, transport time, crew skill
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCCM: interfacility transfer of critically ill patients
- <sub>`critic-023`, checked by an AI acting as a specialist</sub>

**Which step when a rapid response call finds dementia, organ failure and no treatment limits on file?**

- *When:* Triage · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* stabilize while calling family / ICU with early goals review / ward treatment without intubation / comfort-focused care
- *It depends on:* function before illness, reversible cause, family reachable, any earlier wishes, distress now, pace of decline
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCCM: recognizing deterioration outside the ICU; SCCM: adult end-of-life care in the ICU
- *Documents:* [Society of Critical Care Medicine Guidelines on Recognizing and Responding to Clinical…](https://doi.org/10.1097/ccm.0000000000006072) (2024)
- <sub>`critic-146`, checked by an AI acting as a specialist</sub>

**Keep daily blood tests and chest X-rays in a stable ICU patient, or order only when needed?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* only for a specific question / fewer tests with small tubes / keep daily tests
- *It depends on:* dialysis or infusion changes, bleeding, hemoglobin trend, new symptoms, ventilator changes, recent abnormal result
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Critical Care Societies Collaborative: routine ICU tests
- <sub>`critic-147`, checked by an AI acting as a specialist</sub>

**Take an unstable ventilated patient to the scanner now, or use bedside tests?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* scan now with a full escort / bedside ultrasound or X-ray instead / stabilize first and recheck within hours / treat without a scan
- *It depends on:* vasopressor dose and trend, oxygen and pressure needs, what the scan could change, bedside ultrasound findings, escort team, time away from ICU
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCCM: transport of critically ill patients
- <sub>`critic-259`, draft</sub>

**Get a ventilated patient sitting or standing today, or wait?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* active movement out of bed / exercises in bed / passive movement only / wait and review tomorrow
- *It depends on:* oxygen need, vasopressor dose, alertness, unstable fracture, lines or ECMO, staff available
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SCCM: pain, agitation, delirium, immobility and sleep (PADIS)
- *Documents:* [A Focused Update to the Clinical Practice Guidelines for the Prevention and Management of…](https://doi.org/10.1097/ccm.0000000000006574) (2025)
- <sub>`critic-148`, checked by an AI acting as a specialist</sub>

**Discharge from ICU today, or keep another night given readmission risk?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* discharge to ward / step-down unit / stay in ICU
- *It depends on:* time off vasopressors, oxygen need, secretion load, mental state, ward capability, time of day
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* SCCM: ICU admission, discharge and triage
- <sub>`critic-024`, checked by an AI acting as a specialist</sub>

**Refer an ICU survivor for post-intensive care follow-up of thinking, mood and strength?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* ICU recovery clinic / rehabilitation referral / primary care follow-up only
- *It depends on:* length of ventilation, delirium days, weakness, prior mental illness, home support
- *AI:* ■ acts. Today: early research
- *Guidance to check:* SCCM: post-intensive care syndrome
- <sub>`critic-025`, checked by an AI acting as a specialist</sub>

**Stop acid suppression, antipsychotics and sedatives before the patient leaves ICU?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* stop all without a lasting reason / taper sedatives with an end date / continue with a named review date
- *It depends on:* reason each was started, still ventilated or bleeding risk, home medicines, delirium today, days on sedative, QT interval
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SCCM/ASHP: stress ulcer prophylaxis; SCCM: pain, agitation, delirium, immobility and sleep (PADIS)
- *Documents:* [SCCM and ASHP Guideline for the Prevention of Stress-Related Gastrointestinal Bleeding in…](https://www.sccm.org/clinical-resources/guidelines/guidelines/sccm-ashp-guideline-prevention-of-ugib) (2024)
- <sub>`critic-149`, checked by an AI acting as a specialist</sub>

**Book thinking, mood and school follow-up for a child leaving intensive care?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* ICU follow-up clinic / rehabilitation and development referral / primary care check with a school plan
- *It depends on:* age, days ventilated, brain injury or arrest, new loss of function, delirium or drug withdrawal, family stress
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SCCM: post-intensive care syndrome
- <sub>`critic-262`, draft</sub>

**Arrange help for a relative in distress during or after a patient's ICU stay?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* ICU diary and planned follow-up call / mental health referral / bereavement service after a death / same-day crisis care
- *It depends on:* past mental illness, sudden or traumatic event, role in decisions, sleep loss or panic, thoughts of suicide, support at home
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SCCM: family-centered care
- <sub>`critic-263`, draft</sub>

**Restart usual heart and blood pressure medicines before leaving ICU, or wait?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* restart one at a time now / send a dated restart plan to the ward / leave stopped until follow-up
- *It depends on:* blood pressure trend, hours off vasopressors, kidney function, potassium, reason for each medicine, swallowing
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`critic-264`, draft</sub>

**Send a ready patient out of ICU tonight, or wait for daylight?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Move now with a full handover and early check / Move first thing tomorrow / Move to step-down tonight
- *It depends on:* hours stable, sicker patient waiting, ward staffing at night, tracheostomy or oxygen needs, handover to a named doctor, delirium
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SCCM: ICU admission, discharge and triage
- *Documents:* [ICU Admission, Discharge, and Triage Guidelines: A Framework to Enhance Clinical Operations,…](https://doi.org/10.1097/CCM.0000000000001856) (2016)
- <sub>`critic-303`, draft</sub>

**Who acts on an ICU culture result that comes back after the patient has moved to the ward?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* ICU doctor calls the ward team / Lab or pharmacist calls the current team directly / Ward team takes over from a written pending list
- *It depends on:* germ and drug match, antibiotic stopped or running, who was named at handover, patient's condition, result flagged or not
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Joint Commission: critical results and handoff; AHRQ: closing the loop on test results
- <sub>`critic-304`, draft</sub>

**Who books removal of a vena cava filter placed during the ICU stay?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Placing team tracks and books removal / Blood clot clinic takes over / Discharging doctor books it before the patient leaves
- *It depends on:* reason for the filter, blood thinner now safe, planned removal date, discharge place, who placed it, patient told
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: retrievable vena cava filters; SIR: vena cava filter follow-up
- <sub>`critic-305`, draft</sub>

</details>

<details>
<summary><b>ICU infection</b> (12)</summary>

**Give preventive mouth, gut or inhaled antibiotics to ventilated patients?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* no preventive antibiotics / mouth and gut paste with a short IV course / inhaled aminoglycoside / short IV course after brain injury
- *It depends on:* expected ventilator days, unit resistance rates, brain injury, C. difficile rates, known resistant colonization, monitoring of resistance
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SHEA: ventilator-associated pneumonia prevention
- <sub>`critic-150`, checked by an AI acting as a specialist</sub>

**Choose a breathing tube with suction above the cuff when long ventilation is expected?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* suction tube at first intubation / standard tube / keep the current tube and use other prevention steps
- *It depends on:* expected ventilator days, tube already in place, airway difficulty, airway size, local pneumonia rate, tube in stock
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SHEA: ventilator-associated pneumonia prevention
- <sub>`critic-265`, draft</sub>

**Take a simple tube sample or a bronchoscopy sample for suspected ventilator pneumonia?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* tube suction sample / blind small-volume lavage / bronchoscopic lavage
- *It depends on:* oxygen need, immune suppression, bleeding risk, antibiotics already started, earlier culture, bronchoscopist available
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: hospital-acquired and ventilator-associated pneumonia
- *Documents:* [Management of Adults With Hospital-acquired and Ventilator-associated Pneumonia: 2016 Clinical…](https://doi.org/10.1093/cid/ciw353) (2016)
- <sub>`critic-151`, checked by an AI acting as a specialist</sub>

**Which scan next for ICU fever when cultures and chest X-ray show no source?**

- *When:* Choose tests · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* bedside ultrasound of belly and chest / CT of the recent surgery site / vein ultrasound / whole-body PET CT
- *It depends on:* recent surgery, belly signs, liver tests, lines, sinus tubes, stability for transport
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SCCM: evaluating new fever in ICU adults
- *Documents:* [Society of Critical Care Medicine and the Infectious Diseases Society of America Guidelines…](https://doi.org/10.1097/ccm.0000000000006022) (2023)
- <sub>`critic-152`, checked by an AI acting as a specialist</sub>

**Culture this new ICU fever, or watch when the cause looks obvious?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Examine and send blood cultures now / Examine and watch for some hours / Target one site with a single test
- *It depends on:* recent surgery or drug, temperature and trend, lines and days in place, new pressure drug need, weak immune system, last cultures
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SCCM/IDSA: new fever in adult ICU patients
- *Documents:* [Society of Critical Care Medicine and the Infectious Diseases Society of America Guidelines…](https://doi.org/10.1097/ccm.0000000000006022) (2023)
- <sub>`critic-294`, draft</sub>

**Does new fever with a changed chest X-ray mean ventilator-associated pneumonia?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* start antibiotics / sample and wait / treat other cause
- *It depends on:* shock, oxygenation change, secretions, chest X-ray, airway culture, days ventilated
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: hospital-acquired and ventilator-associated pneumonia; CDC: ventilator-associated events
- *Documents:* [Management of Adults With Hospital-acquired and Ventilator-associated Pneumonia: 2016 Clinical…](https://doi.org/10.1093/cid/ciw353) (2016)
- <sub>`critic-026`, checked by an AI acting as a specialist</sub>

**Cover resistant staph and Pseudomonas empirically in this new ICU infection?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Cover both / Cover Pseudomonas only / Cover resistant staph only / Narrow cover / Hold until cultures, only if no shock
- *It depends on:* prior cultures, recent antibiotics, local resistance, shock, nasal screen, allergy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: hospital-acquired and ventilator-associated pneumonia; SCCM: Surviving Sepsis Campaign adult guidelines
- *Documents:* [Management of Adults With Hospital-acquired and Ventilator-associated Pneumonia: 2016 Clinical…](https://doi.org/10.1093/cid/ciw353) (2016); [Surviving Sepsis Campaign: International Guidelines for Management of Sepsis and Septic Shock…](https://doi.org/10.1097/ccm.0000000000007075) (2026)
- <sub>`critic-027`, checked by an AI acting as a specialist</sub>

**Treat thick secretions and fever in a ventilated patient when the chest X-ray is clear?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* no antibiotics and re-image / short antibiotic course / inhaled antibiotic
- *It depends on:* oxygen trend, sputum culture, shock, white cells, lung ultrasound, immune suppression
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: hospital-acquired and ventilator-associated pneumonia
- *Documents:* [Management of Adults With Hospital-acquired and Ventilator-associated Pneumonia: 2016 Clinical…](https://doi.org/10.1093/cid/ciw353) (2016)
- <sub>`critic-153`, checked by an AI acting as a specialist</sub>

**Treat yeast grown from a breathing tube sample?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* no antifungal / look for spread first / start antifungal
- *It depends on:* immune status, other body sites growing yeast, blood culture, recent gut surgery, shock, biomarker result
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: candidiasis
- *Documents:* [Clinical Practice Guideline for the Management of Candidiasis: 2016 Update by the Infectious…](https://doi.org/10.1093/cid/civ933) (2016)
- <sub>`critic-154`, checked by an AI acting as a specialist</sub>

**Stop or narrow antibiotics now that cultures and procalcitonin are back?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* stop / narrow / continue
- *It depends on:* culture result, procalcitonin trend, treatment days, source control, organ function
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* IDSA: antimicrobial stewardship; SCCM: Surviving Sepsis Campaign adult guidelines
- *Documents:* [Surviving Sepsis Campaign: International Guidelines for Management of Sepsis and Septic Shock…](https://doi.org/10.1097/ccm.0000000000007075) (2026); [Management of Adults With Hospital-acquired and Ventilator-associated Pneumonia: 2016 Clinical…](https://doi.org/10.1093/cid/ciw353) (2016)
- <sub>`critic-028`, checked by an AI acting as a specialist</sub>

**What next when ventilator pneumonia is no better after three days of antibiotics?**

- *When:* Monitor · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* repeat deep sample and change drugs / CT chest for abscess or empyema / look for another cause and hold drugs steady
- *It depends on:* culture and resistance, dose for size and kidneys, new shadows, pleural fluid, other fever source, immune status
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: hospital-acquired and ventilator-associated pneumonia
- <sub>`critic-155`, checked by an AI acting as a specialist</sub>

**Is this ICU lung event reportable under the national ventilator surveillance rules?**

- *When:* Monitor · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Report the event / Record as not meeting the rules / Send to infection prevention for a second review
- *It depends on:* days on the ventilator, daily lowest oxygen and pressure settings, stable period before, temperature or white cells, new antibiotic days
- *AI:* ■ acts. Today: validated tools
- *Guidance to check:* CDC: NHSN ventilator-associated event surveillance
- <sub>`critic-309`, draft</sub>

</details>

<details>
<summary><b>ICU nutrition</b> (7)</summary>

**Continue tube feeding while a ventilated patient is turned prone?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* continue at the same rate / lower rate with a stomach-emptying drug / feed past the stomach / pause only for the turn
- *It depends on:* feeding tube position, vomiting, vasopressor dose, sedation and paralysis, prone session length, earlier aspiration
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SCCM/ASPEN: nutrition therapy in critical illness with COVID-19
- <sub>`critic-156`, checked by an AI acting as a specialist</sub>

**Feed at full calories, or deliberately less, in the first ICU week?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* low-dose feeding then build up / full target early / target set by measured energy use
- *It depends on:* nutrition state before illness, day of illness, vasopressor dose, phosphate level, body mass index, gut tolerance
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASPEN: nutrition support in adult critical illness
- *Documents:* [Guidelines for the provision of nutrition support therapy in the adult critically ill patient:…](https://doi.org/10.1002/jpen.2267) (2022)
- *Also faced in:* [Nutrition and obesity medicine](nutrition-and-obesity-medicine.md)
- <sub>`critic-157`, checked by an AI acting as a specialist</sub>

**Raise, keep or limit protein for a critically ill patient with kidney injury?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* standard ICU protein / higher protein during continuous dialysis / lower protein until kidneys recover
- *It depends on:* kidney injury stage, dialysis type, urea trend, muscle loss, nitrogen losses from wounds or drains, day of illness
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASPEN: nutrition support in adult critical illness; SCCM: nutrition support in adult critical illness
- <sub>`critic-158`, checked by an AI acting as a specialist</sub>

**Start parenteral nutrition when tube feeding falls short in the first ICU week?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* keep trying tube feeding and wait / supplemental parenteral nutrition now / full parenteral nutrition for a non-working gut
- *It depends on:* nutrition state before illness, days of low intake, gut function, vasopressor dose, line access and infection risk, glucose control
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASPEN: nutrition support in adult critical illness
- *Documents:* [Guidelines for the provision of nutrition support therapy in the adult critically ill patient:…](https://doi.org/10.1002/jpen.2267) (2022)
- *Also faced in:* [Nutrition and obesity medicine](nutrition-and-obesity-medicine.md)
- <sub>`critic-159`, checked by an AI acting as a specialist</sub>

**Start tube feeding while the patient is still on vasopressors?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* low-rate feeding / hold until stable / full feeding
- *It depends on:* vasopressor dose and trend, lactate, gut ischemia signs, bowel continuity, nutrition risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASPEN: nutrition support in adult critical illness; SCCM: nutrition support in adult critical illness
- *Also faced in:* [Nutrition and obesity medicine](nutrition-and-obesity-medicine.md)
- <sub>`critic-029`, checked by an AI acting as a specialist</sub>

**Stop tube feeding hours before a planned extubation, or feed until the tube comes out?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* feed until extubation / hold feeds for a few hours / suction the stomach then extubate
- *It depends on:* chance of reintubation, difficult airway, stomach volume, swallowing risk, insulin infusion running, time feeds already lost
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`critic-160`, checked by an AI acting as a specialist</sub>

**Restart tube feeding at the full rate after a procedure, or build it up?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Restart at the earlier rate / Restart low and raise every few hours / Hold and examine the belly / Use a daily volume target to catch up
- *It depends on:* hours stopped, tolerance before, belly swelling or vomiting, pressure drug dose, gut surgery, insulin still running
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASPEN: critical care nutrition
- <sub>`critic-299`, draft</sub>

</details>

<details>
<summary><b>ICU research consent</b> (1)</summary>

**Enroll a critically ill patient who cannot consent in a trial?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* ask the surrogate / use the approved emergency exception / wait until the patient can decide / do not enroll
- *It depends on:* chance of regaining capacity, surrogate available, risk and likely benefit, time window, earlier stated wishes, ethics board terms
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* FDA: exception from informed consent in emergency research
- <sub>`critic-260`, draft</sub>

</details>

<details>
<summary><b>ICU rounds and workload</b> (2)</summary>

**Whose drug chart should the ICU pharmacist review first?**

- *When:* Dose and deliver · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Review now and call the team / Review before rounds / Review later today
- *It depends on:* number of infusions, kidney or liver function change, dialysis or ECMO, high-risk drugs, new admission, pharmacist score for drug complexity
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* SCCM/ASHP: critical care pharmacy services
- <sub>`critic-270`, draft</sub>

**Which ICU patient should the team see first on morning rounds?**

- *When:* Monitor · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* See the sickest first / See patients ready to leave first / See time-fixed decisions first / Go in bed order
- *It depends on:* getting worse overnight, possible to leave today, breathing trial passed, family or procedure time fixed, new admission waiting, unanswered night question
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SCCM: ICU organization and rounds
- <sub>`critic-269`, draft</sub>

</details>

<details>
<summary><b>ICU transfer requests</b> (1)</summary>

**Accept another hospital's ICU transfer request tonight, redirect it or advise by phone?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Accept now / Accept and hold with phone support until a bed opens / Redirect to a nearer able hospital / Advise and keep locally
- *It depends on:* service missing at the sender, illness severity, bed and nurse free here, distance and weather, patient's goals, harm from waiting
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CMS: EMTALA transfer duties; SCCM: ICU admission and triage
- <sub>`critic-272`, draft</sub>

</details>

<details>
<summary><b>In-hospital cardiac arrest</b> (4)</summary>

**Add vasopressin and a steroid to epinephrine during an in-hospital arrest?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* epinephrine alone / add vasopressin and steroid / steroid only for adrenal failure
- *It depends on:* rhythm, minutes to first epinephrine, steroid dependence, septic or adrenal cause, ICU or ward
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: adult advanced life support
- *Documents:* [Part 9: Adult Advanced Life Support: 2025 American Heart Association Guidelines for…](https://doi.org/10.1161/cir.0000000000001376) (2025)
- <sub>`critic-161`, checked by an AI acting as a specialist</sub>

**Start compressions face down or turn the patient first when a proned patient arrests?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* start face down, then turn when staff are ready / turn at once / shock face down if rhythm allows
- *It depends on:* breathing tube present, staff at the bedside, minutes to turn, rhythm, chest or spine surgery, arterial trace
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: adult basic life support
- <sub>`critic-162`, checked by an AI acting as a specialist</sub>

**Start heart-lung bypass (ECMO) during cardiac arrest not responding to standard resuscitation?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* start ECMO resuscitation / continue standard resuscitation / stop efforts
- *It depends on:* witnessed arrest, rhythm, minutes of resuscitation, age, reversible cause, team on site
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: adult advanced life support; ELSO: extracorporeal cardiopulmonary resuscitation
- *Documents:* [Part 9: Adult Advanced Life Support: 2025 American Heart Association Guidelines for…](https://doi.org/10.1161/cir.0000000000001376) (2025); [Part 4: Systems of Care: 2025 American Heart Association Guidelines for Cardiopulmonary…](https://doi.org/10.1161/cir.0000000000001378) (2025)
- <sub>`critic-057`, checked by an AI acting as a specialist</sub>

**Intubate now, place a supraglottic airway or keep bag-mask breathing during a ward arrest?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* bag-mask / supraglottic airway / intubate without stopping compressions
- *It depends on:* quality of mask breaths, vomiting, operator skill, minutes into arrest, rhythm, likely cause
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: adult advanced life support
- *Documents:* [Part 9: Adult Advanced Life Support: 2025 American Heart Association Guidelines for…](https://doi.org/10.1161/cir.0000000000001376) (2025)
- <sub>`critic-163`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Infusion lines in ICU</b> (2)</summary>

**Which drugs may share a line when an ICU patient has too few ports?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Run compatible drugs together / Retime short infusions / Change a drug to the gut / Place another line
- *It depends on:* drugs and concentrations, compatibility data, pressure drug needing its own line, blood or nutrition running, tablet form possible
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ISMP: intravenous drug safety; INS: infusion therapy standards
- <sub>`critic-295`, draft</sub>

**Change the vasopressor bag with overlapping pumps, or by a quick swap?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Overlap two pumps / Quick swap by two nurses / Ask for a larger or stronger bag next time
- *It depends on:* dose and dependence, minutes left in the bag, spare pump and port, past pressure dips at changes, staff present
- *AI:* ● recommends. Today: early research
- *Guidance to check:* INS: infusion therapy standards; AACN: vasoactive infusions
- <sub>`critic-296`, draft</sub>

</details>

<details>
<summary><b>Limits of treatment</b> (12)</summary>

**Set a no-resuscitation or no-intubation order for this admission?**

- *When:* Triage · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* full code / no resuscitation / no intubation / defer pending discussion
- *It depends on:* capacity, advance directive, surrogate, illness trajectory, patient's goals
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* CMS: advance directives and patient rights; AMA: Code of Medical Ethics
- *Documents:* [Part 3: Ethics: 2025 American Heart Association Guidelines for Cardiopulmonary Resuscitation…](https://doi.org/10.1161/cir.0000000000001371) (2025)
- <sub>`critic-030`, checked by an AI acting as a specialist</sub>

**Continue life support when weaning has failed for weeks and the patient stays dependent?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* long-term acute care hospital / more weeks of ICU weaning / tracheostomy with set goals / stop and give comfort care
- *It depends on:* age and function before illness, brain recovery, kidney failure, other organs, patient's values, long-term care options
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ATS: palliative care for respiratory diseases and critical illness
- <sub>`critic-164`, checked by an AI acting as a specialist</sub>

**Continue organ support, or shift to comfort care when recovery looks unlikely?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* continue / time-limited trial / withdraw and give comfort care
- *It depends on:* patient's known values, prognosis, organs failing, response to treatment, family understanding
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ATS: potentially inappropriate treatments in ICUs; SCCM: family-centered care
- *Documents:* [Clinical Practice Guidelines on Adult End-of-Life Care in the ICU](https://sccm.org/clinical-resources/guidelines/guidelines/clinical-practice-guidelines-on-adult-end-of-life-care-in-the-icu) (2025)
- <sub>`critic-031`, checked by an AI acting as a specialist</sub>

**Extend a time-limited ICU trial at its review date, or stop?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* stop and give comfort care / extend to a new set date / continue without adding new support / full continued treatment
- *It depends on:* agreed signs of success, organ failure trend, new complications, patient's values, surrogate understanding, expected function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATS: potentially inappropriate treatments in ICUs; ATS: palliative care for respiratory diseases and critical illness
- <sub>`critic-165`, checked by an AI acting as a specialist</sub>

**Provide, limit or refuse ICU treatment the team thinks will not help an adult?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* more meetings with palliative care / ethics review process / transfer to a willing hospital / treat while the process runs
- *It depends on:* chance of benefit, patient's stated values, surrogate's reasons, second opinion, state law, time available
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* SCCM: adult end-of-life care in the ICU; ATS: potentially inappropriate treatments in ICUs
- *Documents:* [Clinical Practice Guidelines on Adult End-of-Life Care in the ICU](https://sccm.org/clinical-resources/guidelines/guidelines/clinical-practice-guidelines-on-adult-end-of-life-care-in-the-icu) (2025)
- <sub>`critic-166`, checked by an AI acting as a specialist</sub>

**Seek ethics or court review when parents and the team disagree on life support for a child?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* continue with more meetings / ethics consult / transfer to willing team / court review
- *It depends on:* prognosis, burden of treatment, parents' reasons, child's own views, second opinion, state law
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAP: forgoing life-sustaining medical treatment; ATS: potentially inappropriate treatments in ICUs
- <sub>`critic-058`, checked by an AI acting as a specialist</sub>

**Give comfort drugs before the ventilator is withdrawn, or only when distress appears?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* give before and adjust to distress / ready at bedside and give at first distress / raise existing infusions first
- *It depends on:* alertness, breathing effort, current opioid and sedative doses, expected distress, paralytic still active, family wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCCM: adult end-of-life care in the ICU
- *Documents:* [Clinical Practice Guidelines on Adult End-of-Life Care in the ICU](https://sccm.org/clinical-resources/guidelines/guidelines/clinical-practice-guidelines-on-adult-end-of-life-care-in-the-icu) (2025)
- <sub>`critic-167`, checked by an AI acting as a specialist</sub>

**Which hormone or pressor for a brain-dead donor whose blood pressure is falling?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* fluids and vasopressin / norepinephrine / steroid / thyroid hormone only if heart stays weak
- *It depends on:* volume status, urine output and sodium, heart function on echo, current pressor dose, organs planned, consent
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCCM: management of the potential organ donor; Canadian Blood Services: deceased donor management
- *Documents:* [Management of the Potential Organ Donor in the ICU](https://www.sccm.org/clinical-resources/guidelines/guidelines/management-of-the-potential-organ-donor-in-the-icu) (2015)
- <sub>`critic-168`, checked by an AI acting as a specialist</sub>

**Stop the ventilator at the request of an awake, capable patient who depends on it?**

- *When:* Monitor · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* honor after capacity check with comfort drugs / treat depression or pain and revisit soon / offer a time-limited change of plan / ethics consult
- *It depends on:* decision capacity, depression or pain, understanding of outlook, consistency of request, reversible burdens, state law
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ATS: palliative care for respiratory diseases and critical illness; AMA: Code of Medical Ethics
- <sub>`critic-169`, checked by an AI acting as a specialist</sub>

**Call the organ donation organization now, before a decision to stop life support is final?**

- *When:* Hand over and follow up · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* call now and let them judge suitability / call as soon as trigger signs appear / call and delay withdrawal until they reply
- *It depends on:* brain injury severity, planned withdrawal, brainstem reflexes, donor registration, local trigger criteria, coroner case
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CMS: hospital organ procurement requirements; NCS: organ donation at the end of life
- *Documents:* [Education and Ethical Guidance for Organ Donation at the End-of-Life: An Ethical Guidance…](https://doi.org/10.1007/s12028-026-02619-8) (2026)
- <sub>`critic-032`, checked by an AI acting as a specialist</sub>

**Plan donation after circulatory death when death within the time limit is uncertain?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* plan donation with a comfort care fallback / bedside check of breathing drive first / comfort care without donation
- *It depends on:* breathing drive off support, ventilator and vasopressor needs, brain injury, age, family wishes, authorization on file
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ATS: donation after circulatory determination of death; Canadian Blood Services: donation after circulatory death
- *Documents:* [Ethical and Policy Considerations in Organ Donation after Circulatory Determination of Death](https://www.thoracic.org/statements/resources/hcpeeolc/Ethical-and-Policy-Considerations-in-DCDD.pdf) (2012)
- <sub>`critic-170`, checked by an AI acting as a specialist</sub>

**Move a dying ICU patient home or to hospice before life support stops?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* stay in ICU with comfort care / palliative care unit or ward / hospice house / home with a hospice and transport team
- *It depends on:* patient's wishes, likely survival time after stopping, ventilator and vasopressor needs, travel distance, symptom support at home, family readiness
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* SCCM: adult end-of-life care in the ICU; ATS: palliative care for respiratory diseases and critical illness
- <sub>`critic-261`, draft</sub>

</details>

<details>
<summary><b>Moving ICU patients</b> (1)</summary>

**Send this ICU patient to a scan with a nurse alone, or a full transport team?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Nurse and transporter with monitor / Nurse and respiratory therapist / Add a doctor able to manage the airway / Delay until steadier
- *It depends on:* ventilator settings, infusions for blood pressure, airway security, recent instability, distance and time away, agitation
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SCCM: transport of critically ill patients
- *Documents:* [Guidelines for the inter- and intrahospital transport of critically ill patients](https://doi.org/10.1097/01.CCM.0000104917.39204.0A) (2004)
- <sub>`critic-277`, draft</sub>

</details>

<details>
<summary><b>Neuromuscular respiratory failure</b> (3)</summary>

**Investigate new limb weakness in ICU, or start rehabilitation for critical illness weakness?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Urgent brain or spine MRI / Nerve and muscle studies / Rehabilitation and repeat strength testing
- *It depends on:* one-sided or symmetrical, sensory level, reflexes, face or eye weakness, steroid or paralytic exposure, muscle enzyme level
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATS: ICU-acquired weakness diagnosis
- <sub>`critic-171`, checked by an AI acting as a specialist</sub>

**Choose tracheostomy or mask ventilation for nerve or muscle disease that prevents weaning?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Extubate to mask support with cough assist / Tracheostomy / Keep the tube while treatment works / Comfort-focused care
- *It depends on:* expected recovery, swallowing and secretions, cough strength, hours of support needed, home caregivers, patient's wishes
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* CHEST: respiratory management of neuromuscular weakness
- *Documents:* [Respiratory Management of Patients With Neuromuscular Weakness: An American College of Chest…](https://doi.org/10.1016/j.chest.2023.03.011) (2023)
- <sub>`critic-172`, checked by an AI acting as a specialist</sub>

**Intubate electively in Guillain-Barré or myasthenic crisis as breathing capacity falls?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* elective intubation / mask ventilation trial in myasthenia / ICU watch with serial measures
- *It depends on:* vital capacity trend, neck and bulbar weakness, cough, carbon dioxide, pace of weakness
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AAN: Guillain-Barré syndrome; MGFA: myasthenia gravis management
- *Documents:* [European Academy of Neurology/Peripheral Nerve Society Guideline on diagnosis and treatment of…](https://doi.org/10.1111/ene.16073) (2023)
- <sub>`critic-059`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Obstetric critical illness</b> (6)</summary>

**Order urgent brain imaging when a patient stays drowsy or weak after an eclamptic seizure?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* CT now / MRI with vein images / treat pressure and check magnesium, then recheck soon
- *It depends on:* focal signs, minutes since seizure, blood pressure, platelets, magnesium level, headache onset
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: gestational hypertension and preeclampsia
- *Documents:* [Gestational Hypertension and Preeclampsia: ACOG Practice Bulletin, Number 222](https://doi.org/10.1097/aog.0000000000003891) (2020)
- <sub>`critic-173`, checked by an AI acting as a specialist</sub>

**Which cause to treat first in shock around birth when visible bleeding doesn't explain it?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* look for hidden bleeding / treat as sepsis / treat as clot, amniotic embolism or heart failure / treat a high spinal block
- *It depends on:* minutes since birth or epidural, belly pain, fever, chest symptoms, clotting results, bedside heart and belly ultrasound
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: critical care in pregnancy; SMFM: maternal sepsis
- <sub>`critic-174`, checked by an AI acting as a specialist</sub>

**Deliver the baby to help a ventilated mother, or continue the pregnancy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* continue with daily team review / deliver for fetal or obstetric reasons only / deliver now for the mother's sake
- *It depends on:* gestation, fetal tracing, cause of lung failure, ventilator trend, clotting, reversible illness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: critical care in pregnancy
- *Documents:* [Critical Care in Pregnancy](https://www.guidelinecentral.com/guideline/41860/) (2019)
- <sub>`critic-175`, checked by an AI acting as a specialist</sub>

**Turn a pregnant patient with severe lung injury face down?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* prone with belly supported / side-lying position / optimize the ventilator first / refer for lung support (ECMO)
- *It depends on:* gestation and belly size, oxygenation ratio, fetal tracing, staff trained in padding, airway security, delivery plan
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SMFM: COVID-19 respiratory failure in pregnancy
- <sub>`critic-176`, checked by an AI acting as a specialist</sub>

**Which support next when the right heart fails after amniotic fluid embolism?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* norepinephrine with an inotrope / add an inhaled lung-vessel dilator / heart-lung support (ECMO) / more blood products first
- *It depends on:* right heart on echo, blood pressure, oxygen level, clotting failure and bleeding, delivery done, ECMO team on site
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SMFM: amniotic fluid embolism; ELSO: pregnant and peripartum patients
- *Documents:* [ELSO 2025 Narrative Guideline on Pregnant and Peripartum Extracorporeal Membrane Oxygenation](https://www.ovid.com/jnls/asaiojournal/fulltext/10.1097/mat.0000000000002556~elso-2025-narrative-guideline-on-pregnant-and-peripartum) (2025)
- <sub>`critic-177`, checked by an AI acting as a specialist</sub>

**Accept high carbon dioxide or lower oxygen in a ventilated pregnant patient?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* aim for normal pregnancy gases / accept mild high carbon dioxide with fetal monitoring / refer for lung support (ECMO)
- *It depends on:* gestation, oxygen saturation, carbon dioxide and pH, plateau pressure, fetal tracing, lung injury severity
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: critical care in pregnancy; ELSO: pregnant and peripartum patients
- *Documents:* [Critical Care in Pregnancy](https://www.guidelinecentral.com/guideline/41860/) (2019); [ELSO 2025 Narrative Guideline on Pregnant and Peripartum Extracorporeal Membrane Oxygenation](https://www.ovid.com/jnls/asaiojournal/fulltext/10.1097/mat.0000000000002556~elso-2025-narrative-guideline-on-pregnant-and-peripartum) (2025)
- <sub>`critic-178`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Pediatric sepsis</b> (9)</summary>

**Does this child with infection have organ dysfunction that makes it sepsis needing ICU care?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* treat as sepsis in ICU / treat on ward with timed review / look for another cause
- *It depends on:* breathing support, blood pressure for age, lactate, platelets, alertness, immune status
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* SCCM: pediatric sepsis criteria; SCCM: Surviving Sepsis Campaign pediatric guidelines
- *Documents:* [Executive Summary: Surviving Sepsis Campaign International Guidelines for the Management of…](https://discovery.ucl.ac.uk/id/eprint/10224105/1/Peters_SSC%20Children%27s%20Manuscript%20EXEC%20SUM_R1%20CLEAN_28Jan2026.pdf) (2026); [Surviving Sepsis Campaign Children's Guidelines](https://sccm.org/survivingsepsiscampaign/guidelines-and-resources/surviving-sepsis-campaign-pediatric-guidelines) (2026)
- <sub>`critic-060`, checked by an AI acting as a specialist</sub>

**Move a child in septic shock to an ECMO center early, before drugs have failed?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* transfer now / send a retrieval team to assess / stay with hourly review and the center on the phone
- *It depends on:* vasopressor dose and trend, lactate trend, heart function on echo, oxygen need, immune suppression or cancer, travel time and team
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCCM: Surviving Sepsis Campaign pediatric guidelines; ELSO: pediatric cardiac failure support
- <sub>`critic-252`, draft</sub>

**Give fluid boluses to a child with sepsis when intensive care is hours away?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* bolus with recheck each time / maintenance fluid only / early vasopressor and transfer
- *It depends on:* low blood pressure for age, skin refill, liver size, breathing effort, severe anemia or malnutrition, transfer time
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCCM: Surviving Sepsis Campaign pediatric guidelines
- *Documents:* [Executive Summary: Surviving Sepsis Campaign International Guidelines for the Management of…](https://discovery.ucl.ac.uk/id/eprint/10224105/1/Peters_SSC%20Children%27s%20Manuscript%20EXEC%20SUM_R1%20CLEAN_28Jan2026.pdf) (2026)
- <sub>`critic-179`, checked by an AI acting as a specialist</sub>

**Give hydrocortisone to a child whose septic shock resists fluid and vasopressors?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* hydrocortisone / no steroid / stress dose only for known or likely adrenal failure
- *It depends on:* vasopressor dose, steroid use before illness, brain or adrenal disease, purpura, etomidate given, glucose
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCCM: Surviving Sepsis Campaign pediatric guidelines
- *Documents:* [Executive Summary: Surviving Sepsis Campaign International Guidelines for the Management of…](https://discovery.ucl.ac.uk/id/eprint/10224105/1/Peters_SSC%20Children%27s%20Manuscript%20EXEC%20SUM_R1%20CLEAN_28Jan2026.pdf) (2026)
- <sub>`critic-180`, checked by an AI acting as a specialist</sub>

**Start epinephrine, norepinephrine or more fluid in a child with septic shock?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* epinephrine / norepinephrine / further fluid bolus
- *It depends on:* age, warm or cold extremities, liver size, lactate, fluid given, heart function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCCM: Surviving Sepsis Campaign pediatric guidelines; AHA: Pediatric Advanced Life Support
- *Documents:* [Executive Summary: Surviving Sepsis Campaign International Guidelines for the Management of…](https://discovery.ucl.ac.uk/id/eprint/10224105/1/Peters_SSC%20Children%27s%20Manuscript%20EXEC%20SUM_R1%20CLEAN_28Jan2026.pdf) (2026)
- <sub>`critic-033`, checked by an AI acting as a specialist</sub>

**Start veno-arterial ECMO for a child in septic shock not responding to anything else?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* continue maximal treatment / start or transfer for ECMO / set limits with the family
- *It depends on:* heart function, weight, bleeding or low platelets, lactate trend, days ventilated, distance to an ECMO center
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCCM: Surviving Sepsis Campaign pediatric guidelines; ELSO: pediatric cardiac failure support
- *Documents:* [Executive Summary: Surviving Sepsis Campaign International Guidelines for the Management of…](https://discovery.ucl.ac.uk/id/eprint/10224105/1/Peters_SSC%20Children%27s%20Manuscript%20EXEC%20SUM_R1%20CLEAN_28Jan2026.pdf) (2026)
- <sub>`critic-181`, checked by an AI acting as a specialist</sub>

**Which drug to add when a child in septic shock is on a high catecholamine dose?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* vasopressin / inodilator such as milrinone / raise the current drug / second catecholamine
- *It depends on:* heart function on echo, warm or cold skin, blood pressure, rhythm, kidney function, blood calcium
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCCM: Surviving Sepsis Campaign pediatric guidelines
- *Documents:* [Executive Summary: Surviving Sepsis Campaign International Guidelines for the Management of…](https://discovery.ucl.ac.uk/id/eprint/10224105/1/Peters_SSC%20Children%27s%20Manuscript%20EXEC%20SUM_R1%20CLEAN_28Jan2026.pdf) (2026)
- <sub>`critic-182`, checked by an AI acting as a specialist</sub>

**Accept a lower oxygen saturation in a ventilated child once septic shock is controlled?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* lower range / usual higher range / adjust by blood gas
- *It depends on:* time since shock, brain injury, heart defect, lung hypertension, anemia, skin tone and sensor accuracy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SCCM: Surviving Sepsis Campaign pediatric guidelines
- *Documents:* [Executive Summary: Surviving Sepsis Campaign International Guidelines for the Management of…](https://discovery.ucl.ac.uk/id/eprint/10224105/1/Peters_SSC%20Children%27s%20Manuscript%20EXEC%20SUM_R1%20CLEAN_28Jan2026.pdf) (2026)
- <sub>`critic-183`, checked by an AI acting as a specialist</sub>

**Start a vasopressor through a peripheral vein in a child, or wait for central access?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* peripheral vein now / bone needle / central line first
- *It depends on:* blood pressure for age, vein size and site, drug strength, monitoring of the site, operator skill, transfer time
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCCM: Surviving Sepsis Campaign pediatric guidelines
- *Documents:* [Executive Summary: Surviving Sepsis Campaign International Guidelines for the Management of…](https://discovery.ucl.ac.uk/id/eprint/10224105/1/Peters_SSC%20Children%27s%20Manuscript%20EXEC%20SUM_R1%20CLEAN_28Jan2026.pdf) (2026)
- <sub>`critic-184`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Poisoning</b> (1)</summary>

**Which treatment for wide-complex rhythm and shock from a sodium channel blocker overdose?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* sodium bicarbonate boluses / add lipid emulsion / vasopressors and refer for ECMO / lidocaine for persisting arrhythmia
- *It depends on:* drug taken, width of the main ECG complex, blood pH, seizures, blood pressure, sodium level
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: special circumstances of resuscitation
- *Documents:* [Part 10: Adult and Pediatric Special Circumstances of Resuscitation: 2025 American Heart…](https://doi.org/10.1161/cir.0000000000001380) (2025)
- <sub>`critic-185`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Pressure injury from devices</b> (1)</summary>

**Change the breathing mask or pad the skin when the nose is getting sore?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Rotate to another mask shape / Add a thin dressing and loosen straps / Give breaks on high-flow oxygen
- *It depends on:* skin color and breakdown, hours a day on the mask, leak, breaks possible, other mask shapes in stock, mask support still vital
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NPIAP: device-related pressure injury; AARC: noninvasive ventilation
- <sub>`critic-301`, draft</sub>

</details>

<details>
<summary><b>Pulmonary embolism</b> (3)</summary>

**Give full-dose clot-dissolving drug in pulmonary embolism with low blood pressure?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* systemic thrombolysis / catheter treatment / surgical removal / anticoagulation alone
- *It depends on:* blood pressure, clinical severity category, right heart strain, recent surgery, stroke history, catheter service
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: acute pulmonary embolism; CHEST: antithrombotic therapy for venous thromboembolism
- *Documents:* [2026 AHA/ACC/ACCP/ACEP/CHEST/SCAI/SHM/SIR/SVM/SVN Guideline for the Evaluation and Management…](https://doi.org/10.1161/cir.0000000000001415) (2026)
- *Also faced in:* [Emergency medicine](emergency-medicine.md), [Pulmonology and sleep](pulmonology-and-sleep.md)
- <sub>`critic-034`, checked by an AI acting as a specialist</sub>

**What next when shock persists after a clot-dissolving drug for a lung clot?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* catheter clot removal / surgical clot removal / veno-arterial ECMO as a bridge / repeat clot-dissolving drug
- *It depends on:* hours since the drug, vasopressor dose, right heart function, bleeding, clot location, team on site
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: acute pulmonary embolism; CHEST: antithrombotic therapy for venous thromboembolism
- *Documents:* [2026 AHA/ACC/ACCP/ACEP/CHEST/SCAI/SHM/SIR/SVM/SVN Guideline for the Evaluation and Management…](https://doi.org/10.1161/cir.0000000000001415) (2026)
- <sub>`critic-186`, checked by an AI acting as a specialist</sub>

**Pause heparin during a clot-dissolving drug for a lung clot, and restart it when?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* pause and restart when clotting time falls / continue throughout / switch to injected heparin later
- *It depends on:* drug and dose, heparin type and last dose, clotting time, bleeding, body weight, catheter in place
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: alteplase label; AHA: acute pulmonary embolism
- <sub>`critic-187`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Sedation and pain</b> (8)</summary>

**Treat agitation after long sedation as drug withdrawal?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Restart and taper more slowly / Add dexmedetomidine or clonidine / Look for infection, pain or low oxygen first
- *It depends on:* days on opioid or benzodiazepine, speed of dose cuts, sweating, dilated pupils or diarrhea, fever, home alcohol or drug use, delirium screen
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SCCM: pain, agitation, delirium, immobility and sleep (PADIS)
- <sub>`critic-188`, checked by an AI acting as a specialist</sub>

**Use propofol or dexmedetomidine for continuous sedation?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* propofol / dexmedetomidine / pain relief first without sedative / benzodiazepine
- *It depends on:* heart rate, blood pressure, triglycerides, depth needed, extubation timing, alcohol withdrawal
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SCCM: pain, agitation, delirium, immobility and sleep (PADIS)
- *Documents:* [A Focused Update to the Clinical Practice Guidelines for the Prevention and Management of…](https://doi.org/10.1097/ccm.0000000000006574) (2025)
- <sub>`critic-035`, checked by an AI acting as a specialist</sub>

**Which main sedative for a ventilated child after pain is treated?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Dexmedetomidine / Midazolam / Ketamine / Short propofol use near extubation
- *It depends on:* age, heart rate and blood pressure, expected days, delirium, heart disease or mitochondrial disease, depth needed
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SCCM: pediatric pain, agitation, delirium and withdrawal
- *Documents:* [2022 Society of Critical Care Medicine Clinical Practice Guidelines on Prevention and…](https://doi.org/10.1097/pcc.0000000000002873) (2022)
- <sub>`critic-189`, checked by an AI acting as a specialist</sub>

**Add ketamine or another non-opioid when opioid needs keep rising in ICU?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Add low-dose ketamine / Add acetaminophen or nerve-pain drug / Nerve block or epidural / Raise or change the opioid
- *It depends on:* pain score or behavior scale, bowel function, liver and kidney function, prior opioid use, psychosis or heart disease, pain source
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SCCM: pain, agitation, delirium, immobility and sleep (PADIS)
- <sub>`critic-190`, checked by an AI acting as a specialist</sub>

**Set light or deep sedation for this ventilated patient today?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* light target / deep target / daily interruption
- *It depends on:* ventilator synchrony, oxygenation, brain pressure, paralysis, agitation, seizure
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SCCM: pain, agitation, delirium, immobility and sleep (PADIS)
- *Documents:* [Liberation From Mechanical Ventilation in Critically Ill Adults: An Official American College…](https://doi.org/10.1016/j.chest.2016.10.036) (2017)
- <sub>`critic-036`, checked by an AI acting as a specialist</sub>

**Stop propofol when acid, muscle enzymes or blood fats rise?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop and change sedative now / Lower dose and repeat tests if only fats are raised / Look for another cause while changing drug
- *It depends on:* dose and hours of infusion, lactate and pH, creatine kinase, heart rhythm, triglycerides, vasopressor or steroid use
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: propofol label
- <sub>`critic-191`, checked by an AI acting as a specialist</sub>

**Taper opioid and sedative infusions slowly or stop them in a child after prolonged sedation?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* scheduled taper / switch to enteral drugs then taper / stop and monitor
- *It depends on:* days on infusion, cumulative dose, withdrawal score, age, extubation plan, feeding route
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* SCCM: pediatric pain, agitation, delirium and withdrawal
- *Documents:* [Executive Summary of the Second International Guidelines for the Diagnosis and Management of…](https://doi.org/10.1097/pcc.0000000000003147) (2023); [2022 Society of Critical Care Medicine Clinical Practice Guidelines on Prevention and…](https://doi.org/10.1097/pcc.0000000000002873) (2022)
- <sub>`critic-062`, checked by an AI acting as a specialist</sub>

**Use a processed EEG monitor, or bedside signs, for sedation depth during paralysis?**

- *When:* Monitor · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Add a processed EEG monitor / Deep sedation confirmed before paralysis, then vital signs / Pause the paralytic to recheck depth
- *It depends on:* paralytic type and length, sedative dose, blood pressure and tearing, seizure risk, monitor available, kidney or liver failure
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SCCM: neuromuscular blockade in ARDS
- *Documents:* [Society of Critical Care Medicine Guidelines for the Administration of Neuromuscular Blockade…](https://doi.org/10.1097/ccm.0000000000007002) (2026)
- <sub>`critic-192`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Septic shock</b> (19)</summary>

**Act on an AI sepsis flag in an adult before the team suspects infection?**

- *When:* Triage · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* bedside review with cultures and lactate now / review and dismiss with a documented reason / start sepsis treatment
- *It depends on:* flag time and factors shown, vital sign trend, lactate, possible infection source, recent surgery or trauma, other explanation for the changes
- *AI:* ▲ informs. Today: authorized product, such as Bayesian Health Sepsis Flagging Device
- *Guidance to check:* SCCM: Surviving Sepsis Campaign adult guidelines
- *Documents:* [Surviving Sepsis Campaign: International Guidelines for Management of Sepsis and Septic Shock…](https://doi.org/10.1097/ccm.0000000000007075) (2026)
- <sub>`critic-193`, checked by an AI acting as a specialist</sub>

**Is this organ dysfunction due to sepsis or a non-infectious mimic?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* treat as sepsis / rapid workup before antibiotics / treat the alternative cause
- *It depends on:* temperature, white cells, procalcitonin, lactate, suspected source, recent surgery or pancreatitis
- *AI:* ▲ informs. Today: authorized product, such as Sepsis ImmunoScore
- *Guidance to check:* SCCM: Surviving Sepsis Campaign adult guidelines; CDC: hospital sepsis program
- *Documents:* [Surviving Sepsis Campaign: International Guidelines for Management of Sepsis and Septic Shock…](https://doi.org/10.1097/ccm.0000000000007075) (2026)
- <sub>`critic-037`, checked by an AI acting as a specialist</sub>

**Does sepsis in pregnancy or after birth need ICU and early delivery?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* ICU without delivery / deliver after stabilizing / high-dependency obstetric care
- *It depends on:* gestation, source, lactate, blood pressure, fetal tracing, uterine infection
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SMFM: sepsis during pregnancy and the puerperium; ACOG: critical care in pregnancy
- <sub>`critic-038`, checked by an AI acting as a specialist</sub>

**Set a ceiling on vasopressors when shock worsens on three drugs?**

- *When:* Risk and prognosis · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* keep raising with a set review time / hold at a ceiling without new support / refer for mechanical support / comfort-focused care
- *It depends on:* combined vasopressor dose and trend, lactate trend, reversible cause or source still to treat, organs failing, limb or gut ischemia, patient's wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATS: potentially inappropriate treatments in ICUs; SCCM: adult end-of-life care in the ICU
- <sub>`critic-251`, draft</sub>

**Add albumin when a septic patient has already had large volumes of crystalloid?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* crystalloid alone / add albumin / stop fluid and raise the vasopressor
- *It depends on:* fluid given so far, cirrhosis, serum albumin, brain injury, oxygen need, vasopressor dose
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SCCM: Surviving Sepsis Campaign adult guidelines
- *Documents:* [Hot off the presses: Bullet Points for the 2026 Updated Surviving Sepsis Campaign Guidelines](https://em.umaryland.edu/educational_pearls/5041) (2026)
- <sub>`critic-194`, checked by an AI acting as a specialist</sub>

**Add dobutamine, switch to epinephrine or give neither when sepsis weakens the heart?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* add dobutamine to norepinephrine / switch to epinephrine alone / no inotrope and repeat echo / refer for mechanical support
- *It depends on:* ejection fraction now and before, lactate, skin refill, heart rate and rhythm, blood pressure, outflow obstruction
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCCM: Surviving Sepsis Campaign adult guidelines
- *Documents:* [Mar 2026 SCCM/ESICM sepsis guideline spotlight](https://www.guidelinecentral.com/insights/mar-2026-sccmesicm-sepsis-guideline-spotlight/) (2026)
- <sub>`critic-195`, checked by an AI acting as a specialist</sub>

**Add vasopressin as a second agent as the norepinephrine dose climbs?**

- *When:* Choose treatment · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* add vasopressin / keep raising norepinephrine / add epinephrine
- *It depends on:* norepinephrine dose, heart rate, gut or finger ischemia, heart function, urine output
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SCCM: Surviving Sepsis Campaign adult guidelines
- *Documents:* [Mar 2026 SCCM/ESICM sepsis guideline spotlight](https://www.guidelinecentral.com/insights/mar-2026-sccmesicm-sepsis-guideline-spotlight/) (2026)
- <sub>`critic-039`, checked by an AI acting as a specialist</sub>

**Go for source control within hours, or keep stabilizing first?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* urgent surgery / percutaneous drainage / stabilize then reassess
- *It depends on:* infection source, vasopressor dose, clotting, drainage options, surgical fitness, trend
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCCM: Surviving Sepsis Campaign adult guidelines
- *Documents:* [Surviving Sepsis Campaign: International Guidelines for Management of Sepsis and Septic Shock…](https://doi.org/10.1097/ccm.0000000000007075) (2026)
- <sub>`critic-041`, checked by an AI acting as a specialist</sub>

**Start hydrocortisone in septic shock with an ongoing vasopressor need?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* hydrocortisone alone / hydrocortisone plus fludrocortisone / no steroid
- *It depends on:* vasopressor dose and duration, source control, prior steroid use, glucose, uncontrolled fungal infection
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SCCM: corticosteroids in sepsis, ARDS and pneumonia; SCCM: Surviving Sepsis Campaign adult guidelines
- *Documents:* [Mar 2026 SCCM/ESICM sepsis guideline spotlight](https://www.guidelinecentral.com/insights/mar-2026-sccmesicm-sepsis-guideline-spotlight/) (2026)
- <sub>`critic-040`, checked by an AI acting as a specialist</sub>

**Treat a vasopressor leak into the skin with an injected antidote, or watch it?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* move the infusion and inject phentolamine / move the infusion and use terbutaline or nitrate paste / move the infusion and watch closely
- *It depends on:* drug leaked, volume, minutes since leak, skin blanching, hand or foot circulation, blood pressure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: norepinephrine bitartrate label
- <sub>`critic-196`, checked by an AI acting as a specialist</sub>

**Try blood filtering or plasma exchange for septic shock that is not responding?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* no filtering and optimize standard care / filtering only within a trial / plasma exchange as rescue
- *It depends on:* source control done, endotoxin level if available, platelets, vasopressor dose, trial available, bleeding risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCCM: Surviving Sepsis Campaign adult guidelines
- *Documents:* [Mar 2026 SCCM/ESICM sepsis guideline spotlight](https://www.guidelinecentral.com/insights/mar-2026-sccmesicm-sepsis-guideline-spotlight/) (2026)
- <sub>`critic-197`, checked by an AI acting as a specialist</sub>

**Use a balanced salt solution or normal saline for the first fluid in septic shock?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* balanced crystalloid / normal saline / start saline then switch as chloride rises
- *It depends on:* sodium and chloride, potassium, kidney function, brain injury, liver failure, blood pH
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SCCM: Surviving Sepsis Campaign adult guidelines
- *Documents:* [Mar 2026 SCCM/ESICM sepsis guideline spotlight](https://www.guidelinecentral.com/insights/mar-2026-sccmesicm-sepsis-guideline-spotlight/) (2026)
- <sub>`critic-198`, checked by an AI acting as a specialist</sub>

**Which drug to add when norepinephrine plus vasopressin still fails in septic shock?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* epinephrine / angiotensin II / methylene blue or hydroxocobalamin / re-check source and reversible causes first
- *It depends on:* heart function, heart rhythm, lactate, recent clots, kidney replacement, serotonin drugs or G6PD deficiency
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCCM: Surviving Sepsis Campaign adult guidelines
- *Documents:* [Mar 2026 SCCM/ESICM sepsis guideline spotlight](https://www.guidelinecentral.com/insights/mar-2026-sccmesicm-sepsis-guideline-spotlight/) (2026)
- <sub>`critic-199`, checked by an AI acting as a specialist</sub>

**Accept a lower mean blood pressure target in an older adult with septic shock?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* lower target range / standard target / short trial of a higher target
- *It depends on:* age, long-standing hypertension, urine output, lactate, vasopressor dose, new arrhythmia or limb ischemia
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SCCM: Surviving Sepsis Campaign adult guidelines
- *Documents:* [Hot off the presses: Bullet Points for the 2026 Updated Surviving Sepsis Campaign Guidelines](https://em.umaryland.edu/educational_pearls/5041) (2026)
- <sub>`critic-200`, checked by an AI acting as a specialist</sub>

**Give more fluid after the first resuscitation, or raise the vasopressor instead?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* more crystalloid / increase vasopressor / remove fluid
- *It depends on:* leg-raise response, lactate trend, capillary refill, oxygen need, heart function, kidney failure
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SCCM: Surviving Sepsis Campaign adult guidelines
- *Documents:* [Mar 2026 SCCM/ESICM sepsis guideline spotlight](https://www.guidelinecentral.com/insights/mar-2026-sccmesicm-sepsis-guideline-spotlight/) (2026)
- <sub>`critic-042`, checked by an AI acting as a specialist</sub>

**Give the beta-lactam as a long infusion or as short repeated doses in sepsis?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* loading dose then long infusion / short repeated doses / long infusion guided by drug levels
- *It depends on:* organism and resistance, kidney function, dialysis, seizure risk, line access, drug stability
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SCCM: Surviving Sepsis Campaign adult guidelines
- *Documents:* [Mar 2026 SCCM/ESICM sepsis guideline spotlight](https://www.guidelinecentral.com/insights/mar-2026-sccmesicm-sepsis-guideline-spotlight/) (2026)
- <sub>`critic-201`, checked by an AI acting as a specialist</sub>

**Keep giving fluid or vasopressor when lactate stays high but skin refill has recovered?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* hold treatment steady and recheck / search for gut ischemia or another cause / give more only if fluid-responsive
- *It depends on:* capillary refill time, lactate trend, epinephrine or metformin use, liver failure, belly signs, fluid response test
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCCM: Surviving Sepsis Campaign adult guidelines
- *Documents:* [Surviving Sepsis Campaign: International Guidelines for Management of Sepsis and Septic Shock…](https://doi.org/10.1097/ccm.0000000000007075) (2026)
- <sub>`critic-202`, checked by an AI acting as a specialist</sub>

**Stop hydrocortisone at once or taper it when septic shock has resolved?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* stop at once / short taper / continue as replacement and test the adrenal glands
- *It depends on:* days on steroid, hours off vasopressors, steroid use before illness, glucose, etomidate use, ongoing lung disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SCCM: corticosteroids in sepsis, ARDS and pneumonia
- <sub>`critic-203`, checked by an AI acting as a specialist</sub>

**Taper norepinephrine or vasopressin first as septic shock settles?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* norepinephrine down first / vasopressin off first / lower both by turns
- *It depends on:* current doses, blood pressure trend, heart rate, urine output, sodium, finger or gut ischemia
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`critic-204`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Severe acid-base and electrolyte crisis</b> (4)</summary>

**Which cause to act on first when lactate climbs without low blood pressure?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* stop the likely drug and give thiamine / urgent CT for dead bowel / treat hidden shock or sepsis / recheck after seizure or beta-agonist wears off
- *It depends on:* metformin, linezolid or beta-agonist use, propofol dose, belly pain, liver function, poor nutrition, seizure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`critic-205`, checked by an AI acting as a specialist</sub>

**Dialyze for life-threatening high calcium, or rely on fluids and drugs?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* fluids with calcitonin and a bone drug / urgent low-calcium dialysis plus drugs / comfort-focused care
- *It depends on:* calcium level, coma or arrhythmia, kidney function, urine output, heart failure, cause and outlook
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Endocrine Society: hypercalcemia of malignancy
- *Documents:* [Treatment of Hypercalcemia of Malignancy in Adults: An Endocrine Society Clinical Practice…](https://doi.org/10.1210/clinem/dgac621) (2023)
- <sub>`critic-206`, checked by an AI acting as a specialist</sub>

**Give sodium bicarbonate for severe metabolic acidosis with kidney injury?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* bicarbonate infusion / no bicarbonate and treat the cause / start dialysis
- *It depends on:* blood pH, kidney injury stage, lactate, ability to breathe off carbon dioxide, sodium and fluid overload, ionized calcium
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SCCM: Surviving Sepsis Campaign adult guidelines
- *Documents:* [KDIGO 2026 Clinical Practice Guideline for Acute Kidney Injury (AKI) and Acute Kidney Disease…](https://kdigo.org/wp-content/uploads/2026/03/KDIGO-2026-AKI-AKD-Guideline-Public-Review-Draft-March-2026.pdf) (2026)
- *Also faced in:* [Nephrology](nephrology.md)
- <sub>`critic-207`, checked by an AI acting as a specialist</sub>

**Replace low phosphate by vein, or by tube, when it may be weakening breathing?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* by vein / by feeding tube / add phosphate to dialysis fluid / replace and slow the feeding increase
- *It depends on:* phosphate level, failed breathing trials, feeding start date, kidney function, calcium, dialysis running
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASPEN: refeeding syndrome
- *Documents:* [ASPEN Consensus Recommendations for Refeeding Syndrome](https://doi.org/10.1002/ncp.10474) (2020)
- <sub>`critic-208`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Severe alcohol withdrawal</b> (3)</summary>

**Is confusion lasting past the fifth day still alcohol withdrawal, or something else?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* taper sedatives and treat as ICU delirium / head CT, EEG or spinal tap / high-dose thiamine / treat infection or liver confusion
- *It depends on:* last drink, sedative dose total, fever, focal signs, liver function, eye movements, sodium
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASAM: alcohol withdrawal management
- <sub>`critic-209`, checked by an AI acting as a specialist</sub>

**Intubate for alcohol withdrawal, or keep sedating with the patient's own airway?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* add another sedative without intubation / intubate and deepen sedation / pause sedatives and support breathing
- *It depends on:* sedative dose so far, breathing and carbon dioxide, secretions, agitation, pneumonia or injury, liver disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASAM: alcohol withdrawal management; ATS: severe alcohol withdrawal research needs
- *Documents:* [Research Needs for Inpatient Management of Severe Alcohol Withdrawal Syndrome: An Official…](https://doi.org/10.1164/rccm.202108-1845st) (2021)
- <sub>`critic-210`, checked by an AI acting as a specialist</sub>

**Use phenobarbital or escalating benzodiazepines for severe alcohol withdrawal in ICU?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* benzodiazepine by symptoms / phenobarbital / add dexmedetomidine / intubate with propofol
- *It depends on:* withdrawal score, benzodiazepine dose so far, airway, liver disease, prior withdrawal seizures or delirium
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASAM: alcohol withdrawal management
- *Documents:* [Research Needs for Inpatient Management of Severe Alcohol Withdrawal Syndrome: An Official…](https://doi.org/10.1164/rccm.202108-1845st) (2021); [The ASAM Clinical Practice Guideline on Alcohol Withdrawal Management](https://doi.org/10.1097/adm.0000000000000668) (2020)
- <sub>`critic-063`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Severe asthma</b> (4)</summary>

**Which rescue when a ventilated patient with asthma does not improve on standard drugs?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Ketamine infusion / Inhaled anesthetic gas / Paralytic infusion / Refer for external lung support
- *It depends on:* blood pH, trapped air, blood pressure, potassium and lactate, gas delivery equipment, distance to an ECMO center
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ELSO: adult respiratory failure
- <sub>`critic-211`, checked by an AI acting as a specialist</sub>

**Which step next for a child with severe asthma not improving on continuous inhaled treatment?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* IV magnesium / IV beta-agonist infusion / Mask pressure support / Intubate
- *It depends on:* work of breathing, oxygen need, carbon dioxide, alertness, treatments given, prior ICU intubation
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AARC: pediatric critical asthma; CPS: acute asthma exacerbation
- *Documents:* [AARC and PALISI Clinical Practice Guideline: Pediatric Critical Asthma](https://doi.org/10.1089/respcare.12897) (2025)
- <sub>`critic-064`, checked by an AI acting as a specialist</sub>

**Accept high carbon dioxide in ventilated asthma, or push ventilation higher?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Slow rate with long breath out and accept / Deepen sedation or paralyze to slow breathing / Raise ventilation cautiously / Refer for external lung support
- *It depends on:* plateau pressure, trapped air at end of breath, blood pH, blood pressure, brain injury, pregnancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NHLBI: asthma guidelines; ELSO: adult respiratory failure
- <sub>`critic-212`, checked by an AI acting as a specialist</sub>

**What to do first when blood pressure falls in a ventilated asthma patient?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Disconnect and let trapped air out / Decompress a collapsed lung / Give fluid and vasopressor / Lower breathing rate
- *It depends on:* trapped air on waveform, breath sounds and lung sliding, plateau pressure, recent sedative dose, fluid status, rhythm
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: cardiac arrest in special circumstances
- *Documents:* [Part 10: Adult and Pediatric Special Circumstances of Resuscitation: 2025 American Heart…](https://doi.org/10.1161/cir.0000000000001380) (2025)
- <sub>`critic-213`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Severe brain injury</b> (8)</summary>

**Place a brain pressure monitor in a comatose patient with severe head injury?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* pressure monitor / ventricular drain / serial exams and CT only
- *It depends on:* coma score, CT findings, pupils, clotting, planned surgery, sedation needs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* BTF: severe traumatic brain injury; ACS: traumatic brain injury best practices
- *Documents:* [Best Practices Guidelines: The Management of Traumatic Brain Injury](https://ww2.facs.org/media/vgfgjpfk/best-practices-guidelines-traumatic-brain-injury.pdf) (2024)
- <sub>`critic-065`, checked by an AI acting as a specialist</sub>

**Add deeper therapy or operate when brain pressure stays uncontrolled in a child with head injury?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* more hyperosmolar therapy / barbiturate coma / decompressive surgery / drain spinal fluid
- *It depends on:* brain pressure trend, pupils, CT, sodium and osmolality, blood pressure, hours since injury
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* BTF: pediatric severe traumatic brain injury
- *Documents:* [Guidelines for the Management of Pediatric Severe Traumatic Brain Injury, Third Edition:…](https://doi.org/10.1097/pcc.0000000000001735) (2019)
- *Also faced in:* [Neurosurgery and spine](neurosurgery-and-spine.md)
- <sub>`critic-066`, checked by an AI acting as a specialist</sub>

**Raise the breathing rate briefly for signs of brain herniation?**

- *When:* Choose treatment · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Brief hyperventilation as a bridge / Osmotic drug and surgery without it / Mild longer lowering with brain oxygen monitoring
- *It depends on:* pupil change, brain pressure, carbon dioxide level, minutes to surgery or osmotic drug, brain oxygen, hours since injury
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* BTF: severe traumatic brain injury; NCS: cerebral edema
- *Documents:* [A management algorithm for patients with intracranial pressure monitoring: the Seattle…](https://doi.org/10.1007/s00134-019-05805-9) (2019); [Guidelines for the Acute Treatment of Cerebral Edema in Neurocritical Care Patients](https://doi.org/10.1007/s12028-020-00959-7) (2020)
- <sub>`critic-214`, checked by an AI acting as a specialist</sub>

**Transfuse at a higher hemoglobin level after acute brain injury?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Transfuse at the usual lower level / Transfuse at a higher level / Decide by brain oxygen or symptoms
- *It depends on:* hemoglobin, brain oxygen reading, heart disease, active bleeding, lung injury or fluid overload, blood refusal
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACS: traumatic brain injury best practices
- <sub>`critic-215`, checked by an AI acting as a specialist</sub>

**Use a cooling device to keep temperature normal after severe brain injury?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Fever drugs with treatment of the cause / Device with shivering control / Treat fever only when brain pressure rises
- *It depends on:* temperature trend, brain pressure, infection workup, shivering, days since injury, liver function
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCS: temperature control
- <sub>`critic-216`, checked by an AI acting as a specialist</sub>

**Which last-line step for brain pressure in an adult when skull surgery is not chosen?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Barbiturate infusion / Mild cooling / Recheck CT for a surgical lesion / Limit treatment after family meeting
- *It depends on:* response to a test dose, blood pressure and heart function, drainable clot, brain function on EEG, infection, days since injury
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* BTF: severe traumatic brain injury
- *Documents:* [A management algorithm for patients with intracranial pressure monitoring: the Seattle…](https://doi.org/10.1007/s00134-019-05805-9) (2019)
- <sub>`critic-217`, checked by an AI acting as a specialist</sub>

**Hold sodium at a raised target, or give salt only when brain pressure rises?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Symptom-based boluses / Sodium target with frequent checks / Keep sodium normal and avoid falls
- *It depends on:* cause of injury, pressure trend, current sodium and chloride, kidney function, heart failure, swelling on CT
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCS: cerebral edema
- *Documents:* [A management algorithm for patients with intracranial pressure monitoring: the Seattle…](https://doi.org/10.1007/s00134-019-05805-9) (2019); [Guidelines for the Acute Treatment of Cerebral Edema in Neurocritical Care Patients](https://doi.org/10.1007/s12028-020-00959-7) (2020)
- <sub>`critic-218`, checked by an AI acting as a specialist</sub>

**Pause sedation for a neurological exam while brain pressure is monitored?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Pause now with a stop rule / Wait for longer stable pressure / Repeat CT and pupil checks instead
- *It depends on:* brain pressure level and hours stable, treatment tier used, CT findings, pupils, seizures, oxygen and ventilator needs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* BTF: severe traumatic brain injury
- *Documents:* [A management algorithm for patients with intracranial pressure monitoring: the Seattle…](https://doi.org/10.1007/s00134-019-05805-9) (2019)
- <sub>`critic-219`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Severe COPD flare in ICU</b> (4)</summary>

**Extubate to mask ventilation in COPD after a failed breathing trial?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Extubate directly to mask ventilation / Continue invasive weaning / Tracheostomy
- *It depends on:* cause of flare settling, carbon dioxide during trial, cough and secretions, alertness, mask tolerance, prior failed extubation
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATS: noninvasive ventilation for acute respiratory failure
- <sub>`critic-221`, checked by an AI acting as a specialist</sub>

**Offer intubation, or mask support as the limit, in very severe COPD?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Full support including intubation / Intubation for a time-limited trial / Mask support as the limit / Comfort care
- *It depends on:* patient's stated wishes, function before the flare, prior ventilation and recovery, reversible trigger, frailty, home oxygen or ventilator use
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ATS: noninvasive ventilation for acute respiratory failure
- <sub>`critic-222`, checked by an AI acting as a specialist</sub>

**Which ventilator change first when a COPD patient is trapping air?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Lower rate or breath size / Shorten breath in / Add outside pressure to ease triggering / Treat wheeze and secretions
- *It depends on:* end-breath trapped pressure, plateau pressure, blood pH and usual carbon dioxide, missed breaths, blood pressure, wheeze
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`critic-223`, checked by an AI acting as a specialist</sub>

**Intubate when mask ventilation has not lowered carbon dioxide in a COPD flare?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Intubate / Adjust mask and pressures then recheck soon / High-flow oxygen if the mask is not tolerated / Comfort-focused care when that is the wish
- *It depends on:* blood pH after one to two hours, breathing rate, alertness, heart rate, mask leak and secretions, treatment limits
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ATS: noninvasive ventilation for acute respiratory failure
- <sub>`critic-220`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Severe pancreatitis in ICU</b> (2)</summary>

**Start antibiotics when dying pancreas tissue and new organ failure appear but infection is unproven?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* culture, scan and start now / culture and scan, hold antibiotics / treat another infection source
- *It depends on:* day of illness, gas on CT, blood cultures, procalcitonin, other infection sites, shock
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACG: acute pancreatitis; AGA: pancreatic necrosis
- *Documents:* [American College of Gastroenterology Guidelines: Management of Acute Pancreatitis](https://doi.org/10.14309/ajg.0000000000002645) (2024); [American Gastroenterological Association Clinical Practice Update: Management of Pancreatic…](https://doi.org/10.1053/j.gastro.2019.07.064) (2020)
- <sub>`critic-224`, checked by an AI acting as a specialist</sub>

**Keep giving fluid or start removing it after the first day of severe pancreatitis?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* small boluses only if responsive / stop fluid / diuretic / dialysis to remove fluid
- *It depends on:* fluid balance, oxygen need, bladder pressure, leg-raise response, urine output, vasopressor dose
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACG: acute pancreatitis; International Association of Pancreatology/American Pancreatic Association: acute pancreatitis
- *Documents:* [American College of Gastroenterology Guidelines: Management of Acute Pancreatitis](https://doi.org/10.14309/ajg.0000000000002645) (2024)
- <sub>`critic-225`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Severe pneumonia</b> (4)</summary>

**Move a child with severe pneumonia to ICU or a children's hospital?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Pediatric ICU now / Ward with high-flow oxygen and early review / Transfer to a children's center
- *It depends on:* breathing effort, oxygen need, alertness, blood pressure, large effusion, age and other illness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: community-acquired pneumonia in infants and children; CPS: pediatric pneumonia
- <sub>`critic-226`, checked by an AI acting as a specialist</sub>

**Wash out the lung by bronchoscopy when ICU pneumonia has no germ found?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Bronchoscopy with lung wash / Deep sample through the breathing tube / CT chest first / Continue treatment and review
- *It depends on:* immune suppression, oxygen need, already intubated, days without improvement, platelets, tests already negative
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATS: community-acquired pneumonia
- <sub>`critic-227`, checked by an AI acting as a specialist</sub>

**Add a macrolide or a fluoroquinolone to the first antibiotic in severe pneumonia?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Beta-lactam plus macrolide / Beta-lactam plus fluoroquinolone / Infectious disease advice on a substitute when both are unsafe
- *It depends on:* QT interval, Legionella exposure, drug allergy, myasthenia, recent antibiotics, aortic aneurysm, shock or ventilator need
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATS: community-acquired pneumonia
- <sub>`critic-228`, checked by an AI acting as a specialist</sub>

**Give corticosteroids for severe community-acquired pneumonia needing ICU?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* hydrocortisone course / no steroid / test for influenza first
- *It depends on:* oxygen or ventilator need, shock, influenza or fungal cause, glucose, immune status, hours since arrival
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SCCM: corticosteroids in sepsis, ARDS and pneumonia; ATS: community-acquired pneumonia
- *Documents:* [2024 Focused Update: Guidelines on Use of Corticosteroids in Sepsis, Acute Respiratory…](https://doi.org/10.1097/ccm.0000000000006172) (2024); [Diagnosis and Management of Community-acquired Pneumonia: An Official American Thoracic…](https://doi.org/10.1164/rccm.202507-1692st) (2026)
- *Also faced in:* [Pulmonology and sleep](pulmonology-and-sleep.md)
- <sub>`critic-067`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Status epilepticus</b> (7)</summary>

**Does the bedside EEG show ongoing silent seizures needing treatment escalation?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* escalate antiseizure drugs / continue monitoring / expert EEG review
- *It depends on:* EEG seizure burden, consciousness, sedatives, cause, drug levels
- *AI:* ▲ informs. Today: authorized product, such as Ceribell ClarityPro
- *Guidance to check:* NCS: status epilepticus; ACNS: critical care EEG
- *Documents:* [510(k) K223504: Ceribell Status Epilepticus Monitor](https://www.accessdata.fda.gov/cdrh_docs/pdf22/K223504.pdf) (2023)
- <sub>`critic-044`, checked by an AI acting as a specialist</sub>

**Stop brain wave (EEG) monitoring after the first hour, or keep it on because seizures are likely?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* stop after a low-risk first hour / continue for a day or more / stop and repeat a short recording if anything changes
- *It depends on:* seizure before monitoring, periodic or sharp discharges, alertness, acute brain injury, sedatives being lowered, monitors available
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACNS: critical care EEG
- *Documents:* [Assessment of the Validity of the 2HELPS2B Score for Inpatient Seizure Risk Prediction](https://doi.org/10.1001/jamaneurol.2019.4656) (2020)
- <sub>`critic-250`, draft</sub>

**Start an anesthetic infusion for seizures continuing after two drugs, or try a third drug first?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* anesthetic infusion with intubation / another antiseizure drug / EEG then decide
- *It depends on:* seizure duration, convulsive or silent, airway, blood pressure, cause, prior drugs given
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCS: status epilepticus; AES: convulsive status epilepticus
- *Documents:* [Evidence-Based Guideline: Treatment of Convulsive Status Epilepticus in Children and Adults:…](https://doi.org/10.5698/1535-7597-16.1.48) (2016); [From Guideline to Lifeline: Turning Status Epilepticus Management Evidence Into Improved…](https://doi.org/10.1177/15357597251389974) (2026)
- *Also faced in:* [Emergency medicine](emergency-medicine.md)
- <sub>`critic-068`, checked by an AI acting as a specialist</sub>

**Which addition when seizures return each time the anesthetic is lowered?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Ketogenic diet by tube / Add ketamine / Immune treatment when no cause is found / Restart the infusion and change drugs
- *It depends on:* cause known or not, propofol use, fatty acid disorder or pancreatitis, feeding tolerance, blood pressure, antibody results
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCS: status epilepticus
- *Documents:* [International consensus recommendations for management of New Onset Refractory Status…](https://doi.org/10.1111/epi.17397) (2022)
- <sub>`critic-229`, checked by an AI acting as a specialist</sub>

**Which infusion first for seizures that need a drug coma?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Midazolam / Propofol / Ketamine / Pentobarbital
- *It depends on:* blood pressure, heart function, child or adult, liver disease, mitochondrial disease, expected length
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCS: status epilepticus
- <sub>`critic-230`, checked by an AI acting as a specialist</sub>

**Continue or limit treatment after weeks of seizures that resist anesthetics?**

- *When:* Monitor · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Continue full treatment with a review date / Transfer to an epilepsy center / Set limits or move to comfort care
- *It depends on:* underlying cause, MRI damage, age and prior function, complications, treatments still untried, patient's known values
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* NCS: neuroprognostication in status epilepticus
- *Documents:* [Guidelines for Neuroprognostication in Critically Ill Adults with Status Epilepticus](https://doi.org/10.1007/s12028-025-02425-8) (2026)
- <sub>`critic-232`, checked by an AI acting as a specialist</sub>

**Start lowering the anesthetic infusion after a seizure-free day, or hold it longer?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Taper now under continuous EEG / Hold for longer then taper / Add or raise other seizure drugs before tapering
- *It depends on:* hours seizure-free on EEG, cause treated, other seizure drugs at target level, complications of coma, seizures on earlier wean, drug and dose
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCS: status epilepticus; ACNS: critical care EEG
- <sub>`critic-231`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Stress ulcer prevention</b> (1)</summary>

**Give or continue acid suppression to prevent stress bleeding in this ICU patient?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* low-dose acid suppression / tube feeding alone / stop now that risk has passed
- *It depends on:* clotting problem, shock, chronic liver disease, tube feeding, ventilation, C. difficile or pneumonia risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SCCM/ASHP: stress ulcer prophylaxis
- *Documents:* [SCCM and ASHP Guideline for the Prevention of Stress-Related Gastrointestinal Bleeding in…](https://www.sccm.org/clinical-resources/guidelines/guidelines/sccm-ashp-guideline-prevention-of-ugib) (2024)
- <sub>`critic-045`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Undifferentiated shock</b> (8)</summary>

**Do a bedside heart ultrasound before giving more fluid in shock of unclear cause?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* ultrasound now / treat empirically first / formal echocardiogram
- *It depends on:* blood pressure, neck veins, lung sounds, heart history, response to first fluid, operator skill
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SCCM: critical care ultrasonography; ASE: focused cardiac ultrasound
- *Documents:* [Society of Critical Care Medicine Guidelines on Adult Critical Care Ultrasonography: Focused…](https://doi.org/10.1097/ccm.0000000000006530) (2025)
- <sub>`critic-046`, checked by an AI acting as a specialist</sub>

**Scan the belly with contrast for rising lactate on vasopressors despite kidney injury?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* CT angiography now / surgical exploration without a scan / treat other causes and re-examine soon
- *It depends on:* belly signs, feeding intolerance, vasopressor dose, atrial fibrillation or aortic disease, kidney function, stability for transport
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: imaging of mesenteric ischemia
- <sub>`critic-233`, checked by an AI acting as a specialist</sub>

**Act on a high pulse pressure variation by giving fluid, or test another way first?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* give a fluid bolus / leg-raise test with flow measurement / echo first / give no fluid
- *It depends on:* breath size, spontaneous breaths, heart rhythm, belly pressure, right heart function, lung stiffness
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* SCCM: Surviving Sepsis Campaign adult guidelines; SCCM: critical care ultrasonography
- *Documents:* [Mar 2026 SCCM/ESICM sepsis guideline spotlight](https://www.guidelinecentral.com/insights/mar-2026-sccmesicm-sepsis-guideline-spotlight/) (2026)
- <sub>`critic-234`, checked by an AI acting as a specialist</sub>

**Does bedside echo show a low ejection fraction that changes how this shock is treated?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* treat as cardiogenic / treat as mixed shock / look for another cause
- *It depends on:* ejection fraction, prior echo, lactate, skin temperature, ECG, vasopressor dose
- *AI:* ● recommends. Today: authorized product, such as Caption Interpretation Automated Ejection Fraction
- *Guidance to check:* SCAI: shock classification; ASE: focused cardiac ultrasound
- *Documents:* [Society of Critical Care Medicine Guidelines on Adult Critical Care Ultrasonography: Focused…](https://doi.org/10.1097/ccm.0000000000006530) (2025)
- <sub>`critic-047`, checked by an AI acting as a specialist</sub>

**Decompress the chest at once when shock follows a central line or ventilator change?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* decompress now / bedside ultrasound first / chest X-ray first / disconnect ventilator and let the chest empty
- *It depends on:* time since procedure, side, breath sounds, airway pressure, lung sliding on ultrasound, fluid around the heart
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACS: Advanced Trauma Life Support; SCCM: critical care ultrasonography
- <sub>`critic-235`, checked by an AI acting as a specialist</sub>

**What to add when anaphylactic shock persists on an epinephrine infusion?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* more fluid / glucagon for beta blocker use / norepinephrine or vasopressin / call the ECMO team
- *It depends on:* beta blocker use, fluid given, heart function on echo, airway swelling, trigger still running, rhythm
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: special circumstances of resuscitation
- *Documents:* [Part 10: Adult and Pediatric Special Circumstances of Resuscitation: 2025 American Heart…](https://doi.org/10.1161/cir.0000000000001380) (2025); [Anaphylaxis: A 2023 practice parameter update](https://doi.org/10.1016/j.anai.2023.09.015) (2024)
- *Also faced in:* [Anesthesia and pain](anesthesia-and-pain.md)
- <sub>`critic-236`, checked by an AI acting as a specialist</sub>

**Place an arterial line, or manage a low-dose vasopressor with a cuff?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* arterial line now / frequent cuff readings with set triggers for a line
- *It depends on:* vasopressor dose and trend, blood gas needs, rhythm, arm size, bleeding risk, hand circulation
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SCCM: Surviving Sepsis Campaign adult guidelines
- *Documents:* [Surviving Sepsis Campaign: International Guidelines for Management of Sepsis and Septic Shock…](https://doi.org/10.1097/ccm.0000000000007075) (2026)
- <sub>`critic-237`, checked by an AI acting as a specialist</sub>

**Act on a predicted low blood pressure alert before pressure actually falls?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* fluid bolus / start vasopressor / inotrope / watch and recheck
- *It depends on:* alert score, stroke volume, vascular tone, recent sedation change, bleeding risk
- *AI:* ● recommends. Today: authorized product, such as Acumen Hypotension Prediction Index
- *Guidance to check:* Local policy
- <sub>`critic-048`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Urinary catheter in ICU</b> (1)</summary>

**Take the urinary catheter out while the ICU patient is still on diuretics?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Remove and use an outside collection device / Remove and weigh pads or use a bottle / Keep with a reason and review tomorrow
- *It depends on:* hourly urine truly changes care, pressure drugs, skin wounds, able to use a bottle or outside device, earlier retention
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: catheter-associated urinary infection prevention
- <sub>`critic-282`, draft</sub>

</details>

<details>
<summary><b>Ventilator trouble</b> (1)</summary>

**Which step first when the ventilator alarms and oxygen is falling?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Disconnect and give breaths by bag / Pass a suction catheter and check the tube / Treat a collapsed lung / Change the ventilator
- *It depends on:* chest rising or not, high or low pressure alarm, carbon dioxide trace, tube depth, breath sounds on both sides, power or gas supply
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AARC: ventilator safety; SCCM: airway emergencies
- <sub>`critic-279`, draft</sub>

</details>

<details>
<summary><b>Ventilator weaning</b> (14)</summary>

**Order a scope or X-ray swallow test before eating after long intubation?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Bedside swallow screen then diet / Scope or X-ray swallow study / Tube feed and rescreen next day
- *It depends on:* days intubated, voice change, cough on water, alertness, prior stroke or neck disease, tracheostomy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASHA: swallowing after extubation
- *Also faced in:* [Rehabilitation medicine](rehabilitation-medicine.md)
- <sub>`critic-239`, checked by an AI acting as a specialist</sub>

**Which cause to look for first when breathing trials keep failing?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Heart echo during a trial, then diuretic or heart treatment / Ultrasound of the diaphragm and nerve tests / Bronchoscopy or airway treatment / Correct sedation and salts first
- *It depends on:* blood pressure rise and fluid balance, wheeze or secretions, diaphragm movement, limb weakness, phosphate and bicarbonate, anxiety or delirium
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`critic-240`, checked by an AI acting as a specialist</sub>

**Is reintubation likely enough to start mask support straight after removing the breathing tube?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* preventive mask support / preventive high-flow oxygen / mask support alternating with high-flow oxygen / standard oxygen with close watch
- *It depends on:* age, heart or lung disease, carbon dioxide during the breathing trial, cough and secretions, failed trials, body mass, days ventilated
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATS: noninvasive respiratory support; ATS: liberation from mechanical ventilation
- *Documents:* [Noninvasive respiratory support for adult patients with acute respiratory failure: an official…](https://doi.org/10.1093/ajrccm/aamag302) (2026); [Liberation From Mechanical Ventilation in Critically Ill Adults: An Official American College…](https://doi.org/10.1016/j.chest.2016.10.036) (2017)
- <sub>`critic-248`, draft</sub>

**Do a tracheostomy early after severe brain injury, or try extubation?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Trial of extubation despite low alertness / Early tracheostomy / Wait and reassess / Comfort-focused extubation
- *It depends on:* cough and gag, secretions, level of response, brainstem injury, expected recovery, prior or family-stated wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* BTF: severe traumatic brain injury
- <sub>`critic-241`, checked by an AI acting as a specialist</sub>

**Do a tracheostomy, or wait longer for extubation?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* tracheostomy / keep waiting / extubate with no reintubation
- *It depends on:* days ventilated, failed trials, neurological outlook, bleeding risk, patient's goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATS: liberation from mechanical ventilation; AAO-HNS: tracheostomy care
- <sub>`critic-049`, checked by an AI acting as a specialist</sub>

**Reintubate, or try mask support, when breathing worsens soon after extubation?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Reintubate without delay / Short mask support trial in COPD or heart failure / High-flow oxygen with a fixed review time
- *It depends on:* hours since extubation, breathing effort, cause such as COPD or heart failure, alertness, secretions, stridor
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATS: noninvasive ventilation for acute respiratory failure
- <sub>`critic-242`, checked by an AI acting as a specialist</sub>

**Replace the tube after a patient pulls it out, or watch without it?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Oxygen or high-flow with close watch / Mask pressure support / Reintubate now
- *It depends on:* breathing effort, oxygen need before removal, alertness and cough, sedation level, stage of weaning, difficult airway
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`critic-238`, checked by an AI acting as a specialist</sub>

**Test for a cuff leak and give a steroid before removing the breathing tube?**

- *When:* Choose treatment · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Remove tube without testing when risk is low / Leak test then steroid if it fails / Steroid without testing when risk is high
- *It depends on:* days intubated, tube size, traumatic or repeat intubation, female sex, leak volume, child or adult
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATS: liberation from mechanical ventilation; PALISI: pediatric ventilator liberation
- *Documents:* [An Official American Thoracic Society/American College of Chest Physicians Clinical Practice…](https://doi.org/10.1164/rccm.201610-2075st) (2017); [Executive Summary: International Clinical Practice Guidelines for Pediatric Ventilator…](https://doi.org/10.1164/rccm.202204-0795so) (2023)
- <sub>`critic-243`, checked by an AI acting as a specialist</sub>

**Drain a simple fluid collection around the lung to help a ventilated patient wean?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* remove fluid with a diuretic first / drain under ultrasound / leave and rescan
- *It depends on:* size on ultrasound, oxygenation ratio, failed breathing trials, fluid balance, fever, platelets and clotting
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`critic-268`, draft</sub>

**Which kind and length of breathing trial before extubation?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Short trial with pressure support / T-piece or CPAP without extra support / Longer trial when risk is high
- *It depends on:* past failed trials, heart failure or lung disease, muscle weakness, days ventilated, child or adult, risk of extubation failure
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATS: liberation from mechanical ventilation; AARC: spontaneous breathing trials
- *Documents:* [Liberation From Mechanical Ventilation in Critically Ill Adults: An Official American College…](https://doi.org/10.1016/j.chest.2016.10.036) (2017); [AARC Clinical Practice Guideline: Spontaneous Breathing Trials for Liberation From Adult…](https://doi.org/10.4187/respcare.11735) (2024); [Executive Summary: International Clinical Practice Guidelines for Pediatric Ventilator…](https://doi.org/10.1164/rccm.202204-0795so) (2023)
- <sub>`critic-244`, checked by an AI acting as a specialist</sub>

**Do this tracheostomy at the ICU bedside or in the operating room?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Bedside needle technique / Bedside open surgery / Operating room / Delay until safer
- *It depends on:* neck anatomy and past surgery, clotting, oxygen and pressure settings, risk of moving, scope and skilled team at hand
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO-HNS: tracheostomy care; SCCM: bedside ICU procedures
- <sub>`critic-302`, draft</sub>

**Extubate after a passed breathing trial when cough or alertness is weak?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* extubate / extubate to preventive mask or high-flow support / delay
- *It depends on:* cough strength, secretions, mental state, days ventilated, cuff leak, heart failure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATS: liberation from mechanical ventilation
- *Documents:* [Liberation From Mechanical Ventilation in Critically Ill Adults: An Official American College…](https://doi.org/10.1016/j.chest.2016.10.036) (2017)
- <sub>`critic-051`, checked by an AI acting as a specialist</sub>

**Start a spontaneous breathing trial this morning?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* trial today / reduce sedation first / wait and rescreen tomorrow
- *It depends on:* oxygen need, end-expiratory pressure, vasopressor dose, alertness, cause resolving
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATS: liberation from mechanical ventilation
- *Documents:* [AARC Clinical Practice Guideline: Spontaneous Breathing Trials for Liberation From Adult…](https://doi.org/10.4187/respcare.11735) (2024)
- <sub>`critic-050`, checked by an AI acting as a specialist</sub>

**Take the breathing tube out tonight, or wait for the morning team?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Extubate now with the team ready / Rest overnight and extubate early / Wait for anesthesia to be present
- *It depends on:* breathing trial passed, expected difficult airway, airway staff in house overnight, cough and alertness, bed pressure, recent extubation failure
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AARC: liberation from mechanical ventilation; ATS/CHEST: ventilator liberation
- <sub>`critic-285`, draft</sub>

</details>

## Documents behind this page

159 of 305 decisions name a document. When one of these changes, the decisions that use it need another look.

<details>
<summary>See all 89 documents</summary>

| Document | From | Decisions | How far AI read it |
| :--- | :--- | ---: | :--- |
| [Mar 2026 SCCM/ESICM sepsis guideline spotlight](https://www.guidelinecentral.com/insights/mar-2026-sccmesicm-sepsis-guideline-spotlight/) (2026) | Guideline Central (summary of SCCM/ESICM) | 9 | AI opened the full text |
| [Executive Summary: Surviving Sepsis Campaign International Guidelines for the Management of Sepsis and Septic Shock in Children 2026](https://discovery.ucl.ac.uk/id/eprint/10224105/1/Peters_SSC%20Children%27s%20Manuscript%20EXEC%20SUM_R1%20CLEAN_28Jan2026.pdf) (2026) | SCCM/ESICM | 8 | AI opened the full text |
| [Surviving Sepsis Campaign: International Guidelines for Management of Sepsis and Septic Shock 2026](https://doi.org/10.1097/ccm.0000000000007075) (2026) | SCCM/ESICM | 7 | AI saw it only in search results |
| [An Update on Management of Adult Patients with Acute Respiratory Distress Syndrome: An Official American Thoracic Society Clinical Practice Guideline](https://doi.org/10.1164/rccm.202311-2011st) (2024) | ATS | 6 | AI opened the full text |
| [Part 11: Post-Cardiac Arrest Care: 2025 American Heart Association Guidelines for Cardiopulmonary Resuscitation and Emergency Cardiovascular Care](https://doi.org/10.1161/cir.0000000000001375) (2025) | AHA | 6 | AI read the summary |
| [Executive Summary of the Second International Guidelines for the Diagnosis and Management of Pediatric Acute Respiratory Distress Syndrome (PALICC-2)](https://doi.org/10.1097/pcc.0000000000003147) (2023) | PALICC-2 | 5 | AI opened the full text |
| [Guidelines on Glycemic Control for Critically Ill Children and Adults](https://www.sccm.org/clinical-resources/guidelines/guidelines/guidelines-on-glycemic-control-for-critically-ill) (2024) | SCCM | 5 | AI saw it only in search results |
| [Management of Adults With Hospital-acquired and Ventilator-associated Pneumonia: 2016 Clinical Practice Guidelines by the Infectious Diseases Society of America and the American Thoracic Society](https://doi.org/10.1093/cid/ciw353) (2016) | IDSA/ATS | 5 | AI read the summary |
| [Part 9: Adult Advanced Life Support: 2025 American Heart Association Guidelines for Cardiopulmonary Resuscitation and Emergency Cardiovascular Care](https://doi.org/10.1161/cir.0000000000001376) (2025) | AHA | 5 | AI read the summary |
| [A Focused Update to the Clinical Practice Guidelines for the Prevention and Management of Pain, Anxiety, Agitation/Sedation, Delirium, Immobility, and Sleep Disruption in Adult Patients in the ICU](https://doi.org/10.1097/ccm.0000000000006574) (2025) | SCCM | 4 | AI read the summary |
| [A management algorithm for patients with intracranial pressure monitoring: the Seattle International Severe Traumatic Brain Injury Consensus Conference (SIBICC)](https://doi.org/10.1007/s00134-019-05805-9) (2019) | SIBICC | 4 | AI opened the full text |
| [Guidelines for the Management of Adult Acute and Acute-on-Chronic Liver Failure in the ICU (Part II)](https://sccm.org/Clinical-Resources/Guidelines/Guidelines/Guidelines-for-the-Management-of-Liver-Failure-2) (2023) | SCCM | 4 | AI saw it only in search results |
| [Liberation From Mechanical Ventilation in Critically Ill Adults: An Official American College of Chest Physicians/American Thoracic Society Clinical Practice Guideline: Inspiratory Pressure Augmentation During Spontaneous Breathing Trials, Protocols Minimizing Sedation, and Noninvasive Ventilation Immediately After Extubation](https://doi.org/10.1016/j.chest.2016.10.036) (2017) | CHEST/ATS | 4 | AI read the summary |
| [Part 10: Adult and Pediatric Special Circumstances of Resuscitation: 2025 American Heart Association Guidelines for Cardiopulmonary Resuscitation and Emergency Cardiovascular Care](https://doi.org/10.1161/cir.0000000000001380) (2025) | AHA | 4 | AI read the summary |
| [2022 Society of Critical Care Medicine Clinical Practice Guidelines on Prevention and Management of Pain, Agitation, Neuromuscular Blockade, and Delirium in Critically Ill Pediatric Patients With Consideration of the ICU Environment and Early Mobility](https://doi.org/10.1097/pcc.0000000000002873) (2022) | SCCM | 3 | AI read the summary |
| [Atrial Fibrillation Occurring During Acute Hospitalization: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/cir.0000000000001133) (2023) | AHA | 3 | AI read the summary |
| [Clinical Practice Guidelines on Adult End-of-Life Care in the ICU](https://sccm.org/clinical-resources/guidelines/guidelines/clinical-practice-guidelines-on-adult-end-of-life-care-in-the-icu) (2025) | SCCM | 3 | AI read the summary |
| [Intra-abdominal Hypertension and the Abdominal Compartment Syndrome: Updated Consensus Definitions and Clinical Practice Guidelines](https://www.wsacs.org/wp-content/uploads/2021/04/2013-Guidelines-slide-set.pdf) (2013) | WSACS | 3 | AI saw it only in search results |
| [KDIGO 2026 Clinical Practice Guideline for Acute Kidney Injury (AKI) and Acute Kidney Disease (AKD): Public Review Draft](https://kdigo.org/wp-content/uploads/2026/03/KDIGO-2026-AKI-AKD-Guideline-Public-Review-Draft-March-2026.pdf) (2026) | KDIGO | 3 | AI opened the full text |
| [Noninvasive respiratory support for adult patients with acute respiratory failure: an official American Thoracic Society Clinical Practice Guideline](https://doi.org/10.1093/ajrccm/aamag302) (2026) | ATS | 3 | AI read the summary |
| [Society of Critical Care Medicine Guidelines for the Administration of Neuromuscular Blockade in Adults With Acute Respiratory Distress Syndrome](https://doi.org/10.1097/ccm.0000000000007002) (2026) | SCCM | 3 | AI read the summary |
| [2024 Focused Update: Guidelines on Use of Corticosteroids in Sepsis, Acute Respiratory Distress Syndrome, and Community-Acquired Pneumonia](https://doi.org/10.1097/ccm.0000000000006172) (2024) | SCCM | 2 | AI read the summary |
| [2026 AHA/ACC/ACCP/ACEP/CHEST/SCAI/SHM/SIR/SVM/SVN Guideline for the Evaluation and Management of Acute Pulmonary Embolism in Adults: A Report of the American College of Cardiology/American Heart Association Joint Committee on Clinical Practice Guidelines](https://doi.org/10.1161/cir.0000000000001415) (2026) | AHA/ACC and partners | 2 | AI read the summary |
| [AARC Clinical Practice Guideline: Spontaneous Breathing Trials for Liberation From Adult Mechanical Ventilation](https://doi.org/10.4187/respcare.11735) (2024) | AARC | 2 | AI read the summary |
| [American College of Gastroenterology Guidelines: Management of Acute Pancreatitis](https://doi.org/10.14309/ajg.0000000000002645) (2024) | ACG | 2 | AI opened the full text |
| [Consensus-Based Guidelines for the Recognition, Diagnosis, and Management of Hemophagocytic Lymphohistiocytosis in Critically Ill Children and Adults](https://doi.org/10.1097/ccm.0000000000005361) (2022) | Histiocyte Society, endorsed by SCCM | 2 | AI read the summary |
| [Critical Care in Pregnancy](https://www.guidelinecentral.com/guideline/41860/) (2019) | ACOG | 2 | AI saw it only in search results |
| [ELSO 2025 Narrative Guideline on Pregnant and Peripartum Extracorporeal Membrane Oxygenation](https://www.ovid.com/jnls/asaiojournal/fulltext/10.1097/mat.0000000000002556~elso-2025-narrative-guideline-on-pregnant-and-peripartum) (2025) | ELSO | 2 | AI saw it only in search results |
| [Ethical Challenges of Extracorporeal Membrane Oxygenation: Enhanced Recovery After Surgery Cardiac Society Consensus on Key Issues and Practical Recommendations](https://doi.org/10.1097/mat.0000000000002707) (2026) | ERAS Cardiac Society | 2 | AI read the summary |
| [Executive Summary: International Clinical Practice Guidelines for Pediatric Ventilator Liberation, A Pediatric Acute Lung Injury and Sepsis Investigators (PALISI) Network Document](https://doi.org/10.1164/rccm.202204-0795so) (2023) | PALISI | 2 | AI opened the full text |
| [Guidelines for the Acute Treatment of Cerebral Edema in Neurocritical Care Patients](https://doi.org/10.1007/s12028-020-00959-7) (2020) | NCS | 2 | AI opened the full text |
| [Guidelines for the Management of Adult Acute and Acute-on-Chronic Liver Failure in the ICU: Cardiovascular, Endocrine, Hematologic, Pulmonary, and Renal Considerations](https://doi.org/10.1097/ccm.0000000000004192) (2020) | SCCM | 2 | AI saw it only in search results |
| [Guidelines for the provision of nutrition support therapy in the adult critically ill patient: The American Society for Parenteral and Enteral Nutrition](https://doi.org/10.1002/jpen.2267) (2022) | ASPEN | 2 | AI read the summary |
| [Hot off the presses: Bullet Points for the 2026 Updated Surviving Sepsis Campaign Guidelines](https://em.umaryland.edu/educational_pearls/5041) (2026) | University of Maryland Emergency Medicine | 2 | AI saw it only in search results |
| [Hyperglycemic Crises in Adults With Diabetes: A Consensus Report](https://doi.org/10.2337/dci24-0032) (2024) | ADA with EASD, JBDS, AACE and DTS | 2 | AI read the summary |
| [Management of Serious/Life-threatening Bleeding and Urgent Surgery in Patients Taking Oral Anticoagulant Therapy: An American College of Chest Physicians Clinical Practice Guideline](https://doi.org/10.1016/j.chest.2026.11.048) (2026) | CHEST | 2 | AI read the summary |
| [Part 4: Systems of Care: 2025 American Heart Association Guidelines for Cardiopulmonary Resuscitation and Emergency Cardiovascular Care](https://doi.org/10.1161/cir.0000000000001378) (2025) | AHA | 2 | AI read the summary |
| [Research Needs for Inpatient Management of Severe Alcohol Withdrawal Syndrome: An Official American Thoracic Society Research Statement](https://doi.org/10.1164/rccm.202108-1845st) (2021) | ATS | 2 | AI read the summary |
| [SCCM and ASHP Guideline for the Prevention of Stress-Related Gastrointestinal Bleeding in Critically Ill Adults](https://www.sccm.org/clinical-resources/guidelines/guidelines/sccm-ashp-guideline-prevention-of-ugib) (2024) | SCCM and ASHP | 2 | AI saw it only in search results |
| [Society of Critical Care Medicine Guidelines for the Allocation of Critical Care Resources to Adults During Crisis-Level Shortages](https://doi.org/10.1097/CCM.0000000000006998) (2026) | SCCM | 2 | AI read the summary |
| [Society of Critical Care Medicine Guidelines on Adult Critical Care Ultrasonography: Focused Update 2024](https://doi.org/10.1097/ccm.0000000000006530) (2025) | SCCM | 2 | AI read the summary |
| [Society of Critical Care Medicine Guidelines on Recognizing and Responding to Clinical Deterioration Outside the ICU: 2023](https://doi.org/10.1097/ccm.0000000000006072) (2024) | SCCM | 2 | AI read the summary |
| [Society of Critical Care Medicine and the Infectious Diseases Society of America Guidelines for Evaluating New Fever in Adult Patients in the ICU](https://doi.org/10.1097/ccm.0000000000006022) (2023) | SCCM/IDSA | 2 | AI opened the full text |
| [2023 ACC/AHA/ACCP/HRS Guideline for the Diagnosis and Management of Atrial Fibrillation: A Report of the American College of Cardiology/American Heart Association Joint Committee on Clinical Practice Guidelines](https://doi.org/10.1161/cir.0000000000001193) (2024) | ACC/AHA/ACCP/HRS | 1 | AI opened the full text |
| [2025 Concise Clinical Guidance: An ACC Expert Consensus Statement on the Evaluation and Management of Cardiogenic Shock: A Report of the American College of Cardiology Solution Set Oversight Committee](https://doi.org/10.1016/j.jacc.2025.02.018) (2025) | ACC | 1 | AI saw it only in search results |
| [510(k) K223504: Ceribell Status Epilepticus Monitor](https://www.accessdata.fda.gov/cdrh_docs/pdf22/K223504.pdf) (2023) | FDA | 1 | AI saw it only in search results |
| [AARC and PALISI Clinical Practice Guideline: Pediatric Critical Asthma](https://doi.org/10.1089/respcare.12897) (2025) | AARC/PALISI | 1 | AI read the summary |
| [AASLD Practice Guidance: Palliative care and symptom-based management in decompensated cirrhosis](https://doi.org/10.1002/hep.32378) (2022) | AASLD | 1 | AI opened the full text |
| [ACR Appropriateness Criteria® Central Venous Access Device and Site Selection](https://doi.org/10.1016/j.jacr.2023.02.021) (2023) | ACR | 1 | AI read the summary |
| [ASPEN Consensus Recommendations for Refeeding Syndrome](https://doi.org/10.1002/ncp.10474) (2020) | ASPEN | 1 | AI read the summary |
| [ASTCT Consensus Grading for Toxicities after Immune Effector Cell Therapy](https://doi.org/10.1016/j.jtct.2026.05.020) (2026) | ASTCT | 1 | AI read the summary |
| [Acute management of croup in the emergency department](https://cps.ca/en/documents/position/acute-management-of-croup) (2017) | CPS | 1 | AI saw it only in search results |
| [American Gastroenterological Association Clinical Practice Update: Management of Pancreatic Necrosis](https://doi.org/10.1053/j.gastro.2019.07.064) (2020) | AGA | 1 | AI read the summary |
| [American Society of Hematology 2018 guidelines for management of venous thromboembolism: prophylaxis for hospitalized and nonhospitalized medical patients](https://doi.org/10.1182/bloodadvances.2018022954) (2018) | ASH | 1 | AI read the summary |
| [An Official American Thoracic Society/American College of Chest Physicians Clinical Practice Guideline: Liberation from Mechanical Ventilation in Critically Ill Adults. Rehabilitation Protocols, Ventilator Liberation Protocols, and Cuff Leak Tests](https://doi.org/10.1164/rccm.201610-2075st) (2017) | ATS/CHEST | 1 | AI read the summary |
| [Anaphylaxis: A 2023 practice parameter update](https://doi.org/10.1016/j.anai.2023.09.015) (2024) | AAAAI/ACAAI | 1 | AI read the summary |
| [Assessment of the Validity of the 2HELPS2B Score for Inpatient Seizure Risk Prediction](https://doi.org/10.1001/jamaneurol.2019.4656) (2020) | JAMA Neurology study | 1 | AI read the summary |
| [Best Practices Guidelines: The Management of Traumatic Brain Injury](https://ww2.facs.org/media/vgfgjpfk/best-practices-guidelines-traumatic-brain-injury.pdf) (2024) | ACS | 1 | AI read the summary |
| [Clinical Practice Guideline for the Management of Candidiasis: 2016 Update by the Infectious Diseases Society of America](https://doi.org/10.1093/cid/civ933) (2016) | IDSA | 1 | AI read the summary |
| [Clinical practice guidelines for the diagnosis and management of intravascular catheter-related infection: 2009 Update by the Infectious Diseases Society of America](https://doi.org/10.1086/599376) (2009) | IDSA | 1 | AI read the summary |
| [Diagnosis and Management of Community-acquired Pneumonia: An Official American Thoracic Society Clinical Practice Guideline](https://doi.org/10.1164/rccm.202507-1692st) (2026) | ATS | 1 | AI read the summary |
| [Education and Ethical Guidance for Organ Donation at the End-of-Life: An Ethical Guidance Statement from the Neurocritical Care Society](https://doi.org/10.1007/s12028-026-02619-8) (2026) | NCS | 1 | AI read the summary |
| [Ethical and Policy Considerations in Organ Donation after Circulatory Determination of Death](https://www.thoracic.org/statements/resources/hcpeeolc/Ethical-and-Policy-Considerations-in-DCDD.pdf) (2012) | ATS, ISHLT, SCCM, AOPO and UNOS | 1 | AI saw it only in search results |
| [European Academy of Neurology/Peripheral Nerve Society Guideline on diagnosis and treatment of Guillain-Barré syndrome](https://doi.org/10.1111/ene.16073) (2023) | EAN/Peripheral Nerve Society | 1 | AI read the summary |
| [Evidence-Based Guideline: Treatment of Convulsive Status Epilepticus in Children and Adults: Report of the Guideline Committee of the American Epilepsy Society](https://doi.org/10.5698/1535-7597-16.1.48) (2016) | AES | 1 | AI read the summary |
| [Feasibility Assessment of a Biomarker-Guided Kidney-Sparing Sepsis Bundle: The Limiting Acute Kidney Injury Progression In Sepsis Trial](https://doi.org/10.1097/CCE.0000000000000961) (2023) | LAPIS trial | 1 | AI read the summary |
| [From Guideline to Lifeline: Turning Status Epilepticus Management Evidence Into Improved Outcomes](https://doi.org/10.1177/15357597251389974) (2026) | Epilepsy Currents | 1 | AI opened the full text |
| [Gestational Hypertension and Preeclampsia: ACOG Practice Bulletin, Number 222](https://doi.org/10.1097/aog.0000000000003891) (2020) | ACOG | 1 | AI read the summary |
| [Guidelines for Family-Centered Care in the Neonatal, Pediatric, and Adult ICU](https://doi.org/10.1097/CCM.0000000000002169) (2017) | SCCM | 1 | AI read the summary |
| [Guidelines for Neuroprognostication in Critically Ill Adults with Status Epilepticus](https://doi.org/10.1007/s12028-025-02425-8) (2026) | NCS | 1 | AI read the summary |
| [Guidelines for the Management of Pediatric Severe Traumatic Brain Injury, Third Edition: Update of the Brain Trauma Foundation Guidelines](https://doi.org/10.1097/pcc.0000000000001735) (2019) | BTF | 1 | AI saw it only in search results |
| [Guidelines for the inter- and intrahospital transport of critically ill patients](https://doi.org/10.1097/01.CCM.0000104917.39204.0A) (2004) | SCCM | 1 | AI read the summary |
| [ICU Admission, Discharge, and Triage Guidelines: A Framework to Enhance Clinical Operations, Development of Institutional Policies, and Further Research](https://doi.org/10.1097/CCM.0000000000001856) (2016) | SCCM | 1 | AI read the summary |
| [International consensus recommendations for management of New Onset Refractory Status Epilepticus (NORSE) incl. Febrile Infection-Related Epilepsy Syndrome (FIRES): Statements and Supporting Evidence](https://doi.org/10.1111/epi.17397) (2022) | International consensus group | 1 | AI opened the full text |
| [KDOQI Clinical Practice Guideline for Vascular Access: 2019 Update](https://doi.org/10.1053/j.ajkd.2019.12.001) (2020) | NKF | 1 | AI read the summary |
| [Ketamine or Etomidate for Tracheal Intubation of Critically Ill Adults](https://doi.org/10.1056/nejmoa2511420) (2026) | NEJM trial | 1 | AI read the summary |
| [Management of Immune-Related Adverse Events in Patients Treated With Chimeric Antigen Receptor T-Cell Therapy: ASCO Guideline](https://doi.org/10.1200/jco.21.01992) (2021) | ASCO | 1 | AI read the summary |
| [Management of the Potential Organ Donor in the ICU](https://www.sccm.org/clinical-resources/guidelines/guidelines/management-of-the-potential-organ-donor-in-the-icu) (2015) | SCCM, ACCP and AOPO | 1 | AI saw it only in search results |
| [Part 3: Ethics: 2025 American Heart Association Guidelines for Cardiopulmonary Resuscitation and Emergency Cardiovascular Care](https://doi.org/10.1161/cir.0000000000001371) (2025) | AHA | 1 | AI read the summary |
| [Pediatric Trauma Society/American Association for the Surgery of Trauma/American College of Surgeons Committee on Trauma clinical protocol for pediatric massive hemorrhage](https://doi.org/10.1097/ta.0000000000005262) (2026) | Pediatric Trauma Society, AAST and ACS | 1 | AI saw it only in search results |
| [Peri-intubation Cardiovascular Collapse in Patients Who Are Critically Ill: Insights from the INTUBE Study](https://doi.org/10.1164/rccm.202111-2575OC) (2022) | INTUBE study | 1 | AI read the summary |
| [Predicting survival after extracorporeal membrane oxygenation for severe acute respiratory failure. The Respiratory Extracorporeal Membrane Oxygenation Survival Prediction (RESP) score](https://doi.org/10.1164/rccm.201311-2023OC) (2014) | ELSO registry study | 1 | AI read the summary |
| [Respiratory Management of Patients With Neuromuscular Weakness: An American College of Chest Physicians Clinical Practice Guideline and Expert Panel Report](https://doi.org/10.1016/j.chest.2023.03.011) (2023) | CHEST | 1 | AI read the summary |
| [Society of Critical Care Medicine Clinical Practice Guidelines for Rapid Sequence Intubation in the Critically Ill Adult Patient](https://doi.org/10.1097/ccm.0000000000006000) (2023) | SCCM | 1 | AI read the summary |
| [Society of Critical Care Medicine Guidelines for the Treatment of Heat Stroke](https://journals.lww.com/ccmjournal/fulltext/2025/02000/society_of_critical_care_medicine_guidelines_for.22.aspx) (2025) | SCCM | 1 | AI saw it only in search results |
| [Surviving Sepsis Campaign Children's Guidelines](https://sccm.org/survivingsepsiscampaign/guidelines-and-resources/surviving-sepsis-campaign-pediatric-guidelines) (2026) | SCCM | 1 | AI saw it only in search results |
| [The ASAM Clinical Practice Guideline on Alcohol Withdrawal Management](https://doi.org/10.1097/adm.0000000000000668) (2020) | ASAM | 1 | AI saw it only in search results |
| [Treatment of Antithrombotic-Associated Intracranial Hemorrhage in Adults: A Focused Guideline Update from the Neurocritical Care Society and the Society of Critical Care Medicine](https://doi.org/10.1007/s12028-026-02601-4) (2026) | Neurocritical Care Society and SCCM | 1 | AI opened the full text |
| [Treatment of Hypercalcemia of Malignancy in Adults: An Endocrine Society Clinical Practice Guideline](https://doi.org/10.1210/clinem/dgac621) (2023) | Endocrine Society | 1 | AI read the summary |

</details>

## Shared with other specialties

These decisions come up here too. Each is kept once, on the page of the specialty that usually makes it.

- Use succinylcholine or rocuronium for rapid intubation? ([Anesthesia and pain](anesthesia-and-pain.md))
- Add catheter or clot-dissolving treatment to anticoagulation for a lung clot with right heart strain? ([Cardiology](cardiology.md))
- Take a resuscitated cardiac arrest patient without ST elevation straight to angiography? ([Cardiology](cardiology.md))
- Which drug first for cardiogenic shock: vasopressor, inotrope or both? ([Cardiology](cardiology.md))
- Which temporary pump, if any, should support cardiogenic shock not responding to drugs? ([Cardiology](cardiology.md))
- Delay insulin until potassium is replaced in ketoacidosis? ([Emergency medicine](emergency-medicine.md))
- Give the full initial fluid volume in septic shock with heart failure or dialysis? ([Emergency medicine](emergency-medicine.md))
- Start a vasopressor through an arm vein, or wait for a central line? ([Emergency medicine](emergency-medicine.md))
- Use rapid sequence intubation, an awake technique or a surgical airway when a hard airway is predicted? ([Emergency medicine](emergency-medicine.md))
- Start insulin with the first fluids, or wait until fluid alone stops lowering glucose? ([Endocrinology and diabetes](endocrinology-and-diabetes.md))
- Transfer now to a transplant center for acute liver injury with confusion or raised INR? ([Gastroenterology and liver](gastroenterology-and-liver.md))
- Which route to drain infected dead pancreatic tissue: endoscope, skin drain or surgery? ([General surgery and trauma](general-surgery-and-trauma.md))
- Give platelets before a central line or lumbar puncture when the count is low? ([Hematology and transfusion](hematology-and-transfusion.md))
- Transfuse red cells in a stable hospital patient with a low hemoglobin? ([Hematology and transfusion](hematology-and-transfusion.md))
- Start empiric antifungal treatment for suspected Candida infection in the ICU? ([Infectious disease](infectious-disease.md))
- Which antiviral plan for influenza in hospital: oseltamivir alone, longer or combined? ([Infectious disease](infectious-disease.md))
- Cut an antibiotic dose now in new kidney injury, or keep full dose for the first days? ([Medication safety and care transitions](medication-safety-and-care-transitions.md))
- Which anticoagulant for the continuous dialysis circuit in ICU? ([Nephrology](nephrology.md))
- Declare death by neurologic criteria now, or wait and add an ancillary test? ([Neurology and stroke](neurology-and-stroke.md))
- Which treatment next when brain pressure rises despite sedation and head-up position? ([Neurosurgery and spine](neurosurgery-and-spine.md))
- Deliver the baby at once during maternal cardiac arrest? ([Obstetrics and gynecology](obstetrics-and-gynecology.md))
- Which treatment first for low blood pressure after a calcium channel blocker overdose? ([Toxicology and poisoning](toxicology-and-poisoning.md))
