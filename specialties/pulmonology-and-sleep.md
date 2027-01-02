# Pulmonology and sleep

[← Cardiology](cardiology.md) · [All specialties](README.md) · [Gastroenterology and liver →](gastroenterology-and-liver.md)

[Studies, code and data for this specialty](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/library/landscape/specialties/pulmonology-and-sleep.md)

**311 decisions across 47 clinical problems.** Open a problem to see its decisions, in order of care.

■ AI acts, a clinician checks samples: 1 · ● AI recommends, the clinician decides: 161 · ▲ AI informs, the clinician decides: 149

AI might help with 281 of these. The other 30 rest on human judgment.

> **Research only. No clinician has reviewed it. Never use it for patient care.** AI wrote it. Each decision says how far it has been checked.

<details>
<summary><b>Advanced emphysema</b> (6)</summary>

**Accept CT fissure analysis to pick the target lobe for valves, or measure collateral airflow?**

- *When:* Risk and prognosis · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Proceed on CT analysis / Add catheter measurement of collateral airflow / Choose a different lobe / Do not place valves
- *It depends on:* fissure completeness score, lobar emphysema destruction, lobar volumes, CT slice thickness and quality, planned target lobe, sedation risk
- *AI:* ▲ informs. Today: authorized product, such as Thirona LungQ
- *Guidance to check:* FDA: endobronchial valve label
- <sub>`pulmon-055`, checked by an AI acting as a specialist</sub>

