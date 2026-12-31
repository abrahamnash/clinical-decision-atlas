# Critical care

[← Anesthesia and pain](anesthesia-and-pain.md) · [All specialties](../README.md#explore-the-37-specialties) · [Neurology and stroke →](neurology-and-stroke.md)

[Who is working on this: hospitals, code and data](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/landscape/specialties/critical-care.md)

**68 decisions across 32 clinical problems.** Open a problem to see its decisions, in order of care.

🟦 AI acts, clinician audits: 1 · 🟡 AI suggests, clinician confirms: 32 · 🔺 Clinician decides: 35

> Drafted and checked by AI agents. No clinician has reviewed this page. Don't use it for patient care.

<details>
<summary><b>Acute kidney injury</b> (2)</summary>

**🔺 Start dialysis now without an emergency trigger, or watch and wait?**

- *When:* Choose treatment
- *Options:* start now / wait with daily triggers / diuretic challenge
- *It depends on:* potassium, pH, urea, fluid overload, urine output trend, bleeding risk
- *AI today:* Early research
- *Guidance to check:* NKF: KDOQI commentary on acute kidney injury
- <sub>`critic-001`, reviewed by an AI specialist</sub>

**🔺 Continuous or intermittent dialysis for this unstable patient?**

- *When:* Dose and deliver
- *Options:* continuous / intermittent / prolonged intermittent
- *It depends on:* vasopressor dose, brain swelling, potassium urgency, clotting, staffing
- *AI today:* Early research
- *Guidance to check:* NKF: KDOQI commentary on acute kidney injury
- <sub>`critic-002`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Acute respiratory distress syndrome</b> (6)</summary>

**🟡 Is new shadowing in both lungs respiratory distress syndrome, heart failure, or another treatable disease?**

- *When:* Diagnose
- *Options:* treat as ARDS / diurese / bronchoscopy / CT chest
- *It depends on:* onset timing, oxygenation ratio, echo, fluid balance, infection signs, drug or immune exposure
- *AI today:* Early research
- *Guidance to check:* ATS: ARDS global definition
- <sub>`critic-003`, reviewed by an AI specialist</sub>

**🟡 Turn the patient prone, or optimize the ventilator longer?**

- *When:* Choose treatment
- *Options:* prone now / optimize and reassess / contraindicated so escalate
- *It depends on:* oxygenation ratio, hours since intubation, unstable spine, open abdomen, pregnancy, staffing
- *AI today:* Early research
- *Guidance to check:* ATS: mechanical ventilation in ARDS
- <sub>`critic-004`, reviewed by an AI specialist</sub>

**🔺 Refer for an external artificial lung (veno-venous ECMO) in refractory respiratory failure?**

- *When:* Choose treatment
- *Options:* refer now / prone and paralysis first / not a candidate
- *It depends on:* oxygenation ratio, pH, days ventilated, age, reversibility, bleeding risk
- *AI today:* Validated tools
- *Guidance to check:* ATS: mechanical ventilation in ARDS; ELSO: adult respiratory failure
- <sub>`critic-005`, reviewed by an AI specialist</sub>

**🟡 Start a paralytic infusion in early severe respiratory distress syndrome?**

- *When:* Choose treatment
- *Options:* paralytic infusion / deeper sedation only / intermittent doses
- *It depends on:* oxygenation ratio, ventilator dyssynchrony, sedation depth, plateau pressure, hours since onset
- *AI today:* Early research
- *Guidance to check:* ATS: management of ARDS; SCCM: neuromuscular blockade in critically ill adults
- <sub>`critic-006`, reviewed by an AI specialist</sub>

**🔺 Which next step for a ventilated child whose severe respiratory distress syndrome is getting worse?**

- *When:* Choose treatment
- *Options:* Optimize lung-protective ventilation with muscle relaxant / Trial of inhaled nitric oxide / Rescue prone positioning or high-frequency ventilation / Refer for ECMO
- *It depends on:* oxygenation index, driving pressure, days ventilated, air leak, heart function, immune status
- *AI today:* Early research
- *Guidance to check:* PALICC: pediatric acute respiratory distress syndrome; ELSO: pediatric respiratory failure
- <sub>`critic-007`, reviewed by an AI specialist</sub>

**🟡 Lower the breath size further when plateau pressure stays high despite standard settings?**

- *When:* Dose and deliver
- *Options:* lower tidal volume / accept / change end-expiratory pressure / prone
- *It depends on:* plateau pressure, driving pressure, predicted body weight, pH, carbon dioxide, brain injury
- *AI today:* Early research
- *Guidance to check:* ATS: mechanical ventilation in ARDS; NHLBI: ARDS Network ventilator protocol
- <sub>`critic-008`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Acute respiratory failure</b> (4)</summary>

**🔺 Intubate now, or continue high-flow oxygen or mask ventilation a little longer?**

- *When:* Triage
- *Options:* intubate / high-flow oxygen / mask ventilation / awake prone positioning
- *It depends on:* breathing rate, oxygen saturation to inspired oxygen ratio, effort, alertness, secretions, trend
- *AI today:* Validated tools
- *Guidance to check:* ATS: noninvasive ventilation for acute respiratory failure; ACP: high-flow nasal oxygen
- *Also faced in:* [Emergency medicine](emergency-medicine.md)
- <sub>`critic-009`, reviewed by an AI specialist</sub>

**🔺 Ketamine or etomidate to induce an unstable patient for emergency intubation?**

- *When:* Choose treatment
- *Options:* ketamine / etomidate / resuscitate before induction
- *It depends on:* blood pressure, shock type, catecholamine exhaustion, adrenal risk, brain injury
- *AI today:* Early research
- *Guidance to check:* SCCM: rapid sequence intubation in the critically ill adult
- <sub>`critic-010`, reviewed by an AI specialist</sub>

**🔺 Escalate an infant with bronchiolitis failing high-flow oxygen to mask pressure support or intubation?**

- *When:* Choose treatment
- *Options:* continuous airway pressure / intubate / continue high-flow with timed review
- *It depends on:* breathing rate and effort, apnea episodes, oxygen need, carbon dioxide level, age and prematurity, feeding
- *AI today:* Early research
- *Guidance to check:* AAP: bronchiolitis; CPS: bronchiolitis
- <sub>`critic-052`, draft</sub>

**🟡 Is the breathing tube correctly placed on chest X-ray, or should it be moved?**

- *When:* Monitor
- *Options:* leave / withdraw / advance / repeat image
- *It depends on:* tip to carina distance, neck position, breath sounds, carbon dioxide trace, oxygenation
- *AI today:* Authorized product, such as Critical Care Suite 2.0
- *Guidance to check:* ACR: ICU chest imaging
- <sub>`critic-011`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Anticoagulant bleeding</b> (1)</summary>

**🔺 Reverse a factor Xa blocker in life-threatening bleeding now that andexanet is off the US market?**

- *When:* Choose treatment
- *Options:* prothrombin complex concentrate / supportive care and bleeding control only
- *It depends on:* drug and last dose time, bleeding site, kidney function, clot risk, drug level if available
- *AI today:* Early research
- *Guidance to check:* ACC: bleeding on oral anticoagulants; FDA: Andexxa safety communication
- <sub>`critic-053`, draft</sub>

</details>

<details>
<summary><b>Cardiac arrest aftercare</b> (2)</summary>

**🔺 Is there enough agreeing evidence to call a poor brain outcome after cardiac arrest?**

- *When:* Judge risk and stage
- *Options:* poor outcome likely / uncertain so wait / repeat tests
- *It depends on:* days since arrest, sedation, pupils, EEG, brain imaging, evoked potentials
- *AI today:* Early research
- *Guidance to check:* AHA: post-cardiac arrest care; NCS: neuroprognostication after cardiac arrest
- <sub>`critic-012`, reviewed by an AI specialist</sub>

**🔺 Which temperature target for an adult still comatose after cardiac arrest?**

- *When:* Dose and deliver
- *Options:* lower target / near-normal target / fever prevention only
- *It depends on:* arrest rhythm, time to pulse, bleeding, shock, current temperature
- *AI today:* Early research
- *Guidance to check:* AHA: post-cardiac arrest care
- <sub>`critic-013`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Cardiogenic shock</b> (1)</summary>

**🔺 Start mechanical circulatory support, or continue inotropes and vasopressors?**

- *When:* Choose treatment
- *Options:* drugs only / microaxial pump / veno-arterial ECMO / transfer to a shock center
- *It depends on:* shock stage, infarct or heart failure cause, lactate trend, right heart function, bleeding and limb risk, exit strategy
- *AI today:* Early research
- *Guidance to check:* ACC: cardiogenic shock; AHA: acute coronary syndromes
- <sub>`critic-014`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Central lines</b> (2)</summary>

**🟡 Remove the central line today, or keep it for ongoing need?**

- *When:* Prevent and screen
- *Options:* remove / keep / swap for midline or peripheral
- *It depends on:* current infusions, peripheral access, days in place, infection signs, dialysis need
- *AI today:* Early research
- *Guidance to check:* CDC: prevention of intravascular catheter-related infections; SHEA: central line infection prevention
- <sub>`critic-015`, reviewed by an AI specialist</sub>

**🟡 Is new fever with a central line in place a line infection that needs line removal?**

- *When:* Diagnose
- *Options:* remove now / keep and treat / culture and wait
- *It depends on:* paired blood cultures, exit site, organism, shock, other sources, line type
- *AI today:* Early research
- *Guidance to check:* IDSA: intravascular catheter-related infection
- <sub>`critic-016`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Clot prevention</b> (1)</summary>

**🟡 Give blood thinner injections to prevent clots, or use compression devices for now?**

- *When:* Prevent and screen
- *Options:* heparin-type drug / compression devices only / hold and review daily
- *It depends on:* active bleeding, platelets, recent brain bleed or surgery, kidney function, planned procedure, prior heparin reaction
- *AI today:* Early research
- *Guidance to check:* ASH: venous thromboembolism prophylaxis in medical inpatients
- <sub>`critic-017`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Delirium</b> (2)</summary>

**🔺 Order head CT or EEG for an ICU patient who stays confused or fails to wake?**

- *When:* Diagnose
- *Options:* head CT / EEG / both / wait for drug clearance
- *It depends on:* focal signs, anticoagulation, sedative clearance, liver or kidney failure, subtle twitching
- *AI today:* Early research
- *Guidance to check:* SCCM: pain, agitation, delirium, immobility and sleep (PADIS); American Clinical Neurophysiology Society: critical care EEG
- <sub>`critic-018`, reviewed by an AI specialist</sub>

**🟡 Give an antipsychotic for ICU delirium with distress, or rely on non-drug care?**

- *When:* Choose treatment
- *Options:* non-drug care / short antipsychotic trial / dexmedetomidine / treat the cause
- *It depends on:* danger to self or lines, QT interval, pain, sleep, withdrawal risk, Parkinson disease
- *AI today:* Early research
- *Guidance to check:* SCCM: pain, agitation, delirium, immobility and sleep (PADIS)
- <sub>`critic-019`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Diabetic ketoacidosis</b> (1)</summary>

**🔺 Treat suspected brain swelling in a child with diabetic ketoacidosis before any imaging?**

- *When:* Choose treatment
- *Options:* hyperosmolar therapy now / hyperosmolar therapy plus urgent CT / close neurological checks only
- *It depends on:* headache or falling alertness, slowing heart rate, rising blood pressure, age, sodium trend, fluid given
- *AI today:* Early research
- *Guidance to check:* CPS: diabetic ketoacidosis; ADA: children and adolescents
- *Also faced in:* [Emergency medicine](emergency-medicine.md), [Endocrinology and diabetes](endocrinology-and-diabetes.md)
- <sub>`critic-054`, draft</sub>

</details>

<details>
<summary><b>Glucose control</b> (1)</summary>

**🟡 Start an insulin infusion for high glucose in ICU, and how tight a target range?**

- *When:* Dose and deliver
- *Options:* insulin infusion with moderate target / injections with wider target / watch and recheck
- *It depends on:* glucose readings, diabetes history, feeding plan, steroid use, hypoglycemia risk, kidney function
- *AI today:* Validated tools
- *Guidance to check:* SCCM: glycemic control in critically ill adults and children; ADA: diabetes care in the hospital
- <sub>`critic-055`, draft</sub>

</details>

<details>
<summary><b>Hemorrhagic shock</b> (1)</summary>

**🔺 Activate massive transfusion now, or give red cells guided by tests?**

- *When:* Choose treatment
- *Options:* activate massive transfusion / targeted transfusion / control bleeding and reassess
- *It depends on:* bleeding rate, blood pressure, heart rate, mechanism, lactate, clotting results
- *AI today:* Validated tools
- *Guidance to check:* ACS: massive transfusion in trauma; AABB: patient blood management
- *Also faced in:* [Emergency medicine](emergency-medicine.md), [Hematology and transfusion](hematology-and-transfusion.md)
- <sub>`critic-020`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>ICU arrhythmia</b> (1)</summary>

**🟡 Control rate, restore rhythm or only treat the trigger for new atrial fibrillation in sepsis?**

- *When:* Choose treatment
- *Options:* treat trigger and watch / rate control drug / amiodarone / electrical cardioversion
- *It depends on:* blood pressure, heart rate, vasopressor dose, heart function, electrolytes, stroke and bleeding risk
- *AI today:* Early research
- *Guidance to check:* AHA: atrial fibrillation
- <sub>`critic-056`, draft</sub>

</details>

<details>
<summary><b>ICU entry and exit</b> (5)</summary>

**🔺 Move a deteriorating ward patient to ICU now, or treat on the ward with early review?**

- *When:* Triage
- *Options:* admit to ICU / step-up unit / stay on ward with timed review
- *It depends on:* early warning score trend, oxygen need, lactate, treatment limits, ward nurse staffing, response to first treatment
- *AI today:* Authorized product, such as eCARTv5
- *Guidance to check:* SCCM: ICU admission, discharge and triage; SCCM: recognizing deterioration outside the ICU
- <sub>`critic-021`, reviewed by an AI specialist</sub>

**🔺 Offer ICU to a very frail older adult with a reversible acute illness?**

- *When:* Triage
- *Options:* full ICU care / time-limited ICU trial / ward care with limits / comfort-focused care
- *It depends on:* frailty before illness, reversibility, patient's stated wishes, organs failing, expected function afterward
- *AI today:* Validated tools
- *Guidance to check:* SCCM: ICU admission, discharge and triage; ATS: palliative care for respiratory diseases and critical illness
- <sub>`critic-022`, reviewed by an AI specialist</sub>

**🔺 Transfer to a higher-level center tonight, or stabilize locally first?**

- *When:* Triage
- *Options:* transfer now / stabilize then transfer / stay with remote specialist support
- *It depends on:* specialist treatment needed, ventilator settings, vasopressor dose, transport time, crew skill
- *AI today:* Early research
- *Guidance to check:* SCCM: interfacility transfer of critically ill patients
- <sub>`critic-023`, reviewed by an AI specialist</sub>

**🟡 Discharge from ICU today, or keep another night given readmission risk?**

- *When:* Hand over and follow up
- *Options:* discharge to ward / step-down unit / stay in ICU
- *It depends on:* time off vasopressors, oxygen need, secretion load, mental state, ward capability, time of day
- *AI today:* Validated tools
- *Guidance to check:* SCCM: ICU admission, discharge and triage
- <sub>`critic-024`, reviewed by an AI specialist</sub>

**🟦 Refer an ICU survivor for post-intensive care follow-up of thinking, mood and strength?**

- *When:* Hand over and follow up
- *Options:* ICU recovery clinic / rehabilitation referral / primary care follow-up only
- *It depends on:* length of ventilation, delirium days, weakness, prior mental illness, home support
- *AI today:* Early research
- *Guidance to check:* SCCM: post-intensive care syndrome
- <sub>`critic-025`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>ICU infection</b> (3)</summary>

**🟡 Does new fever with a changed chest X-ray mean ventilator-associated pneumonia?**

- *When:* Diagnose
- *Options:* start antibiotics / sample and wait / treat other cause
- *It depends on:* secretions, oxygenation change, X-ray, airway culture, fluid balance, days ventilated
- *AI today:* Early research
- *Guidance to check:* IDSA: hospital-acquired and ventilator-associated pneumonia; CDC: ventilator-associated events
- <sub>`critic-026`, reviewed by an AI specialist</sub>

**🟡 Cover resistant staph and Pseudomonas empirically in this new ICU infection?**

- *When:* Choose treatment
- *Options:* broad cover / narrow cover / hold until culture
- *It depends on:* prior cultures, recent antibiotics, local resistance, shock, nasal screen, allergy
- *AI today:* Validated tools
- *Guidance to check:* IDSA: hospital-acquired and ventilator-associated pneumonia; CDC: antibiotic stewardship core elements
- <sub>`critic-027`, reviewed by an AI specialist</sub>

**🟡 Stop or narrow antibiotics now that cultures and procalcitonin are back?**

- *When:* Monitor
- *Options:* stop / narrow / continue
- *It depends on:* culture result, procalcitonin trend, treatment days, source control, organ function
- *AI today:* Validated tools
- *Guidance to check:* IDSA: antimicrobial stewardship; SCCM: Surviving Sepsis Campaign adult guidelines
- <sub>`critic-028`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>ICU nutrition</b> (1)</summary>

**🟡 Start tube feeding while the patient is still on vasopressors?**

- *When:* Dose and deliver
- *Options:* low-rate feeding / hold until stable / full feeding
- *It depends on:* vasopressor dose and trend, lactate, gut ischemia signs, bowel continuity, nutrition risk
- *AI today:* Early research
- *Guidance to check:* ASPEN: nutrition support in adult critical illness; SCCM: nutrition support in adult critical illness
- <sub>`critic-029`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>In-hospital cardiac arrest</b> (1)</summary>

**🔺 Start heart-lung bypass (ECMO) during cardiac arrest not responding to standard resuscitation?**

- *When:* Choose treatment
- *Options:* start ECMO resuscitation / continue standard resuscitation / stop efforts
- *It depends on:* witnessed arrest, rhythm, minutes of resuscitation, age, reversible cause, team on site
- *AI today:* Early research
- *Guidance to check:* AHA: adult advanced life support; ELSO: extracorporeal cardiopulmonary resuscitation
- <sub>`critic-057`, draft</sub>

</details>

<details>
<summary><b>Limits of treatment</b> (4)</summary>

**🔺 Set a no-resuscitation or no-intubation order for this admission?**

- *When:* Triage
- *Options:* full code / no resuscitation / no intubation / defer pending discussion
- *It depends on:* capacity, advance directive, surrogate, illness trajectory, patient's goals
- *AI today:* Human judgment
- *Guidance to check:* CMS: advance directives and patient rights; AMA: Code of Medical Ethics
- <sub>`critic-030`, reviewed by an AI specialist</sub>

**🔺 Continue organ support, or shift to comfort care when recovery looks unlikely?**

- *When:* Choose treatment
- *Options:* continue / time-limited trial / withdraw and give comfort care
- *It depends on:* patient's known values, prognosis, organs failing, response to treatment, family understanding
- *AI today:* Human judgment
- *Guidance to check:* ATS: potentially inappropriate treatments in ICUs; SCCM: family-centered care
- <sub>`critic-031`, reviewed by an AI specialist</sub>

**🔺 Seek ethics or court review when parents and the team disagree on life support for a child?**

- *When:* Choose treatment
- *Options:* continue with more meetings / ethics consult / transfer to willing team / court review
- *It depends on:* prognosis, burden of treatment, parents' reasons, child's own views, second opinion, state law
- *AI today:* Human judgment
- *Guidance to check:* AAP: forgoing life-sustaining medical treatment; ATS: potentially inappropriate treatments in ICUs
- <sub>`critic-058`, draft</sub>

**🟡 Refer to the organ donation organization before withdrawing life support?**

- *When:* Hand over and follow up
- *Options:* refer now / refer after family meeting / not eligible
- *It depends on:* brain injury severity, planned withdrawal, brainstem reflexes, donor registration, coroner case
- *AI today:* Early research
- *Guidance to check:* CMS: hospital organ procurement requirements; Canadian Blood Services: organ donation
- <sub>`critic-032`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Neuromuscular respiratory failure</b> (1)</summary>

**🔺 Intubate electively in Guillain-Barré or myasthenic crisis as breathing capacity falls?**

- *When:* Triage
- *Options:* elective intubation / mask ventilation trial in myasthenia / ICU watch with serial measures
- *It depends on:* vital capacity trend, neck and bulbar weakness, cough, carbon dioxide, pace of weakness
- *AI today:* Validated tools
- *Guidance to check:* AAN: Guillain-Barré syndrome; Myasthenia Gravis Foundation of America: myasthenia gravis management
- <sub>`critic-059`, draft</sub>

</details>

<details>
<summary><b>Pediatric sepsis</b> (2)</summary>

**🔺 Does this child with infection have organ dysfunction that makes it sepsis needing ICU care?**

- *When:* Diagnose
- *Options:* treat as sepsis in ICU / treat on ward with timed review / look for another cause
- *It depends on:* breathing support, blood pressure for age, lactate, platelets, alertness, immune status
- *AI today:* Validated tools
- *Guidance to check:* SCCM: pediatric sepsis criteria; SCCM: Surviving Sepsis Campaign pediatric guidelines
- <sub>`critic-060`, draft</sub>

**🔺 Start epinephrine, norepinephrine or more fluid in a child with septic shock?**

- *When:* Choose treatment
- *Options:* epinephrine / norepinephrine / further fluid bolus
- *It depends on:* age, warm or cold extremities, liver size, lactate, fluid given, heart function
- *AI today:* Early research
- *Guidance to check:* SCCM: Surviving Sepsis Campaign pediatric guidelines; AHA: Pediatric Advanced Life Support
- <sub>`critic-033`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Poisoning</b> (1)</summary>

**🔺 Start high-dose insulin or ECMO for shock from calcium channel or beta blocker overdose?**

- *When:* Choose treatment
- *Options:* high-dose insulin with vasopressors / add ECMO referral / vasopressors and calcium only
- *It depends on:* drug and amount, heart rate, blood pressure, heart function, glucose, response to vasopressors
- *AI today:* Early research
- *Guidance to check:* AHA: cardiac arrest and life-threatening toxicity due to poisoning
- *Also faced in:* [Toxicology and poisoning](toxicology-and-poisoning.md)
- <sub>`critic-061`, draft</sub>

</details>

<details>
<summary><b>Pulmonary embolism</b> (1)</summary>

**🔺 Give full-dose clot-dissolving drug in pulmonary embolism with low blood pressure?**

- *When:* Choose treatment
- *Options:* systemic thrombolysis / catheter treatment / surgical removal / anticoagulation alone
- *It depends on:* blood pressure, clinical severity category, right heart strain, recent surgery, stroke history, catheter service
- *AI today:* Early research
- *Guidance to check:* AHA: acute pulmonary embolism; CHEST: antithrombotic therapy for venous thromboembolism
- *Also faced in:* [Emergency medicine](emergency-medicine.md), [Pulmonology and sleep](pulmonology-and-sleep.md)
- <sub>`critic-034`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Sedation and pain</b> (3)</summary>

**🟡 Use propofol or dexmedetomidine for continuous sedation?**

- *When:* Choose treatment
- *Options:* propofol / dexmedetomidine / pain relief first without sedative / benzodiazepine
- *It depends on:* heart rate, blood pressure, triglycerides, depth needed, extubation timing, alcohol withdrawal
- *AI today:* Early research
- *Guidance to check:* SCCM: pain, agitation, delirium, immobility and sleep (PADIS)
- <sub>`critic-035`, reviewed by an AI specialist</sub>

**🟡 Set light or deep sedation for this ventilated patient today?**

- *When:* Dose and deliver
- *Options:* light target / deep target / daily interruption
- *It depends on:* ventilator synchrony, oxygenation, brain pressure, paralysis, agitation, seizure
- *AI today:* Early research
- *Guidance to check:* SCCM: pain, agitation, delirium, immobility and sleep (PADIS)
- <sub>`critic-036`, reviewed by an AI specialist</sub>

**🟡 Taper opioid and sedative infusions slowly or stop them in a child after prolonged sedation?**

- *When:* Monitor
- *Options:* scheduled taper / switch to enteral drugs then taper / stop and monitor
- *It depends on:* days on infusion, cumulative dose, withdrawal score, age, extubation plan, feeding route
- *AI today:* Validated tools
- *Guidance to check:* SCCM: pediatric pain, agitation, delirium and withdrawal
- <sub>`critic-062`, draft</sub>

</details>

<details>
<summary><b>Septic shock</b> (7)</summary>

**🔺 Is this organ dysfunction due to sepsis or a non-infectious mimic?**

- *When:* Diagnose
- *Options:* treat as sepsis / rapid workup before antibiotics / treat the alternative cause
- *It depends on:* temperature, white cells, procalcitonin, lactate, suspected source, recent surgery or pancreatitis
- *AI today:* Authorized product, such as Sepsis ImmunoScore
- *Guidance to check:* SCCM: Surviving Sepsis Campaign adult guidelines; CDC: hospital sepsis program
- <sub>`critic-037`, reviewed by an AI specialist</sub>

**🔺 Does sepsis in pregnancy or after birth need ICU and early delivery?**

- *When:* Judge risk and stage
- *Options:* ICU without delivery / deliver after stabilizing / high-dependency obstetric care
- *It depends on:* gestation, source, lactate, blood pressure, fetal tracing, uterine infection
- *AI today:* Early research
- *Guidance to check:* SMFM: sepsis during pregnancy and the puerperium; ACOG: critical care in pregnancy
- <sub>`critic-038`, reviewed by an AI specialist</sub>

**🟡 Add vasopressin as a second agent as the norepinephrine dose climbs?**

- *When:* Choose treatment
- *Options:* add vasopressin / keep raising norepinephrine / add epinephrine
- *It depends on:* norepinephrine dose, heart rate, gut or finger ischemia, heart function, urine output
- *AI today:* Early research
- *Guidance to check:* SCCM: Surviving Sepsis Campaign adult guidelines
- <sub>`critic-039`, reviewed by an AI specialist</sub>

**🟡 Start hydrocortisone in septic shock with an ongoing vasopressor need?**

- *When:* Choose treatment
- *Options:* hydrocortisone alone / hydrocortisone plus fludrocortisone / no steroid
- *It depends on:* vasopressor dose and duration, source control, prior steroid use, glucose, uncontrolled fungal infection
- *AI today:* Early research
- *Guidance to check:* SCCM: corticosteroids in sepsis, ARDS and pneumonia; SCCM: Surviving Sepsis Campaign adult guidelines
- <sub>`critic-040`, reviewed by an AI specialist</sub>

**🔺 Go for source control within hours, or keep stabilizing first?**

- *When:* Choose treatment
- *Options:* urgent surgery / percutaneous drainage / stabilize then reassess
- *It depends on:* infection source, vasopressor dose, clotting, drainage options, surgical fitness, trend
- *AI today:* Early research
- *Guidance to check:* SCCM: Surviving Sepsis Campaign adult guidelines
- <sub>`critic-041`, reviewed by an AI specialist</sub>

**🟡 Give more fluid after the first resuscitation, or raise the vasopressor instead?**

- *When:* Dose and deliver
- *Options:* more crystalloid / increase vasopressor / remove fluid
- *It depends on:* leg-raise response, lactate trend, capillary refill, oxygen need, heart function, kidney failure
- *AI today:* Early research
- *Guidance to check:* SCCM: Surviving Sepsis Campaign adult guidelines
- <sub>`critic-042`, reviewed by an AI specialist</sub>

**🟡 Start norepinephrine through a peripheral vein, or wait for a central line?**

- *When:* Dose and deliver
- *Options:* peripheral start / central line first / bone access
- *It depends on:* blood pressure, vein size and site, expected duration, dose needed, line skill available
- *AI today:* Early research
- *Guidance to check:* SCCM: Surviving Sepsis Campaign adult guidelines
- <sub>`critic-043`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Severe alcohol withdrawal</b> (1)</summary>

**🟡 Use phenobarbital or escalating benzodiazepines for severe alcohol withdrawal in ICU?**

- *When:* Choose treatment
- *Options:* benzodiazepine by symptoms / phenobarbital / add dexmedetomidine / intubate with propofol
- *It depends on:* withdrawal score, benzodiazepine dose so far, airway, liver disease, prior withdrawal seizures or delirium
- *AI today:* Early research
- *Guidance to check:* ASAM: alcohol withdrawal management
- <sub>`critic-063`, draft</sub>

</details>

<details>
<summary><b>Severe asthma</b> (1)</summary>

**🔺 Which step next for a child with severe asthma not improving on continuous inhaled treatment?**

- *When:* Choose treatment
- *Options:* IV magnesium / IV beta-agonist or aminophylline / mask ventilation / intubate
- *It depends on:* work of breathing, oxygen need, carbon dioxide, alertness, treatments given, prior ICU intubation
- *AI today:* Early research
- *Guidance to check:* NHLBI: asthma guidelines; CPS: acute asthma exacerbation
- <sub>`critic-064`, draft</sub>

</details>

<details>
<summary><b>Severe brain injury</b> (2)</summary>

**🔺 Place a brain pressure monitor in a comatose patient with severe head injury?**

- *When:* Choose tests
- *Options:* pressure monitor / ventricular drain / serial exams and CT only
- *It depends on:* coma score, CT findings, pupils, clotting, planned surgery, sedation needs
- *AI today:* Early research
- *Guidance to check:* BTF: severe traumatic brain injury; ACS: traumatic brain injury best practices
- <sub>`critic-065`, draft</sub>

**🔺 Add deeper therapy or operate when brain pressure stays uncontrolled in a child with head injury?**

- *When:* Choose treatment
- *Options:* more hyperosmolar therapy / barbiturate coma / decompressive surgery / drain spinal fluid
- *It depends on:* brain pressure trend, pupils, CT, sodium and osmolality, blood pressure, hours since injury
- *AI today:* Early research
- *Guidance to check:* BTF: pediatric severe traumatic brain injury
- <sub>`critic-066`, draft</sub>

</details>

<details>
<summary><b>Severe pneumonia</b> (1)</summary>

**🟡 Give corticosteroids for severe community-acquired pneumonia needing ICU?**

- *When:* Choose treatment
- *Options:* hydrocortisone course / no steroid / test for influenza first
- *It depends on:* oxygen or ventilator need, shock, influenza or fungal cause, glucose, immune status, hours since arrival
- *AI today:* Early research
- *Guidance to check:* SCCM: corticosteroids in sepsis, ARDS and pneumonia; ATS: community-acquired pneumonia
- *Also faced in:* [Pulmonology and sleep](pulmonology-and-sleep.md)
- <sub>`critic-067`, draft</sub>

</details>

<details>
<summary><b>Status epilepticus</b> (2)</summary>

**🟡 Does the bedside EEG show ongoing silent seizures needing treatment escalation?**

- *When:* Diagnose
- *Options:* escalate antiseizure drugs / continue monitoring / expert EEG review
- *It depends on:* EEG seizure burden, consciousness, sedatives, cause, drug levels
- *AI today:* Authorized product, such as Ceribell ClarityPro
- *Guidance to check:* NCS: status epilepticus; American Clinical Neurophysiology Society: critical care EEG
- <sub>`critic-044`, reviewed by an AI specialist</sub>

**🔺 Start an anesthetic infusion for seizures continuing after two drugs, or try a third drug first?**

- *When:* Choose treatment
- *Options:* anesthetic infusion with intubation / another antiseizure drug / EEG then decide
- *It depends on:* seizure duration, convulsive or silent, airway, blood pressure, cause, prior drugs given
- *AI today:* Early research
- *Guidance to check:* NCS: status epilepticus; American Epilepsy Society: convulsive status epilepticus
- *Also faced in:* [Emergency medicine](emergency-medicine.md)
- <sub>`critic-068`, draft</sub>

</details>

<details>
<summary><b>Stress ulcer prevention</b> (1)</summary>

**🟡 Give or continue acid suppression to prevent stress bleeding in this ICU patient?**

- *When:* Prevent and screen
- *Options:* start or continue / do not start / stop now
- *It depends on:* ventilation, clotting, liver disease, shock, feeding, C. difficile risk
- *AI today:* Early research
- *Guidance to check:* SCCM: stress ulcer prophylaxis
- <sub>`critic-045`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Undifferentiated shock</b> (3)</summary>

**🟡 Do a bedside heart ultrasound before giving more fluid in shock of unclear cause?**

- *When:* Choose tests
- *Options:* ultrasound now / treat empirically first / formal echocardiogram
- *It depends on:* blood pressure, neck veins, lung sounds, heart history, response to first fluid, operator skill
- *AI today:* Early research
- *Guidance to check:* SCCM: critical care ultrasonography; ASE: focused cardiac ultrasound
- <sub>`critic-046`, reviewed by an AI specialist</sub>

**🟡 Does bedside echo show a low ejection fraction that changes how this shock is treated?**

- *When:* Diagnose
- *Options:* treat as cardiogenic / treat as mixed shock / look for another cause
- *It depends on:* ejection fraction, prior echo, lactate, skin temperature, ECG, vasopressor dose
- *AI today:* Authorized product, such as Caption Interpretation Automated Ejection Fraction
- *Guidance to check:* SCAI: shock classification; ASE: focused cardiac ultrasound
- <sub>`critic-047`, reviewed by an AI specialist</sub>

**🟡 Act on a predicted low blood pressure alert before pressure actually falls?**

- *When:* Monitor
- *Options:* fluid bolus / start vasopressor / inotrope / watch and recheck
- *It depends on:* alert score, stroke volume, vascular tone, recent sedation change, bleeding risk
- *AI today:* Authorized product, such as Acumen Hypotension Prediction Index
- *Guidance to check:* Local policy
- <sub>`critic-048`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Ventilator weaning</b> (3)</summary>

**🔺 Do a tracheostomy, or wait longer for extubation?**

- *When:* Choose treatment
- *Options:* tracheostomy / keep waiting / extubate with no reintubation
- *It depends on:* days ventilated, failed trials, neurological outlook, bleeding risk, patient's goals
- *AI today:* Early research
- *Guidance to check:* ATS: liberation from mechanical ventilation; AAO-HNS: tracheostomy care
- <sub>`critic-049`, reviewed by an AI specialist</sub>

**🟡 Start a spontaneous breathing trial this morning?**

- *When:* Monitor
- *Options:* trial today / reduce sedation first / wait and rescreen tomorrow
- *It depends on:* oxygen need, end-expiratory pressure, vasopressor dose, alertness, cause resolving
- *AI today:* Validated tools
- *Guidance to check:* ATS: liberation from mechanical ventilation
- <sub>`critic-050`, reviewed by an AI specialist</sub>

**🔺 Extubate after a passed breathing trial when cough or alertness is weak?**

- *When:* Monitor
- *Options:* extubate / extubate to preventive mask or high-flow support / delay
- *It depends on:* cough strength, secretions, mental state, days ventilated, cuff leak, heart failure
- *AI today:* Early research
- *Guidance to check:* ATS: liberation from mechanical ventilation
- <sub>`critic-051`, reviewed by an AI specialist</sub>

</details>

## Shared with other specialties

These decisions come up here too. Each is kept once, on the page of the specialty that usually makes it.

- Take a resuscitated cardiac arrest patient without ST elevation straight to angiography? ([Cardiology](cardiology.md))
- Use rapid sequence intubation, an awake technique or a surgical airway when a hard airway is predicted? ([Emergency medicine](emergency-medicine.md))
- Transfer now to a transplant center for acute liver injury with confusion or raised INR? ([Gastroenterology and liver](gastroenterology-and-liver.md))
- Transfuse red cells in a stable hospital patient with a low hemoglobin? ([Hematology and transfusion](hematology-and-transfusion.md))
- Start empiric antifungal treatment for suspected Candida infection in the ICU? ([Infectious disease](infectious-disease.md))
- Cut an antibiotic dose now in new kidney injury, or keep full dose for the first days? ([Medication safety and care transitions](medication-safety-and-care-transitions.md))
- Declare death by neurologic criteria now, or wait and add an ancillary test? ([Neurology and stroke](neurology-and-stroke.md))
