# Anesthesia and pain

[← Obstetrics and gynecology](obstetrics-and-gynecology.md) · [All specialties](README.md) · [Critical care →](critical-care.md)

[Studies, code and data for this specialty](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/library/landscape/specialties/anesthesia-and-pain.md)

**316 decisions across 58 clinical problems.** Open a problem to see its decisions, in order of care.

■ AI acts, a clinician checks samples: 2 · ● AI recommends, the clinician decides: 124 · ▲ AI informs, the clinician decides: 190

AI might help with 295 of these. The other 21 rest on human judgment.

> **Research only. No clinician has reviewed it. Never use it for patient care.** AI wrote it. Each decision says how far it has been checked.

<details>
<summary><b>Airway device choice</b> (1)</summary>

**Use a breathing tube or a supraglottic airway for this operation?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Breathing tube / Supraglottic airway / Regional block with light sedation
- *It depends on:* stomach contents, body position, length of surgery, body size, keyhole surgery, mouth opening
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASA: airway management
- <sub>`anesth-309`, draft</sub>

</details>

<details>
<summary><b>Allergy during anesthesia</b> (4)</summary>

**Send blood for tryptase after unexplained low pressure or wheeze under anesthesia?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Take one now and a baseline later / No test when another cause is proven / Baseline alone if the window has passed
- *It depends on:* time since onset, rash or swelling, drugs just given, response to vasopressor, other clear cause, known mast cell disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: anaphylaxis
- *Documents:* [Anaphylaxis: A 2023 practice parameter update](https://doi.org/10.1016/j.anai.2023.09.015) (2024)
- <sub>`anesth-067`, checked by an AI acting as a specialist</sub>

**Give epinephrine for sudden low blood pressure and wheeze soon after induction?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Epinephrine and fluids now / Usual vasopressor and bronchodilator with recheck in minutes / Check tube position while preparing epinephrine
- *It depends on:* time since antibiotic or relaxant, airway pressure, rash or swelling, response to usual vasopressor, carbon dioxide trace, asthma
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAAAI/ACAAI: anaphylaxis
- *Documents:* [Anaphylaxis: A 2023 practice parameter update](https://doi.org/10.1016/j.anai.2023.09.015) (2024)
- <sub>`anesth-001`, checked by an AI acting as a specialist</sub>

**Which anesthetic for urgent surgery before a past reaction has been tested?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Regional with untouched drugs / General avoiding every earlier suspect / Fast allergy testing first if hours allow
- *It depends on:* drugs and products used last time, timing of the reaction, tryptase result, regional possible, relaxant and antibiotic needed, urgency
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAAAI/ACAAI: anaphylaxis
- *Documents:* [Anaphylaxis: A 2023 practice parameter update](https://doi.org/10.1016/j.anai.2023.09.015) (2024)
- <sub>`anesth-068`, checked by an AI acting as a specialist</sub>

**Go on with surgery or stop once a severe allergic reaction has been controlled?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop and move to ICU / Finish the shortest safe version / Go on when fully stable
- *It depends on:* severity and arrest, vasopressor still running, wheeze, stage and urgency of surgery, likely trigger still needed, ICU bed
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`anesth-069`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Anesthesia consent</b> (1)</summary>

**Take anesthesia consent after a sedative has already been given?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Wait until thinking is clear / Ask the legal decision maker / Use the earlier consent if the plan is unchanged
- *It depends on:* drug and time given, able to explain the plan back, urgency, earlier signed consent, legal decision maker, change of plan
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ASA: informed consent ethics
- <sub>`anesth-314`, draft</sub>

</details>

<details>
<summary><b>Anesthesia handover</b> (1)</summary>

**Hand over this running anesthetic now, or stay until the end?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Stay to the end / Hand over with a checklist now / Overlap until a stable point
- *It depends on:* time left, stage of surgery, hours worked, patient stability, skill of the relief, next case waiting
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASA: intraoperative handoffs; APSF: handoffs
- *Documents:* [Effect of Intraoperative Handovers of Anesthesia Care on Mortality, Readmission, or…](https://doi.org/10.1001/jama.2022.9451) (2022)
- <sub>`anesth-298`, draft</sub>

</details>

<details>
<summary><b>Anesthesia machine</b> (2)</summary>

**Start the case on a machine that failed part of its check?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Fix and retest first / Swap the machine / Start an emergency with a separate breathing bag and technician
- *It depends on:* which test failed, leak size, backup ventilation, urgency, other machine free, technician on site
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ASA: anesthesia machine checks; APSF: anesthesia equipment safety
- <sub>`anesth-289`, draft</sub>

**Change the carbon dioxide absorbent now, or finish the case first?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Change now / Raise gas flow and change after / Look for a stuck valve first
- *It depends on:* inspired carbon dioxide level, color change, gas flow, time left, change possible during use, backup breathing bag
- *AI:* ● recommends. Today: early research
- *Guidance to check:* APSF: carbon dioxide absorbents
- <sub>`anesth-301`, draft</sub>

</details>

<details>
<summary><b>Anesthesia outside the operating room</b> (1)</summary>

**Do this case in the endoscopy or X-ray suite, or in the main operating room?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Do it in the suite with full monitors / Move to the main operating room / Do it in the suite with a second clinician
- *It depends on:* airway risk, body size, heart and lung disease, bleeding risk, equipment in the suite, distance to help
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASA: nonoperating room anesthesia
- <sub>`anesth-277`, draft</sub>

</details>

<details>
<summary><b>Anesthesia staffing</b> (2)</summary>

**Call in a second anesthesiologist from home tonight?**

- *When:* Choose treatment · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Call in now / Put on alert / Delay the less urgent case
- *It depends on:* cases running, emergencies expected, labor epidurals waiting, travel time, sickest patient, trainee on duty
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASA: obstetric anesthesia; ACS: trauma center anesthesia cover
- <sub>`anesth-286`, draft</sub>

**Which operating room should the supervising anesthesiologist stay closest to?**

- *When:* Dose and deliver · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Stay with the highest-risk start / Stay central with set check-ins / Ask for another anesthesiologist
- *It depends on:* patient risk, stage of each case, trainee experience, blood loss expected, hard airway, number of rooms covered
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASA: anesthesia care team
- <sub>`anesth-275`, draft</sub>

</details>

<details>
<summary><b>Antibiotic during surgery</b> (1)</summary>

**Repeat the preventive antibiotic during this long operation, or wait?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat now / Repeat at the next due time / No repeat
- *It depends on:* hours since first dose, drug used, blood loss, kidney function, body weight, time left
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASHP, IDSA, SIS and SHEA: surgical antibiotic prophylaxis
- <sub>`anesth-280`, draft</sub>

</details>

<details>
<summary><b>Arterial line</b> (1)</summary>

**Take the arterial line out before the patient leaves recovery?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Remove now / Keep for a monitored bed / Remove after one more blood gas
- *It depends on:* vasopressor running, blood gas needs, bleeding risk, where the patient goes, hand color, blood thinner
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASPAN: perianesthesia nursing standards
- <sub>`anesth-303`, draft</sub>

</details>

<details>
<summary><b>Brain and spine surgery anesthesia</b> (6)</summary>

**Split a long face-down spine operation into stages to lower the risk of blindness?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* One operation with eye checks and blood loss control / Two staged operations / Smaller operation
- *It depends on:* expected hours and blood loss, obesity and sex, diabetes or artery disease, anemia, risk of a second anesthetic, spine stability
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASA: perioperative visual loss in spine surgery
- *Documents:* [Practice Advisory for Perioperative Visual Loss Associated with Spine Surgery 2019: An Updated…](https://doi.org/10.1097/aln.0000000000002503) (2019)
- <sub>`anesth-070`, checked by an AI acting as a specialist</sub>

**Use sedation or general anesthesia for stroke clot removal?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Sedation with airway watch / General anesthesia at once / Start sedated and convert if needed
- *It depends on:* consciousness and vomiting, airway safety, movement and cooperation, front or back brain artery, blood pressure, delay to start
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: early management of acute ischemic stroke; Society for Neuroscience in Anesthesiology and Critical Care: neuroanesthetic emergencies
- *Documents:* [Neuroanesthetic Emergencies: Critical Event Treatment Guides](https://neuroanesthesia.stanford.edu/sites/g/files/sbiybj26536/files/media/file/neuroanesthetic_emergencies.pdf) (2018); [2026 Guideline for the Early Management of Patients With Acute Ischemic Stroke: A Guideline…](https://doi.org/10.1161/str.0000000000000513) (2026)
- <sub>`anesth-071`, checked by an AI acting as a specialist</sub>

**Convert to general anesthesia when a seizure or panic interrupts awake brain surgery?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Cold fluid on the brain and continue awake / Short-acting drug, then resume / Convert with a supraglottic airway or tube
- *It depends on:* seizure stopped by cold fluid, airway access in the head frame, oxygen and carbon dioxide levels, stage of tumor mapping, brain swelling, patient's wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Society for Neuroscience in Anesthesiology and Critical Care: neuroanesthetic emergencies
- *Documents:* [Neuroanesthetic Emergencies: Critical Event Treatment Guides](https://neuroanesthesia.stanford.edu/sites/g/files/sbiybj26536/files/media/file/neuroanesthetic_emergencies.pdf) (2018)
- <sub>`anesth-072`, checked by an AI acting as a specialist</sub>

**Lower or hold blood pressure when an aneurysm bursts during brain surgery?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Hold normal pressure while a temporary clip goes on / Brief lowering to clear the view / Short heart pause with adenosine / Start major transfusion
- *It depends on:* surgeon's view of the vessel, temporary clip possible, blood loss, time of low flow so far, heart disease, brain signal changes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Society for Neuroscience in Anesthesiology and Critical Care: neuroanesthetic emergencies; AHA/ASA: aneurysmal subarachnoid hemorrhage
- *Documents:* [Neuroanesthetic Emergencies: Critical Event Treatment Guides](https://neuroanesthesia.stanford.edu/sites/g/files/sbiybj26536/files/media/file/neuroanesthetic_emergencies.pdf) (2018)
- <sub>`anesth-073`, checked by an AI acting as a specialist</sub>

**Treat a sudden fall in exhaled carbon dioxide during head-up brain surgery as an air embolism?**

- *When:* Monitor · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Flood the field, lower the head and draw air from the central line / Check circuit and blood pressure first / Stop surgery and turn for resuscitation
- *It depends on:* head height above heart, bubbles on echo or Doppler, blood pressure, open bone or vein, breathing circuit intact, known hole between heart chambers
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Society for Neuroscience in Anesthesiology and Critical Care: neuroanesthetic emergencies
- *Documents:* [Neuroanesthetic Emergencies: Critical Event Treatment Guides](https://neuroanesthesia.stanford.edu/sites/g/files/sbiybj26536/files/media/file/neuroanesthetic_emergencies.pdf) (2018)
- <sub>`anesth-074`, checked by an AI acting as a specialist</sub>

**Which step next when the brain swells through the opening during surgery?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Fix position, carbon dioxide and oxygen / Mannitol or hypertonic saline / Change gas to intravenous anesthetic / Drain spinal fluid or remove more bone
- *It depends on:* head position and neck veins, carbon dioxide level, gas or intravenous anesthetic, blood pressure, new bleeding or seizure, sodium and kidney function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Society for Neuroscience in Anesthesiology and Critical Care: neuroanesthetic emergencies
- *Documents:* [Neuroanesthetic Emergencies: Critical Event Treatment Guides](https://neuroanesthesia.stanford.edu/sites/g/files/sbiybj26536/files/media/file/neuroanesthetic_emergencies.pdf) (2018)
- <sub>`anesth-075`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Cancer pain</b> (4)</summary>

**Treat sudden pain, sweating and agitation in a spinal pump patient as pump failure?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Give the drug by another route and check the pump now / Image the catheter / Send to the pump center / Treat as disease growth or infection
- *It depends on:* last refill date and volume, pump alarm and log, drug in the pump, breathing and wakefulness, fever, new weakness or tumor growth
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: implanted infusion pump safety; International Neuromodulation Society: intrathecal drug delivery safety
- *Documents:* [The Polyanalgesic Consensus Conference (PACC)®: Intrathecal Drug Delivery Guidance on Safety…](https://doi.org/10.1016/j.neurom.2024.03.003) (2024)
- <sub>`anesth-076`, checked by an AI acting as a specialist</sub>

**Add cement or tumor ablation to radiation for a painful spine metastasis without cord pressure?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Radiation alone / Cement with or without ablation, then radiation / Surgical stabilization / Pain drugs and brace only
- *It depends on:* spine stability, vertebral collapse, pain on movement, past radiation at that level, survival estimate, clotting tests
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASTRO: palliative radiation for bone metastases; SIR: vertebral augmentation
- *Documents:* [External Beam Radiation Therapy for Palliation of Symptomatic Bone Metastases: An ASTRO…](https://doi.org/10.1016/j.prro.2024.04.018) (2024)
- <sub>`anesth-077`, checked by an AI acting as a specialist</sub>

**Offer a celiac plexus block early for pancreatic cancer pain, or after opioids fail?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Adjust opioids first / Block by needle or endoscope now / Block during planned surgery / Radiation to the plexus
- *It depends on:* pain level and opioid side effects, survival estimate, tumor spread around the plexus, clotting and blood thinner, planned surgery or endoscopy, patient's goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: metastatic pancreatic cancer; NCCN: adult cancer pain
- <sub>`anesth-078`, checked by an AI acting as a specialist</sub>

**Offer a nerve block or implanted spinal pump when cancer pain defies opioids?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Change opioid or add other drugs / Nerve-destroying block / Implanted spinal drug pump / Palliative radiation
- *It depends on:* pain site and type, opioid side effects, expected survival, infection or anticoagulant use, spine disease, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: adult cancer pain; International Neuromodulation Society: intrathecal drug delivery for cancer pain
- *Documents:* [The Polyanalgesic Consensus Conference (PACC)®: Updates on Clinical Pharmacology and…](https://doi.org/10.1016/j.neurom.2024.08.006) (2025)
- *Also faced in:* [Geriatrics and palliative care](geriatrics-and-palliative-care.md)
- <sub>`anesth-002`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Cesarean anesthesia</b> (9)</summary>

**Keep the mother awake or use general anesthesia for planned accreta surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Spinal and epidural for the whole operation / Awake for birth, then general anesthesia / General anesthesia from the start
- *It depends on:* depth and spread of placenta on scan, planned hysterectomy, expected blood loss, airway risk, clotting, mother's wish to be awake
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG/SMFM: placenta accreta spectrum
- <sub>`anesth-079`, checked by an AI acting as a specialist</sub>

**Repeat the spinal, place an epidural or go to sleep when a spinal for cesarean fails?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat a reduced spinal dose / Epidural or combined technique with small steps / General anesthesia
- *It depends on:* urgency for mother and baby, block level reached and time since dose, whether surgery has begun, airway difficulty, first dose given, mother's wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASA: obstetric anesthesia
- <sub>`anesth-080`, checked by an AI acting as a specialist</sub>

**Use the epidural, a spinal or general anesthesia for an emergency cesarean?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Top up the epidural / Single-shot spinal / General anesthesia
- *It depends on:* minutes available for the baby, how well the epidural works, airway and stomach risk, bleeding, platelets or anticoagulant, mother's wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASA: obstetric anesthesia; ACOG: obstetric analgesia and anesthesia
- <sub>`anesth-003`, checked by an AI acting as a specialist</sub>

**Which anesthetic for removing a stuck placenta in a bleeding mother?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Top up the epidural / New spinal after resuscitation / Light sedation with uterus-relaxing drug / General anesthesia
- *It depends on:* blood loss and blood pressure, working epidural, time since food, tight uterus trapping the placenta, clotting, airway risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASA: obstetric anesthesia
- <sub>`anesth-081`, checked by an AI acting as a specialist</sub>

**Wake the mother or carry on when intubation fails at cesarean?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Wake and use a spinal or awake intubation / Continue with a supraglottic airway / Open a front-of-neck airway
- *It depends on:* oxygen level and mask ventilation, baby's or mother's life at risk, supraglottic airway seal, stomach contents, obesity, surgery already begun
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASA: difficult airway management; Canadian Airway Focus Group: difficult airway management
- *Documents:* [2022 American Society of Anesthesiologists Practice Guidelines for Management of the Difficult…](https://doi.org/10.1097/aln.0000000000004002) (2022); [Canadian Airway Focus Group updated consensus-based recommendations for management of the…](https://doi.org/10.1007/s12630-021-02007-0) (2021)
- <sub>`anesth-082`, checked by an AI acting as a specialist</sub>

**Which drug to blunt the blood pressure surge at intubation in severe preeclampsia?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Labetalol or esmolol / Short-acting opioid with newborn team ready / Nitroglycerin or nicardipine / Use a spinal instead
- *It depends on:* current blood pressure, heart rate and asthma, magnesium running, minutes available, baby's prematurity, platelet count and airway swelling
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: gestational hypertension and preeclampsia
- <sub>`anesth-083`, checked by an AI acting as a specialist</sub>

**Which plan to prevent low blood pressure after a spinal for cesarean?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Phenylephrine infusion with fluid / Norepinephrine infusion with fluid / Treat falls with bolus doses
- *It depends on:* heart rate, preeclampsia, heart disease, usual blood pressure, drug pumps available, baby's condition
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASA: quality metrics in obstetric anesthesia
- *Documents:* [Statement on quality metrics](https://asahq.org/standards-and-practice-parameters/statement-on-quality-metrics)
- <sub>`anesth-084`, checked by an AI acting as a specialist</sub>

**Convert to general anesthesia when the mother feels pain during cesarean?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Pause and dose the epidural / Intravenous pain relief / General anesthesia
- *It depends on:* pain or pressure, block level, before or after delivery, working epidural catheter, airway risk, mother's choice
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ASA: pain during cesarean delivery
- <sub>`anesth-004`, checked by an AI acting as a specialist</sub>

**How closely to watch breathing after spinal morphine for cesarean?**

- *When:* Hand over and follow up · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Standard checks for a healthy mother / Frequent breathing checks / Continuous oxygen or carbon dioxide monitoring
- *It depends on:* morphine dose, sleep apnea, body weight, magnesium or other sedatives, extra opioids given, heart or lung disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Society for Obstetric Anesthesia and Perinatology: monitoring after neuraxial morphine
- *Documents:* [Society for Obstetric Anesthesia and Perinatology Consensus Statement: Monitoring…](https://doi.org/10.1213/ane.0000000000004195) (2019)
- <sub>`anesth-085`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Children's anesthesia</b> (13)</summary>

**Delay a long elective operation in a child under three because of brain development concerns?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Go ahead on schedule / Combine procedures in one anesthetic / Delay until older / Use regional or no anesthesia
- *It depends on:* harm from waiting, expected anesthesia length, repeat anesthetics planned, age, option to combine procedures, parents' wishes
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* FDA: anesthetic drug labels for young children
- <sub>`anesth-005`, checked by an AI acting as a specialist</sub>

**Do a young child's tonsil surgery at a surgery center or in a hospital?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Surgery center / Hospital day case / Hospital with overnight bed
- *It depends on:* age under three, sleep apnea severity, obesity, bleeding or heart disease, recent cold, distance from home and child-trained staff
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Society for Ambulatory Anesthesia: pediatric ambulatory tonsillectomy; AAO-HNS: tonsillectomy in children
- *Documents:* [Care of the Pediatric Patient for Ambulatory Tonsillectomy With or Without Adenoidectomy:…](https://urmcpublic-lb1.urmc.rochester.edu/MediaLibraries/URMCMedia/Anesthesiology/documents/Care-of-the-Pediatric-Patient-for-Ambulatory-Tonsillectomy-With-or-Without-Adenoidectomy-The-Society-for-Ambulatory-Anesthesia-Position-Statement-1.pdf) (2024); [Clinical Practice Guideline: Tonsillectomy in Children (Update)](https://doi.org/10.1177/0194599818801757) (2019)
- <sub>`anesth-086`, checked by an AI acting as a specialist</sub>

**Postpone elective surgery in a child with a cold?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Proceed as planned / Proceed with a mask or supraglottic airway / Postpone a few weeks
- *It depends on:* wet cough or thick nasal discharge, fever, age, asthma or prematurity, smoke at home, airway surgery or breathing tube needed
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* Local policy
- <sub>`anesth-006`, checked by an AI acting as a specialist</sub>

**Send a child with heart disease to a heart center for a non-heart operation?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Operate locally with cardiology advice / Transfer to a heart center / Repair the heart first
- *It depends on:* heart defect and repair stage, single ventricle or lung hypertension, heart function, oxygen level now, size and urgency of surgery, local skills
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: noncardiac procedures in children with congenital heart disease
- *Documents:* [Perioperative Considerations for Pediatric Patients With Congenital Heart Disease Presenting…](https://doi.org/10.1161/hcq.0000000000000113) (2023)
- <sub>`anesth-087`, checked by an AI acting as a specialist</sub>

**Avoid gas and succinylcholine in a weak or late-walking boy with no diagnosis?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Intravenous anesthetic with no triggers / Short gas induction, then change over / Delay for a blood test and neurology review
- *It depends on:* age walked and calf size, creatine kinase, family history, urgency, difficult vein access, airway emergency risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: succinylcholine label; Society for Pediatric Anesthesia: ambulatory surgery case guide
- *Documents:* [Ambulatory Surgery SPA Case Guide](https://www2.pedsanesthesia.org/case-guides/Ambulatory_Surgery_SPA_Case_Guide_42225.pdf)
- <sub>`anesth-088`, checked by an AI acting as a specialist</sub>

**Go ahead when an older child refuses anesthesia but the parents agree?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Pause, explain and renegotiate / Offer agreed sedation / Postpone and prepare / Proceed with least restraint if delay is harmful
- *It depends on:* age and maturity, reason for refusal, urgency, long-term illness and past procedures, safe way to give sedation, parent and child agreement possible
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAP: informed consent and assent
- *Documents:* [Informed Consent in Decision-Making in Pediatric Practice](https://doi.org/10.1542/peds.2016-1485) (2016)
- <sub>`anesth-089`, checked by an AI acting as a specialist</sub>

**Use an awake spinal or general anesthesia for a young baby's hernia repair?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* General anesthesia with a block / Awake spinal / Delay until older
- *It depends on:* weeks at birth and current age, expected length of surgery, one or both sides, lung disease, spine problem, trained operator
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Anesthesia Patient Safety Foundation: postoperative apnea in former preterm infants; FDA: anesthetic drug labels for young children
- *Documents:* [Postoperative Apnea and Former Preterm Infant: Evolving Evidence for Management](https://www.apsf.org/article/postoperative-apnea-and-former-preterm-infant-evolving-evidence-for-management/) (2025)
- <sub>`anesth-090`, checked by an AI acting as a specialist</sub>

**Which way to calm a frightened child before anesthesia?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Distraction and preparation / Parent present at induction / Midazolam / Dexmedetomidine or ketamine by nose or mouth
- *It depends on:* age and development, past bad induction, autism or behavior needs, sleep apnea or airway problem, minutes available, parent able to help
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: child life services
- <sub>`anesth-091`, checked by an AI acting as a specialist</sub>

**Let a parent stay with the child until asleep?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Parent stays with a staff guide / Give a calming drug instead / Use play or video with staff
- *It depends on:* child's age and fear, parent's calm, airway risk, room rules, past experience, full stomach
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SPA: pediatric anesthesia
- <sub>`anesth-315`, draft</sub>

**Give a sedative to a child who wakes screaming and thrashing after anesthesia?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Comfort with a parent and wait / Treat pain first / Small dose of propofol or dexmedetomidine
- *It depends on:* pain likely or block working, eye contact and recognition of parent, oxygen level, minutes since waking, danger to wound or lines, blood sugar
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`anesth-092`, checked by an AI acting as a specialist</sub>

**Give succinylcholine to a child in laryngospasm when mask pressure is not working?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue pressure and clear the airway / Deepen with propofol / Succinylcholine and intubate
- *It depends on:* oxygen trend, any air movement, IV access, heart rate, depth of anesthesia, muscle disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Society for Pediatric Anesthesia: critical event checklists
- <sub>`anesth-007`, checked by an AI acting as a specialist</sub>

**Keep a former preterm baby overnight after minor surgery to watch for breathing pauses?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home after a longer recovery stay / Overnight monitored bed / Delay surgery until older
- *It depends on:* weeks at birth, age counted from conception, anemia, breathing pauses at home, opioid or general anesthesia used, other illness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Anesthesia Patient Safety Foundation: postoperative apnea in former preterm infants
- *Documents:* [Postoperative Apnea and Former Preterm Infant: Evolving Evidence for Management](https://www.apsf.org/article/postoperative-apnea-and-former-preterm-infant-evolving-evidence-for-management/) (2025)
- <sub>`anesth-093`, checked by an AI acting as a specialist</sub>

**Which pain drug for a child going home after tonsil surgery?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Acetaminophen and ibuprofen on schedule / Add a small supply of an opioid other than codeine or tramadol / Admit overnight if opioids are needed
- *It depends on:* age, sleep apnea severity, obesity, bleeding concern, kidney function and drinking, parents' ability to watch breathing
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: codeine and tramadol labels; Society for Pediatric Anesthesia: perioperative opioids in children
- *Documents:* [The Society for Pediatric Anesthesia recommendations for the use of opioids in children during…](https://doi.org/10.1111/pan.13639) (2019); [Care of the Pediatric Patient for Ambulatory Tonsillectomy With or Without Adenoidectomy:…](https://urmcpublic-lb1.urmc.rochester.edu/MediaLibraries/URMCMedia/Anesthesiology/documents/Care-of-the-Pediatric-Patient-for-Ambulatory-Tonsillectomy-With-or-Without-Adenoidectomy-The-Society-for-Ambulatory-Anesthesia-Position-Statement-1.pdf) (2024); [Clinical Practice Guideline: Tonsillectomy in Children (Update)](https://doi.org/10.1177/0194599818801757) (2019); [Opioid Prescribing for Acute Pain Management in Children and Adolescents in Outpatient…](https://doi.org/10.1542/peds.2024-068752) (2024)
- *Also faced in:* [Medication safety and care transitions](medication-safety-and-care-transitions.md)
- <sub>`anesth-094`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Complex regional pain</b> (4)</summary>

**Treat a swollen, painful limb after injury as complex regional pain syndrome?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Start early rehabilitation and pain drugs / Rule out clot, infection or fracture problem first / Refer to a pain specialist
- *It depends on:* pain out of proportion, temperature and color difference, swelling or sweating, movement loss, clot or infection signs, weeks since injury
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* Reflex Sympathetic Dystrophy Syndrome Association: complex regional pain syndrome
- *Documents:* [Complex Regional Pain Syndrome: Practical Diagnostic and Treatment Guidelines, 5th Edition](https://doi.org/10.1093/pm/pnac046) (2022)
- *Also faced in:* [Rehabilitation medicine](rehabilitation-medicine.md)
- <sub>`anesth-008`, checked by an AI acting as a specialist</sub>

**Add a steroid or a bone drug to rehabilitation in early complex regional pain?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Rehabilitation with simple pain drugs / Short steroid course / Bisphosphonate / Nerve pain drug
- *It depends on:* weeks since onset, warm and swollen limb, kidney function and calcium, planned dental work, diabetes, able to take part in therapy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Reflex Sympathetic Dystrophy Syndrome Association: complex regional pain syndrome
- *Documents:* [Complex Regional Pain Syndrome: Practical Diagnostic and Treatment Guidelines, 5th Edition](https://doi.org/10.1093/pm/pnac046) (2022)
- <sub>`anesth-095`, checked by an AI acting as a specialist</sub>

**Offer nerve stimulation when complex regional pain limits life despite rehabilitation and blocks?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue rehabilitation and psychological care / Spinal cord stimulator trial / Dorsal root ganglion stimulator trial / Repeat sympathetic block
- *It depends on:* months of therapy completed, one limb or spreading, depression or untreated distress, infection or bleeding risk, response to blocks, MRI needs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Reflex Sympathetic Dystrophy Syndrome Association: complex regional pain syndrome; American Society of Pain and Neuroscience: dorsal root ganglion stimulation
- *Documents:* [Complex Regional Pain Syndrome: Practical Diagnostic and Treatment Guidelines, 5th Edition](https://doi.org/10.1093/pm/pnac046) (2022); [Best Practices for Dorsal Root Ganglion Stimulation for Chronic Pain: Guidelines from the…](https://doi.org/10.2147/jpr.s364370) (2023)
- <sub>`anesth-096`, checked by an AI acting as a specialist</sub>

**Treat a child's complex regional pain with intensive therapy alone or add drugs or blocks?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Exercise therapy with cognitive behavioral therapy / Day or inpatient rehabilitation program / Add a drug for sleep or nerve pain / Nerve block to allow therapy
- *It depends on:* school days missed, able to bear weight, anxiety and family stress, sleep, past therapy tried, fracture or arthritis ruled out
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Reflex Sympathetic Dystrophy Syndrome Association: complex regional pain syndrome
- *Documents:* [Complex Regional Pain Syndrome: Practical Diagnostic and Treatment Guidelines, 5th Edition](https://doi.org/10.1093/pm/pnac046) (2022)
- <sub>`anesth-097`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Day surgery follow-up</b> (1)</summary>

**Who calls a day-surgery patient the next day, and what if nobody answers?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Nurse call then emergency contact / Automated message with nurse backup / Anesthesia team call for block patients
- *It depends on:* operation, nerve block or catheter, living alone, language, sleep apnea, calls already tried
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASPAN: postdischarge follow-up; SAMBA: ambulatory anesthesia
- <sub>`anesth-299`, draft</sub>

</details>

<details>
<summary><b>Delirium after surgery</b> (5)</summary>

**Add a geriatric team or a structured prevention program for an older surgical patient?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Usual ward care with drug review / Nurse-led prevention program / Joint care with geriatrics from admission / Referral before planned surgery
- *It depends on:* cognitive screen, frailty, hearing and vision loss, emergency or planned surgery, number of drugs, family able to stay
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGS: postoperative delirium in older adults; ACS: geriatric surgery
- *Documents:* [The American Psychiatric Association Practice Guideline for the Prevention and Treatment of…](https://doi.org/10.1176/appi.ajp.25182013) (2025)
- <sub>`anesth-098`, checked by an AI acting as a specialist</sub>

**Choose spinal or general anesthesia for hip fracture surgery in an older adult?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* General anesthesia / Spinal with light or no sedation / Either, by patient choice
- *It depends on:* blood thinner use and timing, dementia or past delirium, heart valve narrowing, lung disease, ability to position, patient's wishes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASA: perioperative care of older adults; AAOS: hip fractures in older adults
- *Documents:* [2025 American Society of Anesthesiologists Practice Advisory for Perioperative Care of Older…](https://doi.org/10.1097/aln.0000000000005172) (2025)
- <sub>`anesth-010`, checked by an AI acting as a specialist</sub>

**Give an antipsychotic to an agitated, confused older adult in the recovery room?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Find and treat the cause and reorient / Small antipsychotic dose for safety / Treat withdrawal with a benzodiazepine
- *It depends on:* danger to self or lines, pain and full bladder, oxygen and carbon dioxide levels, drugs just given, alcohol or sedative dependence, heart rhythm interval
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AGS: postoperative delirium in older adults
- *Documents:* [The American Psychiatric Association Practice Guideline for the Prevention and Treatment of…](https://doi.org/10.1176/appi.ajp.25182013) (2025)
- <sub>`anesth-059`, checked by an AI acting as a specialist</sub>

**Give midazolam before surgery to an anxious older adult?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No sedative, with reassurance and family present / Smallest dose just before the procedure / Dexmedetomidine instead / Continue the usual home sedative only
- *It depends on:* age and dementia, past delirium, alcohol or long-term benzodiazepine use, sleep apnea, severity of anxiety, block or procedure awake
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGS: Beers Criteria; ASA: perioperative care of older adults
- *Documents:* [2025 American Society of Anesthesiologists Practice Advisory for Perioperative Care of Older…](https://doi.org/10.1097/aln.0000000000005172) (2025); [American Geriatrics Society 2023 updated AGS Beers Criteria® for potentially inappropriate…](https://doi.org/10.1111/jgs.18372) (2023)
- <sub>`anesth-099`, checked by an AI acting as a specialist</sub>

**Use dexmedetomidine during surgery to prevent delirium in an older adult?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Non-drug prevention alone / Non-drug prevention plus dexmedetomidine during surgery / Non-drug prevention plus a low dose overnight in a monitored bed
- *It depends on:* age, dementia or past delirium, heart rate and heart block, blood pressure, surgery type, frailty
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASA: perioperative care of older adults
- *Documents:* [2025 American Society of Anesthesiologists Practice Advisory for Perioperative Care of Older…](https://doi.org/10.1097/aln.0000000000005172) (2025)
- <sub>`anesth-009`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Difficult airway</b> (14)</summary>

**Give open oxygen with sedation, or secure the airway, for face or neck surgery with cautery?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Sedation on room air or lowest oxygen / Supraglottic airway or tube / Local anesthesia alone
- *It depends on:* oxygen need, distance of cautery from the airway, sedation depth, sleep apnea, alcohol skin prep, surgeon's agreement
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASA: operating room fires; Anesthesia Patient Safety Foundation: surgical fire prevention
- <sub>`anesth-100`, checked by an AI acting as a specialist</sub>

**Remove a breathing tube when no carbon dioxide trace appears after intubation?**

- *When:* Diagnose · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Remove tube and ventilate by mask / Look again at once with video laryngoscope / Bypass the circuit and ventilate by hand
- *It depends on:* carbon dioxide waveform, view at intubation, oxygen trend, chest rise and sounds, pulse present, circuit or sensor fault
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASA: basic anesthetic monitoring; Anesthesia Patient Safety Foundation: unrecognized esophageal intubation
- <sub>`anesth-011`, checked by an AI acting as a specialist</sub>

**Will this patient be hard to intubate or hard to ventilate by mask?**

- *When:* Risk and prognosis · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Routine induction / Video laryngoscope first with help present / Awake intubation / Avoid general anesthesia
- *It depends on:* past airway records or imaging, mouth opening and jaw movement, neck mobility size and radiation, beard missing teeth or sleep apnea, aspiration risk, low oxygen reserve
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ASA: difficult airway management
- *Documents:* [2022 American Society of Anesthesiologists Practice Guidelines for Management of the Difficult…](https://doi.org/10.1097/aln.0000000000004002) (2022); [Canadian Airway Focus Group updated consensus-based recommendations for management of the…](https://doi.org/10.1007/s12630-021-02008-z) (2021)
- <sub>`anesth-012`, checked by an AI acting as a specialist</sub>

**Anesthetize a baby with a very small jaw here, or transfer to a children's hospital?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Transfer to a children's hospital / Go ahead with two senior staff and video laryngoscope / Go ahead with a scope through a supraglottic airway
- *It depends on:* noisy breathing or oxygen dips, age and weight, past airway record, urgency, small scopes and trained staff on site, heart defect
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASA: difficult airway management; Canadian Airway Focus Group: difficult airway management
- *Documents:* [Canadian Airway Focus Group updated consensus-based recommendations for management of the…](https://doi.org/10.1007/s12630-021-02008-z) (2021)
- <sub>`anesth-101`, checked by an AI acting as a specialist</sub>

**Intubate awake or asleep when the neck is unstable?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Asleep with video laryngoscope and neck held still / Awake with flexible scope / Asleep with flexible scope
- *It depends on:* level and type of injury, arm or leg weakness, collar or halo, cooperation, stomach contents, surgeon's need to test movement after
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASA: difficult airway management
- *Documents:* [2022 American Society of Anesthesiologists Practice Guidelines for Management of the Difficult…](https://doi.org/10.1097/aln.0000000000004002) (2022); [Canadian Airway Focus Group updated consensus-based recommendations for management of the…](https://doi.org/10.1007/s12630-021-02008-z) (2021)
- <sub>`anesth-102`, checked by an AI acting as a specialist</sub>

**Secure the airway awake, asleep or through the neck when a tumor or infection narrows it?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Awake flexible or video intubation / Awake tracheostomy / Induction with surgeon ready to cut
- *It depends on:* noisy breathing and ability to lie flat, scope and CT findings, level of narrowing, oxygen reserve, cooperation, surgeon ready at bedside
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASA: difficult airway management
- *Documents:* [2022 American Society of Anesthesiologists Practice Guidelines for Management of the Difficult…](https://doi.org/10.1097/aln.0000000000004002) (2022); [Canadian Airway Focus Group updated consensus-based recommendations for management of the…](https://doi.org/10.1007/s12630-021-02008-z) (2021)
- <sub>`anesth-013`, checked by an AI acting as a specialist</sub>

**Wake the patient, use a supraglottic airway or try again when intubation fails but oxygen holds?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Wake the patient / Place a supraglottic airway / One more attempt with a different technique / Planned neck airway
- *It depends on:* attempts so far, how well the mask works, urgency of surgery, aspiration risk, bleeding or swelling, relaxant reversal available
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Canadian Airway Focus Group: difficult airway management; ASA: difficult airway management
- *Documents:* [Canadian Airway Focus Group updated consensus-based recommendations for management of the…](https://doi.org/10.1007/s12630-021-02007-0) (2021)
- <sub>`anesth-103`, checked by an AI acting as a specialist</sub>

**What next when awake intubation fails?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stop and postpone / Add numbing and a second operator or device / Awake neck airway / Induce with a neck airway team ready
- *It depends on:* urgency of surgery, oxygen level, reason for failure, numbing dose left, ease of a neck airway, senior help
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Canadian Airway Focus Group: difficult airway management; ASA: difficult airway management
- *Documents:* [Canadian Airway Focus Group updated consensus-based recommendations for management of the…](https://doi.org/10.1007/s12630-021-02008-z) (2021)
- <sub>`anesth-104`, checked by an AI acting as a specialist</sub>

**Which airway plan for general anesthesia in severe obesity?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Video laryngoscope after head-up oxygen / Awake intubation / Regional anesthesia with an airway plan ready
- *It depends on:* neck size, sleep apnea, past airway record, oxygen level lying flat, reflux or recent GLP-1 drug, second skilled person
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Canadian Airway Focus Group: difficult airway management; ASA: difficult airway management
- *Documents:* [Canadian Airway Focus Group updated consensus-based recommendations for management of the…](https://doi.org/10.1007/s12630-021-02008-z) (2021)
- <sub>`anesth-105`, checked by an AI acting as a specialist</sub>

**Cut into the neck now when intubation and mask ventilation have both failed?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Open a front-of-neck airway now / One supraglottic attempt while preparing / Reverse paralysis and wake if oxygen holds
- *It depends on:* oxygen level and trend, carbon dioxide trace, attempts already made, supraglottic airway tried, muscle relaxant status, neck landmarks
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASA: difficult airway management; Canadian Airway Focus Group: difficult airway management
- *Documents:* [Canadian Airway Focus Group updated consensus-based recommendations for management of the…](https://doi.org/10.1007/s12630-021-02007-0) (2021)
- <sub>`anesth-014`, checked by an AI acting as a specialist</sub>

**Small tube, jet ventilation or high-flow oxygen for voice box surgery?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Small breathing tube / Jet ventilation / High-flow oxygen without a tube / On-and-off mask or tube breathing
- *It depends on:* narrowing and way out for air, laser use, length of surgery, obesity and lung disease, aspiration risk, team experience
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`anesth-106`, checked by an AI acting as a specialist</sub>

**Which sedation, if any, for awake intubation of a hard airway?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Numbing alone / Dexmedetomidine / Low-dose remifentanil / Small midazolam dose
- *It depends on:* noisy breathing or narrowing, oxygen reserve, anxiety and cooperation, aspiration risk, sleep apnea, heart rate and blood pressure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Canadian Airway Focus Group: difficult airway management; ASA: difficult airway management
- *Documents:* [Canadian Airway Focus Group updated consensus-based recommendations for management of the…](https://doi.org/10.1007/s12630-021-02008-z) (2021)
- <sub>`anesth-107`, checked by an AI acting as a specialist</sub>

**How to pass on a newly found difficult airway before discharge?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Explain, give a letter and add a chart alert / Add a medical alert bracelet or registry too / Verbal advice with a routine note only
- *It depends on:* what failed and what worked, mask ventilation ease, likely to be permanent or not, future surgery, language and literacy, electronic alert available
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* ASA: difficult airway management
- *Documents:* [2022 American Society of Anesthesiologists Practice Guidelines for Management of the Difficult…](https://doi.org/10.1097/aln.0000000000004002) (2022)
- <sub>`anesth-108`, checked by an AI acting as a specialist</sub>

**Take the tube out tonight after a difficult intubation, or keep it in?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Extubate fully awake / Extubate over an exchange catheter / Keep intubated in ICU / Tracheostomy
- *It depends on:* swelling and cuff leak, number of attempts, surgery near the airway, wakefulness and strength, oxygen need, skilled staff overnight
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASA: difficult airway management
- *Documents:* [2022 American Society of Anesthesiologists Practice Guidelines for Management of the Difficult…](https://doi.org/10.1097/aln.0000000000004002) (2022)
- <sub>`anesth-015`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Do-not-resuscitate orders</b> (2)</summary>

**Agree a time limit for life support before high-risk surgery in a frail adult?**

- *When:* Risk and prognosis · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Full support with no set limit / Time-limited trial with a review date / Surgery with agreed limits on ventilation or return to ICU / Comfort care without surgery
- *It depends on:* chance of death or long ventilation, outcomes the patient would not accept, frailty and cognition, surrogate named, urgency and aim of surgery, likely place of living afterward
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ACS: geriatric surgery; ASA: ethical guidelines on do-not-resuscitate orders
- <sub>`anesth-257`, draft</sub>

**Suspend a do-not-resuscitate order during surgery?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Keep the order in full / Suspend fully for a set time / Keep it with agreed exceptions
- *It depends on:* patient's goals, purpose of the operation, likely reversible events, surrogate and capacity, time limit wanted, recovery plan
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ASA: ethical guidelines on do-not-resuscitate orders; ACS: orders in the operating room
- <sub>`anesth-016`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Drawn-up drugs</b> (1)</summary>

**Use the emergency drugs drawn up earlier, or make fresh ones?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Use if labeled and in date / Discard and draw fresh / Use factory-filled syringes
- *It depends on:* time drawn up, labeled or not, drug type, stored closed or opened, moved between rooms, urgency
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* ISMP: safe use of medications in surgery; CDC: injection safety
- <sub>`anesth-290`, draft</sub>

</details>

<details>
<summary><b>General anesthesia</b> (14)</summary>

**Warm the patient before anesthesia starts, or only once surgery begins?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Warm in the operating room only / Forced-air warming before and during surgery / Add warmed fluid and a warmer room
- *It depends on:* expected length of surgery, age and low body weight, starting temperature, spinal or epidural planned, open body cavity or large fluid use, fever
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AORN: prevention of hypothermia
- <sub>`anesth-264`, draft</sub>

**Add a brain wave (EEG) monitor to this anesthetic, or rely on gas level and vital signs?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Gas level alarm and vital signs only / Add a processed EEG monitor / Add EEG and read the raw trace too
- *It depends on:* intravenous anesthesia, muscle relaxant used, past awareness, age and frailty, light anesthesia expected because of shock, forehead free for the sensor
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASA: intraoperative awareness and brain function monitoring; American Society for Enhanced Recovery: EEG neuromonitoring
- *Documents:* [American Society for Enhanced Recovery and Perioperative Quality Initiative Joint Consensus…](https://doi.org/10.1213/ane.0000000000004502) (2020)
- <sub>`anesth-260`, draft</sub>

**Avoid anesthetic gas in a patient with maternal Venezuelan ancestry?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Intravenous anesthesia / Regional anesthesia / Postpone for gene testing if safe / Gas only when no alternative exists
- *It depends on:* mother's family origin, gene test result, past anesthetics in the family, regional anesthesia possible, urgency, intravenous anesthesia supplies
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: volatile anesthetic safety update
- *Documents:* [General Anesthesia: Drug Information Update - Neurologic Complications Linked to Genetic…](https://pharmacy.wsu.edu/documents/2026/09/dic-newsletter-07-2026.pdf) (2026)
- <sub>`anesth-109`, checked by an AI acting as a specialist</sub>

**Keep a patient asleep with intravenous propofol or with gas?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Gas / Intravenous propofol with EEG monitor / Low-dose gas plus propofol
- *It depends on:* past severe nausea, malignant hyperthermia risk, reliable drip in view, EEG monitor, airway or nerve monitoring surgery, frailty
- *AI:* ● recommends. Today: early research
- *Guidance to check:* American Society for Enhanced Recovery: postoperative nausea and vomiting; American Society for Enhanced Recovery: EEG neuromonitoring
- *Documents:* [American Society for Enhanced Recovery and Perioperative Quality Initiative Joint Consensus…](https://doi.org/10.1213/ane.0000000000004502) (2020); [Fifth Consensus Guidelines for the Management of Postoperative Nausea and Vomiting: Executive…](https://doi.org/10.1213/ane.0000000000007816) (2026)
- <sub>`anesth-110`, checked by an AI acting as a specialist</sub>

**Which anesthetic plan for an adult with myotonic dystrophy or another inherited muscle disease?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Regional anesthesia / Intravenous anesthesia without succinylcholine / Gas briefly, without succinylcholine / Defer to a specialist center
- *It depends on:* exact diagnosis, heart rhythm and pump function, breathing and swallowing strength, urgency, regional possible, ICU bed
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* MHAUS: muscle diseases and anesthesia; Myotonic Dystrophy Foundation: anesthesia
- *Documents:* [Consensus-based care recommendations for adults with myotonic dystrophy type 1](https://doi.org/10.1212/cpj.0000000000000531) (2018)
- <sub>`anesth-111`, checked by an AI acting as a specialist</sub>

**Which induction drug suits a patient in shock who needs emergency surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Ketamine / Etomidate / Reduced propofol with a vasopressor running / Resuscitate first, then induce
- *It depends on:* blood pressure and shock index, cause of shock, heart function, consciousness, resuscitation so far, brain injury
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCCM: rapid sequence intubation
- *Documents:* [Society of Critical Care Medicine Clinical Practice Guidelines for Rapid Sequence Intubation…](https://doi.org/10.1097/ccm.0000000000006000) (2023)
- <sub>`anesth-017`, checked by an AI acting as a specialist</sub>

**Leave out nitrous oxide for this patient?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Leave it out / Use it only briefly at induction / Use it as part of the anesthetic
- *It depends on:* gas bubble in the eye, trapped air or blocked bowel, vitamin B12 lack, past nausea, high lung pressure, early pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`anesth-112`, checked by an AI acting as a specialist</sub>

**Lighten or deepen the anesthetic when the EEG monitor and vital signs disagree?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Deepen the anesthetic / Lighten the anesthetic / Treat pain instead / Check the signal and drug delivery first
- *It depends on:* raw and processed EEG, anesthetic concentration, blood pressure and heart rate, surgical stimulus, muscle relaxant level, age
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ASA: intraoperative awareness and brain function monitoring; American Society for Enhanced Recovery: EEG neuromonitoring
- *Documents:* [American Society for Enhanced Recovery and Perioperative Quality Initiative Joint Consensus…](https://doi.org/10.1213/ane.0000000000004502) (2020)
- <sub>`anesth-018`, checked by an AI acting as a specialist</sub>

**Which induction drug for electroconvulsive therapy when seizures become too short?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Lower dose with added short opioid / Methohexital / Ketamine or etomidate / Raise the electrical dose instead
- *It depends on:* seizure length and quality, current drug and dose, heart disease, blood pressure, seizure-blocking drugs, past waking problems
- *AI:* ● recommends. Today: early research
- *Guidance to check:* APA: electroconvulsive therapy
- <sub>`anesth-113`, checked by an AI acting as a specialist</sub>

**Which ventilator pressure plan for a long keyhole operation in an adult with obesity?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Small breaths with standard base pressure / Raise the base pressure stepwise / Brief lung opening, then higher base pressure / Ask for less belly gas or less tilt
- *It depends on:* body mass index, oxygen level, head-down position and belly gas pressure, driving pressure, blood pressure, trapped air or lung disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Lung-protective ventilation for the surgical patient: international expert panel-based…](https://doi.org/10.1016/j.bja.2019.08.017) (2019)
- <sub>`anesth-261`, draft</sub>

**Lower the fresh gas flow for this stage of the anesthetic?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Lower the flow / Keep a higher flow / Switch to intravenous anesthesia
- *It depends on:* stage of the case, gas used, absorbent type, inspired oxygen, circuit leak, length of surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASA: environmental sustainability in anesthesia
- <sub>`anesth-312`, draft</sub>

**Order nerve tests now or wait for arm weakness noticed after surgery?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Recheck in days with advice / Urgent scan for clot or compression / Neurology review and later nerve tests
- *It depends on:* severity and spread, numbness only or weakness, position and tourniquet time, nerve block used, swelling or blood collection, diabetes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASA: perioperative peripheral nerve injury
- <sub>`anesth-114`, checked by an AI acting as a specialist</sub>

**Which step first when the oxygen level drops in the middle of an operation under general anesthesia?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Full oxygen, hand ventilation and circuit check / Pull back, suction or replace the tube / Treat wheeze or reopen collapsed lung / Drain trapped chest air or treat a lung clot
- *It depends on:* carbon dioxide trace, airway pressure, breath sounds or lung ultrasound, tube depth after a position change, gas supply and circuit, blood pressure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`anesth-262`, draft</sub>

**What to do when a patient reports being awake during surgery?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Interview, explain and refer for psychological care now / Interview and repeat contact in days / Explain expected recall after planned sedation
- *It depends on:* what was heard or felt, pain or paralysis, distress and sleep, anesthetic record, dream or sedation explanation, past trauma
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ASA: intraoperative awareness and brain function monitoring
- <sub>`anesth-115`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Headache and pelvic pain blocks</b> (3)</summary>

**Inject a tender abdominal wall spot, or order more scans, for long-standing belly pain?**

- *When:* Diagnose · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Test injection with local anesthetic / Ultrasound for hernia / CT or endoscopy first / Explain and stop testing
- *It depends on:* pain worse on tensing the muscles, fingertip-sized spot, past surgery or scar, weight loss or bleeding, normal tests so far, hernia signs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`anesth-116`, checked by an AI acting as a specialist</sub>

**Offer a nerve block, ablation or stimulator for pain at the back of the head?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Nerve block with local anesthetic / Pulsed heat treatment / Peripheral nerve stimulator / Treat as migraine or neck pain first
- *It depends on:* shooting pain with scalp tenderness, relief from a test block, neck joint pain, migraine or cluster features, blood thinner use, skull surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASRA: corticosteroids in nerve blocks; North American Neuromodulation Society: peripheral nerve stimulation
- *Documents:* [Use of corticosteroids for adult chronic pain interventions: sympathetic and peripheral nerve…](https://doi.org/10.1136/rapm-2024-105593) (2026); [Evidence-Based Clinical Practice Guidelines on Implantable Peripheral Nerve Stimulation for…](https://doi.org/10.1016/j.neurom.2026.09.002) (2026)
- <sub>`anesth-117`, checked by an AI acting as a specialist</sub>

**Start with a multidisciplinary program or nerve blocks for chronic pelvic pain?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Pelvic floor therapy with psychological care / Trigger point or pudendal nerve block / Nerve pain drug / Gynecology, urology or bowel specialist review
- *It depends on:* pelvic floor tenderness, bladder or bowel symptoms, past trauma and mood, endometriosis findings, nerve-type pain on sitting, opioid use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: chronic pelvic pain
- *Documents:* [Chronic Pelvic Pain: ACOG Practice Bulletin, Number 218](https://doi.org/10.1097/aog.0000000000003716) (2020); [Guideline No. 445: Management of Chronic Pelvic Pain](https://doi.org/10.1016/j.jogc.2023.102283) (2024)
- <sub>`anesth-118`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Heart problems during surgery</b> (1)</summary>

**Which step first when new ST changes appear on the monitor during noncardiac surgery?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Correct pressure, heart rate and anemia / Add a 12-lead ECG, echo and troponin while treating / Shorten or stop surgery and call cardiology / Urgent angiography
- *It depends on:* blood pressure, heart rate and rhythm, hemoglobin and bleeding, coronary disease or recent stent, new wall motion change on echo, stage of surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ACC: perioperative cardiovascular management for noncardiac surgery
- *Documents:* [2026 AHA/ACC/ACS/ASNC/HRS/SCA/SCCT/SCMR/SVM Guideline for Perioperative Cardiovascular…](https://doi.org/10.1161/cir.0000000000001472) (2026)
- <sub>`anesth-263`, draft</sub>

</details>

<details>
<summary><b>Heart surgery anesthesia</b> (11)</summary>

**Go ahead with urgent heart surgery soon after a direct oral anticoagulant dose?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Wait for the drug to clear / Measure a level, then decide / Give idarucizumab for dabigatran, then operate / Operate now with clotting factor concentrate ready
- *It depends on:* time since last dose, drug and dose, drug level, kidney and liver function, how long the heart problem can wait, planned bypass
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCA/STS: direct oral anticoagulants in cardiac surgery
- *Documents:* [Management of Direct Oral Anticoagulants in Adult Patients Undergoing Cardiac Surgery: A Joint…](https://doi.org/10.1213/ane.0000000000007868) (2026)
- <sub>`anesth-119`, checked by an AI acting as a specialist</sub>

**Add a chest wall block to pain drugs for heart surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Pain drugs alone / Chest wall block, single shot / Chest wall catheter / Wound infiltration by the surgeon
- *It depends on:* breastbone or side cut, planned early tube removal, anticoagulation, opioid tolerance or sleep apnea, kidney function limiting anti-inflammatory drugs, adult or child
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASA: local and regional analgesia for cardiothoracic surgery; SCA: pain management after cardiac surgery
- *Documents:* [Practice Advisory for Postoperative Pain Management of Cardiac Surgical Patients: Executive…](https://doi.org/10.1053/j.jvca.2024.10.015) (2025); [2026 American Society of Anesthesiologists Practice Guideline on Perioperative Pain Management…](https://doi.org/10.1097/aln.0000000000005790) (2026)
- <sub>`anesth-120`, checked by an AI acting as a specialist</sub>

**Add drugs or a mechanical pump when the heart fails to come off bypass?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Return to bypass and add inotropes or inhaled lung-vessel dilator / Balloon pump / Temporary heart pump or heart-lung support / Surgical revision
- *It depends on:* echo view of both ventricles, filling pressures and cardiac output, rhythm and pacing, graft or valve problem, drug doses already running, lactate trend
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* STS/AATS/ELSO: heart-lung support after heart surgery; ISHLT/HFSA: acute mechanical circulatory support
- *Documents:* [EACTS/STS/AATS Guidelines on Temporary Mechanical Circulatory Support in Adult Cardiac Surgery](https://doi.org/10.1016/j.athoracsur.2025.09.005) (2026)
- <sub>`anesth-061`, checked by an AI acting as a specialist</sub>

**Use light sedation or general anesthesia for a transcatheter aortic valve?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Light sedation with local anesthetic / General anesthesia / Sedation with full setup to convert
- *It depends on:* access through leg or elsewhere, breathlessness lying flat, airway and sleep apnea risk, need for echo in the gullet, cognition and cooperation, lung disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC: transcatheter aortic valve replacement decision pathway
- <sub>`anesth-121`, checked by an AI acting as a specialist</sub>

**Which anticoagulant for bypass when a patient has heparin-induced thrombocytopenia?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Delay until antibodies clear, then heparin / Bivalirudin / Heparin after plasma exchange or with a platelet blocker
- *It depends on:* antibody and functional test results, days since diagnosis, urgency of surgery, kidney and liver function, clot already present, perfusion team experience
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* STS: anticoagulation during cardiopulmonary bypass; ASH: heparin-induced thrombocytopenia
- *Documents:* [STS/SCA/AmSECT Clinical Practice Guidelines: Anticoagulation during Cardiopulmonary Bypass](https://pmc.ncbi.nlm.nih.gov/articles/PMC5850589) (2018)
- <sub>`anesth-060`, checked by an AI acting as a specialist</sub>

**Which drug comes next for low blood pressure after bypass that defies norepinephrine?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Add vasopressin / Methylene blue or hydroxocobalamin / Angiotensin II / Treat a heart or bleeding cause instead
- *It depends on:* cardiac output and vascular resistance, vasopressor doses, echo of heart function, serotonin-acting drugs or red cell enzyme deficiency, kidney function, bleeding
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: angiotensin II label; FDA: methylene blue label
- <sub>`anesth-062`, checked by an AI acting as a specialist</sub>

**Which step first when lung artery pressure surges and the right heart fails under anesthesia?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Correct oxygen, carbon dioxide and depth / Inhaled nitric oxide or prostacyclin / Vasopressor plus inotrope / Heart-lung support
- *It depends on:* oxygen and carbon dioxide levels, blood pressure against lung pressure, right heart on echo, light anesthesia or pain, home lung pressure drugs, child or adult
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ATS: pediatric pulmonary hypertension; Society for Pediatric Anesthesia: critical event checklists
- *Documents:* [Evaluation and Management of Pulmonary Hypertension in Noncardiac Surgery: A Scientific…](https://doi.org/10.1161/cir.0000000000001136) (2023)
- <sub>`anesth-122`, checked by an AI acting as a specialist</sub>

**Which step when full-dose heparin does not reach the clotting time needed for bypass?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Give more heparin / Give antithrombin concentrate / Give plasma / Change to bivalirudin
- *It depends on:* clotting time after each dose, heparin level, recent heparin use, antithrombin level, platelet count and heparin antibody risk, urgency
- *AI:* ● recommends. Today: early research
- *Guidance to check:* STS: patient blood management; STS: anticoagulation during cardiopulmonary bypass
- *Documents:* [STS/SCA/AmSECT/SABM Update to the Clinical Practice Guidelines on Patient Blood Management](https://doi.org/10.1182/ject-2100053) (2021); [STS/SCA/AmSECT Clinical Practice Guidelines: Anticoagulation during Cardiopulmonary Bypass](https://pmc.ncbi.nlm.nih.gov/articles/PMC5850589) (2018)
- <sub>`anesth-123`, checked by an AI acting as a specialist</sub>

**Go back on bypass when blood pressure crashes during protamine?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stop protamine and support with vasopressor and fluid / Give epinephrine for severe allergy / Give heparin again and return to bypass / Inhaled nitric oxide for right heart failure
- *It depends on:* lung artery pressure, right heart view on echo, airway pressure and rash, amount of protamine given, past protamine insulin or fish allergy, response to first epinephrine
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* STS: anticoagulation during cardiopulmonary bypass
- *Documents:* [STS/SCA/AmSECT Clinical Practice Guidelines: Anticoagulation during Cardiopulmonary Bypass](https://pmc.ncbi.nlm.nih.gov/articles/PMC5850589) (2018)
- <sub>`anesth-124`, checked by an AI acting as a specialist</sub>

**Return to bypass for a valve leak or new wall motion problem on echo before the chest closes?**

- *When:* Monitor · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Accept and close / Raise blood pressure and rescan / Return to bypass and revise
- *It depends on:* leak size and direction, blood pressure and loading during the scan, wall motion and graft flow, planned repair type, extra bypass time tolerated, heart function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASE: intraoperative transesophageal echocardiography; ACC/AHA: valvular heart disease
- *Documents:* [Guidelines for the Use of Transesophageal Echocardiography to Assist with Surgical…](https://doi.org/10.1016/j.echo.2020.03.002) (2020)
- <sub>`anesth-125`, checked by an AI acting as a specialist</sub>

**Remove the breathing tube in the operating room, within hours, or next day after heart surgery?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Within hours in ICU / In the operating room / Keep ventilated until stable
- *It depends on:* bleeding rate, vasopressor and inotrope doses, temperature, lung disease, oxygen level, strength recovery and opioid dose
- *AI:* ● recommends. Today: early research
- *Guidance to check:* STS: enhanced recovery after cardiac surgery
- *Documents:* [Perioperative Care in Cardiac Surgery: A Joint Consensus Statement by the Enhanced Recovery…](https://doi.org/10.1016/j.athoracsur.2023.12.006) (2024)
- <sub>`anesth-126`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Implanted spinal pump</b> (1)</summary>

**Which refill date is safe for this implanted spinal drug pump?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Book well before the alarm date / Refill urgently this week / Arrange a local site while traveling
- *It depends on:* volume left, daily rate, alarm date, drug mix stability, travel or holidays, withdrawal risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* International Neuromodulation Society: intrathecal drug delivery
- <sub>`anesth-282`, draft</sub>

</details>

<details>
<summary><b>Labor pain relief</b> (12)</summary>

**Place a labor epidural in a mother with fever before antibiotics have started?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start antibiotics, then place it / Place it now / Avoid it and use intravenous pain relief
- *It depends on:* source of infection, blood pressure and heart rate, signs of sepsis, skin infection at the site, white cell count and platelets, urgency and cesarean risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASRA: infectious complications of regional anesthesia; ASA: obstetric anesthesia
- *Documents:* [ASRA Pain Medicine consensus practice infection control guidelines for regional anesthesia and…](https://doi.org/10.1136/rapm-2024-105651) (2025)
- <sub>`anesth-127`, checked by an AI acting as a specialist</sub>

**Place an epidural or spinal soon after a pregnant patient's heparin dose?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Go ahead now / Wait the full interval / Check a clotting test and decide / Use another method
- *It depends on:* heparin type and dose, hours since last dose, kidney function, platelet count, clot or bleeding history, risk of general anesthesia
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Society for Obstetric Anesthesia and Perinatology: neuraxial procedures with anticoagulants; ASRA: regional anesthesia with anticoagulants
- *Documents:* [Regional anesthesia in the patient receiving antithrombotic or thrombolytic therapy: American…](https://doi.org/10.1136/rapm-2024-105766) (2026)
- <sub>`anesth-128`, checked by an AI acting as a specialist</sub>

**Place a labor epidural in a mother with past spine fusion or marked scoliosis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Epidural below or above the fusion / Spinal dose or spinal catheter / Intravenous opioid or nitrous oxide instead
- *It depends on:* levels fused and hardware, scar and landmarks on ultrasound, nerve symptoms, airway and cesarean risk, seen in clinic before labor, mother's wishes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASA: obstetric anesthesia
- <sub>`anesth-129`, checked by an AI acting as a specialist</sub>

**Place a labor epidural in a patient with a low platelet count?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Place the epidural / Recheck the count and decide / Use intravenous pain relief instead
- *It depends on:* platelet count and trend, cause of the low count, bleeding history, blood thinner or aspirin use, airway and cesarean risk, liver enzymes and clotting tests
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Society for Obstetric Anesthesia and Perinatology: neuraxial procedures with low platelets
- *Documents:* [The Society for Obstetric Anesthesia and Perinatology Interdisciplinary Consensus Statement on…](https://doi.org/10.1213/ane.0000000000005355) (2021)
- *Also faced in:* [Hematology and transfusion](hematology-and-transfusion.md)
- <sub>`anesth-019`, checked by an AI acting as a specialist</sub>

**Which birth pain plan for a mother taking buprenorphine or methadone?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue the drug, early epidural and non-opioid drugs / Same plan with the dose split / Add a short-acting full opioid for breakthrough pain
- *It depends on:* drug and dose, last dose, early epidural possible, cesarean likely, past poor pain control, breastfeeding plans, relapse fears
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Society for Obstetric Anesthesia and Perinatology: pain management in pregnancy with opioid use disorder; ACOG: opioid use in pregnancy
- *Documents:* [Consensus Statement on Pain Management for Pregnant Patients with Opioid-Use Disorder from the…](https://doi.org/10.1213/ane.0000000000007237) (2025)
- <sub>`anesth-130`, checked by an AI acting as a specialist</sub>

**Which pain relief in labor when an epidural is unsafe or not wanted?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Nitrous oxide / Patient-controlled remifentanil / Other opioid by vein or muscle / Nerve block or non-drug support
- *It depends on:* reason epidural is ruled out, lung disease or sleep apnea, one-to-one nursing available, time to birth, opioid use or treatment, mother's wishes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: obstetric analgesia and anesthesia
- <sub>`anesth-131`, checked by an AI acting as a specialist</sub>

**Thread a spinal catheter or move to another level after an accidental dural puncture in labor?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Place the epidural at another level / Thread the catheter as a spinal / Stop and use intravenous pain relief
- *It depends on:* difficulty of placement, stage of labor, cesarean likelihood, airway and obesity, staff trained to manage a spinal catheter, risk of dosing error
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASA: obstetric anesthesia; ASRA: postdural puncture headache
- *Documents:* [Evidence-based clinical practice guidelines on postdural puncture headache: a consensus report…](https://doi.org/10.1136/rapm-2023-104817) (2024)
- <sub>`anesth-132`, checked by an AI acting as a specialist</sub>

**Which laboring patient gets the next epidural when one anesthesiologist is free?**

- *When:* Dose and deliver · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Patient at highest risk of urgent cesarean / Patient closest to birth / First to ask / Call a second anesthesiologist
- *It depends on:* labor progress, pain, chance of cesarean, hard airway or obesity, blood counts ready, other calls waiting
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SOAP: obstetric anesthesia care; ASA: obstetric anesthesia
- <sub>`anesth-272`, draft</sub>

**Go to emergency cesarean when the baby's heart slows soon after a spinal or epidural dose?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Correct pressure, position and oxytocin / Relax the uterus with a drug / Move to emergency cesarean
- *It depends on:* minutes since dose, uterus contracting without rest, mother's blood pressure, oxytocin running, baby's tracing before the dose, bleeding or cord problem
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: intrapartum fetal heart rate monitoring; ASA: obstetric anesthesia
- *Documents:* [ACOG Clinical Practice Guideline No. 10:Intrapartum Fetal Heart Rate Monitoring:…](https://doi.org/10.1097/aog.0000000000006049) (2025)
- <sub>`anesth-133`, checked by an AI acting as a specialist</sub>

**Intubate for breathlessness and weak hands soon after a labor epidural dose?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Support pressure and breathing with mask oxygen / Intubate now / Deliver the baby urgently while supporting
- *It depends on:* block height, voice and hand grip strength, oxygen level, blood pressure and heart rate, consciousness, fetal heart rate
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASA: obstetric anesthesia
- <sub>`anesth-021`, checked by an AI acting as a specialist</sub>

**Replace a labor epidural that is not working well, or adjust it?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Extra dose / Pull the catheter back slightly / Replace the epidural / Add a spinal dose
- *It depends on:* one-sided or patchy block, extra doses needed, catheter depth, labor progress, chance of cesarean, airway difficulty
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASA: obstetric anesthesia
- <sub>`anesth-020`, checked by an AI acting as a specialist</sub>

**Let this mother walk with a labor epidural in place?**

- *When:* Monitor · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Walk with a helper / Sit in a chair or change position in bed / Stay in bed and recheck
- *It depends on:* leg strength, numb feet, blood pressure on standing, baby's heart tracing, helper present, drug strength
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: labor pain relief; AWHONN: epidural care in labor
- <sub>`anesth-296`, draft</sub>

</details>

<details>
<summary><b>Long operation positioning</b> (1)</summary>

**Recheck and shift the head and arms now, or at the next set time?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Shift now / Check padding without moving / Wait for a safe pause in surgery
- *It depends on:* hours in position, body size, arm angle, face-down or steep tilt, low pressure, surgeon at a critical step
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASA: prevention of perioperative nerve injury
- *Documents:* [Practice Advisory for the Prevention of Perioperative Peripheral Neuropathies 2018](https://doi.org/10.1097/ALN.0000000000001937) (2018)
- <sub>`anesth-279`, draft</sub>

</details>

<details>
<summary><b>Long-term opioid treatment</b> (12)</summary>

**Prescribe naloxone to a patient taking long-term opioids?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Prescribe to all and teach the household / Prescribe only when risk markers are present / Give information on pharmacy supply only
- *It depends on:* daily opioid dose, benzodiazepine or gabapentinoid use, sleep apnea or lung disease, past overdose or substance use, others in the home, recent taper or release from custody
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: prescribing opioids for pain; VA/DoD: opioids in chronic pain
- *Documents:* [CDC Clinical Practice Guideline for Prescribing Opioids for Pain - United States, 2022](https://doi.org/10.15585/mmwr.rr7103a1) (2022); [VA/DoD Clinical Practice Guideline for the Use of Opioids in the Management of Chronic Pain](https://www.healthquality.va.gov/guidelines/Pain/cot/VADoDOpioidsCPG.pdf) (2022)
- <sub>`anesth-134`, checked by an AI acting as a specialist</sub>

**Act on a prescription database report that shows other opioid prescribers?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Call the other prescriber / Talk it through and change the plan / Correct a wrong name match
- *It depends on:* dates and amounts, name match, recent surgery or dental work, sedatives, patient's account, signs of addiction
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: prescribing opioids for pain
- *Documents:* [CDC Clinical Practice Guideline for Prescribing Opioids for Pain - United States, 2022](https://doi.org/10.15585/mmwr.rr7103a1) (2022)
- <sub>`anesth-308`, draft</sub>

**Is overdose likely enough to call a patient on long-term opioids in for team review now?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Routine visit with naloxone at home / Pharmacist or nurse call within days / Joint review by pain and addiction staff / Same-day assessment for sedation or suicide risk
- *It depends on:* daily dose and sedatives taken with it, substance use disorder, depression or other mental illness, sleep apnea or lung disease, kidney or liver disease, recent hospital or emergency visit
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* VA/DoD: opioids in chronic pain; CDC: prescribing opioids for pain
- *Documents:* [CDC Clinical Practice Guideline for Prescribing Opioids for Pain - United States, 2022](https://doi.org/10.15585/mmwr.rr7103a1) (2022); [Independent Validation in a Large Privately Insured Population of the Risk Index for Serious…](https://doi.org/10.1093/pm/pnaa026) (2020)
- <sub>`anesth-256`, draft</sub>

**Start methadone for chronic noncancer pain?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Choose buprenorphine instead / Start low after an ECG and recheck / Keep the present opioid and add non-drug care / Refer to a pain specialist
- *It depends on:* QT interval, interacting drugs, sleep apnea and sedatives, present opioid dose, prescriber's experience, reliable follow-up
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: prescribing opioids for pain; FDA: methadone label
- *Documents:* [CDC Clinical Practice Guideline for Prescribing Opioids for Pain - United States, 2022](https://doi.org/10.15585/mmwr.rr7103a1) (2022)
- <sub>`anesth-135`, checked by an AI acting as a specialist</sub>

**Replace an opioid prescription that a patient reports lost or stolen?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Replace a few days' supply / Wait until the due date with withdrawal treatment / See today and review the plan
- *It depends on:* first time or repeated, prescription database, withdrawal risk, police report, lockbox at home, next visit date
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* Local policy
- <sub>`anesth-316`, draft</sub>

**Continue opioids started by a doctor who has retired or left?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Short bridge while records are reviewed / Continue with a new plan / Start a slow agreed taper / Offer buprenorphine
- *It depends on:* dose and years of use, records available, benefit, sedatives, signs of addiction, days of supply left
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: prescribing opioids for pain; HHS: opioid tapering
- *Documents:* [CDC Clinical Practice Guideline for Prescribing Opioids for Pain - United States, 2022](https://doi.org/10.15585/mmwr.rr7103a1) (2022)
- <sub>`anesth-302`, draft</sub>

**Taper or continue long-term opioids when a patient becomes pregnant?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue at the lowest effective dose with a newborn care plan / Slow taper with obstetric team watching / Change to buprenorphine or methadone for opioid use disorder
- *It depends on:* weeks of pregnancy, dose and length of use, opioid use disorder, benefit for pain, other sedatives, patient's wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: opioid use in pregnancy; CDC: prescribing opioids for pain
- *Documents:* [CDC Clinical Practice Guideline for Prescribing Opioids for Pain - United States, 2022](https://doi.org/10.15585/mmwr.rr7103a1) (2022)
- <sub>`anesth-136`, checked by an AI acting as a specialist</sub>

**Switch a patient failing long-term opioids to buprenorphine?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Keep the current opioid and review / Switch to buprenorphine / Taper slowly / Treat opioid use disorder
- *It depends on:* pain and function, current opioid and dose, signs of opioid use disorder, withdrawal tolerance, sedatives or lung disease, patient agreement
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* VA/DoD: opioids in chronic pain; CDC: prescribing opioids for pain
- *Documents:* [CDC Clinical Practice Guideline for Prescribing Opioids for Pain - United States, 2022](https://doi.org/10.15585/mmwr.rr7103a1) (2022); [VA/DoD Clinical Practice Guideline for the Use of Opioids in the Management of Chronic Pain](https://www.healthquality.va.gov/guidelines/Pain/cot/VADoDOpioidsCPG.pdf) (2022)
- <sub>`anesth-022`, checked by an AI acting as a specialist</sub>

**Continue or taper an opioid and a benzodiazepine that a patient takes together?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue both with naloxone and close review / Taper the benzodiazepine slowly / Taper the opioid / Agree one plan with the other prescriber
- *It depends on:* doses of each, reason for each drug, sleep apnea or lung disease, age and falls, past withdrawal or seizures, prescribers involved
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASAM: benzodiazepine tapering; CDC: prescribing opioids for pain
- *Documents:* [CDC Clinical Practice Guideline for Prescribing Opioids for Pain - United States, 2022](https://doi.org/10.15585/mmwr.rr7103a1) (2022); [Joint Clinical Practice Guideline on Benzodiazepine Tapering: Considerations When Risks…](https://doi.org/10.1007/s11606-025-09499-2) (2025)
- *Also faced in:* [Psychiatry and addiction](psychiatry-and-addiction.md)
- <sub>`anesth-137`, checked by an AI acting as a specialist</sub>

**Lower the opioid when pain spreads and grows despite dose increases?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Search for new disease first / Lower the dose stepwise / Switch to buprenorphine or another opioid / Raise the dose once and review
- *It depends on:* widespread pain or touch sensitivity, dose rises and their effect, new disease on exam or imaging, withdrawal between doses, kidney function, addiction signs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: opioid pain medicine labels
- *Documents:* [FDA announces new safety label changes for opioid pain medicines](https://www.fda.gov/drugs/drug-alerts-and-statements/fda-announces-new-safety-label-changes-opioid-pain-medicines) (2023)
- <sub>`anesth-138`, checked by an AI acting as a specialist</sub>

**Pause, slow or reverse an opioid taper when pain or distress worsens?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Pause at this dose / Slow the taper / Return to the last tolerated dose / Switch to buprenorphine
- *It depends on:* speed and size of the last cut, withdrawal signs, suicidal thoughts, function, signs of opioid use disorder, use of street drugs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* VA/DoD: opioids in chronic pain; CDC: prescribing opioids for pain
- *Documents:* [CDC Clinical Practice Guideline for Prescribing Opioids for Pain - United States, 2022](https://doi.org/10.15585/mmwr.rr7103a1) (2022); [VA/DoD Clinical Practice Guideline for the Use of Opioids in the Management of Chronic Pain](https://www.healthquality.va.gov/guidelines/Pain/cot/VADoDOpioidsCPG.pdf) (2022)
- <sub>`anesth-139`, checked by an AI acting as a specialist</sub>

**Order a urine drug test at this opioid visit?**

- *When:* Monitor · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Test today with an explanation / Wait for the yearly test / Send a confirming test from the start
- *It depends on:* last test date, dose, sedatives, behavior change, past substance use, other prescribers
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: prescribing opioids for pain; VA/DoD: opioids for chronic pain
- *Documents:* [CDC Clinical Practice Guideline for Prescribing Opioids for Pain - United States, 2022](https://doi.org/10.15585/mmwr.rr7103a1) (2022)
- <sub>`anesth-307`, draft</sub>

</details>

<details>
<summary><b>Loose tooth</b> (1)</summary>

**Go ahead, secure or remove a loose tooth before anesthesia?**

- *When:* Risk and prognosis · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Go ahead with care and a tooth guard / Tie or secure it / Remove it first / Postpone for a dentist
- *It depends on:* how loose, child or adult, site, airway plan, urgency, patient consent
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* Local policy
- <sub>`anesth-294`, draft</sub>

</details>

<details>
<summary><b>Low blood pressure in surgery</b> (10)</summary>

**Place an arterial line before induction, after it, or rely on the arm cuff?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Arm cuff alone / Continuous finger cuff / Arterial line after induction / Arterial line before induction
- *It depends on:* heart failure or valve narrowing, shock now, expected blood loss, blood gas needs, arm size and cuff reliability, artery disease in the hand
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`anesth-140`, checked by an AI acting as a specialist</sub>

**Which cause should be treated first when a patient suddenly collapses during surgery?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Call for blood and surgical control / Stop gas or cement and treat embolism / Give epinephrine for severe allergy / Decompress the chest or treat a heart cause
- *It depends on:* fall in exhaled carbon dioxide, airway pressure, stage of surgery and drug just given, visible or hidden bleeding, rhythm, bedside echo
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: advanced cardiovascular life support; ASA: perioperative transesophageal echocardiography
- <sub>`anesth-023`, checked by an AI acting as a specialist</sub>

**Which first vasopressor for low blood pressure after induction in a patient who is not bleeding?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Phenylephrine / Ephedrine / Norepinephrine by peripheral vein / Lighten the anesthetic and give fluid first
- *It depends on:* heart rate, heart pumping function, valve narrowing, anesthetic depth, fluid status, vein access for infusion
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA/ACC: perioperative cardiovascular management for noncardiac surgery
- *Documents:* [2026 AHA/ACC/ACS/ASNC/HRS/SCA/SCCT/SCMR/SVM Guideline for Perioperative Cardiovascular…](https://doi.org/10.1161/cir.0000000000001472) (2026)
- <sub>`anesth-141`, checked by an AI acting as a specialist</sub>

**Which treatment for a suspected lung clot causing collapse in the middle of an operation?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Support with vasopressors and start heparin if bleeding allows / Clot-dissolving drug / Catheter or surgical clot removal / Heart-lung support first
- *It depends on:* echo view of the right heart, cardiac arrest or pulse, bleeding risk at the surgical site, time since clot-prevention drug, heart-lung support available, catheter team available
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: cardiopulmonary resuscitation and emergency cardiovascular care; CHEST: antithrombotic therapy for venous thromboembolism
- <sub>`anesth-142`, checked by an AI acting as a specialist</sub>

**Which blood pressure floor should trigger treatment during this operation?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Standard mean pressure floor / Higher floor near the patient's usual pressure / Lower target for a short time to limit bleeding
- *It depends on:* usual blood pressure, past stroke or narrowed neck arteries, kidney disease, heart disease, expected bleeding, head-up position
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA/ACC: perioperative cardiovascular management for noncardiac surgery
- *Documents:* [2026 AHA/ACC/ACS/ASNC/HRS/SCA/SCCT/SCMR/SVM Guideline for Perioperative Cardiovascular…](https://doi.org/10.1161/cir.0000000000001472) (2026)
- <sub>`anesth-143`, checked by an AI acting as a specialist</sub>

**Which drug next when pressure stays low after phenylephrine in a patient on an ACE inhibitor?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Start norepinephrine / Add vasopressin / Methylene blue as rescue / Look for bleeding, allergy or heart failure first
- *It depends on:* time since last ACE inhibitor dose, heart function on echo, bleeding or allergy signs, vasopressor doses, serotonin-acting drugs, heart rate
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ACC: perioperative cardiovascular management for noncardiac surgery; FDA: methylene blue label
- *Documents:* [2026 AHA/ACC/ACS/ASNC/HRS/SCA/SCCT/SCMR/SVM Guideline for Perioperative Cardiovascular…](https://doi.org/10.1161/cir.0000000000001472) (2026)
- <sub>`anesth-144`, checked by an AI acting as a specialist</sub>

**Decompress the chest on signs alone when airway pressure climbs and blood pressure falls?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Decompress now / Check the tube and scan with ultrasound within seconds / Release belly gas and treat airway spasm first
- *It depends on:* airway pressure trend, one-sided breath sounds, lung sliding on ultrasound, recent central line or block, keyhole surgery near the diaphragm, tube position
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: cardiopulmonary resuscitation and emergency cardiovascular care; Society for Pediatric Anesthesia: critical event checklists
- <sub>`anesth-145`, checked by an AI acting as a specialist</sub>

**Is this patient's blood pressure about to fall, so that action is needed before it does?**

- *When:* Monitor · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Lighten the anesthetic / Start or raise a vasopressor / Give fluid / Recheck the signal and watch closely
- *It depends on:* arterial waveform, current pressure and trend, stroke volume, vascular tone, bleeding, anesthetic depth
- *AI:* ▲ informs. Today: authorized product, such as Acumen Hypotension Prediction Index
- *Guidance to check:* AHA/ACC: perioperative cardiovascular management for noncardiac surgery
- <sub>`anesth-024`, checked by an AI acting as a specialist</sub>

**Turn the patient face up or start chest compressions prone when the heart stops in spine surgery?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Compress prone while getting the bed, then turn / Turn at once and compress / Stay prone if compressions work and the cause is being fixed
- *It depends on:* open wound and spine stability, head clamp in place, time needed to turn, staff and bed at hand, exhaled carbon dioxide during compressions, likely cause
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: cardiopulmonary resuscitation and emergency cardiovascular care
- <sub>`anesth-146`, checked by an AI acting as a specialist</sub>

**Will this patient respond to another fluid bolus during major surgery?**

- *When:* Monitor · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Give a bolus and measure response / Withhold fluid / Use a vasopressor instead / Check heart function by echo
- *It depends on:* stroke volume and its variation, response to the last bolus, arterial waveform quality, heart rhythm, heart or kidney failure, blood loss
- *AI:* ● recommends. Today: authorized product, such as Acumen Assisted Fluid Management
- *Guidance to check:* American Society for Enhanced Recovery: perioperative fluid management
- <sub>`anesth-025`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Lung surgery anesthesia</b> (6)</summary>

**Induce general anesthesia in a patient with a large chest mass pressing on the airway?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Biopsy under local anesthesia / Awake intubation, keeping the patient breathing / Induce with rigid scope and heart-lung support ready / Shrink the mass first
- *It depends on:* breathlessness lying flat, airway narrowing on CT, heart or great vessel compression, breathing test results, tissue diagnosis options, adult or child
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Society for Pediatric Anesthesia: critical event checklists
- <sub>`anesth-063`, checked by an AI acting as a specialist</sub>

**Which device to separate the lungs: double-lumen tube or bronchial blocker?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Double-lumen tube / Bronchial blocker through a single tube / Single tube advanced into one side
- *It depends on:* difficult airway, side and site of surgery, bleeding or pus to keep apart, patient size or child, tracheostomy or tube already in, need for ventilation afterward
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`anesth-147`, checked by an AI acting as a specialist</sub>

**Give fluid or a vasopressor for low blood pressure after a whole lung is removed?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Vasopressor with fluid held back / Small fluid bolus and reassess / Stop or reduce the epidural / Look for bleeding or heart displacement
- *It depends on:* fluid given so far, blood loss, right heart on echo, urine output and kidney function, epidural running, heart shift or rhythm change
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ERAS: lung surgery
- <sub>`anesth-148`, checked by an AI acting as a specialist</sub>

**How to start ventilation when a hole connects the airway to the chest cavity?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Isolate the good lung with the patient breathing or awake / Fast induction and isolate at once / High-frequency jet ventilation
- *It depends on:* size of the leak, chest drain in place and working, infected fluid in the chest, oxygen level, side of the hole, airway difficulty
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`anesth-149`, checked by an AI acting as a specialist</sub>

**Return to two-lung ventilation when oxygen falls during chest surgery?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Check the tube with a scope / Add pressure or oxygen to a lung / Reinflate both lungs
- *It depends on:* oxygen level and trend, tube position on scope, stage of surgery, lung pressures, heart function, response to more oxygen
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`anesth-026`, checked by an AI acting as a specialist</sub>

**Take the tube out at the end of lung resection in a patient with poor lung reserve?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Extubate to simple oxygen / Extubate to high-flow oxygen or mask ventilation / Keep ventilated and reassess in ICU
- *It depends on:* predicted lung function left, oxygen and carbon dioxide now, pain control, strength recovery, air leak size, right heart function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`anesth-150`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Malignant hyperthermia</b> (6)</summary>

**Treat rising carbon dioxide and fast heart rate under anesthesia as malignant hyperthermia?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Stop triggers and give dantrolene now / Increase ventilation and get a blood gas at once / Treat sepsis, thyroid storm or gas absorption
- *It depends on:* trigger drug exposure, carbon dioxide despite more ventilation, muscle rigidity, acid and potassium levels, temperature trend, family history
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* MHAUS: managing a crisis
- <sub>`anesth-027`, checked by an AI acting as a specialist</sub>

**Give more dantrolene or look for another cause when signs persist after the first dose?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Give more dantrolene now / Give more while testing for another cause / Hold dantrolene and treat another proven cause
- *It depends on:* total dose given, carbon dioxide and rigidity trend, temperature and acid level, trigger gas removed, creatine kinase, signs of sepsis or thyroid storm
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* MHAUS: managing a crisis
- <sub>`anesth-151`, checked by an AI acting as a specialist</sub>

**Transfer at once or stabilize first in a malignant hyperthermia crisis at a surgery center?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Give dantrolene and transfer when stable enough / Transfer now with staff giving dantrolene / Hold and call a critical care transport team
- *It depends on:* dantrolene given, blood pressure and rhythm, temperature, potassium and gas results available, distance to ICU, transport crew skills
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* MHAUS: transfer from surgery centers
- *Documents:* [Special article: Creation of a guide for the transfer of care of the malignant hyperthermia…](https://doi.org/10.1213/ane.0b013e3182373b4a) (2012)
- <sub>`anesth-152`, checked by an AI acting as a specialist</sub>

**Stop dantrolene or keep it going the day after a malignant hyperthermia crisis?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue scheduled doses in ICU / Space out the doses / Stop and keep watching
- *It depends on:* hours of stability, temperature, creatine kinase trend, returning rigidity or high carbon dioxide, urine color and kidney function, muscle weakness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* MHAUS: dantrolene after a crisis
- *Documents:* [Dantrolene Administration After an MH Event](https://www.mhaus.org/healthcare-professionals/mhaus-recommendations/dantrolene-administration-after-an-mh-event/)
- <sub>`anesth-153`, checked by an AI acting as a specialist</sub>

**Stop or go on with surgery when the jaw locks after succinylcholine?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop and observe with muscle enzyme checks / Go on with trigger-free anesthesia and close watch / Treat as malignant hyperthermia now
- *It depends on:* jaw only or whole-body stiffness, carbon dioxide trend, urgency of surgery, mask ventilation, child or adult, muscle disease in the family
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* MHAUS: masseter muscle rigidity
- *Documents:* [MHAUS Recommendations (list, including Masseter Muscle Rigidity)](https://mhaus.org/healthcare-professionals/mhaus-recommendations) (2018)
- <sub>`anesth-154`, checked by an AI acting as a specialist</sub>

**Refer for gene testing or a muscle biopsy after a suspected malignant hyperthermia reaction?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Gene test first / Muscle biopsy test at a specialist center / Treat as at risk for life without testing
- *It depends on:* how typical the reaction was, creatine kinase and blood gas on record, trigger drugs used, family history, known gene variant, distance to a biopsy center
- *AI:* ● recommends. Today: early research
- *Guidance to check:* MHAUS: testing for malignant hyperthermia susceptibility
- <sub>`anesth-268`, draft</sub>

</details>

<details>
<summary><b>Missing controlled drug</b> (1)</summary>

**Report a mismatched opioid count now, or recheck the records first?**

- *When:* Hand over and follow up · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Report to pharmacy and the supervisor now / Recheck records with a second person / Remove an impaired colleague from care and report
- *It depends on:* drug and amount missing, waste witness, late charting, earlier mismatches, staff member looks impaired, patient harm
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASHP: preventing diversion of controlled substances; ASA: drug diversion policy
- <sub>`anesth-288`, draft</sub>

</details>

<details>
<summary><b>Muscle relaxants</b> (7)</summary>

**Has strength recovered enough to remove the breathing tube?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Extubate / Give more reversal and remeasure / Keep ventilated and sedated until recovered
- *It depends on:* measured train-of-four ratio, monitoring site, time since reversal, relaxant and total dose, neuromuscular disease, body temperature
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ASA: neuromuscular blockade monitoring and reversal
- *Documents:* [2023 American Society of Anesthesiologists Practice Guidelines for Monitoring and Antagonism…](https://doi.org/10.1097/aln.0000000000004379) (2023)
- <sub>`anesth-028`, checked by an AI acting as a specialist</sub>

**Keep a patient ventilated or give plasma when paralysis lasts after succinylcholine?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Keep asleep and ventilated until strength returns / Neostigmine only for a proven phase II block, with expert advice / Plasma, rarely justified
- *It depends on:* minutes since dose, twitch pattern, family history, pregnancy or liver disease, sedation running, enzyme activity and dibucaine test
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`anesth-157`, checked by an AI acting as a specialist</sub>

**Reverse the muscle relaxant with sugammadex or with neostigmine?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Sugammadex / Neostigmine with an anticholinergic / Wait and confirm full recovery by monitor
- *It depends on:* depth of block on nerve stimulator, relaxant used, kidney function, hormonal contraceptive use, past allergy, slow heart rate
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASA: neuromuscular blockade monitoring and reversal; FDA: sugammadex label
- *Documents:* [2023 American Society of Anesthesiologists Practice Guidelines for Monitoring and Antagonism…](https://doi.org/10.1097/aln.0000000000004379) (2023)
- <sub>`anesth-029`, checked by an AI acting as a specialist</sub>

**Use a muscle relaxant in a patient with myasthenia gravis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No relaxant, deep anesthesia instead / Small rocuronium dose with monitoring and sugammadex / Regional anesthesia
- *It depends on:* swallowing or breathing weakness, daily drug dose, surgery type, nerve monitor, sugammadex on hand, past crisis
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* MGFA: surgery and anesthesia
- <sub>`anesth-155`, checked by an AI acting as a specialist</sub>

**Use succinylcholine or rocuronium for rapid intubation?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Rocuronium with sugammadex ready / Succinylcholine / No relaxant, awake technique instead
- *It depends on:* high potassium, burn or paralysis days old, muscle disease or malignant hyperthermia risk, hard airway, need to test nerves soon, sugammadex on hand
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCCM: rapid sequence intubation; FDA: succinylcholine label
- *Documents:* [Society of Critical Care Medicine Clinical Practice Guidelines for Rapid Sequence Intubation…](https://doi.org/10.1097/ccm.0000000000006000) (2023)
- *Also faced in:* [Critical care](critical-care.md)
- <sub>`anesth-156`, checked by an AI acting as a specialist</sub>

**Trust a nerve monitor reading from the face, or move it to the thumb before reversal?**

- *When:* Monitor · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Move to the thumb and remeasure / Give full reversal and wait, then measure / Act on the face reading
- *It depends on:* site used in surgery, arm access, twitch count or measured ratio, monitor type, relaxant and time, cold hand
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASA: neuromuscular blockade monitoring and reversal
- *Documents:* [2023 American Society of Anesthesiologists Practice Guidelines for Monitoring and Antagonism…](https://doi.org/10.1097/aln.0000000000004379) (2023)
- <sub>`anesth-158`, checked by an AI acting as a specialist</sub>

**What next when strength has not returned after sugammadex?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Give more sugammadex and remeasure / Neostigmine for a relaxant sugammadex cannot bind / Keep asleep and ventilated while finding the cause
- *It depends on:* dose for block depth, relaxant type, measured ratio, monitor fault, kidney failure, magnesium or muscle disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASA: neuromuscular blockade monitoring and reversal; FDA: sugammadex label
- *Documents:* [2023 American Society of Anesthesiologists Practice Guidelines for Monitoring and Antagonism…](https://doi.org/10.1097/aln.0000000000004379) (2023)
- <sub>`anesth-159`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Nausea after surgery</b> (4)</summary>

**Give three or more preventive nausea treatments for this operation?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Two antiemetics from different classes / Three or four from different classes / Add intravenous anesthesia and opioid-sparing plan
- *It depends on:* female sex, past nausea or motion sickness, nonsmoker, expected opioids, age under 50, surgery type
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* American Society for Enhanced Recovery: postoperative nausea and vomiting
- *Documents:* [Fifth Consensus Guidelines for the Management of Postoperative Nausea and Vomiting: Executive…](https://doi.org/10.1213/ane.0000000000007816) (2026)
- <sub>`anesth-030`, checked by an AI acting as a specialist</sub>

**Give a QT-prolonging nausea drug to a patient whose QT interval is already long?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Use steroid or aprepitant instead / Correct potassium and magnesium, then dose with ECG monitoring / Intravenous anesthesia and no added drug
- *It depends on:* QT length and cause, potassium and magnesium, methadone or antipsychotic use, past dangerous rhythm, heart failure, nausea risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* American Society for Enhanced Recovery: postoperative nausea and vomiting; FDA: ondansetron label
- *Documents:* [Fifth Consensus Guidelines for the Management of Postoperative Nausea and Vomiting: Executive…](https://doi.org/10.1213/ane.0000000000007816) (2026)
- <sub>`anesth-160`, checked by an AI acting as a specialist</sub>

**Which rescue drug when vomiting breaks through preventive treatment?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Drug from an unused class / Repeat the same drug after it has worn off / Look for blockage, bleeding or low pressure first
- *It depends on:* drugs already given and hours since, QT interval, sleepiness, diabetes, Parkinson disease, belly swelling or surgical cause
- *AI:* ● recommends. Today: early research
- *Guidance to check:* American Society for Enhanced Recovery: postoperative nausea and vomiting
- *Documents:* [Fifth Consensus Guidelines for the Management of Postoperative Nausea and Vomiting: Executive…](https://doi.org/10.1213/ane.0000000000007816) (2026)
- <sub>`anesth-161`, checked by an AI acting as a specialist</sub>

**Send a child home who keeps vomiting after day surgery?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Rescue drug and home without forcing drinks / Longer stay with IV fluid / Admit overnight / Surgeon review for bleeding first
- *It depends on:* age and weight, number of vomits, fluids given in theatre, bleeding after tonsil surgery, drugs already used, distance from hospital
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* American Society for Enhanced Recovery: postoperative nausea and vomiting
- *Documents:* [Fifth Consensus Guidelines for the Management of Postoperative Nausea and Vomiting: Executive…](https://doi.org/10.1213/ane.0000000000007816) (2026)
- <sub>`anesth-162`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Nerve blocks</b> (11)</summary>

**Scan for a collapsed lung when a patient is breathless after a block near the collarbone?**

- *When:* Diagnose · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Lung ultrasound now / Chest X-ray while on oxygen / Drain the chest at once if in shock / Check the diaphragm by ultrasound and support breathing
- *It depends on:* oxygen level and trend, breath sounds, block site and needle depth, lung disease, voice change, signs of local anesthetic toxicity
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`anesth-163`, checked by an AI acting as a specialist</sub>

**Block the usual nerves above the collarbone for shoulder surgery in severe lung disease?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Lung-sparing shoulder block / Usual block at a low dose / Surgeon's local injection plus drugs / Usual block with a monitored bed ready
- *It depends on:* breathing test results, oxygen use, weak diaphragm on the other side, obesity or sleep apnea, open or keyhole surgery, opioid risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`anesth-164`, checked by an AI acting as a specialist</sub>

**Do a deep nerve block in a patient who is taking a blood thinner?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Choose a superficial, compressible block / Wait until the drug clears, then do the deep block / Skip the block and use drugs for pain
- *It depends on:* drug, dose level and last dose, kidney function, depth of the block and nearby vessels, spine-adjacent or not, benefit over opioids, second blood thinner
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASRA: regional anesthesia with antithrombotic drugs
- *Documents:* [Regional anesthesia in the patient receiving antithrombotic or thrombolytic therapy: American…](https://doi.org/10.1136/rapm-2024-105766) (2026)
- <sub>`anesth-165`, checked by an AI acting as a specialist</sub>

**Give a nerve block for a broken shin bone when compartment syndrome is possible?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No block, with drugs for pain / Dilute block with hourly limb checks / Block after the compartments are opened or judged safe
- *It depends on:* fracture pattern and crush injury, swelling and pain now, patient awake and able to report, nursing checks available, pressure monitor available, surgeon's view
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAOS: acute compartment syndrome
- *Documents:* [Regional anesthesia and acute compartment syndrome: principles for practice](https://doi.org/10.1136/rapm-2021-102735) (2021)
- <sub>`anesth-166`, checked by an AI acting as a specialist</sub>

**Which block for knee replacement when the patient must walk the same day?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Mid-thigh block plus surgeon's joint injection / Surgeon's joint injection alone / Femoral block with fall precautions / Add spinal morphine
- *It depends on:* planned discharge day, fall risk, thigh strength, past opioid use, blood thinner use, surgeon's local injection
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAOS: surgical management of knee osteoarthritis
- *Documents:* [American Academy of Orthopaedic Surgeons Clinical Practice Guideline Summary of Surgical…](https://doi.org/10.5435/jaaos-d-23-00338) (2023)
- <sub>`anesth-167`, checked by an AI acting as a specialist</sub>

**Which block should cover open chest or abdominal surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Muscle plane or paravertebral block / Thoracic epidural / Morphine added to a spinal / Wound infiltration by the surgeon
- *It depends on:* incision site, open or keyhole surgery, blood thinner use, blood pressure stability, long-term opioid use, adult or child
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASA: local and regional analgesia for cardiothoracic and abdominal surgery; ASRA: regional anesthesia with antithrombotic drugs
- *Documents:* [2026 American Society of Anesthesiologists Practice Guideline on Perioperative Pain Management…](https://doi.org/10.1097/aln.0000000000005790) (2026); [Regional anesthesia in the patient receiving antithrombotic or thrombolytic therapy: American…](https://doi.org/10.1136/rapm-2024-105766) (2026)
- <sub>`anesth-031`, checked by an AI acting as a specialist</sub>

**Send a patient home with a nerve catheter pump, or use a single injection block?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Single injection with tablets / Single injection of a longer-acting drug / Home catheter pump with daily calls / Surgeon's injection with tablets
- *It depends on:* expected days of strong pain, adult helper and phone contact, fall risk, lung disease or weak diaphragm, opioid risk, blood thinner or infection
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASA: acute pain management in the perioperative setting; FDA: liposomal bupivacaine label
- <sub>`anesth-265`, draft</sub>

**Does this ultrasound view show the right structures to begin the nerve block?**

- *When:* Dose and deliver · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Proceed with the needle / Adjust the probe and look again / Ask a senior to confirm / Choose another block
- *It depends on:* live ultrasound image, planned block site, body habitus, past surgery at the site, vessels and lung nearby, operator experience
- *AI:* ▲ informs. Today: authorized product, such as ScanNav Anatomy Peripheral Nerve Block
- *Guidance to check:* ASRA: ultrasound-guided regional anesthesia
- <sub>`anesth-032`, checked by an AI acting as a specialist</sub>

**Do the nerve block before the patient goes to sleep, or after?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Block awake or lightly sedated / Block after sleep / Skip the block and use another pain plan
- *It depends on:* age, ability to lie still and talk, block site, nerve disease, anxiety, airway risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASRA: nerve injury after regional anesthesia
- *Documents:* [The Second ASRA Practice Advisory on Neurologic Complications Associated With Regional…](https://doi.org/10.1097/aap.0000000000000286) (2015)
- <sub>`anesth-283`, draft</sub>

**Give lipid emulsion for a seizure or odd heart rhythm after a nerve block?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Lipid emulsion now with airway support / Benzodiazepine with lipid at bedside / Call the heart-lung bypass team while treating
- *It depends on:* time since injection, local anesthetic and total dose, heart rhythm and pressure, consciousness, small size or heart disease, other seizure causes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASRA: local anesthetic systemic toxicity; FDA: local anesthetic labels
- *Documents:* [The Third American Society of Regional Anesthesia and Pain Medicine Practice Advisory on Local…](https://doi.org/10.1097/aap.0000000000000720) (2018); [Part 10: Adult and Pediatric Special Circumstances of Resuscitation: 2025 American Heart…](https://cpr.heart.org/en/resuscitation-science/cpr-and-ecc-guidelines/adult-and-pediatric-special-circumstances-of-resuscitation) (2025); [American Society of Regional Anesthesia and Pain Medicine Local Anesthetic Systemic Toxicity…](https://doi.org/10.1136/rapm-2020-101986) (2021)
- *Also faced in:* [Toxicology and poisoning](toxicology-and-poisoning.md)
- <sub>`anesth-033`, checked by an AI acting as a specialist</sub>

**Watch or investigate now when numbness or weakness outlasts a nerve block?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Recheck within a day if improving / Urgent scan and surgeon review / Loosen the cast or dressing and re-examine / Neurology visit and nerve tests
- *It depends on:* hours since block and drug used, strength loss or only numbness, getting better or worse, pain on injection, tourniquet or cast pressure, blood thinner
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASRA: neurologic complications of regional anesthesia
- *Documents:* [The Second ASRA Practice Advisory on Neurologic Complications Associated With Regional…](https://doi.org/10.1097/aap.0000000000000286) (2015)
- <sub>`anesth-168`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Nerve pain drugs</b> (7)</summary>

**Add a second nerve pain drug or switch when the first helps only partly?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Raise the first drug to full dose / Add a drug from another class / Switch class / Add skin-applied treatment
- *It depends on:* percent relief, dose reached and weeks tried, side effects, age and falls, kidney function, opioid or sedative use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAN: painful diabetic neuropathy; Canadian Pain Society: neuropathic pain
- <sub>`anesth-169`, checked by an AI acting as a specialist</sub>

**Give gabapentin or pregabalin around surgery to cut opioid use?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Leave it out / Give one reduced dose before surgery / Continue the usual home dose only
- *It depends on:* age, sleep apnea or lung disease, kidney function, opioid and sedative doses planned, long-term gabapentinoid use, type of surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: gabapentin and pregabalin labels
- <sub>`anesth-065`, checked by an AI acting as a specialist</sub>

**Offer a ketamine infusion for nerve pain that defies standard drugs?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue drug changes and rehabilitation / Trial ketamine infusion / Refer for nerve stimulation
- *It depends on:* pain diagnosis, drugs already tried at full dose, psychosis or substance use history, heart disease and blood pressure, liver function, monitoring available
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASRA: ketamine infusions for chronic pain
- <sub>`anesth-066`, checked by an AI acting as a specialist</sub>

**Support a trial of medical cannabis for chronic nerve pain?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Advise against it and offer other treatment / Time-limited trial with set goals and review / Agree a plan to reduce present use
- *It depends on:* treatments already tried, psychosis or addiction history, age and pregnancy, heart disease, driving or safety-critical work, state law and product type
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ACP: cannabis for chronic noncancer pain
- <sub>`anesth-170`, checked by an AI acting as a specialist</sub>

**Which first drug for painful diabetic nerve damage in the feet?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Gabapentin or pregabalin / Duloxetine or similar / Tricyclic antidepressant / Skin-applied lidocaine or capsaicin
- *It depends on:* age and fall risk, kidney function, heart rhythm disease, depression or sleep problems, other sedating drugs, cost
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAN: painful diabetic neuropathy; ADA: standards of care in diabetes
- *Documents:* [12. Retinopathy, Neuropathy, and Foot Care: Standards of Care in Diabetes-2027](https://doi.org/10.2337/dc27-s012) (2027)
- <sub>`anesth-064`, checked by an AI acting as a specialist</sub>

**Which first treatment for nerve pain that persists after shingles?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Lidocaine patch / Gabapentin or pregabalin / Tricyclic antidepressant / High-strength capsaicin patch
- *It depends on:* age and frailty, size and site of the painful skin, kidney function, heart rhythm or glaucoma, other sedatives, near the eye or on the face
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Canadian Pain Society: neuropathic pain; FDA: capsaicin patch label
- <sub>`anesth-171`, checked by an AI acting as a specialist</sub>

**Lower or stop gabapentin or pregabalin in a drowsy patient with falling kidney function?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Hold the next dose and observe breathing / Lower to a kidney-adjusted dose / Taper off slowly / Lower the opioid first
- *It depends on:* kidney function trend, dose and length of use, opioid use, breathing rate and oxygen, twitching or falls, seizure disorder
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: gabapentin and pregabalin labels
- <sub>`anesth-172`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Operating room fire</b> (1)</summary>

**Which step first when fire starts in the airway during surgery?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop gases and take the tube out / Pour saline in first / Disconnect the breathing circuit first
- *It depends on:* tube on fire or not, oxygen and gas flow, laser or cautery use, saline at hand, ease of putting a tube back
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ASA: operating room fires; APSF: surgical fire safety
- *Documents:* [Practice advisory for the prevention and management of operating room fires: an updated report](https://doi.org/10.1097/ALN.0b013e31827773d2) (2013)
- <sub>`anesth-285`, draft</sub>

</details>

<details>
<summary><b>Operating room flow</b> (2)</summary>

**Is this case likely enough to run past the shift to arrange relief now?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Arrange relief now / Recheck at a set time / Move the next case to another room
- *It depends on:* booked time, surgeon's past times, steps left, unexpected findings, blood loss, relief staff on duty
- *AI:* ■ acts. Today: early research
- *Guidance to check:* Local policy
- <sub>`anesth-313`, draft</sub>

**Send for the next patient now, or wait until the current case is closing?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Send now / Send when closing starts / Bring to the block room first
- *It depends on:* minutes left in this case, cleaning time, transport time, block or line needed, recovery space, patient anxiety
- *AI:* ■ acts. Today: early research
- *Guidance to check:* Local policy
- <sub>`anesth-278`, draft</sub>

</details>

<details>
<summary><b>Opioid use disorder and surgery</b> (4)</summary>

**Continue buprenorphine at full dose through major surgery?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue full dose, split through the day / Continue and add a strong opioid / Lower the dose briefly
- *It depends on:* current dose and form, expected pain, relapse risk, nerve block possible, last dose, pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASAM: opioid use disorder; ASRA: perioperative buprenorphine
- *Documents:* [Guidelines for the use of buprenorphine for opioid use disorder in the perioperative setting](https://doi.org/10.1136/rapm-2021-103092) (2021)
- *Also faced in:* [Medication safety and care transitions](medication-safety-and-care-transitions.md)
- <sub>`anesth-034`, checked by an AI acting as a specialist</sub>

**Which pain plan for emergency surgery while naltrexone still blocks opioids?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Block or epidural plus non-opioid drugs / Add ketamine infusion / Higher opioid doses in a monitored bed
- *It depends on:* tablet, injection or implant, days since last dose, surgery site, breathing monitoring available, liver function, relapse risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASAM: opioid use disorder; FDA: extended-release naltrexone label
- *Documents:* [The ASAM National Practice Guideline for the Treatment of Opioid Use Disorder: 2020 Focused…](https://doi.org/10.1097/adm.0000000000000633) (2020)
- <sub>`anesth-173`, checked by an AI acting as a specialist</sub>

**Give methadone once daily, split into smaller doses or by vein around major surgery?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Continue once daily and add pain relief / Same daily total in split doses / Convert to injection with specialist advice / Hold a dose and get an ECG if drowsy or the QT is long
- *It depends on:* clinic-confirmed dose and last dose, able to swallow, QT interval, sedation and breathing, interacting drugs, expected pain
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASAM: opioid use disorder
- *Documents:* [The ASAM National Practice Guideline for the Treatment of Opioid Use Disorder: 2020 Focused…](https://doi.org/10.1097/adm.0000000000000633) (2020)
- <sub>`anesth-174`, checked by an AI acting as a specialist</sub>

**Send a patient with opioid use disorder home with opioid tablets after major surgery?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Non-opioid drugs only / Raise or split buprenorphine for a few days / Few-day supply with naloxone and early clinic visit
- *It depends on:* current addiction treatment, inpatient dose in the last day, block or non-opioid relief, safe storage and helper, patient's own fear of relapse, follow-up date
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASAM: opioid use disorder
- <sub>`anesth-175`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Oxygen supply failure</b> (1)</summary>

**Which step first when wall oxygen pressure drops during surgery?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Open the backup cylinder and close the wall supply / Hand ventilate from a separate cylinder / Call engineering while checking other rooms
- *It depends on:* inspired oxygen reading, backup cylinder level, other rooms affected, ventilator type, stage of surgery, patient oxygen level
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* APSF: oxygen supply failure; ASA: anesthesia machine checks
- <sub>`anesth-284`, draft</sub>

</details>

<details>
<summary><b>Pacemaker or defibrillator</b> (5)</summary>

**Start emergency surgery before the type of implanted heart device is known?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start with magnet and external pads ready / Quick X-ray and ECG to identify it / Wait for a device check
- *It depends on:* minutes available, wallet card or chart, pacing spikes on ECG, chest X-ray already taken, surgery site, shock history
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: periprocedural care of implanted heart devices; ASA: cardiac implantable electronic devices
- *Documents:* [Periprocedural Management and Multidisciplinary Care Pathways for Patients With Cardiac…](https://doi.org/10.1161/cir.0000000000001264) (2024); [Cardiac Implantable Electronic Device Management (corrected)](https://doi.org/10.1097/aln.0000000000002821) (2020)
- <sub>`anesth-176`, checked by an AI acting as a specialist</sub>

**Reprogram an implanted defibrillator before surgery, or use a magnet in the room?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Reprogram beforehand / Magnet during surgery / Bipolar cautery with no device change
- *It depends on:* device type (standard, under-skin or leadless pacing), pacing dependence, cautery above or below the navel, magnet response of the model, patient position, urgency
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA: periprocedural care of implanted heart devices; ASA: cardiac implantable electronic devices
- *Documents:* [Periprocedural Management and Multidisciplinary Care Pathways for Patients With Cardiac…](https://doi.org/10.1161/cir.0000000000001264) (2024); [Cardiac Implantable Electronic Device Management (corrected)](https://doi.org/10.1097/aln.0000000000002821) (2020)
- <sub>`anesth-035`, checked by an AI acting as a specialist</sub>

**Set the pacemaker to fixed pacing before surgery above the navel?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Reprogram to fixed pacing / Place a magnet when needed / Use bipolar or short bursts with no change
- *It depends on:* pacing dependence, distance and type of cautery, leadless or standard device, magnet response, last check, patient position
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: periprocedural care of implanted heart devices; ASA: cardiac implantable electronic devices
- *Documents:* [Periprocedural Management and Multidisciplinary Care Pathways for Patients With Cardiac…](https://doi.org/10.1161/cir.0000000000001264) (2024); [Cardiac Implantable Electronic Device Management (corrected)](https://doi.org/10.1097/aln.0000000000002821) (2020)
- <sub>`anesth-177`, checked by an AI acting as a specialist</sub>

**Turn off a brain or nerve stimulator before surgery with cautery?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Turn off and restart in recovery / Leave on and use bipolar cautery / Ask the device clinic and postpone if elective
- *It depends on:* device type and maker advice, symptoms when off, cautery site, control unit on hand, planned MRI, urgency
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`anesth-178`, checked by an AI acting as a specialist</sub>

**Check the device before leaving monitored care, or at the next clinic visit?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Check before leaving monitoring / Remote check within weeks / Usual clinic visit
- *It depends on:* reprogrammed before surgery, cautery above the navel, shock or pacing fault, heart surgery, large fluid shifts, remote monitoring
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: periprocedural care of implanted heart devices; ASA: cardiac implantable electronic devices
- *Documents:* [Periprocedural Management and Multidisciplinary Care Pathways for Patients With Cardiac…](https://doi.org/10.1161/cir.0000000000001264) (2024); [Cardiac Implantable Electronic Device Management (corrected)](https://doi.org/10.1097/aln.0000000000002821) (2020)
- <sub>`anesth-179`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Pain after surgery</b> (11)</summary>

**Raise pain relief or call the surgeon when pain suddenly outgrows the operation?**

- *When:* Diagnose · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Call the surgeon to the bedside now / Check the pump, catheter and block, then dose / Urgent imaging while treating pain
- *It depends on:* fast heart rate or fever, rigid belly or tense limb, block or epidural still working, opioid dose needed, blood pressure and lactate, tight cast
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASA: acute pain management in the perioperative setting
- <sub>`anesth-180`, checked by an AI acting as a specialist</sub>

**Is lasting pain or opioid use likely enough to refer to a transitional pain service before surgery?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Usual pain plan / Refer to a transitional pain service before surgery / Early pain follow-up after discharge
- *It depends on:* opioid use before surgery, long-standing pain elsewhere, depression or anxiety, past substance use, type of surgery, severe pain expected
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* Local policy
- *Documents:* [Predicting persistent opioid use after surgery using electronic health record and…](https://doi.org/10.1016/j.surg.2022.01.008) (2022); [Financial model for a transitional pain service at a large tertiary academic center in the USA](https://doi.org/10.1136/rapm-2023-104992) (2025)
- <sub>`anesth-253`, draft</sub>

**Add a ketamine or lidocaine infusion to pain relief for major surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Neither, use standard non-opioid drugs / Ketamine infusion / Lidocaine infusion / Epidural or block instead
- *It depends on:* long-term opioid use, epidural or block in place, heart block or seizure history, liver disease, psychosis, monitoring on the ward
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASRA: ketamine infusions for acute pain
- <sub>`anesth-181`, checked by an AI acting as a specialist</sub>

**Add morphine to the spinal in an older adult or someone with sleep apnea?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Leave it out and use a block / Low dose with breathing checks through the night / Low dose in a continuously monitored bed
- *It depends on:* expected pain, CPAP use, sedatives and other opioids, itching or urine problems before, overnight breathing monitoring, same-day discharge plan
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASA: breathing depression with neuraxial opioids
- <sub>`anesth-182`, checked by an AI acting as a specialist</sub>

**Give an anti-inflammatory drug for pain after bowel resection?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Acetaminophen and block without it / Short course from the day of surgery / Start later once kidneys and join look safe
- *It depends on:* kidney function, new bowel join, bleeding risk and blood thinner, ulcer history, heart disease, fluid status
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCRS: enhanced recovery after colorectal surgery
- *Documents:* [Clinical practice guidelines for enhanced recovery after colon and rectal surgery from the…](https://doi.org/10.1007/s00464-022-09758-x) (2023)
- <sub>`anesth-183`, checked by an AI acting as a specialist</sub>

**Keep, lower or switch the long-term opioid before major surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Keep the usual dose and add other pain relief / Lower slowly before surgery / Switch to buprenorphine beforehand / Refer to a pain clinic before booking
- *It depends on:* daily opioid dose and drug, weeks until surgery, signs of addiction, sleep apnea or sedatives, block or epidural possible, patient's readiness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* American Society for Enhanced Recovery: preoperative opioid use
- <sub>`anesth-184`, checked by an AI acting as a specialist</sub>

**Use suzetrigine instead of an opioid for moderate to severe acute pain?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Acetaminophen plus anti-inflammatory drug / Suzetrigine / Short opioid course
- *It depends on:* liver or severe kidney disease, interacting drugs, hormonal contraceptive use, bar to anti-inflammatory drugs, opioid risk, cost and coverage
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: suzetrigine label
- *Documents:* [JOURNAVX (suzetrigine) tablets prescribing information, revised July 2026](https://www.drugs.com/pro/journavx.html) (2026); [Suzetrigine (JOURNAVX) Criteria for Use](https://www.va.gov/formularyadvisor/DOC_PDF/CFU_Suzetrigine_JOURNAVX_Criteria_June_2026.pdf) (2026)
- <sub>`anesth-036`, checked by an AI acting as a specialist</sub>

**Add a constant background dose to a patient-controlled opioid pump?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Button doses only / Keep the home long-acting opioid plus button doses / Background dose with continuous monitoring
- *It depends on:* usual daily opioid dose, able to take tablets, sleep apnea or lung disease, age and frailty, sedatives, continuous breathing monitoring
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASA: acute pain management in the perioperative setting
- <sub>`anesth-185`, checked by an AI acting as a specialist</sub>

**Stop the patient-controlled opioid pump and change to tablets today?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Change to tablets now / Keep the pump another day / Stop the pump and use non-opioid drugs
- *It depends on:* eating and keeping tablets down, doses used overnight, pain on moving, drowsiness, bowel return, past opioid use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASA: perioperative pain management
- <sub>`anesth-304`, draft</sub>

**How many opioid tablets, if any, to send home with an opioid-naive adult after surgery?**

- *When:* Hand over and follow up · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Non-opioid drugs only / Few-day supply matched to inpatient use / Usual supply for that operation with disposal advice
- *It depends on:* type of operation, opioid used in the last hospital day, non-opioid drugs tolerated, sedatives or sleep apnea, past substance use, state supply limits
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: prescribing opioids for pain; FDA: opioid pain medicine labels
- *Documents:* [CDC Clinical Practice Guideline for Prescribing Opioids for Pain - United States, 2022](https://doi.org/10.15585/mmwr.rr7103a1) (2022); [Improving the Safety of Opioid Use for Acute Noncancer Pain in Hospitalized Adults: A…](https://doi.org/10.12788/jhm.2980) (2018)
- *Also faced in:* [Medication safety and care transitions](medication-safety-and-care-transitions.md)
- <sub>`anesth-186`, checked by an AI acting as a specialist</sub>

**Refill the opioid or look for another cause when pain goes on weeks after surgery?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Surgeon exam for infection, clot or failed repair / Treat as nerve pain with non-opioid drugs / One short refill with an end date / Refer to a pain clinic
- *It depends on:* weeks since surgery, fever swelling or wound change, burning pain or numb skin, opioid still taken each day, mood and sleep, opioid use before surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: prescribing opioids for pain
- *Documents:* [CDC Clinical Practice Guideline for Prescribing Opioids for Pain - United States, 2022](https://doi.org/10.15585/mmwr.rr7103a1) (2022)
- <sub>`anesth-267`, draft</sub>

</details>

<details>
<summary><b>Pain clinic referral</b> (1)</summary>

**Which pain clinic referral gets the next new-patient visit?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Urgent visit first / Phone advice to the referring doctor / Usual place in line
- *It depends on:* cancer pain, new weakness, high opioid dose, prescriber leaving, work or sleep loss, weeks waited
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`anesth-274`, draft</sub>

</details>

<details>
<summary><b>Pain team round</b> (1)</summary>

**Which patient should the acute pain team see first this morning?**

- *When:* Monitor · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Drowsy or weak-legged patient first / Uncontrolled pain first / Patient going home first
- *It depends on:* pain and breathing overnight, epidural or nerve catheter, drowsiness, opioid amounts, nurse concern, discharge today
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASA: acute pain management
- <sub>`anesth-273`, draft</sub>

</details>

<details>
<summary><b>Preoperative medicines</b> (11)</summary>

**Cancel elective surgery when a patient without symptoms tests positive for cocaine or methamphetamine?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Go ahead if vital signs and ECG are normal / Wait and recheck the same day / Postpone and offer addiction care
- *It depends on:* heart rate and blood pressure, ECG, time since last use, intoxication and capacity, size and urgency of surgery, chance of returning
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`anesth-187`, checked by an AI acting as a specialist</sub>

**Go ahead when a patient arrives for elective surgery after using cannabis today?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Go ahead with adjusted drug doses / Wait a few hours and reassess / Postpone to another day
- *It depends on:* hours since use and route, alertness and capacity, heart rate and chest pain, daily or rare use, vomiting, urgency
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASRA: cannabis around surgery
- *Documents:* [ASRA Pain Medicine consensus guidelines on the management of the perioperative patient on…](https://doi.org/10.1136/rapm-2022-104013) (2023)
- <sub>`anesth-188`, checked by an AI acting as a specialist</sub>

**Postpone elective surgery when an SGLT2 inhibitor was not stopped in time?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Go ahead with ketone checks and a glucose and insulin plan / Go ahead as planned for a minor procedure / Postpone
- *It depends on:* diabetes or heart or kidney reason for the drug, days since last dose, blood ketones and anion gap, length of fasting, insulin deficiency, extent of surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SPAQI: SGLT2 inhibitors; FDA: SGLT2 inhibitor labels
- *Documents:* [Perioperative management of patients taking sodium-glucose cotransporter 2 inhibitors: Society…](https://doi.org/10.1016/j.bja.2026.02.031) (2026)
- *Also faced in:* [Medication safety and care transitions](medication-safety-and-care-transitions.md)
- <sub>`anesth-037`, checked by an AI acting as a specialist</sub>

**Hold a GLP-1 drug before anesthesia, or continue it?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue as usual / Continue with a liquid diet the day before / Hold after talking with the prescriber
- *It depends on:* dose-escalation phase, nausea or vomiting, dose, other causes of slow stomach emptying, taken for diabetes or weight, procedure urgency
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASA: GLP-1 drugs before procedures; SPAQI: GLP-1 receptor agonists
- *Documents:* [Perioperative management of patients taking glucagon-like peptide 1 receptor agonists: Society…](https://doi.org/10.1016/j.bja.2025.04.001) (2025)
- <sub>`anesth-038`, checked by an AI acting as a specialist</sub>

**Continue lithium through major surgery, or hold it?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue and check levels and sodium / Hold briefly around major surgery / Continue unchanged for minor surgery
- *It depends on:* lithium level, kidney function, expected fluid shifts and fasting, anti-inflammatory or water tablets, relapse risk, size of surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SPAQI: psychiatric drugs before surgery
- *Documents:* [Preoperative Management of Medications for Psychiatric Diseases: Society for Perioperative…](https://doi.org/10.1016/j.mayocp.2021.11.011) (2022)
- <sub>`anesth-189`, checked by an AI acting as a specialist</sub>

**Give extra steroid cover for surgery to a patient on long-term prednisone?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Usual daily dose only / Usual dose plus hydrocortisone scaled to the surgery / Usual dose, with hydrocortisone only for unexplained low pressure
- *It depends on:* daily dose and months of use, size of surgery, known adrenal failure, steroids stopped within a year, infection or diabetes, low pressure not answering to vasopressors
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SPAQI: endocrine drugs before surgery
- *Documents:* [Preoperative Management of Endocrine, Hormonal, and Urologic Medications: Society for…](https://doi.org/10.1016/j.mayocp.2020.10.002) (2021); [European Society of Endocrinology and Endocrine Society Joint Clinical Guideline: Diagnosis…](https://doi.org/10.1210/clinem/dgae250) (2024); [2022 American College of Rheumatology/American Association of Hip and Knee Surgeons Guideline…](https://doi.org/10.1002/acr.24893) (2022)
- *Also faced in:* [Medication safety and care transitions](medication-safety-and-care-transitions.md)
- <sub>`anesth-190`, checked by an AI acting as a specialist</sub>

**Hold or continue an ACE inhibitor or similar drug before surgery?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Skip the dose in the day before surgery / Continue as usual / Continue only when taken for heart failure
- *It depends on:* reason for the drug, heart failure, usual and current blood pressure, expected blood loss, type of anesthesia, kidney function
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SPAQI: cardiovascular drugs before surgery; AHA/ACC: perioperative cardiovascular management for noncardiac surgery
- *Documents:* [2026 AHA/ACC/ACS/ASNC/HRS/SCA/SCCT/SCMR/SVM Guideline for Perioperative Cardiovascular…](https://doi.org/10.1161/cir.0000000000001472) (2026); [Preoperative Management of Cardiovascular Medications: A Society for Perioperative Assessment…](https://doi.org/10.1016/j.mayocp.2022.03.039) (2022)
- <sub>`anesth-191`, checked by an AI acting as a specialist</sub>

**Keep an insulin pump running during surgery, or switch to an insulin infusion?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Keep the pump at its background rate / Switch to an infusion / Give long-acting insulin and remove the pump
- *It depends on:* length and size of surgery, pump site and cautery or X-ray exposure, diabetes type, glucose and ketones, sensor accuracy, staff trained in pumps
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: diabetes care in the hospital
- *Documents:* [16. Diabetes Care in the Hospital: Standards of Care in Diabetes-2027](https://doi.org/10.2337/dc27-s016) (2027)
- <sub>`anesth-192`, checked by an AI acting as a specialist</sub>

**Lower the long-acting insulin dose the night before fasting surgery?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Give the full dose / Give a reduced dose / Start an insulin infusion on admission
- *It depends on:* diabetes type, usual dose and night lows, morning glucose pattern, length of fast, kidney function, start time of surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: diabetes care in the hospital
- *Documents:* [16. Diabetes Care in the Hospital: Standards of Care in Diabetes-2027](https://doi.org/10.2337/dc27-s016) (2027)
- <sub>`anesth-193`, checked by an AI acting as a specialist</sub>

**Stop a blood thinner before elective surgery, and bridge with heparin or not?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue for minimal-bleeding procedures / Stop for a drug-specific interval without bridging / Stop and bridge with heparin / Postpone surgery after a recent clot
- *It depends on:* drug and kidney function, reason for it and clot risk, mechanical heart valve, bleeding risk of surgery, spinal or epidural planned, past bleeding
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CHEST: perioperative management of antithrombotic therapy; AHA/ACC: perioperative cardiovascular management for noncardiac surgery
- *Documents:* [2026 AHA/ACC/ACS/ASNC/HRS/SCA/SCCT/SCMR/SVM Guideline for Perioperative Cardiovascular…](https://doi.org/10.1161/cir.0000000000001472) (2026); [Perioperative Management of Antithrombotic Therapy: An American College of Chest Physicians…](https://doi.org/10.1016/j.chest.2022.07.025) (2022)
- <sub>`anesth-194`, checked by an AI acting as a specialist</sub>

**Stop a monoamine oxidase inhibitor antidepressant before surgery, or adapt the anesthetic?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue and avoid interacting drugs / Change to a reversible drug with the psychiatrist / Stop weeks ahead / Postpone surgery
- *It depends on:* drug and whether its effect reverses, relapse or suicide risk, time to surgery, opioid needed, vasopressor likely, other serotonin drugs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SPAQI: psychiatric drugs before surgery
- *Documents:* [Preoperative Management of Medications for Psychiatric Diseases: Society for Perioperative…](https://doi.org/10.1016/j.mayocp.2021.11.011) (2022)
- <sub>`anesth-195`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Preoperative risk</b> (25)</summary>

**Delay elective major surgery to treat anemia found at the preoperative visit?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Go ahead with blood-saving measures / Intravenous iron and keep the date / Delay for iron or a red cell-stimulating drug / Refer to find the cause first
- *It depends on:* hemoglobin, iron studies, expected blood loss, weeks until surgery, kidney disease or inflammation, harm from waiting
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASA: preoperative assessment and optimization; SCA: preoperative anemia management
- *Documents:* [2027 American Society of Anesthesiologists Practice Advisory for Preoperative Assessment and…](https://doi.org/10.1097/aln.0000000000006371) (2027); [Practice Advisory on the Implementation of Preoperative Anemia Management: The Society of…](https://doi.org/10.1213/ane.0000000000007321) (2027)
- *Also faced in:* [Hematology and transfusion](hematology-and-transfusion.md), [Orthopedics and sports medicine](orthopedics-and-sports-medicine.md), [Primary care and prevention](primary-care-and-prevention.md)
- <sub>`anesth-196`, checked by an AI acting as a specialist</sub>

**How long to put off elective surgery after a recent COVID-19 infection?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Go ahead once recovered and no longer infectious / Wait several weeks / Wait longer for lasting symptoms or major surgery
- *It depends on:* weeks since infection, severity and remaining symptoms, vaccination, lung or heart disease, size of surgery and anesthesia type, harm from waiting
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASA: elective surgery after COVID-19 infection
- <sub>`anesth-197`, checked by an AI acting as a specialist</sub>

**How long to put off elective surgery after a recent stroke?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Go ahead soon with stroke precautions / Wait several months / Treat the cause first
- *It depends on:* months since stroke, cause and whether treated, neck artery narrowing, remaining weakness, harm from waiting, blood thinner interruption
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/American Stroke Association: perioperative stroke
- *Documents:* [Perioperative Neurological Evaluation and Management to Lower the Risk of Acute Stroke in…](https://doi.org/10.1161/cir.0000000000000968) (2021)
- <sub>`anesth-198`, checked by an AI acting as a specialist</sub>

**Operate, or dialyze first, when potassium is high in a dialysis patient?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Dialyze, then operate / Go ahead with monitoring at the usual level / Give temporary potassium treatment and operate now / Postpone
- *It depends on:* potassium and usual level, ECG changes, time since last dialysis, fluid overload, urgency of surgery, expected blood or tissue breakdown
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`anesth-199`, checked by an AI acting as a specialist</sub>

**Postpone elective surgery for very high blood pressure on the morning of the operation?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Go ahead with close pressure control / Treat pain or give the missed tablet and recheck / Postpone and refer for treatment
- *It depends on:* repeat readings, usual home pressure, missed tablets, headache or chest pain, organ damage, urgency and type of surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA/ACC: perioperative cardiovascular management for noncardiac surgery
- *Documents:* [2026 AHA/ACC/ACS/ASNC/HRS/SCA/SCCT/SCMR/SVM Guideline for Perioperative Cardiovascular…](https://doi.org/10.1161/cir.0000000000001472) (2026)
- <sub>`anesth-200`, checked by an AI acting as a specialist</sub>

**Postpone elective surgery or stop antiplatelet drugs soon after a coronary stent?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Postpone until the stent period has passed / Operate on aspirin with the second drug held / Operate on both drugs / Bridge with an intravenous antiplatelet drug
- *It depends on:* months since stent, stent type and reason placed, antiplatelet drugs in use, bleeding risk of the surgery, harm from waiting, cardiologist's advice
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ACC: perioperative cardiovascular management for noncardiac surgery
- *Documents:* [2026 AHA/ACC/ACS/ASNC/HRS/SCA/SCCT/SCMR/SVM Guideline for Perioperative Cardiovascular…](https://doi.org/10.1161/cir.0000000000001472) (2026); [Perioperative Management of Antithrombotic Therapy: An American College of Chest Physicians…](https://doi.org/10.1016/j.chest.2022.07.025) (2022)
- *Also faced in:* [Medication safety and care transitions](medication-safety-and-care-transitions.md)
- <sub>`anesth-201`, checked by an AI acting as a specialist</sub>

**Postpone elective surgery to improve a high A1c found weeks before the operation?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Go ahead with a glucose plan / Improve treatment and go ahead on the planned date / Postpone and refer
- *It depends on:* A1c and recent glucose readings, newly found diabetes, size of surgery and implant use, harm from waiting, risk of low glucose, time to change treatment
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASA: preoperative assessment and optimization; ADA: diabetes care in the hospital
- *Documents:* [2027 American Society of Anesthesiologists Practice Advisory for Preoperative Assessment and…](https://doi.org/10.1097/aln.0000000000006371) (2027); [Perioperative Management of Diabetes](https://www.aafp.org/afp/2026/1200/perioperative-management-diabetes) (2026); [The American Diabetes Association Releases the Standards of Care in Diabetes-2027](https://diabetes.org/newsroom/press-releases/american-diabetes-association-releases-standards-care-diabetes-2027) (2026)
- *Also faced in:* [Primary care and prevention](primary-care-and-prevention.md)
- <sub>`anesth-202`, checked by an AI acting as a specialist</sub>

**Which review before the day of surgery: questionnaire, phone call or anesthesia clinic visit?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Questionnaire only / Phone or video call / Anesthesia clinic visit / Clinic visit plus specialist review
- *It depends on:* heart lung or kidney disease, size of the operation, past anesthetic or airway problem, walking ability, blood thinner or diabetes drug, days until surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASA: preanesthesia evaluation
- <sub>`anesth-259`, draft</sub>

**Do a pregnancy test on the day of surgery, or rely on the history?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Offer a test with consent / Rely on the history / Postpone if the result is unclear
- *It depends on:* age and menstrual history, chance of pregnancy, patient consent, type of surgery and radiation, urgency, state rules for minors
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ASA: pregnancy testing before anesthesia
- <sub>`anesth-203`, checked by an AI acting as a specialist</sub>

**Test memory and thinking before major surgery in an older adult?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Brief screen at the visit / Full assessment before booking surgery / No test, but use delirium prevention
- *It depends on:* age, family concern about memory, past delirium, stroke or Parkinson disease, hearing and vision, whether the result would change the plan
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ASA: perioperative care of older adults; SPAQI: cognitive screening
- *Documents:* [2025 American Society of Anesthesiologists Practice Advisory for Perioperative Care of Older…](https://doi.org/10.1097/aln.0000000000005172) (2025); [Common neurodegenerative disorders in the perioperative setting: Recommendations for screening…](https://doi.org/10.1016/j.pcorm.2020.100092) (2020)
- <sub>`anesth-204`, checked by an AI acting as a specialist</sub>

**Treat a silent troponin rise after surgery as heart injury, or search for another cause?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* ECG and echo with aspirin and statin review / Urgent cardiology review / CT for lung clot / Treat sepsis, anemia or low pressure
- *It depends on:* size and trend of the rise, preoperative baseline, ECG changes, oxygen level and leg swelling, kidney function, bleeding risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CCS: perioperative cardiac risk; AHA/ACC: perioperative cardiovascular management for noncardiac surgery
- *Documents:* [2026 AHA/ACC/ACS/ASNC/HRS/SCA/SCCT/SCMR/SVM Guideline for Perioperative Cardiovascular…](https://doi.org/10.1161/cir.0000000000001472) (2026); [Diagnosis and Management of Patients With Myocardial Injury After Noncardiac Surgery: A…](https://doi.org/10.1161/cir.0000000000001024) (2021)
- <sub>`anesth-039`, checked by an AI acting as a specialist</sub>

**Accept this patient at a freestanding surgery center rather than a hospital?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Accept at the surgery center / Move to a hospital outpatient unit / Plan an overnight hospital stay
- *It depends on:* sleep apnea and body mass index, heart or lung disease control, known difficult airway, implanted defibrillator, expected opioid need, adult help at home
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Society for Ambulatory Anesthesia: patient selection for ambulatory surgery; ASA: perioperative care in sleep apnea
- <sub>`anesth-041`, checked by an AI acting as a specialist</sub>

**Book an ICU, step-down or ward bed after major surgery?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Ward with extra monitoring / Step-down unit / ICU / Decide at the end of surgery
- *It depends on:* surgical risk score, planned overnight ventilation, vasopressor need, heart or lung disease, frailty, nurse staffing on the ward
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCCM: ICU admission and triage
- <sub>`anesth-205`, checked by an AI acting as a specialist</sub>

**Delay hip fracture surgery to work up a new murmur or improve heart or lung disease?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Operate on schedule / Bedside echo without delaying surgery / Short delay to treat a reversible problem
- *It depends on:* hours since fracture, severity of murmur symptoms, oxygen level, active heart failure or ischemia, anticoagulant use, usual mobility
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAOS: hip fractures in older adults; AHA/ACC: perioperative cardiovascular management for noncardiac surgery
- *Documents:* [2026 AHA/ACC/ACS/ASNC/HRS/SCA/SCCT/SCMR/SVM Guideline for Perioperative Cardiovascular…](https://doi.org/10.1161/cir.0000000000001472) (2026)
- <sub>`anesth-040`, checked by an AI acting as a specialist</sub>

**Go ahead with planned nonliver surgery in a patient with cirrhosis?**

- *When:* Risk and prognosis · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Operate at a center with liver expertise / Treat ascites or portal pressure first / Transplant evaluation first / Manage without surgery
- *It depends on:* liver severity score, ascites, high portal pressure or varices, platelets and albumin, type of operation, transplant candidate
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACG: perioperative risk in cirrhosis; AGA: surgical risk in cirrhosis
- *Documents:* [ACG Clinical Guideline: Perioperative Risk Assessment and Management in Patients With Cirrhosis](https://doi.org/10.14309/ajg.0000000000003616) (2025)
- <sub>`anesth-206`, checked by an AI acting as a specialist</sub>

**Operate here or transfer a patient with pulmonary hypertension who needs noncardiac surgery?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Go ahead with a planned right heart strategy / Optimize treatment first / Transfer to an expert center / Choose a lesser procedure or none
- *It depends on:* cause group, right heart function on echo, walking distance and symptoms, targeted drugs, size and urgency of surgery, local expertise
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: pulmonary hypertension in noncardiac surgery
- *Documents:* [Evaluation and Management of Pulmonary Hypertension in Noncardiac Surgery: A Scientific…](https://doi.org/10.1161/cir.0000000000001136) (2023)
- <sub>`anesth-207`, checked by an AI acting as a specialist</sub>

**Which step when an activity questionnaire shows poor fitness before major surgery?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Go ahead with usual care / Measure a heart failure blood marker / Order an exercise test with gas analysis / Delay for exercise training
- *It depends on:* activity score, whether joints or breathlessness limit activity, risk of the operation, known heart or lung disease, urgency, frailty
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AHA/ACC: perioperative cardiovascular management for noncardiac surgery
- *Documents:* [2026 AHA/ACC/ACS/ASNC/HRS/SCA/SCCT/SCMR/SVM Guideline for Perioperative Cardiovascular…](https://doi.org/10.1161/cir.0000000000001472) (2026)
- <sub>`anesth-208`, checked by an AI acting as a specialist</sub>

**Is a lung complication likely enough to prepare the lungs before major surgery?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Go ahead with usual care / Breathing exercises and lung treatment first / Change to a smaller operation or regional anesthesia / Go ahead with a monitored bed booked
- *It depends on:* age, low oxygen level, recent chest infection, anemia, upper belly or chest incision, expected length and urgency of surgery
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* Local policy
- *Documents:* [The ARISCAT score is a promising model to predict postoperative pulmonary complications after…](https://doi.org/10.1007/s00068-021-01826-6) (2022); [Lung-protective ventilation for the surgical patient: international expert panel-based…](https://doi.org/10.1016/j.bja.2019.08.017) (2019)
- <sub>`anesth-251`, draft</sub>

**Is kidney injury likely enough to change drugs and pressure targets before major noncardiac surgery?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Usual plan with routine creatinine / Hold kidney-harming drugs and set a higher pressure target / Add a urine marker and a kidney care bundle after surgery
- *It depends on:* eGFR, age and diabetes, ACE inhibitor or anti-inflammatory drug use, expected blood loss, emergency surgery, heart failure
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADQI/POQI: kidney injury after noncardiac surgery; KDIGO: acute kidney injury
- *Documents:* [Postoperative acute kidney injury in adult non-cardiac surgery: joint consensus report of the…](https://doi.org/10.1038/s41581-021-00418-2) (2021); [Biomarker-guided Intervention to Prevent Acute Kidney Injury After Major Surgery: The…](https://doi.org/10.1097/sla.0000000000002485) (2018)
- <sub>`anesth-252`, draft</sub>

**Upgrade a ward bed to step-down or ICU when the operation goes worse than planned?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Ward as planned / Longer recovery stay, then decide / Step-down unit / ICU
- *It depends on:* lowest blood pressure and heart rate, blood loss, vasopressor still running, oxygen level and lactate at the end, emergency surgery, frailty and other illness
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* SCCM: ICU admission and triage
- *Documents:* [Surgical Apgar score is strongly associated with postoperative ICU admission](https://doi.org/10.1038/s41598-020-80393-z) (2021)
- <sub>`anesth-255`, draft</sub>

**Go ahead when new atrial fibrillation is found on the morning of surgery?**

- *When:* Risk and prognosis · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Go ahead with rate control / Postpone for heart review / Do urgent surgery with closer monitoring
- *It depends on:* heart rate and pressure, symptoms, urgency of surgery, likely cause, stroke risk, heart disease known
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ACC: perioperative heart care
- <sub>`anesth-295`, draft</sub>

**Go ahead with major surgery in a frail older adult, or choose a lesser plan?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Surgery as planned / Strengthen first, then operate / Smaller procedure / Care without surgery
- *It depends on:* frailty score, cognition, what the patient values most, expected loss of independence, nutrition, benefit of surgery
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ASA: perioperative care of older adults; ACS: geriatric surgery
- *Documents:* [2025 American Society of Anesthesiologists Practice Advisory for Perioperative Care of Older…](https://doi.org/10.1097/aln.0000000000005172) (2025)
- <sub>`anesth-042`, checked by an AI acting as a specialist</sub>

**Operate now or wait until after birth when a pregnant patient needs nonobstetric surgery?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Operate now / Wait for the second trimester / Wait until after birth / Transfer to a hospital with obstetric care
- *It depends on:* weeks of pregnancy, harm from delay, site of surgery, infection or cancer, fetal monitoring and obstetric team on site, patient's wishes
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ACOG: nonobstetric surgery during pregnancy
- *Documents:* [ACOG Committee Opinion No. 775: Nonobstetric Surgery During Pregnancy](https://doi.org/10.1097/aog.0000000000003174) (2019)
- <sub>`anesth-209`, checked by an AI acting as a specialist</sub>

**Which stop-smoking treatment for a smoker booked for surgery within weeks?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Combination nicotine replacement plus counseling / Varenicline plus counseling / Quitline and advice alone
- *It depends on:* weeks until surgery, daily cigarettes and time to first one, past attempts, kidney function, vaping, wound or bone healing risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SPAQI: smoking cessation before surgery
- *Documents:* [Society for Perioperative Assessment and Quality Improvement (SPAQI) Consensus Statement on…](https://doi.org/10.1213/ane.0000000000004508) (2020)
- <sub>`anesth-210`, checked by an AI acting as a specialist</sub>

**Who follows up an abnormal preoperative test that won't stop surgery?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Anesthesia clinic books it / Written handover to the family doctor / Surgeon's team reviews at the first visit
- *It depends on:* test and size of the change, family doctor or none, patient told, symptoms, cancer or heart risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASA: preoperative assessment
- <sub>`anesth-300`, draft</sub>

</details>

<details>
<summary><b>Preoperative tests</b> (1)</summary>

**Order an ECG and blood tests before this low-risk operation?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* No tests / Only the test that fits the disease / Use results from recent months
- *It depends on:* heart or kidney disease, medicines, symptoms, recent results, type of surgery, age
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASA: preoperative testing; AHA/ACC: perioperative heart care
- <sub>`anesth-305`, draft</sub>

</details>

<details>
<summary><b>Procedural sedation</b> (5)</summary>

**Use nurse-given sedation or call anesthesia for this procedure?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Nurse-given moderate sedation / Anesthesia team present / General anesthesia with airway secured / No sedation
- *It depends on:* depth of sedation needed, heart and lung disease, sleep apnea and body mass index, airway exam, past failed sedation, opioid or alcohol tolerance
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASA: moderate procedural sedation; ASGE: sedation in endoscopy
- <sub>`anesth-043`, checked by an AI acting as a specialist</sub>

**Scan a small child by MRI awake, sedated or under general anesthesia?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Feed-and-sleep or play preparation without drugs / Sedation with a trained team / General anesthesia with airway secured / Shorter or different scan
- *It depends on:* age and developmental needs, length and urgency of scan, large tonsils or sleep apnea, heart or lung disease, reflux, fast scan or play preparation available
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: sedation of children for procedures
- *Documents:* [Guidelines for Monitoring and Management of Pediatric Patients Before, During, and After…](https://doi.org/10.1542/peds.2019-1000) (2019)
- <sub>`anesth-211`, checked by an AI acting as a specialist</sub>

**Act on a flattening carbon dioxide trace when oxygen level is still normal?**

- *When:* Monitor · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Stimulate and open the airway / Stop drugs and assist breathing / Give a reversal drug / Refit the sensor while watching the chest
- *It depends on:* waveform shape, chest movement, sensor position, last drug and time, extra oxygen in use, response to voice
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASA: moderate procedural sedation
- <sub>`anesth-044`, checked by an AI acting as a specialist</sub>

**Deepen, lighten or stop when a sedated patient becomes restless mid-procedure?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Check breathing and pause the procedure / Add local anesthetic or pain relief / Deepen with anesthesia help / Stop and rebook under general anesthesia
- *It depends on:* oxygen and carbon dioxide trace, pain or pressure from the procedure, drugs and doses so far, age and dementia, alcohol use, step of the procedure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASA: moderate procedural sedation
- <sub>`anesth-212`, checked by an AI acting as a specialist</sub>

**Give flumazenil when a patient stops responding after midazolam and an opioid?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Assist breathing and let it wear off / Naloxone first / Flumazenil with prolonged observation
- *It depends on:* breathing and oxygen, order and dose of drugs, long-term benzodiazepine use, seizure history, tricyclic antidepressant, response to naloxone
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASA: moderate procedural sedation; FDA: flumazenil label
- <sub>`anesth-213`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Recovery room flow</b> (4)</summary>

**Who gets the one monitored bed when several recovery patients need it?**

- *When:* Choose treatment · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Patient at highest risk overnight / Keep one patient in recovery longer / Move a stable ward patient out of a monitored bed
- *It depends on:* breathing pauses, bleeding risk, heart disease, opioid need, sleep apnea, time another bed opens
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASA: postanesthesia care; ASPAN: perianesthesia nursing standards
- <sub>`anesth-276`, draft</sub>

**Move a patient to the ward while still needing oxygen after anesthesia?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Move with oxygen and monitoring / Keep in recovery longer / Look for a cause first
- *It depends on:* oxygen level on air, usual oxygen level, drowsiness, opioid given, lung disease, monitoring on the ward
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASA: postanesthesia care
- <sub>`anesth-292`, draft</sub>

**Can this day-surgery patient skip the first recovery stage?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Go straight to the day-surgery lounge / Short stay in full recovery / Full recovery stay
- *It depends on:* awake and moving, oxygen level, blood pressure, pain, nausea, bleeding
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ASA: postanesthesia care; ASPAN: perianesthesia nursing standards
- <sub>`anesth-297`, draft</sub>

**Start the next operation when no recovery bed will be free at the end?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Start now / Delay to a set time / Recover in the operating room with trained staff / Swap the case order
- *It depends on:* expected end time, recovery discharges due, urgency, staff able to recover in the room, ICU need, patient already fasting
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASPAN: perianesthesia staffing
- <sub>`anesth-291`, draft</sub>

</details>

<details>
<summary><b>Recovery room problems</b> (8)</summary>

**Call the stroke team for new one-sided weakness or speech trouble in recovery?**

- *When:* Diagnose · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Stroke call and vessel imaging now / Check glucose and relaxant recovery while calling / Explain by the nerve block and recheck within minutes
- *It depends on:* last known well time, nerve block on that side, glucose, surgery type and bleeding risk, atrial fibrillation, relaxant recovery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Society for Neuroscience in Anesthesiology and Critical Care: perioperative stroke; AHA/ASA: acute ischemic stroke
- *Documents:* [Perioperative Neurological Evaluation and Management to Lower the Risk of Acute Stroke in…](https://doi.org/10.1161/cir.0000000000000968) (2021); [2026 Guideline for the Early Management of Patients With Acute Ischemic Stroke: A Guideline…](https://doi.org/10.1161/str.0000000000000513) (2026)
- <sub>`anesth-214`, checked by an AI acting as a specialist</sub>

**Order an urgent head scan when a patient does not wake after anesthesia?**

- *When:* Diagnose · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Check glucose, gases and drug effects now / CT with vessel imaging and stroke team call / EEG for hidden seizures
- *It depends on:* time since drugs stopped, pupils and limb movement, glucose and carbon dioxide, muscle relaxant recovery, stroke risk of the surgery, twitching
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Society for Neuroscience in Anesthesiology and Critical Care: perioperative stroke
- *Documents:* [Perioperative Neurological Evaluation and Management to Lower the Risk of Acute Stroke in…](https://doi.org/10.1161/cir.0000000000000968) (2021)
- <sub>`anesth-045`, checked by an AI acting as a specialist</sub>

**Move a patient with repeated breathing pauses in recovery to a monitored bed instead of the ward?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Longer recovery stay and recheck / Ward with continuous oxygen and breathing monitoring / Step-down unit or ICU / Ward with usual checks once events have stopped
- *It depends on:* number of breathing pauses or oxygen drops, known or suspected sleep apnea, sleepy yet reporting severe pain, opioid dose so far, CPAP available, monitoring on the ward
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASA: perioperative care in sleep apnea; ASA: postanesthetic care
- *Documents:* [Identification of patients at risk for postoperative respiratory complications using a…](https://doi.org/10.1097/aln.0b013e31819b5d70) (2009); [Predictors of Delayed Postoperative Respiratory Depression Assessed from Naloxone…](https://doi.org/10.1213/ane.0000000000000792) (2015)
- <sub>`anesth-254`, draft</sub>

**Give a blood pressure drug for very high pressure in recovery, or treat the trigger first?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Treat pain, bladder and breathing first / Short-acting IV drug now / Restart home tablets and recheck / Look for stroke or heart injury
- *It depends on:* pain score, full bladder, missed home tablets, bleeding-sensitive surgery, chest pain or neurologic signs, carbon dioxide and shivering
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ACC: perioperative cardiovascular management for noncardiac surgery
- *Documents:* [2026 AHA/ACC/ACS/ASNC/HRS/SCA/SCCT/SCMR/SVM Guideline for Perioperative Cardiovascular…](https://doi.org/10.1161/cir.0000000000001472) (2026); [The Management of Elevated Blood Pressure in the Acute Care Setting: A Scientific Statement…](https://doi.org/10.1161/hyp.0000000000000238) (2024)
- <sub>`anesth-215`, checked by an AI acting as a specialist</sub>

**Give naloxone for slow breathing and sleepiness in the recovery room?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stimulate and assist breathing / Naloxone in small steps / Reverse leftover muscle relaxant / Noninvasive ventilation
- *It depends on:* breathing rate and depth, response to voice, pupils, last opioid and time, muscle strength measurement, carbon dioxide level
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASA: postanesthetic care; Anesthesia Patient Safety Foundation: opioid-induced breathing problems
- <sub>`anesth-046`, checked by an AI acting as a specialist</sub>

**Put the tube back, use mask pressure or clear the airway when oxygen falls in recovery?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Open the airway, sit up and give oxygen / Mask pressure support / Reverse leftover relaxant or opioid / Reintubate now
- *It depends on:* airway noise and effort, wakefulness, measured relaxant recovery, chest sounds or ultrasound, obesity and sleep apnea, blood or vomit in the airway
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASA: postanesthetic care
- <sub>`anesth-216`, checked by an AI acting as a specialist</sub>

**Let a day-surgery patient go home before passing urine?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home with a return time if low risk / Wait and scan again / One-time catheter, then home / Home with a catheter and clinic visit
- *It depends on:* spinal used, hernia, bowel or pelvic surgery, bladder scan volume, prostate symptoms, fluids given, able to return
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASA: postanesthetic care
- <sub>`anesth-217`, checked by an AI acting as a specialist</sub>

**Let a patient leave after anesthesia when no responsible adult can escort or stay?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Postpone before anesthesia starts / Arrange a paid carer or medical transport / Keep overnight / Longer stay, then taxi after light sedation only
- *It depends on:* general anesthesia or light sedation, recovery score, sleep apnea and opioids, bleeding risk, home support, found before or after anesthesia
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ASA: postanesthetic care; Society for Ambulatory Anesthesia: ambulatory surgery discharge
- <sub>`anesth-218`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Rings and piercings</b> (1)</summary>

**Go ahead with surgery when a ring or piercing will not come off?**

- *When:* Risk and prognosis · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Cut it off with consent / Tape or cover it and go ahead / Replace with a plastic spacer
- *It depends on:* site near surgery or the cautery path, swelling expected, airway piercing, metal type, urgency, patient wishes
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* AORN: electrosurgery safety
- <sub>`anesth-293`, draft</sub>

</details>

<details>
<summary><b>Sleep apnea and surgery</b> (3)</summary>

**Delay surgery for a sleep study when screening suggests severe sleep apnea?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Proceed as if apnea is present / Delay for a sleep study / Start airway pressure therapy first
- *It depends on:* screening score, bicarbonate level or low daytime oxygen, heart failure or lung pressure, surgery type and urgency, opioid need, monitored bed available
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* Society of Anesthesia and Sleep Medicine: preoperative screening for sleep apnea
- <sub>`anesth-047`, checked by an AI acting as a specialist</sub>

**Which pain plan after painful surgery in severe sleep apnea?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Nerve block or catheter with non-opioids / Low-dose opioid as needed with monitoring / Spinal morphine with extended monitoring
- *It depends on:* surgery type, block possible, kidney function and bleeding risk, long-term opioid or sedative use, CPAP on the ward, monitored bed
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASA: perioperative care in sleep apnea
- <sub>`anesth-219`, checked by an AI acting as a specialist</sub>

**Send a patient with sleep apnea home the same day after general anesthesia?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Discharge with CPAP / Extended recovery stay, then decide / Admit with continuous oxygen monitoring
- *It depends on:* severity and CPAP use, pauses or low oxygen in recovery, opioid need, body mass index, airway surgery, adult at home
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASA: perioperative care in sleep apnea; Society for Ambulatory Anesthesia: sleep apnea
- <sub>`anesth-220`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Spinal and epidural</b> (13)</summary>

**Order an emergency MRI for leg weakness or back pain with fever after a spinal or epidural?**

- *When:* Diagnose · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Emergency MRI with neurosurgery alerted / Stop the infusion and recheck within the hour / Transfer to a center with MRI
- *It depends on:* hours since last dose, block returning after wearing off, back pain or fever, bladder or bowel loss, blood thinner timing, inflammatory markers
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASRA: regional anesthesia with antithrombotic drugs; ASRA: infection control in regional anesthesia
- *Documents:* [Regional anesthesia in the patient receiving antithrombotic or thrombolytic therapy: American…](https://doi.org/10.1136/rapm-2024-105766) (2026); [ASRA Pain Medicine consensus practice infection control guidelines for regional anesthesia and…](https://doi.org/10.1136/rapm-2024-105651) (2025)
- <sub>`anesth-048`, checked by an AI acting as a specialist</sub>

**Do an epidural blood patch for headache after a dural puncture?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Fluids and pain tablets first / Blood patch / Nerve block at the back of the head / Brain imaging first
- *It depends on:* worse on standing, days since puncture, effect on daily life or baby care, fever or blood thinner, focal signs or changed pattern, response to tablets
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASRA: postdural puncture headache
- *Documents:* [Evidence-based clinical practice guidelines on postdural puncture headache: a consensus report…](https://doi.org/10.1136/rapm-2023-104817) (2024)
- <sub>`anesth-050`, checked by an AI acting as a specialist</sub>

**Go ahead with a spinal or epidural in a patient with fever or a bloodstream infection?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Antibiotics first, then a single-shot spinal / General anesthesia / Nerve block away from the infection / Postpone surgery
- *It depends on:* source of infection, antibiotics already given, blood pressure and lactate, immune suppression, skin at the site, danger of general anesthesia
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASRA: infection control in regional anesthesia
- *Documents:* [ASRA Pain Medicine consensus practice infection control guidelines for regional anesthesia and…](https://doi.org/10.1136/rapm-2024-105651) (2025)
- <sub>`anesth-221`, checked by an AI acting as a specialist</sub>

**Place a spinal in a patient on a blood thinner, or use another anesthetic?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Place the spinal / Wait until the drug clears / General anesthesia / Superficial nerve block
- *It depends on:* drug and dose level, time since last dose, kidney function, platelet count or drug level, second blood thinner, danger of general anesthesia
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASRA: regional anesthesia with antithrombotic drugs
- *Documents:* [Regional anesthesia in the patient receiving antithrombotic or thrombolytic therapy: American…](https://doi.org/10.1136/rapm-2024-105766) (2026)
- <sub>`anesth-049`, checked by an AI acting as a specialist</sub>

**Use a spinal in a patient with severe narrowing of the aortic valve?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* General anesthesia with an arterial line / Slowly dosed spinal or epidural catheter with an arterial line / Nerve block with light sedation / Delay for valve assessment
- *It depends on:* valve area and gradient, fainting or breathlessness, heart function, surgery site and length, lung disease and airway, blood thinner use
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ACC: perioperative cardiovascular management for noncardiac surgery
- *Documents:* [2026 AHA/ACC/ACS/ASNC/HRS/SCA/SCCT/SCMR/SVM Guideline for Perioperative Cardiovascular…](https://doi.org/10.1161/cir.0000000000001472) (2026)
- <sub>`anesth-222`, checked by an AI acting as a specialist</sub>

**Use a spinal or epidural in a patient with multiple sclerosis or severe spinal stenosis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Epidural or spinal at the lowest effective dose / General anesthesia / Nerve block away from the spine
- *It depends on:* current deficits and recent relapse, imaging of the spinal canal, bladder function, lung or airway risk of general anesthesia, surgery type, patient's wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASRA: neurologic complications of regional anesthesia
- *Documents:* [The Second ASRA Practice Advisory on Neurologic Complications Associated With Regional…](https://doi.org/10.1097/aap.0000000000000286) (2015)
- <sub>`anesth-223`, checked by an AI acting as a specialist</sub>

**Repeat the spinal or change plan when the block is patchy or absent before surgery starts?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat the spinal at a reduced dose / Place an epidural or nerve block instead / General anesthesia / Wait and reposition, then retest
- *It depends on:* minutes since injection, block level and spread, dose already given, airway and stomach risk, urgency, length of surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASRA: neurologic complications of regional anesthesia
- <sub>`anesth-224`, checked by an AI acting as a specialist</sub>

**Reconnect, trim or remove an epidural catheter found disconnected?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Clean, trim and reconnect / Remove and change the pain plan / Remove and place a new one
- *It depends on:* time apart if known, fluid moved in the catheter, still clean, pain need, blood thinner timing, fever
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* ASRA: infection control in regional anesthesia
- <sub>`anesth-311`, draft</sub>

**Repeat an epidural blood patch when the headache returns?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat the patch / Brain and vein imaging first / Medicines and time / Imaging-guided patch at the leak
- *It depends on:* still worse on standing, hours since the first patch, new pattern or drowsiness, fever, blood thinner use, relief from the first patch
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASRA: postdural puncture headache
- *Documents:* [Evidence-based clinical practice guidelines on postdural puncture headache: a consensus report…](https://doi.org/10.1136/rapm-2023-104817) (2024)
- <sub>`anesth-225`, checked by an AI acting as a specialist</sub>

**Slow the epidural or treat another cause when pressure falls after major abdominal surgery?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Look for bleeding, sepsis or fluid loss first / Lower the infusion or its local anesthetic / Add a vasopressor and keep the epidural / Stop it and change pain plan
- *It depends on:* bleeding signs and hemoglobin trend, block height, urine output and lactate, heart rate, pain when infusion is lowered, fever
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Perioperative Quality Initiative: postoperative blood pressure
- <sub>`anesth-226`, checked by an AI acting as a specialist</sub>

**Stop the epidural and change to tablets today, or keep it another day?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Pause the infusion, give tablets and remove if comfortable / Keep it another day / Stop the infusion and scan urgently for weakness or infection signs, removing the catheter when clotting is safe
- *It depends on:* pain on moving, able to take tablets, leg weakness or low blood pressure, days in place, fever or redness at the site, last and next blood thinner dose, platelets and clotting
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASRA: regional anesthesia with antithrombotic drugs; ASRA: infection control in regional anesthesia
- *Documents:* [Regional anesthesia in the patient receiving antithrombotic or thrombolytic therapy: American…](https://doi.org/10.1136/rapm-2024-105766) (2026); [ASRA Pain Medicine consensus practice infection control guidelines for regional anesthesia and…](https://doi.org/10.1136/rapm-2024-105651) (2025)
- <sub>`anesth-266`, draft</sub>

**Which schedule for leg strength checks while an epidural is running?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Closer checks / Usual ward checks / Closer checks only after removal or a clot drug
- *It depends on:* blood thinner use, catheter site, infusion strength, numbness now, recent catheter removal, night staffing
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASRA: regional anesthesia with antithrombotic drugs
- <sub>`anesth-281`, draft</sub>

**Adjust the epidural by protocol, or call the anesthesiologist, when pain breaks through?**

- *When:* Monitor · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Adjust within the protocol / Call the anesthesiologist now / Give another pain drug and recheck
- *It depends on:* pain site, numb level, blood pressure, leg strength, catheter still in place, pump settings
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASRA: acute pain medicine; ASPMN: epidural analgesia nursing care
- <sub>`anesth-287`, draft</sub>

</details>

<details>
<summary><b>Spine pain</b> (15)</summary>

**Burn the facet joint nerves after test blocks relieve chronic back pain?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Exercise-based rehabilitation / Repeat the test block / Radiofrequency ablation
- *It depends on:* percent relief from test blocks, number of blocks, pain length, leg pain or nerve signs, past ablation result, implanted device
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASRA: facet joint interventions; VA/DoD: low back pain
- *Documents:* [Commonly used interventional procedures for non-cancer chronic spine pain: a clinical practice…](https://doi.org/10.1136/bmj-2024-079970) (2025)
- <sub>`anesth-052`, checked by an AI acting as a specialist</sub>

**Burn the neck facet joint nerves for lasting neck pain after test blocks?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue exercise-based care / Repeat the test block / Radiofrequency ablation / Look for another pain source
- *It depends on:* percent relief from test blocks, number of blocks, whiplash or trauma, arm pain or cord signs, relief from past ablation, blood thinner or implant
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASRA: cervical facet joint interventions
- *Documents:* [Consensus practice guidelines on interventions for cervical spine (facet) joint pain from a…](https://doi.org/10.1136/rapm-2021-103031) (2022); [Commonly used interventional procedures for non-cancer chronic spine pain: a clinical practice…](https://doi.org/10.1136/bmj-2024-079970) (2025)
- <sub>`anesth-227`, checked by an AI acting as a specialist</sub>

**Burn the nerve inside the vertebra for chronic low back pain with endplate changes?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Keep to exercise and psychological care / Basivertebral nerve ablation / Test facet or sacroiliac joints first / Surgical opinion
- *It depends on:* endplate changes on MRI, months of pain and failed care, leg symptoms, bone strength, skeletal maturity, other pain sources
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* American Society of Pain and Neuroscience: basivertebral nerve ablation; VA/DoD: low back pain
- *Documents:* [Best Practice Guidelines on the Diagnosis and Treatment of Vertebrogenic Pain with…](https://doi.org/10.2147/jpr.s378544) (2022)
- <sub>`anesth-228`, checked by an AI acting as a specialist</sub>

**Offer a neck epidural steroid injection for arm pain from a pinched nerve?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Exercise, drugs and time / Injection between the bones from behind / Surgical opinion / Nerve root injection with non-particulate steroid only
- *It depends on:* arm weakness or cord signs, weeks of pain, space around the cord on MRI, blood thinner use, diabetes, needle route and steroid type
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: epidural corticosteroid injection; NASS: cervical radiculopathy
- *Documents:* [Commonly used interventional procedures for non-cancer chronic spine pain: a clinical practice…](https://doi.org/10.1136/bmj-2024-079970) (2025)
- <sub>`anesth-229`, checked by an AI acting as a specialist</sub>

**Offer a spinal cord stimulator trial for leg pain that persists after back surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue rehabilitation and drugs / Trial stimulator / Repeat surgical opinion / Pain psychology first
- *It depends on:* nerve-type pain, surgically fixable cause, depression or substance use, opioid dose, infection or bleeding risk, future MRI needs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASRA: patient selection for spinal cord stimulation; CMS: electrical nerve stimulators
- *Documents:* [Evidence-based consensus guidelines on patient selection and trial stimulation for spinal cord…](https://doi.org/10.1136/rapm-2022-104097) (2023)
- <sub>`anesth-053`, checked by an AI acting as a specialist</sub>

**Offer an epidural steroid injection for sciatica that is not settling?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Exercise and time / Steroid injection / Surgical opinion / Nerve pain drug trial
- *It depends on:* weeks of pain, weakness or bladder change, imaging matches the pain, anticoagulant use, diabetes, patient goals
- *AI:* ● recommends. Today: early research
- *Guidance to check:* VA/DoD: low back pain; NASS: lumbar disc herniation
- *Documents:* [Commonly used interventional procedures for non-cancer chronic spine pain: a clinical practice…](https://doi.org/10.1136/bmj-2024-079970) (2025)
- <sub>`anesth-051`, checked by an AI acting as a specialist</sub>

**Offer an implanted spinal drug pump for severe chronic noncancer pain when other care has failed?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue care without an implant / Trial of spinal drug, then pump / Spinal cord stimulator instead / Taper opioids within a pain program
- *It depends on:* pain diagnosis, treatments and stimulation already tried, opioid dose and side effects, psychological assessment, infection or bleeding risk, ability to attend refills
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* International Neuromodulation Society: intrathecal drug delivery for noncancer pain
- *Documents:* [The Polyanalgesic Consensus Conference (PACC)®: Intrathecal Drug Delivery Guidance on Safety…](https://doi.org/10.1016/j.neurom.2024.03.003) (2024)
- <sub>`anesth-230`, checked by an AI acting as a specialist</sub>

**Which treatment for sacroiliac joint pain when exercise and tablets fail?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* More exercise-based rehabilitation / Steroid injection in or around the joint / Heat ablation of the joint's nerves / Surgical opinion on fusion
- *It depends on:* relief from test injections, positive exam maneuvers, past lumbar fusion, inflammatory arthritis signs, diabetes, past injection results
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASRA: sacroiliac joint pain; VA/DoD: low back pain
- *Documents:* [Consensus practice guidelines on sacroiliac joint complex pain from a multispecialty,…](https://doi.org/10.1093/pm/pnaf129) (2025); [Multisociety multispecialty consensus recommendations on corticosteroid injections for facet…](https://doi.org/10.1136/rapm-2025-107347) (2026); [Commonly used interventional procedures for non-cancer chronic spine pain: a clinical practice…](https://doi.org/10.1136/bmj-2024-079970) (2025)
- <sub>`anesth-231`, checked by an AI acting as a specialist</sub>

**Which treatment for walking leg pain from spinal stenosis when surgery is risky or unwanted?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Exercise program / Epidural injection / Needle-based ligament trimming or a spacer / Surgical decompression
- *It depends on:* walking distance, number of narrowed levels, slipped vertebra, thickened ligament, bone density, weakness or bladder change
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NASS: lumbar spinal stenosis; CMS: image-guided lumbar decompression
- <sub>`anesth-232`, checked by an AI acting as a specialist</sub>

**Implant a permanent spinal cord stimulator after the trial period?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Implant the system / Repeat or extend the trial / Try another stimulator type / Do not implant and return to rehabilitation
- *It depends on:* percent pain relief, walking and sleep during the trial, opioid use during the trial, infection or lead movement, mood and expectations, future MRI needs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASRA: patient selection for spinal cord stimulation; CMS: electrical nerve stimulators
- *Documents:* [Evidence-based consensus guidelines on patient selection and trial stimulation for spinal cord…](https://doi.org/10.1136/rapm-2022-104097) (2023)
- <sub>`anesth-269`, draft</sub>

**Offer a spinal cord stimulator for chronic back pain when no operation is suitable?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue rehabilitation and psychological care / Stimulator trial / Treat a facet or endplate source first / Second surgical opinion
- *It depends on:* months of failed care, leg pain as well, surgeon's opinion, depression or substance use, opioid dose, facet or endplate pain source
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* North American Neuromodulation Society: epidural stimulation for chronic pain
- *Documents:* [Evidence-Based Clinical Practice Guidelines on Epidural Stimulation for Chronic Pain: A…](https://doi.org/10.1016/j.neurom.2026.08.009) (2026)
- <sub>`anesth-270`, draft</sub>

**Stop a blood thinner before a spine injection or stimulator trial?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue for a low-risk procedure / Stop for the advised interval with prescriber agreement / Choose a lower-risk procedure / Do not do the procedure
- *It depends on:* drug and reason for it, clot risk if stopped, bleeding risk class of the procedure, kidney function, second antiplatelet drug, prescriber's agreement
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASRA: antithrombotic drugs and interventional pain procedures
- *Also faced in:* [Rehabilitation medicine](rehabilitation-medicine.md)
- <sub>`anesth-233`, checked by an AI acting as a specialist</sub>

**Remove a spinal cord stimulator or pump when its wound looks infected?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Antibiotics and close review for a surface infection / Remove all parts and culture / Emergency spine imaging first / Bridge pump drug by another route, then remove
- *It depends on:* fever and blood markers, redness only or pus, days since implant, back pain or new weakness, device pocket ultrasound, drug in the pump
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASRA: infection control in regional anesthesia
- *Documents:* [ASRA Pain Medicine consensus practice infection control guidelines for regional anesthesia and…](https://doi.org/10.1136/rapm-2024-105651) (2025)
- <sub>`anesth-234`, checked by an AI acting as a specialist</sub>

**Reprogram, revise or remove a spinal cord stimulator that no longer helps?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Reprogram or change waveform / Revise the lead or change device type / Remove the system / Look for new spine disease first
- *It depends on:* lead position on X-ray, device function check, new pain or neurologic signs, opioid use, need for MRI, patient's goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* International Neuromodulation Society: stimulator salvage
- *Documents:* [The Neurostimulation Appropriateness Consensus Committee (NACC)®: Recommendations for Spinal…](https://doi.org/10.1016/j.neurom.2024.04.006) (2024)
- <sub>`anesth-235`, checked by an AI acting as a specialist</sub>

**Repeat an epidural steroid injection when relief from the last one has worn off?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Return to exercise without another injection / Repeat once if relief was large and lasting / Surgical opinion / New MRI for changed signs
- *It depends on:* percent and weeks of relief, function gained, injections in the past year, diabetes or weak bones, new weakness or bladder change, surgery being planned
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CMS: epidural steroid injections; NASS: lumbar disc herniation
- *Documents:* [Commonly used interventional procedures for non-cancer chronic spine pain: a clinical practice…](https://doi.org/10.1136/bmj-2024-079970) (2025)
- <sub>`anesth-271`, draft</sub>

</details>

<details>
<summary><b>Stomach contents and aspiration</b> (7)</summary>

**Is the stomach empty enough to go ahead with planned anesthesia?**

- *When:* Risk and prognosis · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Proceed as planned / Intubate with rapid sequence / Delay the case / Empty the stomach by tube first
- *It depends on:* time and type of last intake, stomach ultrasound, nausea or bloating, GLP-1 drug or gastroparesis, pregnancy or bowel obstruction, urgency
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ASA: preoperative fasting
- *Documents:* [2023 American Society of Anesthesiologists Practice Guidelines for Preoperative Fasting:…](https://doi.org/10.1097/aln.0000000000004381) (2023)
- <sub>`anesth-054`, checked by an AI acting as a specialist</sub>

**Scan the stomach with ultrasound when fasting is in doubt?**

- *When:* Risk and prognosis · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Scan and decide / Treat as a full stomach / Delay surgery
- *It depends on:* last food and drink, GLP-1 drug, diabetes, urgency, trained operator, body size
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASA: preoperative fasting
- <sub>`anesth-306`, draft</sub>

**Give an antibiotic straight after witnessed aspiration during anesthesia?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch without antibiotic / Start only if infection signs appear / Start now for feculent material
- *It depends on:* hours since event, fever and oxygen need, feculent or infected material, bowel obstruction or acid-lowering drugs, immune suppression, X-ray change
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`anesth-236`, checked by an AI acting as a specialist</sub>

**Let a healthy child drink clear fluid until shortly before surgery?**

- *When:* Dose and deliver · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Encourage clear fluid close to surgery / Keep the longer clear-fluid fast / Longer individual fast for high-risk children
- *It depends on:* age, time of last solids or milk, reflux or slow stomach, planned airway, list order certainty, local fasting rule
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASA: preoperative fasting; Canadian Pediatric Anesthesia Society: clear fluid fasting in children
- *Documents:* [2023 American Society of Anesthesiologists Practice Guidelines for Preoperative Fasting:…](https://doi.org/10.1097/aln.0000000000004381) (2023)
- <sub>`anesth-237`, checked by an AI acting as a specialist</sub>

**Use cricoid pressure during rapid sequence intubation?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Leave it out / Apply it, and release it if the view is poor / Head-up position with stomach suction instead
- *It depends on:* aspiration risk, pregnancy, predicted hard airway, trained helper, neck injury, active vomiting
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Canadian Airway Focus Group: difficult airway management; ASA: difficult airway management
- *Documents:* [Canadian Airway Focus Group updated consensus-based recommendations for management of the…](https://doi.org/10.1007/s12630-021-02008-z) (2021)
- <sub>`anesth-238`, checked by an AI acting as a specialist</sub>

**Cancel or continue surgery after stomach contents enter the airway at induction?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Suction, intubate and continue urgent surgery / Suction by scope, then decide / Wake or ventilate and postpone
- *It depends on:* urgency of surgery, oxygen level and lung pressures, solid or liquid material, amount seen below the cords, wheeze, heart and lung reserve
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`anesth-239`, checked by an AI acting as a specialist</sub>

**Send a day-surgery patient home after aspiration if oxygen level is normal?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Discharge after some hours without symptoms / Overnight observation / Admit to a monitored bed
- *It depends on:* oxygen level on room air, cough or wheeze, X-ray, hours watched, lung disease, adult help and distance from hospital
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`anesth-240`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Surgical bleeding</b> (10)</summary>

**Give tranexamic acid before major surgery to a patient with a past clot, stent or seizures?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Give it into the vein / Apply it in the wound only / Leave it out
- *It depends on:* expected blood loss, time since clot or stent, seizure history, kidney function, type of surgery, anemia or refusal of blood
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASA: perioperative blood management; FDA: tranexamic acid label
- *Documents:* [Fragility Index Analysis of the 2018 Clinical Practice Guidelines on Tranexamic Acid Use in…](https://doi.org/10.1016/j.arth.2024.09.015) (2025)
- *Also faced in:* [Orthopedics and sports medicine](orthopedics-and-sports-medicine.md)
- <sub>`anesth-241`, checked by an AI acting as a specialist</sub>

**Is transfusion likely enough to order a type and screen or have red cells ready before surgery?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* No blood bank test / Type and screen only / Crossmatched red cells ready / Red cells in the room with blood salvage set up
- *It depends on:* hemoglobin, usual transfusion rate for the operation, bleeding disorder or anticoagulant, past red cell antibodies, emergency or repeat surgery, time to get blood from the blood bank
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ASA: perioperative blood management
- *Documents:* [Personalized Surgical Transfusion Risk Prediction Using Machine Learning to Guide Preoperative…](https://doi.org/10.1097/aln.0000000000004139) (2022)
- <sub>`anesth-258`, draft</sub>

**Go ahead with high-blood-loss surgery when the patient refuses transfusion?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Proceed with an agreed blood-free plan / Build up hemoglobin first / Smaller or staged operation / Transfer to an experienced team
- *It depends on:* private confirmation of wishes, products and salvage accepted, hemoglobin, expected blood loss, urgency, age and capacity
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ASA: ethical guidelines for anesthesia care
- <sub>`anesth-056`, checked by an AI acting as a specialist</sub>

**Reverse a factor Xa blocker before emergency surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Operate now and treat bleeding if it occurs / Give prothrombin complex concentrate / Wait for the drug to clear
- *It depends on:* time since last dose, drug level, kidney function, bleeding risk of the operation, how long surgery can wait, clot risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC: bleeding on oral anticoagulants; AHA/ACC: perioperative cardiovascular management for noncardiac surgery
- *Documents:* [2026 AHA/ACC/ACS/ASNC/HRS/SCA/SCCT/SCMR/SVM Guideline for Perioperative Cardiovascular…](https://doi.org/10.1161/cir.0000000000001472) (2026)
- <sub>`anesth-055`, checked by an AI acting as a specialist</sub>

**Give platelets for bleeding after bypass when the platelet count is normal?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Look for a surgical source and fix other clotting faults first / Give platelets / Give desmopressin
- *It depends on:* speed of bleeding, recent aspirin or clopidogrel, platelet function test, bypass time, clot strength test, surgical bleeding point found
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AABB: platelet transfusion; STS: patient blood management
- *Documents:* [STS/SCA/AmSECT/SABM Update to the Clinical Practice Guidelines on Patient Blood Management](https://doi.org/10.1182/ject-2100053) (2021); [Platelet Transfusion: 2025 AABB and ICTMG International Clinical Practice Guidelines](https://doi.org/10.1001/jama.2025.7529) (2025)
- <sub>`anesth-242`, checked by an AI acting as a specialist</sub>

**Keep hemoglobin higher than usual during surgery in a patient with a recent heart attack?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Usual lower trigger / Higher trigger, one unit at a time / Transfuse only for signs of poor oxygen supply
- *It depends on:* days since heart attack, current hemoglobin and trend, ST changes or troponin rise, heart failure and fluid tolerance, blood loss still expected, consent to transfusion
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AABB: red cell transfusion in acute myocardial infarction
- *Documents:* [Red Cell Transfusion in Acute Myocardial Infarction: AABB International Clinical Practice…](https://doi.org/10.7326/annals-25-00706) (2025)
- <sub>`anesth-243`, checked by an AI acting as a specialist</sub>

**Transfuse red cells now during surgery, or hold off?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Give one unit and recheck / Start the massive transfusion protocol / Use salvaged blood / Hold and recheck soon
- *It depends on:* hemoglobin trend, speed of bleeding, blood pressure and lactate, heart disease, blood salvage available, patient consent
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AABB: red cell transfusion; ASA: perioperative blood management
- *Documents:* [Red Blood Cell Transfusion: 2023 AABB International Guidelines](https://doi.org/10.1001/jama.2023.12914) (2023)
- <sub>`anesth-057`, checked by an AI acting as a specialist</sub>

**Use blood salvage during cancer surgery or a heavily bleeding cesarean?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Donor blood only / Collect now and process if enough is lost / Salvage and return through a white cell filter
- *It depends on:* expected and actual blood loss, tumor or bowel contents in the field, mother's RhD type, refusal of donor blood, rare antibodies, filter and trained staff available
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASA: perioperative blood management
- <sub>`anesth-244`, checked by an AI acting as a specialist</sub>

**Which clotting product comes next when bleeding continues after initial transfusion?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Fibrinogen or cryoprecipitate / Platelets / Plasma or clotting factor concentrate / Protamine or an antifibrinolytic
- *It depends on:* clot strength test results, fibrinogen, platelet count, calcium and temperature, recent heparin or anticoagulant, clot history
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ASA: perioperative blood management; SCA: patient blood management
- *Documents:* [Cardiac Surgical Bleeding, Transfusion, and Quality Metrics: Joint Consensus Statement by the…](https://doi.org/10.1016/j.athoracsur.2024.06.039) (2025)
- <sub>`anesth-058`, checked by an AI acting as a specialist</sub>

**Treat new low pressure or dark urine during transfusion under anesthesia as a transfusion reaction?**

- *When:* Monitor · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Stop the unit, recheck identity and treat as wrong blood / Stop the unit and treat as severe allergy or lung injury / Stop the unit, take cultures and treat as infected blood / Stop the unit and treat bleeding with emergency blood while it is checked
- *It depends on:* time since unit started, unit and wristband match, wheeze rash or falling oxygen, temperature rise, oozing from all sites, other causes such as bleeding or antibiotic
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AABB: transfusion reactions; Society for Pediatric Anesthesia: critical event checklists
- <sub>`anesth-245`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Taking the tube out</b> (1)</summary>

**Take the breathing tube out while deeply asleep, or once fully awake?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Deeply asleep / Fully awake / Swap to a supraglottic airway then wake
- *It depends on:* hard airway, full stomach, asthma, child with a cold, coughing harmful to the repair, recovery staff skill
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASA: airway management; SPA: pediatric anesthesia
- <sub>`anesth-310`, draft</sub>

</details>

<details>
<summary><b>Vascular and organ transplant anesthesia</b> (5)</summary>

**Use local or general anesthesia to repair a ruptured abdominal aortic aneurysm?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Local anesthesia for a stent graft, converting if needed / Local until a balloon or graft controls bleeding, then general / General anesthesia only once draped and ready to clamp
- *It depends on:* consciousness and blood pressure, stent graft suitability on CT, ability to lie still, belly pressure, airway risk, team ready to open
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SVS: abdominal aortic aneurysm
- *Documents:* [The Society for Vascular Surgery practice guidelines on the care of patients with an abdominal…](https://doi.org/10.1016/j.jvs.2017.10.044) (2018)
- <sub>`anesth-246`, checked by an AI acting as a specialist</sub>

**Which intravenous fluid during a kidney transplant?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Balanced salt solution / Normal saline / Balanced solution with albumin added
- *It depends on:* potassium, acid level, blood volume and last dialysis, heart failure, living or deceased donor kidney, urine output after clamp release
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`anesth-247`, checked by an AI acting as a specialist</sub>

**Give a vasopressor or octreotide first for sudden low pressure in carcinoid tumor surgery?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Vasopressor first, octreotide added / Octreotide first / Treat bleeding, allergy or heart failure instead
- *It depends on:* flushing or wheeze, tumor handling, blood loss, heart valve disease from carcinoid, long-acting somatostatin drug in use, response to first vasopressor
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: gastroenteropancreatic neuroendocrine tumor symptoms
- *Documents:* [International expert consensus on perioperative management of carcinoid crisis](https://doi.org/10.1093/bjsopen/zrag159) (2026); [Symptom Management for Well-Differentiated Gastroenteropancreatic Neuroendocrine Tumors: ASCO…](https://doi.org/10.1200/op-25-00133) (2026)
- <sub>`anesth-248`, checked by an AI acting as a specialist</sub>

**Which action first when blood pressure surges during adrenal tumor removal?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Ask the surgeon to stop and deepen anesthesia / Fast vasodilator / Magnesium / Add a beta blocker after vasodilation
- *It depends on:* surgeon handling the tumor, heart rate and rhythm, preparation with blocking drugs, heart function, magnesium given, vein already clamped
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Endocrine Society: pheochromocytoma and paraganglioma
- <sub>`anesth-249`, checked by an AI acting as a specialist</sub>

**Which first treatment when blood pressure collapses as the new liver is reperfused?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Calcium and bicarbonate for high potassium / Epinephrine or norepinephrine / Methylene blue for vessel dilation / Treat a clot or bleeding
- *It depends on:* potassium and ECG, calcium and acid level, right heart and clot on echo, bleeding, vasopressor doses, temperature
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`anesth-250`, checked by an AI acting as a specialist</sub>

</details>

## Documents behind this page

181 of 316 decisions name a document. When one of these changes, the decisions that use it need another look.

<details>
<summary>See all 126 documents</summary>

| Document | From | Decisions | How far AI read it |
| :--- | :--- | ---: | :--- |
| [2026 AHA/ACC/ACS/ASNC/HRS/SCA/SCCT/SCMR/SVM Guideline for Perioperative Cardiovascular Management for Noncardiac Surgery: A Report of the American College of Cardiology/American Heart Association Joint Committee on Clinical Practice Guidelines](https://doi.org/10.1161/cir.0000000000001472) (2026) | AHA/ACC | 14 | AI read the summary |
| [CDC Clinical Practice Guideline for Prescribing Opioids for Pain - United States, 2022](https://doi.org/10.15585/mmwr.rr7103a1) (2022) | CDC | 12 | AI opened the full text |
| [Canadian Airway Focus Group updated consensus-based recommendations for management of the difficult airway: part 2. Planning and implementing safe management of the patient with an anticipated difficult airway](https://doi.org/10.1007/s12630-021-02008-z) (2021) | Canadian Airway Focus Group | 8 | AI opened the full text |
| [2022 American Society of Anesthesiologists Practice Guidelines for Management of the Difficult Airway](https://doi.org/10.1097/aln.0000000000004002) (2022) | ASA | 6 | AI read the summary |
| [Commonly used interventional procedures for non-cancer chronic spine pain: a clinical practice guideline](https://doi.org/10.1136/bmj-2024-079970) (2025) | BMJ Rapid Recommendations panel | 6 | AI read the summary |
| [Regional anesthesia in the patient receiving antithrombotic or thrombolytic therapy: American Society of Regional Anesthesia and Pain Medicine Evidence-Based Guidelines (fifth edition)](https://doi.org/10.1136/rapm-2024-105766) (2026) | ASRA | 6 | AI saw it only in search results |
| [2025 American Society of Anesthesiologists Practice Advisory for Perioperative Care of Older Adults Scheduled for Inpatient Surgery](https://doi.org/10.1097/aln.0000000000005172) (2025) | ASA | 5 | AI saw it only in search results |
| [ASRA Pain Medicine consensus practice infection control guidelines for regional anesthesia and pain medicine](https://doi.org/10.1136/rapm-2024-105651) (2025) | ASRA | 5 | AI read the summary |
| [Fifth Consensus Guidelines for the Management of Postoperative Nausea and Vomiting: Executive Summary](https://doi.org/10.1213/ane.0000000000007816) (2026) | American Society for Enhanced Recovery and partners | 5 | AI saw it only in search results |
| [Neuroanesthetic Emergencies: Critical Event Treatment Guides](https://neuroanesthesia.stanford.edu/sites/g/files/sbiybj26536/files/media/file/neuroanesthetic_emergencies.pdf) (2018) | SNACC | 5 | AI saw it only in search results |
| [2023 American Society of Anesthesiologists Practice Guidelines for Monitoring and Antagonism of Neuromuscular Blockade: A Report by the American Society of Anesthesiologists Task Force on Neuromuscular Blockade](https://doi.org/10.1097/aln.0000000000004379) (2023) | ASA | 4 | AI read the summary |
| [Cardiac Implantable Electronic Device Management (corrected)](https://doi.org/10.1097/aln.0000000000002821) (2020) | ASA | 4 | AI saw it only in search results |
| [Complex Regional Pain Syndrome: Practical Diagnostic and Treatment Guidelines, 5th Edition](https://doi.org/10.1093/pm/pnac046) (2022) | Reflex Sympathetic Dystrophy Syndrome Association | 4 | AI opened the full text |
| [Periprocedural Management and Multidisciplinary Care Pathways for Patients With Cardiac Implantable Electronic Devices: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/cir.0000000000001264) (2024) | AHA | 4 | AI read the summary |
| [American Society for Enhanced Recovery and Perioperative Quality Initiative Joint Consensus Statement on the Role of Neuromonitoring in Perioperative Outcomes: Electroencephalography](https://doi.org/10.1213/ane.0000000000004502) (2020) | ASER/POQI | 3 | AI read the summary |
| [Anaphylaxis: A 2023 practice parameter update](https://doi.org/10.1016/j.anai.2023.09.015) (2024) | AAAAI/ACAAI | 3 | AI read the summary |
| [Canadian Airway Focus Group updated consensus-based recommendations for management of the difficult airway: part 1. Difficult airway management encountered in an unconscious patient](https://doi.org/10.1007/s12630-021-02007-0) (2021) | Canadian Airway Focus Group | 3 | AI read the summary |
| [Evidence-based clinical practice guidelines on postdural puncture headache: a consensus report from a multisociety international working group](https://doi.org/10.1136/rapm-2023-104817) (2024) | ASRA and partner societies | 3 | AI read the summary |
| [Perioperative Neurological Evaluation and Management to Lower the Risk of Acute Stroke in Patients Undergoing Noncardiac, Nonneurological Surgery: A Scientific Statement From the American Heart Association/American Stroke Association](https://doi.org/10.1161/cir.0000000000000968) (2021) | AHA/ASA (stroke) | 3 | AI read the summary |
| [STS/SCA/AmSECT Clinical Practice Guidelines: Anticoagulation during Cardiopulmonary Bypass](https://pmc.ncbi.nlm.nih.gov/articles/PMC5850589) (2018) | STS/SCA/AmSECT | 3 | AI saw it only in search results |
| [The Second ASRA Practice Advisory on Neurologic Complications Associated With Regional Anesthesia and Pain Medicine: Executive Summary 2015](https://doi.org/10.1097/aap.0000000000000286) (2015) | ASRA | 3 | AI read the summary |
| [VA/DoD Clinical Practice Guideline for the Use of Opioids in the Management of Chronic Pain](https://www.healthquality.va.gov/guidelines/Pain/cot/VADoDOpioidsCPG.pdf) (2022) | VA/DoD | 3 | AI saw it only in search results |
| [16. Diabetes Care in the Hospital: Standards of Care in Diabetes-2027](https://doi.org/10.2337/dc27-s016) (2027) | ADA | 2 | AI read the summary |
| [2023 American Society of Anesthesiologists Practice Guidelines for Preoperative Fasting: Carbohydrate-containing Clear Liquids with or without Protein, Chewing Gum, and Pediatric Fasting Duration-A Modular Update of the 2017 American Society of Anesthesiologists Practice Guidelines for Preoperative Fasting](https://doi.org/10.1097/aln.0000000000004381) (2023) | ASA | 2 | AI read the summary |
| [2026 American Society of Anesthesiologists Practice Guideline on Perioperative Pain Management Using Local and Regional Analgesia for Cardiothoracic Surgeries, Mastectomy, and Abdominal Surgeries](https://doi.org/10.1097/aln.0000000000005790) (2026) | ASA | 2 | AI read the summary |
| [2026 Guideline for the Early Management of Patients With Acute Ischemic Stroke: A Guideline From the American Heart Association/American Stroke Association](https://doi.org/10.1161/str.0000000000000513) (2026) | AHA/ASA | 2 | AI read the summary |
| [2027 American Society of Anesthesiologists Practice Advisory for Preoperative Assessment and Optimization](https://doi.org/10.1097/aln.0000000000006371) (2027) | ASA | 2 | AI read the summary |
| [Care of the Pediatric Patient for Ambulatory Tonsillectomy With or Without Adenoidectomy: Position Statement](https://urmcpublic-lb1.urmc.rochester.edu/MediaLibraries/URMCMedia/Anesthesiology/documents/Care-of-the-Pediatric-Patient-for-Ambulatory-Tonsillectomy-With-or-Without-Adenoidectomy-The-Society-for-Ambulatory-Anesthesia-Position-Statement-1.pdf) (2024) | SAMBA | 2 | AI saw it only in search results |
| [Clinical Practice Guideline: Tonsillectomy in Children (Update)](https://doi.org/10.1177/0194599818801757) (2019) | American Academy of Otolaryngology-Head and Neck Surgery | 2 | AI read the summary |
| [Evaluation and Management of Pulmonary Hypertension in Noncardiac Surgery: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/cir.0000000000001136) (2023) | AHA | 2 | AI read the summary |
| [Evidence-based consensus guidelines on patient selection and trial stimulation for spinal cord stimulation therapy for chronic non-cancer pain](https://doi.org/10.1136/rapm-2022-104097) (2023) | ASRA | 2 | AI opened the full text |
| [Lung-protective ventilation for the surgical patient: international expert panel-based consensus recommendations](https://doi.org/10.1016/j.bja.2019.08.017) (2019) | International expert panel | 2 | AI read the summary |
| [Perioperative Management of Antithrombotic Therapy: An American College of Chest Physicians Clinical Practice Guideline](https://doi.org/10.1016/j.chest.2022.07.025) (2022) | CHEST | 2 | AI read the summary |
| [Postoperative Apnea and Former Preterm Infant: Evolving Evidence for Management](https://www.apsf.org/article/postoperative-apnea-and-former-preterm-infant-evolving-evidence-for-management/) (2025) | APSF | 2 | AI saw it only in search results |
| [Preoperative Management of Medications for Psychiatric Diseases: Society for Perioperative Assessment and Quality Improvement Consensus Statement](https://doi.org/10.1016/j.mayocp.2021.11.011) (2022) | SPAQI | 2 | AI read the summary |
| [STS/SCA/AmSECT/SABM Update to the Clinical Practice Guidelines on Patient Blood Management](https://doi.org/10.1182/ject-2100053) (2021) | STS/SCA/AmSECT/SABM | 2 | AI saw it only in search results |
| [Society of Critical Care Medicine Clinical Practice Guidelines for Rapid Sequence Intubation in the Critically Ill Adult Patient](https://doi.org/10.1097/ccm.0000000000006000) (2023) | SCCM | 2 | AI read the summary |
| [The ASAM National Practice Guideline for the Treatment of Opioid Use Disorder: 2020 Focused Update](https://doi.org/10.1097/adm.0000000000000633) (2020) | ASAM | 2 | AI saw it only in search results |
| [The American Psychiatric Association Practice Guideline for the Prevention and Treatment of Delirium](https://doi.org/10.1176/appi.ajp.25182013) (2025) | APA | 2 | AI saw it only in search results |
| [The Polyanalgesic Consensus Conference (PACC)®: Intrathecal Drug Delivery Guidance on Safety and Therapy Optimization When Treating Chronic Noncancer Pain](https://doi.org/10.1016/j.neurom.2024.03.003) (2024) | International Neuromodulation Society | 2 | AI read the summary |
| [12. Retinopathy, Neuropathy, and Foot Care: Standards of Care in Diabetes-2027](https://doi.org/10.2337/dc27-s012) (2027) | ADA | 1 | AI read the summary |
| [2022 American College of Rheumatology/American Association of Hip and Knee Surgeons Guideline for the Perioperative Management of Antirheumatic Medication in Patients With Rheumatic Diseases Undergoing Elective Total Hip or Total Knee Arthroplasty](https://doi.org/10.1002/acr.24893) (2022) | ACR/AAHKS | 1 | AI read the summary |
| [ACG Clinical Guideline: Perioperative Risk Assessment and Management in Patients With Cirrhosis](https://doi.org/10.14309/ajg.0000000000003616) (2025) | ACG | 1 | AI read the summary |
| [ACOG Clinical Practice Guideline No. 10:Intrapartum Fetal Heart Rate Monitoring: Interpretation and Management](https://doi.org/10.1097/aog.0000000000006049) (2025) | ACOG | 1 | AI read the summary |
| [ACOG Committee Opinion No. 775: Nonobstetric Surgery During Pregnancy](https://doi.org/10.1097/aog.0000000000003174) (2019) | ACOG | 1 | AI read the summary |
| [ASRA Pain Medicine consensus guidelines on the management of the perioperative patient on cannabis and cannabinoids](https://doi.org/10.1136/rapm-2022-104013) (2023) | ASRA | 1 | AI read the summary |
| [Ambulatory Surgery SPA Case Guide](https://www2.pedsanesthesia.org/case-guides/Ambulatory_Surgery_SPA_Case_Guide_42225.pdf) | SPA | 1 | AI saw it only in search results |
| [American Academy of Orthopaedic Surgeons Clinical Practice Guideline Summary of Surgical Management of Osteoarthritis of the Knee](https://doi.org/10.5435/jaaos-d-23-00338) (2023) | AAOS | 1 | AI read the summary |
| [American Geriatrics Society 2023 updated AGS Beers Criteria® for potentially inappropriate medication use in older adults](https://doi.org/10.1111/jgs.18372) (2023) | AGS | 1 | AI opened the full text |
| [American Society of Regional Anesthesia and Pain Medicine Local Anesthetic Systemic Toxicity checklist: 2020 version](https://doi.org/10.1136/rapm-2020-101986) (2021) | ASRA | 1 | AI read the summary |
| [Best Practice Guidelines on the Diagnosis and Treatment of Vertebrogenic Pain with Basivertebral Nerve Ablation from the American Society of Pain and Neuroscience](https://doi.org/10.2147/jpr.s378544) (2022) | American Society of Pain and Neuroscience | 1 | AI read the summary |
| [Best Practices for Dorsal Root Ganglion Stimulation for Chronic Pain: Guidelines from the American Society of Pain and Neuroscience](https://doi.org/10.2147/jpr.s364370) (2023) | American Society of Pain and Neuroscience | 1 | AI read the summary |
| [Biomarker-guided Intervention to Prevent Acute Kidney Injury After Major Surgery: The Prospective Randomized BigpAK Study](https://doi.org/10.1097/sla.0000000000002485) (2018) | BigpAK trial | 1 | AI read the summary |
| [Cardiac Surgical Bleeding, Transfusion, and Quality Metrics: Joint Consensus Statement by the Enhanced Recovery After Surgery Cardiac Society and Society for the Advancement of Patient Blood Management](https://doi.org/10.1016/j.athoracsur.2024.06.039) (2025) | ERAS Cardiac Society/SABM | 1 | AI read the summary |
| [Chronic Pelvic Pain: ACOG Practice Bulletin, Number 218](https://doi.org/10.1097/aog.0000000000003716) (2020) | ACOG | 1 | AI read the summary |
| [Clinical practice guidelines for enhanced recovery after colon and rectal surgery from the American Society of Colon and Rectal Surgeons and the Society of American Gastrointestinal and Endoscopic Surgeons](https://doi.org/10.1007/s00464-022-09758-x) (2023) | American Society of Colon and Rectal Surgeons; SAGES | 1 | AI read the summary |
| [Common neurodegenerative disorders in the perioperative setting: Recommendations for screening from the Society for Perioperative Assessment and Quality Improvement (SPAQI)](https://doi.org/10.1016/j.pcorm.2020.100092) (2020) | SPAQI | 1 | AI read the summary |
| [Consensus Statement on Pain Management for Pregnant Patients with Opioid-Use Disorder from the Society for Obstetric Anesthesia and Perinatology, Society for Maternal-Fetal Medicine, and American Society of Regional Anesthesia and Pain Medicine](https://doi.org/10.1213/ane.0000000000007237) (2025) | SOAP/SMFM/ASRA | 1 | AI read the summary |
| [Consensus practice guidelines on interventions for cervical spine (facet) joint pain from a multispecialty international working group](https://doi.org/10.1136/rapm-2021-103031) (2022) | ASRA and AAPM working group | 1 | AI read the summary |
| [Consensus practice guidelines on sacroiliac joint complex pain from a multispecialty, international working group](https://doi.org/10.1093/pm/pnaf129) (2025) | ASRA and AAPM working group | 1 | AI opened the full text |
| [Consensus-based care recommendations for adults with myotonic dystrophy type 1](https://doi.org/10.1212/cpj.0000000000000531) (2018) | Myotonic Dystrophy Foundation | 1 | AI read the summary |
| [Dantrolene Administration After an MH Event](https://www.mhaus.org/healthcare-professionals/mhaus-recommendations/dantrolene-administration-after-an-mh-event/) | MHAUS | 1 | AI saw it only in search results |
| [Diagnosis and Management of Patients With Myocardial Injury After Noncardiac Surgery: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/cir.0000000000001024) (2021) | AHA | 1 | AI read the summary |
| [EACTS/STS/AATS Guidelines on Temporary Mechanical Circulatory Support in Adult Cardiac Surgery](https://doi.org/10.1016/j.athoracsur.2025.09.005) (2026) | EACTS/STS/AATS | 1 | AI saw it only in search results |
| [Effect of Intraoperative Handovers of Anesthesia Care on Mortality, Readmission, or Postoperative Complications Among Adults](https://doi.org/10.1001/jama.2022.9451) (2022) | HandiCAP trial (JAMA) | 1 |  |
| [European Society of Endocrinology and Endocrine Society Joint Clinical Guideline: Diagnosis and Therapy of Glucocorticoid-induced Adrenal Insufficiency](https://doi.org/10.1210/clinem/dgae250) (2024) | European Society of Endocrinology/Endocrine Society | 1 | AI opened the full text |
| [Evidence-Based Clinical Practice Guidelines on Epidural Stimulation for Chronic Pain: A Consensus Report From a Multispecialty Working Group From the North American Neuromodulation Society](https://doi.org/10.1016/j.neurom.2026.08.009) (2026) | North American Neuromodulation Society | 1 | AI read the summary |
| [Evidence-Based Clinical Practice Guidelines on Implantable Peripheral Nerve Stimulation for Chronic Pain: A Consensus Report From a Multispecialty Working Group of the North American Neuromodulation Society](https://doi.org/10.1016/j.neurom.2026.09.002) (2026) | North American Neuromodulation Society | 1 | AI read the summary |
| [External Beam Radiation Therapy for Palliation of Symptomatic Bone Metastases: An ASTRO Clinical Practice Guideline](https://doi.org/10.1016/j.prro.2024.04.018) (2024) | ASTRO | 1 | AI read the summary |
| [FDA announces new safety label changes for opioid pain medicines](https://www.fda.gov/drugs/drug-alerts-and-statements/fda-announces-new-safety-label-changes-opioid-pain-medicines) (2023) | FDA | 1 | AI saw it only in search results |
| [Financial model for a transitional pain service at a large tertiary academic center in the USA](https://doi.org/10.1136/rapm-2023-104992) (2025) | Michigan Medicine and partners | 1 | AI read the summary |
| [Fragility Index Analysis of the 2018 Clinical Practice Guidelines on Tranexamic Acid Use in Total Joint Arthroplasty](https://doi.org/10.1016/j.arth.2024.09.015) (2025) | J Arthroplasty (analysis of AAHKS guidance) | 1 | AI read the summary |
| [General Anesthesia: Drug Information Update - Neurologic Complications Linked to Genetic Variant in Patients of Maternal Venezuelan Ancestry (listed in WSU FDA Activity Newsletter)](https://pharmacy.wsu.edu/documents/2026/09/dic-newsletter-07-2026.pdf) (2026) | FDA | 1 | AI saw it only in search results |
| [Guideline No. 445: Management of Chronic Pelvic Pain](https://doi.org/10.1016/j.jogc.2023.102283) (2024) | SOGC | 1 | AI read the summary |
| [Guidelines for Monitoring and Management of Pediatric Patients Before, During, and After Sedation for Diagnostic and Therapeutic Procedures](https://doi.org/10.1542/peds.2019-1000) (2019) | AAP | 1 | AI read the summary |
| [Guidelines for the Use of Transesophageal Echocardiography to Assist with Surgical Decision-Making in the Operating Room: A Surgery-Based Approach: From the American Society of Echocardiography in Collaboration with the Society of Cardiovascular Anesthesiologists and the Society of Thoracic Surgeons](https://doi.org/10.1016/j.echo.2020.03.002) (2020) | ASE/SCA/STS | 1 | AI read the summary |
| [Guidelines for the use of buprenorphine for opioid use disorder in the perioperative setting](https://doi.org/10.1136/rapm-2021-103092) (2021) | ASRA | 1 | AI saw it only in search results |
| [Identification of patients at risk for postoperative respiratory complications using a preoperative obstructive sleep apnea screening tool and postanesthesia care assessment](https://doi.org/10.1097/aln.0b013e31819b5d70) (2009) | Sleep apnea and recovery room cohort study | 1 | AI read the summary |
| [Improving the Safety of Opioid Use for Acute Noncancer Pain in Hospitalized Adults: A Consensus Statement From the Society of Hospital Medicine](https://doi.org/10.12788/jhm.2980) (2018) | SHM | 1 | AI read the summary |
| [Independent Validation in a Large Privately Insured Population of the Risk Index for Serious Prescription Opioid-Induced Respiratory Depression or Overdose](https://doi.org/10.1093/pm/pnaa026) (2020) | RIOSORD validation study | 1 | AI read the summary |
| [Informed Consent in Decision-Making in Pediatric Practice](https://doi.org/10.1542/peds.2016-1485) (2016) | AAP | 1 | AI read the summary |
| [International expert consensus on perioperative management of carcinoid crisis](https://doi.org/10.1093/bjsopen/zrag159) (2026) | International expert panel | 1 | AI read the summary |
| [JOURNAVX (suzetrigine) tablets prescribing information, revised July 2026](https://www.drugs.com/pro/journavx.html) (2026) | FDA label | 1 | AI saw it only in search results |
| [Joint Clinical Practice Guideline on Benzodiazepine Tapering: Considerations When Risks Outweigh Benefits](https://doi.org/10.1007/s11606-025-09499-2) (2025) | ASAM and nine partner societies | 1 | AI opened the full text |
| [MHAUS Recommendations (list, including Masseter Muscle Rigidity)](https://mhaus.org/healthcare-professionals/mhaus-recommendations) (2018) | MHAUS | 1 | AI saw it only in search results |
| [Management of Direct Oral Anticoagulants in Adult Patients Undergoing Cardiac Surgery: A Joint Consensus Statement by the Society of Cardiovascular Anesthesiologists and the Society of Thoracic Surgeons](https://doi.org/10.1213/ane.0000000000007868) (2026) | SCA/STS | 1 | AI read the summary |
| [Multisociety multispecialty consensus recommendations on corticosteroid injections for facet joint and sacroiliac joint pain](https://doi.org/10.1136/rapm-2025-107347) (2026) | ASRA and partner societies | 1 | AI read the summary |
| [Opioid Prescribing for Acute Pain Management in Children and Adolescents in Outpatient Settings: Clinical Practice Guideline](https://doi.org/10.1542/peds.2024-068752) (2024) | AAP | 1 | AI read the summary |
| [Part 10: Adult and Pediatric Special Circumstances of Resuscitation: 2025 American Heart Association Guidelines](https://cpr.heart.org/en/resuscitation-science/cpr-and-ecc-guidelines/adult-and-pediatric-special-circumstances-of-resuscitation) (2025) | AHA | 1 | AI opened the full text |
| [Perioperative Care in Cardiac Surgery: A Joint Consensus Statement by the Enhanced Recovery After Surgery (ERAS) Cardiac Society, ERAS International Society, and The Society of Thoracic Surgeons (STS)](https://doi.org/10.1016/j.athoracsur.2023.12.006) (2024) | ERAS Cardiac Society/ERAS International/STS | 1 | AI read the summary |
| [Perioperative Considerations for Pediatric Patients With Congenital Heart Disease Presenting for Noncardiac Procedures: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/hcq.0000000000000113) (2023) | AHA | 1 | AI read the summary |
| [Perioperative Management of Diabetes](https://www.aafp.org/afp/2026/1200/perioperative-management-diabetes) (2026) | AAFP journal review | 1 | AI saw it only in search results |
| [Perioperative management of patients taking glucagon-like peptide 1 receptor agonists: Society for Perioperative Assessment and Quality Improvement (SPAQI) multidisciplinary consensus statement](https://doi.org/10.1016/j.bja.2025.04.001) (2025) | SPAQI | 1 | AI read the summary |
| [Perioperative management of patients taking sodium-glucose cotransporter 2 inhibitors: Society for Perioperative Assessment and Quality Improvement (SPAQI) multidisciplinary consensus statement](https://doi.org/10.1016/j.bja.2026.02.031) (2026) | SPAQI | 1 | AI read the summary |
| [Personalized Surgical Transfusion Risk Prediction Using Machine Learning to Guide Preoperative Type and Screen Orders](https://doi.org/10.1097/aln.0000000000004139) (2022) | ACS NSQIP model study | 1 | AI read the summary |
| [Platelet Transfusion: 2025 AABB and ICTMG International Clinical Practice Guidelines](https://doi.org/10.1001/jama.2025.7529) (2025) | AABB/ICTMG | 1 | AI read the summary |
| [Postoperative acute kidney injury in adult non-cardiac surgery: joint consensus report of the Acute Disease Quality Initiative and PeriOperative Quality Initiative](https://doi.org/10.1038/s41581-021-00418-2) (2021) | ADQI/POQI | 1 | AI read the summary |
| [Practice Advisory for Perioperative Visual Loss Associated with Spine Surgery 2019: An Updated Report by the American Society of Anesthesiologists Task Force on Perioperative Visual Loss, the North American Neuro-Ophthalmology Society, and the Society for Neuroscience in Anesthesiology and Critical Care](https://doi.org/10.1097/aln.0000000000002503) (2019) | ASA/NANOS/SNACC | 1 | AI saw it only in search results |
| [Practice Advisory for Postoperative Pain Management of Cardiac Surgical Patients: Executive Summary. A Report From the Society of Cardiovascular Anesthesiologists](https://doi.org/10.1053/j.jvca.2024.10.015) (2025) | SCA | 1 | AI read the summary |
| [Practice Advisory for the Prevention of Perioperative Peripheral Neuropathies 2018](https://doi.org/10.1097/ALN.0000000000001937) (2018) | American Society of Anesthesiologists | 1 |  |
| [Practice Advisory on the Implementation of Preoperative Anemia Management: The Society of Cardiovascular Anesthesiologists and the Society for the Advancement of Patient Blood Management](https://doi.org/10.1213/ane.0000000000007321) (2027) | SCA/SABM | 1 | AI read the summary |
| [Practice advisory for the prevention and management of operating room fires: an updated report](https://doi.org/10.1097/ALN.0b013e31827773d2) (2013) | American Society of Anesthesiologists | 1 |  |
| [Predicting persistent opioid use after surgery using electronic health record and patient-reported data](https://doi.org/10.1016/j.surg.2022.01.008) (2022) | Academic medical center cohort study | 1 | AI read the summary |
| [Predictors of Delayed Postoperative Respiratory Depression Assessed from Naloxone Administration](https://doi.org/10.1213/ane.0000000000000792) (2015) | Postoperative naloxone case-control study | 1 | AI read the summary |
| [Preoperative Management of Cardiovascular Medications: A Society for Perioperative Assessment and Quality Improvement (SPAQI) Consensus Statement](https://doi.org/10.1016/j.mayocp.2022.03.039) (2022) | SPAQI | 1 | AI read the summary |
| [Preoperative Management of Endocrine, Hormonal, and Urologic Medications: Society for Perioperative Assessment and Quality Improvement (SPAQI) Consensus Statement](https://doi.org/10.1016/j.mayocp.2020.10.002) (2021) | SPAQI | 1 | AI read the summary |
| [Red Blood Cell Transfusion: 2023 AABB International Guidelines](https://doi.org/10.1001/jama.2023.12914) (2023) | AABB | 1 | AI read the summary |
| [Red Cell Transfusion in Acute Myocardial Infarction: AABB International Clinical Practice Guidelines](https://doi.org/10.7326/annals-25-00706) (2025) | AABB | 1 | AI read the summary |
| [Regional anesthesia and acute compartment syndrome: principles for practice](https://doi.org/10.1136/rapm-2021-102735) (2021) | Regional Anesthesia and Pain Medicine journal | 1 | AI read the summary |
| [Society for Obstetric Anesthesia and Perinatology Consensus Statement: Monitoring Recommendations for Prevention and Detection of Respiratory Depression Associated With Administration of Neuraxial Morphine for Cesarean Delivery Analgesia](https://doi.org/10.1213/ane.0000000000004195) (2019) | SOAP | 1 | AI read the summary |
| [Society for Perioperative Assessment and Quality Improvement (SPAQI) Consensus Statement on Perioperative Smoking Cessation](https://doi.org/10.1213/ane.0000000000004508) (2020) | SPAQI | 1 | AI read the summary |
| [Special article: Creation of a guide for the transfer of care of the malignant hyperthermia patient from ambulatory surgery centers to receiving hospital facilities](https://doi.org/10.1213/ane.0b013e3182373b4a) (2012) | MHAUS and SAMBA | 1 | AI read the summary |
| [Statement on quality metrics](https://asahq.org/standards-and-practice-parameters/statement-on-quality-metrics) | ASA Committee on Obstetric Anesthesia | 1 | AI saw it only in search results |
| [Surgical Apgar score is strongly associated with postoperative ICU admission](https://doi.org/10.1038/s41598-020-80393-z) (2021) | Surgical Apgar cohort study | 1 | AI read the summary |
| [Suzetrigine (JOURNAVX) Criteria for Use](https://www.va.gov/formularyadvisor/DOC_PDF/CFU_Suzetrigine_JOURNAVX_Criteria_June_2026.pdf) (2026) | VA | 1 | AI saw it only in search results |
| [Symptom Management for Well-Differentiated Gastroenteropancreatic Neuroendocrine Tumors: ASCO Guideline](https://doi.org/10.1200/op-25-00133) (2026) | ASCO | 1 | AI read the summary |
| [The ARISCAT score is a promising model to predict postoperative pulmonary complications after major emergency abdominal surgery: an external validation in a Danish cohort](https://doi.org/10.1007/s00068-021-01826-6) (2022) | Danish emergency surgery cohort | 1 | AI read the summary |
| [The American Diabetes Association Releases the Standards of Care in Diabetes-2027](https://diabetes.org/newsroom/press-releases/american-diabetes-association-releases-standards-care-diabetes-2027) (2026) | ADA | 1 | AI saw it only in search results |
| [The Management of Elevated Blood Pressure in the Acute Care Setting: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/hyp.0000000000000238) (2024) | AHA | 1 | AI read the summary |
| [The Neurostimulation Appropriateness Consensus Committee (NACC)®: Recommendations for Spinal Cord Stimulation Long-Term Outcome Optimization and Salvage Therapy](https://doi.org/10.1016/j.neurom.2024.04.006) (2024) | International Neuromodulation Society | 1 | AI read the summary |
| [The Polyanalgesic Consensus Conference (PACC)®: Updates on Clinical Pharmacology and Comorbidity Management in Intrathecal Drug Delivery for Cancer Pain](https://doi.org/10.1016/j.neurom.2024.08.006) (2025) | International Neuromodulation Society | 1 | AI read the summary |
| [The Society for Obstetric Anesthesia and Perinatology Interdisciplinary Consensus Statement on Neuraxial Procedures in Obstetric Patients With Thrombocytopenia](https://doi.org/10.1213/ane.0000000000005355) (2021) | SOAP | 1 | AI read the summary |
| [The Society for Pediatric Anesthesia recommendations for the use of opioids in children during the perioperative period](https://doi.org/10.1111/pan.13639) (2019) | SPA | 1 | AI saw it only in search results |
| [The Society for Vascular Surgery practice guidelines on the care of patients with an abdominal aortic aneurysm](https://doi.org/10.1016/j.jvs.2017.10.044) (2018) | SVS | 1 | AI read the summary |
| [The Third American Society of Regional Anesthesia and Pain Medicine Practice Advisory on Local Anesthetic Systemic Toxicity: Executive Summary 2017](https://doi.org/10.1097/aap.0000000000000720) (2018) | ASRA | 1 | AI read the summary |
| [Use of corticosteroids for adult chronic pain interventions: sympathetic and peripheral nerve blocks, trigger point injections - guidelines from the American Society of Regional Anesthesia and Pain Medicine, the American Academy of Pain Medicine, the American Society of Interventional Pain Physicians, and the International Pain and Spine Intervention Society](https://doi.org/10.1136/rapm-2024-105593) (2026) | ASRA and partner societies | 1 | AI read the summary |

</details>

## Shared with other specialties

These decisions come up here too. Each is kept once, on the page of the specialty that usually makes it.

- Give cefazolin before surgery to a patient who reports a severe penicillin allergy? ([Allergy and immunology](allergy-and-immunology.md))
- Delay noncardiac surgery because of a recent coronary stent? ([Cardiology](cardiology.md))
- Order a stress test before major noncardiac surgery? ([Cardiology](cardiology.md))
- Give calcium by a fixed schedule or by measured level during massive transfusion? ([Critical care](critical-care.md))
- What to add when anaphylactic shock persists on an epinephrine infusion? ([Critical care](critical-care.md))
- Keep a child in hospital overnight after tonsillectomy for sleep apnea? ([Ear, nose and throat](ear-nose-and-throat.md))
- Which sedative for an adult having a short painful procedure in the department? ([Emergency medicine](emergency-medicine.md))
- Try a second drug, capsaicin patch or spinal stimulator for lasting diabetic nerve pain? ([Endocrinology and diabetes](endocrinology-and-diabetes.md))
- Send the patient home with an opioid or non-opioid pain relief only? ([General surgery and trauma](general-surgery-and-trauma.md))
- Can this patient with poor lung function survive removal of a lobe? ([Heart, chest and vascular surgery](heart-chest-and-vascular-surgery.md))
- Operate soon or wait after a recent clopidogrel or ticagrelor dose? ([Heart, chest and vascular surgery](heart-chest-and-vascular-surgery.md))
- Use continuous breathing monitoring for an inpatient starting strong opioids? ([Medication safety and care transitions](medication-safety-and-care-transitions.md))
- Which action first when nerve monitoring signals drop during spine surgery? ([Neurosurgery and spine](neurosurgery-and-spine.md))
- Which drug next when oxytocin has not stopped bleeding after birth? ([Obstetrics and gynecology](obstetrics-and-gynecology.md))
- Give preventive octreotide before surgery or liver embolization in carcinoid syndrome? ([Oncology](oncology.md))
- Order routine blood tests and an ECG before cataract surgery under local anesthetic? ([Ophthalmology](ophthalmology.md))
- Act on a urine drug test that shows an unexpected drug or no prescribed opioid? ([Primary care and prevention](primary-care-and-prevention.md))
- Start an opioid trial for chronic noncancer pain when other treatments have not helped enough? ([Primary care and prevention](primary-care-and-prevention.md))
