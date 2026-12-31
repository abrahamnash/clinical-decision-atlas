# Pulmonology and sleep

[← Cardiology](cardiology.md) · [All specialties](../README.md#explore-the-37-specialties) · [Gastroenterology and liver →](gastroenterology-and-liver.md)

[Who is working on this: hospitals, code and data](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/landscape/specialties/pulmonology-and-sleep.md)

**63 decisions across 23 clinical problems.** Open a problem to see its decisions, in order of care.

🟦 AI acts, clinician audits: 0 · 🟡 AI suggests, clinician confirms: 29 · 🔺 Clinician decides: 34

> Drafted and checked by AI agents. No clinician has reviewed this page. Don't use it for patient care.

<details>
<summary><b>Advanced emphysema</b> (2)</summary>

**🔺 Accept CT fissure analysis to pick the target lobe for valves, or measure collateral airflow?**

- *When:* Judge risk and stage
- *Options:* Proceed on CT analysis / Add catheter measurement of collateral airflow / Choose a different lobe / Do not place valves
- *It depends on:* fissure completeness score, lobar emphysema destruction, lobar volumes, CT slice thickness and quality, planned target lobe, sedation risk
- *AI today:* Authorized product, such as Thirona LungQ
- *Guidance to check:* FDA: endobronchial valve label
- <sub>`pulmon-055`, draft</sub>

**🔺 Refer severe emphysema for endobronchial valves or lung volume reduction surgery?**

- *When:* Choose treatment
- *Options:* Endobronchial valves / Volume reduction surgery / Transplant evaluation / Continue medical care
- *It depends on:* residual volume, emphysema distribution, fissure completeness, diffusing capacity, walk distance, pulmonary rehabilitation completed
- *AI today:* Early research
- *Guidance to check:* VA/DoD: COPD; CMS: lung volume reduction surgery
- <sub>`pulmon-001`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Asthma</b> (7)</summary>

**🔺 Admit an adult whose asthma attack has only partly improved after initial emergency treatment?**

- *When:* Triage
- *Options:* Discharge with steroids and early review / Extended observation / Admit to ward / Admit to ICU
- *It depends on:* peak flow or FEV1 after treatment, oxygen saturation, work of breathing, prior intubation, time since last steroid course, home support
- *AI today:* Early research
- *Guidance to check:* NHLBI: asthma management
- <sub>`pulmon-002`, reviewed by an AI specialist</sub>

**🟡 Order a bronchoprovocation test when asthma is suspected but spirometry is normal?**

- *When:* Choose tests
- *Options:* Methacholine or exercise challenge / Trial of inhaled steroid with repeat spirometry / Home peak flow diary / Look for another diagnosis
- *It depends on:* symptom pattern, bronchodilator response, exhaled nitric oxide, current inhaled steroid use, baseline lung function, pregnancy
- *AI today:* Early research
- *Guidance to check:* ATS: methacholine challenge testing; NHLBI: asthma management
- <sub>`pulmon-003`, reviewed by an AI specialist</sub>

**🟡 Start daily controller therapy in a preschool child with recurrent viral wheeze?**

- *When:* Diagnose
- *Options:* Daily inhaled steroid / Short inhaled steroid course at onset of colds / Reliever only and observe / Refer to a specialist
- *It depends on:* age, episodes per year, symptoms between colds, eczema or parental asthma, hospital or steroid courses, response to prior trial
- *AI today:* Validated tools
- *Guidance to check:* NHLBI: asthma management; CTS: preschool asthma
- <sub>`pulmon-004`, reviewed by an AI specialist</sub>

**🟡 Step up to a single steroid-formoterol inhaler for both maintenance and relief?**

- *When:* Choose treatment
- *Options:* Switch to single maintenance and reliever inhaler / Raise the daily inhaled steroid / Add a long-acting muscarinic antagonist / Fix adherence first
- *It depends on:* current controller, reliever use, exacerbations in past year, inhaler technique, age, insurance coverage
- *AI today:* Validated tools
- *Guidance to check:* NHLBI: asthma management
- <sub>`pulmon-005`, reviewed by an AI specialist</sub>

**🟡 Start a biologic for severe asthma, and which target should it hit?**

- *When:* Choose treatment
- *Options:* Anti-IgE / Anti-IL-5 pathway / Anti-IL-4 receptor / Anti-TSLP
- *It depends on:* blood eosinophils, IgE and allergen sensitization, exhaled nitric oxide, exacerbations, oral steroid dependence, nasal polyps or eczema
- *AI today:* Early research
- *Guidance to check:* ATS: severe asthma
- <sub>`pulmon-006`, reviewed by an AI specialist</sub>

**🟡 Step down controller treatment in well-controlled asthma?**

- *When:* Monitor
- *Options:* Reduce inhaled steroid dose / Stop the add-on drug / Keep current treatment
- *It depends on:* months of control, lung function, past severe attacks, current dose, upcoming allergy season or pregnancy, patient preference
- *AI today:* Early research
- *Guidance to check:* NHLBI: asthma management
- <sub>`pulmon-007`, reviewed by an AI specialist</sub>

**🟡 Continue the pre-pregnancy asthma controller once pregnancy is confirmed?**

- *When:* Monitor
- *Options:* Continue unchanged / Switch to a better-studied inhaled drug / Step up treatment / Refer for joint obstetric care
- *It depends on:* current drug, asthma control, attacks in past year, trimester, patient concerns, biologic use
- *AI today:* Early research
- *Guidance to check:* ACOG: asthma in pregnancy; NHLBI: asthma in pregnancy
- <sub>`pulmon-008`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Bronchiectasis</b> (1)</summary>

**🟡 Add brensocatib or a long-term macrolide for bronchiectasis with repeated flare-ups?**

- *When:* Choose treatment
- *Options:* Start brensocatib / Start long-term macrolide / Add inhaled antibiotic / Optimize airway clearance first
- *It depends on:* exacerbations in past year, sputum cultures including Pseudomonas, mycobacterial culture result, QT interval and hearing, airway clearance routine, age
- *AI today:* Early research
- *Guidance to check:* FDA: brensocatib label
- <sub>`pulmon-009`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Central sleep apnea</b> (1)</summary>

**🔺 Use adaptive servo-ventilation for central sleep apnea in a patient with heart failure?**

- *When:* Choose treatment
- *Options:* Optimize heart failure treatment first / CPAP trial / Adaptive servo-ventilation / Nighttime oxygen
- *It depends on:* ejection fraction, share of events that are central, heart failure treatment optimized, opioid use, CPAP response, symptoms
- *AI today:* Early research
- *Guidance to check:* AASM: central sleep apnea
- <sub>`pulmon-056`, draft</sub>

</details>

<details>
<summary><b>Chronic cough</b> (1)</summary>

**🟡 Investigate further or treat empirically an adult with chronic cough and a normal chest X-ray?**

- *When:* Choose tests
- *Options:* Stop ACE inhibitor and review / Sequential trials for asthma, nasal disease and reflux / CT chest or bronchoscopy / Speech therapy or neuromodulator
- *It depends on:* cough duration, ACE inhibitor use, smoking, blood in sputum or weight loss, reflux or nasal symptoms, spirometry result
- *AI today:* Early research
- *Guidance to check:* CHEST: chronic cough
- <sub>`pulmon-057`, draft</sub>

</details>

<details>
<summary><b>Chronic respiratory failure</b> (2)</summary>

**🟡 Start home noninvasive ventilation for COPD with persistently high carbon dioxide?**

- *When:* Choose treatment
- *Options:* Start home noninvasive ventilation / Recheck blood gas in a few weeks / Sleep study first / Oxygen alone
- *It depends on:* daytime carbon dioxide level, weeks since last flare-up, sleep apnea present, admissions in past year, ability to use a mask, home support
- *AI today:* Early research
- *Guidance to check:* ATS: home noninvasive ventilation in COPD
- <sub>`pulmon-010`, reviewed by an AI specialist</sub>

**🔺 Start nighttime ventilation in motor neuron disease or other neuromuscular weakness?**

- *When:* Choose treatment
- *Options:* Start noninvasive ventilation / Add cough-assist device / Repeat testing sooner / Discuss tracheostomy or comfort-focused care
- *It depends on:* vital capacity trend, cough strength, nighttime carbon dioxide or oxygen, morning headache or breathlessness lying flat, swallowing, patient goals
- *AI today:* Early research
- *Guidance to check:* CHEST: respiratory management of neuromuscular weakness
- <sub>`pulmon-058`, draft</sub>

</details>

<details>
<summary><b>COPD</b> (7)</summary>

**🟡 Test for alpha-1 antitrypsin deficiency in a patient with airflow obstruction?**

- *When:* Choose tests
- *Options:* Measure level and genotype / Measure level only / Do not test
- *It depends on:* never tested before, age at onset, family history, lower-lobe emphysema, unexplained liver disease, smoking history
- *AI today:* Early research
- *Guidance to check:* Alpha-1 Foundation: alpha-1 antitrypsin deficiency; CTS: alpha-1 antitrypsin deficiency
- <sub>`pulmon-011`, reviewed by an AI specialist</sub>

**🟡 Label a patient as having COPD when airflow obstruction is borderline or varies between tests?**

- *When:* Diagnose
- *Options:* Diagnose COPD / Repeat spirometry later / Test for asthma / Watch as at-risk without diagnosis
- *It depends on:* post-bronchodilator ratio, lower limit of normal for age, smoking or exposure history, symptoms, emphysema on CT, asthma features
- *AI today:* Validated tools
- *Guidance to check:* VA/DoD: COPD; ATS: spirometry interpretation
- <sub>`pulmon-012`, reviewed by an AI specialist</sub>

**🟡 Add an inhaled steroid to dual bronchodilators in COPD with repeated flare-ups?**

- *When:* Choose treatment
- *Options:* Add inhaled steroid / Continue dual bronchodilators / Add azithromycin or roflumilast
- *It depends on:* exacerbations in past year, blood eosinophils, prior pneumonia, asthma features, age and frailty, mycobacterial infection
- *AI today:* Early research
- *Guidance to check:* ATS: COPD pharmacologic management; VA/DoD: COPD
- <sub>`pulmon-013`, reviewed by an AI specialist</sub>

**🟡 Give antibiotics for a COPD flare-up treated outside hospital?**

- *When:* Choose treatment
- *Options:* Steroid and bronchodilator without antibiotic / Add antibiotic / Delayed prescription with review
- *It depends on:* sputum color and volume, breathlessness, severity of COPD, chest X-ray, recent antibiotic use, drug interactions
- *AI today:* Validated tools
- *Guidance to check:* VA/DoD: COPD
- <sub>`pulmon-014`, reviewed by an AI specialist</sub>

**🟡 Add a biologic when COPD flare-ups continue on triple inhaled therapy?**

- *When:* Choose treatment
- *Options:* Add dupilumab / Add mepolizumab / Add azithromycin or roflumilast / Continue triple therapy and fix adherence
- *It depends on:* blood eosinophils, flare-ups in past year, FEV1 percent predicted, current inhaled regimen and technique, asthma features or chronic bronchitis, current smoking
- *AI today:* Early research
- *Guidance to check:* GOLD: COPD follow-up treatment; FDA: dupilumab and mepolizumab labels
- <sub>`pulmon-015`, reviewed by an AI specialist</sub>

**🟡 Prescribe long-term home oxygen after a COPD hospital stay, or retest once stable?**

- *When:* Dose and deliver
- *Options:* Prescribe continuous oxygen / Short-term oxygen with retest date / Ambulatory oxygen only / No oxygen
- *It depends on:* resting oxygen level on room air, weeks since flare-up, cor pulmonale or high red cell count, exertional drop, current smoking and fire risk
- *AI today:* Validated tools
- *Guidance to check:* ATS: home oxygen therapy; CMS: home oxygen coverage
- <sub>`pulmon-016`, reviewed by an AI specialist</sub>

**🔺 Start palliative care and advance care planning in very severe COPD?**

- *When:* Hand over and follow up
- *Options:* Early palliative referral / Goals conversation by the usual team / Revisit at next review
- *It depends on:* breathlessness at rest, recent admissions, prior ventilation, weight loss, patient goals, caregiver strain
- *AI today:* Human judgment
- *Guidance to check:* ATS: palliative care in serious respiratory illness
- <sub>`pulmon-017`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Cystic fibrosis</b> (2)</summary>

**🟡 Start a CFTR modulator, and which one, for this patient's gene variants?**

- *When:* Choose treatment
- *Options:* Start triple-combination modulator / Start another modulator / Defer until tests or drug changes done / Not eligible
- *It depends on:* gene variants, age, liver tests, interacting drugs, mood history, pregnancy
- *AI today:* Validated tools
- *Guidance to check:* Cystic Fibrosis Foundation: CFTR modulator therapy; FDA: CFTR modulator labeling
- <sub>`pulmon-018`, reviewed by an AI specialist</sub>

**🔺 Treat a cystic fibrosis flare-up at home or admit for IV antibiotics?**

- *When:* Choose treatment
- *Options:* Oral antibiotics / Home IV antibiotics / Hospital IV antibiotics
- *It depends on:* drop in FEV1, oxygen saturation, past airway cultures, failed oral course, kidney function, home support
- *AI today:* Early research
- *Guidance to check:* Cystic Fibrosis Foundation: pulmonary exacerbations
- <sub>`pulmon-019`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Hemoptysis</b> (1)</summary>

**🔺 Go straight to airway control and embolization in a patient coughing up large amounts of blood?**

- *When:* Triage
- *Options:* CT angiogram first / Intubate and bronchoscopy / Bronchial artery embolization / Reverse anticoagulation and observe
- *It depends on:* rate of bleeding, oxygenation, known bleeding side, anticoagulant use, kidney function, underlying lung disease
- *AI today:* Early research
- *Guidance to check:* ACR: hemoptysis
- <sub>`pulmon-020`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Insomnia</b> (1)</summary>

**🟡 Prescribe a sleeping pill for chronic insomnia, or cognitive behavioral therapy alone?**

- *When:* Choose treatment
- *Options:* Behavioral therapy alone / Add short-term drug / Treat underlying disorder first / Taper existing sedative
- *It depends on:* age and falls risk, prior therapy trial, opioid or alcohol use, untreated sleep apnea, depression, work safety
- *AI today:* Validated tools
- *Guidance to check:* VA/DoD: insomnia and obstructive sleep apnea; AASM: chronic insomnia
- <sub>`pulmon-021`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Interstitial lung disease</b> (7)</summary>

**🔺 Diagnose idiopathic pulmonary fibrosis from CT and history without a lung biopsy?**

- *When:* Diagnose
- *Options:* Team diagnosis without biopsy / Cryobiopsy / Surgical biopsy / Lavage and exposure work-up
- *It depends on:* CT pattern, age, smoking history, autoimmune tests, mold or bird exposure, drug history
- *AI today:* Authorized product, such as Imvaria Fibresolve
- *Guidance to check:* ATS: idiopathic pulmonary fibrosis
- <sub>`pulmon-022`, reviewed by an AI specialist</sub>

**🔺 Diagnose hypersensitivity pneumonitis and advise removing the exposure without a biopsy?**

- *When:* Diagnose
- *Options:* Team diagnosis and exposure removal / Lavage first / Cryobiopsy or surgical biopsy / Steroid trial with reassessment
- *It depends on:* identified exposure, CT pattern with air trapping, lavage lymphocyte count, fibrosis present, antibody tests, response to avoidance
- *AI today:* Early research
- *Guidance to check:* ATS: hypersensitivity pneumonitis
- <sub>`pulmon-023`, reviewed by an AI specialist</sub>

**🔺 Is sudden worsening an acute flare of fibrosis, infection, heart failure or a clot?**

- *When:* Diagnose
- *Options:* Treat infection and test broadly / CT angiogram / High-dose steroid trial / Goals of care discussion
- *It depends on:* days of worsening, new ground-glass change on CT, fever and cultures, natriuretic peptide, clot risk, new drugs
- *AI today:* Early research
- *Guidance to check:* ATS: idiopathic pulmonary fibrosis
- <sub>`pulmon-024`, reviewed by an AI specialist</sub>

**🔺 Stop amiodarone, methotrexate or immunotherapy when new lung infiltrates appear?**

- *When:* Diagnose
- *Options:* Stop drug and test / Stop drug and give steroid / Continue while testing / Bronchoscopy first
- *It depends on:* drug and duration, timing of symptoms, CT pattern, infection tests, oxygen need, alternatives for the original disease
- *AI today:* Early research
- *Guidance to check:* ASCO: immune-related adverse events; FDA: amiodarone label
- <sub>`pulmon-025`, reviewed by an AI specialist</sub>

**🔺 Start an antifibrotic, an immunosuppressant or both in progressive lung fibrosis?**

- *When:* Choose treatment
- *Options:* Antifibrotic / Immunosuppressant / Both / Monitor closely
- *It depends on:* underlying diagnosis, decline in lung capacity, CT pattern, autoimmune disease, liver tests, bleeding risk
- *AI today:* Early research
- *Guidance to check:* ATS: progressive pulmonary fibrosis; ACR (rheumatology): interstitial lung disease in rheumatic disease
- <sub>`pulmon-026`, reviewed by an AI specialist</sub>

**🟡 Which antifibrotic first for pulmonary fibrosis: nintedanib, pirfenidone or nerandomilast?**

- *When:* Choose treatment
- *Options:* Nintedanib / Pirfenidone / Nerandomilast / Nerandomilast added to current antifibrotic
- *It depends on:* underlying diagnosis, liver tests, anticoagulant use and bleeding risk, diarrhea or weight loss, interacting drugs, current antifibrotic use
- *AI today:* Early research
- *Guidance to check:* ATS: idiopathic pulmonary fibrosis; FDA: nerandomilast label
- <sub>`pulmon-027`, reviewed by an AI specialist</sub>

**🔺 Refer for lung transplant evaluation now in advancing pulmonary fibrosis?**

- *When:* Hand over and follow up
- *Options:* Refer now / Optimize weight and fitness then refer / Palliative care without transplant
- *It depends on:* lung capacity and diffusing capacity trend, oxygen need, age, frailty, other illnesses, patient goals
- *AI today:* Validated tools
- *Guidance to check:* ISHLT: lung transplant candidate selection; ATS: idiopathic pulmonary fibrosis
- <sub>`pulmon-028`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Lung nodule</b> (2)</summary>

**🟡 Offer yearly low-dose CT screening to a person who smokes or used to smoke?**

- *When:* Prevent and screen
- *Options:* Shared decision then screen / Do not screen / Diagnostic CT for symptoms
- *It depends on:* age, pack-years, years since quitting, life expectancy, willingness to have surgery, symptoms
- *AI today:* Validated tools
- *Guidance to check:* USPSTF: lung cancer screening; CMS: lung cancer screening
- <sub>`pulmon-029`, reviewed by an AI specialist</sub>

**🔺 Which biopsy route for a suspicious peripheral lung nodule?**

- *When:* Choose tests
- *Options:* Robotic or navigational bronchoscopy / CT-guided needle biopsy / Surgical resection / Lymph node sampling first
- *It depends on:* location, airway leading to nodule, emphysema around path, lymph node enlargement, bleeding risk, surgical fitness
- *AI today:* Early research
- *Guidance to check:* CHEST: pulmonary nodule evaluation
- <sub>`pulmon-030`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Narcolepsy</b> (2)</summary>

**🟡 Order an overnight sleep study with daytime nap testing for suspected narcolepsy?**

- *When:* Choose tests
- *Options:* Overnight study with nap test / Treat sleep loss or apnea first / Stop interfering drugs then test / Specialist referral
- *It depends on:* cataplexy, sleep hours and shift work, untreated sleep apnea, antidepressant use, age at onset, sedating drugs
- *AI today:* Early research
- *Guidance to check:* AASM: central disorders of hypersomnolence
- <sub>`pulmon-031`, reviewed by an AI specialist</sub>

**🟡 Which drug for narcolepsy with cataplexy: an orexin agonist, an oxybate or a wake-promoting drug?**

- *When:* Choose treatment
- *Options:* Orexin agonist / Oxybate / Pitolisant or solriamfetol / Modafinil with separate cataplexy drug
- *It depends on:* cataplexy frequency, sleepiness severity, blood pressure and heart disease, pregnancy potential, substance use and other sedatives, insomnia
- *AI today:* Early research
- *Guidance to check:* AASM: central disorders of hypersomnolence; FDA: oveporexton label
- <sub>`pulmon-059`, draft</sub>

</details>

<details>
<summary><b>Nontuberculous mycobacterial lung disease</b> (1)</summary>

**🔺 Start treatment for Mycobacterium avium complex lung disease, or watch with repeat cultures?**

- *When:* Choose treatment
- *Options:* Watch with repeat cultures and CT / Start three-drug regimen / Add inhaled or IV amikacin / Refer for surgical opinion
- *It depends on:* number of positive cultures, cavities on CT, symptoms and weight loss, smear positivity, drug tolerance and interactions, patient goals
- *AI today:* Early research
- *Guidance to check:* ATS/IDSA: nontuberculous mycobacterial pulmonary disease
- <sub>`pulmon-060`, draft</sub>

</details>

<details>
<summary><b>Obesity hypoventilation</b> (1)</summary>

**🔺 Send a patient with obesity and high carbon dioxide home on CPAP or noninvasive ventilation?**

- *When:* Choose treatment
- *Options:* CPAP / Noninvasive ventilation / Discharge on ventilation with later sleep study / Weight-loss referral added
- *It depends on:* daytime carbon dioxide level, serum bicarbonate, apnea severity, recent acute respiratory failure, sleep study access, response to CPAP
- *AI today:* Early research
- *Guidance to check:* ATS: obesity hypoventilation syndrome
- <sub>`pulmon-032`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Obstructive sleep apnea</b> (5)</summary>

**🟡 Use a home sleep test or an overnight lab study for suspected sleep apnea?**

- *When:* Choose tests
- *Options:* Home sleep test / Lab sleep study / No test yet
- *It depends on:* pretest probability, heart failure or stroke, opioid use, neuromuscular disease, suspected central apnea, severe insomnia
- *AI today:* Validated tools
- *Guidance to check:* AASM: diagnostic testing for obstructive sleep apnea
- <sub>`pulmon-033`, reviewed by an AI specialist</sub>

**🟡 Accept automated sleep study scoring, or rescore by hand and repeat the study?**

- *When:* Diagnose
- *Options:* Accept after clinician review / Rescore by hand / Repeat in the lab
- *It depends on:* recorded sleep hours, signal quality, event index near a cutoff, central events, symptoms, scoring rule used
- *AI today:* Authorized product, such as EnsoData EnsoSleep
- *Guidance to check:* AASM: scoring of sleep and associated events
- <sub>`pulmon-034`, reviewed by an AI specialist</sub>

**🔺 Offer an oral device, weight-loss drug or nerve stimulator when CPAP is not tolerated?**

- *When:* Choose treatment
- *Options:* Mask and pressure troubleshooting / Oral appliance / Weight-loss drug / Surgical or nerve stimulator referral
- *It depends on:* apnea severity, body mass index, months and causes of CPAP trouble, teeth and jaw health, collapse pattern, preference
- *AI today:* Early research
- *Guidance to check:* AASM: treatment of obstructive sleep apnea; FDA: tirzepatide label
- <sub>`pulmon-035`, reviewed by an AI specialist</sub>

**🔺 Refer a snoring child with large tonsils for surgery or watch first?**

- *When:* Choose treatment
- *Options:* Adenotonsillectomy referral / Watchful waiting / Nasal steroid trial / Sleep study first
- *It depends on:* sleep study severity, age, obesity, Down syndrome or facial difference, daytime behavior, nasal allergy
- *AI today:* Early research
- *Guidance to check:* AAP: childhood obstructive sleep apnea; AAO-HNS: tonsillectomy in children
- <sub>`pulmon-036`, reviewed by an AI specialist</sub>

**🔺 Advise a sleepy patient to stop driving, or report to the licensing authority?**

- *When:* Hand over and follow up
- *Options:* Advise no driving until treated / Clear with adherence proof / Report to authority
- *It depends on:* sleepiness level, recent crash or near miss, commercial license, treatment adherence, state or provincial law, insight
- *AI today:* Human judgment
- *Guidance to check:* ATS: sleep apnea and driving risk; FMCSA: medical examiner guidance
- <sub>`pulmon-037`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Pleural effusion</b> (3)</summary>

**🟡 Tap a new pleural effusion, or treat the likely cause first?**

- *When:* Choose tests
- *Options:* Diuretic trial and recheck / Ultrasound-guided tap / CT chest first
- *It depends on:* one or both sides, heart failure signs, fever, effusion depth on ultrasound, cancer history, anticoagulant use
- *AI today:* Early research
- *Guidance to check:* Local policy
- <sub>`pulmon-038`, reviewed by an AI specialist</sub>

**🔺 Insert a chest tube for an effusion next to pneumonia?**

- *When:* Choose treatment
- *Options:* Antibiotics alone with repeat imaging / Small-bore chest tube / Tube plus enzyme therapy / Surgical referral
- *It depends on:* pleural fluid pH, glucose, pus or positive Gram stain, loculation, effusion size, sepsis
- *AI today:* Validated tools
- *Guidance to check:* AATS: empyema
- <sub>`pulmon-039`, reviewed by an AI specialist</sub>

**🔺 Choose an indwelling catheter or pleurodesis for a recurrent malignant effusion?**

- *When:* Choose treatment
- *Options:* Repeat drainage / Indwelling catheter / Talc pleurodesis / Both
- *It depends on:* relief after drainage, lung re-expansion, expected survival, home support, prior procedures, patient preference
- *AI today:* Validated tools
- *Guidance to check:* ATS/STS/STR: malignant pleural effusion
- <sub>`pulmon-040`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Pneumonia</b> (5)</summary>

**🔺 Admit a child with suspected pneumonia, or treat at home?**

- *When:* Triage
- *Options:* Home without antibiotic / Home with oral antibiotic / Admit / Admit to pediatric ICU
- *It depends on:* age in months, oxygen saturation, work of breathing, hydration, caregiver reliability, vaccination status
- *AI today:* Early research
- *Guidance to check:* PIDS/IDSA: pediatric community-acquired pneumonia
- <sub>`pulmon-041`, reviewed by an AI specialist</sub>

**🔺 Isolate a patient with an upper-lobe infiltrate for possible tuberculosis?**

- *When:* Triage
- *Options:* Airborne isolation and sputum tests / Sputum tests without isolation / Treat as routine pneumonia
- *It depends on:* cough duration, weight loss or night sweats, birthplace or exposure, immune status, cavitation, prior tuberculosis
- *AI today:* Validated tools
- *Guidance to check:* CDC: tuberculosis infection control; ATS/CDC/IDSA: tuberculosis diagnosis
- <sub>`pulmon-042`, reviewed by an AI specialist</sub>

**🟡 Cover MRSA or Pseudomonas in a patient admitted with community-acquired pneumonia?**

- *When:* Choose treatment
- *Options:* Standard regimen / Broaden after taking cultures / Broaden then narrow on negative tests
- *It depends on:* prior respiratory cultures, recent hospital stay with IV antibiotics, severity, nasal MRSA screen, local resistance, structural lung disease
- *AI today:* Validated tools
- *Guidance to check:* ATS/IDSA: community-acquired pneumonia
- <sub>`pulmon-043`, reviewed by an AI specialist</sub>

**🟡 Give antibiotics to an adult with pneumonia whose respiratory virus test is positive?**

- *When:* Choose treatment
- *Options:* Antibiotics plus antiviral where indicated / Antiviral or supportive care without antibiotics / Start antibiotics and stop early if cultures negative
- *It depends on:* inpatient or outpatient, severity, chronic lung disease or immune suppression, procalcitonin, X-ray pattern, sputum or blood culture
- *AI today:* Early research
- *Guidance to check:* ATS: community-acquired pneumonia
- <sub>`pulmon-061`, draft</sub>

**🔺 Investigate further when pneumonia has not improved after several days of treatment?**

- *When:* Monitor
- *Options:* Continue and observe / CT chest and pleural ultrasound / Bronchoscopy / Change antibiotics
- *It depends on:* fever trend, oxygen need, organism and sensitivities, repeat X-ray, immune status, smoking history
- *AI today:* Early research
- *Guidance to check:* ATS/IDSA: community-acquired pneumonia
- <sub>`pulmon-044`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Pneumothorax</b> (1)</summary>

**🔺 Act on a possible pneumothorax flagged on a portable chest X-ray before the formal read?**

- *When:* Triage
- *Options:* Immediate bedside review / Bedside ultrasound / Repeat X-ray or CT / Decompress if unstable
- *It depends on:* software flag, breathlessness, blood pressure, ventilator use, recent line or procedure, skin fold artifact
- *AI today:* Authorized product, such as GE HealthCare Critical Care Suite
- *Guidance to check:* ACR: chest radiography
- <sub>`pulmon-045`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Pulmonary embolism</b> (6)</summary>

**🔺 Start anticoagulation before the scan when pulmonary embolism is suspected?**

- *When:* Triage
- *Options:* Anticoagulate now / Wait for scan / Prioritize an immediate scan
- *It depends on:* clinical probability, expected scan delay, bleeding risk, hemodynamics, kidney function, planned procedures
- *AI today:* Early research
- *Guidance to check:* AHA/ACC: acute pulmonary embolism; CHEST: antithrombotic therapy for VTE
- <sub>`pulmon-046`, reviewed by an AI specialist</sub>

**🔺 Which scan first when pulmonary embolism is suspected in pregnancy?**

- *When:* Choose tests
- *Options:* Leg ultrasound first / Lung perfusion scan / CT pulmonary angiogram
- *It depends on:* leg symptoms, chest X-ray result, hemodynamic stability, D-dimer with clinical criteria, local scan availability, patient preference
- *AI today:* Validated tools
- *Guidance to check:* ATS: suspected pulmonary embolism in pregnancy; ASH: venous thromboembolism in pregnancy
- *Also faced in:* [Radiology](radiology.md)
- <sub>`pulmon-047`, reviewed by an AI specialist</sub>

**🔺 Rule out pulmonary embolism without imaging in a low-to-moderate risk patient?**

- *When:* Judge risk and stage
- *Options:* Stop without a D-dimer / Order D-dimer / Order CT pulmonary angiogram
- *It depends on:* clinical probability score, D-dimer, age, pregnancy, symptom duration, active cancer
- *AI today:* Validated tools
- *Guidance to check:* ACEP: acute venous thromboembolic disease; AHA/ACC: acute pulmonary embolism
- <sub>`pulmon-048`, reviewed by an AI specialist</sub>

**🔺 Escalate beyond anticoagulation for a normotensive pulmonary embolism with right heart strain?**

- *When:* Choose treatment
- *Options:* Anticoagulation alone with close monitoring / Catheter-directed treatment / Systemic thrombolysis if deteriorating
- *It depends on:* clinical severity category, troponin and natriuretic peptide, right-to-left ventricle size ratio, heart rate and oxygen trend, lactate, bleeding risk
- *AI today:* Validated tools
- *Guidance to check:* AHA/ACC: acute pulmonary embolism
- *Also faced in:* [Cardiology](cardiology.md), [Hematology and transfusion](hematology-and-transfusion.md)
- <sub>`pulmon-049`, reviewed by an AI specialist</sub>

**🔺 Treat an isolated subsegmental pulmonary embolism or watch without anticoagulation?**

- *When:* Choose treatment
- *Options:* Anticoagulate / Surveillance with repeat leg ultrasound / Repeat or second read of scan
- *It depends on:* image certainty, single or multiple clots, leg ultrasound, active cancer, symptoms, bleeding risk
- *AI today:* Early research
- *Guidance to check:* CHEST: antithrombotic therapy for VTE; ASH: treatment of venous thromboembolism
- <sub>`pulmon-050`, reviewed by an AI specialist</sub>

**🟡 Continue anticoagulation beyond the first treatment phase after pulmonary embolism?**

- *When:* Monitor
- *Options:* Stop / Continue at full dose / Continue at reduced dose
- *It depends on:* provoked or unprovoked, bleeding risk, sex, prior clots, persistent risk factor, patient preference
- *AI today:* Validated tools
- *Guidance to check:* CHEST: antithrombotic therapy for VTE; AHA/ACC: acute pulmonary embolism
- <sub>`pulmon-051`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Pulmonary hypertension</b> (3)</summary>

**🟡 Look for chronic clot disease when breathlessness persists after pulmonary embolism?**

- *When:* Choose tests
- *Options:* Lung perfusion scan / Echo first / Exercise test / Reassure and rehabilitate
- *It depends on:* months of anticoagulation, exercise limits, echo result, natriuretic peptide, size of original clot, prior clots
- *AI today:* Validated tools
- *Guidance to check:* AHA/ACC: acute pulmonary embolism
- <sub>`pulmon-052`, reviewed by an AI specialist</sub>

**🔺 Add sotatercept or an infused prostacyclin when pulmonary arterial hypertension is not at low risk?**

- *When:* Choose treatment
- *Options:* Two-drug oral combination / Add sotatercept / Add infused prostacyclin / Transplant referral
- *It depends on:* risk category, functional class, current oral drugs, platelet count and hemoglobin, pregnancy potential, ability to manage a pump
- *AI today:* Validated tools
- *Guidance to check:* CHEST: pulmonary arterial hypertension therapy; FDA: sotatercept label
- <sub>`pulmon-053`, reviewed by an AI specialist</sub>

**🔺 Refer chronic clot pulmonary hypertension for surgery, balloon angioplasty or drug treatment?**

- *When:* Choose treatment
- *Options:* Surgical endarterectomy / Balloon pulmonary angioplasty / Riociguat / Anticoagulation and follow-up only
- *It depends on:* clot location proximal or distal, pulmonary vascular resistance, right heart function, other illnesses, expert center review, patient preference
- *AI today:* Early research
- *Guidance to check:* AHA/ACC: acute pulmonary embolism; FDA: riociguat label
- <sub>`pulmon-062`, draft</sub>

</details>

<details>
<summary><b>Restless legs syndrome</b> (1)</summary>

**🟡 Start iron, a gabapentinoid or a dopamine agonist for restless legs syndrome?**

- *When:* Choose treatment
- *Options:* Iron replacement / Gabapentinoid / Slow taper of dopamine agonist with replacement / Low-dose opioid by a specialist
- *It depends on:* ferritin and transferrin saturation, kidney function, symptom frequency, worsening on current dopamine agonist, pregnancy, drugs that provoke symptoms
- *AI today:* Early research
- *Guidance to check:* AASM: restless legs syndrome
- <sub>`pulmon-063`, draft</sub>

</details>

<details>
<summary><b>Sarcoidosis</b> (1)</summary>

**🔺 Treat pulmonary sarcoidosis with steroids or observe?**

- *When:* Choose treatment
- *Options:* Observe / Oral steroid / Steroid plus methotrexate / Refer for organ screening
- *It depends on:* symptoms, lung function trend, CT extent, heart or eye or nerve involvement, diabetes, patient preference
- *AI today:* Early research
- *Guidance to check:* ATS: sarcoidosis
- <sub>`pulmon-054`, reviewed by an AI specialist</sub>

</details>

## Shared with other specialties

These decisions come up here too. Each is kept once, on the page of the specialty that usually makes it.

- Go on to right heart catheterization when an echocardiogram suggests raised lung artery pressure? ([Cardiology](cardiology.md))
- Give corticosteroids for severe community-acquired pneumonia needing ICU? ([Critical care](critical-care.md))
- Give full-dose clot-dissolving drug in pulmonary embolism with low blood pressure? ([Critical care](critical-care.md))
- Intubate or keep trying other support when a patient with severe asthma is tiring? ([Emergency medicine](emergency-medicine.md))
- Observe, aspirate or drain a first spontaneous pneumothorax in a stable patient? ([Emergency medicine](emergency-medicine.md))
- Send home on an oral anticoagulant or admit? ([Emergency medicine](emergency-medicine.md))
- Start noninvasive ventilation or adjust controlled oxygen first when carbon dioxide is high? ([Emergency medicine](emergency-medicine.md))
- Treat at home, on the ward or in ICU? ([Emergency medicine](emergency-medicine.md))
- Stop pneumonia antibiotics at day 3 to 5 or continue the course? ([Infectious disease](infectious-disease.md))
- Follow up, refer or ignore an incidental lung nodule on a scan done for another reason? ([Primary care and prevention](primary-care-and-prevention.md))
- Test at work before moving a worker with suspected job-caused asthma? ([Public health, travel and occupational medicine](public-health-travel-and-occupational-medicine.md))
- Is a 6 to 15 mm nodule found by chance in an adult suspicious enough to go beyond repeat CT? ([Radiology](radiology.md))
