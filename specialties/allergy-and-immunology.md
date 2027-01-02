# Allergy and immunology

[← Rheumatology](rheumatology.md) · [All specialties](README.md) · [Infectious disease →](infectious-disease.md)

[Studies, code and data for this specialty](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/library/landscape/specialties/allergy-and-immunology.md)

**308 decisions across 32 clinical problems.** Open a problem to see its decisions, in order of care.

■ AI acts, a clinician checks samples: 2 · ● AI recommends, the clinician decides: 248 · ▲ AI informs, the clinician decides: 58

AI might help with 302 of these. The other 6 rest on human judgment.

> **Research only. No clinician has reviewed it. Never use it for patient care.** AI wrote it. Each decision says how far it has been checked.

<details>
<summary><b>Acute angioedema</b> (6)</summary>

**Intubate or watch closely an adult with tongue swelling on an ACE inhibitor?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Monitored observation / Awake scope-guided intubation now / Surgical airway team at the bedside / ICU admission with repeat scope
- *It depends on:* voice change or drooling, speed of progression, floor of mouth or throat swelling, oxygen level, scope findings, hives
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAAAI/ACAAI: angioedema
- <sub>`allerg-001`, checked by an AI acting as a specialist</sub>

**Use an ARB after swelling caused by an ACE inhibitor?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Use a different drug class / Start an ARB after a gap with warning advice / Start an ARB now if the heart or kidney need is strong
- *It depends on:* severity of the swelling, weeks since the last dose, heart failure with low ejection fraction, protein in the urine, other drugs that would do, swelling since stopping
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: high blood pressure; ACC/AHA/HFSA: heart failure
- *Documents:* [The 2025 WAO Guidelines for the classification, diagnosis, and treatment of hereditary…](https://doi.org/10.1016/j.waojou.2026.101335) (2026)
- <sub>`allerg-071`, checked by an AI acting as a specialist</sub>

**Which drug for worsening tongue swelling when an ACE inhibitor is the likely cause?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Epinephrine and allergy drugs while the cause is unclear / Tranexamic acid / Icatibant or C1 inhibitor off label / Airway care alone with the drug stopped
- *It depends on:* airway signs and speed, hives or allergen exposure, response to epinephrine, time since onset, clot history, drugs in stock
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAAAI/ACAAI: angioedema
- <sub>`allerg-072`, checked by an AI acting as a specialist</sub>

**Which drug trial for repeated swelling without hives when C1 inhibitor is normal?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Daily nonsedating antihistamine up to a raised dose / Add omalizumab / Tranexamic acid as prevention / Trial of a hereditary angioedema attack drug with expert referral
- *It depends on:* response to antihistamine and epinephrine, hours each swelling lasts, family history, estrogen or ACE inhibitor use, throat or belly attacks, clot risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Canadian Hereditary Angioedema Network: hereditary angioedema
- *Documents:* [The International/Canadian hereditary angioedema guideline](https://doi.org/10.1186/s13223-025-00999-8) (2026)
- <sub>`allerg-073`, checked by an AI acting as a specialist</sub>

**Which medicines should stop after face or tongue swelling without hives?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stop the ACE inhibitor or sacubitril at once / Stop the gliptin as well / Stop the estrogen too and test C1 inhibitor
- *It depends on:* ACE inhibitor or sacubitril use, gliptin use, estrogen, anti-inflammatory pain relievers, past swelling off these drugs, why each drug is needed
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: enalapril label; FDA: sacubitril-valsartan label
- *Documents:* [The International Guideline for the Definition, Classification, Diagnosis and Management of…](https://doi.org/10.1111/all.70210) (2026); [The 2025 WAO Guidelines for the classification, diagnosis, and treatment of hereditary…](https://doi.org/10.1016/j.waojou.2026.101335) (2026)
- <sub>`allerg-074`, checked by an AI acting as a specialist</sub>

**Discharge a patient once swelling from an ACE inhibitor starts to settle?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home after several hours if only the lips were involved / Observe overnight / Intensive care with repeat scope
- *It depends on:* tongue, floor of mouth or voice involved, hours since onset, clear improvement seen, past airway tube, home alone or far from care, ACE inhibitor stopped
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAAAI/ACAAI: angioedema
- <sub>`allerg-075`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Acute urticaria</b> (1)</summary>

**Order allergy tests for a child with a first bout of hives?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* No tests and an antihistamine / Test only the suspected food or drug / Give epinephrine to carry and refer to an allergist
- *It depends on:* food or drug in the two hours before, current cold or fever, breathing trouble or vomiting, same trigger before, days of hives, anti-inflammatory drug use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: acute and chronic urticaria
- *Documents:* [The International Guideline for the Definition, Classification, Diagnosis and Management of…](https://doi.org/10.1111/all.70210) (2026)
- <sub>`allerg-122`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Allergen immunotherapy</b> (18)</summary>

**Send in a patient who phones with hives or wheeze hours after an allergy shot?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Epinephrine now and emergency services / Emergency department or same-day visit for hives alone / Antihistamine at home with a call back within the hour for arm swelling only
- *It depends on:* breathing trouble or faintness, minutes or hours since the shot, swelling only at the arm, asthma control, epinephrine at home, past whole-body reaction
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAAAI/ACAAI: allergen immunotherapy; AAAAI/ACAAI: anaphylaxis
- <sub>`allerg-259`, draft</sub>

**Offer shots for pollen, mite or pet allergy to a patient who must stay on a beta blocker or ACE inhibitor?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Medicines only / Under-the-tongue tablets / Shots after a documented shared decision / Change the heart drug with cardiology agreement
- *It depends on:* which heart drug, reason for it, heart and lung reserve, asthma control, symptoms despite medicines, tablets available for that allergen, past whole-body reactions
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: allergen immunotherapy; AAAAI/ACAAI: anaphylaxis
- *Documents:* [2026 Allergen Immunotherapy Practice Parameter Update](https://college.acaai.org/wp-content/uploads/2026/08/2026-Allergen-Immunotherapy-Practice-Parameter-Update.pdf) (2026)
- <sub>`allerg-076`, checked by an AI acting as a specialist</sub>

**Put one, a few or all positive allergens into the allergy shots?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Main allergens only at full dose / All relevant allergens in separate vials / Single-allergen tablets instead
- *It depends on:* symptoms matching each allergen, test sizes, mold or insect extracts that break down pollen, dose volume limits, asthma, past reactions
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: allergen immunotherapy
- *Documents:* [2026 Allergen Immunotherapy Practice Parameter Update](https://college.acaai.org/wp-content/uploads/2026/08/2026-Allergen-Immunotherapy-Practice-Parameter-Update.pdf) (2026)
- <sub>`allerg-077`, checked by an AI acting as a specialist</sub>

**Start allergy shots or tablets in a child of about four to six with allergic nose or asthma?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Wait and use medicines / Under-the-tongue tablet licensed for the age / Allergy shots in selected children
- *It depends on:* exact age, able to report symptoms, asthma control, needle distress, number of allergens, tablet licensed at that age
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: allergen immunotherapy
- *Documents:* [2026 Allergen Immunotherapy Practice Parameter Update](https://college.acaai.org/wp-content/uploads/2026/08/2026-Allergen-Immunotherapy-Practice-Parameter-Update.pdf) (2026)
- <sub>`allerg-078`, checked by an AI acting as a specialist</sub>

**Start allergy shots, tablets, or stay on medicines?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Allergy shots / Under-the-tongue tablets / Continue medicines
- *It depends on:* proven allergen matching symptoms, number of allergens, asthma control, beta blocker use, eosinophilic esophagitis, time for visits
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: allergen immunotherapy
- *Documents:* [2026 Allergen Immunotherapy Practice Parameter Update](https://college.acaai.org/wp-content/uploads/2026/08/2026-Allergen-Immunotherapy-Practice-Parameter-Update.pdf) (2026)
- <sub>`allerg-002`, checked by an AI acting as a specialist</sub>

**Build up allergy shots by rush, cluster or weekly schedule?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Weekly build-up / Cluster visits / Rush build-up with premedication
- *It depends on:* asthma control, time and travel limits, past reactions, pollen season, staff trained for reactions, premedication possible
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: allergen immunotherapy
- *Documents:* [2026 Allergen Immunotherapy Practice Parameter Update](https://college.acaai.org/wp-content/uploads/2026/08/2026-Allergen-Immunotherapy-Practice-Parameter-Update.pdf) (2026)
- <sub>`allerg-079`, checked by an AI acting as a specialist</sub>

**Give pollen allergy tablets around the season, or all year for several years?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Start before the season and stop after it / Take all year for about three years / Use shots when several pollens matter
- *It depends on:* pollen season dates, months until it starts, adherence, side effects in the mouth, asthma, wish for lasting benefit
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: allergen immunotherapy; FDA: allergen extract tablet label
- *Documents:* [2026 Allergen Immunotherapy Practice Parameter Update](https://college.acaai.org/wp-content/uploads/2026/08/2026-Allergen-Immunotherapy-Practice-Parameter-Update.pdf) (2026)
- <sub>`allerg-080`, checked by an AI acting as a specialist</sub>

**Give, lower or hold today's allergy shot?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Give the planned dose / Give a lower dose / Hold and rebook
- *It depends on:* asthma symptoms or peak flow, fever, last reaction, weeks since last dose, build-up phase or new vial, new beta blocker
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: allergen immunotherapy
- *Documents:* [2026 Allergen Immunotherapy Practice Parameter Update](https://college.acaai.org/wp-content/uploads/2026/08/2026-Allergen-Immunotherapy-Practice-Parameter-Update.pdf) (2026)
- <sub>`allerg-003`, checked by an AI acting as a specialist</sub>

**Give this allergy shot when the vial label and the patient's record do not match?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* hold and trace the correct vial / give after two staff resolve a clerical error / order a new vial and rebook
- *It depends on:* name and birth date on the vial, color and strength, last dose recorded, expiry date, similar names in clinic today, mixing record
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: allergen immunotherapy
- <sub>`allerg-279`, draft</sub>

**Which dose to restart with after missed allergy shots?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* same dose / step back by the schedule / restart from a weaker vial
- *It depends on:* weeks since the last shot, build-up or monthly phase, past reactions, strength of the last dose, asthma control, pollen season
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: allergen immunotherapy
- *Documents:* [2026 Allergen Immunotherapy Practice Parameter Update](https://college.acaai.org/wp-content/uploads/2026/08/2026-Allergen-Immunotherapy-Practice-Parameter-Update.pdf) (2026)
- <sub>`allerg-280`, draft</sub>

**Lower the first dose when a new allergy shot vial is opened?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* same dose / lower the dose and build back / split the first doses over visits
- *It depends on:* age of the old vial, new lot or maker, extract type, past reactions, current dose, asthma control today
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: allergen immunotherapy
- <sub>`allerg-281`, draft</sub>

**Give allergy shots today when the usual supervising clinician is away?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* go ahead with a trained covering clinician / give only to low-risk patients under that cover / rebook everyone
- *It depends on:* trained prescriber on site, emergency drugs and oxygen checked, number of build-up patients, past severe reactions, nearby emergency care, time of day
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: allergen immunotherapy
- <sub>`allerg-282`, draft</sub>

**Continue allergy shots after a whole-body reaction to a dose?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Lower the dose and continue / Add omalizumab or other pretreatment / Switch to under-the-tongue tablets / Stop for good
- *It depends on:* reaction severity, dosing error, asthma control, phase of treatment, benefit so far, venom or pollen extract
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: allergen immunotherapy
- *Documents:* [2026 Allergen Immunotherapy Practice Parameter Update](https://college.acaai.org/wp-content/uploads/2026/08/2026-Allergen-Immunotherapy-Practice-Parameter-Update.pdf) (2026)
- <sub>`allerg-004`, checked by an AI acting as a specialist</sub>

**Go on, change or stop allergy shots when there is no benefit after a year at full dose?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Fix dose, mix and adherence, then continue / Stop and use medicines / Look for another cause of symptoms first
- *It depends on:* doses missed, dose strength reached, allergens left out, heavy home exposure, nonallergic nose disease, new sensitivities
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: allergen immunotherapy
- *Documents:* [2026 Allergen Immunotherapy Practice Parameter Update](https://college.acaai.org/wp-content/uploads/2026/08/2026-Allergen-Immunotherapy-Practice-Parameter-Update.pdf) (2026)
- <sub>`allerg-081`, checked by an AI acting as a specialist</sub>

**Start, continue or pause allergy shots when a patient becomes pregnant?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue the current dose without raising it / Pause until after birth / Delay a new course except for severe sting allergy
- *It depends on:* build-up or full dose, pollen or venom extract, past whole-body reactions, asthma control, benefit so far, patient wishes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: allergen immunotherapy
- *Documents:* [2026 Allergen Immunotherapy Practice Parameter Update](https://college.acaai.org/wp-content/uploads/2026/08/2026-Allergen-Immunotherapy-Practice-Parameter-Update.pdf) (2026)
- <sub>`allerg-082`, checked by an AI acting as a specialist</sub>

**Stop pollen or dust mite shots after three to five years of benefit?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop and watch for relapse / Continue longer / Restart if symptoms return after stopping
- *It depends on:* years at full dose, symptom scores on fewer medicines, asthma, past relapse, new allergens, burden and cost
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: allergen immunotherapy
- *Documents:* [2026 Allergen Immunotherapy Practice Parameter Update](https://college.acaai.org/wp-content/uploads/2026/08/2026-Allergen-Immunotherapy-Practice-Parameter-Update.pdf) (2026)
- <sub>`allerg-083`, checked by an AI acting as a specialist</sub>

**Which step when a patient wants to leave before the wait after an allergy shot ends?**

- *When:* Monitor · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Examine now and give epinephrine if a reaction is starting / Persuade to stay and recheck / Leave with epinephrine, warning signs and a check-in call / Change to tablets or another time slot
- *It depends on:* minutes since the shot, past delayed reaction, asthma today, symptoms now, carries epinephrine, reason for leaving
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAAAI/ACAAI: allergen immunotherapy
- <sub>`allerg-283`, draft</sub>

**Let a family doctor's office give the allergy shots, or keep them in the allergy clinic?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Allergy clinic only / Family doctor's office once at full dose / Switch to tablets taken at home
- *It depends on:* past whole-body reactions, build-up or full dose, asthma control, epinephrine and trained staff on site, able to watch the patient after each shot, travel distance, clear vial and dose records
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: allergen immunotherapy
- <sub>`allerg-261`, draft</sub>

</details>

<details>
<summary><b>Allergic bronchopulmonary aspergillosis</b> (5)</summary>

**Test for allergic bronchopulmonary aspergillosis in asthma or cystic fibrosis that keeps flaring?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Aspergillus IgE or skin test with total IgE / Add Aspergillus IgG and chest CT / No testing and optimize asthma treatment
- *It depends on:* total IgE, eosinophils, mucus plugs or brown sputum, bronchiectasis or fleeting shadows on imaging, steroid courses per year, mold skin test result
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ISHAM: allergic bronchopulmonary aspergillosis; Cystic Fibrosis Foundation: allergic bronchopulmonary aspergillosis
- *Documents:* [Revised ISHAM-ABPA working group clinical practice guidelines for diagnosing, classifying and…](https://doi.org/10.1183/13993003.00061-2024) (2024)
- <sub>`allerg-062`, checked by an AI acting as a specialist</sub>

**Treat allergic bronchopulmonary aspergillosis found on tests in a patient without symptoms?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch with repeat IgE and lung tests / Improve asthma treatment only / Treat now with a steroid or an azole
- *It depends on:* lung function trend, mucus plugs or bronchiectasis on CT, total IgE trend, asthma or cystic fibrosis control, diabetes or bone loss
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ISHAM: allergic bronchopulmonary aspergillosis
- *Documents:* [Revised ISHAM-ABPA working group clinical practice guidelines for diagnosing, classifying and…](https://doi.org/10.1183/13993003.00061-2024) (2024)
- <sub>`allerg-084`, checked by an AI acting as a specialist</sub>

**Which treatment for a flare of allergic bronchopulmonary aspergillosis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Oral steroid course alone / Itraconazole or another azole alone / Steroid plus azole for repeated flares / Biologic off label for steroid dependence
- *It depends on:* first or repeated flare, total IgE trend, imaging changes, diabetes or bone loss from steroids, cystic fibrosis, drugs that interact with azoles
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ISHAM: allergic bronchopulmonary aspergillosis
- *Documents:* [Revised ISHAM-ABPA working group clinical practice guidelines for diagnosing, classifying and…](https://doi.org/10.1183/13993003.00061-2024) (2024)
- <sub>`allerg-005`, checked by an AI acting as a specialist</sub>

**Change the inhaled steroid before starting an azole antifungal?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Switch to an inhaled steroid with little interaction / Keep it and watch for steroid excess / Use an oral steroid course instead of the azole
- *It depends on:* which inhaled steroid and dose, which azole, Cushing signs or past adrenal problems, oral steroid use, liver tests, other drugs that lengthen QT
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: itraconazole label
- <sub>`allerg-085`, checked by an AI acting as a specialist</sub>

**Treat a rising total IgE after treatment as a flare of aspergillosis?**

- *When:* Monitor · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Repeat IgE in weeks and watch / Chest imaging and lung tests first / Treat as a flare
- *It depends on:* rise compared with the new baseline, cough or wheeze, new shadows or mucus plugs, omalizumab use, missed treatment, pollen season or eczema
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ISHAM: allergic bronchopulmonary aspergillosis
- *Documents:* [Revised ISHAM-ABPA working group clinical practice guidelines for diagnosing, classifying and…](https://doi.org/10.1183/13993003.00061-2024) (2024)
- <sub>`allerg-086`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Allergic rhinitis</b> (11)</summary>

**Order allergy tests for long-lasting nose symptoms, or treat first without them?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Treat first and test if it fails / Skin prick test / Allergen blood test
- *It depends on:* response to a nasal spray so far, asthma, seasonal or pet pattern, interest in allergy shots, effect on sleep or work, doubt about the cause
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO-HNS: allergic rhinitis; AAAAI/ACAAI: rhinitis
- *Documents:* [Rhinitis 2020: A practice parameter update](https://doi.org/10.1016/j.jaci.2020.07.007) (2020)
- <sub>`allerg-087`, checked by an AI acting as a specialist</sub>

**Which allergy test when antihistamines cannot easily be stopped?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Allergen blood test on treatment / Stop the antihistamine for some days then skin test / Skin test now if the histamine control works
- *It depends on:* drug and last dose, hives that flare off treatment, tricyclic antidepressant use, skin disease at the test site, past anaphylaxis, how soon the answer is needed
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: allergy diagnostic testing
- <sub>`allerg-088`, checked by an AI acting as a specialist</sub>

**Add a decongestant for a blocked nose in someone with high blood pressure or heart disease?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Steroid or combined nasal spray without a decongestant / Nasal decongestant for a few days only / Oral decongestant with blood pressure checks if well controlled
- *It depends on:* blood pressure control, coronary disease or rhythm problem, stroke history, antidepressant of the MAO inhibitor type, response to a steroid spray, days of relief needed
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: rhinitis; ACC/AHA: high blood pressure
- *Documents:* [Rhinitis 2020: A practice parameter update](https://doi.org/10.1016/j.jaci.2020.07.007) (2020)
- <sub>`allerg-089`, checked by an AI acting as a specialist</sub>

**Advise dust mite covers, pet removal or mold repair for nasal allergy or asthma?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* No home change if tests or exposure do not match / Several measures together for the proven allergen / Remove the pet or mold source
- *It depends on:* test proof of allergy to that source, symptoms at home, asthma, amount of exposure, cost and housing control, attachment to the pet
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NIH: asthma management focused updates; AAAAI/ACAAI: indoor allergen control
- *Documents:* [2020 Focused Updates to the Asthma Management Guidelines: A Report from the National Asthma…](https://doi.org/10.1016/j.jaci.2020.10.003) (2020)
- <sub>`allerg-090`, checked by an AI acting as a specialist</sub>

**Which first spray for a runny or blocked nose when allergy tests are negative?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Antihistamine nasal spray / Steroid nasal spray / Ipratropium nasal spray / Steroid plus antihistamine spray
- *It depends on:* main symptom, food or temperature triggers, nose dryness or bleeding, glaucoma or enlarged prostate, decongestant spray use, symptoms tied to one clear exposure
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: rhinitis
- *Documents:* [Rhinitis 2020: A practice parameter update](https://doi.org/10.1016/j.jaci.2020.07.007) (2020)
- <sub>`allerg-091`, checked by an AI acting as a specialist</sub>

**Which medicine should a patient with troublesome allergic rhinitis start or step up to?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Steroid nasal spray / Antihistamine nasal spray / Combined steroid and antihistamine spray / Nonsedating antihistamine tablet
- *It depends on:* symptom severity, main symptom, season, age, current spray use, nosebleeds
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: rhinitis
- *Documents:* [Rhinitis 2020: A practice parameter update](https://doi.org/10.1016/j.jaci.2020.07.007) (2020); [Allergic Rhinitis and Its Impact on Asthma (ARIA)-EAACI Guidelines-2024-2025 Revision: Part…](https://doi.org/10.1111/all.70131) (2026); [Allergic Rhinitis and Its Impact on Asthma (ARIA)-EAACI Guidelines-2024-2025 Revision: Part…](https://doi.org/10.1111/all.70305) (2026)
- <sub>`allerg-006`, checked by an AI acting as a specialist</sub>

**Which treatment for troublesome nasal allergy during pregnancy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Saline rinses alone / Steroid nasal spray with known pregnancy safety / Nonsedating antihistamine tablet / Steroid spray plus antihistamine tablet
- *It depends on:* trimester, what worked before, asthma control, blood pressure, main symptom, already on allergy shots
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: rhinitis
- *Documents:* [Rhinitis 2020: A practice parameter update](https://doi.org/10.1016/j.jaci.2020.07.007) (2020)
- <sub>`allerg-092`, checked by an AI acting as a specialist</sub>

**Which treatment next for itchy allergic eyes despite a nasal spray?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Antihistamine-mast cell stabilizer drops / Nonsedating antihistamine tablet / Steroid drops only after an eye doctor's exam
- *It depends on:* pain or light sensitivity, vision change, bumps under the upper lid, contact lens wear, nose symptoms too, drops already tried
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: conjunctivitis
- *Documents:* [Allergic Rhinitis and Its Impact on Asthma (ARIA)-EAACI Guidelines-2024-2025 Revision: Part…](https://doi.org/10.1111/all.70305) (2026)
- <sub>`allerg-093`, checked by an AI acting as a specialist</sub>

**Restart cetirizine when severe itching begins days after stopping long-term use?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Restart then taper slowly / Treat the itch and wait it out / Look for another cause of itch first
- *It depends on:* days since the last dose, length of daily use, itch before the drug, rash or hives, liver or kidney disease, driving or sedation risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: cetirizine and levocetirizine safety communication
- *Documents:* [FDA requires warning about rare but severe itching after stopping long-term use of oral…](https://www.fda.gov/drugs/drug-safety-communications/fda-requires-warning-about-rare-severe-itching-after-stopping-long-term-use-oral-allergy-medicines) (2025)
- <sub>`allerg-094`, checked by an AI acting as a specialist</sub>

**Stop a sedating antihistamine in an older adult with chronic allergy symptoms?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Switch to a nonsedating antihistamine / Switch to a nasal spray / Taper slowly then stop
- *It depends on:* falls, memory problems, urinary retention, glaucoma, other anticholinergic drugs, years of use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGS: potentially inappropriate drugs
- *Documents:* [American Geriatrics Society 2023 updated AGS Beers Criteria® for potentially inappropriate…](https://doi.org/10.1111/jgs.18372) (2023)
- <sub>`allerg-008`, checked by an AI acting as a specialist</sub>

**Stop montelukast in a child with new sleep or mood changes?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop and use another drug / Stop and arrange urgent mental health review / Continue with close watch if clearly unrelated
- *It depends on:* timing after starting, suicidal thoughts, past mental illness, reason for use, asthma control, alternatives tried
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: montelukast label
- *Documents:* [FDA requires Boxed Warning about serious mental health side effects for asthma and allergy…](https://www.fda.gov/drugs/drug-safety-communications/fda-requires-boxed-warning-about-serious-mental-health-side-effects-asthma-and-allergy-drug) (2020)
- <sub>`allerg-007`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Allergy testing visit</b> (3)</summary>

**Go ahead with skin prick tests today or postpone them?**

- *When:* Choose tests · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* go ahead / blood test instead / postpone and give a list of medicines to stop
- *It depends on:* wheeze or low breathing test today, last antihistamine dose, recent severe reaction, skin clear enough, pregnancy, beta blocker use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: allergy diagnostic testing
- <sub>`allerg-275`, draft</sub>

**Run the large food allergy panel as ordered, or cut it to suspected foods?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* run only suspected foods / call the orderer before running / no food test
- *It depends on:* history of an immediate reaction, foods now eaten without trouble, eczema severity, age, who ordered it, risk of needless diet limits
- *AI:* ■ acts. Today: early research
- *Guidance to check:* AAAAI: Choosing Wisely food allergy testing
- <sub>`allerg-277`, draft</sub>

**Trust today's skin test when the control spots do not behave as expected?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* accept with caution / repeat on another day after stopping drugs / use a blood test
- *It depends on:* histamine spot size, saline spot size, antihistamine or antidepressant use, skin stroking hives, age, device and staff technique
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: allergy diagnostic testing
- <sub>`allerg-276`, draft</sub>

</details>

<details>
<summary><b>Anaphylaxis</b> (21)</summary>

**Give epinephrine at once to a frail older adult with heart disease and a possible reaction?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Intramuscular epinephrine now with heart monitoring / Intramuscular epinephrine now and early ECG for chest pain / Epinephrine drawn up while a skin-only reaction is watched
- *It depends on:* blood pressure, breathing or airway signs, number of body systems involved, recent heart attack or rhythm problem, current heart drugs, chest pain
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAAAI/ACAAI: anaphylaxis
- *Documents:* [Anaphylaxis: A 2023 practice parameter update](https://doi.org/10.1016/j.anai.2023.09.015) (2024)
- <sub>`allerg-095`, checked by an AI acting as a specialist</sub>

**Give epinephrine now for hives alone after a known allergen in someone with prior anaphylaxis?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Give intramuscular epinephrine now / Observe with epinephrine at the bedside / Antihistamine with timed rechecks
- *It depends on:* severity of the last reaction, speed of onset, certainty of exposure, asthma, any breathing or gut symptoms, distance from care
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAAAI/ACAAI: anaphylaxis
- *Documents:* [Anaphylaxis: A 2023 practice parameter update](https://doi.org/10.1016/j.anai.2023.09.015) (2024)
- <sub>`allerg-009`, checked by an AI acting as a specialist</sub>

**Treat sudden throat tightness or flushing as anaphylaxis, or as a look-alike?**

- *When:* Triage · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Give epinephrine now and sort out the cause later / Look at the vocal cords during symptoms / Antihistamine and food poisoning report for spoiled fish / Hormone tests between attacks
- *It depends on:* exposure and minutes to onset, hives or swelling, oxygen and blood pressure, noisy breathing in only, others ill after the same fish, past panic or vocal cord episodes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAAAI/ACAAI: anaphylaxis
- *Documents:* [Anaphylaxis: A 2023 practice parameter update](https://doi.org/10.1016/j.anai.2023.09.015) (2024)
- <sub>`allerg-096`, checked by an AI acting as a specialist</sub>

**Order wider tests when anaphylaxis keeps recurring with no clear trigger?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Baseline tryptase plus alpha-gal blood test / Add wheat component test for exercise-linked attacks / Add KIT blood test and marrow biopsy when mast cell disease is suspected / Laryngoscopy during throat-only symptoms
- *It depends on:* tryptase during and between episodes, tick bites or red meat, exercise, alcohol or pain relievers, throat symptoms alone, flushing
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: anaphylaxis
- *Documents:* [Anaphylaxis: A 2023 practice parameter update](https://doi.org/10.1016/j.anai.2023.09.015) (2024)
- <sub>`allerg-010`, checked by an AI acting as a specialist</sub>

**Send blood for tryptase after anaphylaxis, or skip it when the trigger is obvious?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* One sample now and a baseline after recovery / Baseline sample only when the window has passed / No sample when trigger and signs are clear
- *It depends on:* hours since onset, certainty of trigger, sting or no known trigger, low blood pressure or fainting, past episodes, chance of returning for a baseline
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: anaphylaxis
- *Documents:* [Anaphylaxis: A 2023 practice parameter update](https://doi.org/10.1016/j.anai.2023.09.015) (2024)
- <sub>`allerg-097`, checked by an AI acting as a specialist</sub>

**Which level of care after anaphylaxis that needed several epinephrine doses or an infusion?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Emergency observation area / Monitored ward bed overnight / Intensive care
- *It depends on:* number of epinephrine doses, low blood pressure or airway swelling, infusion still running, minutes from onset to first epinephrine, trigger known or not, asthma or mast cell disease, beta blocker use
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAAAI/ACAAI: anaphylaxis
- *Documents:* [Incidence, Timing, and Factors Associated with Biphasic Reactions in Children Presenting to…](https://doi.org/10.3390/children13111585) (2026); [Further Evaluation of Factors That May Predict Biphasic Reactions in Emergency Department…](https://doi.org/10.1016/j.jaip.2017.07.020) (2017)
- <sub>`allerg-249`, draft</sub>

**Add an antihistamine or steroid once epinephrine has worked, to stop a second wave?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No added drug and observe / Antihistamine for itch and hives only / Short steroid course when asthma is flaring
- *It depends on:* severity of first reaction, number of epinephrine doses, ongoing hives or itch, asthma flare, diabetes, sedation risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: anaphylaxis
- *Documents:* [Anaphylaxis-a 2020 practice parameter update, systematic review, and Grading of…](https://doi.org/10.1016/j.jaci.2020.01.017) (2020)
- <sub>`allerg-098`, checked by an AI acting as a specialist</sub>

**Start a preventive drug for frequent anaphylaxis when no trigger is found?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Epinephrine and action plan alone / Daily antihistamine / Omalizumab off label / Short steroid course while tests continue
- *It depends on:* attacks per year, severity, baseline tryptase, response to antihistamines, mast cell workup done, pregnancy plans
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: anaphylaxis
- *Documents:* [Anaphylaxis: A 2023 practice parameter update](https://doi.org/10.1016/j.anai.2023.09.015) (2024)
- <sub>`allerg-099`, checked by an AI acting as a specialist</sub>

**Which epinephrine device should a child at risk carry, auto-injector or nasal spray?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Auto-injector / Nasal spray / Auto-injector plus nasal spray as second dose
- *It depends on:* body weight, needle fear, nasal polyps or surgery, past severe reaction, who will give it, insurance cover
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: epinephrine nasal spray label; AAAAI/ACAAI: anaphylaxis
- *Documents:* [Supplement approval letter, neffy (epinephrine nasal spray), NDA 214697](https://www.accessdata.fda.gov/drugsatfda_docs/appletter/2026/214697Orig1s002ltr.pdf) (2026)
- <sub>`allerg-011`, checked by an AI acting as a specialist</sub>

**Which limits for a patient who reacts only when food is followed by exercise?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Keep the food and exercise hours apart, with epinephrine and a partner / Avoid the food fully / Supervised food and exercise challenge first / Omalizumab off label
- *It depends on:* wheat or other food test results, alcohol or pain reliever before attacks, type of sport, severity, whether they exercise alone, diet impact
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: anaphylaxis
- <sub>`allerg-100`, checked by an AI acting as a specialist</sub>

**Start an epinephrine infusion when anaphylaxis persists after repeated injections?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start infusion with IV fluids / Repeat intramuscular dose while the infusion is prepared / Add glucagon if on a beta blocker / Add a second vasopressor
- *It depends on:* blood pressure, airway swelling, number and timing of doses, fluid given, beta blocker use, monitoring available
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAAAI/ACAAI: anaphylaxis
- <sub>`allerg-012`, checked by an AI acting as a specialist</sub>

**Which epinephrine product for an infant or toddler who weighs under 15 kg?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Lowest-strength auto-injector / Next-strength auto-injector off label / Prefilled or drawn-up syringe with training
- *It depends on:* exact weight, thigh fat and needle length, products in stock, caregiver skill, severity of past reaction, expected weight gain
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: anaphylaxis; FDA: epinephrine auto-injector label
- *Documents:* [Pearls for practice from the 2023 joint task force anaphylaxis practice parameter](https://doi.org/10.1097/mop.0000000000001397) (2025)
- <sub>`allerg-101`, checked by an AI acting as a specialist</sub>

**Which steps to add to epinephrine when anaphylaxis strikes in late pregnancy?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Left tilt, oxygen, fluids and fetal monitoring / The same plus emergency delivery team at the bedside / Transfer to an obstetric unit once stable
- *It depends on:* weeks of pregnancy, blood pressure and oxygen, response to the first dose, fetal heart rate, bleeding or contractions, obstetric team on site
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAAAI/ACAAI: anaphylaxis
- <sub>`allerg-102`, checked by an AI acting as a specialist</sub>

**Repeat epinephrine now, or recheck first, when one dose has not settled the reaction?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* repeat now / recheck within minutes while staying with the patient / start an infusion with the emergency team
- *It depends on:* minutes since the dose, breathing or blood pressure now, device fired correctly, injection site, help on its way, beta blocker use
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAAAI/ACAAI: anaphylaxis
- <sub>`allerg-271`, draft</sub>

**Lay flat, sit up or turn a patient in anaphylaxis while epinephrine takes effect?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* lie flat with legs raised / sit up with legs out / turn on the side
- *It depends on:* faint or low blood pressure, struggling to breathe, vomiting or drowsy, pregnancy, small child, need to move to a stretcher
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAAAI/ACAAI: anaphylaxis
- <sub>`allerg-272`, draft</sub>

**Keep or replace an epinephrine device that is out of date or was left in the heat?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* replace now / keep it only as a spare until the new one arrives / switch to another product in stock
- *It depends on:* months past the date, fluid color and clarity, heat or freezing exposure, replacement in stock or affordable, season and travel plans, past reaction severity
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: epinephrine auto-injector expiry and supply
- <sub>`allerg-273`, draft</sub>

**Do allergy skin tests now, or wait some weeks after a severe reaction?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* test after the usual gap / blood test now and skin test later / test early and repeat if negative
- *It depends on:* weeks since the reaction, suspected trigger, urgent need for the drug or food, antihistamine use, blood test option, risk of meeting the trigger again
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: drug allergy; AAAAI/ACAAI: stinging insect allergy
- <sub>`allerg-274`, draft</sub>

**Let a student carry their own epinephrine at school, or have staff hold it?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Student carries it / Trained staff hold it / Student carries it and staff hold a spare
- *It depends on:* age and maturity, able to show correct use, willingness to carry, trained staff on site, state law and school stock supply, past severe reaction
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* AAAAI/ACAAI: anaphylaxis
- *Documents:* [Anaphylaxis: A 2023 practice parameter update](https://doi.org/10.1016/j.anai.2023.09.015) (2024)
- <sub>`allerg-103`, checked by an AI acting as a specialist</sub>

**Prescribe an epinephrine device after a first reaction that stayed mild?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Two devices with training and a written plan / Written plan without a device / Decide after allergy tests with a device meanwhile
- *It depends on:* trigger and how avoidable it is, asthma, mast cell disease, distance from emergency care, cost, patient worry
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: anaphylaxis
- *Documents:* [Anaphylaxis: A 2023 practice parameter update](https://doi.org/10.1016/j.anai.2023.09.015) (2024)
- <sub>`allerg-104`, checked by an AI acting as a specialist</sub>

**Tell this patient they may stay home if symptoms clear after one epinephrine dose?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Call emergency services every time / Watch at home and call if symptoms persist or return / Go to a nearby clinic for observation
- *It depends on:* past severe or two-phase reactions, spare doses at home, another adult present, distance to hospital, asthma control, response to the dose
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAAAI/ACAAI: anaphylaxis
- *Documents:* [Anaphylaxis: A 2023 practice parameter update](https://doi.org/10.1016/j.anai.2023.09.015) (2024); [Anaphylaxis in Practice: A Guide to the 2023 Practice Parameter Update](https://doi.org/10.1016/j.jaip.2024.06.036) (2024)
- <sub>`allerg-013`, checked by an AI acting as a specialist</sub>

**Who makes sure a patient seen in emergency for anaphylaxis gets epinephrine and an allergy visit?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* allergy clinic calls and books / emergency team pharmacist follows up / primary care takes it with a dated task
- *It depends on:* prescription filled, trained on the device, likely trigger, referral received, phone or language barrier, past severe reactions
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: anaphylaxis
- <sub>`allerg-270`, draft</sub>

</details>

<details>
<summary><b>Antibody deficiency</b> (24)</summary>

**Check antibody levels before and during rituximab or another B-cell drug?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Baseline level and scheduled repeats / Baseline level and repeat only if infections occur / Baseline with early immunology referral if low
- *It depends on:* past serious or repeated infections, repeat courses planned, steroid or chemotherapy use, age under 18, blood cancer, lung disease, last IgG level
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI: secondary hypogammaglobulinemia
- *Documents:* [Practical guidance for the diagnosis and management of secondary hypogammaglobulinemia: A Work…](https://doi.org/10.1016/j.jaci.2022.01.025) (2022)
- <sub>`allerg-266`, draft</sub>

**See tonight a patient with antibody deficiency on immunoglobulin who phones with fever?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Emergency department now / Same-day visit with cultures and chest X-ray / Standby antibiotics at home with a call in hours
- *It depends on:* breathing trouble or confusion, days since last infusion, lung damage, spleen removed or steroids, headache with stiff neck, standby antibiotics at home
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAAAI/ACAAI/CIS: inborn errors of immunity
- *Documents:* [2025 Inborn errors of immunity practice parameter](https://www.aaaai.org/Aaaai/media/Media-Library-PDFs/Allergist%20Resources/Statements%20and%20Practice%20Parameters/2025-Inborn-errors-of-immunity-pp.pdf) (2026)
- <sub>`allerg-105`, checked by an AI acting as a specialist</sub>

**Look for blood cancer, thymoma or a drug cause when low IgG is first found in an older adult?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Protein studies with B-cell count and drug review / Add chest and abdomen CT / Stop a suspect drug and repeat IgG / Refer to hematology first
- *It depends on:* age, IgM and IgA, serum and urine protein studies, B-cell count, steroid or rituximab or anti-seizure drug use, protein loss in urine or stool
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI: secondary hypogammaglobulinemia; AAAAI/ACAAI/CIS: inborn errors of immunity
- *Documents:* [2025 Inborn errors of immunity practice parameter](https://www.aaaai.org/Aaaai/media/Media-Library-PDFs/Allergist%20Resources/Statements%20and%20Practice%20Parameters/2025-Inborn-errors-of-immunity-pp.pdf) (2026); [Practical guidance for the diagnosis and management of secondary hypogammaglobulinemia: A Work…](https://doi.org/10.1016/j.jaci.2022.01.025) (2022)
- <sub>`allerg-063`, checked by an AI acting as a specialist</sub>

**Order vaccine response tests before deciding on immunoglobulin replacement?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Vaccine challenge with before and after titers / Start replacement without testing / Repeat IgG and look for protein loss
- *It depends on:* IgG level, infection number and type, IgA and IgM, prior vaccines, steroid or B-cell drug use, age
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI/CIS: inborn errors of immunity
- *Documents:* [2025 Inborn errors of immunity practice parameter](https://www.aaaai.org/Aaaai/media/Media-Library-PDFs/Allergist%20Resources/Statements%20and%20Practice%20Parameters/2025-Inborn-errors-of-immunity-pp.pdf) (2026)
- <sub>`allerg-014`, checked by an AI acting as a specialist</sub>

**Is a positive antibody blood test true infection in a patient receiving immunoglobulin?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Repeat with a DNA, RNA or antigen test / Compare with a stored sample from before treatment / Treat as true infection
- *It depends on:* test and pathogen, days since infusion, result before treatment, risk exposure, liver enzymes or symptoms, planned immune drug
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: immune globulin label; CDC: hepatitis B testing
- <sub>`allerg-106`, checked by an AI acting as a specialist</sub>

**Follow up, or reassure and discharge, a well person found by chance to have almost no IgA?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Reassure and return only if infections start / Yearly review with repeat levels / Check vaccine responses before deciding
- *It depends on:* proven infections, IgG and IgM levels, vaccine responses, autoimmune or celiac disease, family history of antibody deficiency, age over 4, anti-seizure drug use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI/CIS: inborn errors of immunity
- *Documents:* [2025 Inborn errors of immunity practice parameter](https://www.aaaai.org/Aaaai/media/Media-Library-PDFs/Allergist%20Resources/Statements%20and%20Practice%20Parameters/2025-Inborn-errors-of-immunity-pp.pdf) (2026)
- <sub>`allerg-256`, draft</sub>

**Give immunoglobulin for an isolated low IgG subclass with frequent sinus infections?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Treat allergy and airway disease only / Extra vaccines and preventive antibiotics / Time-limited immunoglobulin trial with a stop date
- *It depends on:* proven bacterial infections, vaccine responses, allergy or asthma control, CT sinus findings, failed preventive antibiotics, repeat subclass level
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI: immunoglobulin use; AAAAI/ACAAI/CIS: inborn errors of immunity
- *Documents:* [2025 Inborn errors of immunity practice parameter](https://www.aaaai.org/Aaaai/media/Media-Library-PDFs/Allergist%20Resources/Statements%20and%20Practice%20Parameters/2025-Inborn-errors-of-immunity-pp.pdf) (2026)
- <sub>`allerg-107`, checked by an AI acting as a specialist</sub>

**Start immunoglobulin for low IgG after CAR T-cell therapy or B-cell depletion?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Observe with infection plan / Preventive antibiotics / Start immunoglobulin / Pause the B-cell drug
- *It depends on:* IgG level, months since treatment, serious infections, vaccine responses, ongoing treatment, blood cancer status
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI: secondary hypogammaglobulinemia
- *Documents:* [Practical guidance for the diagnosis and management of secondary hypogammaglobulinemia: A Work…](https://doi.org/10.1016/j.jaci.2022.01.025) (2022)
- <sub>`allerg-016`, checked by an AI acting as a specialist</sub>

**Start immunoglobulin in a well baby boy with no B cells before any serious infection?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start now / Start when maternal IgG falls, with close checks / Confirm the gene first
- *It depends on:* age, IgG level and maternal IgG left, BTK gene or family history, B-cell count on repeat, T-cell numbers, infections so far
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI/CIS: inborn errors of immunity
- *Documents:* [2025 Inborn errors of immunity practice parameter](https://www.aaaai.org/Aaaai/media/Media-Library-PDFs/Allergist%20Resources/Statements%20and%20Practice%20Parameters/2025-Inborn-errors-of-immunity-pp.pdf) (2026)
- <sub>`allerg-108`, checked by an AI acting as a specialist</sub>

**Start immunoglobulin or preventive antibiotics for recurrent chest infections with mildly low IgG?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Extra vaccines and observe / Preventive antibiotics / Immunoglobulin replacement / Both when lungs are already damaged
- *It depends on:* proven bacterial infections, vaccine responses, bronchiectasis, IgG level, smoking or asthma, hearing or lung damage
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI/CIS: inborn errors of immunity; AAAAI: immunoglobulin use
- *Documents:* [2025 Inborn errors of immunity practice parameter](https://www.aaaai.org/Aaaai/media/Media-Library-PDFs/Allergist%20Resources/Statements%20and%20Practice%20Parameters/2025-Inborn-errors-of-immunity-pp.pdf) (2026)
- <sub>`allerg-015`, checked by an AI acting as a specialist</sub>

**Which immunoglobulin route, by vein or under the skin, for a new patient?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Monthly by vein / Weekly or biweekly under the skin / Monthly under the skin with hyaluronidase
- *It depends on:* clot or kidney risk, past infusion reactions, vein access, hand skills and home help, distance to infusion site, pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI/CIS: inborn errors of immunity; FDA: immune globulin label
- *Documents:* [2025 Inborn errors of immunity practice parameter](https://www.aaaai.org/Aaaai/media/Media-Library-PDFs/Allergist%20Resources/Statements%20and%20Practice%20Parameters/2025-Inborn-errors-of-immunity-pp.pdf) (2026)
- <sub>`allerg-109`, checked by an AI acting as a specialist</sub>

**Is the record complete enough to meet the insurer's rules for immunoglobulin treatment?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* submit now / repeat missing tests first / appeal with a letter / use another option meanwhile
- *It depends on:* IgG level on two dates, vaccine response results, infections with proof, antibiotics tried, secondary causes ruled out, insurer's policy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI: immunoglobulin therapy; Immune Deficiency Foundation: insurance
- <sub>`allerg-300`, draft</sub>

**Give a standby antibiotic supply to keep at home for early chest infection?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* standby supply with a sputum pot and a call rule / same-day visit each time / daily preventive antibiotic instead
- *It depends on:* past infections and cultures, bronchiectasis, distance to care, can judge symptoms, resistance or C. difficile history, preventive antibiotic already
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI/CIS: inborn errors of immunity
- <sub>`allerg-304`, draft</sub>

**Give immunoglobulin as usual when IgA is absent, or choose a low-IgA product?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Give as usual with monitoring / Low-IgA product / Under-the-skin route
- *It depends on:* past reaction to blood or immunoglobulin, IgG level, anti-IgA antibodies if known, route planned, monitoring on site
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI/CIS: inborn errors of immunity
- *Documents:* [2025 Inborn errors of immunity practice parameter](https://www.aaaai.org/Aaaai/media/Media-Library-PDFs/Allergist%20Resources/Statements%20and%20Practice%20Parameters/2025-Inborn-errors-of-immunity-pp.pdf) (2026)
- <sub>`allerg-110`, checked by an AI acting as a specialist</sub>

**Raise the immunoglobulin dose as pregnancy advances in antibody deficiency?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Raise dose by trough / Keep dose and check monthly / Switch to under-the-skin route
- *It depends on:* trough IgG each month, weight gain, breakthrough infections, weeks of pregnancy, clot risk, route
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI/CIS: inborn errors of immunity
- *Documents:* [2025 Inborn errors of immunity practice parameter](https://www.aaaai.org/Aaaai/media/Media-Library-PDFs/Allergist%20Resources/Statements%20and%20Practice%20Parameters/2025-Inborn-errors-of-immunity-pp.pdf) (2026)
- <sub>`allerg-111`, checked by an AI acting as a specialist</sub>

**Who should keep full immunoglobulin doses when supply runs short?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Protect primary antibody deficiency first / Stretch intervals in stable patients / Switch product or route / Pause unproven uses
- *It depends on:* diagnosis and proof of benefit, IgG and vaccine responses, last serious infection, other treatments available, weeks of stock, pregnancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAAAI: immunoglobulin use; Canadian NAC on Blood: immunoglobulin shortages
- <sub>`allerg-112`, checked by an AI acting as a specialist</sub>

**Move immunoglobulin treatment from the hospital infusion unit to home?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stay in the infusion unit / Nurse-given vein infusion at home / Self-given infusion under the skin at home
- *It depends on:* reactions to past infusions, stable dose and product, clot or kidney risk, vein access, adult helper at home, nurse cover and emergency drugs, insurance rule
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI/CIS: inborn errors of immunity
- *Documents:* [2025 Inborn errors of immunity practice parameter](https://www.aaaai.org/Aaaai/media/Media-Library-PDFs/Allergist%20Resources/Statements%20and%20Practice%20Parameters/2025-Inborn-errors-of-immunity-pp.pdf) (2026)
- <sub>`allerg-262`, draft</sub>

**Run today's immunoglobulin infusion, slow it or postpone it?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* run as usual / slow rate with fluids and premedication / postpone and see the doctor
- *It depends on:* fever or new infection, fluid intake, headache after the last one, kidney function, new clot symptoms, product same as before
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI: immunoglobulin therapy; Infusion Nurses Society: infusion therapy standards
- <sub>`allerg-301`, draft</sub>

**Keep the usual infusion rate after a switch to another immunoglobulin brand?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* start slowly as if the first dose / usual rate / go back to the old brand
- *It depends on:* past reaction to any brand, sugar content and concentration, kidney or heart disease, infection today, weeks since the last dose, IgA level
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI: immunoglobulin therapy; FDA: immune globulin labeling
- <sub>`allerg-302`, draft</sub>

**Change immunoglobulin treatment after a clot, meningitis-like headache or hemolysis?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stop until reviewed / Slow the rate and hydrate / Switch to under-the-skin route / Change product
- *It depends on:* event severity, dose and rate, product, blood group, clot risks, kidney function
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: immune globulin label
- <sub>`allerg-018`, checked by an AI acting as a specialist</sub>

**Raise the immunoglobulin dose when infections break through?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Raise the dose / Shorten the interval / Switch route / Add preventive antibiotics
- *It depends on:* trough IgG, timing before next dose, organism, missed doses, weight change, gut or urine protein loss
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI: immunoglobulin use
- *Documents:* [2025 Inborn errors of immunity practice parameter](https://www.aaaai.org/Aaaai/media/Media-Library-PDFs/Allergist%20Resources/Statements%20and%20Practice%20Parameters/2025-Inborn-errors-of-immunity-pp.pdf) (2026)
- <sub>`allerg-017`, checked by an AI acting as a specialist</sub>

**Stop immunoglobulin after a year in an adult whose low IgG came from a drug or blood cancer?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop and recheck IgG and vaccine responses / Lengthen the interval / Continue and review in 6 to 12 months
- *It depends on:* infections on treatment, B-cell recovery, IgM and IgA, vaccine responses, ongoing B-cell drug, season
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI: secondary hypogammaglobulinemia
- *Documents:* [Practical guidance for the diagnosis and management of secondary hypogammaglobulinemia: A Work…](https://doi.org/10.1016/j.jaci.2022.01.025) (2022); [Treating secondary antibody deficiency in patients with haematological malignancy: European…](https://doi.org/10.1111/ejh.13580) (2021)
- <sub>`allerg-113`, checked by an AI acting as a specialist</sub>

**Stop immunoglobulin in a child to see if the immune system has recovered?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop in low-virus season and retest / Continue and review yearly / Check vaccine responses while on treatment
- *It depends on:* age, IgA and IgM trend, infections in past year, original vaccine responses, lung damage, gene test
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI/CIS: inborn errors of immunity
- *Documents:* [2025 Inborn errors of immunity practice parameter](https://www.aaaai.org/Aaaai/media/Media-Library-PDFs/Allergist%20Resources/Statements%20and%20Practice%20Parameters/2025-Inborn-errors-of-immunity-pp.pdf) (2026)
- <sub>`allerg-019`, checked by an AI acting as a specialist</sub>

**Which change when under-skin immunoglobulin sites swell, leak or hurt?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* change needle length or site / use more sites or slow the rate / smaller, more frequent doses / return to vein infusions
- *It depends on:* needle length and body fat, number of sites, volume and speed per site, skin infection signs, tape reaction, doses skipped
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Immune Deficiency Foundation: subcutaneous immunoglobulin
- <sub>`allerg-303`, draft</sub>

</details>

<details>
<summary><b>Aspirin-exacerbated respiratory disease</b> (4)</summary>

**Confirm aspirin sensitivity with a supervised challenge, or accept the history?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Accept a clear repeated history / Supervised oral aspirin challenge / Nasal challenge where available
- *It depends on:* number of separate reactions, nasal polyps and smell loss, lung function today, leukotriene blocker or biologic use, need for aspirin or similar drugs, other likely cause
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI: aspirin-exacerbated respiratory disease
- *Documents:* [The role of aspirin desensitization followed by oral aspirin therapy in managing patients with…](https://doi.org/10.1016/j.jaci.2020.10.043) (2021)
- <sub>`allerg-114`, checked by an AI acting as a specialist</sub>

**Which pain reliever for someone with aspirin-exacerbated respiratory disease?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Acetaminophen in modest doses / Celecoxib with a supervised first dose / Topical or other non-anti-inflammatory pain relief
- *It depends on:* severity of past reactions, asthma control today, acetaminophen tolerated and at what dose, heart, kidney or ulcer disease, already desensitized to aspirin
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI: aspirin-exacerbated respiratory disease
- *Documents:* [The role of aspirin desensitization followed by oral aspirin therapy in managing patients with…](https://doi.org/10.1016/j.jaci.2020.10.043) (2021)
- <sub>`allerg-115`, checked by an AI acting as a specialist</sub>

**Which step next for polyps that regrow in aspirin-exacerbated respiratory disease?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Biologic / Surgery then aspirin desensitization / Repeat surgery alone / Optimize nasal steroid rinses
- *It depends on:* time since last surgery, asthma control, bleeding or ulcer risk, need for aspirin, smell loss, pregnancy plans
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: chronic rhinosinusitis with nasal polyps; AAAAI: aspirin-exacerbated respiratory disease
- *Documents:* [The role of aspirin desensitization followed by oral aspirin therapy in managing patients with…](https://doi.org/10.1016/j.jaci.2020.10.043) (2021)
- <sub>`allerg-020`, checked by an AI acting as a specialist</sub>

**Stop daily aspirin before an operation in a desensitized patient?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue at the same dose / Lower to a small daily dose through surgery / Stop and desensitize again afterward
- *It depends on:* bleeding risk of the operation, aspirin dose, heart stent or stroke history, asthma control, days aspirin would be missed, access to repeat desensitization
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI: aspirin-exacerbated respiratory disease
- *Documents:* [The role of aspirin desensitization followed by oral aspirin therapy in managing patients with…](https://doi.org/10.1016/j.jaci.2020.10.043) (2021)
- <sub>`allerg-116`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Autoinflammatory disease</b> (7)</summary>

**Order genetic testing for a child with recurrent fevers and no infection found?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Fever diary and observe / Serial neutrophil counts first / Periodic fever gene panel / Trial of treatment for benign periodic fever without gene tests
- *It depends on:* age at onset, fever length and interval, rash or joint or belly pain, family history and ancestry, inflammatory markers between attacks, neutrophil counts over several weeks
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACR: interleukin-1 mediated autoinflammatory diseases; AAAAI/ACAAI/CIS: inborn errors of immunity
- *Documents:* [The 2021 EULAR/American College of Rheumatology points to consider for diagnosis, management…](https://doi.org/10.1136/annrheumdis-2021-221801) (2022); [2025 Inborn errors of immunity practice parameter](https://www.aaaai.org/Aaaai/media/Media-Library-PDFs/Allergist%20Resources/Statements%20and%20Practice%20Parameters/2025-Inborn-errors-of-immunity-pp.pdf) (2026)
- <sub>`allerg-021`, checked by an AI acting as a specialist</sub>

**Start an interleukin-1 blocker before gene results in suspected cryopyrin disease?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start anakinra now / Start long-acting canakinumab or rilonacept / Wait for the gene result
- *It depends on:* newborn rash, fever or meningitis signs, infection excluded, hearing or vision loss, inflammatory markers, daily injections possible
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: interleukin-1 mediated autoinflammatory diseases; FDA: canakinumab label
- *Documents:* [The 2021 EULAR/American College of Rheumatology points to consider for diagnosis, management…](https://doi.org/10.1136/annrheumdis-2021-221801) (2022)
- <sub>`allerg-117`, checked by an AI acting as a specialist</sub>

**Start daily colchicine in a child with familial Mediterranean fever variants but few attacks?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start daily colchicine / Observe with markers every few months / Trial of colchicine to judge response
- *It depends on:* one or two high-risk variants, attack number, inflammatory markers between attacks, family amyloidosis, age, kidney function
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: colchicine label
- *Documents:* [EULAR/PReS endorsed recommendations for the management of familial Mediterranean fever (FMF):…](https://doi.org/10.1016/j.ard.2025.01.028) (2025)
- <sub>`allerg-118`, checked by an AI acting as a specialist</sub>

**Which treatment for a child with periodic fever, mouth ulcers and tonsillitis syndrome?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Single steroid dose per attack / Daily colchicine or cimetidine / Tonsillectomy / Fever control only
- *It depends on:* attack frequency, school days missed, response to a single steroid dose, shorter gaps between attacks on steroids, family wishes on surgery, age
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO-HNS: tonsillectomy in children; CARRA: periodic fever syndrome
- *Documents:* [Clinical Practice Guideline: Tonsillectomy in Children (Update)](https://doi.org/10.1177/0194599818801757) (2019)
- <sub>`allerg-064`, checked by an AI acting as a specialist</sub>

**Change colchicine when kidney function falls or a clarithromycin-type drug is needed?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Lower the dose and monitor / Choose another antibiotic / Hold colchicine briefly / Switch to an interleukin-1 blocker
- *It depends on:* eGFR, liver disease, interacting drug and days needed, muscle pain or low counts, attack control, dialysis
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: colchicine label
- *Documents:* [EULAR/PReS endorsed recommendations for the management of familial Mediterranean fever (FMF):…](https://doi.org/10.1016/j.ard.2025.01.028) (2025)
- <sub>`allerg-119`, checked by an AI acting as a specialist</sub>

**Act on raised amyloid A or C-reactive protein between attacks when the patient feels well?**

- *When:* Monitor · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Check adherence and repeat / Raise colchicine or add an interleukin-1 blocker / Kidney biopsy if urine protein is high
- *It depends on:* repeat values, urine protein, missed doses, recent infection, obesity, current drug and dose
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: interleukin-1 mediated autoinflammatory diseases
- *Documents:* [The 2021 EULAR/American College of Rheumatology points to consider for diagnosis, management…](https://doi.org/10.1136/annrheumdis-2021-221801) (2022)
- <sub>`allerg-120`, checked by an AI acting as a specialist</sub>

**Continue colchicine through pregnancy in familial Mediterranean fever?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue colchicine / Continue and stop the interleukin-1 blocker if possible / Continue both when attacks are severe
- *It depends on:* attacks off treatment, urine protein or amyloidosis, kidney and liver function, weeks of pregnancy, interleukin-1 blocker use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR (rheumatology): reproductive health in rheumatic disease
- *Documents:* [EULAR/PReS endorsed recommendations for the management of familial Mediterranean fever (FMF):…](https://doi.org/10.1016/j.ard.2025.01.028) (2025)
- <sub>`allerg-121`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Chronic urticaria</b> (12)</summary>

**Do a skin biopsy for chronic hives with unusual features?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No biopsy, treat as chronic urticaria / Skin biopsy / Blood tests for autoinflammatory disease first
- *It depends on:* hives lasting over a day, bruising or pain, fever or joint pain, low complement, response to antihistamines, normal inflammatory markers
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: chronic urticaria
- *Documents:* [The International Guideline for the Definition, Classification, Diagnosis and Management of…](https://doi.org/10.1111/all.70210) (2026)
- <sub>`allerg-022`, checked by an AI acting as a specialist</sub>

**Order blood tests for chronic hives when the history and exam are otherwise normal?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* No tests and treat / Blood count and inflammation marker only / Add thyroid antibody and total IgE in specialist care
- *It depends on:* weeks of hives, fever, joint pain or weight loss, hives over a day or bruising, response to antihistamines, thyroid symptoms, patient worry
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: chronic urticaria
- *Documents:* [The International Guideline for the Definition, Classification, Diagnosis and Management of…](https://doi.org/10.1111/all.70210) (2026)
- <sub>`allerg-123`, checked by an AI acting as a specialist</sub>

**Add an advanced drug now, or raise the antihistamine dose further?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Raise the same antihistamine / Add an advanced drug now / Switch to another nonsedating antihistamine
- *It depends on:* urticaria control test score, weekly hive score, current dose, sedation, angioedema, sleep and work impact
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AAAAI/ACAAI: chronic urticaria
- *Documents:* [Chronic Urticaria Guidelines: 2026-2027w AAAAI/ACAAI Joint Task Force (JTF) on Practice…](https://doi.org/10.1016/j.anai.2026.11.022) (2026); [The International Guideline for the Definition, Classification, Diagnosis and Management of…](https://doi.org/10.1111/all.70210) (2026)
- <sub>`allerg-023`, checked by an AI acting as a specialist</sub>

**Give a short oral steroid course for a severe flare of chronic hives?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Raise the antihistamine without steroids / Short steroid course then stop / Bring forward an advanced drug
- *It depends on:* antihistamine dose already reached, severe swelling, diabetes, mood or infection risk, steroid courses this year, advanced drug already planned
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: chronic urticaria
- *Documents:* [Chronic Urticaria Guidelines: 2026-2027w AAAAI/ACAAI Joint Task Force (JTF) on Practice…](https://doi.org/10.1016/j.anai.2026.11.022) (2026); [The International Guideline for the Definition, Classification, Diagnosis and Management of…](https://doi.org/10.1111/all.70210) (2026)
- <sub>`allerg-124`, checked by an AI acting as a specialist</sub>

**Prescribe epinephrine and restrict swimming for a patient with cold-triggered hives?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Avoid cold triggers with a daily antihistamine / Also carry epinephrine and swim only with a companion / Stop open-water swimming and refer
- *It depends on:* past faintness or breathing trouble with cold, reaction to cold water or cold food, ice test time, swimming habits, planned surgery or cold fluids, asthma
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: chronic urticaria
- *Documents:* [The International Guideline for the Definition, Classification, Diagnosis and Management of…](https://doi.org/10.1111/all.70210) (2026)
- <sub>`allerg-125`, checked by an AI acting as a specialist</sub>

**Start cyclosporine for chronic hives after advanced drugs have failed?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Try another approved advanced drug first / Cyclosporine for a limited course / Recheck the diagnosis with a skin biopsy
- *It depends on:* which advanced drugs tried and for how long, kidney function, blood pressure, pregnancy plans, low total IgE, interacting drugs, hives over a day
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: chronic urticaria
- *Documents:* [Chronic Urticaria Guidelines: 2026-2027w AAAAI/ACAAI Joint Task Force (JTF) on Practice…](https://doi.org/10.1016/j.anai.2026.11.022) (2026); [The International Guideline for the Definition, Classification, Diagnosis and Management of…](https://doi.org/10.1111/all.70210) (2026)
- <sub>`allerg-126`, checked by an AI acting as a specialist</sub>

**Which advanced drug should follow when antihistamines fail in chronic spontaneous urticaria?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Omalizumab / Dupilumab / Remibrutinib
- *It depends on:* age, total IgE, asthma or eczema, bleeding risk or blood thinners, pregnancy plans, needle tolerance
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: chronic urticaria; FDA: remibrutinib label
- *Documents:* [Chronic Urticaria Guidelines: 2026-2027w AAAAI/ACAAI Joint Task Force (JTF) on Practice…](https://doi.org/10.1016/j.anai.2026.11.022) (2026); [The International Guideline for the Definition, Classification, Diagnosis and Management of…](https://doi.org/10.1111/all.70210) (2026)
- <sub>`allerg-024`, checked by an AI acting as a specialist</sub>

**Which treatment follows antihistamines for an adult with hives from skin stroking?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Raise the antihistamine / Remibrutinib / Omalizumab off label
- *It depends on:* provocation test, antihistamine dose reached, coexisting spontaneous hives, bleeding risk, pregnancy plans, daily impact
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: remibrutinib label
- *Documents:* [The International Guideline for the Definition, Classification, Diagnosis and Management of…](https://doi.org/10.1111/all.70210) (2026); [FDA Approves Rhapsido as First Treatment for Symptomatic Dermographism in Adults](https://www.hmpgloballearningnetwork.com/site/thederm/fda-alerts/fda-approves-rhapsido-first-treatment-symptomatic-dermographism-adults) (2026)
- <sub>`allerg-025`, checked by an AI acting as a specialist</sub>

**Which treatment for chronic hives in pregnancy when a standard antihistamine fails?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Raise a well-studied nonsedating antihistamine / Start or continue omalizumab / Short oral steroid course for a severe flare
- *It depends on:* trimester, drug before pregnancy, severity and swelling, blood pressure or diabetes, itch pattern that suggests a pregnancy rash or bile problem
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: chronic urticaria
- *Documents:* [The International Guideline for the Definition, Classification, Diagnosis and Management of…](https://doi.org/10.1111/all.70210) (2026)
- <sub>`allerg-127`, checked by an AI acting as a specialist</sub>

**Which treatment next for a young child with chronic hives despite raised antihistamines?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Keep the raised antihistamine and review / Dupilumab / Omalizumab off label under 12 / Look for autoinflammatory disease first
- *It depends on:* age and weight, licensed age of each drug, fever or joint pain, hives set off by cold or pressure, sleep and school loss, needle fear
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: chronic urticaria; FDA: dupilumab label
- *Documents:* [Chronic Urticaria Guidelines: 2026-2027w AAAAI/ACAAI Joint Task Force (JTF) on Practice…](https://doi.org/10.1016/j.anai.2026.11.022) (2026); [The International Guideline for the Definition, Classification, Diagnosis and Management of…](https://doi.org/10.1111/all.70210) (2026)
- <sub>`allerg-128`, checked by an AI acting as a specialist</sub>

**Raise the omalizumab dose or switch drugs when chronic hives persist?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Wait and complete a fair trial / Raise the dose or shorten the interval off label / Switch to dupilumab or remibrutinib
- *It depends on:* months on treatment, control score, partial or no response, total IgE and body weight, bleeding risk, asthma or eczema
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: chronic urticaria
- *Documents:* [Chronic Urticaria Guidelines: 2026-2027w AAAAI/ACAAI Joint Task Force (JTF) on Practice…](https://doi.org/10.1016/j.anai.2026.11.022) (2026); [The International Guideline for the Definition, Classification, Diagnosis and Management of…](https://doi.org/10.1111/all.70210) (2026)
- <sub>`allerg-129`, checked by an AI acting as a specialist</sub>

**Step down treatment once chronic hives have been clear for months?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue and review in 3 to 6 months / Lower the antihistamine step by step / Space out or stop the advanced drug first
- *It depends on:* months clear, current drug and dose, past relapse on stopping, side effects, pregnancy plans, cost
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: chronic urticaria
- *Documents:* [The International Guideline for the Definition, Classification, Diagnosis and Management of…](https://doi.org/10.1111/all.70210) (2026)
- <sub>`allerg-130`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Common variable immunodeficiency</b> (10)</summary>

**Add long-term azithromycin to immunoglobulin when bronchiectasis keeps flaring in antibody deficiency?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Raise trough IgG and improve airway clearance first / Add azithromycin / Use another preventive antibiotic
- *It depends on:* flares per year, trough IgG, nontuberculous mycobacteria culture, QT interval, hearing, airway clearance in use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI/CIS: inborn errors of immunity
- *Documents:* [2025 Inborn errors of immunity practice parameter](https://www.aaaai.org/Aaaai/media/Media-Library-PDFs/Allergist%20Resources/Statements%20and%20Practice%20Parameters/2025-Inborn-errors-of-immunity-pp.pdf) (2026); [Treatment and management of primary antibody deficiency: German interdisciplinary…](https://doi.org/10.1002/eji.202048713) (2020)
- <sub>`allerg-131`, checked by an AI acting as a specialist</sub>

**Biopsy or watch an enlarged lymph node in common variable immunodeficiency?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Watch with repeat imaging / PET to pick a node then remove it / Needle core biopsy now
- *It depends on:* growth rate, size and site, fever or weight loss, lactate dehydrogenase, single or widespread nodes, known gene defect
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI/CIS: inborn errors of immunity
- *Documents:* [2025 Inborn errors of immunity practice parameter](https://www.aaaai.org/Aaaai/media/Media-Library-PDFs/Allergist%20Resources/Statements%20and%20Practice%20Parameters/2025-Inborn-errors-of-immunity-pp.pdf) (2026); [Multidisciplinary Delphi consensus on malignancy screening in patients with common variable…](https://doi.org/10.3389/fimmu.2026.1897051) (2026)
- <sub>`allerg-132`, checked by an AI acting as a specialist</sub>

**Biopsy the liver for rising liver enzymes or a large spleen in common variable immunodeficiency?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Virus tests, ultrasound and stiffness scan then watch / Biopsy through the neck vein with pressures / Trial of steroid without biopsy
- *It depends on:* alkaline phosphatase, platelets, liver stiffness, virus tests by DNA or RNA, varices, current drugs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI/CIS: inborn errors of immunity
- *Documents:* [2025 Inborn errors of immunity practice parameter](https://www.aaaai.org/Aaaai/media/Media-Library-PDFs/Allergist%20Resources/Statements%20and%20Practice%20Parameters/2025-Inborn-errors-of-immunity-pp.pdf) (2026)
- <sub>`allerg-133`, checked by an AI acting as a specialist</sub>

**Biopsy the lung when scans suggest granulomatous lung disease in common variable immunodeficiency?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Lung wash then diagnose without biopsy / Surgical or cryobiopsy / Biopsy a node instead
- *It depends on:* typical or atypical pattern, infection tests on lung wash, gas transfer, platelets, growing nodule, node that is easier to reach
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI/CIS: inborn errors of immunity
- *Documents:* [Clinical practice guideline for the diagnosis of granulomatous-lymphocytic interstitial lung…](https://doi.org/10.1183/13993003.02224-2025) (2026)
- <sub>`allerg-134`, checked by an AI acting as a specialist</sub>

**Order a chest CT in a newly diagnosed adult with common variable immunodeficiency and no lung symptoms?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* High-resolution CT for all / Lung function first and CT if abnormal / Chest X-ray only
- *It depends on:* lung function with gas transfer, past pneumonias, large spleen or nodes, low platelets, prior scans, age and pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI/CIS: inborn errors of immunity
- *Documents:* [Clinical practice guideline for the diagnosis of granulomatous-lymphocytic interstitial lung…](https://doi.org/10.1183/13993003.02224-2025) (2026); [2025 Inborn errors of immunity practice parameter](https://www.aaaai.org/Aaaai/media/Media-Library-PDFs/Allergist%20Resources/Statements%20and%20Practice%20Parameters/2025-Inborn-errors-of-immunity-pp.pdf) (2026)
- <sub>`allerg-135`, checked by an AI acting as a specialist</sub>

**Which next step for chronic diarrhea and weight loss in common variable immunodeficiency?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Repeat stool molecular tests and treat infection / Scopes with biopsies / Trial of budesonide after infection is excluded
- *It depends on:* giardia and norovirus tests, villous flattening on biopsy, albumin, celiac risk genes, recent antibiotics, medicines
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI/CIS: inborn errors of immunity
- *Documents:* [2025 Inborn errors of immunity practice parameter](https://www.aaaai.org/Aaaai/media/Media-Library-PDFs/Allergist%20Resources/Statements%20and%20Practice%20Parameters/2025-Inborn-errors-of-immunity-pp.pdf) (2026)
- <sub>`allerg-136`, checked by an AI acting as a specialist</sub>

**Diagnose common variable immunodeficiency, or wait, in a child under 4 with low IgG?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Call it transient and retest / Gene test now / Treat infections under a provisional label
- *It depends on:* IgG, IgA and IgM trend, vaccine responses, serious infections, B-cell count, family history or autoimmunity, protein loss
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI/CIS: inborn errors of immunity
- *Documents:* [2025 Inborn errors of immunity practice parameter](https://www.aaaai.org/Aaaai/media/Media-Library-PDFs/Allergist%20Resources/Statements%20and%20Practice%20Parameters/2025-Inborn-errors-of-immunity-pp.pdf) (2026)
- <sub>`allerg-137`, checked by an AI acting as a specialist</sub>

**Plan closer organ checks when early tests in common variable immunodeficiency point to complications?**

- *When:* Risk and prognosis · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Yearly visit with blood tests / Add scheduled lung function and liver and spleen scans / Refer to a center with lung, liver and blood specialists
- *It depends on:* naive T-cell count, memory B-cell count, IgM and IgA levels, large spleen or nodes, low platelets or red cells, liver tests, gas transfer
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI/CIS: inborn errors of immunity
- *Documents:* [Immunologic biomarkers of noninfectious complications and overall survival in common variable…](https://doi.org/10.1016/j.jaci.2025.10.020) (2026); [Multidisciplinary Delphi consensus on malignancy screening in patients with common variable…](https://doi.org/10.3389/fimmu.2026.1897051) (2026)
- <sub>`allerg-252`, draft</sub>

**Which next treatment when low platelets return after steroids in common variable immunodeficiency?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Rituximab with immunoglobulin / Thrombopoietin-type drug / High-dose immunoglobulin / Spleen removal as a last resort
- *It depends on:* bleeding, platelet count, spleen size and lymphoma check, infections, trough IgG, gene result
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI/CIS: inborn errors of immunity
- *Documents:* [2025 Inborn errors of immunity practice parameter](https://www.aaaai.org/Aaaai/media/Media-Library-PDFs/Allergist%20Resources/Statements%20and%20Practice%20Parameters/2025-Inborn-errors-of-immunity-pp.pdf) (2026); [Treatment and management of primary antibody deficiency: German interdisciplinary…](https://doi.org/10.1002/eji.202048713) (2020)
- <sub>`allerg-138`, checked by an AI acting as a specialist</sub>

**Which treatment for granulomatous lung disease in common variable immunodeficiency?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Optimize immunoglobulin and observe / Rituximab plus azathioprine or mycophenolate / Steroid course / Abatacept if a CTLA4 pathway defect
- *It depends on:* symptoms, fall in gas transfer, infection excluded, trough IgG, gene such as CTLA4, other organ disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI/CIS: inborn errors of immunity
- *Documents:* [2025 Inborn errors of immunity practice parameter](https://www.aaaai.org/Aaaai/media/Media-Library-PDFs/Allergist%20Resources/Statements%20and%20Practice%20Parameters/2025-Inborn-errors-of-immunity-pp.pdf) (2026)
- <sub>`allerg-139`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Contact dermatitis</b> (8)</summary>

**Patch test for metal allergy before a joint replacement or other implant?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* No testing and standard implant / Patch test before surgery / Choose a low-nickel implant without testing
- *It depends on:* past rash from jewelry or metal, earlier implant failure, alloy planned, urgency of surgery, alternative alloy available
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: contact dermatitis
- *Documents:* [Contact dermatitis: a practice parameter-update 2015](https://doi.org/10.1016/j.jaip.2015.02.009) (2015)
- <sub>`allerg-065`, checked by an AI acting as a specialist</sub>

**Order patch testing for eczema that persists on the hands, face or eyelids?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Patch test now / Trial of avoidance and topical treatment first / Refer for expanded patch testing
- *It depends on:* rash distribution, job and hobby exposures, response to avoiding suspects, atopic eczema history, current steroid or immune drug use, duration
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: contact dermatitis
- *Documents:* [Contact dermatitis: a practice parameter-update 2015](https://doi.org/10.1016/j.jaip.2015.02.009) (2015); [European Society of Contact Dermatitis Guideline for Diagnostic Patch Testing-Recommendations…](https://doi.org/10.1111/cod.70195) (2026)
- <sub>`allerg-066`, checked by an AI acting as a specialist</sub>

**Patch test for steroid allergy when dermatitis worsens on a steroid cream?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Patch test steroids and cream ingredients / Switch to a different steroid class and watch / Use a non-steroid cream and review
- *It depends on:* which steroid and base, better when stopped, preservatives in the cream, skin infection or rosacea, nasal or inhaled steroid reactions, length of use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: contact dermatitis; American Contact Dermatitis Society: patch testing
- *Documents:* [Contact dermatitis: a practice parameter-update 2015](https://doi.org/10.1016/j.jaip.2015.02.009) (2015)
- <sub>`allerg-140`, checked by an AI acting as a specialist</sub>

**Patch test now while on immune-suppressing treatment, or lower it first?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Test now and note possible false negatives / Lower prednisone or hold cyclosporine then test / Test now and repeat off treatment if negative
- *It depends on:* drug and dose, dupilumab or prednisone or cyclosporine, steroid cream on the back, flare risk if stopped, recent sun or light treatment, urgency for work
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: contact dermatitis; American Contact Dermatitis Society: patch testing
- *Documents:* [Contact dermatitis: a practice parameter-update 2015](https://doi.org/10.1016/j.jaip.2015.02.009) (2015); [European Society of Contact Dermatitis Guideline for Diagnostic Patch Testing-Recommendations…](https://doi.org/10.1111/cod.70195) (2026)
- <sub>`allerg-141`, checked by an AI acting as a specialist</sub>

**Which patch test series should a patient with suspected contact allergy have?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Ready-made standard panel / Expanded series / Expanded series plus the patient's own products
- *It depends on:* job, own products and cosmetics, rash site, prior negative standard panel, age, implants or dental materials
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: contact dermatitis; FDA: allergen patch test label
- *Documents:* [Contact dermatitis: a practice parameter-update 2015](https://doi.org/10.1016/j.jaip.2015.02.009) (2015); [European Society of Contact Dermatitis Guideline for Diagnostic Patch Testing-Recommendations…](https://doi.org/10.1111/cod.70195) (2026)
- <sub>`allerg-026`, checked by an AI acting as a specialist</sub>

**Blame the current rash on a positive patch test result?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Avoid the allergen and see if the rash clears / Test the actual product on the skin for days / Look for another cause and retest
- *It depends on:* allergen found in the patient's own products, rash site matches contact, strength of the reaction, reading day, many positives at once, job exposure
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: contact dermatitis; American Contact Dermatitis Society: patch testing
- *Documents:* [Contact dermatitis: a practice parameter-update 2015](https://doi.org/10.1016/j.jaip.2015.02.009) (2015)
- <sub>`allerg-142`, checked by an AI acting as a specialist</sub>

**Which step for a rash under a glucose sensor or insulin pump?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Move sites and add a barrier film / Change the device brand or tape / Patch test to adhesive chemicals and device parts
- *It depends on:* itch or blisters matching the adhesive, days until rash, device brand and tape used, skin infection, reliance on the device, past glue or acrylate allergy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: diabetes technology
- <sub>`allerg-143`, checked by an AI acting as a specialist</sub>

**Add a late patch test reading about a week after placement?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* read at the usual two visits / add a late reading at about a week / ask for dated photos and recall if positive
- *It depends on:* patches placed on which day, metals, steroids or antibiotics in the series, older age, doubtful early reaction, travel distance, photos possible
- *AI:* ■ acts. Today: early research
- *Guidance to check:* American Contact Dermatitis Society: patch testing
- <sub>`allerg-278`, draft</sub>

</details>

<details>
<summary><b>DiGeorge syndrome</b> (3)</summary>

**Start pneumocystis prevention in a baby with DiGeorge syndrome before T-cell results are back?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start prevention now / Wait for T-cell counts within days / Use a non-sulfa alternative
- *It depends on:* lymphocyte count, newborn screen result, age, jaundice, planned heart surgery, G6PD or sulfa concerns
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI/CIS: inborn errors of immunity
- *Documents:* [2025 Inborn errors of immunity practice parameter](https://www.aaaai.org/Aaaai/media/Media-Library-PDFs/Allergist%20Resources/Statements%20and%20Practice%20Parameters/2025-Inborn-errors-of-immunity-pp.pdf) (2026)
- <sub>`allerg-144`, checked by an AI acting as a specialist</sub>

**Refer a baby with DiGeorge syndrome and almost no T cells for thymus implant?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Cultured thymus tissue implant / Repeat counts under protection first / Matched sibling cell transplant
- *It depends on:* naive T-cell count on repeat, gene or syndrome, rash or high T cells suggesting atypical form, heart surgery timing, cytomegalovirus, matched sibling
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAAAI/ACAAI/CIS: inborn errors of immunity; FDA: cultured thymus tissue label
- *Documents:* [2025 Inborn errors of immunity practice parameter](https://www.aaaai.org/Aaaai/media/Media-Library-PDFs/Allergist%20Resources/Statements%20and%20Practice%20Parameters/2025-Inborn-errors-of-immunity-pp.pdf) (2026); [European Society for Immunodeficiencies guidelines for the management of patients with…](https://doi.org/10.1016/j.jaci.2024.07.031) (2024)
- <sub>`allerg-145`, checked by an AI acting as a specialist</sub>

**Repeat immune tests in a child or adult with 22q11.2 deletion who has been well?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat at set ages / Test only if infections or autoimmunity appear / Discharge from immunology
- *It depends on:* last T-cell count and IgG, new infections, autoimmune disease or low platelets, live vaccines due, age, planned surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: 22q11.2 deletion syndrome health supervision; AAAAI/ACAAI/CIS: inborn errors of immunity
- *Documents:* [2025 Inborn errors of immunity practice parameter](https://www.aaaai.org/Aaaai/media/Media-Library-PDFs/Allergist%20Resources/Statements%20and%20Practice%20Parameters/2025-Inborn-errors-of-immunity-pp.pdf) (2026); [Updated clinical practice recommendations for managing children with 22q11.2 deletion syndrome](https://doi.org/10.1016/j.gim.2022.11.006) (2023)
- <sub>`allerg-146`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Drug allergy</b> (26)</summary>

**Give a vaccine to someone allergic to gelatin, polyethylene glycol or another ingredient?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Give as usual with standard observation / Give under allergist supervision / Use a product without the ingredient
- *It depends on:* ingredient and proof of allergy, past anaphylaxis, vaccines tolerated before, disease risk now, product without the ingredient, supervised site
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: adverse reactions to vaccines; CDC: vaccine contraindications
- *Documents:* [Updated guidance regarding the risk of allergic reactions to COVID-19 vaccines and recommended…](https://doi.org/10.1016/j.jaci.2023.05.019) (2023); [The adverse reactions to vaccines practice parameter 10 years on-what have we learned?](https://doi.org/10.1016/j.anai.2022.01.026) (2022)
- <sub>`allerg-147`, checked by an AI acting as a specialist</sub>

**Give the next vaccine dose after an immediate reaction to an earlier dose?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Give as usual with observation / Skin test then full or graded doses / Use a product without the suspect ingredient / Skip if already protected
- *It depends on:* time to onset, anaphylaxis features, shared ingredient, doses still needed, titers, disease risk now
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: adverse reactions to vaccines; CDC: vaccine contraindications
- *Documents:* [The adverse reactions to vaccines practice parameter 10 years on-what have we learned?](https://doi.org/10.1016/j.anai.2022.01.026) (2022)
- <sub>`allerg-061`, checked by an AI acting as a specialist</sub>

**Clear up a penicillin allergy label during pregnancy, or leave it until after birth?**

- *When:* Choose tests · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Oral challenge during prenatal care / Skin test, then challenge / Wait until after birth and use a safe alternative
- *It depends on:* reaction type and years since, group B strep or syphilis result, weeks of pregnancy, planned cesarean, asthma control, clinic able to treat reactions
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI: penicillin allergy testing in pregnancy; ACOG: group B streptococcal disease
- *Documents:* [Penicillin Allergy Delabeling Can and Should Be Performed in Pregnant Patients: A Work Group…](https://doi.org/10.1016/j.jaip.2026.01.046) (2026)
- <sub>`allerg-148`, checked by an AI acting as a specialist</sub>

**Give an oral penicillin challenge without skin testing first?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Direct oral challenge / Skin test then challenge / Remove the label on history alone / Keep the label and refer
- *It depends on:* PEN-FAST items, years since reaction, anaphylaxis or blistering, treatment needed then, pregnancy, unstable heart or lung disease
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AAAAI/ACAAI: drug allergy
- *Documents:* [Drug Allergy Practice Parameter Updates to Incorporate Into Your Clinical Practice](https://doi.org/10.1016/j.jaip.2022.12.002) (2023); [Pearls for practice from the 2022 joint task force drug allergy practice parameter](https://doi.org/10.1097/mop.0000000000001240) (2023)
- *Also faced in:* [Infectious disease](infectious-disease.md), [Medication safety and care transitions](medication-safety-and-care-transitions.md)
- <sub>`allerg-027`, checked by an AI acting as a specialist</sub>

**Give one supervised amoxicillin dose to a child with a past mild rash, or test further?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* One supervised dose / One supervised dose, then a few days at home / Skin test first after an immediate severe reaction / No challenge after blistering
- *It depends on:* time to rash, hives or flat spots, fever or joint swelling, blisters or mouth sores, years since, parent worry
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: drug allergy
- *Documents:* [Drug Allergy Practice Parameter Updates to Incorporate Into Your Clinical Practice](https://doi.org/10.1016/j.jaip.2022.12.002) (2023); [Pearls for practice from the 2022 joint task force drug allergy practice parameter](https://doi.org/10.1097/mop.0000000000001240) (2023)
- <sub>`allerg-149`, checked by an AI acting as a specialist</sub>

**Test for local anesthetic allergy after a bad reaction at the dentist?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Reassure and use the drug again when it was a faint / Skin test and supervised injection / Use another agent for urgent work
- *It depends on:* seconds or hours to onset, fainting or fast heartbeat, hives or wheeze, epinephrine in the product, latex or antiseptic contact, dental work due
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: drug allergy
- *Documents:* [Drug allergy: A 2022 practice parameter update](https://doi.org/10.1016/j.jaci.2022.08.028) (2022)
- *Also faced in:* [Dental and oral health](dental-and-oral-health.md)
- <sub>`allerg-150`, checked by an AI acting as a specialist</sub>

**Which hospital patients with a penicillin allergy label should be tested first?**

- *When:* Choose tests · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* see today / refer to a later clinic / remove from record after history alone / leave the label and do not test
- *It depends on:* infection needing a beta-lactam now, years since the reaction, severe skin or organ reaction, treatment needed then, antihistamine use, discharge date
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AAAAI/ACAAI: drug allergy; IDSA: antibiotic stewardship
- *Documents:* [Development and Validation of a Penicillin Allergy Clinical Decision Rule (PEN-FAST)](https://doi.org/10.1001/jamainternmed.2020.0403) (2020)
- <sub>`allerg-293`, draft</sub>

**Do a rapid drug desensitization in the infusion clinic, on a ward or in intensive care?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Infusion clinic with one-to-one nursing / Monitored ward bed / Intensive care
- *It depends on:* severity of the first reaction, low blood pressure or airway swelling then, asthma control, beta blocker use, heart and lung reserve, pregnancy, one-to-one nursing available
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: drug allergy
- *Documents:* [Drug allergy: A 2022 practice parameter update](https://doi.org/10.1016/j.jaci.2022.08.028) (2022)
- <sub>`allerg-258`, draft</sub>

**Challenge or desensitize when a patient with a past sulfa antibiotic rash needs it?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* One- or two-step challenge / Slow desensitization / Use another drug
- *It depends on:* rash type and severity, blisters or organ damage, HIV status, years since, equal alternative drug, urgency
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: drug allergy
- *Documents:* [Drug Allergy Practice Parameter Updates to Incorporate Into Your Clinical Practice](https://doi.org/10.1016/j.jaip.2022.12.002) (2023)
- <sub>`allerg-151`, checked by an AI acting as a specialist</sub>

**Challenge or desensitize with aspirin when a heart patient reports a past aspirin reaction?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Low-dose aspirin challenge / Rapid desensitization / Use another antiplatelet drug alone
- *It depends on:* type of past reaction, asthma or nasal polyps, chronic hives, urgency of stent or heart attack, drugs involved, years since reaction
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: drug allergy
- *Documents:* [Drug Allergy Practice Parameter Updates to Incorporate Into Your Clinical Practice](https://doi.org/10.1016/j.jaip.2022.12.002) (2023)
- <sub>`allerg-067`, checked by an AI acting as a specialist</sub>

**Desensitize or skin test first when a pregnant patient with syphilis reports penicillin allergy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Skin test and treat if negative / Desensitize in hospital / Oral challenge if the history is low risk
- *It depends on:* reaction history, weeks of pregnancy, syphilis stage, skin testing available today, risk of loss to follow-up, fetal findings
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: syphilis in pregnancy; AAAAI/ACAAI: drug allergy
- *Documents:* [Penicillin Allergy Delabeling Can and Should Be Performed in Pregnant Patients: A Work Group…](https://doi.org/10.1016/j.jaip.2026.01.046) (2026)
- <sub>`allerg-029`, checked by an AI acting as a specialist</sub>

**Desensitize, rechallenge or switch after an infusion reaction to chemotherapy or an antibody drug?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Rechallenge at a slower rate with premedication / Rapid desensitization / Switch drug
- *It depends on:* reaction severity and timing, cycle number, tryptase during the reaction, skin test result, drug class, alternatives of equal benefit
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: drug allergy
- *Documents:* [Drug Allergy Practice Parameter Updates to Incorporate Into Your Clinical Practice](https://doi.org/10.1016/j.jaip.2022.12.002) (2023); [Pearls for practice from the 2022 joint task force drug allergy practice parameter](https://doi.org/10.1097/mop.0000000000001240) (2023)
- <sub>`allerg-068`, checked by an AI acting as a specialist</sub>

**Give cefazolin before surgery to a patient who reports a severe penicillin allergy?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Give cefazolin / Use a non-beta-lactam antibiotic / Test for penicillin allergy before elective surgery
- *It depends on:* reaction type and timing, blistering or organ damage, named penicillin, cephalosporins tolerated since, resistant staph risk, type of surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: drug allergy; ASHP/IDSA: surgical antibiotic prophylaxis
- *Documents:* [Drug allergy: A 2022 practice parameter update](https://doi.org/10.1016/j.jaci.2022.08.028) (2022)
- *Also faced in:* [Anesthesia and pain](anesthesia-and-pain.md), [General surgery and trauma](general-surgery-and-trauma.md)
- <sub>`allerg-028`, checked by an AI acting as a specialist</sub>

**Which beta-lactam is safe after an immediate reaction to a cephalosporin?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Cephalosporin with a different side chain after testing or challenge / Penicillin after a negative test / Carbapenem / Drug from another class
- *It depends on:* named drug and its side chain, severity, years since, penicillins or carbapenems tolerated since, skin test access, infection urgency
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: drug allergy
- *Documents:* [Drug Allergy Practice Parameter Updates to Incorporate Into Your Clinical Practice](https://doi.org/10.1016/j.jaip.2022.12.002) (2023)
- <sub>`allerg-152`, checked by an AI acting as a specialist</sub>

**Which pain reliever is safe after hives or swelling from an anti-inflammatory tablet?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* COX-2 blocker with a supervised first dose / Different anti-inflammatory after a challenge / Acetaminophen only for now / Challenge the same drug when the history is weak
- *It depends on:* one drug or several unrelated ones, chronic hives, asthma or nasal polyps, minutes to onset, kidney or ulcer disease, need for aspirin
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: drug allergy
- *Documents:* [Drug Allergy Practice Parameter Updates to Incorporate Into Your Clinical Practice](https://doi.org/10.1016/j.jaip.2022.12.002) (2023); [Pearls for practice from the 2022 joint task force drug allergy practice parameter](https://doi.org/10.1097/mop.0000000000001240) (2023)
- *Also faced in:* [Medication safety and care transitions](medication-safety-and-care-transitions.md)
- <sub>`allerg-153`, checked by an AI acting as a specialist</sub>

**Which step for an itchy rash on clopidogrel soon after a heart stent?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue with antihistamine or short steroid course / Switch to ticagrelor / Desensitize when no other drug fits
- *It depends on:* weeks since the stent, rash type, blisters or fever, past reaction to a related drug, bleeding risk, other new drugs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: clopidogrel label
- <sub>`allerg-154`, checked by an AI acting as a specialist</sub>

**Is one supervised test dose enough, or are several days of the drug needed?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* single dose with a watch period / single dose then days at home / no challenge, avoid the drug
- *It depends on:* delay from dose to past rash, severity, drug class, length of the planned course, age, can report symptoms from home
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: drug allergy
- *Documents:* [Drug allergy: A 2022 practice parameter update](https://doi.org/10.1016/j.jaci.2022.08.028) (2022)
- <sub>`allerg-295`, draft</sub>

**Carry on a desensitized drug at full dose after doses were missed?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* next dose as usual / repeat the desensitization / switch drug
- *It depends on:* hours since the last dose, drug half-life, severity of the first reaction, course still needed, monitored bed, other drug option
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAAAI/ACAAI: drug allergy
- <sub>`allerg-296`, draft</sub>

**Hold a beta blocker or ACE inhibitor before a planned drug or food challenge?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* hold briefly with the prescriber's agreement / continue and do the challenge with extra readiness / avoid the challenge
- *It depends on:* reason for the drug, heart rhythm or recent heart attack, past reaction severity, half-life, challenge urgency, blood pressure today
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAAAI/ACAAI: drug allergy; AAAAI: oral food challenge
- <sub>`allerg-297`, draft</sub>

**Place an intravenous line before this drug or food challenge?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* no line, equipment ready / place a line first / move to a hospital unit
- *It depends on:* past low blood pressure or severe reaction, age, hard veins, infant at risk of repeated vomiting, setting and staff skill, dose steps planned
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI: oral food challenge; AAAAI/ACAAI: drug allergy
- <sub>`allerg-298`, draft</sub>

**Slow the drip or stop it when vancomycin or an opioid causes flushing and itch?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Pause, then restart slower without an allergy label / Stop and give epinephrine for anaphylaxis signs / Change drug when it recurs at a slow rate
- *It depends on:* infusion speed, blood pressure and breathing, hives, minutes from start, other drugs just given, past doses tolerated
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: vancomycin label; AAAAI/ACAAI: drug allergy
- *Documents:* [Drug allergy: A 2022 practice parameter update](https://doi.org/10.1016/j.jaci.2022.08.028) (2022); [Pearls for practice from the 2022 joint task force drug allergy practice parameter](https://doi.org/10.1097/mop.0000000000001240) (2023)
- *Also faced in:* [Medication safety and care transitions](medication-safety-and-care-transitions.md)
- <sub>`allerg-155`, checked by an AI acting as a specialist</sub>

**Stop a needed antibiotic when a mild widespread rash appears after several days?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue with daily skin checks / Switch to an unrelated antibiotic / Stop and check for organ involvement
- *It depends on:* fever, mouth or eye sores, skin pain or blisters, facial swelling, eosinophils and liver tests, days of treatment left
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: drug allergy
- *Documents:* [Drug allergy: A 2022 practice parameter update](https://doi.org/10.1016/j.jaci.2022.08.028) (2022)
- <sub>`allerg-030`, checked by an AI acting as a specialist</sub>

**What next when a reaction breaks through during chemotherapy desensitization?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Pause, treat and finish more slowly / Add steps and premedication next cycle / Add omalizumab off label / Switch the cancer drug
- *It depends on:* severity, step reached, tryptase, treatment goal, cycles left, equal alternative drug, asthma or beta blocker
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAAAI/ACAAI: drug allergy
- *Documents:* [Drug allergy: A 2022 practice parameter update](https://doi.org/10.1016/j.jaci.2022.08.028) (2022)
- <sub>`allerg-156`, checked by an AI acting as a specialist</sub>

**Remove a low-risk penicillin label during this hospital stay, or refer for later?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Pharmacist-led oral challenge before discharge / Remove by history alone when penicillin was taken safely since / Refer to an allergy clinic
- *It depends on:* risk score items, stable heart and lungs, antihistamine use, pharmacist or nurse program, antibiotic needed now, consent
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AAAAI/ACAAI: drug allergy
- *Documents:* [Drug Allergy Practice Parameter Updates to Incorporate Into Your Clinical Practice](https://doi.org/10.1016/j.jaip.2022.12.002) (2023)
- <sub>`allerg-157`, checked by an AI acting as a specialist</sub>

**Which drugs to bar for good after a severe blistering or organ-damaging reaction?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Bar the culprit and close relatives for life / Specialist skin or patch tests months later to name the culprit / Allow a distant relative after specialist review
- *It depends on:* suspect drugs and start dates, organs involved, gene marker, close chemical relatives, future need for that class, months since recovery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAAAI/ACAAI: drug allergy
- *Documents:* [Drug Allergy Practice Parameter Updates to Incorporate Into Your Clinical Practice](https://doi.org/10.1016/j.jaip.2022.12.002) (2023)
- <sub>`allerg-158`, checked by an AI acting as a specialist</sub>

**Which step when a cleared penicillin allergy comes back in the record?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* delete it with a note in every record / call the pharmacy and family doctor / recheck the history for a new reaction first
- *It depends on:* test date and report seen, which record shows it, new reaction since, pharmacy list, patient's own belief, other drugs in the class
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: drug allergy
- <sub>`allerg-294`, draft</sub>

</details>

<details>
<summary><b>Food allergy</b> (24)</summary>

**Add a protein component blood test when a peanut or tree nut test is positive?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Component test, then decide on challenge / Supervised challenge without it / Treat as allergic when the history is clear
- *It depends on:* past reaction or none, size of skin test, whole-food blood level, birch pollen allergy, age, access to food challenge
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: food allergy
- <sub>`allerg-159`, checked by an AI acting as a specialist</sub>

**Do an oral food challenge now for a child with a falling food IgE level?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Challenge now under supervision / Component or basophil test first / Repeat tests in a year / Keep avoiding the food
- *It depends on:* food-specific IgE and trend, skin test size, component results, time since last reaction and its severity, asthma control, family wishes
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AAAAI: oral food challenge
- <sub>`allerg-032`, checked by an AI acting as a specialist</sub>

**Order a skin test, a blood test or a feeding challenge after a first reaction to a food?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Skin test to the suspect food / Blood test to the suspect food / Both when the first is unclear / Supervised challenge when the history is weak
- *It depends on:* time from eating to symptoms, foods in that meal, severity, eczema over test sites, antihistamines that cannot be stopped, food eaten safely since
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: food allergy
- *Documents:* [Food allergy testing guidance and coding](https://college.acaai.org/food-allergy-testing-guidance-and-coding/) (2026)
- <sub>`allerg-160`, checked by an AI acting as a specialist</sub>

**Order food allergy tests for a child with stubborn eczema but no immediate reactions?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Improve skin care without food tests / Test only the suspected food / Refer to an allergist
- *It depends on:* eczema severity, skin care adherence, timing of flares after food, foods eaten without trouble, growth, parent plans to cut foods
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: food allergy
- *Documents:* [Atopic Dermatitis and Food Allergy: Best Practices and Knowledge Gaps-A Work Group Report from…](https://doi.org/10.1016/j.jaip.2021.12.037) (2022)
- <sub>`allerg-031`, checked by an AI acting as a specialist</sub>

**Take a food away when a child tests positive but eats it without symptoms?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Keep the food in the diet / Supervised challenge if it has not been eaten lately / Repeat the history and drop unneeded tests
- *It depends on:* amounts eaten and how often, date last eaten, eczema flares, level of the test, nutrition and growth, reason the test was ordered
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: food allergy
- *Documents:* [Food allergy testing guidance and coding](https://college.acaai.org/food-allergy-testing-guidance-and-coding/) (2026)
- <sub>`allerg-161`, checked by an AI acting as a specialist</sub>

**Is a severe reaction likely enough to move a food challenge from the office to a hospital unit?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Office challenge with trained staff / Hospital unit with IV access ready / Put it off until asthma is controlled
- *It depends on:* severity of past reactions, asthma control and lung function today, food IgE level, which food, age, trained staff and emergency equipment on site, distance to hospital
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI: oral food challenge
- <sub>`allerg-250`, draft</sub>

**Avoid all seafood, or only the group that caused an adult's first reaction?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Avoid the culprit group only / Test and challenge the other groups first / Avoid all until seen by an allergist
- *It depends on:* species eaten, time to onset, test results for fish and shellfish, dust mite allergy, spoiled fish signs, raw fish eaten
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: food allergy
- <sub>`allerg-162`, checked by an AI acting as a specialist</sub>

**Avoid every food with a "may contain" label, or accept some?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Avoid all such foods / Accept selected low-risk products / Set a personal limit after a supervised challenge
- *It depends on:* past reaction to trace amounts, amount tolerated in a challenge, asthma control, product type, age and risk-taking, diet limits
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: food allergy
- <sub>`allerg-163`, checked by an AI acting as a specialist</sub>

**Let a child allergic to one tree nut eat the others?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Keep eating nuts already tolerated / Test, then supervised challenge for the rest / Avoid all nuts for now
- *It depends on:* which nut caused the reaction, test results for each nut, nuts already eaten safely, close pairs such as cashew and pistachio, home cross-contact, family wishes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: food allergy
- <sub>`allerg-164`, checked by an AI acting as a specialist</sub>

**Prescribe epinephrine to a person whose mouth itches with raw fruit or nuts?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No device, avoid the raw form / Prescribe a device after a shared decision / Component or fresh-food test first
- *It depends on:* any symptoms beyond the mouth, food type including nuts or soy drink, acid blocker use, past stomach surgery, asthma, pollen allergy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI: pollen-food allergy syndrome
- *Documents:* [An International Delphi Consensus on the Management of Pollen-Food Allergy Syndrome: A Work…](https://doi.org/10.1016/j.jaip.2024.09.037) (2024)
- <sub>`allerg-165`, checked by an AI acting as a specialist</sub>

**Relax food avoidance, or add oral immunotherapy, while a patient is on omalizumab?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Keep strict avoidance / Allow set small amounts after a passed challenge / Add oral immunotherapy off label in a specialist clinic
- *It depends on:* foods involved, amount tolerated in a supervised challenge, doses missed, asthma control, epinephrine carried, plan if the drug stops
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI: omalizumab for food allergy; FDA: omalizumab label
- *Documents:* [The use and implementation of omalizumab as food allergy treatment: Consensus-based guidance…](https://doi.org/10.1016/j.jaci.2024.09.031) (2025); [OMLYCLO (omalizumab-igec) prescribing information](https://www.accessdata.fda.gov/drugsatfda_docs/label/2026/761399s004lbl.pdf) (2025)
- <sub>`allerg-166`, checked by an AI acting as a specialist</sub>

**Should a breastfeeding mother cut out a food that her baby is allergic to?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Mother keeps eating the food / Mother stops it for a short trial, then retries / Dietitian-led avoidance when reactions repeat
- *It depends on:* reactions within hours of breastfeeding, baby's growth, severity of eczema, mother's nutrition, number of foods, age of baby
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: food allergy
- <sub>`allerg-167`, checked by an AI acting as a specialist</sub>

**Start oral immunotherapy for one food in a preschool child, or wait?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start with measured everyday food / Avoid and retest yearly / Omalizumab with avoidance / Join a trial of another route
- *It depends on:* which food and chance of outgrowing it, asthma control, swallowing trouble or eosinophilic esophagitis, active severe eczema, family schedule, trained clinic nearby
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: food allergy; CSACI: oral immunotherapy
- *Documents:* [CSACI guidelines for the ethical, evidence-based and patient-oriented clinical practice of…](https://doi.org/10.1186/s13223-020-0413-7) (2020); [With Palforzia Ending, What’s Next for Peanut Allergy Patients?](https://allergyasthmanetwork.org/news/palforzia-discontinued/) (2026)
- <sub>`allerg-168`, checked by an AI acting as a specialist</sub>

**Tell a patient with alpha-gal syndrome to avoid dairy and gelatin as well as red meat?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Avoid mammal meat only / Avoid meat and dairy / Avoid meat, dairy, gelatin and animal-derived medicines
- *It depends on:* reactions to dairy or gelatin, reaction severity, symptoms after stopping meat, gelatin-containing medicines, ongoing tick bites, nutrition
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: alpha-gal syndrome
- <sub>`allerg-034`, checked by an AI acting as a specialist</sub>

**Which treatment beyond avoidance suits a child with several food allergies?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Avoidance with epinephrine / Omalizumab / Oral immunotherapy using measured everyday foods / Omalizumab followed by oral immunotherapy
- *It depends on:* age, number of foods, total IgE and weight, asthma control, eosinophilic esophagitis, family ability to dose daily
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: omalizumab label; AAAAI/ACAAI: food allergy
- *Documents:* [The use and implementation of omalizumab as food allergy treatment: Consensus-based guidance…](https://doi.org/10.1016/j.jaci.2024.09.031) (2025); [CSACI guidelines for the ethical, evidence-based and patient-oriented clinical practice of…](https://doi.org/10.1186/s13223-020-0413-7) (2020); [With Palforzia Ending, What’s Next for Peanut Allergy Patients?](https://allergyasthmanetwork.org/news/palforzia-discontinued/) (2026)
- <sub>`allerg-033`, checked by an AI acting as a specialist</sub>

**Aim for protection from accidental bites, or for eating the food freely?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Avoidance with epinephrine and no treatment / Treatment aimed at bite protection / Oral immunotherapy aimed at full servings
- *It depends on:* child's and family's wishes, fear and social limits, past severe reaction, chance of outgrowing it, asthma control, daily dosing and visit burden
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* CSACI: oral immunotherapy
- *Documents:* [CSACI guidelines for the ethical, evidence-based and patient-oriented clinical practice of…](https://doi.org/10.1186/s13223-020-0413-7) (2020)
- <sub>`allerg-263`, draft</sub>

**Give, cut or skip a home oral immunotherapy dose on a day of fever or hard exercise?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Give the usual dose away from exercise / Give a lower dose / Skip today and resume / Restart in clinic after several missed days
- *It depends on:* fever or stomach illness, asthma symptoms, doses missed in a row, dose level, past dose reactions, sleep loss or pain reliever use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CSACI: oral immunotherapy
- *Documents:* [CSACI guidelines for the ethical, evidence-based and patient-oriented clinical practice of…](https://doi.org/10.1186/s13223-020-0413-7) (2020)
- <sub>`allerg-169`, checked by an AI acting as a specialist</sub>

**Start baked milk or egg at home, or in clinic, for a child allergic to the unheated food?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Supervised challenge in clinic / Stepwise introduction at home / Keep avoiding all forms
- *It depends on:* past anaphylaxis, asthma, component IgE to casein or ovomucoid, skin test size, trace exposures tolerated, family confidence
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: food allergy
- <sub>`allerg-035`, checked by an AI acting as a specialist</sub>

**Raise the oral immunotherapy dose at today's visit, repeat it or step back?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* raise today / stay on the same dose longer / step back / pause and review
- *It depends on:* missed doses, symptoms since last visit, asthma control, fever or infection today, belly pain or vomiting, exercise near doses
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CSACI: oral immunotherapy
- *Documents:* [CSACI guidelines for the ethical, evidence-based and patient-oriented clinical practice of…](https://doi.org/10.1186/s13223-020-0413-7) (2020)
- <sub>`allerg-290`, draft</sub>

**Restart oral immunotherapy at home or in clinic after several missed days?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* same dose at home / lower dose at home / supervised dose in clinic
- *It depends on:* number of days missed, current dose, past reactions, asthma now, reason for the gap, distance to emergency care
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CSACI: oral immunotherapy
- *Documents:* [CSACI guidelines for the ethical, evidence-based and patient-oriented clinical practice of…](https://doi.org/10.1186/s13223-020-0413-7) (2020)
- <sub>`allerg-291`, draft</sub>

**Change oral immunotherapy when repeated vomiting or trouble swallowing starts?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Lower the dose and slow the steps / Pause and refer for endoscopy / Stop for good / Continue with diet therapy under a stomach specialist
- *It depends on:* timing after doses, food sticking, weight loss, dose level, asthma control, how much the family values treatment
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CSACI: oral immunotherapy
- *Documents:* [CSACI guidelines for the ethical, evidence-based and patient-oriented clinical practice of…](https://doi.org/10.1186/s13223-020-0413-7) (2020)
- <sub>`allerg-170`, checked by an AI acting as a specialist</sub>

**Continue omalizumab for food allergy after the first months, or stop it?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue with yearly review / Supervised challenge to check benefit / Stop for no benefit and return to strict avoidance / Switch to oral immunotherapy
- *It depends on:* accidental reactions since starting, goals agreed at the start, supervised challenge result, months on treatment, weight and IgE changes, other conditions it treats
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI: omalizumab for food allergy; FDA: omalizumab label
- *Documents:* [The use and implementation of omalizumab as food allergy treatment: Consensus-based guidance…](https://doi.org/10.1016/j.jaci.2024.09.031) (2025)
- <sub>`allerg-171`, checked by an AI acting as a specialist</sub>

**Refer for psychological help when fear of food allergy limits a child or parent?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Teaching and supervised exposure in the allergy clinic / Refer to a mental health professional / School plan for bullying plus counseling
- *It depends on:* school or social avoidance, food refusal or weight loss, bullying, panic about safe foods, past severe reaction, access to a therapist
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI: mental health care in food allergy
- *Documents:* [Integration of Mental Health Care into Food Allergy Practices: A Work Group Report of the…](https://doi.org/10.1016/j.jaip.2025.08.034) (2025)
- <sub>`allerg-172`, checked by an AI acting as a specialist</sub>

**Which classroom food rule to request for a child with food allergy?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* hand washing and no food sharing / allergen-aware table with friends / ban the food in one classroom / usual seating
- *It depends on:* child's age and hand-to-mouth habits, past reaction route, other allergic children, staff training, risk of bullying, meal setting
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: food allergies in schools; AAAAI: school food allergy
- <sub>`allerg-292`, draft</sub>

</details>

<details>
<summary><b>Food challenge</b> (5)</summary>

**Go ahead with today's food challenge or rebook it?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* go ahead / start late after a recheck / rebook with advice on medicines
- *It depends on:* fever, wheeze or hives today, last antihistamine or asthma reliever dose, eczema flare, food prepared correctly, emergency staff and drugs ready, parent anxiety
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI: oral food challenge
- <sub>`allerg-285`, draft</sub>

**Which children on the food challenge waiting list should go first?**

- *When:* Dose and deliver · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* next open slot / routine slot after repeat tests / group day for low-risk foods
- *It depends on:* chance of passing by recent tests, nutrition or growth concern, important food for the family, age window, number of foods avoided, time waited
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`allerg-288`, draft</sub>

**Stop the food challenge, wait or give the next dose when mild symptoms appear?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* wait and recheck before deciding / repeat the same dose / give the next dose / stop and treat
- *It depends on:* symptom type and number of body parts, objective or felt only, time since last dose, past reaction severity, asthma, age
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAAAI: oral food challenge
- <sub>`allerg-286`, draft</sub>

**Keep a child in clinic longer after the last food challenge dose?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* usual watch after a pass / longer watch after a treated reaction / move to the emergency department
- *It depends on:* passed or reacted, epinephrine given, delayed type of food reaction, asthma, distance from emergency care, past late symptoms
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAAAI: oral food challenge
- <sub>`allerg-287`, draft</sub>

**Which step when a child passed a food challenge but is not eating the food?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* coach small regular servings / dietitian or psychology visit / supervised feeding visit / return to full avoidance after review
- *It depends on:* weeks since the pass, which food, dislike or fear, parent confidence, tiny reactions reported, allergy label still in the school record
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CSACI: regular ingestion after food introduction
- <sub>`allerg-289`, draft</sub>

</details>

<details>
<summary><b>Food protein enterocolitis</b> (4)</summary>

**Bring in a child who starts vomiting hours after a known enterocolitis trigger?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Fluids by mouth and close watch at home / Ondansetron from the home plan, then recheck / Emergency department now with IV fluids
- *It depends on:* number of vomits, pallor or floppiness, able to drink, age, past shock, ondansetron at home, distance to hospital
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAAAI: food protein-induced enterocolitis syndrome
- *Documents:* [International consensus guidelines for the diagnosis and management of food protein-induced…](https://doi.org/10.1016/j.jaci.2016.12.966) (2017)
- <sub>`allerg-173`, checked by an AI acting as a specialist</sub>

**Treat an infant's profuse vomiting hours after a new food as food protein enterocolitis?**

- *When:* Triage · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Fluids and ondansetron with observation / Add sepsis workup and antibiotics / Urgent imaging and surgical review
- *It depends on:* age, food and delay, pallor or low blood pressure, fever, bilious vomiting or bloody stool, similar past episodes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAAAI: food protein-induced enterocolitis syndrome
- *Documents:* [International consensus guidelines for the diagnosis and management of food protein-induced…](https://doi.org/10.1016/j.jaci.2016.12.966) (2017)
- <sub>`allerg-036`, checked by an AI acting as a specialist</sub>

**Which new foods should an infant try next after food protein enterocolitis to one food?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Lower-risk foods one at a time at home / Supervised first tastes of higher-risk foods / Dietitian-led plan when several foods fail
- *It depends on:* trigger food, number of triggers, severity of the episode, eczema or positive allergy tests, growth and texture skills, family anxiety
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI: food protein-induced enterocolitis syndrome
- *Documents:* [International consensus guidelines for the diagnosis and management of food protein-induced…](https://doi.org/10.1016/j.jaci.2016.12.966) (2017)
- <sub>`allerg-174`, checked by an AI acting as a specialist</sub>

**Retry the trigger food now, or wait, after food protein enterocolitis?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Supervised challenge with IV access ready / Supervised challenge without a line after mild episodes / Wait and review in several months
- *It depends on:* months since last reaction, severity and need for IV fluids, blood or skin test to the food, accidental exposures, age, value of the food in the diet
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI: food protein-induced enterocolitis syndrome
- *Documents:* [International consensus guidelines for the diagnosis and management of food protein-induced…](https://doi.org/10.1016/j.jaci.2016.12.966) (2017)
- <sub>`allerg-175`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Hereditary angioedema</b> (19)</summary>

**Give preventive treatment before dental work or surgery in hereditary angioedema?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* C1 inhibitor beforehand / No extra dose with on-demand drug ready / Do the procedure in hospital with both
- *It depends on:* procedure near the airway, past procedure attacks, current long-term prevention, on-demand drug available, intubation planned
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Canadian Hereditary Angioedema Network: hereditary angioedema
- *Documents:* [The International/Canadian hereditary angioedema guideline](https://doi.org/10.1186/s13223-025-00999-8) (2026); [The 2025 WAO Guidelines for the classification, diagnosis, and treatment of hereditary…](https://doi.org/10.1016/j.waojou.2026.101335) (2026)
- <sub>`allerg-037`, checked by an AI acting as a specialist</sub>

**Go to hospital after treating a swelling attack at home?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Emergency department now for any throat or tongue swelling / Stay home with a second dose at hand for a limb attack / Second dose at home, then hospital if no better
- *It depends on:* throat or tongue involved, minutes since the dose, improving or spreading, second dose at hand, severe belly pain or vomiting, distance from care, past airway tube
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Canadian Hereditary Angioedema Network: hereditary angioedema
- *Documents:* [The International/Canadian hereditary angioedema guideline](https://doi.org/10.1186/s13223-025-00999-8) (2026); [The 2025 WAO Guidelines for the classification, diagnosis, and treatment of hereditary…](https://doi.org/10.1016/j.waojou.2026.101335) (2026)
- <sub>`allerg-260`, draft</sub>

**Order complement tests for recurrent swelling without hives?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* C4 with C1 inhibitor level and function / Stop the suspect drug and observe / Repeat C1 inhibitor function then gene test if normal but suspicion is high
- *It depends on:* response to antihistamines or epinephrine, family history, belly attacks, ACE inhibitor or estrogen use, age at onset, attack length
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Canadian Hereditary Angioedema Network: hereditary angioedema
- *Documents:* [The International/Canadian hereditary angioedema guideline](https://doi.org/10.1186/s13223-025-00999-8) (2026); [The 2025 WAO Guidelines for the classification, diagnosis, and treatment of hereditary…](https://doi.org/10.1016/j.waojou.2026.101335) (2026)
- <sub>`allerg-038`, checked by an AI acting as a specialist</sub>

**Order gene tests for suspected hereditary angioedema with normal C1 inhibitor?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Repeat C1 inhibitor function first / Gene test for the known variants / Trial antihistamine and omalizumab first / Refer to an expert center
- *It depends on:* C1 inhibitor function repeated, family history, estrogen link, failed high-dose antihistamine and omalizumab, throat attacks, other drugs that cause swelling
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Canadian Hereditary Angioedema Network: hereditary angioedema
- *Documents:* [The International/Canadian hereditary angioedema guideline](https://doi.org/10.1186/s13223-025-00999-8) (2026); [The 2025 WAO Guidelines for the classification, diagnosis, and treatment of hereditary…](https://doi.org/10.1016/j.waojou.2026.101335) (2026)
- <sub>`allerg-176`, checked by an AI acting as a specialist</sub>

**Test a baby born to a parent with hereditary angioedema now, or wait?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Gene test now if the variant is known / C1 inhibitor test now and repeat after age one / Treat as affected until tested later
- *It depends on:* family gene variant known, baby's age, swelling or belly attacks, planned surgery, parents' wishes, attack drug available
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Canadian Hereditary Angioedema Network: hereditary angioedema
- *Documents:* [The International/Canadian hereditary angioedema guideline](https://doi.org/10.1186/s13223-025-00999-8) (2026); [The 2025 WAO Guidelines for the classification, diagnosis, and treatment of hereditary…](https://doi.org/10.1016/j.waojou.2026.101335) (2026); [International Guideline on the Diagnosis and Management of Pediatric Patients With Hereditary…](https://doi.org/10.1111/all.70207) (2026)
- <sub>`allerg-177`, checked by an AI acting as a specialist</sub>

**Which tests for swelling with low C1 inhibitor that first starts in later life?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* C1q and C1 inhibitor antibodies with blood protein tests / The same plus CT scan and marrow for lymphoma / Family gene test first
- *It depends on:* age at first attack, family history, C1q level, abnormal protein in blood, weight loss or enlarged nodes, autoimmune disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* World Allergy Organization: hereditary angioedema
- *Documents:* [The 2025 WAO Guidelines for the classification, diagnosis, and treatment of hereditary…](https://doi.org/10.1016/j.waojou.2026.101335) (2026)
- <sub>`allerg-178`, checked by an AI acting as a specialist</sub>

**Supply attack drugs at home to a diagnosed person who has never had an attack?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Supply an attack drug and train now / Supply now and remove triggers such as estrogen / Written plan with the drug held at the nearest hospital
- *It depends on:* C1 inhibitor function confirmed low, relatives with throat attacks, age, surgery or dental work planned, estrogen or ACE inhibitor exposure, distance from emergency care
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Canadian Hereditary Angioedema Network: hereditary angioedema
- *Documents:* [The International/Canadian hereditary angioedema guideline](https://doi.org/10.1186/s13223-025-00999-8) (2026); [The 2025 WAO Guidelines for the classification, diagnosis, and treatment of hereditary…](https://doi.org/10.1016/j.waojou.2026.101335) (2026)
- <sub>`allerg-255`, draft</sub>

**Give C1 inhibitor before childbirth in hereditary angioedema?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Attack drug ready without prevention for a simple vaginal birth / C1 inhibitor before cesarean or instrument birth / C1 inhibitor before any birth after a severe third trimester
- *It depends on:* planned cesarean or vaginal birth, forceps or vacuum likely, attacks in the third trimester, spinal or general anesthesia, attack drug on the ward
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Canadian Hereditary Angioedema Network: hereditary angioedema
- *Documents:* [The International/Canadian hereditary angioedema guideline](https://doi.org/10.1186/s13223-025-00999-8) (2026)
- <sub>`allerg-179`, checked by an AI acting as a specialist</sub>

**Secure the airway or give a targeted drug first for throat swelling in hereditary angioedema?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Targeted drug with airway team standing by / Intubate now / Plasma if no targeted drug is available
- *It depends on:* voice change, stridor, time since onset, targeted drug at hand, past intubation, scope findings
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Canadian Hereditary Angioedema Network: hereditary angioedema
- *Documents:* [The International/Canadian hereditary angioedema guideline](https://doi.org/10.1186/s13223-025-00999-8) (2026); [The 2025 WAO Guidelines for the classification, diagnosis, and treatment of hereditary…](https://doi.org/10.1016/j.waojou.2026.101335) (2026)
- <sub>`allerg-039`, checked by an AI acting as a specialist</sub>

**Start long-term prevention in a child under 12 with hereditary angioedema?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Treat attacks only and review / C1 inhibitor / Lanadelumab / Berotralstat granules
- *It depends on:* age and weight, attack rate, throat or belly attacks, school days lost, vein access, parent able to inject
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Canadian Hereditary Angioedema Network: hereditary angioedema; FDA: berotralstat label
- *Documents:* [The International/Canadian hereditary angioedema guideline](https://doi.org/10.1186/s13223-025-00999-8) (2026); [International Guideline on the Diagnosis and Management of Pediatric Patients With Hereditary…](https://doi.org/10.1111/all.70207) (2026); [Treatment of Hereditary Angioedema (drug guide)](https://www.aaaai.org/Aaaai/media/Media-Library-PDFs/Tools%20for%20the%20Public/Drug%20Guide/Treatment-of-Hereditary-Angioedema.pdf) (2026)
- <sub>`allerg-180`, checked by an AI acting as a specialist</sub>

**Start long-term prevention, or keep treating attacks one by one?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Treat attacks only / Start long-term prevention / Remove triggers and review in a few months
- *It depends on:* attack rate and severity, throat attacks, work or school days lost, access to emergency care, patient wishes, estrogen exposure
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Canadian Hereditary Angioedema Network: hereditary angioedema
- *Documents:* [The International/Canadian hereditary angioedema guideline](https://doi.org/10.1186/s13223-025-00999-8) (2026); [The 2025 WAO Guidelines for the classification, diagnosis, and treatment of hereditary…](https://doi.org/10.1016/j.waojou.2026.101335) (2026)
- <sub>`allerg-041`, checked by an AI acting as a specialist</sub>

**Treat severe belly pain as a swelling attack before getting a scan?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Attack drug now and watch the response / Attack drug now plus ultrasound or CT / Urgent surgical review with the attack drug running
- *It depends on:* same as past attacks or different, fever, rigid belly, pregnancy, blood pressure, hours since onset, attack drug used already
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* World Allergy Organization: hereditary angioedema
- *Documents:* [The 2025 WAO Guidelines for the classification, diagnosis, and treatment of hereditary…](https://doi.org/10.1016/j.waojou.2026.101335) (2026)
- <sub>`allerg-181`, checked by an AI acting as a specialist</sub>

**Which attack drug during pregnancy or breastfeeding in hereditary angioedema?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Plasma-derived C1 inhibitor / Recombinant C1 inhibitor / Icatibant if nothing else works or is at hand
- *It depends on:* attack site, drugs in the home, response before pregnancy, weeks of pregnancy, vein access, breastfeeding
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Canadian Hereditary Angioedema Network: hereditary angioedema
- *Documents:* [The International/Canadian hereditary angioedema guideline](https://doi.org/10.1186/s13223-025-00999-8) (2026)
- <sub>`allerg-182`, checked by an AI acting as a specialist</sub>

**Which birth control for a patient with hereditary angioedema on an estrogen pill?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Progestin-only pill or implant / Hormonal or copper IUD / Barrier method while other options are arranged
- *It depends on:* attacks since starting the pill, current prevention, heavy periods, clot risk, pregnancy plans, past progestin use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Canadian Hereditary Angioedema Network: hereditary angioedema
- *Documents:* [The International/Canadian hereditary angioedema guideline](https://doi.org/10.1186/s13223-025-00999-8) (2026)
- <sub>`allerg-183`, checked by an AI acting as a specialist</sub>

**Which long-term preventive drug fits this patient with hereditary angioedema?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Garadacimab or lanadelumab injection / Donidalorsen injection / Oral berotralstat / C1 inhibitor
- *It depends on:* age, attack rate, needle tolerance, dosing interval wanted, pregnancy plans, liver disease or drug interactions
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Canadian Hereditary Angioedema Network: hereditary angioedema; FDA: donidalorsen label
- *Documents:* [The International/Canadian hereditary angioedema guideline](https://doi.org/10.1186/s13223-025-00999-8) (2026); [The 2025 WAO Guidelines for the classification, diagnosis, and treatment of hereditary…](https://doi.org/10.1016/j.waojou.2026.101335) (2026); [Treatment of Hereditary Angioedema (drug guide)](https://www.aaaai.org/Aaaai/media/Media-Library-PDFs/Tools%20for%20the%20Public/Drug%20Guide/Treatment-of-Hereditary-Angioedema.pdf) (2026)
- <sub>`allerg-042`, checked by an AI acting as a specialist</sub>

**Which on-demand drug should a patient with hereditary angioedema keep at home?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Oral sebetralstat / Icatibant injection / IV C1 inhibitor / Injected drug plus oral drug for different attacks
- *It depends on:* age, past throat attacks, ability to inject, vein access, interacting drugs or liver disease, pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Canadian Hereditary Angioedema Network: hereditary angioedema; FDA: sebetralstat label
- *Documents:* [The International/Canadian hereditary angioedema guideline](https://doi.org/10.1186/s13223-025-00999-8) (2026); [The 2025 WAO Guidelines for the classification, diagnosis, and treatment of hereditary…](https://doi.org/10.1016/j.waojou.2026.101335) (2026)
- <sub>`allerg-040`, checked by an AI acting as a specialist</sub>

**Which step when one dose of attack medicine has not eased the swelling?**

- *When:* Dose and deliver · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* go to emergency now / second dose as labeled while staying watched / call the specialist line and recheck soon
- *It depends on:* site and any throat or voice change, hours since the dose, product limits, doses left, past response, distance to hospital
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* US Hereditary Angioedema Association: treatment
- <sub>`allerg-308`, draft</sub>

**Change long-term prevention when a patient with hereditary angioedema plans pregnancy?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Switch to C1 inhibitor / Stop prevention and treat attacks only / Continue the current drug after shared discussion
- *It depends on:* current preventive drug, androgen use, attack rate in past pregnancies, time until conception, vein or skin route, wish to avoid drugs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Canadian Hereditary Angioedema Network: hereditary angioedema
- *Documents:* [The International/Canadian hereditary angioedema guideline](https://doi.org/10.1186/s13223-025-00999-8) (2026)
- <sub>`allerg-184`, checked by an AI acting as a specialist</sub>

**Taper or stop danazol when moving to a newer preventive drug?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start the new drug then taper danazol / Stop danazol at once for pregnancy or a liver tumor / Stay on the lowest dose with monitoring
- *It depends on:* years on danazol, liver tests and ultrasound, pregnancy or plans for it, cholesterol and blood pressure, attack control, new drug ready to start
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Canadian Hereditary Angioedema Network: hereditary angioedema
- *Documents:* [The International/Canadian hereditary angioedema guideline](https://doi.org/10.1186/s13223-025-00999-8) (2026); [Delphi Consensus on Attenuated Androgen Use for Long-Term Prophylaxis in Hereditary…](https://doi.org/10.1002/clt2.70116) (2025)
- <sub>`allerg-185`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Hypereosinophilia</b> (6)</summary>

**Order heart imaging in a patient with very high eosinophils but no heart symptoms?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Troponin and ECG only / Add an echocardiogram / Add heart MRI even if the echocardiogram is normal / Repeat tests while the count stays high
- *It depends on:* troponin, ECG changes, eosinophil count and weeks raised, PDGFRA result, nerve or clot signs, kidney function for contrast
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: myeloid and lymphoid neoplasms with eosinophilia and tyrosine kinase gene fusions
- *Documents:* [World Health Organization and International Consensus Classification of eosinophilic…](https://doi.org/10.1002/ajh.27287) (2024)
- <sub>`allerg-186`, checked by an AI acting as a specialist</sub>

**Which tests first when eosinophils stay very high and no allergy, drug or worm explains it?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* PDGFRA gene test with vitamin B12 and tryptase / The same plus T-cell flow and clone tests / Bone marrow with full gene panel / Repeat the count and watch
- *It depends on:* repeat count and duration, organ symptoms, spleen size, vitamin B12 and tryptase, abnormal cells on smear, itchy skin disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: myeloid and lymphoid neoplasms with eosinophilia and tyrosine kinase gene fusions
- *Documents:* [World Health Organization and International Consensus Classification of eosinophilic…](https://doi.org/10.1002/ajh.27287) (2024)
- <sub>`allerg-187`, checked by an AI acting as a specialist</sub>

**Lower very high eosinophils with drugs before any organ is affected, or watch?**

- *When:* Risk and prognosis · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Watch with organ checks every few months / Treat now to lower the count / Hematology review before deciding
- *It depends on:* eosinophil count and months raised, troponin and echocardiogram, lung function, PDGFRA gene or abnormal T-cell clone, other blood count changes, drug or worm cause excluded
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: myeloid and lymphoid neoplasms with eosinophilia and tyrosine kinase gene fusions
- *Documents:* [World Health Organization and International Consensus Classification of eosinophilic…](https://doi.org/10.1002/ajh.27287) (2024)
- <sub>`allerg-257`, draft</sub>

**Start a blood thinner for a patient with very high eosinophils and no clot yet?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* No blood thinner and lower the eosinophils fast / Preventive dose while in hospital / Full dose if the heart lining is damaged
- *It depends on:* damage or scarring of the heart lining on imaging, heart pumping strength, eosinophil count and speed of fall, past clots, platelet count and bleeding risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`allerg-188`, checked by an AI acting as a specialist</sub>

**Start steroids before the workup is finished in very high eosinophils with organ symptoms?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Draw key tests then steroids now / Steroids plus ivermectin / Steroids plus imatinib when a PDGFRA gene neoplasm is suspected / Finish urgent tests first while monitored in hospital
- *It depends on:* troponin and heart scan, nerve or lung symptoms, eosinophil count with blast cells, travel and parasite risk, tryptase and vitamin B12, blood samples drawn
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: myeloid and lymphoid neoplasms with eosinophilia and tyrosine kinase gene fusions
- *Documents:* [World Health Organization and International Consensus Classification of eosinophilic…](https://doi.org/10.1002/ajh.27287) (2024)
- <sub>`allerg-043`, checked by an AI acting as a specialist</sub>

**Which steroid-sparing drug for hypereosinophilic syndrome without a PDGFRA gene change?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Mepolizumab / Benralizumab / Hydroxyurea or interferon / Stay on low-dose prednisone
- *It depends on:* flares when prednisone is lowered, age, abnormal T-cell clone, organs involved, blood cancer signs, pregnancy plans
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: mepolizumab label; FDA: benralizumab label
- *Documents:* [World Health Organization and International Consensus Classification of eosinophilic…](https://doi.org/10.1002/ajh.27287) (2024); [FDA approves Fasenra for hypereosinophilic syndrome](https://www.epocrates.com/online/article/fda-approves-fasenra-for-hypereosinophilic-syndrome) (2026)
- <sub>`allerg-189`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Hypersensitivity pneumonitis exposure</b> (1)</summary>

**Test the home or workplace when no cause is found for hypersensitivity pneumonitis?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Detailed exposure questionnaire again / Antibody blood test for suspected exposures / Home or worksite inspection by a specialist / Trial away from the home or job
- *It depends on:* birds, feather bedding, hot tub, damp or farm exposure, symptoms easing on holiday, job tasks, antibody blood results, disease getting worse
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATS: hypersensitivity pneumonitis diagnosis
- *Documents:* [Diagnosis of Hypersensitivity Pneumonitis in Adults. An Official ATS/JRS/ALAT Clinical…](https://doi.org/10.1164/rccm.202005-2032st) (2020)
- <sub>`allerg-190`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Immune dysregulation</b> (6)</summary>

**Test for autoimmune lymphoproliferative syndrome in a child with large nodes, spleen and low blood counts?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Double-negative T cells and FAS gene test / Node or marrow biopsy first / Treat as Evans syndrome and watch
- *It depends on:* duration over six months, fever or weight loss, blood film, double-negative T cells, family history, virus tests
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI/CIS: inborn errors of immunity
- *Documents:* [2025 Inborn errors of immunity practice parameter](https://www.aaaai.org/Aaaai/media/Media-Library-PDFs/Allergist%20Resources/Statements%20and%20Practice%20Parameters/2025-Inborn-errors-of-immunity-pp.pdf) (2026)
- <sub>`allerg-191`, checked by an AI acting as a specialist</sub>

**Refer a boy with IPEX syndrome for early transplant, or keep him on immune suppression?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Early transplant / Sirolimus-based suppression / Control inflammation first then transplant
- *It depends on:* organ damage so far, control on current drugs, nutrition, best donor match, FOXP3 variant, new autoimmune disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAAAI/ACAAI/CIS: inborn errors of immunity
- *Documents:* [2025 Inborn errors of immunity practice parameter](https://www.aaaai.org/Aaaai/media/Media-Library-PDFs/Allergist%20Resources/Statements%20and%20Practice%20Parameters/2025-Inborn-errors-of-immunity-pp.pdf) (2026)
- <sub>`allerg-192`, checked by an AI acting as a specialist</sub>

**Start a JAK inhibitor for STAT1 or STAT3 gain-of-function disease?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start with antiviral prevention / Antifungal and immunoglobulin alone / Use it as a bridge to transplant
- *It depends on:* fungal or viral infection now, autoimmunity severity, clot and heart risk, liver tests, tuberculosis screen, transplant plan
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI/CIS: inborn errors of immunity
- *Documents:* [2025 Inborn errors of immunity practice parameter](https://www.aaaai.org/Aaaai/media/Media-Library-PDFs/Allergist%20Resources/Statements%20and%20Practice%20Parameters/2025-Inborn-errors-of-immunity-pp.pdf) (2026)
- <sub>`allerg-193`, checked by an AI acting as a specialist</sub>

**Which lasting treatment for low blood counts in autoimmune lymphoproliferative syndrome?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Sirolimus / Mycophenolate / Observe if counts are safe
- *It depends on:* cell lines affected, bleeding or infection, steroid response, kidney function and lipids, pregnancy plans, spleen size
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI/CIS: inborn errors of immunity
- *Documents:* [2025 Inborn errors of immunity practice parameter](https://www.aaaai.org/Aaaai/media/Media-Library-PDFs/Allergist%20Resources/Statements%20and%20Practice%20Parameters/2025-Inborn-errors-of-immunity-pp.pdf) (2026)
- <sub>`allerg-194`, checked by an AI acting as a specialist</sub>

**Which treatment for activated PI3K delta syndrome with large nodes or low counts?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Leniolisib / Sirolimus / Transplant / Immunoglobulin and antibiotics alone
- *It depends on:* age 4 or over and weight at least 27 kg, liver disease, pregnancy or contraception, interacting drugs, lymphoma excluded, donor match
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: leniolisib label; AAAAI/ACAAI/CIS: inborn errors of immunity
- *Documents:* [2025 Inborn errors of immunity practice parameter](https://www.aaaai.org/Aaaai/media/Media-Library-PDFs/Allergist%20Resources/Statements%20and%20Practice%20Parameters/2025-Inborn-errors-of-immunity-pp.pdf) (2026); [FDA approves first treatment for children aged 4-11 years with APDS, a rare genetic disorder…](https://www.fda.gov/drugs/news-events-human-drugs/fda-approves-first-treatment-children-aged-4-11-years-apds-rare-genetic-disorder-immune-system) (2026)
- <sub>`allerg-195`, checked by an AI acting as a specialist</sub>

**Which treatment for immune disease from CTLA4 or LRBA deficiency?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Abatacept / Sirolimus / Abatacept as a bridge to transplant / Monitor a carrier who is well
- *It depends on:* organs involved, Epstein-Barr virus load, infections, response to steroids, donor match, live vaccines due
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI/CIS: inborn errors of immunity
- *Documents:* [2025 Inborn errors of immunity practice parameter](https://www.aaaai.org/Aaaai/media/Media-Library-PDFs/Allergist%20Resources/Statements%20and%20Practice%20Parameters/2025-Inborn-errors-of-immunity-pp.pdf) (2026)
- <sub>`allerg-196`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Immune system tests</b> (6)</summary>

**Repeat a failed pneumococcal response with another vaccine or lab method before calling it abnormal?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Accept as abnormal / Measure stored before and after samples together by one method / Test response to a different vaccine
- *It depends on:* titers before vaccine, vaccine type given, weeks between samples, same lab used, age under 2, steroid or B-cell drug use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI: vaccine response testing in immunodeficiency; AAAAI/ACAAI/CIS: inborn errors of immunity
- *Documents:* [2025 Inborn errors of immunity practice parameter](https://www.aaaai.org/Aaaai/media/Media-Library-PDFs/Allergist%20Resources/Statements%20and%20Practice%20Parameters/2025-Inborn-errors-of-immunity-pp.pdf) (2026)
- <sub>`allerg-197`, checked by an AI acting as a specialist</sub>

**Which next step for a lasting low lymphocyte count in an adult without HIV?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Drug review and repeat / T-cell subset counts / Search for lymphoma, sarcoidosis or protein loss
- *It depends on:* count on repeat, steroid or other drugs, weight loss or nodes, protein loss, opportunistic infection, family history
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI/CIS: inborn errors of immunity
- *Documents:* [2025 Inborn errors of immunity practice parameter](https://www.aaaai.org/Aaaai/media/Media-Library-PDFs/Allergist%20Resources/Statements%20and%20Practice%20Parameters/2025-Inborn-errors-of-immunity-pp.pdf) (2026)
- <sub>`allerg-198`, checked by an AI acting as a specialist</sub>

**Which next test when first immune tests are normal but infections stay severe or unusual?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Complement function / Neutrophil oxidative burst / Gene panel or exome / Look again for a local cause
- *It depends on:* organism such as meningococcus, staph, mold or mycobacteria, site, age at onset, family history, inflammation or autoimmunity
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI/CIS: inborn errors of immunity
- *Documents:* [2025 Inborn errors of immunity practice parameter](https://www.aaaai.org/Aaaai/media/Media-Library-PDFs/Allergist%20Resources/Statements%20and%20Practice%20Parameters/2025-Inborn-errors-of-immunity-pp.pdf) (2026)
- <sub>`allerg-199`, checked by an AI acting as a specialist</sub>

**Draw antibody tests before the first immunoglobulin or blood product?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* draw first, then treat now / add tests to a stored sample / treat now and use tests that stay valid
- *It depends on:* urgency of treatment, tests already stored, plasma or transfusion given lately, infection tests also needed, lab add-on time, child's blood volume
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI/CIS: inborn errors of immunity
- <sub>`allerg-305`, draft</sub>

**Draw live-cell immune tests today, or wait for a day the sample can arrive fresh?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* draw now with urgent transport / draw on the next safe shipping day / send the patient to the testing center
- *It depends on:* courier and holiday times, laboratory cut-off, baby's illness, steroids about to start, distance to the laboratory, chance to draw again
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Clinical Immunology Society: diagnostic laboratory testing
- <sub>`allerg-306`, draft</sub>

**Does an abnormal neutrophil burst test mean chronic granulomatous disease?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Repeat on a fresh sample / Confirm by gene and protein tests / Start prevention while confirming
- *It depends on:* sample age, partial or absent burst, myeloperoxidase or G6PD deficiency, sex and maternal pattern, infection history, recent severe infection
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI/CIS: inborn errors of immunity
- *Documents:* [2025 Inborn errors of immunity practice parameter](https://www.aaaai.org/Aaaai/media/Media-Library-PDFs/Allergist%20Resources/Statements%20and%20Practice%20Parameters/2025-Inborn-errors-of-immunity-pp.pdf) (2026)
- <sub>`allerg-200`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Inborn errors of immunity</b> (19)</summary>

**Add interferon gamma to antibiotic and antifungal prevention in chronic granulomatous disease?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Antibiotic plus antifungal alone / Add interferon gamma / Add interferon gamma while arranging transplant
- *It depends on:* serious infections on prevention, residual oxidase activity, missed doses, fever or mood side effects, pregnancy, matched donor
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI/CIS: inborn errors of immunity; FDA: interferon gamma-1b label
- *Documents:* [2025 Inborn errors of immunity practice parameter](https://www.aaaai.org/Aaaai/media/Media-Library-PDFs/Allergist%20Resources/Statements%20and%20Practice%20Parameters/2025-Inborn-errors-of-immunity-pp.pdf) (2026)
- <sub>`allerg-201`, checked by an AI acting as a specialist</sub>

**Add mold prevention to staph cover in STAT3 hyper-IgE syndrome?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Staph cover alone / Add an antifungal / Add immunoglobulin
- *It depends on:* lung cysts, past mold infection, liver tests, interacting drugs, IgG and vaccine responses, skin abscesses
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI/CIS: inborn errors of immunity
- *Documents:* [2025 Inborn errors of immunity practice parameter](https://www.aaaai.org/Aaaai/media/Media-Library-PDFs/Allergist%20Resources/Statements%20and%20Practice%20Parameters/2025-Inborn-errors-of-immunity-pp.pdf) (2026)
- <sub>`allerg-202`, checked by an AI acting as a specialist</sub>

**Give long-term preventive antibiotics to a person with complement deficiency, or vaccines alone?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Vaccines plus standby antibiotics / Vaccines plus daily penicillin / Daily penicillin for a set period then review
- *It depends on:* component missing, past meningococcal disease, vaccines completed, complement blocker use, access to urgent care, penicillin allergy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI/CIS: inborn errors of immunity; CDC: meningococcal vaccination
- *Documents:* [2025 Inborn errors of immunity practice parameter](https://www.aaaai.org/Aaaai/media/Media-Library-PDFs/Allergist%20Resources/Statements%20and%20Practice%20Parameters/2025-Inborn-errors-of-immunity-pp.pdf) (2026); [European Society for Immunodeficiencies (ESID) and European Reference Network on Rare Primary…](https://doi.org/10.1007/s10875-020-00754-1) (2020)
- <sub>`allerg-203`, checked by an AI acting as a specialist</sub>

**Test a healthy brother, sister or mother once a family immune gene is found?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Test now even if well / Offer the mother carrier testing and counseling first / Wait until symptoms or adulthood
- *It depends on:* age, inheritance pattern, live vaccines due, past infections, pregnancy plans, being considered as a donor
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAAAI/ACAAI/CIS: inborn errors of immunity
- *Documents:* [2025 Inborn errors of immunity practice parameter](https://www.aaaai.org/Aaaai/media/Media-Library-PDFs/Allergist%20Resources/Statements%20and%20Practice%20Parameters/2025-Inborn-errors-of-immunity-pp.pdf) (2026)
- <sub>`allerg-204`, checked by an AI acting as a specialist</sub>

**Order an immune workup for a child or adult with repeated infections?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Blood count, antibodies and vaccine titers / Add T-cell counts and neutrophil test / Look for a local cause first / Observe
- *It depends on:* number, site and organisms, growth, family history or autoimmunity, HIV status, immune-suppressing drugs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI/CIS: inborn errors of immunity
- *Documents:* [2025 Inborn errors of immunity practice parameter](https://www.aaaai.org/Aaaai/media/Media-Library-PDFs/Allergist%20Resources/Statements%20and%20Practice%20Parameters/2025-Inborn-errors-of-immunity-pp.pdf) (2026)
- <sub>`allerg-044`, checked by an AI acting as a specialist</sub>

**Use CT in a person with ataxia telangiectasia or a similar repair defect, or image another way?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* MRI or ultrasound instead / Low-dose CT when the result changes care / Standard CT only in an emergency with no alternative
- *It depends on:* question the scan must answer, MRI or ultrasound available, urgency, past radiation, confirmed gene, sedation risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAAAI/ACAAI/CIS: inborn errors of immunity
- *Documents:* [2025 Inborn errors of immunity practice parameter](https://www.aaaai.org/Aaaai/media/Media-Library-PDFs/Allergist%20Resources/Statements%20and%20Practice%20Parameters/2025-Inborn-errors-of-immunity-pp.pdf) (2026)
- <sub>`allerg-205`, checked by an AI acting as a specialist</sub>

**Which genetic test should come first in a suspected inborn immune disorder?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Single-gene test / Gene panel / Exome sequencing / Whole genome sequencing
- *It depends on:* affected relative's known gene, clinical pattern, nonimmune features, turnaround needed for transplant, prior negative panel, coverage
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI/CIS: inborn errors of immunity
- *Documents:* [2025 Inborn errors of immunity practice parameter](https://www.aaaai.org/Aaaai/media/Media-Library-PDFs/Allergist%20Resources/Statements%20and%20Practice%20Parameters/2025-Inborn-errors-of-immunity-pp.pdf) (2026)
- <sub>`allerg-045`, checked by an AI acting as a specialist</sub>

**Treat an immune gene variant of uncertain meaning as the cause of illness?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Test protein or cell function first / Test parents and affected relatives / Treat by the clinical picture and recheck the variant later
- *It depends on:* match between gene and illness, protein or cell function test, same variant in affected relatives, how rare the variant is, inheritance pattern, harm of waiting for treatment
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI/CIS: inborn errors of immunity
- *Documents:* [2025 Inborn errors of immunity practice parameter](https://www.aaaai.org/Aaaai/media/Media-Library-PDFs/Allergist%20Resources/Statements%20and%20Practice%20Parameters/2025-Inborn-errors-of-immunity-pp.pdf) (2026)
- <sub>`allerg-264`, draft</sub>

**Add interferon gamma for spread mycobacterial infection in an inherited interferon pathway defect?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Antimycobacterial drugs alone / Add interferon gamma / Transplant once infection is controlled / Rituximab if antibodies are the cause
- *It depends on:* gene and receptor loss complete or partial, anti-interferon antibodies, species, response to antibiotics so far, BCG vaccine given, donor match
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI/CIS: inborn errors of immunity
- *Documents:* [2025 Inborn errors of immunity practice parameter](https://www.aaaai.org/Aaaai/media/Media-Library-PDFs/Allergist%20Resources/Statements%20and%20Practice%20Parameters/2025-Inborn-errors-of-immunity-pp.pdf) (2026)
- <sub>`allerg-206`, checked by an AI acting as a specialist</sub>

**Choose gene therapy or transplant for a child with Wiskott-Aldrich or leukocyte adhesion deficiency?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Matched related donor transplant if one exists / FDA-approved gene therapy / Alternative donor transplant / Supportive care for mild disease
- *It depends on:* matched related donor, age 6 months or over, disease severity and gene variant, active infection, bleeding or autoimmunity, chemotherapy fitness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: etuvetidigene autotemcel label; FDA: marnetegragene autotemcel label
- *Documents:* [FDA Approves First Gene Therapy Treatment for Wiskott-Aldrich Syndrome](https://www.fda.gov/news-events/press-announcements/fda-approves-first-gene-therapy-treatment-wiskott-aldrich-syndrome) (2025); [Two Gene Therapy Approvals Expand Options for Rare Immune Disorders as Access Challenges…](https://www.pharmacytimes.com/view/two-gene-therapy-approvals-expand-options-for-rare-immune-disorders-as-access-challenges-persist) (2026)
- <sub>`allerg-047`, checked by an AI acting as a specialist</sub>

**Refer a boy with CD40 ligand deficiency for transplant, or stay on immunoglobulin and prevention?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Transplant early / Continue immunoglobulin and pneumocystis prevention / Treat infection first then transplant
- *It depends on:* age, best donor match, liver or bile duct disease, cryptosporidium, neutrophil count, lung damage
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAAAI/ACAAI/CIS: inborn errors of immunity
- *Documents:* [2025 Inborn errors of immunity practice parameter](https://www.aaaai.org/Aaaai/media/Media-Library-PDFs/Allergist%20Resources/Statements%20and%20Practice%20Parameters/2025-Inborn-errors-of-immunity-pp.pdf) (2026)
- <sub>`allerg-207`, checked by an AI acting as a specialist</sub>

**Refer an adult with a severe inborn immune disorder for transplant, or continue medical treatment?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Transplant center review now / Continue medical treatment and recheck yearly / Targeted drug first as a bridge
- *It depends on:* gene and expected course, organ damage in lung and liver, past lymphoma, active infection, donor match, patient wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAAAI/ACAAI/CIS: inborn errors of immunity
- *Documents:* [2025 Inborn errors of immunity practice parameter](https://www.aaaai.org/Aaaai/media/Media-Library-PDFs/Allergist%20Resources/Statements%20and%20Practice%20Parameters/2025-Inborn-errors-of-immunity-pp.pdf) (2026)
- <sub>`allerg-208`, checked by an AI acting as a specialist</sub>

**Refer for transplant, or keep on prevention, in chronic granulomatous disease?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Early transplant / Antibiotic and antifungal prevention for life / Gene therapy trial
- *It depends on:* residual oxidase activity, serious infections so far, bowel inflammation, age, best donor match, active mold infection
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAAAI/ACAAI/CIS: inborn errors of immunity
- *Documents:* [2025 Inborn errors of immunity practice parameter](https://www.aaaai.org/Aaaai/media/Media-Library-PDFs/Allergist%20Resources/Statements%20and%20Practice%20Parameters/2025-Inborn-errors-of-immunity-pp.pdf) (2026)
- <sub>`allerg-209`, checked by an AI acting as a specialist</sub>

**Start antifungal and antibacterial drugs before cultures return in chronic granulomatous disease?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Antibacterial cover at once with CT / Antibacterial plus mold cover / Mold cover plus steroid after heavy mulch exposure / Biopsy before treatment if stable
- *It depends on:* fever, chest or liver findings, inflammatory markers, current prophylaxis, mulch or soil exposure, oxygen need
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAAAI/ACAAI/CIS: inborn errors of immunity; IDSA: aspergillosis
- *Documents:* [2025 Inborn errors of immunity practice parameter](https://www.aaaai.org/Aaaai/media/Media-Library-PDFs/Allergist%20Resources/Statements%20and%20Practice%20Parameters/2025-Inborn-errors-of-immunity-pp.pdf) (2026)
- <sub>`allerg-046`, checked by an AI acting as a specialist</sub>

**Treat very low platelets in a boy with Wiskott-Aldrich syndrome while he waits for transplant?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Bleeding precautions and observe / Irradiated platelets for bleeding / Thrombopoietin-type drug / Immunoglobulin or steroid if immune destruction
- *It depends on:* active bleeding, platelet count, head injury, antiplatelet antibodies or hemolysis, past splenectomy, time to transplant
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAAAI/ACAAI/CIS: inborn errors of immunity
- *Documents:* [2025 Inborn errors of immunity practice parameter](https://www.aaaai.org/Aaaai/media/Media-Library-PDFs/Allergist%20Resources/Statements%20and%20Practice%20Parameters/2025-Inborn-errors-of-immunity-pp.pdf) (2026)
- <sub>`allerg-210`, checked by an AI acting as a specialist</sub>

**Which treatment for WHIM syndrome with low white cells and infections?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Mavorixafor / Growth factor / Mavorixafor plus immunoglobulin / Immunoglobulin and preventive antibiotics alone
- *It depends on:* age 12 or over, weight, neutrophil and lymphocyte counts, warts, IgG level, pregnancy plans and interacting drugs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI/CIS: inborn errors of immunity; FDA: mavorixafor label
- *Documents:* [2025 Inborn errors of immunity practice parameter](https://www.aaaai.org/Aaaai/media/Media-Library-PDFs/Allergist%20Resources/Statements%20and%20Practice%20Parameters/2025-Inborn-errors-of-immunity-pp.pdf) (2026)
- <sub>`allerg-211`, checked by an AI acting as a specialist</sub>

**Which treatment for bowel inflammation in chronic granulomatous disease?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Steroid course / Azathioprine or vedolizumab to spare steroids / Refer for transplant
- *It depends on:* infection excluded on stool tests and scope, narrowing or fistula, growth, current mold prevention, past steroid courses, matched donor
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI/CIS: inborn errors of immunity
- *Documents:* [2025 Inborn errors of immunity practice parameter](https://www.aaaai.org/Aaaai/media/Media-Library-PDFs/Allergist%20Resources/Statements%20and%20Practice%20Parameters/2025-Inborn-errors-of-immunity-pp.pdf) (2026)
- <sub>`allerg-212`, checked by an AI acting as a specialist</sub>

**Which hospital room for a patient with an inborn immune disorder?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* ordinary single room / filtered-air protective room / airborne isolation room for the patient's infection
- *It depends on:* type of defect, neutrophil and T-cell counts, mold risk or building work, patient's own infection, airborne outbreak on the ward, intensive care need
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: isolation precautions and environmental infection control
- <sub>`allerg-307`, draft</sub>

**Move a young adult with an inborn immune disorder to adult care now, or wait?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Transfer now / Joint clinics before transfer / Delay until stable
- *It depends on:* self-care skills, pending transplant or drug change, adult specialist available, other organ clinics, mental health, insurance change
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* AAAAI/ACAAI/CIS: inborn errors of immunity; AAP: health care transition
- *Documents:* [Recommendations for Transitioning Young People with Primary Immunodeficiency Disorders and…](https://doi.org/10.1007/s10875-024-01838-y) (2024)
- <sub>`allerg-213`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Infant allergy prevention</b> (5)</summary>

**Change a high-risk newborn's formula, or the mother's diet, to prevent food allergy?**

- *When:* Prevent and screen · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Usual maternal diet and ordinary formula if needed / Avoid occasional cow's milk top-ups while breastfeeding / Keep cow's milk formula daily once begun
- *It depends on:* parent or sibling allergy, breastfeeding plans, need for top-up feeds, cow's milk already given regularly, mother's nutrition, cost
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI/CSACI: primary prevention of food allergy
- *Documents:* [Early introduction is not enough: CSACI statement on the importance of ongoing regular…](https://doi.org/10.1186/s13223-023-00814-2) (2023); [A Consensus Approach to the Primary Prevention of Food Allergy Through Nutrition: Guidance…](https://doi.org/10.1016/j.jaip.2020.11.002) (2021)
- <sub>`allerg-214`, checked by an AI acting as a specialist</sub>

**Restart peanut or egg at home when an infant stopped eating it for weeks?**

- *When:* Prevent and screen · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Restart regular small amounts at home / Supervised restart after a long gap with bad eczema / Test first when a reaction is suspected
- *It depends on:* weeks since last eaten, amount tolerated before, new eczema or reaction, age, refusal of texture, allergic sibling
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CSACI: regular allergen feeding for prevention
- *Documents:* [Early introduction is not enough: CSACI statement on the importance of ongoing regular…](https://doi.org/10.1186/s13223-023-00814-2) (2023)
- <sub>`allerg-215`, checked by an AI acting as a specialist</sub>

**Start cooked egg and nut butters along with peanut in an infant with eczema?**

- *When:* Prevent and screen · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Start several allergens at home around six months / Peanut and egg first, then others / Family-requested testing before the first taste
- *It depends on:* age and readiness for solids, eczema severity, past reaction to any food, foods already eaten, family wish for testing, choking risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI/CSACI: primary prevention of food allergy
- *Documents:* [A Consensus Approach to the Primary Prevention of Food Allergy Through Nutrition: Guidance…](https://doi.org/10.1016/j.jaip.2020.11.002) (2021)
- <sub>`allerg-216`, checked by an AI acting as a specialist</sub>

**Test an infant with severe eczema before peanut is first eaten?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Introduce peanut at home without testing / Blood or skin test first / Supervised first feeding in clinic
- *It depends on:* eczema severity, known egg allergy, age, other foods already tolerated, family anxiety, wait for allergy clinic
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NIH: peanut allergy prevention; AAAAI/ACAAI: primary prevention of food allergy
- *Documents:* [A Consensus Approach to the Primary Prevention of Food Allergy Through Nutrition: Guidance…](https://doi.org/10.1016/j.jaip.2020.11.002) (2021); [The Effects of Early Nutritional Interventions on the Development of Atopic Disease in Infants…](https://doi.org/10.1542/peds.2019-0281) (2019)
- *Also faced in:* [Nutrition and obesity medicine](nutrition-and-obesity-medicine.md)
- <sub>`allerg-048`, checked by an AI acting as a specialist</sub>

**Feed peanut in clinic, at home or not yet when an infant's first test is mildly positive?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Supervised feeding soon / Home feeding when the result is trivial / Hold and refer when the result is strongly positive
- *It depends on:* skin test size or blood level, any past symptoms with peanut, eczema severity, age, wait for a supervised visit, egg allergy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NIH: peanut allergy prevention; AAAAI/ACAAI/CSACI: primary prevention of food allergy
- *Documents:* [A Consensus Approach to the Primary Prevention of Food Allergy Through Nutrition: Guidance…](https://doi.org/10.1016/j.jaip.2020.11.002) (2021)
- <sub>`allerg-217`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Insect sting allergy</b> (10)</summary>

**Test for venom allergy after a sting reaction limited to the skin?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* No testing and reassure / Venom skin or blood tests / Tests plus baseline tryptase
- *It depends on:* age, hives beyond the sting site, dizziness or breathing trouble, future sting exposure, heart disease, anxiety
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: stinging insect hypersensitivity
- *Documents:* [Stinging insect hypersensitivity: A practice parameter update 2016](https://doi.org/10.1016/j.anai.2016.10.031) (2017)
- <sub>`allerg-049`, checked by an AI acting as a specialist</sub>

**What next when venom tests are negative after a severe sting reaction?**

- *When:* Diagnose · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Repeat with the other type of test / Retest in one to three months / Check for mast cell disease / Refer for specialist decision on treatment
- *It depends on:* weeks since the sting, skin or blood test used, venoms tested, baseline tryptase, fainting without hives, heart disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: stinging insect hypersensitivity
- *Documents:* [Stinging insect hypersensitivity: A practice parameter update 2016](https://doi.org/10.1016/j.anai.2016.10.031) (2017)
- <sub>`allerg-218`, checked by an AI acting as a specialist</sub>

**Start fire ant shots after a whole-body reaction to a fire ant sting?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Whole-body extract shots / Epinephrine and avoidance only / Wait and review a child with skin-only signs
- *It depends on:* age, skin-only or breathing and blood pressure signs, living in a fire ant area, whole-body extract test, very young or unable to avoid ants, moving away
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: stinging insect hypersensitivity
- *Documents:* [Stinging insect hypersensitivity: A practice parameter update 2016](https://doi.org/10.1016/j.anai.2016.10.031) (2017)
- <sub>`allerg-219`, checked by an AI acting as a specialist</sub>

**Start venom shots after large local swelling or a skin-only reaction?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* No shots and reassurance / Venom shots for frequent exposure or poor quality of life / Epinephrine device without shots
- *It depends on:* age, hives beyond the site, number of stings per year, work exposure, baseline tryptase, effect on daily life
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: stinging insect hypersensitivity
- *Documents:* [Stinging insect hypersensitivity: A practice parameter update 2016](https://doi.org/10.1016/j.anai.2016.10.031) (2017)
- <sub>`allerg-220`, checked by an AI acting as a specialist</sub>

**Keep or change a beta blocker or ACE inhibitor in an older adult starting venom immunotherapy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue the heart drug and start venom shots / Switch drug class with cardiology agreement, then start / Epinephrine and avoidance without venom shots
- *It depends on:* reason for the heart drug, heart failure or past heart attack, severity of sting reaction, baseline tryptase, sting exposure, alternative drugs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: stinging insect hypersensitivity
- *Documents:* [Anaphylaxis: A 2023 practice parameter update](https://doi.org/10.1016/j.anai.2023.09.015) (2024); [Stinging insect hypersensitivity: A practice parameter update 2016](https://doi.org/10.1016/j.anai.2016.10.031) (2017)
- <sub>`allerg-069`, checked by an AI acting as a specialist</sub>

**Treat with every venom that tests positive, or only the likely culprit?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* All venoms with positive tests / Culprit and close relatives only / Component tests first to separate bee from wasp
- *It depends on:* insect seen or stinger left behind, test size for each venom, component results, beekeeping or outdoor work, severity, cost and supply
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: stinging insect hypersensitivity
- *Documents:* [Stinging insect hypersensitivity: A practice parameter update 2016](https://doi.org/10.1016/j.anai.2016.10.031) (2017)
- <sub>`allerg-221`, checked by an AI acting as a specialist</sub>

**Who should get venom shots first when the extract is in short supply?**

- *When:* Dose and deliver · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* full dose on schedule / longer gaps between doses / lower maintenance dose / pause after enough years
- *It depends on:* past severe sting reaction, raised tryptase or mast cell disease, build-up or late maintenance, job or home near hives, years already treated, other maker's product
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAAAI/ACAAI: stinging insect allergy
- <sub>`allerg-284`, draft</sub>

**Stop venom immunotherapy after five years?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop and carry epinephrine / Continue at longer intervals / Continue for life
- *It depends on:* severity of first reaction, honeybee allergy, raised tryptase or mastocytosis, reactions to treatment, field stings since, heart disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: stinging insect hypersensitivity
- *Documents:* [Stinging insect hypersensitivity: A practice parameter update 2016](https://doi.org/10.1016/j.anai.2016.10.031) (2017); [Venom Anaphylaxis](https://doi.org/10.1016/j.iac.2026.01.006) (2026)
- <sub>`allerg-050`, checked by an AI acting as a specialist</sub>

**Which change after a whole-body sting reaction on full-dose venom shots?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Raise the maintenance dose / Add a missing venom after retesting / Look for mast cell disease and continue for life / Add omalizumab off label
- *It depends on:* severity of the new reaction, insect identified, venoms in the current mix, baseline tryptase and KIT blood test, doses missed, honeybee allergy, sting exposure at work
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: stinging insect hypersensitivity
- *Documents:* [Stinging insect hypersensitivity: A practice parameter update 2016](https://doi.org/10.1016/j.anai.2016.10.031) (2017)
- <sub>`allerg-265`, draft</sub>

**Keep carrying epinephrine once on full-dose venom shots, or after finishing them?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Carry throughout and after / Carry only until full dose if low risk / Stop after the course when risk is low
- *It depends on:* severity of first reaction, tryptase, months at full dose, stings since, honeybee allergy, distance from care
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: stinging insect hypersensitivity
- *Documents:* [Stinging insect hypersensitivity: A practice parameter update 2016](https://doi.org/10.1016/j.anai.2016.10.031) (2017)
- <sub>`allerg-222`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Mast cell disease</b> (9)</summary>

**Do a bone marrow biopsy when baseline tryptase is raised?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* KIT blood test first / Bone marrow biopsy / Test for inherited raised tryptase / Repeat tryptase and observe
- *It depends on:* tryptase level, KIT mutation in blood, skin spots, fainting without hives, sex, osteoporosis
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AAAAI: mast cell disorders; NCCN: systemic mastocytosis
- *Documents:* [NCCN Guidelines® Insights: Systemic Mastocytosis, Version 3.2024](https://doi.org/10.6004/jnccn.2024.0030) (2024)
- <sub>`allerg-051`, checked by an AI acting as a specialist</sub>

**Order a bone density scan when systemic mastocytosis is diagnosed in a younger adult?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Scan at diagnosis / Scan plus spine X-ray for silent fractures / Wait until usual screening age
- *It depends on:* past fractures or back pain, sex and menopause, steroid use, gut malabsorption, tryptase level, height loss
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: systemic mastocytosis
- *Documents:* [NCCN Guidelines® Insights: Systemic Mastocytosis, Version 3.2024](https://doi.org/10.6004/jnccn.2024.0030) (2024)
- <sub>`allerg-223`, checked by an AI acting as a specialist</sub>

**Order blood tests and prescribe epinephrine for a child with skin mastocytosis?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Skin exam and trigger advice only / Tryptase and blood count / Tryptase, blood count and epinephrine to carry
- *It depends on:* how much skin is involved, blisters or flushing, past faintness or anaphylaxis, enlarged liver or spleen, growth, sting risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI: mast cell disorders
- <sub>`allerg-224`, checked by an AI acting as a specialist</sub>

**Test for a hidden mast cell clone after sting anaphylaxis when tryptase is normal?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* No more tests / High-sensitivity KIT blood test / Bone marrow biopsy if the clinical score is high
- *It depends on:* fainting without hives, male sex, severity of the reaction, baseline tryptase level, bone thinning, planned venom shots
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AAAAI/ACAAI: anaphylaxis; NCCN: systemic mastocytosis
- *Documents:* [Anaphylaxis: A 2023 practice parameter update](https://doi.org/10.1016/j.anai.2023.09.015) (2024); [Update in stinging insect hypersensitivity](https://pmc.ncbi.nlm.nih.gov/articles/PMC12419974) (2025); [NCCN Guidelines® Insights: Systemic Mastocytosis, Version 3.2024](https://doi.org/10.6004/jnccn.2024.0030) (2024)
- <sub>`allerg-225`, checked by an AI acting as a specialist</sub>

**Diagnose mast cell activation syndrome in a patient with episodic multisystem symptoms?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Measure tryptase or urine mediators during an episode / Diagnose and treat with mast cell drugs / Look for another cause
- *It depends on:* episodes in two or more organ systems, tryptase rise during an episode, urine mediator levels, response to mast cell drugs, baseline tryptase, other explanations
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI: mast cell activation syndrome
- *Documents:* [AAAAI Mast Cell Disorders Committee Work Group Report: Mast cell activation syndrome (MCAS)…](https://doi.org/10.1016/j.jaci.2019.08.023) (2019)
- <sub>`allerg-070`, checked by an AI acting as a specialist</sub>

**Refer a patient with systemic mastocytosis to hematology now, or follow in the allergy clinic?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Follow yearly in the allergy clinic / Shared care with a mast cell center / Urgent hematology review with marrow and organ tests
- *It depends on:* low blood counts, enlarged liver, spleen or nodes, weight loss or fluid in the belly, tryptase level and rise, alkaline phosphatase and beta-2 microglobulin, high eosinophils
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* NCCN: systemic mastocytosis
- *Documents:* [NCCN Guidelines® Insights: Systemic Mastocytosis, Version 3.2024](https://doi.org/10.6004/jnccn.2024.0030) (2024); [Proposed global prognostic score for systemic mastocytosis: a retrospective prognostic…](https://doi.org/10.1016/S2352-3026%2820%2930400-2) (2021)
- <sub>`allerg-226`, checked by an AI acting as a specialist</sub>

**Add avapritinib when symptom drugs do not control indolent systemic mastocytosis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Optimize symptom drugs / Add avapritinib / Omalizumab for recurrent anaphylaxis / Refer for a trial
- *It depends on:* symptom score, symptom drugs tried, platelet count, bone loss, anaphylaxis, bleeding risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: avapritinib label; NCCN: systemic mastocytosis
- *Documents:* [NCCN Guidelines® Insights: Systemic Mastocytosis, Version 3.2024](https://doi.org/10.6004/jnccn.2024.0030) (2024); [Bezuclastinib PDUFA Date to Be Extended as FDA Requires REMS in NonAdvSM](https://www.hcplive.com/view/bezuclastinib-pdufa-date-extended-fda-requires-rems-nonadvsm) (2026)
- <sub>`allerg-052`, checked by an AI acting as a specialist</sub>

**Which care for a person found to have inherited raised tryptase?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No treatment and share the baseline tryptase / Antihistamine trial for symptoms / KIT and venom tests with epinephrine to carry
- *It depends on:* symptoms or none, past sting anaphylaxis, KIT blood test, tryptase far above that expected for the gene copies, bone loss or skin spots, family members affected
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI: mast cell activation syndrome
- <sub>`allerg-227`, checked by an AI acting as a specialist</sub>

**Give premedication before surgery or contrast in a patient with mastocytosis?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Antihistamine and steroid beforehand with trigger avoidance / Usual mast cell drugs and trigger avoidance only / Delay an elective procedure for an allergist's plan
- *It depends on:* past reaction to anesthesia or contrast, drugs tolerated before, baseline tryptase, type and urgency of procedure, asthma, regular mast cell drugs taken
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: systemic mastocytosis
- *Documents:* [NCCN Guidelines® Insights: Systemic Mastocytosis, Version 3.2024](https://doi.org/10.6004/jnccn.2024.0030) (2024)
- <sub>`allerg-228`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>New allergy referral</b> (1)</summary>

**Which slot does a new allergy or immunology referral need: this week, within weeks or routine?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* urgent visit this week / visit within weeks / routine visit / written advice to the referrer
- *It depends on:* recent severe reaction with the trigger still around, baby not feeding well or growing, repeated serious infections, drug urgently needed, epinephrine already supplied, test results sent
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`allerg-269`, draft</sub>

</details>

<details>
<summary><b>Perioperative allergy</b> (5)</summary>

**Delay surgery for allergy testing after an unexplained reaction to a past anesthetic?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Test first and delay / Proceed avoiding all suspect drugs / Proceed under regional anesthesia
- *It depends on:* urgency of surgery, tryptase then, anesthetic record, drugs used, latex or chlorhexidine exposure, reaction severity
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAAAI/ACAAI: anaphylaxis; AAAAI/ACAAI: drug allergy
- *Documents:* [Anaphylaxis: A 2023 practice parameter update](https://doi.org/10.1016/j.anai.2023.09.015) (2024); [Pearls for practice from the 2023 joint task force anaphylaxis practice parameter](https://doi.org/10.1097/mop.0000000000001397) (2025); [Drug allergy: A 2022 practice parameter update](https://doi.org/10.1016/j.jaci.2022.08.028) (2022)
- <sub>`allerg-053`, checked by an AI acting as a specialist</sub>

**Set up a latex-free operating room on history alone, or test for latex allergy first?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Latex-free care on history alone / Blood test, then supervised glove challenge if negative / Patch test for a delayed hand rash
- *It depends on:* hives or anaphylaxis with gloves or balloons, spina bifida or many operations, banana or kiwi reactions, hand rash only, health care work, urgency
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AANA: latex allergy management
- <sub>`allerg-229`, checked by an AI acting as a specialist</sub>

**Which tests, and how wide, some weeks after a severe reaction under anesthesia?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Skin tests for every drug and antiseptic used / Skin tests for the top suspects only / Add blood tests and supervised challenge when skin tests are unclear
- *It depends on:* anesthetic record and timing, tryptase rise, antibiotic, muscle relaxant or dye used, chlorhexidine contact, latex exposure, future surgery planned
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: anaphylaxis
- *Documents:* [Anaphylaxis: A 2023 practice parameter update](https://doi.org/10.1016/j.anai.2023.09.015) (2024); [Pearls for practice from the 2023 joint task force anaphylaxis practice parameter](https://doi.org/10.1097/mop.0000000000001397) (2025)
- <sub>`allerg-230`, checked by an AI acting as a specialist</sub>

**Which plan for the next anesthetic when every allergy test came back negative?**

- *When:* Choose treatment · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Use drugs that tested negative with full preparation / Avoid earlier suspects even though negative / Regional anesthesia
- *It depends on:* severity of the first reaction, tryptase then and now, which drugs were tested, urgency and type of surgery, mast cell disease, regional block possible
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAAAI/ACAAI: anaphylaxis
- *Documents:* [Anaphylaxis: A 2023 practice parameter update](https://doi.org/10.1016/j.anai.2023.09.015) (2024); [Pearls for practice from the 2023 joint task force anaphylaxis practice parameter](https://doi.org/10.1097/mop.0000000000001397) (2025)
- <sub>`allerg-231`, checked by an AI acting as a specialist</sub>

**Avoid heparin, gelatin or an animal tissue valve in alpha-gal syndrome before major surgery?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Usual products with the team ready for anaphylaxis / Avoid gelatin products and keep heparin with close watch / Choose non-animal products where a safe one exists
- *It depends on:* severity of past meat reactions, reactions to dairy or gelatin, past heparin or gelatin tolerated, heparin dose planned, alpha-gal IgE level, fitness for a mechanical valve, urgency
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: alpha-gal syndrome
- <sub>`allerg-267`, draft</sub>

</details>

<details>
<summary><b>Severe asthma</b> (12)</summary>

**Prove inhalers are taken well before starting an asthma biologic?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Check refills and technique then reassess / Monitored inhaler use with repeat nitric oxide / Start the biologic now while fixing inhaler use
- *It depends on:* pharmacy refill record, inhaler technique, exhaled nitric oxide, attacks needing hospital in the past year, smoking or vaping, cost barriers
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATS/ERS: severe asthma
- <sub>`allerg-232`, checked by an AI acting as a specialist</sub>

**Test for worm infection before starting an anti-IgE or anti-eosinophil biologic?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Start without tests / Strongyloides blood test and stool tests first / Treat for worms then start
- *It depends on:* birth or travel in areas with worms, eosinophil count, gut or skin symptoms, untreated soil or water exposure, planned oral steroids, urgency of the biologic
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: mepolizumab label; FDA: omalizumab label
- <sub>`allerg-233`, checked by an AI acting as a specialist</sub>

**Step up treatment when symptoms are few but eosinophils and nitric oxide point to attacks ahead?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Fix inhaler use and recheck in weeks / Raise the inhaled steroid / Start a biologic if attacks continue on good treatment / Keep treatment unchanged with early review
- *It depends on:* blood eosinophils, exhaled nitric oxide, attacks in the past year, lung function, inhaler use confirmed, smoking, current inhaled steroid dose
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATS/ERS: severe asthma
- <sub>`allerg-251`, draft</sub>

**Which add-on for severe asthma when eosinophils and nitric oxide are both low?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Repeat markers on the lowest steroid dose first / Tezepelumab / Omalizumab if allergic / Azithromycin after an ECG
- *It depends on:* markers measured on or off oral steroids, highest past eosinophil count, year-round allergy, smoking and COPD, obesity or reflux, attacks per year
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CHEST: biologics in severe asthma; ATS/ERS: severe asthma
- *Documents:* [Biologic Management in Severe Asthma for Adults: An American College of Chest Physicians…](https://doi.org/10.1016/j.chest.2025.08.042) (2026)
- <sub>`allerg-234`, checked by an AI acting as a specialist</sub>

**Which biologic for a child aged 6 to 11 with severe asthma?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Dupilumab / Omalizumab / Mepolizumab or benralizumab / Fix inhaler use and home triggers before any biologic
- *It depends on:* eosinophils and nitric oxide, total IgE and weight, year-round allergy, eczema or food allergy, attacks in the past year, inhaler use confirmed
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: dupilumab label; FDA: omalizumab label
- <sub>`allerg-235`, checked by an AI acting as a specialist</sub>

**Which biologic should a patient with severe asthma start?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* IL-5 blocker, including twice-yearly depemokimab / Dupilumab / Tezepelumab / Omalizumab
- *It depends on:* age, attacks per year and lung function, eosinophils and exhaled nitric oxide, total IgE and allergens, nasal polyps or eczema, daily oral steroids
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CHEST: biologics in severe asthma; FDA: depemokimab label
- *Documents:* [Biologic Management in Severe Asthma for Adults: An American College of Chest Physicians…](https://doi.org/10.1016/j.chest.2025.08.042) (2026)
- <sub>`allerg-054`, checked by an AI acting as a specialist</sub>

**Move omalizumab or another biologic injection from the clinic to home?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Keep giving it in clinic / Home self-injection after supervised doses and training / Home doses given by a visiting nurse
- *It depends on:* doses given in clinic without reaction, past anaphylaxis from any cause, which biologic, able to recognize and treat a reaction, epinephrine at hand, cold storage and adherence
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: omalizumab label
- *Documents:* [OMLYCLO (omalizumab-igec) prescribing information](https://www.accessdata.fda.gov/drugsatfda_docs/label/2026/761399s004lbl.pdf) (2025)
- <sub>`allerg-236`, checked by an AI acting as a specialist</sub>

**Continue dupilumab when blood eosinophils climb sharply after starting it?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue and repeat the count / Hold and check heart, nerves and lungs for vasculitis / Switch to an IL-5 blocker
- *It depends on:* eosinophil count and trend, numbness or weakness, new rash, chest pain or lung shadows, recent cut in oral steroids, asthma response
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: dupilumab label
- <sub>`allerg-237`, checked by an AI acting as a specialist</sub>

**Continue the asthma biologic when a patient becomes pregnant?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue the biologic / Stop and step up inhalers / Switch to omalizumab
- *It depends on:* past life-threatening attacks, control before the biologic, which drug, weeks of pregnancy, steroid need, patient wishes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: omalizumab label; ATS/ERS: severe asthma
- <sub>`allerg-056`, checked by an AI acting as a specialist</sub>

**Stop, space out or continue the biologic once severe asthma is fully controlled?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue unchanged / Lower the inhaled steroid first and keep the biologic / Lengthen the dosing interval / Stop with close follow-up
- *It depends on:* months without attacks, oral steroids stopped, inhaled steroid dose, lung function, current eosinophils, past life-threatening attack
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CHEST: biologics in severe asthma
- *Documents:* [Biologic Management in Severe Asthma for Adults: An American College of Chest Physicians…](https://doi.org/10.1016/j.chest.2025.08.042) (2026)
- <sub>`allerg-238`, checked by an AI acting as a specialist</sub>

**Switch biologics after a partial response in severe asthma?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue and reassess / Switch to another pathway / Bronchoscopy or sputum test before switching / Stop
- *It depends on:* months on treatment, exacerbations before and after, oral steroid dose, lung function change, current eosinophils and nitric oxide, missed doses
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATS/ERS: severe asthma
- <sub>`allerg-055`, checked by an AI acting as a specialist</sub>

**Let a patient leave soon after an asthma biologic injection in clinic, or watch longer?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* longer watch for early doses / short watch / leave after the injection with written warning signs
- *It depends on:* which drug and dose number, past anaphylaxis, asthma today, epinephrine carried and understood, travel time alone, past injection reaction
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI: omalizumab observation; FDA: omalizumab labeling
- <sub>`allerg-299`, draft</sub>

</details>

<details>
<summary><b>Severe combined immunodeficiency</b> (12)</summary>

**Recall a newborn for same-day assessment after an abnormal immunodeficiency screen?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Same-day specialist assessment with T-cell counts and isolation / T-cell counts at the birth hospital / Repeat the screen at a set corrected age in a well preterm baby
- *It depends on:* T-cell marker undetectable or only low, weeks at birth, illness or heart defect, lymphocyte count, family history, steroid exposure
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI/CIS: inborn errors of immunity
- *Documents:* [2025 Inborn errors of immunity practice parameter](https://www.aaaai.org/Aaaai/media/Media-Library-PDFs/Allergist%20Resources/Statements%20and%20Practice%20Parameters/2025-Inborn-errors-of-immunity-pp.pdf) (2026)
- <sub>`allerg-057`, checked by an AI acting as a specialist</sub>

**Start broad treatment before results in a feverish infant with severe immunodeficiency?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Antibiotics at once / Antibiotics plus pneumocystis treatment / Antibiotics plus antiviral and antifungal cover / Add mycobacterial drugs after BCG vaccine
- *It depends on:* oxygen need, chest findings, cytomegalovirus or adenovirus test, live vaccines received including BCG, central line, current prophylaxis
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAAAI/ACAAI/CIS: inborn errors of immunity
- *Documents:* [2025 Inborn errors of immunity practice parameter](https://www.aaaai.org/Aaaai/media/Media-Library-PDFs/Allergist%20Resources/Statements%20and%20Practice%20Parameters/2025-Inborn-errors-of-immunity-pp.pdf) (2026)
- <sub>`allerg-058`, checked by an AI acting as a specialist</sub>

**Go to transplant now, or clear an active infection first, in severe combined immunodeficiency?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Treat first and review every few days / Transplant now while treating the infection / Add virus-specific T cells while transplant is arranged
- *It depends on:* organism and response to treatment, oxygen need, age in months, donor ready, gene and radiation sensitivity, conditioning planned
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAAAI/ACAAI/CIS: inborn errors of immunity
- *Documents:* [Measuring the effect of newborn screening on survival after haematopoietic cell…](https://doi.org/10.1016/S0140-6736%2823%2900731-6) (2023)
- <sub>`allerg-253`, draft</sub>

**Is recovery likely enough to offer intensive care to an infant too sick for transplant?**

- *When:* Risk and prognosis · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Time-limited trial with a set review date / Full intensive care as a bridge to transplant / Comfort-focused care with the palliative team
- *It depends on:* organs failing, virus level and response to drugs, donor and time to transplant, brain injury, response in the first days of ventilation, parents' goals
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAP: pediatric palliative care
- <sub>`allerg-254`, draft</sub>

**Give chemotherapy before transplant in severe combined immunodeficiency, or infuse cells without it?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No conditioning / Reduced-dose conditioning / Full conditioning / Serotherapy alone
- *It depends on:* gene and radiation sensitivity, B and natural killer cells, age, active infection, donor match, late effects on growth and fertility
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAAAI/ACAAI/CIS: inborn errors of immunity
- *Documents:* [2025 Inborn errors of immunity practice parameter](https://www.aaaai.org/Aaaai/media/Media-Library-PDFs/Allergist%20Resources/Statements%20and%20Practice%20Parameters/2025-Inborn-errors-of-immunity-pp.pdf) (2026)
- <sub>`allerg-239`, checked by an AI acting as a specialist</sub>

**Start enzyme replacement before gene results in suspected adenosine deaminase deficiency?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start enzyme now as a bridge / Go straight to matched family transplant / Hold for confirmed enzyme result while isolated
- *It depends on:* enzyme activity and toxic metabolites, infection or lung disease, matched sibling, time to transplant or gene therapy, hearing or liver findings
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI/CIS: inborn errors of immunity; FDA: elapegademase label
- *Documents:* [2025 Inborn errors of immunity practice parameter](https://www.aaaai.org/Aaaai/media/Media-Library-PDFs/Allergist%20Resources/Statements%20and%20Practice%20Parameters/2025-Inborn-errors-of-immunity-pp.pdf) (2026); [Outcomes following treatment for ADA-deficient severe combined immunodeficiency: a report from…](https://doi.org/10.1182/blood.2022016196) (2022)
- <sub>`allerg-240`, checked by an AI acting as a specialist</sub>

**Suppress the immune system before transplant in a baby with Omenn syndrome or maternal T cells?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Steroid with or without cyclosporine plus infection prevention / Supportive skin care only / Add T-cell antibody as transplant nears
- *It depends on:* skin and gut inflammation, eosinophils, oligoclonal or maternal T cells, active infection, liver tests, time to transplant
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAAAI/ACAAI/CIS: inborn errors of immunity
- *Documents:* [2025 Inborn errors of immunity practice parameter](https://www.aaaai.org/Aaaai/media/Media-Library-PDFs/Allergist%20Resources/Statements%20and%20Practice%20Parameters/2025-Inborn-errors-of-immunity-pp.pdf) (2026)
- <sub>`allerg-241`, checked by an AI acting as a specialist</sub>

**Which definitive treatment for an infant with severe combined immunodeficiency?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Matched sibling transplant / Transplant from another donor / Gene therapy in a trial / Enzyme replacement as a bridge in adenosine deaminase deficiency
- *It depends on:* gene defect, matched sibling, active infection, age, T-cell function, trial access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAAAI/ACAAI/CIS: inborn errors of immunity
- *Documents:* [2025 Inborn errors of immunity practice parameter](https://www.aaaai.org/Aaaai/media/Media-Library-PDFs/Allergist%20Resources/Statements%20and%20Practice%20Parameters/2025-Inborn-errors-of-immunity-pp.pdf) (2026); [Outcomes following treatment for ADA-deficient severe combined immunodeficiency: a report from…](https://doi.org/10.1182/blood.2022016196) (2022)
- <sub>`allerg-059`, checked by an AI acting as a specialist</sub>

**Which blood to give tonight to an infant who may have severe combined immunodeficiency?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Irradiated, leukocyte-reduced, cytomegalovirus-safe units / Wait for them if stable / Emergency units if life is at risk
- *It depends on:* bleeding or shock, hemoglobin, time to get irradiated units, cytomegalovirus status of units, planned surgery, screen result
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAAAI/ACAAI/CIS: inborn errors of immunity; AABB: irradiated blood components
- *Documents:* [2025 Inborn errors of immunity practice parameter](https://www.aaaai.org/Aaaai/media/Media-Library-PDFs/Allergist%20Resources/Statements%20and%20Practice%20Parameters/2025-Inborn-errors-of-immunity-pp.pdf) (2026)
- <sub>`allerg-242`, checked by an AI acting as a specialist</sub>

**Give more donor cells when T cells fall years after transplant for severe combined immunodeficiency?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch with infection prevention / Stem cell boost without conditioning / Second transplant with conditioning
- *It depends on:* naive T-cell count, donor cell share, infections or warts, immunoglobulin need, gene, first conditioning
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* PIDTC: transplant for severe combined immunodeficiency; EBMT/ESID: transplant for inborn errors of immunity
- <sub>`allerg-243`, checked by an AI acting as a specialist</sub>

**Let an infant with severe combined immunodeficiency wait at home for transplant?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stay in protective hospital isolation / Home with strict isolation and weekly visits / Housing near the transplant center
- *It depends on:* active infection, siblings in daycare, distance to the center, caregiver skills, feeding and weight, time to transplant
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAAAI/ACAAI/CIS: inborn errors of immunity
- *Documents:* [2025 Inborn errors of immunity practice parameter](https://www.aaaai.org/Aaaai/media/Media-Library-PDFs/Allergist%20Resources/Statements%20and%20Practice%20Parameters/2025-Inborn-errors-of-immunity-pp.pdf) (2026)
- <sub>`allerg-244`, checked by an AI acting as a specialist</sub>

**Keep a well child at the transplant center years after transplant, or hand care over?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Yearly visits at the transplant center for life / Shared care with a local immunologist / Local care with written triggers to refer back
- *It depends on:* T-cell count and donor share, immunoglobulin still needed, gene, chemotherapy received, growth and learning, distance to the center, local immunologist available
- *AI:* ● recommends. Today: early research
- *Guidance to check:* PIDTC: transplant for severe combined immunodeficiency
- <sub>`allerg-268`, draft</sub>

</details>

<details>
<summary><b>Vaccines in immune disorders</b> (5)</summary>

**Give a COVID antibody for prevention, vaccine alone, or an early treatment plan?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Vaccine with an early antiviral plan / Vaccine plus preventive antibody / Preventive antibody when vaccine will not work
- *It depends on:* degree of immune suppression, age 12 or over and weight, variants circulating now, past infusion anaphylaxis, vaccine response, access to antivirals
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: pemivibart emergency use authorization; IDSA: COVID-19 pre-exposure prevention
- *Documents:* [Vaccines](https://primaryimmune.org/living-primary-immunodeficiency/nurturing-your-health/vaccines)
- <sub>`allerg-245`, checked by an AI acting as a specialist</sub>

**Give live vaccines to an infant with partial DiGeorge syndrome or pending T-cell tests?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Give live vaccines / Withhold and recheck T cells / Give immunoglobulin after exposure instead
- *It depends on:* CD4 and CD8 counts, T-cell function, newborn screen result, age limit for rotavirus vaccine, immunoglobulin use, measles exposure
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: vaccination in altered immunity
- *Documents:* [2025 Inborn errors of immunity practice parameter](https://www.aaaai.org/Aaaai/media/Media-Library-PDFs/Allergist%20Resources/Statements%20and%20Practice%20Parameters/2025-Inborn-errors-of-immunity-pp.pdf) (2026); [Altered Immunocompetence (General Best Practices for Immunization)](https://cdc.gov/vaccines/hcp/imz-best-practices/altered-immunocompetence.html) (2023)
- <sub>`allerg-060`, checked by an AI acting as a specialist</sub>

**Give live vaccines to people who live with a severely immunodeficient patient?**

- *When:* Prevent and screen · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Give routine live vaccines / Give, then avoid stool or rash contact / Use the nonlive flu vaccine
- *It depends on:* which vaccine, patient waiting for transplant or without T cells, infant sibling due rotavirus vaccine, rash after vaccine, local outbreak
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: vaccination in altered immunity; IDSA: vaccination of the immunocompromised host
- *Documents:* [2025 Inborn errors of immunity practice parameter](https://www.aaaai.org/Aaaai/media/Media-Library-PDFs/Allergist%20Resources/Statements%20and%20Practice%20Parameters/2025-Inborn-errors-of-immunity-pp.pdf) (2026); [IDSA Vaccination of the Immunocompromised Host Guideline Summary](https://www.guidelinecentral.com/guideline/21965/) (2013)
- <sub>`allerg-246`, checked by an AI acting as a specialist</sub>

**Give yellow fever vaccine, a waiver, or advice not to travel to a patient with weak immunity?**

- *When:* Prevent and screen · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Waiver and mosquito protection / Change or delay the trip / Vaccinate if the defect is mild and risk is high
- *It depends on:* type of immune defect, thymus disease, T-cell count, yellow fever risk at destination, border rule, date of travel
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: immunocompromised travelers; CDC: yellow fever vaccine
- *Documents:* [CDC Yellow Book: Immunocompromised Travelers](https://www.cdc.gov/yellow-book/hcp/travelers-with-additional-considerations/immunocompromised-travelers.html) (2026)
- <sub>`allerg-247`, checked by an AI acting as a specialist</sub>

**Which nonlive vaccines to give a patient already on immunoglobulin for antibody deficiency?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Flu, COVID and RSV vaccines / Add shingles and HPV vaccines / Flu and COVID vaccines only, for T-cell benefit, when no antibody can be made
- *It depends on:* some antibody response left, T-cell function, age, lung disease, flu and COVID season, past vaccine doses
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAAAI/ACAAI/CIS: inborn errors of immunity; CDC: vaccination in altered immunity
- *Documents:* [2025 Inborn errors of immunity practice parameter](https://www.aaaai.org/Aaaai/media/Media-Library-PDFs/Allergist%20Resources/Statements%20and%20Practice%20Parameters/2025-Inborn-errors-of-immunity-pp.pdf) (2026); [Comprehensive vaccination guidelines for patients with inborn errors of immunity: A European…](https://doi.org/10.1016/j.jaci.2026.10.018) (2026)
- <sub>`allerg-248`, checked by an AI acting as a specialist</sub>

</details>

## Documents behind this page

234 of 308 decisions name a document. When one of these changes, the decisions that use it need another look.

<details>
<summary>See all 81 documents</summary>

| Document | From | Decisions | How far AI read it |
| :--- | :--- | ---: | :--- |
| [2025 Inborn errors of immunity practice parameter](https://www.aaaai.org/Aaaai/media/Media-Library-PDFs/Allergist%20Resources/Statements%20and%20Practice%20Parameters/2025-Inborn-errors-of-immunity-pp.pdf) (2026) | AAAAI/ACAAI/CIS | 62 | AI opened the full text |
| [The International/Canadian hereditary angioedema guideline](https://doi.org/10.1186/s13223-025-00999-8) (2026) | Canadian Hereditary Angioedema Network | 17 | AI opened the full text |
| [Anaphylaxis: A 2023 practice parameter update](https://doi.org/10.1016/j.anai.2023.09.015) (2024) | AAAAI/ACAAI | 14 | AI read the summary |
| [The 2025 WAO Guidelines for the classification, diagnosis, and treatment of hereditary angioedema, with consideration of worldwide disparities](https://doi.org/10.1016/j.waojou.2026.101335) (2026) | World Allergy Organization | 14 | AI opened the full text |
| [The International Guideline for the Definition, Classification, Diagnosis and Management of Urticaria](https://doi.org/10.1111/all.70210) (2026) | GA2LEN and partner societies | 14 | AI opened the full text |
| [2026 Allergen Immunotherapy Practice Parameter Update](https://college.acaai.org/wp-content/uploads/2026/08/2026-Allergen-Immunotherapy-Practice-Parameter-Update.pdf) (2026) | AAAAI/ACAAI | 12 | AI read the summary |
| [Drug Allergy Practice Parameter Updates to Incorporate Into Your Clinical Practice](https://doi.org/10.1016/j.jaip.2022.12.002) (2023) | J Allergy Clin Immunol Pract | 9 | AI read the summary |
| [Stinging insect hypersensitivity: A practice parameter update 2016](https://doi.org/10.1016/j.anai.2016.10.031) (2017) | AAAAI/ACAAI | 9 | AI saw it only in search results |
| [Drug allergy: A 2022 practice parameter update](https://doi.org/10.1016/j.jaci.2022.08.028) (2022) | AAAAI/ACAAI | 8 | AI saw it only in search results |
| [CSACI guidelines for the ethical, evidence-based and patient-oriented clinical practice of oral immunotherapy in IgE-mediated food allergy](https://doi.org/10.1186/s13223-020-0413-7) (2020) | CSACI | 7 | AI opened the full text |
| [Chronic Urticaria Guidelines: 2026-2027w AAAAI/ACAAI Joint Task Force (JTF) on Practice Parameters GRADE- and Institute of Medicine-based recommendations](https://doi.org/10.1016/j.anai.2026.11.022) (2026) | AAAAI/ACAAI | 6 | AI read the summary |
| [Contact dermatitis: a practice parameter-update 2015](https://doi.org/10.1016/j.jaip.2015.02.009) (2015) | AAAAI/ACAAI | 6 | AI read the summary |
| [NCCN Guidelines® Insights: Systemic Mastocytosis, Version 3.2024](https://doi.org/10.6004/jnccn.2024.0030) (2024) | NCCN | 6 | AI read the summary |
| [Pearls for practice from the 2022 joint task force drug allergy practice parameter](https://doi.org/10.1097/mop.0000000000001240) (2023) | Curr Opin Pediatr | 5 | AI read the summary |
| [Rhinitis 2020: A practice parameter update](https://doi.org/10.1016/j.jaci.2020.07.007) (2020) | AAAAI/ACAAI | 5 | AI read the summary |
| [World Health Organization and International Consensus Classification of eosinophilic disorders: 2024 update on diagnosis, risk stratification, and management](https://doi.org/10.1002/ajh.27287) (2024) | WHO/ICC classification update | 5 | AI read the summary |
| [A Consensus Approach to the Primary Prevention of Food Allergy Through Nutrition: Guidance from the American Academy of Allergy, Asthma, and Immunology; American College of Allergy, Asthma, and Immunology; and the Canadian Society for Allergy and Clinical Immunology](https://doi.org/10.1016/j.jaip.2020.11.002) (2021) | AAAAI/ACAAI/CSACI | 4 | AI read the summary |
| [International consensus guidelines for the diagnosis and management of food protein-induced enterocolitis syndrome: Executive summary-Workgroup Report of the Adverse Reactions to Foods Committee, American Academy of Allergy, Asthma &amp; Immunology](https://doi.org/10.1016/j.jaci.2016.12.966) (2017) | AAAAI | 4 | AI read the summary |
| [Pearls for practice from the 2023 joint task force anaphylaxis practice parameter](https://doi.org/10.1097/mop.0000000000001397) (2025) | Curr Opin Pediatr | 4 | AI read the summary |
| [Practical guidance for the diagnosis and management of secondary hypogammaglobulinemia: A Work Group Report of the AAAAI Primary Immunodeficiency and Altered Immune Response Committees](https://doi.org/10.1016/j.jaci.2022.01.025) (2022) | AAAAI | 4 | AI read the summary |
| [Revised ISHAM-ABPA working group clinical practice guidelines for diagnosing, classifying and treating allergic bronchopulmonary aspergillosis/mycoses](https://doi.org/10.1183/13993003.00061-2024) (2024) | ISHAM | 4 | AI read the summary |
| [The role of aspirin desensitization followed by oral aspirin therapy in managing patients with aspirin-exacerbated respiratory disease: A Work Group Report from the Rhinitis, Rhinosinusitis and Ocular Allergy Committee of the American Academy of Allergy, Asthma &amp; Immunology](https://doi.org/10.1016/j.jaci.2020.10.043) (2021) | AAAAI | 4 | AI read the summary |
| [Biologic Management in Severe Asthma for Adults: An American College of Chest Physicians Clinical Practice Guideline](https://doi.org/10.1016/j.chest.2025.08.042) (2026) | CHEST | 3 | AI read the summary |
| [EULAR/PReS endorsed recommendations for the management of familial Mediterranean fever (FMF): 2024 update](https://doi.org/10.1016/j.ard.2025.01.028) (2025) | EULAR/PReS | 3 | AI read the summary |
| [European Society of Contact Dermatitis Guideline for Diagnostic Patch Testing-Recommendations on Best Practice (Update 2026)](https://doi.org/10.1111/cod.70195) (2026) | European Society of Contact Dermatitis | 3 | AI read the summary |
| [The 2021 EULAR/American College of Rheumatology points to consider for diagnosis, management and monitoring of the interleukin-1 mediated autoinflammatory diseases: cryopyrin-associated periodic syndromes, tumour necrosis factor receptor-associated periodic syndrome, mevalonate kinase deficiency, and deficiency of the interleukin-1 receptor antagonist](https://doi.org/10.1136/annrheumdis-2021-221801) (2022) | EULAR/ACR | 3 | AI read the summary |
| [The use and implementation of omalizumab as food allergy treatment: Consensus-based guidance and Work Group Report of the Adverse Reactions to Foods Committee of the American Academy of Allergy, Asthma &amp; Immunology](https://doi.org/10.1016/j.jaci.2024.09.031) (2025) | AAAAI | 3 | AI opened the full text |
| [Allergic Rhinitis and Its Impact on Asthma (ARIA)-EAACI Guidelines-2024-2025 Revision: Part II-Guidelines on Oral and Ocular Treatments](https://doi.org/10.1111/all.70305) (2026) | ARIA-EAACI | 2 | AI read the summary |
| [Clinical practice guideline for the diagnosis of granulomatous-lymphocytic interstitial lung disease in patients with common variable immunodeficiency disorders: an ERS Clinical Research Collaboration](https://doi.org/10.1183/13993003.02224-2025) (2026) | ERS | 2 | AI read the summary |
| [Early introduction is not enough: CSACI statement on the importance of ongoing regular ingestion as a means of food allergy prevention](https://doi.org/10.1186/s13223-023-00814-2) (2023) | CSACI | 2 | AI opened the full text |
| [Food allergy testing guidance and coding](https://college.acaai.org/food-allergy-testing-guidance-and-coding/) (2026) | ACAAI | 2 | AI saw it only in search results |
| [International Guideline on the Diagnosis and Management of Pediatric Patients With Hereditary Angioedema](https://doi.org/10.1111/all.70207) (2026) | International HAE steering committee | 2 | AI opened the full text |
| [Multidisciplinary Delphi consensus on malignancy screening in patients with common variable immunodeficiency](https://doi.org/10.3389/fimmu.2026.1897051) (2026) | Spanish expert panel | 2 | AI read the summary |
| [OMLYCLO (omalizumab-igec) prescribing information](https://www.accessdata.fda.gov/drugsatfda_docs/label/2026/761399s004lbl.pdf) (2025) | FDA | 2 | AI saw it only in search results |
| [Outcomes following treatment for ADA-deficient severe combined immunodeficiency: a report from the PIDTC](https://doi.org/10.1182/blood.2022016196) (2022) | PIDTC | 2 | AI read the summary |
| [Penicillin Allergy Delabeling Can and Should Be Performed in Pregnant Patients: A Work Group Report of the AAAAI Women's Health in Allergy and Immunology and Adverse Reaction to Drugs, Biologics, and Vaccines Committees](https://doi.org/10.1016/j.jaip.2026.01.046) (2026) | AAAAI | 2 | AI read the summary |
| [The adverse reactions to vaccines practice parameter 10 years on-what have we learned?](https://doi.org/10.1016/j.anai.2022.01.026) (2022) | Ann Allergy Asthma Immunol | 2 | AI read the summary |
| [Treatment and management of primary antibody deficiency: German interdisciplinary evidence-based consensus guideline](https://doi.org/10.1002/eji.202048713) (2020) | German interdisciplinary panel | 2 | AI read the summary |
| [Treatment of Hereditary Angioedema (drug guide)](https://www.aaaai.org/Aaaai/media/Media-Library-PDFs/Tools%20for%20the%20Public/Drug%20Guide/Treatment-of-Hereditary-Angioedema.pdf) (2026) | AAAAI | 2 | AI saw it only in search results |
| [With Palforzia Ending, What’s Next for Peanut Allergy Patients?](https://allergyasthmanetwork.org/news/palforzia-discontinued/) (2026) | Allergy &amp; Asthma Network | 2 | AI saw it only in search results |
| [2020 Focused Updates to the Asthma Management Guidelines: A Report from the National Asthma Education and Prevention Program Coordinating Committee Expert Panel Working Group](https://doi.org/10.1016/j.jaci.2020.10.003) (2020) | NIH | 1 | AI read the summary |
| [AAAAI Mast Cell Disorders Committee Work Group Report: Mast cell activation syndrome (MCAS) diagnosis and management](https://doi.org/10.1016/j.jaci.2019.08.023) (2019) | AAAAI | 1 | AI read the summary |
| [Allergic Rhinitis and Its Impact on Asthma (ARIA)-EAACI Guidelines-2024-2025 Revision: Part I-Guidelines on Intranasal Treatments](https://doi.org/10.1111/all.70131) (2026) | ARIA-EAACI | 1 | AI read the summary |
| [Altered Immunocompetence (General Best Practices for Immunization)](https://cdc.gov/vaccines/hcp/imz-best-practices/altered-immunocompetence.html) (2023) | CDC | 1 | AI saw it only in search results |
| [American Geriatrics Society 2023 updated AGS Beers Criteria® for potentially inappropriate medication use in older adults](https://doi.org/10.1111/jgs.18372) (2023) | AGS | 1 | AI opened the full text |
| [An International Delphi Consensus on the Management of Pollen-Food Allergy Syndrome: A Work Group Report of the AAAAI Adverse Reactions to Foods Committee](https://doi.org/10.1016/j.jaip.2024.09.037) (2024) | AAAAI | 1 | AI opened the full text |
| [Anaphylaxis in Practice: A Guide to the 2023 Practice Parameter Update](https://doi.org/10.1016/j.jaip.2024.06.036) (2024) | AAAAI/ACAAI authors | 1 | AI read the summary |
| [Anaphylaxis-a 2020 practice parameter update, systematic review, and Grading of Recommendations, Assessment, Development and Evaluation (GRADE) analysis](https://doi.org/10.1016/j.jaci.2020.01.017) (2020) | AAAAI/ACAAI | 1 | AI read the summary |
| [Atopic Dermatitis and Food Allergy: Best Practices and Knowledge Gaps-A Work Group Report from the AAAAI Allergic Skin Diseases Committee and Leadership Institute Project](https://doi.org/10.1016/j.jaip.2021.12.037) (2022) | AAAAI | 1 | AI read the summary |
| [Bezuclastinib PDUFA Date to Be Extended as FDA Requires REMS in NonAdvSM](https://www.hcplive.com/view/bezuclastinib-pdufa-date-extended-fda-requires-rems-nonadvsm) (2026) | FDA (news report) | 1 | AI saw it only in search results |
| [CDC Yellow Book: Immunocompromised Travelers](https://www.cdc.gov/yellow-book/hcp/travelers-with-additional-considerations/immunocompromised-travelers.html) (2026) | CDC | 1 | AI saw it only in search results |
| [Clinical Practice Guideline: Tonsillectomy in Children (Update)](https://doi.org/10.1177/0194599818801757) (2019) | American Academy of Otolaryngology-Head and Neck Surgery | 1 | AI read the summary |
| [Comprehensive vaccination guidelines for patients with inborn errors of immunity: A European Society for Immunodeficiencies Consensus](https://doi.org/10.1016/j.jaci.2026.10.018) (2026) | ESID | 1 | AI read the summary |
| [Delphi Consensus on Attenuated Androgen Use for Long-Term Prophylaxis in Hereditary Angioedema: AURA Project](https://doi.org/10.1002/clt2.70116) (2025) | AURA Delphi panel | 1 | AI read the summary |
| [Development and Validation of a Penicillin Allergy Clinical Decision Rule (PEN-FAST)](https://doi.org/10.1001/jamainternmed.2020.0403) (2020) | JAMA Intern Med | 1 | AI read the summary |
| [Diagnosis of Hypersensitivity Pneumonitis in Adults. An Official ATS/JRS/ALAT Clinical Practice Guideline](https://doi.org/10.1164/rccm.202005-2032st) (2020) | ATS/JRS/ALAT | 1 | AI opened the full text |
| [European Society for Immunodeficiencies (ESID) and European Reference Network on Rare Primary Immunodeficiency, Autoinflammatory and Autoimmune Diseases (ERN RITA) Complement Guideline: Deficiencies, Diagnosis, and Management](https://doi.org/10.1007/s10875-020-00754-1) (2020) | ESID/ERN RITA | 1 | AI read the summary |
| [European Society for Immunodeficiencies guidelines for the management of patients with congenital athymia](https://doi.org/10.1016/j.jaci.2024.07.031) (2024) | ESID | 1 | AI read the summary |
| [FDA Approves First Gene Therapy Treatment for Wiskott-Aldrich Syndrome](https://www.fda.gov/news-events/press-announcements/fda-approves-first-gene-therapy-treatment-wiskott-aldrich-syndrome) (2025) | FDA | 1 | AI saw it only in search results |
| [FDA Approves Rhapsido as First Treatment for Symptomatic Dermographism in Adults](https://www.hmpgloballearningnetwork.com/site/thederm/fda-alerts/fda-approves-rhapsido-first-treatment-symptomatic-dermographism-adults) (2026) | FDA (news report) | 1 | AI saw it only in search results |
| [FDA approves Fasenra for hypereosinophilic syndrome](https://www.epocrates.com/online/article/fda-approves-fasenra-for-hypereosinophilic-syndrome) (2026) | FDA (news report) | 1 | AI saw it only in search results |
| [FDA approves first treatment for children aged 4-11 years with APDS, a rare genetic disorder of the immune system](https://www.fda.gov/drugs/news-events-human-drugs/fda-approves-first-treatment-children-aged-4-11-years-apds-rare-genetic-disorder-immune-system) (2026) | FDA | 1 | AI saw it only in search results |
| [FDA requires Boxed Warning about serious mental health side effects for asthma and allergy drug montelukast (Singulair); advises restricting use for allergic rhinitis](https://www.fda.gov/drugs/drug-safety-communications/fda-requires-boxed-warning-about-serious-mental-health-side-effects-asthma-and-allergy-drug) (2020) | FDA | 1 | AI saw it only in search results |
| [FDA requires warning about rare but severe itching after stopping long-term use of oral allergy medicines cetirizine or levocetirizine](https://www.fda.gov/drugs/drug-safety-communications/fda-requires-warning-about-rare-severe-itching-after-stopping-long-term-use-oral-allergy-medicines) (2025) | FDA | 1 | AI saw it only in search results |
| [Further Evaluation of Factors That May Predict Biphasic Reactions in Emergency Department Anaphylaxis Patients](https://doi.org/10.1016/j.jaip.2017.07.020) (2017) | J Allergy Clin Immunol Pract | 1 | AI read the summary |
| [IDSA Vaccination of the Immunocompromised Host Guideline Summary](https://www.guidelinecentral.com/guideline/21965/) (2013) | IDSA | 1 | AI saw it only in search results |
| [Immunologic biomarkers of noninfectious complications and overall survival in common variable immunodeficiency](https://doi.org/10.1016/j.jaci.2025.10.020) (2026) | J Allergy Clin Immunol | 1 | AI read the summary |
| [Incidence, Timing, and Factors Associated with Biphasic Reactions in Children Presenting to the Emergency Department with Anaphylaxis: A Systematic Review and Meta-Analysis](https://doi.org/10.3390/children13111585) (2026) | Children (Basel) | 1 | AI read the summary |
| [Integration of Mental Health Care into Food Allergy Practices: A Work Group Report of the AAAAI Integrative Medicine Committee](https://doi.org/10.1016/j.jaip.2025.08.034) (2025) | AAAAI | 1 | AI read the summary |
| [Measuring the effect of newborn screening on survival after haematopoietic cell transplantation for severe combined immunodeficiency: a 36-year longitudinal study from the Primary Immune Deficiency Treatment Consortium](https://doi.org/10.1016/S0140-6736%2823%2900731-6) (2023) | PIDTC | 1 | AI read the summary |
| [Proposed global prognostic score for systemic mastocytosis: a retrospective prognostic modelling study](https://doi.org/10.1016/S2352-3026%2820%2930400-2) (2021) | Lancet Haematol | 1 | AI read the summary |
| [Recommendations for Transitioning Young People with Primary Immunodeficiency Disorders and Autoinflammatory Diseases to Adult Care](https://doi.org/10.1007/s10875-024-01838-y) (2024) | ERN RITA | 1 | AI read the summary |
| [Supplement approval letter, neffy (epinephrine nasal spray), NDA 214697](https://www.accessdata.fda.gov/drugsatfda_docs/appletter/2026/214697Orig1s002ltr.pdf) (2026) | FDA | 1 | AI saw it only in search results |
| [The Effects of Early Nutritional Interventions on the Development of Atopic Disease in Infants and Children: The Role of Maternal Dietary Restriction, Breastfeeding, Hydrolyzed Formulas, and Timing of Introduction of Allergenic Complementary Foods](https://doi.org/10.1542/peds.2019-0281) (2019) | AAP | 1 | AI read the summary |
| [Treating secondary antibody deficiency in patients with haematological malignancy: European expert consensus](https://doi.org/10.1111/ejh.13580) (2021) | European expert panel | 1 | AI read the summary |
| [Two Gene Therapy Approvals Expand Options for Rare Immune Disorders as Access Challenges Persist](https://www.pharmacytimes.com/view/two-gene-therapy-approvals-expand-options-for-rare-immune-disorders-as-access-challenges-persist) (2026) | Pharmacy Times | 1 | AI saw it only in search results |
| [Update in stinging insect hypersensitivity](https://pmc.ncbi.nlm.nih.gov/articles/PMC12419974) (2025) | Allergy Asthma Proc | 1 | AI saw it only in search results |
| [Updated clinical practice recommendations for managing children with 22q11.2 deletion syndrome](https://doi.org/10.1016/j.gim.2022.11.006) (2023) | 22q11.2 Society | 1 | AI read the summary |
| [Updated guidance regarding the risk of allergic reactions to COVID-19 vaccines and recommended evaluation and management: A GRADE assessment and international consensus approach](https://doi.org/10.1016/j.jaci.2023.05.019) (2023) | J Allergy Clin Immunol | 1 | AI read the summary |
| [Vaccines](https://primaryimmune.org/living-primary-immunodeficiency/nurturing-your-health/vaccines) | Immune Deficiency Foundation | 1 | AI saw it only in search results |
| [Venom Anaphylaxis](https://doi.org/10.1016/j.iac.2026.01.006) (2026) | Immunol Allergy Clin North Am | 1 | AI read the summary |

</details>

## Shared with other specialties

These decisions come up here too. Each is kept once, on the page of the specialty that usually makes it.

- Admit a patient with rash, fever and facial swelling weeks after starting a new drug? ([Dermatology](dermatology.md))
- Choose an oral JAK inhibitor over an injected biologic for severe adult eczema? ([Dermatology](dermatology.md))
- Stop an overused decongestant spray at once, or taper it? ([Ear, nose and throat](ear-nose-and-throat.md))
- Observe how long after anaphylaxis symptoms resolve before discharge? ([Emergency medicine](emergency-medicine.md))
- Which treatment for eosinophilic esophagitis, and does a narrowing need stretching as well? ([Gastroenterology and liver](gastroenterology-and-liver.md))
- Start a milk-free diet for a well baby with blood-streaked stools? ([Pediatrics and newborn care](pediatrics-and-newborn-care.md))
- Give contrast again to someone who reacted to it before? ([Radiology](radiology.md))