**Refer severe emphysema for endobronchial valves or lung volume reduction surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Endobronchial valves / Volume reduction surgery / Transplant evaluation / Continue medical care
- *It depends on:* residual volume, emphysema distribution, fissure completeness, diffusing capacity, walk distance, pulmonary rehabilitation completed
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* GOLD: surgery and bronchoscopy for emphysema; CMS: lung volume reduction surgery
- *Documents:* [2026 REPORT Global Strategy for the Diagnosis, Management, and Prevention of (COPD; title cut…](https://goldcopd.org/wp-content/uploads/2026/01/GOLD-REPORT-2026-v1.3-8Dec2025_WMV2.pdf) (2026)
- *Also faced in:* [Heart, chest and vascular surgery](heart-chest-and-vascular-surgery.md)
- <sub>`pulmon-001`, checked by an AI acting as a specialist</sub>

**Remove a giant air pocket (bulla) from the lung?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Surgical removal / Watch with yearly review / Drainage of the air pocket if unfit for surgery
- *It depends on:* share of the chest it fills, squeezed healthy lung on CT, breathlessness, collapsed lung or infection, emphysema elsewhere, smoking
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* GOLD: surgery and bronchoscopy for emphysema
- *Documents:* [2026 REPORT Global Strategy for the Diagnosis, Management, and Prevention of (COPD; title cut…](https://goldcopd.org/wp-content/uploads/2026/01/GOLD-REPORT-2026-v1.3-8Dec2025_WMV2.pdf) (2026)
- <sub>`pulmon-064`, checked by an AI acting as a specialist</sub>

**Start weekly alpha-1 protein infusions for emphysema from alpha-1 deficiency?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start infusions / Stop smoking and use inhalers, with yearly tests / Clinical trial / Transplant evaluation
- *It depends on:* blood level and genotype, FEV1 and yearly decline, CT emphysema, current smoking, antibody to IgA, coverage and access
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Alpha-1 Foundation: alpha-1 antitrypsin deficiency; CTS: alpha-1 antitrypsin deficiency
- <sub>`pulmon-065`, checked by an AI acting as a specialist</sub>

**Drain, watch or remove a valve when the lung collapses after valve placement?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch in hospital with repeat X-rays / Chest tube now / Remove a valve if the leak persists / Surgery for a lasting leak
- *It depends on:* breathlessness and oxygen level, blood pressure, size and growth on X-ray, days since placement, air leak length, lung reserve
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: endobronchial valve label
- <sub>`pulmon-066`, checked by an AI acting as a specialist</sub>

**Replace, adjust or remove lung valves that stop working or cause trouble?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Bronchoscopy to reposition or replace valves / Remove all valves / Leave valves and treat medically / Assess for volume reduction surgery
- *It depends on:* months since placement, benefit at first, lobe volume on CT, coughing blood or infection, valve position at bronchoscopy, lung function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: endobronchial valve label
- <sub>`pulmon-067`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Asthma</b> (18)</summary>

**Admit an adult whose asthma attack has only partly improved after initial emergency treatment?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Discharge with steroids and early review / Extended observation / Admit to ward / Admit to ICU
- *It depends on:* peak flow or FEV1 after treatment, oxygen saturation, work of breathing, prior intubation, time since last steroid course, home support
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NHLBI: asthma management
- <sub>`pulmon-002`, checked by an AI acting as a specialist</sub>

**Order a bronchoprovocation test when asthma is suspected but spirometry is normal?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Methacholine or exercise challenge / Trial of inhaled steroid with repeat spirometry / Home peak flow diary / Look for another diagnosis
- *It depends on:* symptom pattern, bronchodilator response, exhaled nitric oxide, current inhaled steroid use, baseline lung function, pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATS: methacholine challenge testing; NHLBI: asthma management
- <sub>`pulmon-003`, checked by an AI acting as a specialist</sub>

**Are attacks that resist asthma treatment coming from the vocal cords instead?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Laryngoscopy during symptoms or a challenge / Speech therapy trial / Methacholine challenge / Treat both conditions while testing
- *It depends on:* noise on breathing in, throat tightness, oxygen level in attacks, breathing loop shape, triggers such as exercise or smells, proven asthma as well
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATS/ERS: severe asthma evaluation
- <sub>`pulmon-068`, checked by an AI acting as a specialist</sub>

**Remove an old asthma label when breathing tests are normal on treatment?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Taper the controller with repeat tests, then a challenge test / Challenge test on current treatment / Keep the label and treatment / Look for another cause
- *It depends on:* proof of variable airflow in the past, current controller dose, symptoms, attacks in past years, exhaled nitric oxide, pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CTS: asthma diagnosis; ATS: methacholine challenge testing
- <sub>`pulmon-069`, checked by an AI acting as a specialist</sub>

**Is attack risk high enough to step up treatment when asthma feels controlled?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Keep treatment and recheck / Change to a steroid-formoterol inhaler for control and relief / Raise the inhaled steroid / Fix adherence and triggers first
- *It depends on:* attacks in past year, blood eosinophils, exhaled nitric oxide, FEV1, reliever use, smoking
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* NHLBI: asthma management; VA/DoD: asthma
- <sub>`pulmon-257`, draft</sub>

**Add a long-acting muscarinic drug or raise the inhaled steroid when a combination inhaler falls short?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Raise the inhaled steroid / Add a long-acting muscarinic drug / Do both / Assess for a biologic
- *It depends on:* adherence and technique checked, current steroid dose, blood eosinophils and exhaled nitric oxide, attacks in past year, fixed airflow limits, glaucoma or urinary retention
- *AI:* ● recommends. Today: early research
- *Guidance to check:* VA/DoD: asthma; NHLBI: asthma management
- *Documents:* [A Synopsis of the 2025 U.S. Department of Veterans Affairs and U.S. Department of Defense…](https://doi.org/10.7326/annals-25-03080) (2026)
- <sub>`pulmon-070`, checked by an AI acting as a specialist</sub>

**Start a biologic for severe asthma now, or correct other causes of poor control first?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Fix adherence, technique and other conditions first / Start a biologic matched to markers / Add a long-acting muscarinic drug or azithromycin / Refer to a severe asthma center
- *It depends on:* adherence and inhaler technique checked, attacks in past year, daily oral steroid use, blood eosinophils and exhaled nitric oxide, nasal polyps or eczema, smoking or reflux
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CHEST: biologics in severe asthma; ATS/ERS: severe asthma
- *Documents:* [Biologic Management in Severe Asthma for Adults: An American College of Chest Physicians…](https://doi.org/10.1016/j.chest.2025.08.042) (2026)
- <sub>`pulmon-006`, checked by an AI acting as a specialist</sub>

**Start daily controller therapy in a preschool child with recurrent viral wheeze?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Daily inhaled steroid / Short inhaled steroid course at onset of colds / Reliever only and observe / Refer to a specialist
- *It depends on:* age, episodes per year, symptoms between colds, eczema or parental asthma, hospital or steroid courses, response to prior trial
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* NHLBI: asthma management; CTS: preschool asthma
- *Documents:* [2020 Focused Updates to the Asthma Management Guidelines: A Report from the National Asthma…](https://doi.org/10.1016/j.jaci.2020.10.003) (2020)
- <sub>`pulmon-004`, checked by an AI acting as a specialist</sub>

**Step up to a single steroid-formoterol inhaler for both maintenance and relief?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Switch to single maintenance and reliever inhaler / Keep the daily combination inhaler and add a steroid-containing reliever / Raise the daily inhaled steroid / Fix adherence first
- *It depends on:* current controller, reliever use, exacerbations in past year, inhaler technique and adherence, age, insurance coverage
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATS: steroid-containing reliever therapy in asthma; VA/DoD: asthma
- *Documents:* [As-needed inhaled corticosteroids in asthma: an official American Thoracic Society Clinical…](https://doi.org/10.1093/ajrccm/aamag577) (2027); [A Synopsis of the 2025 U.S. Department of Veterans Affairs and U.S. Department of Defense…](https://doi.org/10.7326/annals-25-03080) (2026)
- <sub>`pulmon-005`, checked by an AI acting as a specialist</sub>

**Which first controller for a child aged 5 to 11 with asthma symptoms most weeks?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Daily inhaled steroid / Inhaled steroid taken each time the reliever is used / Montelukast when inhalers fail / Low-dose steroid-formoterol plan
- *It depends on:* symptom days and night waking, attacks needing oral steroids, ability to use a daily inhaler, spirometry, mood or behavior problems, family concerns about growth
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NHLBI: asthma management; FDA: montelukast label
- <sub>`pulmon-071`, checked by an AI acting as a specialist</sub>

**Which plan for wheeze that comes only with exercise?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Reliever before exercise / Steroid-formoterol before exercise / Daily inhaled steroid / Exercise challenge test before any drug
- *It depends on:* spirometry and exercise challenge result, how often the person exercises, symptoms at other times, noisy breathing in, reliever use, sport drug rules
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATS: exercise-induced bronchoconstriction
- <sub>`pulmon-072`, checked by an AI acting as a specialist</sub>

**Which step up for a child aged 5 to 11 not controlled on a daily inhaled steroid?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Fix adherence, technique and triggers first / Single steroid-formoterol inhaler for control and relief / Raise the inhaled steroid / Fixed combination inhaler plus albuterol
- *It depends on:* adherence and technique, triggers at home and school, attacks in past year, spirometry, exhaled nitric oxide, coverage for two inhalers
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NHLBI: asthma management
- *Documents:* [2020 Focused Updates to the Asthma Management Guidelines: A Report from the National Asthma…](https://doi.org/10.1016/j.jaci.2020.10.003) (2020)
- <sub>`pulmon-073`, checked by an AI acting as a specialist</sub>

**Continue the pre-pregnancy asthma controller once pregnancy is confirmed?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue unchanged / Switch to a better-studied inhaled drug / Step up treatment / Refer for joint obstetric care
- *It depends on:* current drug, asthma control, attacks in past year, trimester, patient concerns, biologic use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: asthma in pregnancy; NHLBI: asthma in pregnancy
- <sub>`pulmon-008`, checked by an AI acting as a specialist</sub>

**Raise the inhaled steroid when exhaled nitric oxide stays high in treated asthma?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Check adherence and technique, then retest / Raise the inhaled steroid / Keep the dose if symptoms are controlled / Assess for a biologic
- *It depends on:* doses actually taken, inhaler technique, symptoms and attacks, blood eosinophils, smoking, nasal allergy or polyps
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NHLBI: exhaled nitric oxide in asthma
- *Documents:* [2020 Focused Updates to the Asthma Management Guidelines: A Report from the National Asthma…](https://doi.org/10.1016/j.jaci.2020.10.003) (2020)
- <sub>`pulmon-074`, checked by an AI acting as a specialist</sub>

**Step down controller treatment in well-controlled asthma?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Reduce inhaled steroid dose / Stop the add-on drug / Change to as-needed steroid-formoterol only / Keep current treatment
- *It depends on:* months of control, lung function, past severe attacks, current dose, upcoming allergy season or pregnancy, patient preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NHLBI: asthma management; ATS: steroid-containing reliever therapy in asthma
- *Documents:* [As-needed inhaled corticosteroids in asthma: an official American Thoracic Society Clinical…](https://doi.org/10.1093/ajrccm/aamag577) (2027)
- <sub>`pulmon-007`, checked by an AI acting as a specialist</sub>

**Test the adrenal glands before stopping daily oral steroids once an asthma biologic works?**

- *When:* Monitor · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Taper to a low daily dose, then test morning cortisol / Slow taper by symptoms without testing / Hold the dose until asthma is steady / Refer to endocrinology
- *It depends on:* years on oral steroids, current dose, other steroid routes, fatigue or low blood pressure, asthma control on the biologic, planned surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Endocrine Society: glucocorticoid-induced adrenal insufficiency
- *Documents:* [European Society of Endocrinology and Endocrine Society Joint Clinical Guideline: Diagnosis…](https://doi.org/10.1210/clinem/dgae250) (2024)
- <sub>`pulmon-075`, checked by an AI acting as a specialist</sub>

**What should the home action plan add when asthma starts to worsen?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* More doses of a steroid-formoterol inhaler / Standby oral steroid course / Short large rise in inhaled steroid / Call or visit before any change
- *It depends on:* current inhaler type, past severe attacks, speed of worsening, ability to judge symptoms, diabetes or mood reaction to steroids, distance from care
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NHLBI: asthma action plans
- *Documents:* [2020 Focused Updates to the Asthma Management Guidelines: A Report from the National Asthma…](https://doi.org/10.1016/j.jaci.2020.10.003) (2020)
- <sub>`pulmon-076`, checked by an AI acting as a specialist</sub>

**Call in an asthma patient whose relief inhaler is being refilled too often?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Call in this week / Pharmacist phone check / Refill and book a routine review
- *It depends on:* refills in the past year, steroid inhaler refills, recent emergency visits, steroid courses, last review date, shared inhaler use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* GINA: asthma strategy; NHLBI: asthma management
- <sub>`pulmon-298`, draft</sub>

</details>

<details>
<summary><b>Bronchiectasis</b> (8)</summary>

**How far to search for the cause of newly found bronchiectasis in an adult?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Antibody levels, mold allergy tests and mycobacterial culture / Core tests plus cystic fibrosis, cilia and alpha-1 tests / Core tests plus bronchoscopy for one-lobe disease
- *It depends on:* age, lobes affected, asthma or raised IgE, sinus disease or infertility, past tuberculosis or severe infection, joint or bowel disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CHEST: adult bronchiectasis
- *Documents:* [Management of Adult Bronchiectasis: An American College of Chest Physicians Clinical Practice…](https://doi.org/10.1016/j.chest.2026.06.057) (2026)
- <sub>`pulmon-077`, checked by an AI acting as a specialist</sub>

**Test for primary ciliary dyskinesia in lifelong wet cough or unexplained bronchiectasis?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Refer for nasal nitric oxide plus gene panel / Gene panel alone / Test for cystic fibrosis and immune problems first / No testing
- *It depends on:* breathing trouble as a term newborn, organs on the wrong side, year-round blocked nose since infancy, ear infections, cystic fibrosis excluded, age and ability to do nasal testing
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ATS/ERS: primary ciliary dyskinesia diagnosis
- *Documents:* [The Diagnosis of Primary Ciliary Dyskinesia: Putting The European Respiratory/American…](https://doi.org/10.1002/ppul.71577) (2026)
- <sub>`pulmon-078`, checked by an AI acting as a specialist</sub>

**Add brensocatib or a long-term macrolide for bronchiectasis with repeated flare-ups?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Start brensocatib / Start long-term macrolide / Add inhaled antibiotic / Optimize airway clearance first
- *It depends on:* exacerbations in past year, sputum cultures including Pseudomonas, mycobacterial culture result, QT interval and hearing, airway clearance routine, age
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CHEST: adult bronchiectasis; FDA: brensocatib label
- *Documents:* [Management of Adult Bronchiectasis: An American College of Chest Physicians Clinical Practice…](https://doi.org/10.1016/j.chest.2026.06.057) (2026)
- <sub>`pulmon-009`, checked by an AI acting as a specialist</sub>

**Remove the diseased lobe in bronchiectasis limited to one area?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue medical treatment / Remove the diseased lobe / Embolization if bleeding is the main problem
- *It depends on:* lobes on CT, symptoms or bleeding despite full treatment, lung function, mycobacterial infection, cause such as immune or cilia disease, nutrition
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CHEST: adult bronchiectasis
- *Documents:* [Management of Adult Bronchiectasis: An American College of Chest Physicians Clinical Practice…](https://doi.org/10.1016/j.chest.2026.06.057) (2026)
- <sub>`pulmon-079`, checked by an AI acting as a specialist</sub>

**Try to clear a first Pseudomonas growth in an adult with bronchiectasis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Inhaled antibiotic course / Oral course, then inhaled / IV course, then inhaled / Repeat the culture and watch
- *It depends on:* symptoms now, earlier cultures, resistance pattern, flare-ups in past year, kidney function and hearing, tendon or QT risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CHEST: adult bronchiectasis
- *Documents:* [Management of Adult Bronchiectasis: An American College of Chest Physicians Clinical Practice…](https://doi.org/10.1016/j.chest.2026.06.057) (2026)
- <sub>`pulmon-080`, checked by an AI acting as a specialist</sub>

**Which airway clearance method for this adult with bronchiectasis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Breathing techniques / Handheld pressure device / Vibrating vest / Nebulized salt water plus a technique
- *It depends on:* daily sputum volume, ability to learn techniques, hand strength, recent bleeding or rib fracture, wheeze with salt mist, cost and time
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CHEST: adult bronchiectasis
- *Documents:* [Management of Adult Bronchiectasis: An American College of Chest Physicians Clinical Practice…](https://doi.org/10.1016/j.chest.2026.06.057) (2026)
- <sub>`pulmon-081`, checked by an AI acting as a specialist</sub>

**How long should antibiotics run for a bronchiectasis flare-up?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Short course with early review / Full longer course / Change to IV treatment if not improving
- *It depends on:* sputum culture, Pseudomonas history, severity and oxygen level, response within days, flare-ups in past year, drug side effects
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CHEST: adult bronchiectasis
- *Documents:* [Management of Adult Bronchiectasis: An American College of Chest Physicians Clinical Practice…](https://doi.org/10.1016/j.chest.2026.06.057) (2026)
- <sub>`pulmon-082`, checked by an AI acting as a specialist</sub>

**Add an inhaled antibiotic when flare-ups go on despite brensocatib or a macrolide?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Add an inhaled antibiotic / Combine brensocatib and a macrolide / Swap one drug for the other / Recheck cultures and airway clearance first
- *It depends on:* flare-ups on treatment, Pseudomonas or other growth, airway clearance done, wheeze with a test dose, kidney function and hearing, nebulizer burden
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CHEST: adult bronchiectasis
- *Documents:* [Management of Adult Bronchiectasis: An American College of Chest Physicians Clinical Practice…](https://doi.org/10.1016/j.chest.2026.06.057) (2026)
- <sub>`pulmon-083`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Bronchiolitis obliterans</b> (1)</summary>

**Treat as bronchiolitis obliterans when spirometry falls after donor stem cell transplant?**

- *When:* Diagnose · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Test for infection first, then repeat in two weeks / Start inhaled steroid and long-acting bronchodilator / Step up graft-versus-host treatment / Bronchoscopy
- *It depends on:* size and speed of the FEV1 fall, air trapping on CT, virus tests, graft-versus-host disease elsewhere, steroid dose now, cancer relapse risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATS: bronchiolitis obliterans after childhood stem cell transplant; NIH: chronic graft-versus-host disease
- <sub>`pulmon-269`, draft</sub>

</details>

<details>
<summary><b>Bronchoscopy list</b> (3)</summary>

**Which patient goes first on today's bronchoscopy list?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* First slot today / Later today / Next planned list
- *It depends on:* airway blockage, bleeding, suspected cancer, weak immunity with new shadows, oxygen need, fasting and blood thinner status
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* Local policy
- <sub>`pulmon-280`, draft</sub>

**Take lung biopsies through the scope today with low platelets or clopidogrel on board?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Wash and brush only today / Delay biopsy until safe / Go ahead with bleeding control ready
- *It depends on:* platelet count, last clopidogrel dose, reason for the drug, biopsy type, lung pressure, urgency of diagnosis
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* CHEST: antithrombotic management around procedures
- <sub>`pulmon-281`, draft</sub>

**Order a chest X-ray after a lung biopsy through the scope, or only for symptoms?**

- *When:* Monitor · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* X-ray for everyone / Bedside ultrasound first / X-ray only for symptoms or low oxygen
- *It depends on:* biopsy site, X-ray guidance used, chest pain or breathlessness, oxygen level, emphysema, distance home
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`pulmon-282`, draft</sub>

</details>

<details>
<summary><b>Central airway obstruction</b> (1)</summary>

**Open a windpipe or main airway blocked by tumor before cancer treatment starts?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Urgent bronchoscopy to clear the tumor / Bronchoscopy with airway stent / Radiation or cancer drugs alone / Comfort-focused care
- *It depends on:* breathlessness and noisy breathing, share of airway blocked on CT, tumor inside or pressing from outside, working lung beyond the block, expected survival, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CHEST: central airway obstruction
- *Documents:* [Applying the CHEST Guidelines for Management of Central Airway Obstruction](https://doi.org/10.1016/j.chpulm.2026.100251) (2026)
- *Also faced in:* [Heart, chest and vascular surgery](heart-chest-and-vascular-surgery.md)
- <sub>`pulmon-084`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Central sleep apnea</b> (6)</summary>

**Look for a brainstem cause in an infant with central breathing pauses during sleep?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Sleep study plus brain MRI / Sleep study with carbon dioxide first / Hypoventilation gene test when carbon dioxide is high / Admit for monitoring and infection tests
- *It depends on:* corrected age, share of central events, carbon dioxide in sleep, weak cry or noisy breathing, low tone or poor swallowing, spina bifida or large head
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AASM: breathing indications for sleep studies in children; ATS: congenital central hypoventilation syndrome
- *Documents:* [Practice parameters for the respiratory indications for polysomnography in children](https://doi.org/10.1093/sleep/34.3.379) (2011)
- <sub>`pulmon-085`, checked by an AI acting as a specialist</sub>

**Order a brain MRI when central sleep apnea in an adult has no clear cause?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* MRI of brain and brainstem now / Heart and drug review first / Treat and watch for nerve signs
- *It depends on:* echo and heart failure status, opioid or sedative use, headache on coughing, swallowing or voice change, unsteady walking or other nerve signs, age
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AASM: central sleep apnea
- <sub>`pulmon-086`, checked by an AI acting as a specialist</sub>

**Refer for a phrenic nerve stimulator when central sleep apnea persists on mask treatment?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Refer for stimulator / Try another mask mode or night oxygen / Acetazolamide trial / No further treatment
- *It depends on:* cause of the central events, ejection fraction, results of mask and oxygen trials, pacemaker or defibrillator present, symptoms, life expectancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AASM: central sleep apnea
- *Documents:* [Treatment of central sleep apnea in adults: an American Academy of Sleep Medicine clinical…](https://doi.org/10.5664/jcsm.11858) (2025)
- <sub>`pulmon-087`, checked by an AI acting as a specialist</sub>

**Use adaptive servo-ventilation for central sleep apnea in a patient with heart failure?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Optimize heart failure treatment first / CPAP trial / Adaptive servo-ventilation at an experienced center / Night oxygen or acetazolamide
- *It depends on:* ejection fraction, share of events that are central, heart failure treatment optimized, opioid use, CPAP response, symptoms
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AASM: central sleep apnea
- *Documents:* [Treatment of central sleep apnea in adults: an American Academy of Sleep Medicine clinical…](https://doi.org/10.5664/jcsm.11858) (2025)
- <sub>`pulmon-056`, checked by an AI acting as a specialist</sub>

**Which step for central sleep apnea in a patient on long-term opioids?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Slow opioid reduction with a pain plan / CPAP trial / Adaptive servo-ventilation or bilevel with backup rate / Acetazolamide
- *It depends on:* opioid dose and other sedatives, daytime carbon dioxide, pain control and addiction treatment, remaining events on CPAP, sleepiness, lung or heart disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AASM: central sleep apnea; AASM: long-term opioids and sleep
- *Documents:* [Treatment of central sleep apnea in adults: an American Academy of Sleep Medicine clinical…](https://doi.org/10.5664/jcsm.11858) (2025); [Chronic Opioid Therapy and Sleep: An American Academy of Sleep Medicine Position Statement](https://doi.org/10.5664/jcsm.8062) (2019)
- <sub>`pulmon-088`, checked by an AI acting as a specialist</sub>

**Wait or change treatment when new central events appear after starting CPAP?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue CPAP and recheck in weeks / Lower the pressure or fix leak / Switch to adaptive servo-ventilation / Bilevel with backup rate or acetazolamide
- *It depends on:* weeks on CPAP, symptoms, pressure and mask leak, opioid use, ejection fraction, remaining event count
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AASM: central sleep apnea
- *Documents:* [Treatment of central sleep apnea in adults: an American Academy of Sleep Medicine clinical…](https://doi.org/10.5664/jcsm.11858) (2025)
- <sub>`pulmon-089`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Chest drain care</b> (3)</summary>

**Call the doctor tonight when a chest drain stops swinging, bubbling or draining?**

- *When:* Monitor · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Check tubing and recheck within the hour / Call the doctor now / Call the rapid response team
- *It depends on:* breathlessness and oxygen level, last output, kinks or clots, fluid level in the chamber, new air under the skin, reason for the drain
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* Local policy
- <sub>`pulmon-283`, draft</sub>

**Take out the chest drain today after treatment of an infected effusion?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Remove today / Keep and review tomorrow / Scan for trapped fluid before deciding
- *It depends on:* daily output, X-ray or ultrasound, fever, blood count trend, fluid color, pain from the drain
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* AATS: empyema management
- <sub>`pulmon-284`, draft</sub>

**Clamp the chest drain for a trial before taking it out, or remove it straight away?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Remove without clamping / Clamp for some hours with close watch and X-ray / Leave on water seal and repeat the X-ray
- *It depends on:* air leak in the last day, lung open on X-ray, time of last bubble, breathing support in use, staff to watch closely
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* CHEST: spontaneous pneumothorax
- <sub>`pulmon-285`, draft</sub>

</details>

<details>
<summary><b>Childhood interstitial lung disease</b> (1)</summary>

**Send a rapid gene test or take a lung biopsy in an infant with unexplained diffuse lung disease?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Rapid broad gene test first / CT then gene test / Lung biopsy if urgent or genes unclear / Call a transplant center in parallel
- *It depends on:* breathing support needed, age and gestation, family history or sibling death, CT pattern, low thyroid or movement disorder, speed of gene results
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATS: childhood interstitial lung disease in infancy
- *Documents:* [An update to the classification, evaluation, and management of childhood interstitial lung…](https://doi.org/10.1093/ajrccm/aamag375) (2026)
- <sub>`pulmon-090`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Chronic cough</b> (4)</summary>

**Investigate further or treat empirically an adult with chronic cough and a normal chest X-ray?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Stop ACE inhibitor and review / Sequential trials for asthma, nasal disease and reflux / CT chest or bronchoscopy / Speech therapy or neuromodulator
- *It depends on:* cough duration, ACE inhibitor use, smoking, blood in sputum or weight loss, reflux or nasal symptoms, spirometry result
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CHEST: chronic cough
- <sub>`pulmon-057`, checked by an AI acting as a specialist</sub>

**Treat a child's wet cough of more than four weeks with antibiotics?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Two-week antibiotic course / Second two-week course if still wet / CT, bronchoscopy and cause tests / Watch if clearly improving
- *It depends on:* age, feeding cough or finger clubbing, chest X-ray, growth, earlier antibiotic courses, immune or cystic fibrosis tests
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CHEST: chronic wet cough in children
- *Documents:* [Management of Children With Chronic Wet Cough and Protracted Bacterial Bronchitis CHEST…](https://journal.chestnet.org/article/S0012-3692%2817%2930075-2/fulltext) (2017); [Managing Chronic Cough as a Symptom in Children and Management Algorithms CHEST Guideline and…](https://journal.chestnet.org/article/S0012-3692%2820%2930325-1/fulltext) (2020)
- <sub>`pulmon-091`, checked by an AI acting as a specialist</sub>

**Which drug, if any, for a cough that lingers for weeks after a viral infection?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No drug and recheck by eight weeks / Inhaled ipratropium / Inhaled steroid trial / Test and treat for whooping cough
- *It depends on:* weeks of cough, coughing fits or vomiting, wheeze, sleep loss, smoking, blood pressure drug
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CHEST: cough after infection
- <sub>`pulmon-092`, checked by an AI acting as a specialist</sub>

**Which treatment for chronic cough that stays after full testing and treatment?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Speech therapy for cough control / Gabapentin or pregabalin / Both together / Low-dose morphine by a specialist
- *It depends on:* months of cough, treatable causes excluded, throat triggers, fall and sedation risk, kidney function, past opioid misuse
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CHEST: unexplained chronic cough
- *Documents:* [Treatment of Unexplained Chronic Cough CHEST Guideline and Expert Panel Report](https://journal.chestnet.org/article/S0012-3692%2815%2900038-0/pdf)
- <sub>`pulmon-093`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Chronic lung aspergillosis</b> (3)</summary>

**Is a slowly growing lung cavity chronic aspergillosis, mycobacterial or other fungal infection, or cancer?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Aspergillus antibody, regional fungal tests and sputum cultures / Bronchoscopy with lavage / Needle or surgical biopsy / Isolate and test for tuberculosis first
- *It depends on:* months of weight loss or cough, past tuberculosis or emphysema, home or travel in areas with histoplasmosis or coccidioidomycosis or blastomycosis, fungal ball or thick wall on CT, aspergillus antibody, mycobacterial cultures, smoking
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: aspergillosis
- <sub>`pulmon-266`, draft</sub>

**Operate, give antifungal drugs or watch a fungal ball in an old lung cavity?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch with repeat CT / Long oral antifungal course / Surgical removal / Embolization first when bleeding
- *It depends on:* coughing blood, one cavity or several, change over months, lung function and fitness, mycobacterial infection, interacting drugs such as rifampin
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: aspergillosis
- <sub>`pulmon-267`, draft</sub>

**Stop, continue or switch the antifungal after months of treatment for chronic lung aspergillosis?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop and watch / Continue long term / Switch to another azole / Short IV course for resistance or failure
- *It depends on:* weight and symptoms, CT change, drug level, azole resistance, liver tests, nerve or heart side effects, past relapse
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: aspergillosis
- <sub>`pulmon-268`, draft</sub>

</details>

<details>
<summary><b>Chronic respiratory failure</b> (12)</summary>

**Send to hospital when a home ventilator fails or keeps alarming at night?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Hand-ventilate and call an ambulance / Switch to spare and fix at home / Stay on spare with same-day supplier visit
- *It depends on:* time able to breathe without it, alertness and oxygen level, blocked or displaced tube or mask, spare machine and battery, trained helper at home, distance to hospital
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AARC: long-term invasive ventilation at home
- <sub>`pulmon-094`, checked by an AI acting as a specialist</sub>

**Which test first when diaphragm weakness is suspected?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Sitting and lying lung volumes with muscle pressures / Diaphragm ultrasound / X-ray sniff test / Nerve study with neck and chest scan
- *It depends on:* breathless lying flat or bending, one raised side on chest X-ray, fall in lung volume lying down, recent neck or heart surgery, shoulder pain, limb weakness
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATS: respiratory muscle testing
- <sub>`pulmon-095`, checked by an AI acting as a specialist</sub>

**Add a cough machine, or stay with breath stacking, for an adult with weak cough?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Breath stacking with hand-assisted cough / Cough machine / Add chest wall oscillation when secretions persist
- *It depends on:* peak cough flow, chest infections in past year, vital capacity, swallowing and voice box control, caregiver help, recent collapsed lung or bullae
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CHEST: respiratory management of neuromuscular weakness
- *Documents:* [Respiratory Management of Patients With Neuromuscular Weakness](https://journal.chestnet.org/article/S0012-3692%2823%2900353-7/pdf) (2023)
- <sub>`pulmon-096`, checked by an AI acting as a specialist</sub>

**Move from mask to tracheostomy ventilation when support is needed most of the day?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Daytime mouthpiece plus night mask / Tracheostomy ventilation / Comfort-focused care
- *It depends on:* ability to use a mouthpiece by day, secretions and swallowing, skin injury from the mask, outlook of the disease, trained caregivers and home nursing, patient goals
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* CHEST: respiratory management of neuromuscular weakness
- *Documents:* [Respiratory Management of Patients With Neuromuscular Weakness](https://journal.chestnet.org/article/S0012-3692%2823%2900353-7/pdf) (2023); [Respiratory Management of Patients With Neuromuscular Weakness: An American College of Chest…](https://doi.org/10.1016/j.chest.2023.03.011) (2023)
- *Also faced in:* [Rehabilitation medicine](rehabilitation-medicine.md)
- <sub>`pulmon-097`, checked by an AI acting as a specialist</sub>

**Start home noninvasive ventilation for COPD with persistently high carbon dioxide?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start home noninvasive ventilation / Recheck blood gas in a few weeks / Sleep study first / Oxygen and usual care only
- *It depends on:* daytime carbon dioxide level, weeks since last flare-up, sleep apnea present, admissions in past year, ability to use a mask, home support
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATS: home noninvasive ventilation in COPD; CMS: home noninvasive ventilation coverage
- *Documents:* [Long-Term Noninvasive Ventilation in Chronic Stable Hypercapnic Chronic Obstructive Pulmonary…](https://doi.org/10.1164/rccm.202006-2382st) (2020); [National Coverage Determination 240.9: Noninvasive Positive Pressure Ventilation in the Home…](https://www.cms.gov/medicare-coverage-database/view/ncd.aspx?ncdid=380) (2025)
- <sub>`pulmon-010`, checked by an AI acting as a specialist</sub>

**Start nighttime ventilation in motor neuron disease or other neuromuscular weakness?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start noninvasive ventilation / Start ventilation plus cough support / Repeat testing sooner / Comfort-focused care without ventilation
- *It depends on:* vital capacity trend, cough strength, nighttime carbon dioxide or oxygen, morning headache or breathlessness lying flat, swallowing, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CHEST: respiratory management of neuromuscular weakness
- *Documents:* [Respiratory Management of Patients With Neuromuscular Weakness](https://journal.chestnet.org/article/S0012-3692%2823%2900353-7/pdf) (2023)
- <sub>`pulmon-058`, checked by an AI acting as a specialist</sub>

**Which ventilation plan for a child with congenital central hypoventilation?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Tracheostomy ventilation / Mask ventilation / Diaphragm pacing with backup
- *It depends on:* age, breathing while awake, gene variant, long heart pauses, facial growth, trained caregivers and home nursing
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATS: congenital central hypoventilation syndrome
- <sub>`pulmon-098`, checked by an AI acting as a specialist</sub>

**Continue, adjust or stop a COPD patient's home ventilation at the first recheck?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue unchanged / Raise pressures and repeat blood gas / Refit mask and coach use / Stop and plan other care
- *It depends on:* change in daytime carbon dioxide, hours used, pressures and mask leak, sleep and symptoms, admissions since start, coverage recheck rules
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CMS: home noninvasive ventilation coverage; ATS: home noninvasive ventilation in COPD
- *Documents:* [National Coverage Determination 240.9: Noninvasive Positive Pressure Ventilation in the Home…](https://www.cms.gov/medicare-coverage-database/view/ncd.aspx?ncdid=380) (2025)
- <sub>`pulmon-099`, checked by an AI acting as a specialist</sub>

**Keep using a recalled home ventilator or CPAP until a replacement comes?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Keep using with a backup plan / Switch now to a loaner or spare / Pause use until replaced
- *It depends on:* action stated in the recall notice, hours of support needed daily, severity off the device, fault or alarm seen, spare machine available, driving or safety-critical job
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: medical device recall notices
- *Documents:* [Ventilator Recall: Philips Respironics Removes Certain DreamStation Devices Due to Programming…](https://www.fda.gov/medical-devices/medical-device-recalls/ventilator-recall-philips-respironics-removes-certain-dreamstation-devices-due-programming-errors) (2025)
- <sub>`pulmon-100`, checked by an AI acting as a specialist</sub>

**Lower home oxygen when a patient with chronic high carbon dioxide becomes drowsy?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Emergency assessment with controlled oxygen / Lower flow and repeat blood gas the same day / Start or adjust night ventilation
- *It depends on:* alertness, oxygen level now and target, blood gas, recent flow change, new opioid or sedative, chest infection
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATS: home oxygen therapy
- *Documents:* [Home Oxygen Therapy for Adults with Chronic Lung Disease. An Official American Thoracic…](https://doi.org/10.1164/rccm.202009-3608st) (2020)
- <sub>`pulmon-101`, checked by an AI acting as a specialist</sub>

**Wean a child off home oxygen by day first, or test overnight before stopping?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Lower daytime flow in clinic first / Overnight oxygen recording on lower flow / Lab sleep study / Keep oxygen until after the winter virus season
- *It depends on:* underlying lung disease, age and growth, current flow, oxygen level awake and asleep, high lung artery pressure, recent illness
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATS: home oxygen therapy for children
- *Documents:* [Home Oxygen Therapy for Children. An Official American Thoracic Society Clinical Practice…](https://doi.org/10.1164/rccm.201812-2276st) (2019)
- <sub>`pulmon-273`, draft</sub>

**Stop long-term ventilation at home, in hospice or in hospital when the patient asks?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Stop at home with hospice present / Stop in hospice or hospital / Time-limited continuation while distress is treated
- *It depends on:* decision-making capacity, treatable depression or distress, hours able to breathe alone, symptom drugs and nurse on hand, family readiness, patient's preferred place
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ATS: palliative care in serious respiratory illness
- <sub>`pulmon-102`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Circadian rhythm disorders</b> (4)</summary>

**Treat early evening sleepiness and waking before dawn as a clock shift or as depression?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Evening bright light / Assess and treat depression / Accept the schedule with reassurance / Behavioral insomnia therapy
- *It depends on:* usual bed and wake times, total sleep length, mood and weight change, family pattern, distress about the timing, eye disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AASM: circadian rhythm sleep-wake disorders
- *Documents:* [Clinical Practice Guideline for the Treatment of Intrinsic Circadian Rhythm Sleep-Wake…](https://doi.org/10.5664/jcsm.5100) (2015)
- <sub>`pulmon-103`, checked by an AI acting as a specialist</sub>

**Which first treatment for a teenager who can't fall asleep until late and misses school?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Morning light with fixed wake time / Early-evening melatonin / Morning light plus early-evening melatonin / Treat mood or school avoidance first
- *It depends on:* sleep times on weekends, school avoidance or anxiety, depression or bipolar disorder, evening screens and caffeine, ADHD drug timing, eye disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AASM: circadian rhythm sleep-wake disorders
- *Documents:* [Clinical Practice Guideline for the Treatment of Intrinsic Circadian Rhythm Sleep-Wake…](https://doi.org/10.5664/jcsm.5100) (2015)
- <sub>`pulmon-104`, checked by an AI acting as a specialist</sub>

**Which treatment for a blind person whose sleep time drifts later each day?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Nightly timed melatonin / Tasimelteon / Fixed routine alone / Bright light if some light is seen
- *It depends on:* any light perception, sleep diary over weeks, work or school schedule, liver disease or smoking, interacting drugs, cost and coverage
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AASM: circadian rhythm sleep-wake disorders; FDA: tasimelteon label
- *Documents:* [Clinical Practice Guideline for the Treatment of Intrinsic Circadian Rhythm Sleep-Wake…](https://doi.org/10.5664/jcsm.5100) (2015)
- <sub>`pulmon-105`, checked by an AI acting as a specialist</sub>

**Which treatment when a night-shift worker can't sleep during the day?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Behavioral insomnia therapy / Melatonin or ramelteon / Orexin blocker / Schedule change with dark bedroom
- *It depends on:* fixed or rotating shifts, drive home, caffeine near bedtime, light and noise at home, sleep apnea, sedative or alcohol use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AASM: shift work disorder
- *Documents:* [Management of shift work disorder: an American Academy of Sleep Medicine clinical practice…](https://doi.org/10.1007/s44470-026-00084-w) (2026)
- <sub>`pulmon-106`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>COPD</b> (21)</summary>

**Scan for a lung clot when a COPD flare-up has no clear trigger?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* CT pulmonary angiogram / D-dimer first / Treat as heart failure or flare-up and reassess in hours
- *It depends on:* clot probability score, sputum change or fever, leg swelling, oxygen worse than wheeze explains, D-dimer, kidney function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACEP: acute venous thromboembolic disease; GOLD: assessment of COPD flare-ups
- *Documents:* [2026 REPORT Global Strategy for the Diagnosis, Management, and Prevention of (COPD; title cut…](https://goldcopd.org/wp-content/uploads/2026/01/GOLD-REPORT-2026-v1.3-8Dec2025_WMV2.pdf) (2026)
- <sub>`pulmon-107`, checked by an AI acting as a specialist</sub>

**Test for alpha-1 antitrypsin deficiency in a patient with airflow obstruction?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Measure level and genotype / Measure level only / Do not test
- *It depends on:* never tested before, age at onset, family history, lower-lobe emphysema, unexplained liver disease, smoking history
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Alpha-1 Foundation: alpha-1 antitrypsin deficiency; CTS: alpha-1 antitrypsin deficiency
- <sub>`pulmon-011`, checked by an AI acting as a specialist</sub>

**Label a patient as having COPD when airflow obstruction is borderline or varies between tests?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Diagnose COPD / Repeat spirometry later / Test for asthma / Watch as at-risk without diagnosis
- *It depends on:* post-bronchodilator ratio, lower limit of normal for age, smoking or exposure history, symptoms, emphysema on CT, asthma features
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* VA/DoD: COPD; ATS: spirometry interpretation
- <sub>`pulmon-012`, checked by an AI acting as a specialist</sub>

**Admit a person with a COPD flare-up, or treat at home?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home with review in a few days / Hospital-at-home program / Admit to the ward / Admit to a unit with ventilation
- *It depends on:* breathlessness before the flare-up, oxygen level against usual, carbon dioxide and pH, pneumonia on X-ray, blood eosinophils, atrial fibrillation, help at home
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* GOLD: assessment of COPD flare-ups; VA/DoD: COPD
- *Documents:* [2026 REPORT Global Strategy for the Diagnosis, Management, and Prevention of (COPD; title cut…](https://goldcopd.org/wp-content/uploads/2026/01/GOLD-REPORT-2026-v1.3-8Dec2025_WMV2.pdf) (2026); [Home treatment of COPD exacerbation selected by DECAF score: a non-inferiority, randomised…](https://doi.org/10.1136/thoraxjnl-2017-211197) (2018); [Validation of the DECAF score to predict hospital mortality in acute exacerbations of COPD.](https://doi.org/10.1136/thoraxjnl-2015-207775) (2016)
- <sub>`pulmon-109`, checked by an AI acting as a specialist</sub>

**Is readmission likely enough after a COPD flare-up to arrange extra home support before discharge?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Usual clinic visit within weeks / Home respiratory therapist plus a visit within days / Recheck carbon dioxide and plan home ventilation / Delay discharge
- *It depends on:* admissions in past year, breathlessness when stable, daytime carbon dioxide, inhaler technique, right or left heart failure, help at home
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* GOLD: care after a COPD flare-up
- *Documents:* [The Impact of a Home Respiratory Therapist to Reduce 30-Day Readmission Rates for Exacerbation…](https://doi.org/10.4187/respcare.08125) (2022)
- <sub>`pulmon-251`, draft</sub>

**Is lung risk high enough to delay or change planned non-lung surgery in a person with COPD?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Go ahead with lung care around surgery / Delay to treat the flare-up, stop smoking and train breathing / Smaller operation or regional anesthesia / No operation
- *It depends on:* site and length of surgery, oxygen level, recent chest infection or flare-up, lung function and carbon dioxide, anemia, current smoking
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* GOLD: surgery in people with COPD
- <sub>`pulmon-259`, draft</sub>

**Add a biologic when COPD flare-ups continue on triple inhaled therapy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Add dupilumab / Add mepolizumab / Add azithromycin or roflumilast / Continue triple therapy and fix adherence
- *It depends on:* blood eosinophils, flare-ups in past year, FEV1 percent predicted, current inhaled regimen and technique, asthma features or chronic bronchitis, current smoking
- *AI:* ● recommends. Today: early research
- *Guidance to check:* GOLD: COPD follow-up treatment; FDA: dupilumab and mepolizumab labels
- *Documents:* [2026 REPORT Global Strategy for the Diagnosis, Management, and Prevention of (COPD; title cut…](https://goldcopd.org/wp-content/uploads/2026/01/GOLD-REPORT-2026-v1.3-8Dec2025_WMV2.pdf) (2026)
- <sub>`pulmon-015`, checked by an AI acting as a specialist</sub>

**Add an inhaled steroid to dual bronchodilators in COPD with repeated flare-ups?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Add inhaled steroid / Continue dual bronchodilators / Add azithromycin or roflumilast
- *It depends on:* exacerbations in past year, blood eosinophils, prior pneumonia, asthma features, age and frailty, mycobacterial infection
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CTS: COPD pharmacotherapy; ATS: COPD pharmacologic management
- *Documents:* [Implementing the 2023 Canadian Thoracic Society guideline on pharmacotherapy in patients with…](https://doi.org/10.46747/cfp.7210610) (2026); [2026 REPORT Global Strategy for the Diagnosis, Management, and Prevention of (COPD; title cut…](https://goldcopd.org/wp-content/uploads/2026/01/GOLD-REPORT-2026-v1.3-8Dec2025_WMV2.pdf) (2026)
- <sub>`pulmon-013`, checked by an AI acting as a specialist</sub>

**Add ensifentrine when breathlessness persists on two long-acting bronchodilators?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Add ensifentrine / Change the inhaler device or drugs / Pulmonary rehabilitation first / Look for heart disease or another cause
- *It depends on:* breathlessness score, inhaler technique, flare-ups and eosinophils, past depression or suicidal thoughts, ability to use a nebulizer twice daily, heart disease checked
- *AI:* ● recommends. Today: early research
- *Guidance to check:* GOLD: COPD follow-up treatment; FDA: ensifentrine label
- *Documents:* [2026 REPORT Global Strategy for the Diagnosis, Management, and Prevention of (COPD; title cut…](https://goldcopd.org/wp-content/uploads/2026/01/GOLD-REPORT-2026-v1.3-8Dec2025_WMV2.pdf) (2026)
- <sub>`pulmon-108`, checked by an AI acting as a specialist</sub>

**Choose azithromycin or roflumilast to prevent COPD flare-ups?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Azithromycin / Roflumilast / Biologic if eosinophils are raised / Neither, and improve inhaler use and rehabilitation
- *It depends on:* current smoking, QT interval and hearing, chronic bronchitis and lung function, blood eosinophils, low weight or depression, mycobacterial culture
- *AI:* ● recommends. Today: early research
- *Guidance to check:* GOLD: COPD follow-up treatment; FDA: roflumilast label
- *Documents:* [2026 REPORT Global Strategy for the Diagnosis, Management, and Prevention of (COPD; title cut…](https://goldcopd.org/wp-content/uploads/2026/01/GOLD-REPORT-2026-v1.3-8Dec2025_WMV2.pdf) (2026)
- <sub>`pulmon-110`, checked by an AI acting as a specialist</sub>

**Give antibiotics for a COPD flare-up treated outside hospital?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Steroid and bronchodilator without antibiotic / Add antibiotic / Delayed prescription with review
- *It depends on:* sputum color and volume, breathlessness, severity of COPD, chest X-ray, recent antibiotic use, drug interactions
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* VA/DoD: COPD
- <sub>`pulmon-014`, checked by an AI acting as a specialist</sub>

**Start a heart-selective beta blocker for heart disease in severe COPD?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start a heart-selective beta blocker low and watch / Use another heart drug / Wait until the flare-up settles
- *It depends on:* reason for the drug, asthma features, resting heart rate and blood pressure, recent flare-up, bronchodilator use, lung function
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA/ACC/HFSA: heart failure; GOLD: heart disease with COPD
- *Documents:* [2026 REPORT Global Strategy for the Diagnosis, Management, and Prevention of (COPD; title cut…](https://goldcopd.org/wp-content/uploads/2026/01/GOLD-REPORT-2026-v1.3-8Dec2025_WMV2.pdf) (2026)
- <sub>`pulmon-111`, checked by an AI acting as a specialist</sub>

**How long should oral steroids run for a COPD flare-up?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Short fixed course / Slow taper for long-term users / No steroid if eosinophils are low / Extend and reassess the diagnosis
- *It depends on:* blood eosinophils now, long-term steroid use, response by day three, diabetes, delirium or psychosis risk, courses in past year
- *AI:* ● recommends. Today: early research
- *Guidance to check:* GOLD: treatment of COPD flare-ups; VA/DoD: COPD
- *Documents:* [2026 REPORT Global Strategy for the Diagnosis, Management, and Prevention of (COPD; title cut…](https://goldcopd.org/wp-content/uploads/2026/01/GOLD-REPORT-2026-v1.3-8Dec2025_WMV2.pdf) (2026)
- <sub>`pulmon-112`, checked by an AI acting as a specialist</sub>

**Prescribe long-term home oxygen after a COPD hospital stay, or retest once stable?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Prescribe continuous oxygen / Short-term oxygen with retest date / Ambulatory oxygen only / No oxygen
- *It depends on:* resting oxygen level on room air, weeks since flare-up, cor pulmonale or high red cell count, exertional drop, current smoking and fire risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATS: home oxygen therapy; CMS: home oxygen coverage
- *Documents:* [Home Oxygen Therapy for Adults with Chronic Lung Disease. An Official American Thoracic…](https://doi.org/10.1164/rccm.202009-3608st) (2020)
- <sub>`pulmon-016`, checked by an AI acting as a specialist</sub>

**Which inhaler device for a person with COPD who has a weak breath, stiff hands or poor memory?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Spacer with metered-dose inhaler / Soft-mist inhaler / Dry powder inhaler / Nebulized long-acting drugs
- *It depends on:* breathing-in strength, hand strength and coordination, memory, helper at home, devices already used, coverage
- *AI:* ● recommends. Today: early research
- *Guidance to check:* GOLD: inhaler device choice in COPD
- *Documents:* [2026 REPORT Global Strategy for the Diagnosis, Management, and Prevention of (COPD; title cut…](https://goldcopd.org/wp-content/uploads/2026/01/GOLD-REPORT-2026-v1.3-8Dec2025_WMV2.pdf) (2026)
- <sub>`pulmon-113`, checked by an AI acting as a specialist</sub>

**Stop portable oxygen that does not ease breathlessness on exertion?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop after a trial shows no benefit / Raise the flow or change equipment and retest / Continue during exertion
- *It depends on:* resting oxygen level, lowest level when walking, walk test with and without oxygen, weight of the equipment, smoking and fire risk, patient wishes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATS: home oxygen therapy
- *Documents:* [Home Oxygen Therapy for Adults with Chronic Lung Disease. An Official American Thoracic…](https://doi.org/10.1164/rccm.202009-3608st) (2020)
- <sub>`pulmon-114`, checked by an AI acting as a specialist</sub>

**Stop the inhaled steroid after pneumonia in a patient on triple inhaled therapy for COPD?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop the steroid and keep both bronchodilators / Continue triple therapy / Lower the steroid dose or change its type
- *It depends on:* blood eosinophils, flare-ups before the steroid was added, asthma features, number of pneumonias, steroid type and dose, mycobacteria in sputum
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATS: COPD pharmacologic management; VA/DoD: COPD
- <sub>`pulmon-115`, checked by an AI acting as a specialist</sub>

**Arrange oxygen for a person with COPD who plans to fly?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Fly without added oxygen / Altitude simulation test first / Arrange in-flight oxygen / Delay the flight
- *It depends on:* resting oxygen level, exertional drop, current home oxygen, flight length, recent flare-up or collapsed lung, trouble on past flights
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AsMA: airline travel with lung disease
- <sub>`pulmon-116`, checked by an AI acting as a specialist</sub>

**Refer for lung transplant evaluation in very severe COPD?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Refer now / Assess for valves or volume reduction first / Rehabilitate and review in months / Palliative care without transplant
- *It depends on:* BODE index trend, hospital stays with high carbon dioxide, lung function, suitability for valves or volume reduction, age and frailty, smoking and nicotine status
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ISHLT: lung transplant candidate selection
- <sub>`pulmon-117`, checked by an AI acting as a specialist</sub>

**Start palliative care and advance care planning in very severe COPD?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Early palliative referral / Goals conversation by the usual team / Revisit at next review
- *It depends on:* breathlessness at rest, recent admissions, prior ventilation, weight loss, patient goals, caregiver strain
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ATS: palliative care in serious respiratory illness
- *Documents:* [Palliative Care Early in the Care Continuum among Patients with Serious Respiratory Illness:…](https://doi.org/10.1164/rccm.202207-1262st) (2022)
- <sub>`pulmon-017`, checked by an AI acting as a specialist</sub>

**Start pulmonary rehabilitation within weeks of a COPD hospital stay, or wait?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Center program within weeks of discharge / Home or video program / Wait until fully recovered
- *It depends on:* days since discharge, strength and falls, transport, heart disease, oxygen need, patient willingness
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATS: pulmonary rehabilitation; GOLD: care after a COPD flare-up
- *Documents:* [2027 REPORT Global Strategy for the Diagnosis, Management, and Prevention of (COPD; title cut…](https://goldcopd.org/wp-content/uploads/2026/11/GOLD-Report-2027-FINAL-v1.0-15Nov2026_Reduced_WMV.pdf) (2026)
- <sub>`pulmon-118`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>CPAP follow-up</b> (4)</summary>

**Let an inpatient use their own CPAP machine from home tonight?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Use the home machine after a safety check / Use a hospital machine at home settings / Use monitored ventilation support instead
- *It depends on:* machine condition and recall status, settings known, oxygen needed, alertness, drugs that slow breathing, hospital machine in stock
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* AASM: sleep apnea in hospitalized adults; Local policy
- <sub>`pulmon-310`, draft</sub>

**Which fix for an air leak, dry mouth or sore nose on CPAP?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Refit or change the mask / Raise humidity and treat the nose / Lower or auto-adjust the pressure
- *It depends on:* leak data, mask type, mouth breathing, blocked nose, pressure setting, facial hair or skin marks
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AASM: positive airway pressure treatment
- <sub>`pulmon-307`, draft</sub>

**Which CPAP users on the remote data list should be contacted first?**

- *When:* Hand over and follow up · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Call today / Send an automatic message / Review at the next visit
- *It depends on:* hours used, days since starting, leak, remaining breathing pauses, sleepiness while driving, cover deadline
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AASM: telemedicine and positive airway pressure follow-up
- <sub>`pulmon-308`, draft</sub>

**Does this patient's use record meet the insurer's rule to keep the CPAP machine?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Certify continued need / Extend the trial and fix problems / Retest and restart the process
- *It depends on:* nights of use, hours each night, days since start, symptom benefit noted, visit date, reason for missed nights
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* CMS: CPAP national coverage
- <sub>`pulmon-309`, draft</sub>

</details>

<details>
<summary><b>Cystic fibrosis</b> (10)</summary>

**Which next step after a positive newborn screen with a sweat test in the gray range?**

- *When:* Diagnose · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Repeat sweat test and wider gene test / Follow yearly as an unclear result / Treat as cystic fibrosis at an accredited center
- *It depends on:* sweat chloride value, gene variants found, variant known to cause disease, symptoms and growth, throat cultures, family history
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Cystic Fibrosis Foundation: inconclusive newborn screen
- *Documents:* [Cystic Fibrosis Foundation Evidence-Based Guideline for the Management of CRMS/CFSPID](https://doi.org/10.1542/peds.2023-064657) (2024)
- <sub>`pulmon-119`, checked by an AI acting as a specialist</sub>

**Start a CFTR modulator, and which one, for this patient's gene variants?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Elexacaftor combination / Vanzacaftor combination / Ivacaftor alone or an older combination / Hold until liver tests or drug changes are done
- *It depends on:* gene variants, age, liver tests and liver disease, interacting drugs, mood history, pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Cystic Fibrosis Foundation: CFTR modulator therapy; FDA: CFTR modulator labeling
- *Documents:* [Cystic Fibrosis - GeneReviews](https://ncbi.nlm.nih.gov/books/NBK1250/?amp=) (2026)
- <sub>`pulmon-018`, checked by an AI acting as a specialist</sub>

**Treat a cystic fibrosis flare-up at home or admit for IV antibiotics?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Oral antibiotics / Home IV antibiotics / Hospital IV antibiotics
- *It depends on:* drop in FEV1, oxygen saturation, past airway cultures, failed oral course, kidney function, home support
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Cystic Fibrosis Foundation: pulmonary exacerbations
- <sub>`pulmon-019`, checked by an AI acting as a specialist</sub>

**Treat a first Pseudomonas growth in cystic fibrosis when there are no symptoms?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Inhaled antibiotic course / Inhaled plus oral antibiotic / Repeat the culture first if the sample is doubtful
- *It depends on:* age, first growth or return, mucoid or not, lung function change, kidney function and hearing, cough after inhaled drugs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Cystic Fibrosis Foundation: Pseudomonas eradication
- *Documents:* [Cystic Fibrosis - GeneReviews](https://ncbi.nlm.nih.gov/books/NBK1250/?amp=) (2026)
- <sub>`pulmon-120`, checked by an AI acting as a specialist</sub>

**What to offer when no approved modulator fits a person's cystic fibrosis variants?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Full daily airway treatment / Gene or RNA therapy trial / Supervised off-label modulator trial / Repeat full gene sequencing
- *It depends on:* both variants confirmed, any residual function, lung function, laboratory response of the person's cells, trial sites within reach, insurance
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Cystic Fibrosis Foundation: CFTR modulator therapy
- <sub>`pulmon-121`, checked by an AI acting as a specialist</sub>

**Which steps when a person with cystic fibrosis coughs up blood?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Antibiotics and early clinic review / Admit, give antibiotics and pause irritant inhalers / Bronchial artery embolization with airway support
- *It depends on:* volume in a day, oxygen level, past bleeds, anti-inflammatory or anticoagulant drugs, vitamin K or liver disease, positive pressure or salt mist use
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Cystic Fibrosis Foundation: hemoptysis and pneumothorax
- *Documents:* [Pneumothorax and Hemoptysis Clinical Care Guidelines (listed on Clinical Care Guidelines page)](https://www.cff.org/medical-professionals/clinical-care-guidelines)
- <sub>`pulmon-122`, checked by an AI acting as a specialist</sub>

**Continue the modulator through pregnancy and breastfeeding in cystic fibrosis?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue, with liver tests and infant eye check / Stop and restart if lung function falls / Pause for the first trimester
- *It depends on:* lung function before pregnancy, which modulator, past decline when stopped, liver tests, trimester, patient wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Cystic Fibrosis Foundation: pregnancy in cystic fibrosis; FDA: CFTR modulator labeling
- <sub>`pulmon-123`, checked by an AI acting as a specialist</sub>

**Stop inhaled salt water or dornase in a person doing well on a modulator?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue both / Stop one at a time with home lung tests / Stop both with close follow-up
- *It depends on:* lung function trend, months on the modulator, sputum volume, bronchiectasis on CT, flare-ups in past year, treatment burden
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Cystic Fibrosis Foundation: chronic lung medications
- <sub>`pulmon-124`, checked by an AI acting as a specialist</sub>

**Switch from the elexacaftor combination to the once-daily vanzacaftor combination?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stay on the current drug / Switch / Wait until liver tests or mood settle
- *It depends on:* gene variants, age, sweat chloride on current drug, missed evening doses, liver tests, mood or sleep problems
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: vanzacaftor-tezacaftor-deutivacaftor label
- <sub>`pulmon-125`, checked by an AI acting as a specialist</sub>

**Refer a person with cystic fibrosis for lung transplant evaluation?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Refer now / Optimize treatment and review within months / Palliative care without transplant
- *It depends on:* FEV1 level and trend on treatment, walk distance and oxygen need, large bleed or collapsed lung, high carbon dioxide, weight, resistant germs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Cystic Fibrosis Foundation: lung transplant referral
- *Documents:* [Lung transplant referral for individuals with cystic fibrosis: Cystic Fibrosis Foundation…](https://doi.org/10.1016/j.jcf.2019.03.002) (2019)
- <sub>`pulmon-126`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Diffuse alveolar bleeding</b> (3)</summary>

**Do bronchoscopy tonight for suspected bleeding from the lung's air sacs?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Bronchoscopy with serial washings now / Secure the airway first then bronchoscopy / Treat and defer if too unstable / CT and blood tests are enough
- *It depends on:* oxygen level and trend, falling hemoglobin, coughing blood or not, blood thinner or low platelets, kidney or joint signs, transplant or chemotherapy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`pulmon-127`, checked by an AI acting as a specialist</sub>

**Is bleeding into both lungs from vasculitis, clotting trouble, infection or the heart?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Bronchoscopy with washings to confirm and culture / Send vasculitis tests and call nephrology or rheumatology / Correct clotting and stop blood thinner / Diurese and get urgent echo / Broad infection tests and treatment
- *It depends on:* hemoglobin drop and scan pattern, urine red cells and creatinine, ANCA and basement membrane antibodies, INR and platelets, echo and mitral valve, drugs or cocaine and vaping, fever and cultures
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR (rheumatology): ANCA-associated vasculitis; Local policy
- <sub>`pulmon-128`, checked by an AI acting as a specialist</sub>

**Start high-dose steroids before antibody results in severe lung bleeding?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Steroid now with infection cover / Steroid plus early plasma exchange call for suspected basement membrane disease / Wait for same-day results if stable / No steroid when clotting or heart is the cause
- *It depends on:* oxygen or ventilator need, rising creatinine or red cell casts, infection evidence, recent transplant, clotting results, time to antibody results
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR (rheumatology): ANCA-associated vasculitis; KDIGO: anti-glomerular basement membrane disease
- *Documents:* [2021 American College of Rheumatology/Vasculitis Foundation Guideline for the Management of…](https://doi.org/10.1002/art.41773) (2021); [Executive summary of the KDIGO 2021 Guideline for the Management of Glomerular Diseases](https://doi.org/10.1016/j.kint.2021.05.015) (2021)
- <sub>`pulmon-129`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Floppy central airway</b> (1)</summary>

**Which treatment for an adult's windpipe that collapses on breathing out?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Treat lung disease and clear mucus / CPAP trial / Short stent trial to test benefit / Surgical support of the windpipe
- *It depends on:* degree and length of collapse on CT or scope, COPD or asthma control, repeated infections, body weight, past tube or stent, surgical fitness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`pulmon-271`, draft</sub>

</details>

<details>
<summary><b>Hemoptysis</b> (6)</summary>

**Go straight to airway control and embolization in a patient coughing up large amounts of blood?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Secure the airway, then embolization / CT angiogram if stable, then embolization / Bronchoscopy to block the bleeding side, then embolization / Emergency surgery if embolization fails
- *It depends on:* rate of bleeding, oxygenation, known bleeding side, anticoagulant use, kidney function, underlying lung disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: hemoptysis
- *Also faced in:* [Heart, chest and vascular surgery](heart-chest-and-vascular-surgery.md)
- <sub>`pulmon-020`, checked by an AI acting as a specialist</sub>

**Scan or scope first for small amounts of blood in sputum?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Chest X-ray and review if low risk / CT with contrast / CT, then bronchoscopy / Bronchoscopy the same day
- *It depends on:* amount and days, age and smoking, chest X-ray result, past cancer or tuberculosis, infection signs, anticoagulant use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: hemoptysis
- <sub>`pulmon-130`, checked by an AI acting as a specialist</sub>

**Is a bigger bleed likely enough to admit a patient coughing up small amounts of blood?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Home with urgent clinic review / Overnight observation / Admit where embolization is available / Transfer before the bleed grows
- *It depends on:* amount and trend over a day, oxygen level, cavity, fungal ball or cancer on CT, enlarged bronchial arteries, anticoagulant use, distance from hospital
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: hemoptysis
- <sub>`pulmon-261`, draft</sub>

**Give tranexamic acid to a patient coughing up modest amounts of blood?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Nebulized tranexamic acid while treating the cause / Oral or IV tranexamic acid / No drug, observe and treat the cause / Embolization now
- *It depends on:* cause such as bronchiectasis, amount and trend, oxygen level, past or current clots, kidney function, wheeze with nebulizers, embolization available on site
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CHEST: adult bronchiectasis
- *Documents:* [Management of Adult Bronchiectasis: An American College of Chest Physicians Clinical Practice…](https://doi.org/10.1016/j.chest.2026.06.057) (2026)
- <sub>`pulmon-131`, checked by an AI acting as a specialist</sub>

**Hold, reverse or continue an anticoagulant when a patient coughs up blood?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue with close watch / Hold and reassess daily / Hold and reverse / Hold and place a vein filter for a recent clot
- *It depends on:* amount and rate, oxygen level, reason for the anticoagulant, last dose and kidney function, INR or drug level, source on CT
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC: bleeding on oral anticoagulants
- *Documents:* [2020 ACC Expert Consensus Decision Pathway on Management of Bleeding in Patients on Oral…](https://doi.org/10.1016/j.jacc.2020.04.053) (2020)
- <sub>`pulmon-132`, checked by an AI acting as a specialist</sub>

**Repeat embolization or operate when bleeding returns after embolization?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* CT angiogram for missed vessels, then repeat embolization / Repeat embolization now / Surgery / Comfort-focused care
- *It depends on:* days since the procedure, rate of bleeding, side and lobe, lung function, cause such as fungal ball or cancer, spinal artery seen on angiogram
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: hemoptysis
- <sub>`pulmon-133`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Hepatopulmonary syndrome</b> (1)</summary>

**Refer for liver transplant because liver disease is causing low blood oxygen?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Refer now for transplant with priority points / Home oxygen and repeat blood gas in months / Treat other lung disease first / Oxygen and palliative care if not a candidate
- *It depends on:* arterial oxygen level sitting up, bubble echo result, other lung disease, liver disease severity, age and frailty, lung artery pressure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AASLD: liver transplant evaluation
- *Documents:* [AASLD AST Practice Guideline on adult liver transplantation: Candidate evaluation](https://doi.org/10.1097/hep.0000000000001644) (2026)
- <sub>`pulmon-270`, draft</sub>

</details>

<details>
<summary><b>High-flow oxygen on the ward</b> (2)</summary>

**Move a ward patient on high-flow oxygen to intensive care now?**

- *When:* Monitor · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Move to ICU now / Call the outreach team and recheck within the hour / Stay with set call limits
- *It depends on:* oxygen fraction, breathing rate, oxygen saturation, trend over hours, tiredness or confusion, care goals
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* SCCM: recognizing clinical deterioration
- *Documents:* [An Index Combining Respiratory Rate and Oxygenation to Predict Outcome of Nasal High-Flow…](https://pubmed.ncbi.nlm.nih.gov/30576221/) (2019)
- <sub>`pulmon-288`, draft</sub>

**Lower the flow or the oxygen percentage first when weaning high-flow nasal oxygen?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Lower the oxygen percentage first / Lower the flow first / Lower both together in steps
- *It depends on:* oxygen percentage, flow rate, breathing rate, carbon dioxide risk, comfort, hours stable
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AARC: adult oxygen therapy in acute care; Local policy
- <sub>`pulmon-289`, draft</sub>

</details>

<details>
<summary><b>Home oxygen</b> (3)</summary>

**Does this patient meet the cover rules for home oxygen after today's walk test?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Order with today's results / Repeat the test in the correct form / Do not order and treat the cause
- *It depends on:* resting oxygen level, exertion level, level on oxygen, test date and setting, diagnosis, heart failure signs
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* CMS: home oxygen national coverage
- <sub>`pulmon-300`, draft</sub>

**Supply home oxygen when someone in the home still smokes?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Supply with a signed fire safety plan / Delay until smoking stops or moves outside / Supply only in a supervised setting
- *It depends on:* who smokes, past burns, oxygen need, memory or judgment, willingness to change, smoke alarms
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ATS: home oxygen therapy; Joint Commission: home care oxygen fire safety
- <sub>`pulmon-301`, draft</sub>

**Take away home oxygen when the three-month recheck shows better levels?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop and collect the equipment / Keep for sleep or exertion only / Keep and retest in some weeks
- *It depends on:* resting level on room air, exertion level, sleep level, reason it was started, recent flare-up, patient worry
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* ATS and CHEST: Choosing Wisely home oxygen
- <sub>`pulmon-302`, draft</sub>

</details>

<details>
<summary><b>Insomnia</b> (7)</summary>

**Deliver insomnia therapy by app, video visit or in person?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Digital program / Video visits with a therapist / In-person therapy / Brief therapy from primary care
- *It depends on:* wait for a therapist, reading and digital skills, bipolar disorder or seizures, depression or suicidal thoughts, earlier failed attempt, patient preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AASM: behavioral treatment of insomnia; VA/DoD: chronic insomnia and obstructive sleep apnea
- *Documents:* [Behavioral and psychological treatments for chronic insomnia disorder in adults: an American…](https://doi.org/10.5664/jcsm.8986) (2021); [Clinical Practice Guideline for the Management of Chronic Insomnia Disorder and Obstructive…](https://www.healthquality.va.gov/HEALTHQUALITY/guidelines/CD/insomnia/I-OSA-CPG_2025-Guideline_final_20250915.pdf) (2025)
- <sub>`pulmon-134`, checked by an AI acting as a specialist</sub>

**Prescribe a sleeping pill for chronic insomnia, or cognitive behavioral therapy alone?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Behavioral therapy alone / Behavioral therapy plus a medicine / Medicine alone when therapy is not possible / Treat underlying disorder first
- *It depends on:* age and falls risk, access to and prior trial of therapy, need for quick sleep gain, opioid or alcohol use, untreated sleep apnea, depression
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AASM: combination treatment for insomnia; VA/DoD: chronic insomnia and obstructive sleep apnea
- *Documents:* [Combination treatment for chronic insomnia disorder in adults: an American Academy of Sleep…](https://doi.org/10.1007/s44470-025-00038-8) (2026); [Clinical Practice Guideline for the Management of Chronic Insomnia Disorder and Obstructive…](https://www.healthquality.va.gov/HEALTHQUALITY/guidelines/CD/insomnia/I-OSA-CPG_2025-Guideline_final_20250915.pdf) (2025)
- <sub>`pulmon-021`, checked by an AI acting as a specialist</sub>

**Treat insomnia or sleep apnea first when a patient has both?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Treat both together / Behavioral insomnia therapy then CPAP / CPAP first and recheck sleep
- *It depends on:* main complaint, apnea severity and oxygen dips, CPAP tolerance, daytime sleepiness and driving, sedative use, heart disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* VA/DoD: chronic insomnia and obstructive sleep apnea
- *Documents:* [Clinical Practice Guideline for the Management of Chronic Insomnia Disorder and Obstructive…](https://www.healthquality.va.gov/HEALTHQUALITY/guidelines/CD/insomnia/I-OSA-CPG_2025-Guideline_final_20250915.pdf) (2025)
- <sub>`pulmon-135`, checked by an AI acting as a specialist</sub>

**Which sleep medicine once a drug is chosen for chronic insomnia?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Orexin blocker / Low-dose doxepin / Zolpidem-type drug for a short period / Ramelteon
- *It depends on:* trouble falling or staying asleep, age and falls, sleep apnea or lung disease, liver disease, depression or substance use, narcolepsy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* VA/DoD: chronic insomnia and obstructive sleep apnea; AASM: drug treatment of insomnia
- *Documents:* [Clinical Practice Guideline for the Pharmacologic Treatment of Chronic Insomnia in Adults: An…](https://doi.org/10.5664/jcsm.6470) (2017); [Clinical Practice Guideline for the Management of Chronic Insomnia Disorder and Obstructive…](https://www.healthquality.va.gov/HEALTHQUALITY/guidelines/CD/insomnia/I-OSA-CPG_2025-Guideline_final_20250915.pdf) (2025)
- <sub>`pulmon-136`, checked by an AI acting as a specialist</sub>

**Stop an orexin blocker when sleep paralysis, sleepwalking or low mood appears?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop and use behavioral therapy / Stop and switch to another class / Lower the dose and watch
- *It depends on:* link in time to the drug, suicidal thoughts, sudden weakness with emotion, dose and interacting drugs, alcohol, next-day sleepiness and driving
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: orexin receptor blocker labels
- <sub>`pulmon-137`, checked by an AI acting as a specialist</sub>

**Taper, switch or continue a zolpidem-type drug taken nightly for years?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Slow taper with behavioral therapy / Slow taper alone / Switch to a safer sleep drug / Continue lowest dose with review date
- *It depends on:* age, falls or memory trouble, dose and years of use, alcohol, opioid or benzodiazepine use, access to behavioral therapy, sleep apnea, readiness to stop
- *AI:* ● recommends. Today: early research
- *Guidance to check:* College of Family Physicians of Canada: stopping sleep drugs; AGS: Beers Criteria
- *Documents:* [Alternative Treatments to Selected Medications in the 2023 American Geriatrics Society Beers…](https://doi.org/10.1111/jgs.19500) (2025)
- <sub>`pulmon-138`, checked by an AI acting as a specialist</sub>

**Which next step when insomnia persists after a full course of behavioral therapy?**

- *When:* Monitor · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Sleep study for a missed disorder / Repeat or intensify therapy / Add a sleep medicine / Treat mood, pain or body clock
- *It depends on:* sleep diary and sessions completed, snoring or pauses, restless legs, late or early body clock, mood or pain, alcohol, caffeine or other drugs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AASM: chronic insomnia
- *Documents:* [Behavioral and psychological treatments for chronic insomnia disorder in adults: an American…](https://doi.org/10.5664/jcsm.8986) (2021)
- <sub>`pulmon-139`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Interstitial lung disease</b> (27)</summary>

**Scan a well relative of a person with familial pulmonary fibrosis?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Chest CT and lung function now / Lung function and exam only / Gene counseling first / No tests, return if symptoms appear
- *It depends on:* number of affected relatives, age, known family gene change or short telomeres, smoking, breathlessness or crackles, wish to know
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Pulmonary Fibrosis Foundation: genetic testing in pulmonary fibrosis
- <sub>`pulmon-262`, draft</sub>

**Order a wide autoimmune antibody panel in new lung scarring without joint or skin symptoms?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Basic antibody set only / Basic set plus myositis and scleroderma antibodies / Basic set and rheumatology visit / Add tests only if signs appear later
- *It depends on:* age under 60 and sex, CT pattern, dry eyes or cold white fingers, muscle weakness or muscle enzymes, family history, pace of worsening
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATS: idiopathic pulmonary fibrosis; ACR (rheumatology): interstitial lung disease in rheumatic disease
- <sub>`pulmon-140`, checked by an AI acting as a specialist</sub>

**Order gene and telomere tests when pulmonary fibrosis runs in the family or starts young?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Counseling then gene panel and telomere length / Telomere length only / No test but screen relatives by symptoms / Defer until result would change care
- *It depends on:* relatives with lung fibrosis, age at onset, early gray hair, low blood counts, unexplained liver disease, transplant or immunosuppressant plans
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Pulmonary Fibrosis Foundation: genetic testing in pulmonary fibrosis
- <sub>`pulmon-141`, checked by an AI acting as a specialist</sub>

**Diagnose hypersensitivity pneumonitis and advise removing the exposure without a biopsy?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Team diagnosis and exposure removal / Lavage first / Cryobiopsy or surgical biopsy / Steroid trial with reassessment
- *It depends on:* identified exposure, CT pattern with air trapping, lavage lymphocyte count, fibrosis present, antibody tests, response to avoidance
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATS: hypersensitivity pneumonitis
- *Documents:* [Diagnosis of Hypersensitivity Pneumonitis in Adults. An Official ATS/JRS/ALAT Clinical…](https://doi.org/10.1164/rccm.202005-2032st) (2020)
- <sub>`pulmon-023`, checked by an AI acting as a specialist</sub>

**Diagnose idiopathic pulmonary fibrosis from CT and history without a lung biopsy?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Team diagnosis without biopsy / Cryobiopsy / Surgical biopsy / Lavage and exposure work-up
- *It depends on:* CT pattern, age, smoking history, autoimmune tests, mold or bird exposure, drug history
- *AI:* ▲ informs. Today: authorized product, such as Imvaria Fibresolve
- *Guidance to check:* ATS: idiopathic pulmonary fibrosis
- *Documents:* [Idiopathic Pulmonary Fibrosis (an Update) and Progressive Pulmonary Fibrosis in Adults: An…](https://doi.org/10.1164/rccm.202202-0399st) (2022)
- <sub>`pulmon-022`, checked by an AI acting as a specialist</sub>

**Is sudden worsening an acute flare of fibrosis, infection, heart failure or a clot?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* CT angiogram plus infection tests with antibiotic cover / Diuretic trial and echo / Stop a suspect drug / Treat as acute flare once others are excluded
- *It depends on:* days of worsening, new ground-glass change on CT, fever and cultures, natriuretic peptide, clot risk and kidney function, new drugs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATS: idiopathic pulmonary fibrosis
- *Documents:* [Idiopathic Pulmonary Fibrosis (an Update) and Progressive Pulmonary Fibrosis in Adults: An…](https://doi.org/10.1164/rccm.202202-0399st) (2022)
- <sub>`pulmon-024`, checked by an AI acting as a specialist</sub>

**Take lung tissue by cryobiopsy or surgery, or treat on a working diagnosis, when CT is unclear?**

- *When:* Diagnose · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Cryobiopsy through a bronchoscope / Surgical biopsy / Lavage without biopsy / Working diagnosis by the team with close review
- *It depends on:* lung capacity and diffusing capacity, raised lung artery pressure, oxygen level, bleeding risk and blood thinners, age and frailty, local cryobiopsy experience
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATS: idiopathic pulmonary fibrosis
- *Documents:* [Idiopathic Pulmonary Fibrosis (an Update) and Progressive Pulmonary Fibrosis in Adults: An…](https://doi.org/10.1164/rccm.202202-0399st) (2022)
- <sub>`pulmon-142`, checked by an AI acting as a specialist</sub>

**Take this case to the lung scarring team meeting, or decide in clinic?**

- *When:* Diagnose · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Discuss at the next meeting / Decide now in clinic / Call the specialist center before the meeting
- *It depends on:* scan pattern, blood tests, exposure history, speed of decline, biopsy being considered, treatment about to start
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATS: idiopathic and progressive pulmonary fibrosis
- <sub>`pulmon-312`, draft</sub>

**Is pulmonary fibrosis advanced enough to add palliative care now?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Palliative referral alongside treatment / Goals talk by the lung team and retest in months / Palliative care and transplant evaluation together
- *It depends on:* age and sex, lung capacity and diffusing capacity, fall over past six months, oxygen need, recent hospital stay, breathlessness and cough burden
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ATS: palliative care in serious respiratory illness; ATS: idiopathic pulmonary fibrosis
- *Documents:* [Palliative Care Early in the Care Continuum among Patients with Serious Respiratory Illness:…](https://doi.org/10.1164/rccm.202207-1262st) (2022); [A multidimensional index and staging system for idiopathic pulmonary fibrosis.](https://doi.org/10.7326/0003-4819-156-10-201205150-00004) (2012)
- <sub>`pulmon-252`, draft</sub>

**Is early lung scarring likely enough to progress to start an antifibrotic before decline is proven?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Repeat lung function in three to four months / Start an antifibrotic now / Treat inflammation or remove the exposure first / Clinical trial
- *It depends on:* underlying diagnosis, scar extent and honeycombing on CT, lung capacity and diffusing capacity, family history or short telomeres, active inflammation, side effect risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATS: progressive pulmonary fibrosis
- <sub>`pulmon-253`, draft</sub>

**Is recovery likely enough in pulmonary fibrosis to offer intubation for sudden breathing failure?**

- *When:* Risk and prognosis · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* High-flow oxygen or mask as the limit / Time-limited trial of intubation / Lung bypass support as a bridge to transplant / Comfort-focused care
- *It depends on:* cause that can be reversed, scar extent and lung capacity before, transplant listing or candidacy, frailty, oxygen used at home, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATS: idiopathic pulmonary fibrosis; ATS: palliative care in serious respiratory illness
- <sub>`pulmon-254`, draft</sub>

**Add drug treatment for lung Langerhans cell disease when quitting smoking is not enough?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Intensify quitting support and watch / Cladribine or cytarabine / Targeted drug for a gene change / Transplant referral
- *It depends on:* smoking, vaping or cannabis use now, lung function trend, bone or pituitary disease, raised lung artery pressure, BRAF or related gene change, infection risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Histiocyte Society: Langerhans cell histiocytosis in adults
- *Documents:* [International expert consensus recommendations for the diagnosis and treatment of Langerhans…](https://doi.org/10.1182/blood.2021014343) (2022)
- <sub>`pulmon-143`, checked by an AI acting as a specialist</sub>

**Give high-dose steroids for an acute flare of pulmonary fibrosis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* High-dose steroid plus infection cover / Infection cover and support without steroid / Steroid and urgent transplant center call / Comfort-focused care
- *It depends on:* new ground-glass change on CT, infection tests, heart failure and clot excluded, type of lung fibrosis, transplant candidate, patient goals on ventilation
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATS: idiopathic pulmonary fibrosis
- *Documents:* [Idiopathic Pulmonary Fibrosis (an Update) and Progressive Pulmonary Fibrosis in Adults: An…](https://doi.org/10.1164/rccm.202202-0399st) (2022)
- <sub>`pulmon-144`, checked by an AI acting as a specialist</sub>

**Prescribe walking oxygen when levels drop only on exertion in lung fibrosis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Portable oxygen for exertion / Trial walk on oxygen then decide / Rehabilitation and fan without oxygen / Continuous oxygen if resting level is also low
- *It depends on:* lowest level on a walk test, resting and sleeping level, relief of breathlessness on trial, activity outside home, smoking in the home, ability to carry equipment
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATS: home oxygen therapy; CMS: home oxygen coverage
- *Documents:* [Home Oxygen Therapy for Adults with Chronic Lung Disease. An Official American Thoracic…](https://doi.org/10.1164/rccm.202009-3608st) (2020)
- <sub>`pulmon-145`, checked by an AI acting as a specialist</sub>

**Start an antifibrotic, an immunosuppressant or both in progressive lung fibrosis?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Antifibrotic / Immunosuppressant / Both / Monitor closely
- *It depends on:* underlying diagnosis, decline in lung capacity, CT pattern, autoimmune disease, liver tests, bleeding risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATS: progressive pulmonary fibrosis; ACR (rheumatology): interstitial lung disease in rheumatic disease
- *Documents:* [Idiopathic Pulmonary Fibrosis (an Update) and Progressive Pulmonary Fibrosis in Adults: An…](https://doi.org/10.1164/rccm.202202-0399st) (2022); [FDA approves drug to treat chronic progressive lung disease (nerandomilast)](https://www.fda.gov/drugs/news-events-human-drugs/fda-approves-drug-treat-chronic-progressive-lung-disease) (2025); [2023 American College of Rheumatology (ACR)/American College of Chest Physicians (CHEST)…](https://doi.org/10.1002/art.42861) (2024)
- <sub>`pulmon-026`, checked by an AI acting as a specialist</sub>

**Start sirolimus for lymphangioleiomyomatosis, or watch lung function?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Watch with regular lung function / Start sirolimus / Everolimus if sirolimus is not tolerated / Refer for transplant
- *It depends on:* FEV1 level and yearly fall, chyle leak or kidney tumor, pregnancy plans, oxygen need, recent or planned surgery, infection risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATS: lymphangioleiomyomatosis; FDA: sirolimus label
- *Documents:* [Official American Thoracic Society/Japanese Respiratory Society Clinical Practice Guidelines:…](https://doi.org/10.1164/rccm.201607-1384st) (2016)
- <sub>`pulmon-146`, checked by an AI acting as a specialist</sub>

**Wash out the lungs, give inhaled GM-CSF or watch in autoimmune alveolar proteinosis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch and stop smoking / Whole-lung lavage / Inhaled GM-CSF off label or in a trial / Rituximab if others fail
- *It depends on:* oxygen level at rest and exertion, GM-CSF antibody result, diffusing capacity, lung infection, fitness for anesthesia, access to off-label or trial drug
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ERS: pulmonary alveolar proteinosis
- *Documents:* [European Respiratory Society guidelines for the diagnosis and management of pulmonary alveolar…](https://doi.org/10.1183/13993003.00725-2024) (2024); [Savara Informed That FDA Will Not Take Action on the Molgramostim BLA by the PDUFA Date](https://www.drugs.com/nda/molbreevi_261120.html) (2026)
- <sub>`pulmon-147`, checked by an AI acting as a specialist</sub>

**Which antifibrotic first for pulmonary fibrosis: nintedanib, pirfenidone or nerandomilast?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Nintedanib / Pirfenidone / Nerandomilast / Nerandomilast added to current antifibrotic
- *It depends on:* underlying diagnosis, liver tests, anticoagulant use and bleeding risk, diarrhea or weight loss, interacting drugs, current antifibrotic use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATS: idiopathic pulmonary fibrosis; FDA: nerandomilast label
- *Documents:* [FDA approves drug to treat chronic progressive lung disease (nerandomilast)](https://www.fda.gov/drugs/news-events-human-drugs/fda-approves-drug-treat-chronic-progressive-lung-disease) (2025); [FDA approves drug to treat idiopathic pulmonary fibrosis (nerandomilast)](https://www.fda.gov/drugs/news-events-human-drugs/fda-approves-drug-treat-idiopathic-pulmonary-fibrosis) (2025)
- <sub>`pulmon-027`, checked by an AI acting as a specialist</sub>

**Which drug for hypersensitivity pneumonitis that worsens after the exposure is removed?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Steroid course / Steroid plus mycophenolate or azathioprine / Antifibrotic / Antifibrotic plus immunosuppressant
- *It depends on:* scarring on CT, lavage lymphocyte count, lung capacity trend, exposure truly gone, diabetes or infection risk, liver tests and bleeding risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATS: progressive pulmonary fibrosis; FDA: nerandomilast label
- *Documents:* [Idiopathic Pulmonary Fibrosis (an Update) and Progressive Pulmonary Fibrosis in Adults: An…](https://doi.org/10.1164/rccm.202202-0399st) (2022); [FDA approves drug to treat chronic progressive lung disease (nerandomilast)](https://www.fda.gov/drugs/news-events-human-drugs/fda-approves-drug-treat-chronic-progressive-lung-disease) (2025)
- <sub>`pulmon-148`, checked by an AI acting as a specialist</sub>

**Stop amiodarone, methotrexate or immunotherapy when new lung infiltrates appear?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop drug and test / Stop drug and give steroid / Continue while testing / Bronchoscopy first
- *It depends on:* drug and duration, timing of symptoms, CT pattern, infection tests, oxygen need, alternatives for the original disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: immune-related adverse events; FDA: amiodarone and methotrexate labels
- *Documents:* [Management of Immune-Related Adverse Events in Patients Treated With Immune Checkpoint…](https://doi.org/10.1200/jco.21.01440) (2021)
- <sub>`pulmon-025`, checked by an AI acting as a specialist</sub>

**Lower, pause or switch an antifibrotic for diarrhea, weight loss or raised liver enzymes?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Treat side effect and continue / Lower the dose / Pause and restart lower / Switch to another antifibrotic
- *It depends on:* which antifibrotic, how high enzymes and bilirubin are, stool frequency, weight trend, interacting drugs and alcohol, pace of scarring
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: nintedanib and pirfenidone labels; FDA: nerandomilast label
- <sub>`pulmon-149`, checked by an AI acting as a specialist</sub>

**Restart cancer immunotherapy after it has inflamed the lungs?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stay off immunotherapy and watch / Restart after recovery with close checks / Change to another cancer drug
- *It depends on:* severity of the first episode, oxygen now and steroid dose, CT clearing, cancer response so far, other cancer options, past chest radiation or lung fibrosis
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: immune-related adverse events
- *Documents:* [Management of Immune-Related Adverse Events in Patients Treated With Immune Checkpoint…](https://doi.org/10.1200/jco.21.01440) (2021)
- <sub>`pulmon-150`, checked by an AI acting as a specialist</sub>

**Restart steroids for organizing pneumonia that returns during the taper?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Watch mild relapse / Raise steroid then taper slower / Add a steroid-sparing drug / Repeat bronchoscopy or biopsy first
- *It depends on:* symptoms and oxygen level, steroid dose at relapse, number of relapses, infection or cancer excluded, drug or autoimmune trigger, diabetes or bone loss
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`pulmon-151`, checked by an AI acting as a specialist</sub>

**Stop the antifibrotic as pulmonary fibrosis nears the end of life?**

- *When:* Monitor · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Stop and focus on breathlessness and cough / Lower the dose / Continue while tolerated / Decide after a palliative care visit
- *It depends on:* side effects and weight loss, swallowing and pill burden, expected survival, transplant still possible, what the drug means to the patient, cost
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ATS: palliative care in serious respiratory illness
- <sub>`pulmon-152`, checked by an AI acting as a specialist</sub>

**How often to repeat breathing tests in a person with lung scarring?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Every three months / Every four to six months / Once a year / Home spirometry between visits
- *It depends on:* type of scarring, last rate of decline, new symptoms, treatment started, trial or transplant timing, travel burden
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATS: idiopathic and progressive pulmonary fibrosis
- <sub>`pulmon-313`, draft</sub>

**Follow up early lung scarring found by chance on a CT, and how closely?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Lung function now and repeat CT in one to three years / Refer to a lung scarring clinic now / Treat risk factors and rescan only if symptoms appear
- *It depends on:* extent and location on CT, signs of fibrosis such as pulled airways, breathlessness or crackles, lung function and diffusing capacity, smoking or family history, age and other illnesses
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATS: interstitial lung abnormalities
- <sub>`pulmon-153`, checked by an AI acting as a specialist</sub>

**Refer for lung transplant evaluation now in advancing pulmonary fibrosis?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Refer now / Optimize weight and fitness then refer / Palliative care without transplant
- *It depends on:* lung capacity and diffusing capacity trend, oxygen need, age, frailty, other illnesses, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ISHLT: lung transplant candidate selection; ATS: idiopathic pulmonary fibrosis
- *Documents:* [Idiopathic Pulmonary Fibrosis (an Update) and Progressive Pulmonary Fibrosis in Adults: An…](https://doi.org/10.1164/rccm.202202-0399st) (2022)
- <sub>`pulmon-028`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Lung cancer staging</b> (1)</summary>

**Sample chest lymph nodes by ultrasound bronchoscopy before surgery when PET shows none involved?**

- *When:* Risk and prognosis · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Straight to surgery / Ultrasound bronchoscopy node sampling first / Surgical node sampling if the needle result is negative but suspicion is high
- *It depends on:* tumor size, central or peripheral location, node size on CT, PET uptake in nodes and tumor, tumor type, surgical plan
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CHEST: lung cancer staging
- *Documents:* [The American Association for Thoracic Surgery (AATS) 2023 Expert Consensus Document: Staging…](https://doi.org/10.1016/j.jtcvs.2023.04.039) (2023)
- *Also faced in:* [Oncology](oncology.md)
- <sub>`pulmon-154`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Lung function testing</b> (5)</summary>

**Who gets the next lung function test slot when the waiting list is long?**

- *When:* Choose tests · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Fit in this week / Book the next routine slot / Offer simple spirometry sooner elsewhere
- *It depends on:* surgery or treatment date, breathlessness trend, suspected diagnosis, drug needing baseline tests, days waiting, travel distance
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`pulmon-275`, draft</sub>

**Go ahead with spirometry today, or postpone it, after a recent illness or operation?**

- *When:* Choose tests · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Go ahead today / Postpone to a safe date / Ask the ordering doctor before testing
- *It depends on:* recent heart attack, recent eye or chest surgery, collapsed lung, coughing blood, blood pressure, urgency of the result
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* ATS: spirometry standardization
- <sub>`pulmon-276`, draft</sub>

**Go ahead with breathing tests when the patient used an inhaler this morning?**

- *When:* Choose tests · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Test now and record the drug time / Wait some hours and test later today / Rebook with clear instructions
- *It depends on:* which inhaler and when, reason for the test, symptoms now, reversibility needed or not, travel distance, next slot
- *AI:* ■ acts. Today: human judgment
- *Guidance to check:* ATS: spirometry standardization
- <sub>`pulmon-277`, draft</sub>

**Add lung volumes and a gas transfer test to spirometry, or stop at spirometry?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Spirometry only / Add gas transfer / Add lung volumes and gas transfer
- *It depends on:* spirometry pattern, breathlessness out of proportion, scan findings, oxygen level, drug toxicity watch, planned lung surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATS: lung function interpretation
- <sub>`pulmon-279`, draft</sub>

**Accept this spirometry, coach more attempts or rebook when the blows are poor?**

- *When:* Diagnose · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Coach more attempts now / Accept and report with a quality warning / Rebook or use another test method
- *It depends on:* repeatability of blows, cough or early stop, tiredness, language or hearing, purpose of the test, number of attempts
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATS: spirometry standardization
- <sub>`pulmon-278`, draft</sub>

</details>

<details>
<summary><b>Lung nodule</b> (9)</summary>

**Offer yearly low-dose CT screening to a person who smokes or used to smoke?**

- *When:* Prevent and screen · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Shared decision then screen / Do not screen / Diagnostic CT for symptoms
- *It depends on:* age, pack-years, years since quitting, life expectancy, willingness to have surgery, symptoms
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* USPSTF: lung cancer screening; CMS: lung cancer screening
- *Documents:* [Screening for Lung Cancer: US Preventive Services Task Force Recommendation Statement](https://doi.org/10.1001/jama.2021.1117) (2021); [Screening for lung cancer: 2023 guideline update from the American Cancer Society](https://doi.org/10.3322/caac.21811) (2024)
- <sub>`pulmon-029`, checked by an AI acting as a specialist</sub>

**Biopsy a new lung nodule early in an organ transplant recipient?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Bronchoscopy with lavage and biopsy now / CT-guided needle biopsy / Start mold drug while testing / Short repeat CT if small and well
- *It depends on:* months since transplant and rejection treatment, fever, halo or cavity on CT, fungal blood and lavage tests, Epstein-Barr virus level, number of nodules, bleeding risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AST: fungal infection and lymphoma after transplant
- <sub>`pulmon-155`, checked by an AI acting as a specialist</sub>

**Which biopsy route for a suspicious peripheral lung nodule?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Robotic or navigational bronchoscopy / CT-guided needle biopsy / Surgical resection / Lymph node sampling first
- *It depends on:* location, airway leading to nodule, emphysema around path, lymph node enlargement, bleeding risk, surgical fitness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CHEST: pulmonary nodule evaluation
- *Documents:* [Evaluation of individuals with pulmonary nodules: when is it lung cancer? Diagnosis and…](https://doi.org/10.1378/chest.12-2351) (2013); [Cone Beam CT Imaging-Guided Bronchoscopy vs CT Imaging-Guided Transthoracic Needle Biopsy for…](https://doi.org/10.1016/j.chest.2026.02.038) (2026)
- <sub>`pulmon-030`, checked by an AI acting as a specialist</sub>

**Trust a negative PET scan when a lung nodule still looks like cancer?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Biopsy or remove anyway / Repeat CT in about three months / Return to routine follow-up
- *It depends on:* solid part size, ground-glass share, edge shape and growth, smoking and age, past cancer or carcinoid suspicion, blood sugar at scan
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* CHEST: pulmonary nodule evaluation
- *Documents:* [Evaluation of individuals with pulmonary nodules: when is it lung cancer? Diagnosis and…](https://doi.org/10.1378/chest.12-2351) (2013)
- <sub>`pulmon-156`, checked by an AI acting as a specialist</sub>

**Which step next when a biopsy of a suspicious lung nodule finds no clear diagnosis?**

- *When:* Diagnose · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Repeat biopsy by another route / Surgical removal / Repeat CT in about three months / Treat a specific benign finding
- *It depends on:* cancer probability before biopsy, specific benign result or just normal tissue, tool seen inside the nodule, PET uptake, growth, surgical fitness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CHEST: pulmonary nodule evaluation
- *Documents:* [Evaluation of individuals with pulmonary nodules: when is it lung cancer? Diagnosis and…](https://doi.org/10.1378/chest.12-2351) (2013)
- <sub>`pulmon-157`, checked by an AI acting as a specialist</sub>

**Add a blood test for cancer risk before deciding on biopsy of a lung nodule?**

- *When:* Risk and prognosis · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Risk calculator and CT follow-up only / Blood test then decide / PET first / Go straight to biopsy
- *It depends on:* cancer probability from a risk calculator, nodule size and look, PET result, whether result would change the plan, cost and coverage, patient worry
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ATS: lung cancer biomarkers; CHEST: pulmonary nodule evaluation
- <sub>`pulmon-158`, checked by an AI acting as a specialist</sub>

**Keep scanning or remove a part-solid lung nodule that persists?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat CT at set intervals / Limited surgical removal / Biopsy first / Radiation if unfit for surgery
- *It depends on:* solid part size and growth, total size, months of follow-up, number of nodules, lung function and fitness for surgery, patient preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CHEST: pulmonary nodule evaluation
- *Documents:* [Evaluation of individuals with pulmonary nodules: when is it lung cancer? Diagnosis and…](https://doi.org/10.1378/chest.12-2351) (2013)
- <sub>`pulmon-159`, checked by an AI acting as a specialist</sub>

**Is cancer likely enough in a solid lung nodule to remove it without a biopsy first?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Surgical removal with diagnosis during the operation / Biopsy first / Repeat CT in about three months / Focused radiation after team review if unfit
- *It depends on:* cancer probability from a risk calculator, size and edge shape, growth, PET uptake, lung function and surgical fitness, fungal infection risk by region
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* CHEST: pulmonary nodule evaluation
- *Documents:* [Evaluation of individuals with pulmonary nodules: when is it lung cancer? Diagnosis and…](https://doi.org/10.1378/chest.12-2351) (2013)
- *Also faced in:* [Heart, chest and vascular surgery](heart-chest-and-vascular-surgery.md)
- <sub>`pulmon-258`, draft</sub>

**Chase, rebook or close a missed follow-up CT for a lung nodule?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Nurse call and scan within weeks / Nodule clinic visit first / Letter to patient and primary care / Close after shared decision
- *It depends on:* nodule size and type, cancer risk, months overdue, who was told and how, life expectancy and wishes, transport or insurance problems
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Fleischner Society: incidental pulmonary nodules; CHEST: pulmonary nodule evaluation
- *Documents:* [Guidelines for Management of Incidental Pulmonary Nodules Detected on CT Images: From the…](https://doi.org/10.1148/radiol.2017161659) (2017); [Incidental Pulmonary Nodule Detection and Factors Influencing Follow-Up: A Retrospective Study…](https://doi.org/10.1016/j.chpulm.2025.100187) (2026)
- <sub>`pulmon-274`, draft</sub>

</details>

<details>
<summary><b>Lung rehabilitation</b> (1)</summary>

**Who gets the next place in a full lung rehabilitation program?**

- *When:* Hand over and follow up · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Next center place / Home or video program now / Keep on the list with a walking plan
- *It depends on:* recent hospital stay, walking distance, breathlessness score, planned surgery or transplant, transport, home program suitable
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATS: pulmonary rehabilitation
- <sub>`pulmon-299`, draft</sub>

</details>

<details>
<summary><b>Lung transplant aftercare</b> (8)</summary>

**Give mold prevention to every new lung recipient, or only when mold is found?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Inhaled or oral antifungal for all at first / Treat only if washings or blood tests turn positive / Longer prevention for high-risk recipients
- *It depends on:* mold grown before or after transplant, one or two lungs, airway healing problems, strength of immune drugs, liver tests, interaction with tacrolimus
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ISHLT: fungal infection after heart and lung transplant; AST: fungal infection and lymphoma after transplant
- <sub>`pulmon-263`, draft</sub>

**Bring in today a lung transplant recipient whose home breathing test has dropped?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Same-day visit at the transplant center / Nearest emergency department with a call to the center / Repeat readings and tests within two days
- *It depends on:* size of the drop and repeat reading, fever or new cough, oxygen level, months since transplant, missed doses, distance from the center
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ISHLT: acute lung allograft dysfunction
- *Documents:* [ISHLT Consensus Statement on Acute Lung Allograft Dysfunction (ALAD): Definition, Etiology,…](https://doi.org/10.1016/j.healun.2026.02.1677) (2026)
- <sub>`pulmon-264`, draft</sub>

**Scope and biopsy a transplanted lung when function drops, or treat for infection first?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Bronchoscopy with washings and biopsy / Treat infection and retest within days / Steroid course without biopsy
- *It depends on:* size and speed of the drop, fever and virus tests, CT changes, months since transplant, drug levels and missed doses, bleeding risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ISHLT: acute lung allograft dysfunction
- *Documents:* [ISHLT Consensus Statement on Acute Lung Allograft Dysfunction (ALAD): Definition, Etiology,…](https://doi.org/10.1016/j.healun.2026.02.1677) (2026)
- <sub>`pulmon-160`, checked by an AI acting as a specialist</sub>

**List a patient with failing transplanted lungs for a second transplant?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Refer for second transplant / Rehabilitate then reassess / Palliative care without retransplant
- *It depends on:* rejection pattern, years since first transplant, frailty and walking distance, ventilator or bypass support, kidney function, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ISHLT: lung transplant candidate selection
- <sub>`pulmon-161`, checked by an AI acting as a specialist</sub>

**Refer a lung recipient with reflux for antireflux surgery, or treat with drugs?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Acid drugs and raised bed head / Antireflux surgery / Treat slow stomach first / Watch lung function
- *It depends on:* reflux on pH or impedance test, lung function trend, aspiration or cough, slow stomach or weak esophagus, months since transplant, surgical fitness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ISHLT/ATS/ERS: bronchiolitis obliterans syndrome after lung transplant
- <sub>`pulmon-162`, checked by an AI acting as a specialist</sub>

**Treat minimal rejection found on a routine lung transplant biopsy without symptoms?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Steroid course / Raise maintenance drugs and repeat biopsy / Watch with repeat lung function
- *It depends on:* rejection grade, lung function trend, months since transplant, earlier rejection, active infection, immune drug levels
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ISHLT: lung transplant rejection
- <sub>`pulmon-163`, checked by an AI acting as a specialist</sub>

**Treat suspected antibody rejection of a transplanted lung before proof is complete?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Plasma exchange with immune globulin / Add rituximab or another antibody drug / Raise maintenance drugs and repeat antibodies
- *It depends on:* donor-specific antibodies and strength, fall in lung function, oxygen need, biopsy findings, infection excluded, months since transplant
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ISHLT: lung antibody-mediated rejection
- *Documents:* [International Society for Heart and Lung Transplantation Scientific Statement on pulmonary…](https://doi.org/10.1016/j.healun.2026.04.019) (2026)
- <sub>`pulmon-164`, checked by an AI acting as a specialist</sub>

**Which step when lung function keeps falling from chronic rejection?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Azithromycin trial / Optimize tacrolimus-based drugs / Light-based cell treatment (photopheresis) / Retransplant or palliative care referral
- *It depends on:* obstructive or restrictive pattern, speed of decline, azithromycin already used, QT interval and hearing, untreated infection or reflux, retransplant fitness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ISHLT: chronic lung allograft dysfunction
- *Documents:* [European society for organ transplantation clinical practice guideline on prevention and…](https://doi.org/10.3389/ti.2026.16959) (2026)
- <sub>`pulmon-165`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Mask ventilation on the ward</b> (4)</summary>

**Agree before starting mask ventilation what happens if it fails?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Mask then breathing tube if needed / Mask as the limit of treatment / Comfort care without a mask
- *It depends on:* patient's wishes, past time on a ventilator, daily function, other illness, time to talk before tiring, chosen decision maker
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ATS: palliative care in serious respiratory illness; SCCM: goals of care
- <sub>`pulmon-293`, draft</sub>

**Which change when the ventilation mask reddens or breaks the skin on the nose?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Loosen and refit the same mask / Rotate to another mask type / Add a skin barrier dressing / Plan short supervised breaks
- *It depends on:* depth of skin damage, hours on the mask, leak, mask size and type, need for breathing support, skin dressings tried
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* NPIAP: device-related pressure injury
- <sub>`pulmon-292`, draft</sub>

**When to repeat the blood gas after starting mask ventilation for high carbon dioxide?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Within one to two hours / Earlier if no better at the bedside / Use a vein sample or skin monitor for trends
- *It depends on:* first pH, drowsiness, breathing rate, mask leak, setting changes, ICU transfer threshold
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* Local policy
- <sub>`pulmon-290`, draft</sub>

**Take the ventilation mask off tonight as a COPD flare-up settles?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop completely tonight / Use overnight only and stop by day / Continue day and night until the next gas
- *It depends on:* pH and carbon dioxide trend, breathing rate, hours off the mask today, sleep drowsiness, secretions, past home ventilation
- *AI:* ● recommends. Today: early research
- *Guidance to check:* GOLD: COPD report; Local policy
- <sub>`pulmon-291`, draft</sub>

</details>

<details>
<summary><b>Narcolepsy</b> (8)</summary>

**Order an overnight sleep study with daytime nap testing for suspected narcolepsy?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Overnight study with nap test after a sleep diary / Treat sleep loss or apnea first / Taper interfering drugs, then test / Spinal fluid orexin level when drugs cannot be stopped
- *It depends on:* cataplexy, sleep hours and shift work, untreated sleep apnea, antidepressant use and safety of stopping it, age at onset, sedating drugs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AASM: multiple sleep latency testing
- <sub>`pulmon-031`, checked by an AI acting as a specialist</sub>

**Which test next when narcolepsy seems likely but the daytime nap test is negative?**

- *When:* Diagnose · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Repeat nap test off interfering drugs / Spinal fluid orexin level / Long sleep recording / Watch and retest later
- *It depends on:* sudden weakness with emotion, antidepressant or stimulant use at testing, sleep in the weeks before, months since onset, narcolepsy gene marker, lumbar puncture risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AASM: multiple sleep latency testing
- <sub>`pulmon-166`, checked by an AI acting as a specialist</sub>

**Which drug for narcolepsy with cataplexy: an orexin agonist, an oxybate or a wake-promoting drug?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Orexin agonist / Oxybate / Pitolisant / Solriamfetol or modafinil with a separate cataplexy drug
- *It depends on:* confirmed type 1 narcolepsy, cataplexy frequency, sleepiness severity, blood pressure and heart disease, pregnancy potential, strong CYP3A blocker use, substance use and other sedatives, insomnia
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AASM: central disorders of hypersomnolence; FDA: oveporexton label
- *Documents:* [Treatment of central disorders of hypersomnolence: an American Academy of Sleep Medicine…](https://doi.org/10.5664/jcsm.9328) (2021); [FDA approves Orzeyful for narcolepsy type 1 in adults](https://aasm.org/fda-approves-orzeyful-for-narcolepsy-type-1-in-adults/) (2026)
- <sub>`pulmon-059`, checked by an AI acting as a specialist</sub>

**Which first drug for a school-age child with narcolepsy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Oxybate at night / Pitolisant / Modafinil / Methylphenidate-type stimulant
- *It depends on:* age and weight, sudden weakness with emotion, obesity or sleep apnea, mood or behavior trouble, heart and blood pressure history, parent able to give night doses
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AASM: central disorders of hypersomnolence; FDA: pitolisant and oxybate labels
- *Documents:* [Treatment of central disorders of hypersomnolence: an American Academy of Sleep Medicine…](https://doi.org/10.5664/jcsm.9328) (2021)
- <sub>`pulmon-167`, checked by an AI acting as a specialist</sub>

**Which first drug for idiopathic hypersomnia?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Modafinil / Low-sodium oxybate / Pitolisant / Methylphenidate
- *It depends on:* long sleep and hard waking, blood pressure and heart disease, depression, hormonal birth control or pregnancy plans, sedatives or alcohol, sleep apnea
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AASM: central disorders of hypersomnolence; FDA: low-sodium oxybate label
- *Documents:* [Treatment of central disorders of hypersomnolence: an American Academy of Sleep Medicine…](https://doi.org/10.5664/jcsm.9328) (2021)
- <sub>`pulmon-168`, checked by an AI acting as a specialist</sub>

**Which form of oxybate: standard twice-nightly, low-sodium or once-nightly?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Low-sodium twice-nightly / Once-nightly / Standard sodium twice-nightly
- *It depends on:* heart failure or high blood pressure, kidney disease, ability to wake for a second dose, age, other sedatives or alcohol, sleep apnea
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: oxybate product labels
- <sub>`pulmon-169`, checked by an AI acting as a specialist</sub>

**Stop, switch or continue narcolepsy drugs when planning pregnancy?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop before conception with planned naps / Continue one drug after shared decision / Switch to a better-studied stimulant
- *It depends on:* current drugs, birth control weakened by the drug, severity of cataplexy, driving and job risk, weeks pregnant, breastfeeding plans
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: modafinil label
- <sub>`pulmon-170`, checked by an AI acting as a specialist</sub>

**Taper older cataplexy and wake drugs when an orexin agonist is started?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Keep old drugs until response, then taper / Taper before starting / Continue both long term
- *It depends on:* cataplexy control, risk of rebound cataplexy, blood pressure, mood disorder needing the antidepressant, new insomnia or bladder urgency, driving
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: oveporexton label
- <sub>`pulmon-171`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Nontuberculous mycobacterial lung disease</b> (7)</summary>

**Start treatment for Mycobacterium avium complex lung disease, or watch with repeat cultures?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Watch with repeat cultures and CT / Start three-drug regimen / Three-drug regimen plus IV amikacin for cavities / Refer for surgical opinion
- *It depends on:* number of positive cultures, cavities on CT, symptoms and weight loss, smear positivity, drug tolerance and interactions, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATS/IDSA: nontuberculous mycobacterial pulmonary disease
- *Documents:* [Treatment of nontuberculous mycobacterial pulmonary disease: an official ATS/ERS/ESCMID/IDSA…](https://doi.org/10.1183/13993003.00535-2020) (2020)
- <sub>`pulmon-060`, checked by an AI acting as a specialist</sub>

**Which first treatment for Mycobacterium abscessus lung disease?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* IV combination with a macrolide, then oral and inhaled drugs / IV combination without counting on a macrolide / Watch with repeat cultures / Milder oral and inhaled plan
- *It depends on:* subspecies, inducible and lasting macrolide resistance, other drug tests, cavities and symptoms, kidney function and hearing, support for months of IV drugs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATS/IDSA: nontuberculous mycobacterial pulmonary disease
- *Documents:* [Treatment of nontuberculous mycobacterial pulmonary disease: an official ATS/ERS/ESCMID/IDSA…](https://doi.org/10.1183/13993003.00535-2020) (2020)
- <sub>`pulmon-172`, checked by an AI acting as a specialist</sub>

**Which plan when Mycobacterium avium complex becomes macrolide resistant?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* IV amikacin added to other drugs / IV amikacin plus surgery for local disease / Inhaled amikacin with other drugs / Symptom care without cure as the aim
- *It depends on:* resistance test confirmed, past single-drug macrolide use, cavities in one area, fitness for surgery, hearing and kidney function, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATS/IDSA: nontuberculous mycobacterial pulmonary disease
- *Documents:* [Treatment of nontuberculous mycobacterial pulmonary disease: an official ATS/ERS/ESCMID/IDSA…](https://doi.org/10.1183/13993003.00535-2020) (2020)
- <sub>`pulmon-173`, checked by an AI acting as a specialist</sub>

**Add inhaled liposomal amikacin when Mycobacterium avium complex persists after six months of treatment?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Add inhaled liposomal amikacin / Add IV amikacin / Fix doses and adherence, then reculture / Refer for surgical opinion
- *It depends on:* months of true three-drug treatment, macrolide and amikacin resistance, missed doses, cavities on CT, hearing and kidney function, wheeze or hoarseness
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATS/IDSA: nontuberculous mycobacterial pulmonary disease; FDA: amikacin liposome inhalation label
- *Documents:* [Treatment of nontuberculous mycobacterial pulmonary disease: an official ATS/ERS/ESCMID/IDSA…](https://doi.org/10.1183/13993003.00535-2020) (2020)
- <sub>`pulmon-174`, checked by an AI acting as a specialist</sub>

**Stop ethambutol or amikacin for new eye or hearing symptoms during mycobacterial treatment?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop the suspect drug now and test / Lower dose or space doses after specialist testing / Swap for another drug once harm is confirmed
- *It depends on:* which symptom and how long, baseline eye and hearing tests, drug and total dose, kidney function, disease severity, other drugs available
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATS/IDSA: nontuberculous mycobacterial pulmonary disease; FDA: ethambutol label
- *Documents:* [Treatment of nontuberculous mycobacterial pulmonary disease: an official ATS/ERS/ESCMID/IDSA…](https://doi.org/10.1183/13993003.00535-2020) (2020)
- <sub>`pulmon-175`, checked by an AI acting as a specialist</sub>

**Stop mycobacterial treatment a year after sputum clears, or go on longer?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop and keep checking sputum / Continue for some months more / Continue long term to hold disease back
- *It depends on:* date cultures turned negative, cultures since, cavities remaining, species and resistance, side effects, immune suppression
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATS/IDSA: nontuberculous mycobacterial pulmonary disease
- *Documents:* [Treatment of nontuberculous mycobacterial pulmonary disease: an official ATS/ERS/ESCMID/IDSA…](https://doi.org/10.1183/13993003.00535-2020) (2020)
- <sub>`pulmon-176`, checked by an AI acting as a specialist</sub>

**Treat again when mycobacteria return after treatment ends?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Watch with repeat cultures and CT / Compare strains and repeat resistance tests first / Restart combination treatment / Refer for surgical opinion
- *It depends on:* months since stopping, number of positive cultures, same strain or new one, CT change, symptoms, tolerance of past drugs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATS/IDSA: nontuberculous mycobacterial pulmonary disease
- *Documents:* [Treatment of nontuberculous mycobacterial pulmonary disease: an official ATS/ERS/ESCMID/IDSA…](https://doi.org/10.1183/13993003.00535-2020) (2020)
- <sub>`pulmon-177`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Obesity hypoventilation</b> (5)</summary>

**Start mask ventilation on the ward or in intensive care for obesity with acute high carbon dioxide?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Step-down unit mask ventilation / Intensive care mask ventilation / Intubate
- *It depends on:* blood pH and carbon dioxide, alertness and airway protection, oxygen need, heart failure or infection, response in the first hour, ward staffing
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`pulmon-178`, checked by an AI acting as a specialist</sub>

**Order a blood gas or a serum bicarbonate first when hypoventilation is suspected in obesity?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Serum bicarbonate first / Arterial blood gas now / Sleep study with carbon dioxide monitoring
- *It depends on:* body mass index, strength of suspicion, awake oxygen level, sleepiness or ankle swelling, COPD or opioid use, diuretic use
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ATS: obesity hypoventilation syndrome
- *Documents:* [Evaluation and Management of Obesity Hypoventilation Syndrome. An Official American Thoracic…](https://doi.org/10.1164/rccm.201905-1071st) (2019)
- <sub>`pulmon-179`, checked by an AI acting as a specialist</sub>

**Refer a patient with obesity hypoventilation for weight-loss surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Surgery referral / Weight-loss drug first / Night ventilation with a lifestyle program
- *It depends on:* body mass index, high lung pressure or right heart failure, control on night ventilation, anesthesia risk, response to weight drugs, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATS: obesity hypoventilation syndrome
- *Documents:* [Evaluation and Management of Obesity Hypoventilation Syndrome. An Official American Thoracic…](https://doi.org/10.1164/rccm.201905-1071st) (2019)
- <sub>`pulmon-180`, checked by an AI acting as a specialist</sub>

**Send a patient with obesity and high carbon dioxide home on CPAP or noninvasive ventilation?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* CPAP / Noninvasive ventilation / Noninvasive ventilation now with early sleep study to choose long-term device
- *It depends on:* daytime carbon dioxide level, apnea severity, recent acute respiratory failure, sleep study access, response to CPAP, home support
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATS: obesity hypoventilation syndrome
- *Documents:* [Evaluation and Management of Obesity Hypoventilation Syndrome. An Official American Thoracic…](https://doi.org/10.1164/rccm.201905-1071st) (2019)
- <sub>`pulmon-032`, checked by an AI acting as a specialist</sub>

**Switch from noninvasive ventilation to CPAP after months of stable obesity hypoventilation?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stay on noninvasive ventilation / Supervised CPAP trial with repeat blood gas / Retest off treatment after large weight loss
- *It depends on:* daytime carbon dioxide, number of obstructive events, nightly hours of use, weight change, CPAP trial night result, recent admission
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATS: obesity hypoventilation syndrome
- *Documents:* [Evaluation and Management of Obesity Hypoventilation Syndrome. An Official American Thoracic…](https://doi.org/10.1164/rccm.201905-1071st) (2019)
- <sub>`pulmon-181`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Obstructive sleep apnea</b> (19)</summary>

**Order a sleep study in a young child with Down syndrome whose parents report no snoring?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Routine sleep study by preschool age / Sleep study now / Overnight oxygen trace while waiting / Ask again at each visit
- *It depends on:* age, heart defect or high lung pressure, low muscle tone, restless sleep or odd sleep position, behavior change, sleep lab access
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: health supervision in Down syndrome
- *Documents:* [Health Supervision for Children and Adolescents With Down Syndrome](https://doi.org/10.1542/peds.2022-057010) (2022)
- <sub>`pulmon-182`, checked by an AI acting as a specialist</sub>

**Fast-track a sleep test for a sleepy patient with a near-miss crash or safety-critical job?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Test within days and no driving until treated / Start self-adjusting CPAP while waiting / Routine referral / Fix sleep loss or sedatives first
- *It depends on:* recent crash or dozing at the wheel, type of job, witnessed breathing pauses, sleep length and shifts, sedatives or alcohol, test waiting time
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATS: sleep apnea and driving risk
- <sub>`pulmon-265`, draft</sub>

**Test a frail older adult who snores but is not bothered by it?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* No test, review if symptoms appear / Home sleep test / Lab sleep study
- *It depends on:* falls or memory trouble, night-time urination, atrial fibrillation or resistant high blood pressure, life expectancy, likely use of a mask, patient and family goals
- *AI:* ● recommends. Today: early research
- *Guidance to check:* USPSTF: obstructive sleep apnea screening
- <sub>`pulmon-183`, checked by an AI acting as a specialist</sub>

**Test for sleep apnea in a pregnant woman who snores and has high blood pressure?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Home sleep test now / Lab sleep study / Self-adjusting CPAP while waiting for a test / Side sleeping and test after birth
- *It depends on:* weeks of pregnancy, body mass index, preeclampsia or gestational diabetes, witnessed pauses or sleepiness, low oxygen, sleep test waiting time
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Society of Anesthesia and Sleep Medicine/Society for Obstetric Anesthesia and Perinatology: obstructive sleep apnea in pregnancy
- *Documents:* [Society of Anesthesia and Sleep Medicine and the Society for Obstetric Anesthesia and…](https://doi.org/10.1097/aog.0000000000005261) (2023)
- <sub>`pulmon-184`, checked by an AI acting as a specialist</sub>

**Test or start treatment for suspected sleep apnea during a hospital stay?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Bring in and continue home CPAP / Screen and start pressure treatment in hospital / Arrange testing after discharge / No action this stay
- *It depends on:* sleepiness with witnessed pauses, heart failure or irregular rhythm, opioids or sedatives given, overnight oxygen trace, medical stability, access to follow-up
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AASM: sleep apnea in hospitalized adults
- *Documents:* [Evaluation and management of obstructive sleep apnea in adults hospitalized for medical care:…](https://doi.org/10.5664/jcsm.11864) (2025)
- <sub>`pulmon-185`, checked by an AI acting as a specialist</sub>

**Use a home sleep test or an overnight lab study for suspected sleep apnea?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Home sleep test / Lab sleep study / No test yet
- *It depends on:* pretest probability, heart failure or stroke, opioid use, neuromuscular disease, suspected central apnea, severe insomnia
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AASM: diagnostic testing for obstructive sleep apnea
- *Documents:* [Clinical Practice Guideline for Diagnostic Testing for Adult Obstructive Sleep Apnea: An…](https://doi.org/10.5664/jcsm.6506) (2017); [Clinical Practice Guideline for the Management of Chronic Insomnia Disorder and Obstructive…](https://www.healthquality.va.gov/HEALTHQUALITY/guidelines/CD/insomnia/I-OSA-CPG_2025-Guideline_final_20250915.pdf) (2025)
- <sub>`pulmon-033`, checked by an AI acting as a specialist</sub>

**Accept automated sleep study scoring, or rescore by hand and repeat the study?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Accept after clinician review / Rescore by hand / Repeat in the lab
- *It depends on:* recorded sleep hours, signal quality, event index near a cutoff, central events, symptoms, scoring rule used
- *AI:* ● recommends. Today: authorized product, such as EnsoData EnsoSleep
- *Guidance to check:* AASM: scoring of sleep and associated events
- *Documents:* [Clinical Use of a Home Sleep Apnea Test: An American Academy of Sleep Medicine Position…](https://doi.org/10.5664/jcsm.6774) (2017)
- <sub>`pulmon-034`, checked by an AI acting as a specialist</sub>

**Is heart or stroke risk high enough to treat moderate or severe sleep apnea without sleepiness?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* CPAP trial / Oral appliance / Weight-loss treatment with a repeat test / No treatment with yearly review
- *It depends on:* apnea severity and depth of oxygen dips, body mass index, resistant high blood pressure, past stroke or heart disease, atrial fibrillation, driving job, willingness to use a mask
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AASM: positive airway pressure for sleep apnea; VA/DoD: chronic insomnia and obstructive sleep apnea
- *Documents:* [Treatment of Adult Obstructive Sleep Apnea with Positive Airway Pressure: An American Academy…](https://doi.org/10.5664/jcsm.7640) (2019); [Clinical Practice Guideline for the Management of Chronic Insomnia Disorder and Obstructive…](https://www.healthquality.va.gov/HEALTHQUALITY/guidelines/CD/insomnia/I-OSA-CPG_2025-Guideline_final_20250915.pdf) (2025)
- <sub>`pulmon-260`, draft</sub>

**Offer an oral device, weight-loss drug or nerve stimulator when CPAP is not tolerated?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Mask and pressure troubleshooting / Oral appliance or positional device / Weight-loss drug / Surgical or nerve stimulator referral
- *It depends on:* apnea severity, body mass index, months and causes of CPAP trouble, events mainly on the back, teeth and jaw health, collapse pattern
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* VA/DoD: chronic insomnia and obstructive sleep apnea; FDA: tirzepatide label
- *Documents:* [Clinical Practice Guideline for the Management of Chronic Insomnia Disorder and Obstructive…](https://www.healthquality.va.gov/HEALTHQUALITY/guidelines/CD/insomnia/I-OSA-CPG_2025-Guideline_final_20250915.pdf) (2025)
- <sub>`pulmon-035`, checked by an AI acting as a specialist</sub>

**Refer a snoring child with large tonsils for surgery or watch first?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Adenotonsillectomy referral / Watchful waiting / Nasal steroid trial / Sleep study first
- *It depends on:* sleep study severity, age, obesity, Down syndrome or facial difference, daytime behavior, nasal allergy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: childhood obstructive sleep apnea; AAO-HNS: tonsillectomy in children
- *Documents:* [Diagnosis and management of childhood obstructive sleep apnea syndrome](https://doi.org/10.1542/peds.2012-1671) (2012)
- <sub>`pulmon-036`, checked by an AI acting as a specialist</sub>

**Start tirzepatide for sleep apnea with obesity, alone or along with CPAP?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Tirzepatide plus CPAP / Tirzepatide when CPAP is refused / CPAP with a weight program / Weight-loss surgery referral
- *It depends on:* body mass index, apnea severity, current CPAP use, medullary thyroid cancer or pancreatitis history, pregnancy plans, drug coverage
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: tirzepatide label; VA/DoD: chronic insomnia and obstructive sleep apnea
- <sub>`pulmon-186`, checked by an AI acting as a specialist</sub>

**Treat mild sleep apnea in an adult with few symptoms, or watch?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Watch with weight and alcohol advice / CPAP trial / Oral appliance / Positional device if events occur on the back
- *It depends on:* daytime sleepiness, high blood pressure, heart or stroke disease, event count and oxygen dips, driving or safety-critical job, patient preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* VA/DoD: chronic insomnia and obstructive sleep apnea; AASM: positive airway pressure for sleep apnea
- *Documents:* [Treatment of Adult Obstructive Sleep Apnea with Positive Airway Pressure: An American Academy…](https://doi.org/10.5664/jcsm.7640) (2019); [Clinical Practice Guideline for the Management of Chronic Insomnia Disorder and Obstructive…](https://www.healthquality.va.gov/HEALTHQUALITY/guidelines/CD/insomnia/I-OSA-CPG_2025-Guideline_final_20250915.pdf) (2025)
- <sub>`pulmon-187`, checked by an AI acting as a specialist</sub>

**Which next treatment for a child whose sleep apnea persists after tonsil removal?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* CPAP / Surgery aimed at the blocked site / Nasal steroid trial / Palate expansion or weight program
- *It depends on:* repeat sleep study severity, obesity, Down syndrome or facial difference, blockage site on sleep endoscopy, nasal allergy, narrow palate or bite
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATS: persistent childhood obstructive sleep apnea; AAO-HNS: persistent childhood sleep apnea
- *Documents:* [Management of Persistent, Post-adenotonsillectomy Obstructive Sleep Apnea in Children: An…](https://doi.org/10.1164/rccm.202310-1857st) (2024); [Expert Consensus Statement: Management of Pediatric Persistent Obstructive Sleep Apnea After…](https://doi.org/10.1002/ohn.159) (2023); [Management of Persistent, Post-adenotonsillectomy Obstructive Sleep Apnea in Children](https://scholarlyexchange.childrensmercy.org/papers/5838) (2024)
- *Also faced in:* [Ear, nose and throat](ear-nose-and-throat.md)
- <sub>`pulmon-188`, checked by an AI acting as a specialist</sub>

**Start CPAP with a self-adjusting machine at home, or set the pressure in a sleep lab?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Self-adjusting machine at home / Pressure-setting night in the lab / Fixed pressure after a short self-adjusting trial
- *It depends on:* heart failure, COPD or low awake oxygen, long-term opioid use, central events on the test, claustrophobia or trouble handling the machine, lab waiting time
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AASM: positive airway pressure for sleep apnea; VA/DoD: chronic insomnia and obstructive sleep apnea
- *Documents:* [Treatment of Adult Obstructive Sleep Apnea with Positive Airway Pressure: An American Academy…](https://doi.org/10.5664/jcsm.7640) (2019); [Clinical Practice Guideline for the Management of Chronic Insomnia Disorder and Obstructive…](https://www.healthquality.va.gov/HEALTHQUALITY/guidelines/CD/insomnia/I-OSA-CPG_2025-Guideline_final_20250915.pdf) (2025)
- <sub>`pulmon-189`, checked by an AI acting as a specialist</sub>

**Add a wake-promoting drug when sleepiness persists despite good CPAP use?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Correct settings, sleep loss or sedating drugs first / Modafinil or armodafinil / Solriamfetol / Sleep study with nap test for another cause
- *It depends on:* nightly hours and remaining events on the download, sleep length and shift work, depression and sedating drugs, blood pressure and heart disease, hormonal birth control or pregnancy, narcolepsy features
- *AI:* ● recommends. Today: early research
- *Guidance to check:* VA/DoD: chronic insomnia and obstructive sleep apnea; FDA: solriamfetol label
- *Documents:* [Clinical Practice Guideline for the Management of Chronic Insomnia Disorder and Obstructive…](https://www.healthquality.va.gov/HEALTHQUALITY/guidelines/CD/insomnia/I-OSA-CPG_2025-Guideline_final_20250915.pdf) (2025)
- <sub>`pulmon-190`, checked by an AI acting as a specialist</sub>

**Stop CPAP after large weight loss?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Keep CPAP and retest off it / Keep CPAP at a lower pressure / Stop now with symptom review
- *It depends on:* weight lost and whether stable, first apnea severity, repeat test off CPAP, sleepiness, heart or stroke disease, plan to stay on a weight drug
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AASM: follow-up sleep testing in sleep apnea
- <sub>`pulmon-191`, checked by an AI acting as a specialist</sub>

**Which next step when sleep apnea persists after a tongue nerve stimulator is implanted?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Adjust settings during a sleep study / Add positional, oral appliance or weight treatment / Endoscopy with the device running / Return to CPAP
- *It depends on:* nightly hours of use, comfort at current strength, body position, weight gain, repeat study result, lead or device fault
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO-HNS: hypoglossal nerve stimulation
- <sub>`pulmon-192`, checked by an AI acting as a specialist</sub>

**Which step first when a patient barely uses CPAP in the first weeks?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Coaching with remote monitoring / Change mask, humidity or pressure / Treat nasal blockage or claustrophobia / Behavioral insomnia therapy or a brief sleep aid
- *It depends on:* nightly hours on the download, mask leak and fit, blocked nose, claustrophobia, insomnia, dry mouth or trouble breathing out
- *AI:* ● recommends. Today: early research
- *Guidance to check:* VA/DoD: chronic insomnia and obstructive sleep apnea; AASM: positive airway pressure for sleep apnea
- *Documents:* [Treatment of Adult Obstructive Sleep Apnea with Positive Airway Pressure: An American Academy…](https://doi.org/10.5664/jcsm.7640) (2019); [Clinical Practice Guideline for the Management of Chronic Insomnia Disorder and Obstructive…](https://www.healthquality.va.gov/HEALTHQUALITY/guidelines/CD/insomnia/I-OSA-CPG_2025-Guideline_final_20250915.pdf) (2025)
- <sub>`pulmon-193`, checked by an AI acting as a specialist</sub>

**Advise a sleepy patient to stop driving, or report to the licensing authority?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Advise no driving until treated / Clear with adherence proof / Report to authority
- *It depends on:* sleepiness level, recent crash or near miss, commercial license, treatment adherence, state or provincial law, insight
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ATS: sleep apnea and driving risk; FMCSA: medical examiner guidance
- <sub>`pulmon-037`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Pleural effusion</b> (15)</summary>

**Tap a new pleural effusion, or treat the likely cause first?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Diuretic trial and recheck / Ultrasound-guided tap / Contrast CT chest first / Watch a very small effusion
- *It depends on:* one or both sides, heart failure signs, fever, effusion depth on ultrasound, cancer history, anticoagulant use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: pleural effusion
- <sub>`pulmon-038`, checked by an AI acting as a specialist</sub>

**Who should tap this effusion: ward team, chest specialist or radiology?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Ward team with ultrasound / Chest procedure team / Radiology with image guidance
- *It depends on:* fluid depth on ultrasound, trapped pockets, bleeding risk, operator experience, breathlessness, time of day
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* Society of Hospital Medicine: ultrasound-guided thoracentesis
- <sub>`pulmon-286`, draft</sub>

**Act on a fluid test that just meets inflammatory limits in a patient on diuretics?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Treat as heart failure and recheck / CT and look for infection, clot or cancer / Repeat tap with wider tests
- *It depends on:* blood and fluid albumin difference, natriuretic peptide, days on diuretic, one or both sides, fever or weight loss, fluid cell count
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* Local policy
- <sub>`pulmon-194`, checked by an AI acting as a specialist</sub>

**Repeat the tap or go to pleural biopsy when fluid tests show no cause and cancer is suspected?**

- *When:* Diagnose · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat tap once / Biopsy through a chest scope / Image-guided needle biopsy / Watch with repeat imaging if risk is low
- *It depends on:* cancer or asbestos history, pleural thickening on CT, volume and tests already sent, lymphocyte-rich fluid, surgical fitness, blood thinner
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CHEST: diagnosis of lung cancer
- <sub>`pulmon-195`, checked by an AI acting as a specialist</sub>

**Start tuberculosis drugs for a lymphocyte-rich effusion before cultures return?**

- *When:* Diagnose · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start treatment after samples are sent / Pleural biopsy first / Wait for cultures with close review
- *It depends on:* birthplace or exposure, fluid adenosine deaminase, HIV or immune suppression, age and cancer risk, rheumatoid disease, sputum results
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ATS/CDC/IDSA: tuberculosis diagnosis
- *Documents:* [Official American Thoracic Society/Infectious Diseases Society of America/Centers for Disease…](https://doi.org/10.1093/cid/ciw694) (2017)
- <sub>`pulmon-196`, checked by an AI acting as a specialist</sub>

**Is death risk from pleural infection high enough for step-down care and an early surgical opinion?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Ward care with a tube and daily review / Step-down bed plus same-day surgical opinion / Transfer to a chest surgery center / Goals talk if too frail for surgery
- *It depends on:* age, blood urea, albumin, pus in the fluid, caught in hospital or outside, sepsis signs
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AATS: empyema
- *Documents:* [A clinical score (RAPID) to identify those at risk for poor outcome at presentation in…](https://doi.org/10.1378/chest.13-1558) (2014)
- <sub>`pulmon-255`, draft</sub>

**Choose an indwelling catheter or pleurodesis for a recurrent malignant effusion?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Repeat drainage / Indwelling catheter / Talc pleurodesis / Both
- *It depends on:* relief after drainage, lung re-expansion, expected survival, home support, prior procedures, patient preference
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ATS/STS/STR: malignant pleural effusion
- *Documents:* [Management of Malignant Pleural Effusions. An Official ATS/STS/STR Clinical Practice Guideline](https://doi.org/10.1164/rccm.201807-1415st) (2018)
- <sub>`pulmon-040`, checked by an AI acting as a specialist</sub>

**Drain a malignant effusion that causes no symptoms?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Leave and watch / Single tap for diagnosis / Drain before symptoms if growing fast
- *It depends on:* breathlessness on questioning, effusion size and growth, need for fluid to diagnose or stage, cancer likely to respond to drugs, infection signs, bleeding risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATS/STS/STR: malignant pleural effusion
- *Documents:* [Management of Malignant Pleural Effusions. An Official ATS/STS/STR Clinical Practice Guideline](https://doi.org/10.1164/rccm.201807-1415st) (2018)
- <sub>`pulmon-197`, checked by an AI acting as a specialist</sub>

**Insert a chest tube for an effusion next to pneumonia?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Antibiotics alone with repeat imaging / Small-bore chest tube / Tube plus enzyme therapy / Surgical referral
- *It depends on:* pleural fluid pH, glucose, pus or positive Gram stain, loculation, effusion size, sepsis
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AATS: empyema
- *Documents:* [The American Association for Thoracic Surgery consensus guidelines for the management of…](https://doi.org/10.1016/j.jtcvs.2017.01.030) (2017)
- <sub>`pulmon-039`, checked by an AI acting as a specialist</sub>

**Which step for milky chest fluid when diet and drainage do not stop the leak?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Octreotide or somatostatin trial / Lymph vessel imaging and catheter block / Surgical duct tie or pleurodesis / Treat lymphoma or other cause first / Long-term chest drain when cancer is the cause
- *It depends on:* daily output, weeks of drainage, lymphoma or other cancer, recent chest surgery, weight and albumin loss, oxygen need and fitness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: chylothorax management
- *Documents:* [ACR Appropriateness Criteria® Management of Chylothorax](https://doi.org/10.1016/j.jacr.2026.01.029) (2026)
- *Also faced in:* [Radiology](radiology.md)
- <sub>`pulmon-198`, checked by an AI acting as a specialist</sub>

**Which treatment when the lung stays trapped after a malignant effusion is drained?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Indwelling catheter / Occasional tap for relief / Open a blocked airway first / Surgical peel in selected fit patients
- *It depends on:* relief after drainage, chest pain or falling pressure while draining, blocked airway on CT, expected survival, home support, fitness for surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATS/STS/STR: malignant pleural effusion
- *Documents:* [Management of Malignant Pleural Effusions. An Official ATS/STS/STR Clinical Practice Guideline](https://doi.org/10.1164/rccm.201807-1415st) (2018)
- <sub>`pulmon-199`, checked by an AI acting as a specialist</sub>

**Tap an effusion now, or first stop the blood thinner or correct clotting tests?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Ultrasound-guided tap without stopping / Hold drug then tap / Correct very low platelets or high INR first / Defer and treat the cause
- *It depends on:* urgency and breathing effort, which drug and last dose, kidney function, platelets and INR, clot or stent risk if stopped, ultrasound view and operator skill
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SIR: bleeding risk in image-guided procedures
- *Documents:* [Society of Interventional Radiology Consensus Guidelines for the Periprocedural Management of…](https://doi.org/10.1016/j.jvir.2019.04.017) (2019)
- <sub>`pulmon-200`, checked by an AI acting as a specialist</sub>

**Remove an infected indwelling pleural catheter or treat with it in place?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Antibiotics with catheter kept / Antibiotics plus drainage and enzyme therapy / Remove after failed treatment / Replace with a chest tube
- *It depends on:* skin, tunnel or deep infection, fever and sepsis, fluid culture, how well it drains, immune suppression, chemotherapy due
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATS/STS/STR: malignant pleural effusion
- *Documents:* [Management of Malignant Pleural Effusions. An Official ATS/STS/STR Clinical Practice Guideline](https://doi.org/10.1164/rccm.201807-1415st) (2018)
- <sub>`pulmon-201`, checked by an AI acting as a specialist</sub>

**Stop draining a large effusion when the patient coughs or the chest feels tight?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop now and image / Pause then continue slowly / Continue to dryness / Switch to a small tube with staged drainage
- *It depends on:* volume removed, type of discomfort, blood pressure and oxygen level, how long the lung was collapsed, lung sliding on ultrasound, trapped lung suspected
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`pulmon-202`, checked by an AI acting as a specialist</sub>

**How often should a long-term chest catheter be drained at home?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Drain daily / Drain every other day / Drain only for symptoms
- *It depends on:* volume each time, breathlessness, chest pain while draining, goal of sealing the lung, trapped lung, home nurse visits
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATS/STS/STR: malignant pleural effusion
- <sub>`pulmon-287`, draft</sub>

</details>

<details>
<summary><b>Pneumonia</b> (12)</summary>

**Admit a child with suspected pneumonia, or treat at home?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home without antibiotic / Home with oral antibiotic / Admit / Admit to pediatric ICU
- *It depends on:* age in months, oxygen saturation, work of breathing, hydration, caregiver reliability, vaccination status
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* PIDS/IDSA: pediatric community-acquired pneumonia
- <sub>`pulmon-041`, checked by an AI acting as a specialist</sub>

**Isolate a patient with an upper-lobe infiltrate for possible tuberculosis?**

- *When:* Triage · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Airborne isolation and sputum tests / Sputum tests without isolation / Treat as routine pneumonia
- *It depends on:* cough duration, weight loss or night sweats, birthplace or exposure, immune status, cavitation, prior tuberculosis
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* CDC: tuberculosis infection control; ATS/CDC/IDSA: tuberculosis diagnosis
- <sub>`pulmon-042`, checked by an AI acting as a specialist</sub>

**Do bronchoscopy early for new lung shadows in a person with weak immunity?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Blood, urine and sputum tests with treatment first / Bronchoscopy within a day or two / Bronchoscopy if no better in a few days / Surgical biopsy
- *It depends on:* type of immune defect, oxygen need, platelet count, CT pattern, blood and sputum test results, preventive drugs taken
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CHEST: pneumonia in immune-suppressed adults
- <sub>`pulmon-203`, checked by an AI acting as a specialist</sub>

**Test for blastomycosis, histoplasmosis or valley fever when pneumonia does not clear?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Urine antigen and blood antibody tests / Add sputum or bronchoscopy culture and stain / Second antibiotic course before testing
- *It depends on:* places lived or visited, soil, cave or river exposure, weeks of symptoms, skin or bone lesions, antibiotic courses failed, immune suppression
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATS: laboratory diagnosis of fungal infection; IDSA: blastomycosis
- <sub>`pulmon-204`, checked by an AI acting as a specialist</sub>

**Add anaerobic cover when aspiration is the likely cause of pneumonia?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Standard pneumonia antibiotics / Add anaerobic cover for abscess or empyema / No antibiotic and recheck within two days
- *It depends on:* witnessed event and hours since, fever and new shadow, abscess or fluid on imaging, poor teeth, recent hospital stay, C. difficile risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATS/IDSA: community-acquired pneumonia
- *Documents:* [Diagnosis and Management of Community-acquired Pneumonia: An Official American Thoracic…](https://doi.org/10.1164/rccm.202507-1692st) (2026)
- <sub>`pulmon-205`, checked by an AI acting as a specialist</sub>

**Cover MRSA or Pseudomonas in a patient admitted with community-acquired pneumonia?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Standard regimen / Broaden after taking cultures / Broaden then narrow on negative tests
- *It depends on:* prior respiratory cultures, recent hospital stay with IV antibiotics, severity, nasal MRSA screen, local resistance, structural lung disease
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ATS/IDSA: community-acquired pneumonia
- *Documents:* [Diagnosis and Management of Community-acquired Pneumonia: An Official American Thoracic…](https://doi.org/10.1164/rccm.202507-1692st) (2026)
- <sub>`pulmon-043`, checked by an AI acting as a specialist</sub>

**Drain a lung abscess, or keep treating with antibiotics?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Longer antibiotics with repeat imaging / Needle or tube drainage / Drainage through a bronchoscope / Surgical removal
- *It depends on:* fever after a week or more of treatment, size and site, blocked airway or tumor, organism, bleeding, ability to clear sputum
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`pulmon-206`, checked by an AI acting as a specialist</sub>

**Give antibiotics to an adult with pneumonia whose respiratory virus test is positive?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Antibiotics plus antiviral where indicated / Antiviral or supportive care without antibiotics / Start antibiotics and stop early if cultures negative
- *It depends on:* inpatient or outpatient, severity, chronic lung disease or immune suppression, procalcitonin, X-ray pattern, sputum or blood culture
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATS: community-acquired pneumonia
- *Documents:* [Diagnosis and Management of Community-acquired Pneumonia: An Official American Thoracic…](https://doi.org/10.1164/rccm.202507-1692st) (2026); [2025 guideline updates for community-acquired pneumonia diagnosis and management](https://doi.org/10.1016/j.ajem.2026.05.020) (2026)
- <sub>`pulmon-061`, checked by an AI acting as a specialist</sub>

**Give steroids to a ward patient whose pneumonia is not severe?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No steroid / Steroid only for an asthma or COPD flare-up / Start if it becomes severe
- *It depends on:* oxygen need, severity criteria, wheeze from asthma or COPD, influenza result, diabetes, shock needing drugs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATS: community-acquired pneumonia
- *Documents:* [Diagnosis and Management of Community-acquired Pneumonia: An Official American Thoracic…](https://doi.org/10.1164/rccm.202507-1692st) (2026); [2025 guideline updates for community-acquired pneumonia diagnosis and management](https://doi.org/10.1016/j.ajem.2026.05.020) (2026)
- <sub>`pulmon-207`, checked by an AI acting as a specialist</sub>

**Start steroids for suspected organizing pneumonia after infection, or get tissue first?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Lung biopsy or lavage first / Steroid trial with early review / Watch if mild and improving
- *It depends on:* weeks since infection, CT pattern and movement of shadows, infection tests, oxygen need, cancer or drug cause, diabetes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATS/ERS: idiopathic interstitial pneumonias
- <sub>`pulmon-208`, checked by an AI acting as a specialist</sub>

**Which antibiotic plan for outpatient pneumonia in an adult with chronic illness?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Beta-lactam plus macrolide / Beta-lactam plus doxycycline / Respiratory fluoroquinolone alone / Omadacycline when others are unsuitable
- *It depends on:* heart, lung, liver or kidney disease, antibiotic use in past three months, drug allergy, QT interval, aneurysm or tendon risk, past resistant germs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATS/IDSA: community-acquired pneumonia
- *Documents:* [Diagnosis and Management of Community-acquired Pneumonia: An Official American Thoracic…](https://doi.org/10.1164/rccm.202507-1692st) (2026)
- <sub>`pulmon-209`, checked by an AI acting as a specialist</sub>

**Investigate further when pneumonia has not improved after several days of treatment?**

- *When:* Monitor · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Continue and observe / CT chest and pleural ultrasound / Bronchoscopy / Change antibiotics
- *It depends on:* fever trend, oxygen need, organism and sensitivities, repeat X-ray, immune status, smoking history
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATS/IDSA: community-acquired pneumonia
- *Documents:* [Diagnosis and Management of Community-acquired Pneumonia: An Official American Thoracic…](https://doi.org/10.1164/rccm.202507-1692st) (2026)
- <sub>`pulmon-044`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Pneumothorax</b> (3)</summary>

**Act on a possible pneumothorax flagged on a portable chest X-ray before the formal read?**

- *When:* Triage · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Immediate bedside review / Bedside ultrasound / Repeat X-ray or CT / Decompress if unstable
- *It depends on:* software flag, breathlessness, blood pressure, ventilator use, recent line or procedure, skin fold artifact
- *AI:* ▲ informs. Today: authorized product, such as GE HealthCare Critical Care Suite
- *Guidance to check:* ACR: chest radiography
- *Documents:* [K223491 Critical Care Suite with Pneumothorax Detection AI Algorithm, Critical Care Suite 2.1](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfPMN/pmn.cfm?ID=K223491) (2023)
- <sub>`pulmon-045`, checked by an AI acting as a specialist</sub>

**Seal the lung after a first collapse in lymphangioleiomyomatosis, or wait for a second?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Pleurodesis at first episode / Drain or observe and wait for recurrence / Surgical repair with pleurodesis
- *It depends on:* air leak and size, past collapse on either side, possible future transplant, sirolimus use, lung function, flying or remote living
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATS: lymphangioleiomyomatosis
- *Documents:* [Lymphangioleiomyomatosis Diagnosis and Management: High-Resolution Chest Computed Tomography,…](https://doi.org/10.1164/rccm.201709-1965st) (2017)
- <sub>`pulmon-210`, checked by an AI acting as a specialist</sub>

**Which step when a collapsed lung still leaks air after days of chest tube drainage?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Surgical repair with pleurodesis / Blood patch or talc through the tube / One-way airway valves by bronchoscopy / Home with a one-way valve drain
- *It depends on:* days of leak and its size, underlying lung disease, lung fully open or not, fitness for surgery, lung function, patient preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CHEST: spontaneous pneumothorax; ERS: spontaneous pneumothorax
- *Documents:* [Joint ERS/EACTS/ESTS clinical practice guidelines on adults with spontaneous pneumothorax](https://doi.org/10.1183/13993003.00797-2023) (2024)
- <sub>`pulmon-211`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Pulmonary embolism</b> (13)</summary>

**Start anticoagulation before the scan when pulmonary embolism is suspected?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Anticoagulate now / Wait for scan / Prioritize an immediate scan
- *It depends on:* clinical probability, expected scan delay, bleeding risk, hemodynamics, kidney function, planned procedures
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ACC: acute pulmonary embolism; CHEST: antithrombotic therapy for VTE
- *Documents:* [2026 AHA/ACC/ACCP/ACEP/CHEST/SCAI/SHM/SIR/SVM/SVN Guideline for the Evaluation and Management…](https://doi.org/10.1161/cir.0000000000001415) (2026); [Antithrombotic Therapy for VTE Disease: Second Update of the CHEST Guideline and Expert Panel…](https://doi.org/10.1016/j.chest.2021.07.055) (2021)
- <sub>`pulmon-046`, checked by an AI acting as a specialist</sub>

**Search widely for hidden cancer after a lung clot with no clear trigger?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* History, exam, basic blood tests and overdue screening / Add CT of belly and pelvis / PET scan / Targeted test for a symptom
- *It depends on:* weight loss or bleeding, age, smoking, blood count and calcium, overdue screening tests, repeat clot on treatment
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ISTH: occult cancer screening in unprovoked venous thromboembolism
- <sub>`pulmon-212`, checked by an AI acting as a specialist</sub>

**Which scan first when pulmonary embolism is suspected in pregnancy?**

- *When:* Choose tests · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* No scan if D-dimer and criteria are low / Leg ultrasound first / Lung perfusion scan / CT pulmonary angiogram
- *It depends on:* leg symptoms, chest X-ray result, hemodynamic stability, D-dimer with pregnancy-adapted criteria, local scan availability, patient preference
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ASH: venous thromboembolism in pregnancy; ACOG: thromboembolism in pregnancy
- *Documents:* [American Society of Hematology 2018 guidelines for management of venous thromboembolism:…](https://doi.org/10.1182/bloodadvances.2018024802) (2018)
- *Also faced in:* [Radiology](radiology.md)
- <sub>`pulmon-047`, checked by an AI acting as a specialist</sub>

**Rule out pulmonary embolism without imaging in a low-to-moderate risk patient?**

- *When:* Risk and prognosis · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Stop without a D-dimer / Order D-dimer / Order CT pulmonary angiogram
- *It depends on:* clinical probability score, D-dimer, age, pregnancy, symptom duration, active cancer
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACEP: acute venous thromboembolic disease; AHA/ACC: acute pulmonary embolism
- *Documents:* [First AHA/ACC acute pulmonary embolism guideline: prompt diagnosis and treatment are key](https://www.acc.org/about-acc/press-releases/2026/02/19/19/27/first-ahaacc-acute-pulmonary-embolism-guideline-prompt-diagnosis-and-treatment-are-key) (2026)
- <sub>`pulmon-048`, checked by an AI acting as a specialist</sub>

**Watch a patient with a lung clot and stable blood pressure in ICU, step-down or the ward?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Ward with telemetry / Step-down with set call triggers / ICU / Transfer to a center with catheter or surgical rescue
- *It depends on:* oxygen need and breathing rate, right heart strain on scan or echo, troponin and natriuretic peptide, lactate and brief blood pressure dips, bleeding risk, response team on site
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AHA/ACC: acute pulmonary embolism
- *Documents:* [Top Things to Know: 2026 Guideline for the Evaluation and Management of Acute Pulmonary…](https://professional.heart.org/en/science-news/2026-guideline-for-the-evaluation-and-management-of-acute-pulmonary-embolism/top-things-to-know) (2026)
- <sub>`pulmon-213`, checked by an AI acting as a specialist</sub>

**Dissolve, remove by catheter or support a pregnant patient with shock from a lung clot?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Systemic clot-dissolving drug / Catheter clot removal / Surgical removal / Heart-lung bypass support with one of these
- *It depends on:* gestation, blood pressure and cardiac arrest risk, hours since birth or cesarean, bleeding, catheter lab and bypass team on site, fetal viability
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASH: venous thromboembolism in pregnancy; ACOG: thromboembolism in pregnancy
- *Documents:* [American Society of Hematology 2018 guidelines for management of venous thromboembolism:…](https://doi.org/10.1182/bloodadvances.2018024802) (2018)
- <sub>`pulmon-214`, checked by an AI acting as a specialist</sub>

**Give full anticoagulation to a frail older person with a lung clot and high bleeding risk?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Full treatment after fixing bleeding risks / Full first phase then early review to stop or reduce / Retrievable filter if anticoagulant is unsafe / Comfort-focused care
- *It depends on:* past major bleed and cause, falls, hemoglobin and platelets, kidney function, clot size and leg clot, aspirin or anti-inflammatory use, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CHEST: antithrombotic therapy for VTE; AHA/ACC: acute pulmonary embolism
- *Documents:* [Antithrombotic Therapy for VTE Disease: Second Update of the CHEST Guideline and Expert Panel…](https://doi.org/10.1016/j.chest.2021.07.055) (2021); [2026 AHA/ACC/ACCP/ACEP/CHEST/SCAI/SHM/SIR/SVM/SVN Guideline for the Evaluation and Management…](https://doi.org/10.1161/cir.0000000000001415) (2026)
- <sub>`pulmon-215`, checked by an AI acting as a specialist</sub>

**Treat an isolated subsegmental pulmonary embolism or watch without anticoagulation?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Anticoagulate / Surveillance with repeat leg ultrasound / Repeat or second read of scan
- *It depends on:* image certainty, single or multiple clots, leg ultrasound, active cancer, symptoms, bleeding risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CHEST: antithrombotic therapy for VTE; ASH: treatment of venous thromboembolism
- *Documents:* [Antithrombotic Therapy for VTE Disease: Second Update of the CHEST Guideline and Expert Panel…](https://doi.org/10.1016/j.chest.2021.07.055) (2021); [American Society of Hematology 2020 guidelines for management of venous thromboembolism:…](https://doi.org/10.1182/bloodadvances.2020001830) (2020)
- <sub>`pulmon-050`, checked by an AI acting as a specialist</sub>

**Which anticoagulant for a lung clot in a person with cirrhosis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Low molecular weight heparin / Apixaban for mild or moderate disease / Warfarin if baseline INR is normal / Hold until varices are treated
- *It depends on:* Child-Pugh class, platelet count, baseline INR, varices and recent bleeding, kidney function, transplant listing
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: apixaban and rivaroxaban labels
- <sub>`pulmon-216`, checked by an AI acting as a specialist</sub>

**Suction the clot out or drip clot-dissolving drug by catheter once a procedure is chosen?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Catheter clot suction / Catheter clot-dissolving infusion / Surgical removal / Systemic clot-dissolving drug if the lab is not ready
- *It depends on:* bleeding risk and recent surgery or stroke, clot in main or smaller branches, low blood pressure or shock, blood count and transfusion limits, operator skill, speed needed
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ACC: acute pulmonary embolism
- *Documents:* [Top Things to Know: 2026 Guideline for the Evaluation and Management of Acute Pulmonary…](https://professional.heart.org/en/science-news/2026-guideline-for-the-evaluation-and-management-of-acute-pulmonary-embolism/top-things-to-know) (2026); [Intervention in Acute Pulmonary Embolism: A Comparison of the 2026 AHA/ACC and 2019 ESC…](https://doi.org/10.1016/j.jacadv.2026.102957) (2026)
- <sub>`pulmon-218`, checked by an AI acting as a specialist</sub>

**Use a direct oral anticoagulant for lung clot in a person with very high body weight?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Apixaban or rivaroxaban at standard dose / Low molecular weight heparin by actual weight / Warfarin with INR checks / Oral drug with one-time level
- *It depends on:* weight and body mass index, past weight-loss surgery type, kidney function, interacting drugs, clot severity, ability to do INR checks
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ISTH: direct oral anticoagulants in obesity
- *Documents:* [Use of direct oral anticoagulants in patients with obesity for treatment and prevention of…](https://doi.org/10.1111/jth.15358) (2021)
- <sub>`pulmon-219`, checked by an AI acting as a specialist</sub>

**Continue anticoagulation beyond the first treatment phase after pulmonary embolism?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop / Continue at full dose / Continue at reduced dose
- *It depends on:* provoked or unprovoked, bleeding risk, sex, prior clots, persistent risk factor, patient preference
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* CHEST: antithrombotic therapy for VTE; AHA/ACC: acute pulmonary embolism
- *Documents:* [Antithrombotic Therapy for VTE Disease: Second Update of the CHEST Guideline and Expert Panel…](https://doi.org/10.1016/j.chest.2021.07.055) (2021); [American Society of Hematology 2020 guidelines for management of venous thromboembolism:…](https://doi.org/10.1182/bloodadvances.2020001830) (2020)
- <sub>`pulmon-051`, checked by an AI acting as a specialist</sub>

**Order repeat CT or echo three months after a lung clot in a person who feels well?**

- *When:* Hand over and follow up · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Symptom review only at each visit / Echo / Lung perfusion scan if symptoms or strain persist / Baseline CT before stopping treatment
- *It depends on:* breathlessness or exercise limits, right heart strain at the start, size and age of original clot, unprovoked or repeat clot, plan to stop anticoagulant, radiation and contrast risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA/ACC: acute pulmonary embolism
- *Documents:* [Top Things to Know: 2026 Guideline for the Evaluation and Management of Acute Pulmonary…](https://professional.heart.org/en/science-news/2026-guideline-for-the-evaluation-and-management-of-acute-pulmonary-embolism/top-things-to-know) (2026)
- <sub>`pulmon-220`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Pulmonary hypertension</b> (16)</summary>

**Do a vasoreactivity test during right heart catheterization, and trust it for calcium blockers?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Test at first catheterization / Skip test and start standard drugs / Calcium blocker with repeat catheterization in months
- *It depends on:* idiopathic, inherited or drug-related type, connective tissue disease, blood pressure and heart output, wedge pressure, signs of vein disease, unstable right heart failure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CHEST: pulmonary arterial hypertension therapy
- *Documents:* [Therapy for Pulmonary Arterial Hypertension in Adults: Update of the CHEST Guideline and…](https://doi.org/10.1016/j.chest.2018.11.030) (2019)
- <sub>`pulmon-221`, checked by an AI acting as a specialist</sub>

**Look for chronic clot disease when breathlessness persists after pulmonary embolism?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Lung perfusion scan / Echo first / Exercise test / Reassure and rehabilitate
- *It depends on:* months of anticoagulation, exercise limits, echo result, natriuretic peptide, size of original clot, prior clots
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AHA/ACC: acute pulmonary embolism
- *Documents:* [Top Things to Know: 2026 Guideline for the Evaluation and Management of Acute Pulmonary…](https://professional.heart.org/en/science-news/2026-guideline-for-the-evaluation-and-management-of-acute-pulmonary-embolism/top-things-to-know) (2026)
- <sub>`pulmon-052`, checked by an AI acting as a specialist</sub>

**Is risk still high enough on combination drugs to refer for lung transplant evaluation now?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Refer now while drugs are raised / Raise drugs and reassess risk in three months / Continue drugs with palliative care if not a candidate
- *It depends on:* functional class, walk distance, natriuretic peptide, heart output at catheterization, infused prostacyclin or sotatercept already tried, age and kidney function
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ISHLT: lung transplant candidate selection; CHEST: pulmonary arterial hypertension therapy
- *Documents:* [Comparison Between REVEAL Lite 2 and COMPERA 2.0 for Risk Stratification in Pulmonary Arterial…](https://doi.org/10.1016/j.chest.2024.02.052) (2024)
- <sub>`pulmon-256`, draft</sub>

**Add sotatercept or an infused prostacyclin when pulmonary arterial hypertension is not at low risk?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Complete two oral drugs or add an oral or inhaled prostacyclin-pathway drug / Add sotatercept / Add infused prostacyclin / Transplant referral
- *It depends on:* risk category, functional class, current oral drugs, platelet count and hemoglobin, pregnancy potential, ability to manage a pump
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* CHEST: pulmonary arterial hypertension therapy; FDA: sotatercept label
- *Documents:* [Therapy for Pulmonary Arterial Hypertension in Adults: Update of the CHEST Guideline and…](https://doi.org/10.1016/j.chest.2018.11.030) (2019); [FDA updates Winrevair label to include impact in recently diagnosed PAH](https://www.healio.com/news/pulmonology/20260930/fda-updates-winrevair-label-to-include-impact-in-recently-diagnosed-pah) (2026)
- <sub>`pulmon-053`, checked by an AI acting as a specialist</sub>

**Continue a pregnancy in a patient with pulmonary arterial hypertension?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* End the pregnancy at an expert center / Continue with joint expert care and drug change / Urgent transfer before deciding
- *It depends on:* gestation, functional class and right heart function, long-term calcium blocker responder, current drugs harmful to a fetus, state law and access, patient wishes
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ACOG: pregnancy and heart disease; AHA: pulmonary hypertension in pregnancy
- *Documents:* [ACOG Practice Bulletin No. 212: Pregnancy and Heart Disease](https://doi.org/10.1097/aog.0000000000003243) (2019)
- *Also faced in:* [Cardiology](cardiology.md)
- <sub>`pulmon-222`, checked by an AI acting as a specialist</sub>

**Give inhaled treprostinil for pulmonary hypertension from lung scarring?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Inhaled treprostinil / Treat lung disease and oxygen only / Refer to an expert center for oral drug or trial / Transplant referral
- *It depends on:* right heart catheter pressures, scar extent and lung capacity, emphysema share, cough or low blood pressure, oxygen need, ability to dose four times a day
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: inhaled treprostinil label
- <sub>`pulmon-223`, checked by an AI acting as a specialist</sub>

**List for liver transplant now or first treat raised lung artery pressure in cirrhosis?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Treat then recatheterize before listing / List now if pressure is mild / Long-term drugs without transplant / Combined organ review
- *It depends on:* mean lung artery pressure, vascular resistance and wedge pressure, right heart function, liver score, response to lung vessel drugs, liver cancer
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AASLD: liver transplant evaluation
- *Documents:* [AASLD AST Practice Guideline on adult liver transplantation: Candidate evaluation](https://doi.org/10.1097/hep.0000000000001644) (2026)
- <sub>`pulmon-224`, checked by an AI acting as a specialist</sub>

**Offer a relief shunt or lung transplant to a child worsening on several drugs?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Start infused prostacyclin first / Shunt between lung artery and aorta / Opening between the upper heart chambers / Lung transplant listing
- *It depends on:* fainting spells, right heart function, pressure compared with body pressure, hole in the heart present, age and size, center experience
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ATS: pediatric pulmonary hypertension
- *Documents:* [Embracing the challenges of neonatal and paediatric pulmonary hypertension](https://doi.org/10.1183/13993003.01345-2024) (2024)
- <sub>`pulmon-225`, checked by an AI acting as a specialist</sub>

**Offer bypass support, transplant or comfort care when the right heart fails on maximal drugs?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Treat trigger and adjust drips in ICU / Bypass support as a bridge to transplant or recovery / Transfer to a transplant center / Comfort-focused care
- *It depends on:* reversible trigger such as infection or missed drug, transplant candidacy, age and frailty, kidney and liver function, drugs not yet tried, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ISHLT: lung transplant candidate selection
- <sub>`pulmon-226`, checked by an AI acting as a specialist</sub>

**Refer chronic clot pulmonary hypertension for surgery, balloon angioplasty or drug treatment?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Surgical endarterectomy / Balloon pulmonary angioplasty / Riociguat before or after angioplasty / Anticoagulation and follow-up only
- *It depends on:* clot location proximal or distal, pulmonary vascular resistance, right heart function, other illnesses, expert center review, patient preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CHEST: antithrombotic therapy for VTE; FDA: riociguat label
- *Documents:* [Antithrombotic Therapy for VTE Disease: Second Update of the CHEST Guideline and Expert Panel…](https://doi.org/10.1016/j.chest.2021.07.055) (2021)
- <sub>`pulmon-062`, checked by an AI acting as a specialist</sub>

**Start one drug, two, or two plus an infusion in newly diagnosed pulmonary arterial hypertension?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* One oral drug, or a calcium blocker in a proven responder / Two oral drugs together / Two oral drugs plus infused prostacyclin / Two oral drugs then early sotatercept
- *It depends on:* risk score with walk distance and natriuretic peptide, functional class, vasoreactivity test result, heart output at catheterization, heart or lung disease and age, liver disease and drug interactions
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* CHEST: pulmonary arterial hypertension therapy; FDA: sotatercept label
- *Documents:* [Therapy for Pulmonary Arterial Hypertension in Adults: Update of the CHEST Guideline and…](https://doi.org/10.1016/j.chest.2018.11.030) (2019); [FDA updates Winrevair label to include impact in recently diagnosed PAH](https://www.healio.com/news/pulmonology/20260930/fda-updates-winrevair-label-to-include-impact-in-recently-diagnosed-pah) (2026)
- <sub>`pulmon-227`, checked by an AI acting as a specialist</sub>

**Keep a patient on a lung vessel infusion here, or move to a specialist center?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Transfer now / Stay with daily specialist phone advice / Stabilize first and then transfer
- *It depends on:* heart strain and blood pressure, reason for admission, pump supplies, staff trained, specialist on the phone, travel risk
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* CHEST: pulmonary arterial hypertension therapy; Pulmonary Hypertension Association: accredited centers
- <sub>`pulmon-311`, draft</sub>

**Delay or lower sotatercept when hemoglobin climbs, platelets fall or bleeding starts?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Give as planned with blood tests / Delay the dose and retest / Restart at a lower dose / Stop for serious bleeding
- *It depends on:* hemoglobin rise since last dose, platelet count, infused prostacyclin use, nosebleed or gut bleeding, blood thinner or aspirin, benefit so far
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: sotatercept label
- *Documents:* [FDA updates Winrevair label to include impact in recently diagnosed PAH](https://www.healio.com/news/pulmonology/20260930/fda-updates-winrevair-label-to-include-impact-in-recently-diagnosed-pah) (2026)
- <sub>`pulmon-228`, checked by an AI acting as a specialist</sub>

**Stop a long-term blood thinner given only for pulmonary arterial hypertension?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop / Continue with INR checks / Continue only for another clear reason
- *It depends on:* idiopathic or connective tissue disease type, past clot or atrial fibrillation, chronic clot disease excluded, bleeding history, sotatercept or prostacyclin use, central line
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CHEST: pulmonary arterial hypertension therapy
- *Documents:* [Therapy for Pulmonary Arterial Hypertension in Adults: Update of the CHEST Guideline and…](https://doi.org/10.1016/j.chest.2018.11.030) (2019)
- <sub>`pulmon-229`, checked by an AI acting as a specialist</sub>

**Stop the lung vessel drug when lungs flood after starting it?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop and give diuretic and oxygen / Lower the dose and watch in hospital / Check for left heart disease first / Urgent transplant referral for suspected vein disease
- *It depends on:* hours since start or dose rise, oxygen level, CT with septal lines and nodes, very low diffusing capacity, left heart pressure, past chemotherapy or solvent exposure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: epoprostenol label
- <sub>`pulmon-230`, checked by an AI acting as a specialist</sub>

**Which step tonight when a prostacyclin infusion pump or line fails?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Restart now through an arm vein / Use the home backup pump and call the center / Emergency transport with drug and pump / Change to under-skin infusion after advice
- *It depends on:* which drug and its half-life, minutes since it stopped, blood pressure and fainting, backup pump and drug on hand, line infection signs, distance to a center
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: epoprostenol label; FDA: treprostinil injection label
- <sub>`pulmon-231`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>REM sleep behavior disorder</b> (2)</summary>

**Which treatment for an adult who acts out dreams and has injured a bed partner?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Bedroom safety and stop the triggering drug / Melatonin at bedtime / Clonazepam / Treat sleep apnea first
- *It depends on:* injuries so far, antidepressant or other triggering drug, sleep apnea, falls and memory trouble, age, weapons or hazards in the bedroom
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AASM: REM sleep behavior disorder
- *Documents:* [Management of REM sleep behavior disorder: an American Academy of Sleep Medicine clinical…](https://doi.org/10.5664/jcsm.10424) (2023)
- *Also faced in:* [Neurology and stroke](neurology-and-stroke.md)
- <sub>`pulmon-232`, checked by an AI acting as a specialist</sub>

**Tell a patient with dream-enacting sleep about the later risk of Parkinson disease?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Full disclosure with neurology follow-up / Staged disclosure guided by what the patient asks / Defer until the diagnosis is confirmed
- *It depends on:* sleep study confirmation, antidepressant as likely cause, age, smell loss or constipation or slowness, wish to know, anxiety or depression
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AASM: REM sleep behavior disorder
- *Documents:* [Management of REM sleep behavior disorder: an American Academy of Sleep Medicine clinical…](https://doi.org/10.5664/jcsm.10424) (2023)
- *Also faced in:* [Neurology and stroke](neurology-and-stroke.md)
- <sub>`pulmon-233`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Respiratory therapist rounds</b> (3)</summary>

**Which call should the only night respiratory therapist answer first?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Go now / Give phone guidance and go next / Hand the task to the ward nurse
- *It depends on:* airway at risk, oxygen level and trend, mask ventilation alarms, blood gas due, nebulizer due, nurse able to start care
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* Local policy
- <sub>`pulmon-294`, draft</sub>

**Give this relief drug by nebulizer, or by inhaler with a spacer?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Inhaler with spacer / Nebulizer / Spacer with a face mask and staff help
- *It depends on:* severity of wheeze, ability to follow steps, hand strength, droplet infection risk, oxygen need, device in stock
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* AARC: aerosol device selection; GINA: asthma strategy
- <sub>`pulmon-296`, draft</sub>

**Change scheduled nebulizers to as-needed doses for this ward patient?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Keep scheduled doses / Change to as-needed doses / Restart home inhalers and stop nebulizers
- *It depends on:* wheeze, breathing rate, oxygen need, hours since last relief dose, home inhalers, day of the flare-up
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AARC: therapist-driven protocols
- <sub>`pulmon-295`, draft</sub>

</details>

<details>
<summary><b>Restless legs syndrome</b> (6)</summary>

**Treat leg movements seen on a sleep study in a person without restless legs?**

- *When:* Diagnose · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* No treatment / Treat sleep apnea or low iron first / Change the triggering drug / Time-limited gabapentinoid trial
- *It depends on:* sleepiness or poor sleep without other cause, arousals with movements, sleep apnea treated or not, antidepressant use, ferritin, acting out dreams
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AASM: restless legs syndrome and limb movements
- *Documents:* [Treatment of restless legs syndrome and periodic limb movement disorder: an American Academy…](https://doi.org/10.5664/jcsm.11390) (2025)
- <sub>`pulmon-234`, checked by an AI acting as a specialist</sub>

**Start a low-dose opioid for severe restless legs after other treatments fail?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Low-dose opioid with monitoring / Gabapentinoid with repeat iron / Leg nerve stimulation device / Specialist review before any opioid
- *It depends on:* drugs tried and iron status, past dopamine drug worsening, substance use history, sleep apnea or lung disease, sedatives taken, constipation
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AASM: restless legs syndrome
- *Documents:* [Treatment of restless legs syndrome and periodic limb movement disorder: an American Academy…](https://doi.org/10.5664/jcsm.11390) (2025)
- <sub>`pulmon-235`, checked by an AI acting as a specialist</sub>

**Which first treatment for restless legs syndrome: iron, a gabapentinoid or something else?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Remove triggers and replace iron / Gabapentinoid / Leg nerve stimulation device / Dopamine agonist short term after warning of later worsening
- *It depends on:* ferritin and transferrin saturation, kidney function, symptom frequency, drugs that provoke symptoms, sedation, falls or lung disease, pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AASM: restless legs syndrome
- *Documents:* [Treatment of restless legs syndrome and periodic limb movement disorder: an American Academy…](https://doi.org/10.5664/jcsm.11390) (2025)
- <sub>`pulmon-063`, checked by an AI acting as a specialist</sub>

**Which treatment for restless legs during pregnancy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Iron by mouth / Intravenous iron after first trimester / Stretching and trigger removal until birth / Short drug trial after shared decision
- *It depends on:* trimester, ferritin and hemoglobin, severity and sleep loss, antihistamine or antidepressant use, sedative or opioid risk, breastfeeding plans
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AASM: restless legs syndrome
- *Documents:* [Treatment of restless legs syndrome and periodic limb movement disorder: an American Academy…](https://doi.org/10.5664/jcsm.11390) (2025)
- <sub>`pulmon-236`, checked by an AI acting as a specialist</sub>

**Which treatment for restless legs in a patient on dialysis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Intravenous iron / Reduced-dose gabapentin after dialysis / Vitamin C trial / Remove triggers and review dialysis dose
- *It depends on:* ferritin and transferrin saturation, dialysis schedule and missed time, falls or drowsiness, itch or nerve pain, triggering drugs, transplant plans
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AASM: restless legs syndrome
- *Documents:* [Treatment of restless legs syndrome and periodic limb movement disorder: an American Academy…](https://doi.org/10.5664/jcsm.11390) (2025)
- <sub>`pulmon-237`, checked by an AI acting as a specialist</sub>

**Which way off a dopamine agonist when restless legs start earlier and spread?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Start a gabapentinoid then taper slowly / Cover the taper with a low-dose opioid / Intravenous iron plus slow taper / Dose cut only with close review
- *It depends on:* drug, dose and years, gambling or other compulsions, ferritin and transferrin saturation, kidney function, sleep apnea or lung disease, past opioid misuse
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AASM: restless legs syndrome
- *Documents:* [Treatment of restless legs syndrome and periodic limb movement disorder: an American Academy…](https://doi.org/10.5664/jcsm.11390) (2025)
- <sub>`pulmon-238`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Sarcoidosis</b> (10)</summary>

**Order heart MRI or PET in sarcoidosis with palpitations, fainting or an abnormal ECG?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Heart MRI / Heart PET / Echo and rhythm monitor only / Urgent cardiology review with monitoring
- *It depends on:* palpitations or fainting, ECG conduction block, rhythm monitor result, echo function, kidney function and implanted devices, steroid treatment already started
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATS: sarcoidosis diagnosis; HRS: cardiac sarcoidosis
- *Documents:* [Diagnosis and Detection of Sarcoidosis. An Official American Thoracic Society Clinical…](https://doi.org/10.1164/rccm.202002-0251st) (2020)
- <sub>`pulmon-239`, checked by an AI acting as a specialist</sub>

**Send every newly diagnosed patient for an eye exam and calcium test, or only those with symptoms?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Eye exam, calcium, kidney and liver tests plus ECG for all / Blood tests and ECG now with eye exam if symptoms / Same-day eye exam for eye symptoms
- *It depends on:* eye pain or blurred vision, past kidney stones, vitamin D supplement use, kidney function, palpitations or fainting, access to eye care
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATS: sarcoidosis diagnosis
- *Documents:* [Diagnosis and Detection of Sarcoidosis. An Official American Thoracic Society Clinical…](https://doi.org/10.1164/rccm.202002-0251st) (2020)
- <sub>`pulmon-240`, checked by an AI acting as a specialist</sub>

**Do right heart catheterization in sarcoidosis when breathlessness is worse than lung function explains?**

- *When:* Diagnose · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Echo first / Right heart catheterization now / Treat lung inflammation then recheck / Refer to a pulmonary hypertension center
- *It depends on:* echo estimate of lung artery pressure, diffusing capacity, oxygen drop on walking, scar extent on CT, heart sarcoid or left heart disease, transplant candidate
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATS: sarcoidosis diagnosis
- *Documents:* [Diagnosis and Detection of Sarcoidosis. An Official American Thoracic Society Clinical…](https://doi.org/10.1164/rccm.202002-0251st) (2020)
- <sub>`pulmon-241`, checked by an AI acting as a specialist</sub>

**Take a lymph node sample, or accept a clinical diagnosis, when both lung roots are enlarged?**

- *When:* Diagnose · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No sample with close follow-up / Ultrasound-guided needle through the airway / Biopsy an easier site such as skin / Surgical node biopsy if needle fails
- *It depends on:* classic skin, joint or eye signs, symptoms such as fever or weight loss, cancer or HIV history, tuberculosis or fungal exposure, one-sided or uneven nodes, steroid planned
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATS: sarcoidosis diagnosis
- *Documents:* [Diagnosis and Detection of Sarcoidosis. An Official American Thoracic Society Clinical…](https://doi.org/10.1164/rccm.202002-0251st) (2020)
- <sub>`pulmon-242`, checked by an AI acting as a specialist</sub>

**Give vitamin D to a person with sarcoidosis and a low vitamin D level?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Measure active vitamin D before deciding / Supplement with calcium checks / Do not supplement and protect bone another way
- *It depends on:* blood and urine calcium, active vitamin D level, kidney function, past stones, steroid use and bone density, sun exposure
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATS: sarcoidosis diagnosis
- *Documents:* [Diagnosis and Detection of Sarcoidosis. An Official American Thoracic Society Clinical…](https://doi.org/10.1164/rccm.202002-0251st) (2020)
- <sub>`pulmon-243`, checked by an AI acting as a specialist</sub>

**Treat pulmonary sarcoidosis with steroids or observe?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Observe / Oral steroid / Methotrexate instead of steroid / Steroid plus methotrexate
- *It depends on:* symptoms, lung function trend, CT extent, heart or eye or nerve involvement, diabetes or bone loss, pregnancy plans and liver disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ERS: sarcoidosis treatment
- *Documents:* [ERS clinical practice guidelines on treatment of sarcoidosis](https://doi.org/10.1183/13993003.04079-2020) (2021)
- <sub>`pulmon-054`, checked by an AI acting as a specialist</sub>

**Move to infliximab when sarcoidosis worsens on steroids and methotrexate?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Infliximab / Adalimumab / Change the second-line drug / Stop escalation if only scar remains
- *It depends on:* organ at risk, active inflammation on PET or CT versus old scar, latent tuberculosis or hepatitis B, heart failure, past cancer, past infusion reaction
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ERS: sarcoidosis treatment
- *Documents:* [ERS clinical practice guidelines on treatment of sarcoidosis](https://doi.org/10.1183/13993003.04079-2020) (2021)
- <sub>`pulmon-244`, checked by an AI acting as a specialist</sub>

**Which drug to add when lung sarcoidosis needs steroids for months or flares on taper?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Methotrexate / Azathioprine, leflunomide or mycophenolate / Hydroxychloroquine for skin or calcium / Raise steroid again briefly
- *It depends on:* current steroid dose and side effects, organs involved, liver disease and alcohol, pregnancy plans, eye disease, blood counts and kidney function
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ERS: sarcoidosis treatment
- *Documents:* [ERS clinical practice guidelines on treatment of sarcoidosis](https://doi.org/10.1183/13993003.04079-2020) (2021)
- <sub>`pulmon-245`, checked by an AI acting as a specialist</sub>

**Which treatment for disabling fatigue when sarcoidosis itself looks quiet?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Exercise program / Treat sleep apnea, mood or thyroid cause / Trial of a stimulant drug / Raise sarcoidosis treatment only if disease is active
- *It depends on:* sleep apnea, depression, thyroid and steroid effects, exercise tolerance, heart disease or high blood pressure, pregnancy plans
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ERS: sarcoidosis treatment
- *Documents:* [ERS clinical practice guidelines on treatment of sarcoidosis](https://doi.org/10.1183/13993003.04079-2020) (2021)
- <sub>`pulmon-246`, checked by an AI acting as a specialist</sub>

**Stop, lower or keep methotrexate or infliximab when sarcoidosis has been quiet for a year?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Keep the same dose / Lower or space doses with follow-up tests / Stop with early recheck
- *It depends on:* organ first affected, heart or brain disease, scan activity, past relapse on taper, infections and blood counts, pregnancy plans
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ERS: sarcoidosis treatment
- <sub>`pulmon-272`, draft</sub>

</details>

<details>
<summary><b>Sleep lab and home testing</b> (4)</summary>

**Who gets the few attended overnight sleep lab beds this month?**

- *When:* Choose tests · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Lab bed this month / Home test instead / Keep on the routine list
- *It depends on:* suspected type of sleep disorder, heart or lung disease, safety-critical job, failed home test, care needs, days waiting
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AASM: diagnostic testing for sleep apnea
- <sub>`pulmon-303`, draft</sub>

**Repeat a failed or negative home sleep test, or move to the lab?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Repeat at home with coaching / Move to a lab study / Stop testing and look for another cause
- *It depends on:* hours of usable signal, chance of sleep apnea, other lung or heart disease, reason for failure, snoring seen by partner, failed recording or negative result
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* AASM: diagnostic testing for sleep apnea
- *Documents:* [Clinical Practice Guideline for Diagnostic Testing for Adult Obstructive Sleep Apnea: An…](https://doi.org/10.5664/jcsm.6506) (2017)
- <sub>`pulmon-306`, draft</sub>

**Start CPAP partway through this diagnostic night, or keep recording to morning?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start CPAP now / Keep recording all night / Rebook a full pressure-setting night
- *It depends on:* breathing pauses so far, hours recorded, lowest oxygen, hours of night left, central pauses, patient consent
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* AASM: diagnostic testing for sleep apnea
- *Documents:* [Clinical Practice Guideline for Diagnostic Testing for Adult Obstructive Sleep Apnea: An…](https://doi.org/10.5664/jcsm.6506) (2017)
- <sub>`pulmon-304`, draft</sub>

**Wake the on-call doctor for a heart rhythm change or low oxygen during a sleep study?**

- *When:* Monitor · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Call emergency services / Wake the patient and call the doctor / Start protocol oxygen and note for the morning
- *It depends on:* type of rhythm, length of the event, lowest oxygen, symptoms on waking, known heart disease, lab oxygen protocol
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AASM: sleep facility accreditation standards
- <sub>`pulmon-305`, draft</sub>

</details>

<details>
<summary><b>Sleepwalking and night terrors</b> (3)</summary>

**Order a video sleep study or epilepsy monitoring for an adult's strange night behaviors?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Home video and history review / Lab sleep study with video and extra brain leads / Epilepsy unit monitoring
- *It depends on:* time of night, same movements each time, number per night, recall and confusion, injury, daytime spells or brain injury
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AASM: indications for sleep studies
- <sub>`pulmon-247`, checked by an AI acting as a specialist</sub>

**Treat adult sleepwalking with home safety alone, or add another treatment?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home safety and regular sleep / Treat sleep apnea or limb movements / Stop the triggering drug / Clonazepam trial for dangerous episodes
- *It depends on:* injury or leaving the house, episodes per month, snoring or leg movements, sleep drugs or alcohol, sleep loss and stress, weapons at home
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`pulmon-248`, checked by an AI acting as a specialist</sub>

**Which sleep plan after a person walks, drives or eats asleep on a zolpidem-type drug?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stop for good and start behavioral therapy / Stop and switch to a drug without this warning / Stop and order a sleep study
- *It depends on:* injury or driving event, alcohol or other sedatives, sleepwalking before the drug, snoring or restless legs, remaining insomnia, mood
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: zolpidem label
- <sub>`pulmon-249`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Vaping lung injury</b> (1)</summary>

**Treat new shadows in both lungs in a person who vapes as vaping injury or as infection?**

- *When:* Diagnose · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Antibiotics and infection tests, then reassess / Steroids with antibiotic cover / Bronchoscopy with lavage first / Outpatient review within two days if mild
- *It depends on:* products vaped and last use, oxygen level, fever and virus tests, stomach symptoms, CT pattern, response to antibiotics so far
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: vaping-associated lung injury
- *Also faced in:* [Toxicology and poisoning](toxicology-and-poisoning.md)
- <sub>`pulmon-250`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Weak cough and mucus</b> (1)</summary>

**Which step when a ward patient cannot clear mucus and sounds wet?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Assisted cough and positioning / Suction through the nose or mouth / Cough machine / Call for airway help
- *It depends on:* cough strength, alertness, oxygen level, platelet count, swallowing safety, care goals
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AARC: airway clearance and nasotracheal suctioning
- <sub>`pulmon-297`, draft</sub>

</details>

## Documents behind this page

184 of 311 decisions name a document. When one of these changes, the decisions that use it need another look.

<details>
<summary>See all 108 documents</summary>

| Document | From | Decisions | How far AI read it |
| :--- | :--- | ---: | :--- |
| [2026 REPORT Global Strategy for the Diagnosis, Management, and Prevention of (COPD; title cut in search result)](https://goldcopd.org/wp-content/uploads/2026/01/GOLD-REPORT-2026-v1.3-8Dec2025_WMV2.pdf) (2026) | GOLD | 11 | AI saw it only in search results |
| [Clinical Practice Guideline for the Management of Chronic Insomnia Disorder and Obstructive Sleep Apnea](https://www.healthquality.va.gov/HEALTHQUALITY/guidelines/CD/insomnia/I-OSA-CPG_2025-Guideline_final_20250915.pdf) (2025) | VA/DoD | 11 | AI opened the full text |
| [Management of Adult Bronchiectasis: An American College of Chest Physicians Clinical Practice Guideline](https://doi.org/10.1016/j.chest.2026.06.057) (2026) | CHEST | 8 | AI opened the full text |
| [Idiopathic Pulmonary Fibrosis (an Update) and Progressive Pulmonary Fibrosis in Adults: An Official ATS/ERS/JRS/ALAT Clinical Practice Guideline](https://doi.org/10.1164/rccm.202202-0399st) (2022) | ATS/ERS/JRS/ALAT | 7 | AI opened the full text |
| [Treatment of nontuberculous mycobacterial pulmonary disease: an official ATS/ERS/ESCMID/IDSA clinical practice guideline](https://doi.org/10.1183/13993003.00535-2020) (2020) | ATS/ERS/ESCMID/IDSA | 7 | AI saw it only in search results |
| [Diagnosis and Management of Community-acquired Pneumonia: An Official American Thoracic Society Clinical Practice Guideline](https://doi.org/10.1164/rccm.202507-1692st) (2026) | ATS | 6 | AI read the summary |
| [Treatment of restless legs syndrome and periodic limb movement disorder: an American Academy of Sleep Medicine clinical practice guideline](https://doi.org/10.5664/jcsm.11390) (2025) | AASM | 6 | AI read the summary |
| [Antithrombotic Therapy for VTE Disease: Second Update of the CHEST Guideline and Expert Panel Report](https://doi.org/10.1016/j.chest.2021.07.055) (2021) | CHEST | 5 | AI read the summary |
| [Diagnosis and Detection of Sarcoidosis. An Official American Thoracic Society Clinical Practice Guideline](https://doi.org/10.1164/rccm.202002-0251st) (2020) | ATS | 5 | AI opened the full text |
| [Evaluation of individuals with pulmonary nodules: when is it lung cancer? Diagnosis and management of lung cancer, 3rd ed: American College of Chest Physicians evidence-based clinical practice guidelines](https://doi.org/10.1378/chest.12-2351) (2013) | CHEST | 5 | AI read the summary |
| [2020 Focused Updates to the Asthma Management Guidelines: A Report from the National Asthma Education and Prevention Program Coordinating Committee Expert Panel Working Group](https://doi.org/10.1016/j.jaci.2020.10.003) (2020) | NIH | 4 | AI read the summary |
| [ERS clinical practice guidelines on treatment of sarcoidosis](https://doi.org/10.1183/13993003.04079-2020) (2021) | ERS | 4 | AI read the summary |
| [Evaluation and Management of Obesity Hypoventilation Syndrome. An Official American Thoracic Society Clinical Practice Guideline](https://doi.org/10.1164/rccm.201905-1071st) (2019) | ATS | 4 | AI saw it only in search results |
| [Home Oxygen Therapy for Adults with Chronic Lung Disease. An Official American Thoracic Society Clinical Practice Guideline](https://doi.org/10.1164/rccm.202009-3608st) (2020) | ATS | 4 | AI opened the full text |
| [Management of Malignant Pleural Effusions. An Official ATS/STS/STR Clinical Practice Guideline](https://doi.org/10.1164/rccm.201807-1415st) (2018) | ATS/STS/STR | 4 | AI read the summary |
| [Therapy for Pulmonary Arterial Hypertension in Adults: Update of the CHEST Guideline and Expert Panel Report](https://doi.org/10.1016/j.chest.2018.11.030) (2019) | CHEST | 4 | AI read the summary |
| [Top Things to Know: 2026 Guideline for the Evaluation and Management of Acute Pulmonary Embolism in Adults](https://professional.heart.org/en/science-news/2026-guideline-for-the-evaluation-and-management-of-acute-pulmonary-embolism/top-things-to-know) (2026) | AHA | 4 | AI saw it only in search results |
| [Treatment of Adult Obstructive Sleep Apnea with Positive Airway Pressure: An American Academy of Sleep Medicine Clinical Practice Guideline](https://doi.org/10.5664/jcsm.7640) (2019) | AASM | 4 | AI read the summary |
| [Treatment of central sleep apnea in adults: an American Academy of Sleep Medicine clinical practice guideline](https://doi.org/10.5664/jcsm.11858) (2025) | AASM | 4 | AI read the summary |
| [Clinical Practice Guideline for Diagnostic Testing for Adult Obstructive Sleep Apnea: An American Academy of Sleep Medicine Clinical Practice Guideline](https://doi.org/10.5664/jcsm.6506) (2017) | AASM | 3 | AI read the summary |
| [Clinical Practice Guideline for the Treatment of Intrinsic Circadian Rhythm Sleep-Wake Disorders: Advanced Sleep-Wake Phase Disorder (ASWPD), Delayed Sleep-Wake Phase Disorder (DSWPD), Non-24-Hour Sleep-Wake Rhythm Disorder (N24SWD), and Irregular Sleep-Wake Rhythm Disorder (ISWRD). An Update for 2015: An American Academy of Sleep Medicine Clinical Practice Guideline](https://doi.org/10.5664/jcsm.5100) (2015) | AASM | 3 | AI read the summary |
| [FDA approves drug to treat chronic progressive lung disease (nerandomilast)](https://www.fda.gov/drugs/news-events-human-drugs/fda-approves-drug-treat-chronic-progressive-lung-disease) (2025) | FDA | 3 | AI saw it only in search results |
| [FDA updates Winrevair label to include impact in recently diagnosed PAH](https://www.healio.com/news/pulmonology/20260930/fda-updates-winrevair-label-to-include-impact-in-recently-diagnosed-pah) (2026) | Healio (FDA label news) | 3 | AI saw it only in search results |
| [Respiratory Management of Patients With Neuromuscular Weakness](https://journal.chestnet.org/article/S0012-3692%2823%2900353-7/pdf) (2023) | CHEST | 3 | AI saw it only in search results |
| [Treatment of central disorders of hypersomnolence: an American Academy of Sleep Medicine clinical practice guideline](https://doi.org/10.5664/jcsm.9328) (2021) | AASM | 3 | AI read the summary |
| [2025 guideline updates for community-acquired pneumonia diagnosis and management](https://doi.org/10.1016/j.ajem.2026.05.020) (2026) | ATS | 2 | AI read the summary |
| [2026 AHA/ACC/ACCP/ACEP/CHEST/SCAI/SHM/SIR/SVM/SVN Guideline for the Evaluation and Management of Acute Pulmonary Embolism in Adults: A Report of the American College of Cardiology/American Heart Association Joint Committee on Clinical Practice Guidelines](https://doi.org/10.1161/cir.0000000000001415) (2026) | AHA/ACC and partners | 2 | AI read the summary |
| [A Synopsis of the 2025 U.S. Department of Veterans Affairs and U.S. Department of Defense Clinical Practice Guideline for the Primary Care Management of Asthma](https://doi.org/10.7326/annals-25-03080) (2026) | VA/DoD | 2 | AI read the summary |
| [AASLD AST Practice Guideline on adult liver transplantation: Candidate evaluation](https://doi.org/10.1097/hep.0000000000001644) (2026) | AASLD and AST | 2 | AI opened the full text |
| [American Society of Hematology 2018 guidelines for management of venous thromboembolism: venous thromboembolism in the context of pregnancy](https://doi.org/10.1182/bloodadvances.2018024802) (2018) | ASH | 2 | AI read the summary |
| [American Society of Hematology 2020 guidelines for management of venous thromboembolism: treatment of deep vein thrombosis and pulmonary embolism](https://doi.org/10.1182/bloodadvances.2020001830) (2020) | ASH | 2 | AI read the summary |
| [As-needed inhaled corticosteroids in asthma: an official American Thoracic Society Clinical Practice Guideline](https://doi.org/10.1093/ajrccm/aamag577) (2027) | ATS | 2 | AI read the summary |
| [Behavioral and psychological treatments for chronic insomnia disorder in adults: an American Academy of Sleep Medicine clinical practice guideline](https://doi.org/10.5664/jcsm.8986) (2021) | AASM | 2 | AI read the summary |
| [Cystic Fibrosis - GeneReviews](https://ncbi.nlm.nih.gov/books/NBK1250/?amp=) (2026) | NIH-hosted GeneReviews | 2 | AI saw it only in search results |
| [ISHLT Consensus Statement on Acute Lung Allograft Dysfunction (ALAD): Definition, Etiology, Diagnostic and Therapeutic Approaches, and Research Priorities](https://doi.org/10.1016/j.healun.2026.02.1677) (2026) | ISHLT | 2 | AI saw it only in search results |
| [Management of Immune-Related Adverse Events in Patients Treated With Immune Checkpoint Inhibitor Therapy: ASCO Guideline Update](https://doi.org/10.1200/jco.21.01440) (2021) | ASCO | 2 | AI read the summary |
| [Management of REM sleep behavior disorder: an American Academy of Sleep Medicine clinical practice guideline](https://doi.org/10.5664/jcsm.10424) (2023) | AASM | 2 | AI read the summary |
| [National Coverage Determination 240.9: Noninvasive Positive Pressure Ventilation in the Home for Chronic Respiratory Failure Consequent to COPD](https://www.cms.gov/medicare-coverage-database/view/ncd.aspx?ncdid=380) (2025) | CMS | 2 | AI saw it only in search results |
| [Palliative Care Early in the Care Continuum among Patients with Serious Respiratory Illness: An Official ATS/AAHPM/HPNA/SWHPN Policy Statement](https://doi.org/10.1164/rccm.202207-1262st) (2022) | ATS/AAHPM/HPNA/SWHPN | 2 | AI read the summary |
| [2020 ACC Expert Consensus Decision Pathway on Management of Bleeding in Patients on Oral Anticoagulants: A Report of the American College of Cardiology Solution Set Oversight Committee](https://doi.org/10.1016/j.jacc.2020.04.053) (2020) | ACC | 1 | AI saw it only in search results |
| [2021 American College of Rheumatology/Vasculitis Foundation Guideline for the Management of Antineutrophil Cytoplasmic Antibody-Associated Vasculitis](https://doi.org/10.1002/art.41773) (2021) | ACR-Rheum/Vasculitis Foundation | 1 | AI opened the full text |
| [2023 American College of Rheumatology (ACR)/American College of Chest Physicians (CHEST) Guideline for the Treatment of Interstitial Lung Disease in People with Systemic Autoimmune Rheumatic Diseases](https://doi.org/10.1002/art.42861) (2024) | American College of Rheumatology / American College of Chest Physicians | 1 | AI opened the full text |
| [2027 REPORT Global Strategy for the Diagnosis, Management, and Prevention of (COPD; title cut in search result)](https://goldcopd.org/wp-content/uploads/2026/11/GOLD-Report-2027-FINAL-v1.0-15Nov2026_Reduced_WMV.pdf) (2026) | GOLD | 1 | AI saw it only in search results |
| [A clinical score (RAPID) to identify those at risk for poor outcome at presentation in patients with pleural infection.](https://doi.org/10.1378/chest.13-1558) (2014) | CHEST journal authors | 1 | AI read the summary |
| [A multidimensional index and staging system for idiopathic pulmonary fibrosis.](https://doi.org/10.7326/0003-4819-156-10-201205150-00004) (2012) | Annals of Internal Medicine authors | 1 | AI read the summary |
| [ACOG Practice Bulletin No. 212: Pregnancy and Heart Disease](https://doi.org/10.1097/aog.0000000000003243) (2019) | ACOG | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Management of Chylothorax](https://doi.org/10.1016/j.jacr.2026.01.029) (2026) | ACR | 1 | AI read the summary |
| [Alternative Treatments to Selected Medications in the 2023 American Geriatrics Society Beers Criteria®](https://doi.org/10.1111/jgs.19500) (2025) | AGS | 1 | AI opened the full text |
| [An Index Combining Respiratory Rate and Oxygenation to Predict Outcome of Nasal High-Flow Therapy](https://pubmed.ncbi.nlm.nih.gov/30576221/) (2019) | American Journal of Respiratory and Critical Care Medicine authors | 1 | AI read the summary |
| [An update to the classification, evaluation, and management of childhood interstitial lung disease in infancy: an official American Thoracic Society Clinical Practice Guideline](https://doi.org/10.1093/ajrccm/aamag375) (2026) | ATS | 1 | AI read the summary |
| [Applying the CHEST Guidelines for Management of Central Airway Obstruction](https://doi.org/10.1016/j.chpulm.2026.100251) (2026) | CHEST authors | 1 | AI read the summary |
| [Biologic Management in Severe Asthma for Adults: An American College of Chest Physicians Clinical Practice Guideline](https://doi.org/10.1016/j.chest.2025.08.042) (2026) | CHEST | 1 | AI read the summary |
| [Chronic Opioid Therapy and Sleep: An American Academy of Sleep Medicine Position Statement](https://doi.org/10.5664/jcsm.8062) (2019) | AASM | 1 | AI read the summary |
| [Clinical Practice Guideline for the Pharmacologic Treatment of Chronic Insomnia in Adults: An American Academy of Sleep Medicine Clinical Practice Guideline](https://doi.org/10.5664/jcsm.6470) (2017) | AASM | 1 | AI read the summary |
| [Clinical Use of a Home Sleep Apnea Test: An American Academy of Sleep Medicine Position Statement](https://doi.org/10.5664/jcsm.6774) (2017) | AASM | 1 | AI read the summary |
| [Combination treatment for chronic insomnia disorder in adults: an American Academy of Sleep Medicine clinical practice guideline](https://doi.org/10.1007/s44470-025-00038-8) (2026) | AASM | 1 | AI read the summary |
| [Comparison Between REVEAL Lite 2 and COMPERA 2.0 for Risk Stratification in Pulmonary Arterial Hypertension.](https://doi.org/10.1016/j.chest.2024.02.052) (2024) | CHEST journal authors | 1 | AI read the summary |
| [Cone Beam CT Imaging-Guided Bronchoscopy vs CT Imaging-Guided Transthoracic Needle Biopsy for Peripheral Pulmonary Lesion Diagnosis](https://doi.org/10.1016/j.chest.2026.02.038) (2026) | CHEST journal | 1 | AI saw it only in search results |
| [Cystic Fibrosis Foundation Evidence-Based Guideline for the Management of CRMS/CFSPID](https://doi.org/10.1542/peds.2023-064657) (2024) | Cystic Fibrosis Foundation | 1 | AI saw it only in search results |
| [Diagnosis and management of childhood obstructive sleep apnea syndrome](https://doi.org/10.1542/peds.2012-1671) (2012) | AAP | 1 | AI saw it only in search results |
| [Diagnosis of Hypersensitivity Pneumonitis in Adults. An Official ATS/JRS/ALAT Clinical Practice Guideline](https://doi.org/10.1164/rccm.202005-2032st) (2020) | ATS/JRS/ALAT | 1 | AI opened the full text |
| [Embracing the challenges of neonatal and paediatric pulmonary hypertension](https://doi.org/10.1183/13993003.01345-2024) (2024) | World Symposium on Pulmonary Hypertension | 1 | AI read the summary |
| [European Respiratory Society guidelines for the diagnosis and management of pulmonary alveolar proteinosis](https://doi.org/10.1183/13993003.00725-2024) (2024) | ERS | 1 | AI read the summary |
| [European Society of Endocrinology and Endocrine Society Joint Clinical Guideline: Diagnosis and Therapy of Glucocorticoid-induced Adrenal Insufficiency](https://doi.org/10.1210/clinem/dgae250) (2024) | European Society of Endocrinology/Endocrine Society | 1 | AI opened the full text |
| [European society for organ transplantation clinical practice guideline on prevention and treatment of chronic lung allograft dysfunction](https://doi.org/10.3389/ti.2026.16959) (2026) | ESOT | 1 | AI read the summary |
| [Evaluation and management of obstructive sleep apnea in adults hospitalized for medical care: an American Academy of Sleep Medicine clinical practice guideline](https://doi.org/10.5664/jcsm.11864) (2025) | AASM | 1 | AI read the summary |
| [Executive summary of the KDIGO 2021 Guideline for the Management of Glomerular Diseases](https://doi.org/10.1016/j.kint.2021.05.015) (2021) | KDIGO | 1 | AI read the summary |
| [Expert Consensus Statement: Management of Pediatric Persistent Obstructive Sleep Apnea After Adenotonsillectomy](https://doi.org/10.1002/ohn.159) (2023) | American Academy of Otolaryngology-Head and Neck Surgery | 1 | AI saw it only in search results |
| [FDA approves Orzeyful for narcolepsy type 1 in adults](https://aasm.org/fda-approves-orzeyful-for-narcolepsy-type-1-in-adults/) (2026) | AASM | 1 | AI saw it only in search results |
| [FDA approves drug to treat idiopathic pulmonary fibrosis (nerandomilast)](https://www.fda.gov/drugs/news-events-human-drugs/fda-approves-drug-treat-idiopathic-pulmonary-fibrosis) (2025) | FDA | 1 | AI saw it only in search results |
| [First AHA/ACC acute pulmonary embolism guideline: prompt diagnosis and treatment are key](https://www.acc.org/about-acc/press-releases/2026/02/19/19/27/first-ahaacc-acute-pulmonary-embolism-guideline-prompt-diagnosis-and-treatment-are-key) (2026) | ACC | 1 | AI saw it only in search results |
| [Guidelines for Management of Incidental Pulmonary Nodules Detected on CT Images: From the Fleischner Society 2017](https://doi.org/10.1148/radiol.2017161659) (2017) | Fleischner Society | 1 | AI read the summary |
| [Health Supervision for Children and Adolescents With Down Syndrome](https://doi.org/10.1542/peds.2022-057010) (2022) | AAP | 1 | AI saw it only in search results |
| [Home Oxygen Therapy for Children. An Official American Thoracic Society Clinical Practice Guideline](https://doi.org/10.1164/rccm.201812-2276st) (2019) | ATS | 1 | AI read the summary |
| [Home treatment of COPD exacerbation selected by DECAF score: a non-inferiority, randomised controlled trial and economic evaluation.](https://doi.org/10.1136/thoraxjnl-2017-211197) (2018) | Thorax authors | 1 | AI read the summary |
| [Implementing the 2023 Canadian Thoracic Society guideline on pharmacotherapy in patients with stable chronic obstructive pulmonary disease in primary care](https://doi.org/10.46747/cfp.7210610) (2026) | CTS | 1 | AI read the summary |
| [Incidental Pulmonary Nodule Detection and Factors Influencing Follow-Up: A Retrospective Study in an Academic Medical Center.](https://doi.org/10.1016/j.chpulm.2025.100187) (2026) | CHEST Pulmonary authors | 1 | AI read the summary |
| [International Society for Heart and Lung Transplantation Scientific Statement on pulmonary antibody-mediated rejection and proposed graft, antibody, and pathology (GAP) definition](https://doi.org/10.1016/j.healun.2026.04.019) (2026) | ISHLT | 1 | AI read the summary |
| [International expert consensus recommendations for the diagnosis and treatment of Langerhans cell histiocytosis in adults](https://doi.org/10.1182/blood.2021014343) (2022) | Histiocyte Society | 1 | AI opened the full text |
| [Intervention in Acute Pulmonary Embolism: A Comparison of the 2026 AHA/ACC and 2019 ESC Guidelines](https://doi.org/10.1016/j.jacadv.2026.102957) (2026) | JACC Advances authors | 1 | AI opened the full text |
| [Joint ERS/EACTS/ESTS clinical practice guidelines on adults with spontaneous pneumothorax](https://doi.org/10.1183/13993003.00797-2023) (2024) | ERS, EACTS and ESTS | 1 | AI read the summary |
| [K223491 Critical Care Suite with Pneumothorax Detection AI Algorithm, Critical Care Suite 2.1](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfPMN/pmn.cfm?ID=K223491) (2023) | FDA | 1 | AI saw it only in search results |
| [Long-Term Noninvasive Ventilation in Chronic Stable Hypercapnic Chronic Obstructive Pulmonary Disease. An Official American Thoracic Society Clinical Practice Guideline](https://doi.org/10.1164/rccm.202006-2382st) (2020) | ATS | 1 | AI saw it only in search results |
| [Lung transplant referral for individuals with cystic fibrosis: Cystic Fibrosis Foundation consensus guidelines](https://doi.org/10.1016/j.jcf.2019.03.002) (2019) | Cystic Fibrosis Foundation | 1 | AI saw it only in search results |
| [Lymphangioleiomyomatosis Diagnosis and Management: High-Resolution Chest Computed Tomography, Transbronchial Lung Biopsy, and Pleural Disease Management. An Official American Thoracic Society/Japanese Respiratory Society Clinical Practice Guideline](https://doi.org/10.1164/rccm.201709-1965st) (2017) | ATS/JRS | 1 | AI read the summary |
| [Management of Children With Chronic Wet Cough and Protracted Bacterial Bronchitis CHEST Guideline and Expert Panel Report](https://journal.chestnet.org/article/S0012-3692%2817%2930075-2/fulltext) (2017) | CHEST | 1 | AI saw it only in search results |
| [Management of Persistent, Post-adenotonsillectomy Obstructive Sleep Apnea in Children](https://scholarlyexchange.childrensmercy.org/papers/5838) (2024) | American Thoracic Society | 1 | AI saw it only in search results |
| [Management of Persistent, Post-adenotonsillectomy Obstructive Sleep Apnea in Children: An Official American Thoracic Society Clinical Practice Guideline](https://doi.org/10.1164/rccm.202310-1857st) (2024) | ATS | 1 | AI saw it only in search results |
| [Management of shift work disorder: an American Academy of Sleep Medicine clinical practice guideline](https://doi.org/10.1007/s44470-026-00084-w) (2026) | AASM | 1 | AI read the summary |
| [Managing Chronic Cough as a Symptom in Children and Management Algorithms CHEST Guideline and Expert Panel Report](https://journal.chestnet.org/article/S0012-3692%2820%2930325-1/fulltext) (2020) | CHEST | 1 | AI saw it only in search results |
| [Official American Thoracic Society/Infectious Diseases Society of America/Centers for Disease Control and Prevention Clinical Practice Guidelines: Diagnosis of Tuberculosis in Adults and Children](https://doi.org/10.1093/cid/ciw694) (2017) | ATS/IDSA/CDC | 1 | AI read the summary |
| [Official American Thoracic Society/Japanese Respiratory Society Clinical Practice Guidelines: Lymphangioleiomyomatosis Diagnosis and Management](https://doi.org/10.1164/rccm.201607-1384st) (2016) | ATS/JRS | 1 | AI read the summary |
| [Pneumothorax and Hemoptysis Clinical Care Guidelines (listed on Clinical Care Guidelines page)](https://www.cff.org/medical-professionals/clinical-care-guidelines) | Cystic Fibrosis Foundation | 1 | AI saw it only in search results |
| [Practice parameters for the respiratory indications for polysomnography in children](https://doi.org/10.1093/sleep/34.3.379) (2011) | AASM | 1 | AI saw it only in search results |
| [Respiratory Management of Patients With Neuromuscular Weakness: An American College of Chest Physicians Clinical Practice Guideline and Expert Panel Report](https://doi.org/10.1016/j.chest.2023.03.011) (2023) | CHEST | 1 | AI read the summary |
| [Savara Informed That FDA Will Not Take Action on the Molgramostim BLA by the PDUFA Date](https://www.drugs.com/nda/molbreevi_261120.html) (2026) | Drugs.com (company notice) | 1 | AI saw it only in search results |
| [Screening for Lung Cancer: US Preventive Services Task Force Recommendation Statement](https://doi.org/10.1001/jama.2021.1117) (2021) | USPSTF | 1 | AI read the summary |
| [Screening for lung cancer: 2023 guideline update from the American Cancer Society](https://doi.org/10.3322/caac.21811) (2024) | ACS | 1 | AI read the summary |
| [Society of Anesthesia and Sleep Medicine and the Society for Obstetric Anesthesia and Perinatology Consensus Guideline on the Screening, Diagnosis, and Treatment of Obstructive Sleep Apnea in Pregnancy](https://doi.org/10.1097/aog.0000000000005261) (2023) | SASM/SOAP | 1 | AI read the summary |
| [Society of Interventional Radiology Consensus Guidelines for the Periprocedural Management of Thrombotic and Bleeding Risk in Patients Undergoing Percutaneous Image-Guided Interventions-Part II: Recommendations: Endorsed by the Canadian Association for Interventional Radiology and the Cardiovascular and Interventional Radiological Society of Europe](https://doi.org/10.1016/j.jvir.2019.04.017) (2019) | SIR | 1 | AI saw it only in search results |
| [The American Association for Thoracic Surgery (AATS) 2023 Expert Consensus Document: Staging and multidisciplinary management of patients with early-stage non-small cell lung cancer](https://doi.org/10.1016/j.jtcvs.2023.04.039) (2023) | AATS | 1 | AI read the summary |
| [The American Association for Thoracic Surgery consensus guidelines for the management of empyema](https://doi.org/10.1016/j.jtcvs.2017.01.030) (2017) | AATS | 1 | AI saw it only in search results |
| [The Diagnosis of Primary Ciliary Dyskinesia: Putting The European Respiratory/American Thoracic Guideline Into Practice](https://doi.org/10.1002/ppul.71577) (2026) | ERS/ATS | 1 | AI read the summary |
| [The Impact of a Home Respiratory Therapist to Reduce 30-Day Readmission Rates for Exacerbation of COPD.](https://doi.org/10.4187/respcare.08125) (2022) | Respiratory Care authors | 1 | AI read the summary |
| [Treatment of Unexplained Chronic Cough CHEST Guideline and Expert Panel Report](https://journal.chestnet.org/article/S0012-3692%2815%2900038-0/pdf) | CHEST | 1 | AI saw it only in search results |
| [Use of direct oral anticoagulants in patients with obesity for treatment and prevention of venous thromboembolism: Updated communication from the ISTH SSC Subcommittee on Control of Anticoagulation](https://doi.org/10.1111/jth.15358) (2021) | ISTH | 1 | AI read the summary |
| [Validation of the DECAF score to predict hospital mortality in acute exacerbations of COPD.](https://doi.org/10.1136/thoraxjnl-2015-207775) (2016) | Thorax authors | 1 | AI read the summary |
| [Ventilator Recall: Philips Respironics Removes Certain DreamStation Devices Due to Programming Errors That Can Result in Failed Therapy Modes](https://www.fda.gov/medical-devices/medical-device-recalls/ventilator-recall-philips-respironics-removes-certain-dreamstation-devices-due-programming-errors) (2025) | FDA | 1 | AI saw it only in search results |

</details>

## Shared with other specialties

These decisions come up here too. Each is kept once, on the page of the specialty that usually makes it.

- Add catheter or clot-dissolving treatment to anticoagulation for a lung clot with right heart strain? ([Cardiology](cardiology.md))
- Go on to right heart catheterization when an echocardiogram suggests raised lung artery pressure? ([Cardiology](cardiology.md))
- How to treat a moving clot in the right heart with lung clots? ([Cardiology](cardiology.md))
- Give corticosteroids for severe community-acquired pneumonia needing ICU? ([Critical care](critical-care.md))
- Give full-dose clot-dissolving drug in pulmonary embolism with low blood pressure? ([Critical care](critical-care.md))
- Intubate or keep trying other support when a patient with severe asthma is tiring? ([Emergency medicine](emergency-medicine.md))
- Observe, aspirate or drain a first spontaneous pneumothorax in a stable patient? ([Emergency medicine](emergency-medicine.md))
- Send home on an oral anticoagulant or admit? ([Emergency medicine](emergency-medicine.md))
- Start noninvasive ventilation or adjust controlled oxygen first when carbon dioxide is high? ([Emergency medicine](emergency-medicine.md))
- Treat at home, on the ward or in ICU? ([Emergency medicine](emergency-medicine.md))
- Stop pneumonia antibiotics at day 3 to 5 or continue the course? ([Infectious disease](infectious-disease.md))
- Follow up, refer or ignore an incidental lung nodule on a scan done for another reason? ([Primary care and prevention](primary-care-and-prevention.md))
- Start one or two long-acting inhalers for newly confirmed COPD? ([Primary care and prevention](primary-care-and-prevention.md))
- Test at work before moving a worker with suspected job-caused asthma? ([Public health, travel and occupational medicine](public-health-travel-and-occupational-medicine.md))
- Is a 6 to 15 mm nodule found by chance in an adult suspicious enough to go beyond repeat CT? ([Radiology](radiology.md))
- Send home a patient with a small, stable collapsed lung after a lung biopsy? ([Radiology](radiology.md))
