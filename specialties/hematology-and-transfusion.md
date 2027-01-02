# Hematology and transfusion

[← Endocrinology and diabetes](endocrinology-and-diabetes.md) · [All specialties](README.md) · [Rheumatology →](rheumatology.md)

[Studies, code and data for this specialty](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/library/landscape/specialties/hematology-and-transfusion.md)

**317 decisions across 46 clinical problems.** Open a problem to see its decisions, in order of care.

■ AI acts, a clinician checks samples: 0 · ● AI recommends, the clinician decides: 134 · ▲ AI informs, the clinician decides: 183

AI might help with 306 of these. The other 11 rest on human judgment.

> **Research only. No clinician has reviewed it. Never use it for patient care.** AI wrote it. Each decision says how far it has been checked.

<details>
<summary><b>Acute leukemia</b> (21)</summary>

**Start all-trans retinoic acid before gene tests confirm suspected promyelocytic leukemia?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* start now where the patient is / start now and transfer to a leukemia center / rapid gene test first if suspicion is low
- *It depends on:* smear appearance, fibrinogen, platelet count, bleeding, white cell count, pregnancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Cancer Care Alberta: acute promyelocytic leukemia; NCCN: acute myeloid leukemia
- *Documents:* [Acute Promyelocytic Leukemia, Clinical Practice LYHE-008, Version 3](https://www.albertahealthservices.ca/assets/info/hp/cancer/if-hp-cancer-guide-lyhe008-apl.pdf) (2025)
- <sub>`hemato-001`, checked by an AI acting as a specialist</sub>

**Start urgent white cell lowering for a very high count in newly found acute leukemia?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* hydroxyurea and fluids / leukapheresis / start induction chemotherapy now
- *It depends on:* white cell count, breathlessness or confusion, leukemia type, fibrinogen and bleeding, kidney function, time to chemotherapy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASFA: therapeutic apheresis guidelines
- *Documents:* [Guidelines on the Use of Therapeutic Apheresis in Clinical Practice-Evidence-Based Approach…](https://doi.org/10.1002/jca.70141) (2026)
- <sub>`hemato-052`, checked by an AI acting as a specialist</sub>

**Which risk group and treatment intensity for a child with new lymphoblastic leukemia?**

- *When:* Risk and prognosis · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* standard-risk treatment / high-risk treatment / add immunotherapy or targeted drug / trial
- *It depends on:* age, white cell count, leukemia genetics, spinal fluid result, early residual disease, steroid pretreatment
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* NCCN: pediatric acute lymphoblastic leukemia
- *Documents:* [Pediatric Acute Lymphoblastic Leukemia, Version 2.2025, NCCN Clinical Practice Guidelines In…](https://doi.org/10.6004/jnccn.2025.0006) (2025)
- <sub>`hemato-053`, checked by an AI acting as a specialist</sub>

**Offer a trial of intensive care when new acute leukemia causes lung or kidney failure?**

- *When:* Risk and prognosis · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* full intensive care with leukemia treatment / time-limited intensive care trial with a set review day / ward treatment with agreed limits / comfort-focused care
- *It depends on:* treatable cause found, number of failing organs, chance of remission with treatment, function before illness, age and other illnesses, patient wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`hemato-256`, draft</sub>

**Take a child with acute myeloid leukemia to donor transplant in first remission?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* complete chemotherapy without transplant / donor transplant in first remission / add a targeted drug, then decide by residual disease / trial
- *It depends on:* leukemia genetics, residual disease after first course, FLT3 change, donor match, infections and organ function, family wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`hemato-265`, draft</sub>

**Add blinatumomab in first remission of B-cell lymphoblastic leukemia when no residual disease is found?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* add blinatumomab cycles to chemotherapy / chemotherapy alone / donor transplant for very high-risk genetics
- *It depends on:* age, leukemia genetics, residual disease depth, CD19 on the cells, seizures or nerve problems, access to infusion care
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASH: acute lymphoblastic leukemia in adolescents and young adults guideline; FDA: blinatumomab label
- *Documents:* [American Society of Hematology 2026 guidelines for frontline management of acute lymphoblastic…](https://doi.org/10.1182/bloodadvances.2021006469) (2026); [Oncology (Cancer)/Hematologic Malignancies Approval Notifications](https://www.fda.gov/drugs/resources-information-approved-drugs/oncology-cancerhematologic-malignancies-approval-notifications) (2026)
- <sub>`hemato-068`, checked by an AI acting as a specialist</sub>

**Add chemotherapy or gemtuzumab to tretinoin and arsenic for confirmed promyelocytic leukemia?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* tretinoin plus arsenic alone / add gemtuzumab / add idarubicin / tretinoin plus chemotherapy without arsenic
- *It depends on:* white cell count at diagnosis, QT interval, heart function, age, bleeding, pregnancy
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* Cancer Care Alberta: acute promyelocytic leukemia; NCCN: acute myeloid leukemia
- *Documents:* [Acute Promyelocytic Leukemia, Clinical Practice LYHE-008, Version 3](https://www.albertahealthservices.ca/assets/info/hp/cancer/if-hp-cancer-guide-lyhe008-apl.pdf) (2025)
- <sub>`hemato-069`, checked by an AI acting as a specialist</sub>

**Go to donor transplant in first remission of acute myeloid leukemia, or finish treatment without it?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* donor transplant / chemotherapy consolidation, with or without tablet maintenance / continue venetoclax-based treatment
- *It depends on:* genetic risk group, residual disease, age and comorbidity score, donor availability, daily function, patient goals
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ASH: acute myeloid leukemia in older adults guideline; NCCN: acute myeloid leukemia
- *Documents:* [American Society of Hematology 2025 guidelines for treating newly diagnosed acute myeloid…](https://doi.org/10.1182/bloodadvances.2025017934) (2026); [Management of Acute Myeloid Leukemia in Older Patients: An Updated Canadian Consensus](https://doi.org/10.3390/curroncol33070429) (2026); [2027 ELN Recommendations for the Diagnosis and Management of Acute Myeloid Leukemia in Adults](https://doi.org/10.1182/blood.2026036780) (2026)
- <sub>`hemato-070`, checked by an AI acting as a specialist</sub>

**Leave out intensive chemotherapy at the start of Philadelphia-positive lymphoblastic leukemia?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* kinase inhibitor plus steroids, then blinatumomab / kinase inhibitor plus reduced chemotherapy / kinase inhibitor plus intensive chemotherapy
- *It depends on:* age and fitness, heart or artery disease, ABL1 mutation, spinal fluid result, response at three months, blinatumomab access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASH: acute lymphoblastic leukemia in adolescents and young adults guideline; NCCN: acute lymphoblastic leukemia
- *Documents:* [American Society of Hematology 2026 guidelines for frontline management of acute lymphoblastic…](https://doi.org/10.1182/bloodadvances.2021006469) (2026)
- <sub>`hemato-071`, checked by an AI acting as a specialist</sub>

**Offer intensive chemotherapy or lower-intensity treatment to an older adult with acute myeloid leukemia?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* intensive chemotherapy / venetoclax-based treatment / supportive care / trial
- *It depends on:* physical function, heart and kidney function, gene and chromosome risk, other illnesses, patient goals
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ASH: acute myeloid leukemia in older adults guideline; NCCN: acute myeloid leukemia
- *Documents:* [American Society of Hematology 2025 guidelines for treating newly diagnosed acute myeloid…](https://doi.org/10.1182/bloodadvances.2025017934) (2026); [Management of Acute Myeloid Leukemia in Older Patients: An Updated Canadian Consensus](https://doi.org/10.3390/curroncol33070429) (2026)
- <sub>`hemato-002`, checked by an AI acting as a specialist</sub>

**Start chemotherapy during pregnancy for new acute leukemia, or deliver or end the pregnancy first?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* start pregnancy-compatible chemotherapy now / deliver first if near term / end pregnancy then treat / short bridge with leukapheresis or steroids
- *It depends on:* weeks of pregnancy, leukemia type, bleeding or infection, white cell count, fetal condition, patient wishes
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* Local policy
- <sub>`hemato-072`, checked by an AI acting as a specialist</sub>

**Use a pediatric-type regimen with asparaginase for a young adult with lymphoblastic leukemia?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* pediatric-type regimen at full asparaginase dose / pediatric-type regimen with capped or reduced asparaginase / adult-type regimen
- *It depends on:* age, body mass index, liver disease, past clot or pancreatitis, Philadelphia chromosome result, access to an experienced center
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASH: acute lymphoblastic leukemia in adolescents and young adults guideline
- *Documents:* [American Society of Hematology 2026 guidelines for frontline management of acute lymphoblastic…](https://doi.org/10.1182/bloodadvances.2021006469) (2026)
- <sub>`hemato-073`, checked by an AI acting as a specialist</sub>

**Which immune treatment first for relapsed B-cell lymphoblastic leukemia in a child or adult?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* blinatumomab / inotuzumab / engineered T-cell (CAR-T) therapy / chemotherapy to shrink disease, then immune treatment
- *It depends on:* time to relapse, blast burden, CD19 and CD22 on the cells, liver disease, earlier transplant, age
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASH: relapsed acute lymphoblastic leukemia in adolescents and young adults guideline; NCCN: acute lymphoblastic leukemia
- *Documents:* [American Society of Hematology 2026 guidelines for management of relapsed/refractory acute…](https://doi.org/10.1182/bloodadvances.2021006479) (2026); [Oncology (Cancer)/Hematologic Malignancies Approval Notifications](https://www.fda.gov/drugs/resources-information-approved-drugs/oncology-cancerhematologic-malignancies-approval-notifications) (2026)
- <sub>`hemato-074`, checked by an AI acting as a specialist</sub>

**Which targeted drug, if any, to add to intensive induction for a fit adult with acute myeloid leukemia?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* FLT3 inhibitor plus standard chemotherapy / gemtuzumab plus standard chemotherapy / liposomal daunorubicin-cytarabine / standard chemotherapy alone
- *It depends on:* FLT3 mutation and type, core-binding factor change and CD33, earlier chemotherapy or marrow disease, age, QT interval, speed of gene results
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: acute myeloid leukemia; ASH: acute myeloid leukemia in older adults guideline
- *Documents:* [American Society of Hematology 2025 guidelines for treating newly diagnosed acute myeloid…](https://doi.org/10.1182/bloodadvances.2025017934) (2026); [2027 ELN Recommendations for the Diagnosis and Management of Acute Myeloid Leukemia in Adults](https://doi.org/10.1182/blood.2026036780) (2026)
- <sub>`hemato-075`, checked by an AI acting as a specialist</sub>

**Which treatment at first relapse of acute myeloid leukemia?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* tablet matched to the mutation / intensive salvage chemotherapy then transplant / venetoclax plus azacitidine if not used before / comfort-focused care or trial
- *It depends on:* repeat FLT3, IDH, NPM1 and KMT2A results, length of remission, earlier venetoclax, fitness and donor, QT interval, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: acute myeloid leukemia; Canadian Leukemia Study Group: acute myeloid leukemia in older patients
- *Documents:* [Management of Acute Myeloid Leukemia in Older Patients: An Updated Canadian Consensus](https://doi.org/10.3390/curroncol33070429) (2026); [Oncology (Cancer)/Hematologic Malignancies Approval Notifications](https://www.fda.gov/drugs/resources-information-approved-drugs/oncology-cancerhematologic-malignancies-approval-notifications) (2026); [2027 ELN Recommendations for the Diagnosis and Management of Acute Myeloid Leukemia in Adults](https://doi.org/10.1182/blood.2026036780) (2026)
- <sub>`hemato-076`, checked by an AI acting as a specialist</sub>

**Bring in palliative care when intensive leukemia treatment or transplant begins, or wait?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* specialist palliative care from the start / leukemia team manages symptoms and refers later / refer at relapse or ICU transfer
- *It depends on:* symptom burden, chance of cure, distress or low mood, age and other illnesses, caregiver strain, patient wishes
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ASCO: palliative care
- *Documents:* [Palliative Care for Patients With Cancer: ASCO Guideline Update](https://doi.org/10.1200/jco.24.00542) (2024)
- <sub>`hemato-276`, draft</sub>

**Wait for blood counts to recover at home or in hospital after intensive leukemia chemotherapy?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* stay in hospital until counts recover / home with clinic visits several times a week / nearby lodging with daily review
- *It depends on:* fever or active infection, transfusion need, daily function, caregiver, distance from hospital, same-day clinic and bed access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`hemato-266`, draft</sub>

**Change treatment when measurable residual disease is found while in remission?**

- *When:* Monitor · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* continue plan / intensify or add immunotherapy / proceed to transplant / repeat test
- *It depends on:* test method and level, time point, leukemia genetics, donor availability, age, prior treatment
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: acute lymphoblastic leukemia; NCCN: acute myeloid leukemia
- *Documents:* [American Society of Hematology 2026 guidelines for frontline management of acute lymphoblastic…](https://doi.org/10.1182/bloodadvances.2021006469) (2026); [NCCN Guidelines® Insights: Acute Myeloid Leukemia, Version 3.2026](https://doi.org/10.6004/jnccn.2026.0028) (2026)
- <sub>`hemato-003`, checked by an AI acting as a specialist</sub>

**Delay, shorten or stop venetoclax when blood counts stay low after remission of acute myeloid leukemia?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* delay next cycle, then shorten venetoclax days / delay and repeat the marrow / stop venetoclax and keep azacitidine / continue on schedule
- *It depends on:* neutrophil and platelet count, days below target, latest marrow result, infections, TP53 status, transplant plans
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: venetoclax label; Canadian Leukemia Study Group: acute myeloid leukemia in older patients
- *Documents:* [Management of Acute Myeloid Leukemia in Older Patients: An Updated Canadian Consensus](https://doi.org/10.3390/curroncol33070429) (2026); [VENCLEXTA (venetoclax) prescribing information](https://www.accessdata.fda.gov/drugsatfda_docs/label/2026/208573s032lbl.pdf) (2026)
- <sub>`hemato-077`, checked by an AI acting as a specialist</sub>

**Give asparaginase again after an allergic reaction, a clot or pancreatitis?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* switch to an Erwinia product after allergy / restart same drug with anticoagulant or closer monitoring / stop asparaginase for good
- *It depends on:* type and severity of reaction, asparaginase activity level, clot site and anticoagulant, amylase, lipase and scan, doses left, leukemia risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASH: acute lymphoblastic leukemia in adolescents and young adults guideline
- *Documents:* [American Society of Hematology 2026 guidelines for frontline management of acute lymphoblastic…](https://doi.org/10.1182/bloodadvances.2021006469) (2026)
- <sub>`hemato-078`, checked by an AI acting as a specialist</sub>

**Start steroids now for fever and breathlessness on a menin, IDH or arsenic-based leukemia drug?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* steroids now and continue the drug / steroids now and pause the drug / steroids plus antibiotics while causes are sorted out
- *It depends on:* days since drug started, oxygen level and chest imaging, weight gain or swelling, white cell rise, kidney function, infection tests
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: revumenib label; Cancer Care Alberta: acute promyelocytic leukemia
- *Documents:* [REVUFORJ (revumenib) prescribing information](https://www.accessdata.fda.gov/drugsatfda_docs/label/2024/218944s000lbl.pdf) (2024); [Acute Promyelocytic Leukemia, Clinical Practice LYHE-008, Version 3](https://www.albertahealthservices.ca/assets/info/hp/cancer/if-hp-cancer-guide-lyhe008-apl.pdf) (2025)
- <sub>`hemato-079`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Anticoagulant bleeding</b> (4)</summary>

**Reverse warfarin with vitamin K alone, or add prothrombin complex concentrate or plasma?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* vitamin K alone / vitamin K plus prothrombin complex concentrate / vitamin K plus plasma
- *It depends on:* INR, bleeding site and severity, urgency of surgery, reason for anticoagulation, heart failure or fluid overload
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASH: optimal management of anticoagulation therapy guideline; ACC: bleeding on oral anticoagulants
- *Documents:* [American Society of Hematology 2018 guidelines for management of venous thromboembolism:…](https://doi.org/10.1182/bloodadvances.2018024893) (2018); [Management of Serious/Life-threatening Bleeding and Urgent Surgery in Patients Taking Oral…](https://doi.org/10.1016/j.chest.2026.11.048) (2026); [2020 ACC Expert Consensus Decision Pathway on Management of Bleeding in Patients on Oral…](https://doi.org/10.1016/j.jacc.2020.04.053) (2020)
- *Also faced in:* [Medication safety and care transitions](medication-safety-and-care-transitions.md)
- <sub>`hemato-054`, checked by an AI acting as a specialist</sub>

**Continue, switch or stop the anticoagulant for repeated minor bleeding or bruising?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* continue and treat the bleeding site / stop aspirin or interacting drug / switch anticoagulant or correct dose / stop anticoagulant
- *It depends on:* bleeding site and frequency, hemoglobin trend, dose fit for kidney function and weight, aspirin or other interacting drugs, clot or stroke risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC: bleeding on oral anticoagulants
- *Documents:* [2020 ACC Expert Consensus Decision Pathway on Management of Bleeding in Patients on Oral…](https://doi.org/10.1016/j.jacc.2020.04.053) (2020)
- <sub>`hemato-080`, checked by an AI acting as a specialist</sub>

**What to change when periods become very heavy on an anticoagulant?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* continue anticoagulant and add hormonal treatment / switch anticoagulant / add tranexamic acid once clot is no longer recent / lower dose if past first treatment phase
- *It depends on:* time since clot, current drug, hemoglobin and ferritin, contraception need, fibroids, wish to conceive
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`hemato-081`, checked by an AI acting as a specialist</sub>

**When to restart the anticoagulant after a major bleed?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* restart early / delay restart / switch drug or dose / stop permanently
- *It depends on:* bleeding site and control, original reason and clot risk, kidney function, repeat imaging, patient wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC: bleeding on oral anticoagulants; ASH: optimal management of anticoagulation therapy guideline
- *Documents:* [American Society of Hematology 2018 guidelines for management of venous thromboembolism:…](https://doi.org/10.1182/bloodadvances.2018024893) (2018); [Management of Serious/Life-threatening Bleeding and Urgent Surgery in Patients Taking Oral…](https://doi.org/10.1016/j.chest.2026.11.048) (2026); [2020 ACC Expert Consensus Decision Pathway on Management of Bleeding in Patients on Oral…](https://doi.org/10.1016/j.jacc.2020.04.053) (2020)
- *Also faced in:* [Medication safety and care transitions](medication-safety-and-care-transitions.md)
- <sub>`hemato-004`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Anticoagulant management</b> (13)</summary>

**Confirm a high fingerstick INR with a vein sample before changing the dose?**

- *When:* Diagnose · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Send a vein sample and wait / Send it and hold tonight's dose meanwhile / Act on the fingerstick result
- *It depends on:* INR value, meter's upper limit, bleeding now, hematocrit, antiphospholipid antibodies, lab turnaround time
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Anticoagulation Forum: warfarin management
- <sub>`hemato-282`, draft</sub>

**Use a direct oral anticoagulant after bariatric surgery or at very high body weight?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* direct oral anticoagulant / direct oral anticoagulant with a level check / warfarin / low molecular weight heparin early after surgery
- *It depends on:* type and date of surgery, body weight, reason for anticoagulant, kidney function, drug level if measured, warfarin feasibility
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ISTH: direct oral anticoagulants in obesity
- *Documents:* [Use of direct oral anticoagulants in patients with obesity for treatment and prevention of…](https://doi.org/10.1111/jth.15358) (2021)
- <sub>`hemato-082`, checked by an AI acting as a specialist</sub>

**Stop the anticoagulant before a procedure, and is heparin bridging needed?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* continue / stop without bridging / stop with bridging / delay procedure
- *It depends on:* procedure bleeding risk, drug type, kidney function, reason for anticoagulant, time since last clot, valve type
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CHEST: perioperative antithrombotic therapy; Thrombosis Canada: perioperative anticoagulant management
- *Documents:* [Perioperative Management of Antithrombotic Therapy: An American College of Chest Physicians…](https://doi.org/10.1016/j.chest.2022.07.025) (2022); [Surgical and procedural bleed risk stratification for anticoagulated patients undergoing…](https://doi.org/10.1016/j.jtha.2025.12.031) (2026)
- *Also faced in:* [Medication safety and care transitions](medication-safety-and-care-transitions.md)
- <sub>`hemato-005`, checked by an AI acting as a specialist</sub>

**Add heparin for a single low INR in a patient with a mechanical heart valve?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* raise warfarin and recheck in days / add heparin until INR recovers / one-time warfarin boost without heparin
- *It depends on:* valve position and type, how low and how long, atrial fibrillation or past stroke, reason for low INR, bleeding risk, kidney function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`hemato-083`, checked by an AI acting as a specialist</sub>

**Change the warfarin dose for a single INR slightly out of range?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* same dose and recheck / adjust weekly dose / hold a dose
- *It depends on:* INR and trend, missed doses, new medicines, diet or illness, bleeding, target range
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ASH: optimal management of anticoagulation therapy guideline
- <sub>`hemato-006`, checked by an AI acting as a specialist</sub>

**How long can the next INR check wait after today's result?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Within days / One to two weeks / About a month / Up to twelve weeks when long stable
- *It depends on:* today's INR and recent trend, weeks of stable results, dose changed today, new drugs or illness, bleeding or falls risk, reliability with visits
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASH: optimal management of anticoagulation; CHEST: antithrombotic therapy
- *Documents:* [American Society of Hematology 2018 guidelines for management of venous thromboembolism:…](https://doi.org/10.1182/bloodadvances.2018024893) (2018)
- <sub>`hemato-279`, draft</sub>

**Which out-of-range INR results should the anticoagulation nurse call first?**

- *When:* Monitor · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Call now / Call today / Send a dosing message and recheck date
- *It depends on:* INR value, bleeding or head injury, mechanical valve or recent clot, new antibiotic, direction of change, phone contact works
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Anticoagulation Forum: core elements of anticoagulation stewardship
- <sub>`hemato-280`, draft</sub>

**What next when a patient on warfarin keeps missing INR checks?**

- *When:* Monitor · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Nurse call and same-week test / Home testing or visiting nurse / Ask the prescriber to change the drug / Written warning with copy to the prescriber
- *It depends on:* weeks overdue, last INR, reason for the clot drug, transport or money trouble, reachable by phone, suited to another drug
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Anticoagulation Forum: core elements of anticoagulation stewardship
- <sub>`hemato-281`, draft</sub>

**How often to check kidney function and blood count on a direct oral anticoagulant?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Once a year / Every six months / Every three months / Now because of a new illness
- *It depends on:* age, last kidney function and trend, low body weight, past bleeding, interacting drugs, recent illness
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Anticoagulation Forum: direct oral anticoagulant monitoring
- <sub>`hemato-283`, draft</sub>

**Who should follow this patient's anticoagulant: specialist clinic, pharmacist or family doctor?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Anticoagulation clinic / Pharmacist by phone / Family doctor with a set check plan
- *It depends on:* drug used, kidney function, past bleeds or clots, INR stability, distance, local pharmacist service
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASH: optimal management of anticoagulation
- *Documents:* [American Society of Hematology 2018 guidelines for management of venous thromboembolism:…](https://doi.org/10.1182/bloodadvances.2018024893) (2018)
- <sub>`hemato-284`, draft</sub>

**Offer home INR testing, with or without self-adjusted warfarin doses?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* clinic testing / home testing with clinic dosing / home testing with self-dosing / switch to a direct oral anticoagulant if eligible
- *It depends on:* INR stability, skill and eyesight, support at home, years of treatment ahead, clinic travel, device coverage
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASH: optimal management of anticoagulation therapy guideline
- *Documents:* [American Society of Hematology 2018 guidelines for management of venous thromboembolism:…](https://doi.org/10.1182/bloodadvances.2018024893) (2018)
- <sub>`hemato-084`, checked by an AI acting as a specialist</sub>

**Stop the anticoagulant for a patient nearing the end of life?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* continue / switch to a simpler drug or lower dose / stop
- *It depends on:* expected survival, reason for anticoagulant, time since clot, bleeding or bruising, swallowing and kidney function, patient wishes
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* Local policy
- <sub>`hemato-085`, checked by an AI acting as a specialist</sub>

**When to restart the full-dose anticoagulant after surgery?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* restart next day / wait two to three days / low preventive dose first then full dose / delay longer for bleeding
- *It depends on:* procedure bleeding risk, bleeding at the site, clot or stroke risk, kidney function, epidural catheter, drug type
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CHEST: perioperative antithrombotic therapy
- *Documents:* [Perioperative Management of Antithrombotic Therapy: An American College of Chest Physicians…](https://doi.org/10.1016/j.chest.2022.07.025) (2022); [Surgical and procedural bleed risk stratification for anticoagulated patients undergoing…](https://doi.org/10.1016/j.jtha.2025.12.031) (2026)
- <sub>`hemato-086`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Aplastic anemia</b> (6)</summary>

**Start preventive antibiotic and mold-active antifungal drugs in severe aplastic anemia?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* both antibiotic and antifungal / antifungal only / neither, with urgent fever plan
- *It depends on:* neutrophil count, expected time to recovery, past fungal infection, liver tests, heart rhythm and drug interactions, antithymocyte globulin planned
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASH: aplastic anemia guideline
- *Documents:* [American Society of Hematology 2026 guidelines for the diagnosis and management of severe and…](https://doi.org/10.1182/bloodadvances.2025019051) (2026)
- <sub>`hemato-087`, checked by an AI acting as a specialist</sub>

**Wait for telomere and inherited marrow failure tests before treating severe aplastic anemia?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* send tests and start treatment / wait for results before transplant conditioning / treat without testing
- *It depends on:* age, family history of marrow, lung or liver disease, body features, neutrophil count, donor plans, test turnaround time
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASH: aplastic anemia guideline
- *Documents:* [American Society of Hematology 2026 guidelines for the diagnosis and management of severe and…](https://doi.org/10.1182/bloodadvances.2025019051) (2026)
- <sub>`hemato-088`, checked by an AI acting as a specialist</sub>

**Go straight to donor transplant or give immune suppression first in severe aplastic anemia?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* matched sibling transplant / immune suppression plus eltrombopag / matched unrelated donor transplant / half-matched donor transplant
- *It depends on:* age, matched sibling or unrelated donor, neutrophil count, active infection, other illnesses, inherited marrow failure testing
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASH: aplastic anemia guideline; ASTCT: transplant for severe aplastic anemia
- *Documents:* [American Society of Hematology 2026 guidelines for the diagnosis and management of severe and…](https://doi.org/10.1182/bloodadvances.2025019051) (2026); [Allogeneic Hematopoietic Cell Transplantation for the Treatment of Severe Aplastic Anemia:…](https://doi.org/10.1016/j.jtct.2024.09.017) (2024)
- <sub>`hemato-055`, checked by an AI acting as a specialist</sub>

**Treat or watch moderate aplastic anemia that does not need regular transfusion?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* watch with regular counts / cyclosporine with or without eltrombopag / treat as severe disease
- *It depends on:* trend in counts, transfusions, infections, age and work, hemoglobinuria clone, inherited marrow failure tests
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`hemato-089`, checked by an AI acting as a specialist</sub>

**Which treatment when aplastic anemia returns after an earlier response?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* restart or raise cyclosporine / second antithymocyte globulin course / donor transplant
- *It depends on:* age, time since response, whether cyclosporine was being lowered, donor available, new chromosome change, infection
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASH: aplastic anemia guideline
- *Documents:* [American Society of Hematology 2026 guidelines for the diagnosis and management of severe and…](https://doi.org/10.1182/bloodadvances.2025019051) (2026)
- <sub>`hemato-090`, checked by an AI acting as a specialist</sub>

**Which treatment when severe aplastic anemia has not responded to first immune suppression?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* donor transplant / second antithymocyte globulin course / wait longer on cyclosporine and eltrombopag
- *It depends on:* months since treatment, neutrophil count, age, donor type available, new clone or chromosome change, organ function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASH: aplastic anemia guideline; ASTCT: transplant for severe aplastic anemia
- *Documents:* [American Society of Hematology 2026 guidelines for the diagnosis and management of severe and…](https://doi.org/10.1182/bloodadvances.2025019051) (2026); [Allogeneic Hematopoietic Cell Transplantation for the Treatment of Severe Aplastic Anemia:…](https://doi.org/10.1016/j.jtct.2024.09.017) (2024)
- <sub>`hemato-091`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Blood removal treatment</b> (1)</summary>

**Take the planned unit of blood off today for high iron or a high red cell count?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Take a full unit / Take a smaller amount with fluid / Postpone and recheck
- *It depends on:* hemoglobin or hematocrit today, blood pressure, fainting last time, ferritin or hematocrit target, heart disease, fluids taken
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACG: hereditary hemochromatosis; NCCN: myeloproliferative neoplasms
- <sub>`hemato-301`, draft</sub>

</details>

<details>
<summary><b>Bone marrow biopsy</b> (2)</summary>

**Do this bone marrow biopsy with numbing alone, or add sedation?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Local numbing alone / Add an anti-anxiety tablet / Add inhaled gas / Book with IV sedation
- *It depends on:* past experience and fear, age, sleep apnea or lung disease, escort home, fasting, body size
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASA: procedural sedation
- <sub>`hemato-308`, draft</sub>

**Go ahead with a marrow biopsy today in a patient on a blood thinner?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Go ahead with longer pressure / Delay until the drug wears off / Take liquid marrow only today
- *It depends on:* drug and last dose time, kidney function, platelet count, reason for the thinner, urgency of the result, body size, INR on warfarin, other antiplatelet drugs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ISTH: procedure bleeding risk; CHEST: perioperative antithrombotic management
- <sub>`hemato-309`, draft</sub>

</details>

<details>
<summary><b>CAR-T cell therapy</b> (8)</summary>

**Step up infection prevention before CAR-T infusion when long-lasting low counts look likely?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* usual preventive drugs and count checks / add antibacterial and mold-active prevention / add early growth factor and keep stored stem cells ready / delay infusion to treat infection
- *It depends on:* blood counts before treatment, C-reactive protein and ferritin, recent infections, past transplant, marrow disease, stored stem cells
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* Local policy
- *Documents:* [The CAR-HEMATOTOX score as a prognostic model of toxicity and response in patients receiving…](https://doi.org/10.1186/s13045-023-01465-x) (2023); [The CAR-HEMATOTOX score identifies patients at high risk for hematological toxicity,…](https://doi.org/10.1002/ajh.27056) (2023)
- <sub>`hemato-257`, draft</sub>

**Who gets the next CAR-T manufacturing or bed slot when several are waiting?**

- *When:* Choose treatment · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Next open slot / Hold with bridging treatment / Offer another product or trial / Refer to a center with a free slot
- *It depends on:* speed of disease growth, chance of benefit, bridging possible, other options, organ function, weeks already waited
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ASTCT: cellular therapy access and allocation
- <sub>`hemato-319`, draft</sub>

**Give CAR-T cell therapy and early monitoring in hospital or as an outpatient?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* outpatient infusion with daily review / hospital stay through the high-risk days / outpatient with planned admission at first fever
- *It depends on:* product and expected timing of fever, disease burden, caregiver and distance from center, organ and nerve health, infection, access to same-day review
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`hemato-092`, checked by an AI acting as a specialist</sub>

**Give bridging treatment while CAR-T cells are being made?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* no bridging and close review / radiation to threatening sites / drug treatment chosen to spare blood counts / steroids for short control
- *It depends on:* tumor bulk and growth rate, symptoms or organ pressure, blood counts and infection, earlier drug response, site suited to radiation, days until infusion
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASTCT: transplantation and cell therapy in large B-cell lymphoma
- *Documents:* [ASTCT Clinical Practice Recommendations for Transplantation and Cellular Therapies in Diffuse…](https://doi.org/10.1016/j.jtct.2023.06.012) (2023)
- <sub>`hemato-277`, draft</sub>

**Give growth factor, stored stem cells or test the marrow for low counts weeks after CAR-T cell therapy?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* growth factor and watch / stored stem cell boost / marrow biopsy for relapse or new marrow disease / thrombopoietic drug
- *It depends on:* neutrophil count and days low, counts before infusion, ferritin and C-reactive protein, infections, stored stem cells, marrow disease
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ASTCT: grading of cell therapy toxicities
- *Documents:* [ASTCT Consensus Grading for Toxicities after Immune Effector Cell Therapy](https://doi.org/10.1016/j.jtct.2026.05.020) (2026)
- <sub>`hemato-093`, checked by an AI acting as a specialist</sub>

**Give tocilizumab or steroids for fever and confusion after engineered T-cell (CAR-T) infusion?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* supportive care / tocilizumab / steroids / both and ICU
- *It depends on:* temperature, blood pressure, oxygen need, neurologic score, days since infusion, infection tests
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASTCT: cytokine release and neurotoxicity grading; ASCO: immune-related adverse events in CAR T-cell therapy
- *Documents:* [ASTCT Consensus Grading for Toxicities after Immune Effector Cell Therapy](https://doi.org/10.1016/j.jtct.2026.05.020) (2026)
- <sub>`hemato-007`, checked by an AI acting as a specialist</sub>

**Is a late tremor, facial weakness or new lump after CAR-T cell therapy caused by the treated cells?**

- *When:* Hand over and follow up · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* biopsy and test tissue for the CAR gene / start steroids for delayed nerve toxicity / treat as relapse or infection after tests
- *It depends on:* months since infusion, product target, CAR-T cell level in blood, brain MRI and spinal fluid, biopsy, T-cell clone test
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASTCT: grading of cell therapy toxicities; FDA: ciltacabtagene label
- *Documents:* [ASTCT Consensus Grading for Toxicities after Immune Effector Cell Therapy](https://doi.org/10.1016/j.jtct.2026.05.020) (2026); [Package Insert and Medication Guide - CARVYKTI](https://www.fda.gov/media/156560/download) (2025)
- <sub>`hemato-094`, checked by an AI acting as a specialist</sub>

**Let a patient leave lodging near the center and drive again after CAR-T cells?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Go home at the earliest label date / Stay nearby longer / Go home but keep the driving limit
- *It depends on:* weeks since infusion, past confusion or fever reaction, blood counts, product label, caregiver at home, local hospital ready
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: CAR-T labeling and safety program changes; ASTCT: immune effector cell therapy
- <sub>`hemato-318`, draft</sub>

</details>

<details>
<summary><b>Castleman disease</b> (1)</summary>

**Which first treatment for Castleman disease?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* remove a single node, or watch if no symptoms / siltuximab with or without steroids / siltuximab plus steroids and chemotherapy for organ failure / rituximab-based treatment for herpesvirus 8 disease
- *It depends on:* one site or many, human herpesvirus 8 and HIV tests, organ failure, C-reactive protein and albumin, fluid build-up, nerve damage or blood protein
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Castleman Disease Collaborative Network: Castleman disease; NCCN: Castleman disease
- *Documents:* [International, evidence-based consensus treatment guidelines for idiopathic multicentric…](https://doi.org/10.1182/blood-2018-07-862334) (2018); [International evidence-based consensus diagnostic and treatment guidelines for unicentric…](https://doi.org/10.1182/bloodadvances.2020003334) (2020)
- <sub>`hemato-269`, draft</sub>

</details>

<details>
<summary><b>Chronic lymphocytic leukemia</b> (6)</summary>

**Biopsy now when one lymph node grows fast in chronic lymphocytic leukemia and transformation is suspected?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* PET scan, then biopsy the most active site / biopsy the enlarging node directly / restart or change the leukemia drug and recheck in days
- *It depends on:* speed of growth, lactate dehydrogenase, fever or weight loss, PET uptake and safest site, recent pause of targeted drug, bleeding risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: chronic lymphocytic leukemia
- *Documents:* [Chronic Lymphocytic Leukemia/Small Lymphocytic Lymphoma: Mayo Clinic Systematic Management and…](https://doi.org/10.1016/j.mayocp.2026.03.001) (2026)
- <sub>`hemato-095`, checked by an AI acting as a specialist</sub>

**Start treatment for chronic lymphocytic leukemia or keep watching?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* watch and wait / start treatment / treat an immune cause of low counts first
- *It depends on:* stage, symptoms, hemoglobin and platelets, lymphocyte doubling time, node size, large or growing spleen
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* iwCLL: chronic lymphocytic leukemia; NCCN: chronic lymphocytic leukemia
- *Documents:* [Chronic Lymphocytic Leukemia/Small Lymphocytic Lymphoma: Mayo Clinic Systematic Management and…](https://doi.org/10.1016/j.mayocp.2026.03.001) (2026); [NCCN Guidelines® Insights: Chronic Lymphocytic Leukemia/Small Lymphocytic Lymphoma, Version…](https://doi.org/10.6004/jnccn.2026.0012) (2026)
- <sub>`hemato-008`, checked by an AI acting as a specialist</sub>

**Treat immune anemia or low platelets on their own, or treat the chronic lymphocytic leukemia as well?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* steroids alone / steroids plus rituximab / start leukemia treatment with steroids / steroids plus immunoglobulin
- *It depends on:* hemoglobin or platelet count, direct antiglobulin test, marrow involvement, response to steroids, current leukemia drug, infection
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: chronic lymphocytic leukemia
- <sub>`hemato-096`, checked by an AI acting as a specialist</sub>

**Which first treatment for chronic lymphocytic leukemia: fixed-duration venetoclax pair or continuous tablet?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* venetoclax plus obinutuzumab / venetoclax plus acalabrutinib / continuous covalent BTK inhibitor / pirtobrutinib if no 17p deletion
- *It depends on:* TP53 and 17p status, IGHV status, atrial fibrillation or anticoagulant, kidney function, node size, preference on visits and duration
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: chronic lymphocytic leukemia; FDA: pirtobrutinib label
- *Documents:* [Chronic Lymphocytic Leukemia/Small Lymphocytic Lymphoma: Mayo Clinic Systematic Management and…](https://doi.org/10.1016/j.mayocp.2026.03.001) (2026); [NCCN Guidelines® Insights: Chronic Lymphocytic Leukemia/Small Lymphocytic Lymphoma, Version…](https://doi.org/10.6004/jnccn.2026.0012) (2026); [Oncology (Cancer)/Hematologic Malignancies Approval Notifications](https://www.fda.gov/drugs/resources-information-approved-drugs/oncology-cancerhematologic-malignancies-approval-notifications) (2026)
- <sub>`hemato-097`, checked by an AI acting as a specialist</sub>

**Which treatment when chronic lymphocytic leukemia progresses after a BTK inhibitor and venetoclax?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* pirtobrutinib / engineered T-cell (CAR-T) therapy / venetoclax again after a long remission / donor transplant or trial
- *It depends on:* reason venetoclax stopped and time since, resistance mutations, TP53 status, fitness, speed of growth, cell therapy access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: chronic lymphocytic leukemia; ASTCT: transplant and cell therapy in chronic lymphocytic leukemia
- *Documents:* [NCCN Guidelines® Insights: Chronic Lymphocytic Leukemia/Small Lymphocytic Lymphoma, Version…](https://doi.org/10.6004/jnccn.2026.0012) (2026); [Clinical Practice Recommendations on the Role Of Allogeneic Hematopoietic Cell Transplantation…](https://doi.org/10.1016/j.jtct.2025.06.002) (2025); [Oncology (Cancer)/Hematologic Malignancies Approval Notifications](https://www.fda.gov/drugs/resources-information-approved-drugs/oncology-cancerhematologic-malignancies-approval-notifications) (2026)
- <sub>`hemato-098`, checked by an AI acting as a specialist</sub>

**Change the BTK inhibitor when new atrial fibrillation or troublesome bruising appears?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* continue and treat the heart rhythm / switch to a more selective covalent inhibitor / switch to pirtobrutinib / change to venetoclax-based treatment
- *It depends on:* heart rate and symptoms, stroke risk score, anticoagulant or aspirin use, bleeding severity, which inhibitor, leukemia control
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: chronic lymphocytic leukemia
- *Also faced in:* [Cardiology](cardiology.md)
- <sub>`hemato-099`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Chronic myeloid leukemia</b> (6)</summary>

**Which first kinase inhibitor for new chronic-phase chronic myeloid leukemia?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* imatinib / dasatinib, nilotinib or bosutinib / asciminib
- *It depends on:* disease risk score, age, heart or artery disease, lung disease, wish to stop treatment later, pregnancy plans
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* NCCN: chronic myeloid leukemia; FDA: asciminib label
- *Documents:* [Chronic Myeloid Leukemia, Version 2.2024, NCCN Clinical Practice Guidelines in Oncology](https://doi.org/10.6004/jnccn.2024.0007) (2024); [Oncology (Cancer)/Hematologic Malignancies Approval Notifications](https://www.fda.gov/drugs/resources-information-approved-drugs/oncology-cancerhematologic-malignancies-approval-notifications) (2026)
- <sub>`hemato-100`, checked by an AI acting as a specialist</sub>

**Which treatment for blast phase chronic myeloid leukemia?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* kinase inhibitor plus chemotherapy, then transplant / kinase inhibitor plus lower-intensity treatment / kinase inhibitor alone for comfort / trial
- *It depends on:* myeloid or lymphoid blasts, ABL1 mutation, earlier inhibitors, fitness, donor availability, heart and artery disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: chronic myeloid leukemia
- <sub>`hemato-101`, checked by an AI acting as a specialist</sub>

**Pause, lower or switch the kinase inhibitor after a new lung effusion or artery blockage?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* pause then restart at a lower dose / switch to a drug with less of that risk / stop and monitor if the response is deep
- *It depends on:* which inhibitor, effusion size and oxygen level, type of artery event, BCR-ABL1 level, known mutations, heart risk factors
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: chronic myeloid leukemia
- *Documents:* [Chronic Myeloid Leukemia, Version 2.2024, NCCN Clinical Practice Guidelines in Oncology](https://doi.org/10.6004/jnccn.2024.0007) (2024)
- <sub>`hemato-102`, checked by an AI acting as a specialist</sub>

**Stop the kinase inhibitor before conception, or at a positive test, in chronic myeloid leukemia?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* stop before trying to conceive and monitor / stop at once on a positive test and monitor / switch to interferon
- *It depends on:* depth and length of molecular response, weeks of pregnancy, which inhibitor, blood counts, age and fertility, patient wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: chronic myeloid leukemia
- *Documents:* [Chronic Myeloid Leukemia, Version 2.2024, NCCN Clinical Practice Guidelines in Oncology](https://doi.org/10.6004/jnccn.2024.0007) (2024)
- <sub>`hemato-103`, checked by an AI acting as a specialist</sub>

**Switch the kinase inhibitor when the BCR-ABL1 level misses its milestone?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* continue and recheck sooner / check adherence and test for mutations / switch drug / refer for transplant review
- *It depends on:* BCR-ABL1 trend, time on treatment, adherence, side effects, resistance mutation, drug interactions
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* NCCN: chronic myeloid leukemia
- *Documents:* [Chronic Myeloid Leukemia, Version 2.2024, NCCN Clinical Practice Guidelines in Oncology](https://doi.org/10.6004/jnccn.2024.0007) (2024)
- <sub>`hemato-009`, checked by an AI acting as a specialist</sub>

**Try stopping the kinase inhibitor after years of deep response in chronic myeloid leukemia?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* stop and test monthly / lower the dose first, then stop / continue treatment
- *It depends on:* years on treatment, length of deep molecular response, earlier resistance or advanced phase, transcript type, access to monthly testing, patient preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: chronic myeloid leukemia
- *Documents:* [Chronic Myeloid Leukemia, Version 2.2024, NCCN Clinical Practice Guidelines in Oncology](https://doi.org/10.6004/jnccn.2024.0007) (2024)
- <sub>`hemato-104`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Chronic myelomonocytic leukemia</b> (2)</summary>

**Is a lasting high monocyte count reactive, or chronic myelomonocytic leukemia?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* treat the cause and repeat counts / blood gene panel and monocyte flow test / marrow with chromosomes and genes
- *It depends on:* months of high monocytes, infection or inflammation, low counts or abnormal smear, spleen size, monocyte subset test, gene panel
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: myelodysplastic syndromes
- <sub>`hemato-105`, checked by an AI acting as a specialist</sub>

**Refer for transplant, treat with drugs or watch in chronic myelomonocytic leukemia?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* refer for transplant / hypomethylating drug / hydroxyurea / watch
- *It depends on:* risk score with gene results, blast percentage, white cell count and spleen, low counts, age and donor, symptoms
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* NCCN: myelodysplastic syndromes
- *Documents:* [Molecular-Based Ecosystem to Improve Personalized Medicine in Chronic Myelomonocytic Leukemia](https://doi.org/10.1200/jco-25-02116) (2026)
- <sub>`hemato-106`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Disseminated intravascular coagulation</b> (2)</summary>

**Is abnormal clotting due to disseminated coagulation, liver failure or dilution?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* treat the trigger and repeat tests in hours / replace fibrinogen and factors for dilution / give vitamin K and assess liver failure
- *It depends on:* platelet count and trend, fibrinogen trend, factor VIII level, infection or cancer or pregnancy, liver function, fluid and blood given
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ISTH: disseminated intravascular coagulation
- <sub>`hemato-107`, checked by an AI acting as a specialist</sub>

**Give platelets, plasma or fibrinogen for poor clotting tests when there is no bleeding?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* treat the trigger and hold blood products / give platelets below a set count / correct before a procedure / give heparin when clotting dominates
- *It depends on:* bleeding, platelet count, fibrinogen, planned procedure, acute promyelocytic leukemia, clot or purple fingers
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ISTH: disseminated intravascular coagulation; AABB: platelet transfusion
- *Documents:* [Platelet Transfusion: 2025 AABB and ICTMG International Clinical Practice Guidelines](https://doi.org/10.1001/jama.2025.7529) (2025)
- <sub>`hemato-108`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Giving blood at the bedside</b> (5)</summary>

**Run blood through the line already in place, or put in another?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Use the present line / Place a second arm line / Use a free central line lumen
- *It depends on:* catheter size and site, flow when flushed, other drugs running, speed needed, child or fragile veins, central line lumens free
- *AI:* ● recommends. Today: early research
- *Guidance to check:* INS: Infusion Therapy Standards; AABB: transfusion service standards
- <sub>`hemato-289`, draft</sub>

**Pause the blood to give an urgent IV drug, or find another line?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Give the drug by a second line / Pause, flush, give the drug and restart / Finish the unit first
- *It depends on:* urgency of the drug, minutes of blood left, second line available, drug mixing risk, unit time limit, bleeding
- *AI:* ● recommends. Today: early research
- *Guidance to check:* INS: Infusion Therapy Standards; AABB: transfusion service standards
- <sub>`hemato-290`, draft</sub>

**Start a unit that has been waiting at the bedside, or send it back?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start now and finish within the limit / Return it to the blood bank at once / Ask the blood bank to split the unit
- *It depends on:* minutes out of storage, transport box used, line and consent ready, expected infusion time, replacement unit available, urgency
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AABB: transfusion service standards
- <sub>`hemato-291`, draft</sub>

**Use a blood warmer for this transfusion?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Use a warmer / Give at room temperature / Use a rapid infuser with warming
- *It depends on:* speed of infusion, body temperature, cold antibodies, newborn or child, number of units, warmer checked and ready
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AABB: transfusion service standards; AORN: preventing low body temperature
- <sub>`hemato-292`, draft</sub>

**Watch this patient more closely than the standard checks during transfusion?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Standard set times / Extra checks by the nurse / Continuous monitoring on a staffed unit
- *It depends on:* age and size, heart or kidney failure, past reactions, able to report symptoms, sedation, infusion speed
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AABB: transfusion service standards; Joint Commission: transfusion tracer
- <sub>`hemato-293`, draft</sub>

</details>

<details>
<summary><b>Hairy cell leukemia</b> (1)</summary>

**Start a purine drug now for hairy cell leukemia, or hold off when there is infection?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* watch while counts hold and no symptoms / purine drug with or without rituximab / BRAF blocker with or without rituximab while infected / treat infection first, then purine drug
- *It depends on:* neutrophil count and infection, hemoglobin and platelets, spleen symptoms, BRAF V600E result, kidney function, pregnancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: hairy cell leukemia
- <sub>`hemato-270`, draft</sub>

</details>

<details>
<summary><b>Hemolytic anemia</b> (10)</summary>

**Add steroids or blood after stopping a medicine suspected of causing sudden hemolysis?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* stop the medicine and watch / stop and add steroids while antibody tests run / stop and transfuse now
- *It depends on:* days since drug started, hemoglobin and rate of fall, chest pain or confusion, direct antiglobulin test, G6PD status, kidney function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`hemato-109`, checked by an AI acting as a specialist</sub>

**Transfuse a child with sickle cell disease or spherocytosis whose red cell production suddenly stops?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* admit, isolate and transfuse slowly / admit, isolate and recheck within hours / home with next-day counts if stable and recovering
- *It depends on:* hemoglobin against usual, reticulocyte count, pulse and breathing, spleen size, fever or sick contacts, pregnant contacts
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NIH: sickle cell disease expert panel
- <sub>`hemato-268`, draft</sub>

**Is new hemolysis immune, mechanical or inherited, and is it dangerous today?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* treat as immune / investigate microangiopathy / test for inherited cause
- *It depends on:* direct antiglobulin test, smear, haptoglobin and lactate dehydrogenase, medicines, recent transfusion, family history
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`hemato-010`, checked by an AI acting as a specialist</sub>

**Trust a normal G6PD level taken during or soon after hemolysis?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* accept the result / avoid triggers and repeat after recovery / order gene test
- *It depends on:* timing of the test, reticulocyte count, recent transfusion, sex, ancestry and family history, trigger drug or food
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CPIC: medicines in G6PD deficiency
- *Documents:* [Expanded Clinical Pharmacogenetics Implementation Consortium Guideline for Medication Use in…](https://doi.org/10.1002/cpt.2735) (2023)
- *Also faced in:* [Pathology and laboratory](pathology-and-laboratory.md)
- <sub>`hemato-110`, checked by an AI acting as a specialist</sub>

**Add rituximab to steroids at diagnosis of warm autoimmune hemolytic anemia?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* steroids alone / steroids plus rituximab now / add rituximab only if response is slow
- *It depends on:* hemoglobin and rate of fall, reticulocyte response, hepatitis B status, age and diabetes, lymphoma or lupus, vaccine status
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Diagnosis and treatment of autoimmune hemolytic anemia in adults: Recommendations from the…](https://doi.org/10.1016/j.blre.2019.100648) (2020)
- <sub>`hemato-111`, checked by an AI acting as a specialist</sub>

**Remove all, part or none of the spleen in a child with hereditary spherocytosis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* keep the spleen / partial removal / full removal after vaccines
- *It depends on:* age, hemoglobin and transfusions, growth and tiredness, gallstones, vaccines completed, family preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`hemato-112`, checked by an AI acting as a specialist</sub>

**Transfuse in severe autoimmune hemolysis when no fully compatible blood can be found?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* transfuse least incompatible unit / wait for further testing / treat without transfusion
- *It depends on:* hemoglobin and rate of fall, chest pain or confusion, transfusion history, alloantibody testing, reticulocyte count
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`hemato-011`, checked by an AI acting as a specialist</sub>

**Use a medicine flagged as risky in a patient with G6PD deficiency?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* use a different drug / give with blood count checks / give as usual
- *It depends on:* drug risk class, enzyme activity, sex and gene result, hemoglobin now, seriousness of the condition treated, alternatives
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CPIC: medicines in G6PD deficiency
- *Documents:* [Expanded Clinical Pharmacogenetics Implementation Consortium Guideline for Medication Use in…](https://doi.org/10.1002/cpt.2735) (2023)
- <sub>`hemato-113`, checked by an AI acting as a specialist</sub>

**Which next treatment when warm autoimmune hemolysis returns as steroids are lowered?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* rituximab / nipocalimab / mycophenolate or azathioprine / spleen removal
- *It depends on:* earlier rituximab use and response, steroid dose needed, infection risk, underlying lymphoma or lupus, age, fitness for surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: nipocalimab label
- *Documents:* [Diagnosis and treatment of autoimmune hemolytic anemia in adults: Recommendations from the…](https://doi.org/10.1016/j.blre.2019.100648) (2020); [FDA Approves First Drug for Warm Autoimmune Hemolytic Anemia](https://www.fda.gov/drugs/news-events-human-drugs/fda-approves-first-drug-warm-autoimmune-hemolytic-anemia) (2026)
- <sub>`hemato-114`, checked by an AI acting as a specialist</sub>

**Which treatment for cold agglutinin disease causing anemia?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* keep warm and watch / rituximab with or without bendamustine / sutimlimab / trial
- *It depends on:* hemoglobin and transfusion need, finger and toe symptoms, marrow lymphoma clone, urgency, age and infection risk, vaccine status
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: sutimlimab label
- *Documents:* [Diagnosis and treatment of autoimmune hemolytic anemia in adults: Recommendations from the…](https://doi.org/10.1016/j.blre.2019.100648) (2020); [Diagnosis and management of cold agglutinin disease](https://doi.org/10.1182/hematology.2025000718) (2025)
- <sub>`hemato-115`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Hemophagocytic syndrome</b> (2)</summary>

**Start treatment for suspected hemophagocytic syndrome before the workup is finished?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* treat the trigger and recheck within hours / steroids plus trigger treatment / steroids plus etoposide / anakinra or another cytokine blocker
- *It depends on:* fever, ferritin, blood counts, triglycerides and fibrinogen, marrow findings, organ failure and trigger
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* Histiocyte Society: hemophagocytic lymphohistiocytosis in critical illness
- *Documents:* [Consensus-Based Guidelines for the Recognition, Diagnosis, and Management of Hemophagocytic…](https://doi.org/10.1097/ccm.0000000000005361) (2022)
- <sub>`hemato-012`, checked by an AI acting as a specialist</sub>

**Which drug to add when hemophagocytic syndrome worsens on steroids?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* etoposide / anakinra / ruxolitinib / emapalumab
- *It depends on:* trigger found, organ failure, ferritin trend, liver function and blood counts, pregnancy, inherited form
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Histiocyte Society: hemophagocytic lymphohistiocytosis in critical illness; FDA: emapalumab label
- *Documents:* [Consensus-Based Guidelines for the Recognition, Diagnosis, and Management of Hemophagocytic…](https://doi.org/10.1097/ccm.0000000000005361) (2022)
- <sub>`hemato-116`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Hemophilia</b> (16)</summary>

**Clear a child with hemophilia for a chosen sport?**

- *When:* Prevent and screen · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Agree with dose timing and protective gear / Agree to non-contact training only / Help choose a lower-risk sport
- *It depends on:* contact level of the sport, severity, prevention drug and timing, joint damage, past head bleed, family wishes
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* NBDF: Playing It Safe
- <sub>`hemato-313`, draft</sub>

**Give factor before imaging after a head injury in hemophilia?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* give factor now then CT / give recombinant factor VIIa or the plan's product for an inhibitor then CT / CT first only if it causes no delay
- *It depends on:* severity, inhibitor status, current preventive drug, injury mechanism, neurologic signs, time since last dose
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* National Bleeding Disorders Foundation: emergency department care in hemophilia
- <sub>`hemato-013`, checked by an AI acting as a specialist</sub>

**Treat a new joint bleed at home, at the center or in the emergency department?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home dose and same-day call / Hemophilia center visit today / Emergency department now
- *It depends on:* joint and swelling, injury, factor or other drug at home, inhibitor, numbness or tight muscle, ability to infuse
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NBDF: MASAC emergency department care
- <sub>`hemato-310`, draft</sub>

**Wait for a cord blood factor level before circumcision in a hemophilia carrier's newborn son?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* test cord blood and delay circumcision / test a vein sample after birth and delay circumcision / treat with factor now for signs of bleeding
- *It depends on:* family factor type and severity, cord sample quality, factor IX naturally low at birth, vacuum or forceps birth, bleeding or bulging fontanelle
- *AI:* ● recommends. Today: early research
- *Guidance to check:* National Bleeding Disorders Foundation: perinatal care in bleeding disorders
- *Documents:* [MASAC Document 265: Guidelines for Pregnancy and Perinatal Management of Women with Inherited…](https://www.bleeding.org/sites/default/files/document/files/265_0.pdf) (2021)
- <sub>`hemato-117`, checked by an AI acting as a specialist</sub>

**Attempt immune tolerance for a new factor VIII inhibitor when emicizumab already prevents bleeds?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* immune tolerance plus emicizumab / immune tolerance alone / emicizumab alone / wait for inhibitor level to fall
- *It depends on:* inhibitor level and peak, time since inhibitor appeared, age, vein access, bleeds on emicizumab, family burden
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ISTH: congenital hemophilia treatment guideline
- *Documents:* [International Society on Thrombosis and Haemostasis clinical practice guideline for treatment…](https://doi.org/10.1016/j.jtha.2024.05.026) (2024)
- <sub>`hemato-119`, checked by an AI acting as a specialist</sub>

**Give an anticoagulant for atrial fibrillation to an older man with hemophilia?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* no antithrombotic / anticoagulant with factor levels kept up / left atrial appendage closure
- *It depends on:* stroke risk score, baseline factor level, bleeds per year, current preventive drug, brain or gut bleeding history, patient wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`hemato-120`, checked by an AI acting as a specialist</sub>

**Give emicizumab from diagnosis in acquired hemophilia, or treat bleeds with other agents only?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* bypassing agent or porcine factor for bleeds only / emicizumab prevention with recombinant factor VIIa for breakthrough bleeds / watch minor skin bleeding closely
- *It depends on:* bleeding site and severity, age, heart or artery disease, past clot, inhibitor level, assays available
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* National Bleeding Disorders Foundation: emicizumab in acquired hemophilia
- *Documents:* [MASAC Document 292: Clinical Practice Recommendations on the Off-Label Use of Emicizumab for…](https://www.bleeding.org/healthcare-professionals/guidelines-on-care/masac-documents/masac-document-292-national-bleeding-disorder-clinical-practice-recommendations-on-the-off-label-use-of-emicizumab-for-the-treatment-of-acquired-hemophilia-a) (2025)
- <sub>`hemato-121`, checked by an AI acting as a specialist</sub>

**Move from factor infusions to a non-factor preventive drug or gene therapy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* continue factor / emicizumab (hemophilia A only) / rebalancing agent / gene therapy (adults with hemophilia B only)
- *It depends on:* hemophilia type, inhibitor history, bleeds per year, clot and gallbladder history, liver health, age
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* National Bleeding Disorders Foundation: licensed bleeding disorder products; FDA: etranacogene dezaparvovec label
- *Documents:* [MASAC Document 299: Recommendations Concerning Products Licensed for the Treatment of…](https://www.bleeding.org/sites/default/files/document/files/MASAC-Products-Licensed.pdf) (2026); [MASAC Document 295: Recommendation on the Use and Management of Antithrombin Inhibitor](https://www.bleeding.org/healthcare-professionals/guidelines-on-care/masac-documents/masac-document-295-recommendation-on-the-use-and-management-of-antithrombin-inhibitor) (2025); [BioMarin pulls Roctavian hemophilia A gene therapy from US market](https://www.bleeding.org/news/biomarin-pulls-roctavian-hemophilia-a-gene-therapy-from-us-market) (2026)
- *Also faced in:* [Genetics and rare disease](genetics-and-rare-disease.md)
- <sub>`hemato-014`, checked by an AI acting as a specialist</sub>

**Plan a vaginal or cesarean birth for a carrier expecting a boy at risk of severe hemophilia?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* vaginal birth without vacuum or forceps / planned cesarean / transfer care to a center with hemophilia support
- *It depends on:* baby's sex and gene result, mother's third-trimester factor level, obstetric history, hemophilia center nearby, mother's preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* National Bleeding Disorders Foundation: perinatal care in bleeding disorders
- *Documents:* [MASAC Document 265: Guidelines for Pregnancy and Perinatal Management of Women with Inherited…](https://www.bleeding.org/sites/default/files/document/files/265_0.pdf) (2021)
- <sub>`hemato-118`, checked by an AI acting as a specialist</sub>

**Start immune suppression at once for acquired hemophilia in a frail older adult, or delay?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* steroids alone / steroids plus rituximab or cyclophosphamide / delay while emicizumab prevents bleeds / treat underlying cause first
- *It depends on:* factor VIII and inhibitor levels, infection risk, frailty, diabetes, cancer or autoimmune trigger, emicizumab in use
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* National Bleeding Disorders Foundation: emicizumab in acquired hemophilia
- *Documents:* [MASAC Document 292: Clinical Practice Recommendations on the Off-Label Use of Emicizumab for…](https://www.bleeding.org/healthcare-professionals/guidelines-on-care/masac-documents/masac-document-292-national-bleeding-disorder-clinical-practice-recommendations-on-the-off-label-use-of-emicizumab-for-the-treatment-of-acquired-hemophilia-a) (2025)
- <sub>`hemato-122`, checked by an AI acting as a specialist</sub>

**Start regular bleed prevention in an infant with severe hemophilia before the first joint bleed?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* emicizumab (hemophilia A only) / regular factor infusions / emicizumab plus small planned factor exposure / delay and treat first bleed
- *It depends on:* hemophilia A or B, age and weight, vein access, bleeds so far, inhibitor risk from family or gene, planned procedures
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ISTH: congenital hemophilia treatment guideline; National Bleeding Disorders Foundation: licensed bleeding disorder products
- *Documents:* [International Society on Thrombosis and Haemostasis clinical practice guideline for treatment…](https://doi.org/10.1016/j.jtha.2024.05.026) (2024)
- <sub>`hemato-123`, checked by an AI acting as a specialist</sub>

**Which agent to stop bleeding in a patient with a factor VIII inhibitor?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* recombinant factor VIIa / activated prothrombin complex concentrate if not on emicizumab / porcine factor VIII (acquired only) / high-dose factor VIII for a low inhibitor level
- *It depends on:* inhibitor level, bleeding site, emicizumab or rebalancing drug use, inherited or acquired inhibitor, clot risk, prior response
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* National Bleeding Disorders Foundation: licensed bleeding disorder products; National Bleeding Disorders Foundation: emicizumab in acquired hemophilia
- *Documents:* [MASAC Document 299: Recommendations Concerning Products Licensed for the Treatment of…](https://www.bleeding.org/sites/default/files/document/files/MASAC-Products-Licensed.pdf) (2026); [MASAC Document 292: Clinical Practice Recommendations on the Off-Label Use of Emicizumab for…](https://www.bleeding.org/healthcare-professionals/guidelines-on-care/masac-documents/masac-document-292-national-bleeding-disorder-clinical-practice-recommendations-on-the-off-label-use-of-emicizumab-for-the-treatment-of-acquired-hemophilia-a) (2025)
- <sub>`hemato-015`, checked by an AI acting as a specialist</sub>

**How to cover surgery in a patient taking emicizumab or a rebalancing drug?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* continue drug without extra factor for a minor procedure / continue drug plus factor at product-specific dose / continue drug plus recombinant factor VIIa for inhibitors / delay surgery and replan
- *It depends on:* size of surgery, which preventive drug, antithrombin level, inhibitor status, past clot, access to special factor assays
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* National Bleeding Disorders Foundation: licensed bleeding disorder products; National Bleeding Disorders Foundation: antithrombin inhibitor use
- *Documents:* [MASAC Document 299: Recommendations Concerning Products Licensed for the Treatment of…](https://www.bleeding.org/sites/default/files/document/files/MASAC-Products-Licensed.pdf) (2026); [MASAC Document 295: Recommendation on the Use and Management of Antithrombin Inhibitor](https://www.bleeding.org/healthcare-professionals/guidelines-on-care/masac-documents/masac-document-295-recommendation-on-the-use-and-management-of-antithrombin-inhibitor) (2025)
- <sub>`hemato-124`, checked by an AI acting as a specialist</sub>

**Which clotting product when the hospital does not stock the patient's own brand?**

- *When:* Dose and deliver · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Use the patient's own supply / Use an equivalent product in stock / Start with stock and transfer to a hemophilia center
- *It depends on:* type and severity, inhibitor, site of bleeding, patient's own supply, products in stock, time to delivery
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* NBDF: MASAC emergency department care
- <sub>`hemato-311`, draft</sub>

**Hold a rebalancing drug when new leg, chest or head pain appears?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* hold drug and scan for clot now / scan for bleeding first / continue drug and review after imaging
- *It depends on:* symptom type, antithrombin level, recent factor or bypassing doses, clot risks, last bleed, line in place
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* National Bleeding Disorders Foundation: antithrombin inhibitor use; FDA: fitusiran label
- *Documents:* [MASAC Document 295: Recommendation on the Use and Management of Antithrombin Inhibitor](https://www.bleeding.org/healthcare-professionals/guidelines-on-care/masac-documents/masac-document-295-recommendation-on-the-use-and-management-of-antithrombin-inhibitor) (2025)
- <sub>`hemato-125`, checked by an AI acting as a specialist</sub>

**Give another clotting factor dose, or stop, as a joint bleed settles?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop and return to usual prevention / Give another dose / Recheck by exam or ultrasound first
- *It depends on:* pain and movement, swelling, days since the bleed, factor level or half-life, target joint, return to school or work
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NBDF: MASAC product recommendations; World Federation of Hemophilia: treatment guidelines
- <sub>`hemato-312`, draft</sub>

</details>

<details>
<summary><b>Heparin-induced thrombocytopenia</b> (5)</summary>

**Stop heparin and send antibody tests when platelets fall in hospital?**

- *When:* Diagnose · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* continue heparin and look for other causes / stop heparin, test and give preventive-dose alternative / stop heparin, test and give full-dose alternative
- *It depends on:* 4Ts score, timing of heparin, size of platelet fall, new clot, bleeding risk, other causes
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ASH: heparin-induced thrombocytopenia guideline
- *Documents:* [American Society of Hematology 2018 guidelines for management of venous thromboembolism:…](https://doi.org/10.1182/bloodadvances.2018024489) (2018)
- *Also faced in:* [Medication safety and care transitions](medication-safety-and-care-transitions.md)
- <sub>`hemato-016`, checked by an AI acting as a specialist</sub>

**Add immune globulin when platelets stay low or clots spread despite the right anticoagulant?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* continue same anticoagulant and recheck its effect / add immune globulin / add plasma exchange
- *It depends on:* platelet trend, new clots or limb threat, days since heparin stopped, anticoagulant level, bleeding, kidney and heart function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`hemato-126`, checked by an AI acting as a specialist</sub>

**Which non-heparin anticoagulant to use while heparin-induced thrombocytopenia is confirmed?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* argatroban / bivalirudin / fondaparinux / direct oral anticoagulant
- *It depends on:* kidney function, liver function, bleeding risk, planned procedures, clot severity, pregnancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASH: heparin-induced thrombocytopenia guideline
- *Documents:* [American Society of Hematology 2018 guidelines for management of venous thromboembolism:…](https://doi.org/10.1182/bloodadvances.2018024489) (2018)
- <sub>`hemato-017`, checked by an AI acting as a specialist</sub>

**When to move from an injected drug to an oral anticoagulant in heparin-induced thrombocytopenia?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* continue injected drug / direct oral anticoagulant now / warfarin overlapped after platelets recover
- *It depends on:* platelet recovery, clot and its severity, liver and kidney function, planned procedures, drug interactions, limb threat
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASH: heparin-induced thrombocytopenia guideline
- *Documents:* [American Society of Hematology 2018 guidelines for management of venous thromboembolism:…](https://doi.org/10.1182/bloodadvances.2018024489) (2018)
- <sub>`hemato-127`, checked by an AI acting as a specialist</sub>

**Take the heparin warning off the chart after testing, or keep it?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Remove the warning / Keep it as confirmed / Reword it as past and date it / Ask hematology to review first
- *It depends on:* antibody and functional test results, clinical score at the time, time since the event, heart surgery planned, other cause found
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASH: heparin-induced thrombocytopenia
- <sub>`hemato-285`, draft</sub>

</details>

<details>
<summary><b>Immune thrombocytopenia</b> (11)</summary>

**What to give first for life-threatening bleeding in immune thrombocytopenia?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* platelets plus immune globulin plus high-dose steroid / add thrombopoietic drug or tranexamic acid / emergency splenectomy if bleeding continues
- *It depends on:* bleeding site, platelet count, antiplatelet or anticoagulant use, kidney function, past clot, earlier treatment response
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`hemato-128`, checked by an AI acting as a specialist</sub>

**Add rituximab or a thrombopoietic drug to steroids as first treatment for adult immune thrombocytopenia?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* steroids alone / steroids plus thrombopoietic drug / steroids plus rituximab
- *It depends on:* platelet count, bleeding, clot risk, infection and vaccine status, pregnancy plans, diabetes or other steroid risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASH: immune thrombocytopenia guideline
- *Documents:* [American Society of Hematology 2026 guidelines for immune thrombocytopenia: initial and…](https://doi.org/10.1182/bloodadvances.2026021269) (2026)
- <sub>`hemato-056`, checked by an AI acting as a specialist</sub>

**Give an anticoagulant when a patient with immune low platelets has a clot or atrial fibrillation?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* full dose / reduced dose while count is low / raise platelets first then start / withhold and recheck count daily
- *It depends on:* platelet count and trend, bleeding, clot site and age, stroke risk, antiphospholipid antibodies, thrombopoietic drug use
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`hemato-129`, checked by an AI acting as a specialist</sub>

**Observe or treat a child with very low platelets but only skin bruising?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* observe / short steroid course / intravenous immunoglobulin
- *It depends on:* bleeding severity, platelet count, activity level, distance from hospital, family concern
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASH: immune thrombocytopenia guideline
- *Documents:* [American Society of Hematology 2019 guidelines for immune thrombocytopenia](https://doi.org/10.1182/bloodadvances.2019000966) (2019)
- <sub>`hemato-018`, checked by an AI acting as a specialist</sub>

**Start a thrombopoietic drug in a child whose low platelets persist and limit daily life?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* observe / thrombopoietic drug / rituximab / splenectomy
- *It depends on:* bleeding, time since diagnosis, quality of life, activity limits, response to first treatment, inherited cause excluded
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASH: immune thrombocytopenia guideline
- *Documents:* [American Society of Hematology 2019 guidelines for immune thrombocytopenia](https://doi.org/10.1182/bloodadvances.2019000966) (2019)
- <sub>`hemato-130`, checked by an AI acting as a specialist</sub>

**Treat immune thrombocytopenia now in pregnancy, or wait until near delivery?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* observe with regular counts / steroids / immune globulin / steroids plus immune globulin near delivery
- *It depends on:* platelet count and trend, bleeding, weeks of pregnancy, planned epidural or cesarean, blood pressure and liver tests, earlier affected baby
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: thrombocytopenia in pregnancy
- <sub>`hemato-131`, checked by an AI acting as a specialist</sub>

**Treat or watch an adult with newly found immune thrombocytopenia and little or no bleeding?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* observe with repeat counts / short steroid course as an outpatient / admit and treat
- *It depends on:* platelet count and trend, bleeding, age over 60, anticoagulant or antiplatelet use, fall risk, access to urgent care
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASH: immune thrombocytopenia guideline
- *Documents:* [American Society of Hematology 2019 guidelines for immune thrombocytopenia](https://doi.org/10.1182/bloodadvances.2019000966) (2019)
- <sub>`hemato-132`, checked by an AI acting as a specialist</sub>

**What next when thrombopoietic drugs and rituximab have both failed?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* switch thrombopoietic drug / rilzabrutinib or fostamatinib / mycophenolate / splenectomy
- *It depends on:* bleeding, time since diagnosis, liver and infection risk, high blood pressure, fitness for surgery, certainty of diagnosis
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASH: immune thrombocytopenia guideline
- *Documents:* [American Society of Hematology 2026 guidelines for immune thrombocytopenia: initial and…](https://doi.org/10.1182/bloodadvances.2026021269) (2026)
- <sub>`hemato-133`, checked by an AI acting as a specialist</sub>

**Which second-line treatment when platelets fall as steroids are tapered?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* thrombopoietic drug / rituximab / rilzabrutinib, fostamatinib or mycophenolate / splenectomy after the first year
- *It depends on:* time since diagnosis, clot risk, infection and hepatitis B status, pregnancy plans, fitness for surgery, preference for tablets
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASH: immune thrombocytopenia guideline
- *Documents:* [American Society of Hematology 2026 guidelines for immune thrombocytopenia: initial and…](https://doi.org/10.1182/bloodadvances.2026021269) (2026)
- <sub>`hemato-019`, checked by an AI acting as a specialist</sub>

**Taper or stop a thrombopoietic drug after months of stable platelets?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* continue same dose / taper slowly with weekly counts / switch drug
- *It depends on:* platelet count and stability, time on drug, other treatment, clot risk, bleeding when doses missed, patient preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASH: immune thrombocytopenia guideline
- *Documents:* [American Society of Hematology 2026 guidelines for immune thrombocytopenia: initial and…](https://doi.org/10.1182/bloodadvances.2026021269) (2026)
- <sub>`hemato-134`, checked by an AI acting as a specialist</sub>

**Let a child with low platelets go back to school sports?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Full return / School and non-contact activity only / Stay off sport until the next count
- *It depends on:* platelet count and trend, skin or mouth bleeding, contact level of the sport, past head injury, treatment in use, child's wishes
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ASH: immune thrombocytopenia; AAP: medical conditions affecting sports participation
- <sub>`hemato-315`, draft</sub>

</details>

<details>
<summary><b>Iron deficiency anemia</b> (7)</summary>

**Is a normal ferritin hiding iron deficiency in a patient with chronic inflammation or kidney disease?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* treat as iron deficiency / treat the inflammation and recheck / add soluble transferrin receptor or reticulocyte hemoglobin
- *It depends on:* ferritin, fasting transferrin saturation, C-reactive protein, eGFR, red cell size, heart failure
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASH: iron deficiency diagnosis guideline; AGA: gastrointestinal evaluation of iron deficiency anemia
- *Documents:* [American Society of Hematology 2026 guidelines for diagnosis of iron deficiency](https://doi.org/10.1182/bloodadvances.2025015950) (2026)
- <sub>`hemato-021`, checked by an AI acting as a specialist</sub>

**Switch from oral to intravenous iron?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* continue oral iron / change oral schedule / give intravenous iron
- *It depends on:* response to oral iron, side effects, ongoing blood loss, trimester, bowel disease or bariatric surgery, time to surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGA: management of iron deficiency anemia; ACOG: anemia in pregnancy
- *Documents:* [AGA Clinical Practice Update on Management of Iron Deficiency Anemia: Expert Review](https://doi.org/10.1016/j.cgh.2024.03.046) (2024); [Management of iron deficiency in children, adults, and pregnant individuals: evidence-based…](https://doi.org/10.1016/s2352-3026%2825%2900038-9) (2025)
- <sub>`hemato-022`, checked by an AI acting as a specialist</sub>

**Which intravenous iron product for this patient?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* ferric derisomaltose or low-molecular-weight iron dextran / ferric carboxymaltose with phosphate checks / ferumoxytol / iron sucrose over several visits
- *It depends on:* low phosphate or bone disease risk, need for repeat courses, number of visits possible, past iron reaction, MRI planned soon, pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGA: management of iron deficiency anemia; FDA: ferric carboxymaltose label
- *Documents:* [AGA Clinical Practice Update on Management of Iron Deficiency Anemia: Expert Review](https://doi.org/10.1016/j.cgh.2024.03.046) (2024); [Expert consensus guidelines: Intravenous iron uses, formulations, administration, and…](https://doi.org/10.1002/ajh.27220) (2024); [Intravenous iron administration and management of adverse events: a systematic review and…](https://doi.org/10.1016/j.bja.2026.04.073) (2026)
- <sub>`hemato-135`, checked by an AI acting as a specialist</sub>

**Restart the iron infusion after flushing or chest tightness, or stop for good?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* pause, watch and restart slowly / stop and give epinephrine for anaphylaxis / stop today and plan another product
- *It depends on:* blood pressure, wheeze or swelling, oxygen level, how fast symptoms settle, past drug allergy, product and infusion rate
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AGA: management of iron deficiency anemia
- *Documents:* [AGA Clinical Practice Update on Management of Iron Deficiency Anemia: Expert Review](https://doi.org/10.1016/j.cgh.2024.03.046) (2024); [Expert consensus guidelines: Intravenous iron uses, formulations, administration, and…](https://doi.org/10.1002/ajh.27220) (2024); [Intravenous iron administration and management of adverse events: a systematic review and…](https://doi.org/10.1016/j.bja.2026.04.073) (2026)
- <sub>`hemato-136`, checked by an AI acting as a specialist</sub>

**How to change iron tablets that upset the stomach?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Take it every other day / Take it with food / Try another iron salt / Change to iron by vein
- *It depends on:* symptoms, dose and timing, hemoglobin rise so far, acid-lowering drugs, bowel disease or surgery, how soon iron is needed
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGA: iron deficiency anemia; OHSU Iron Consortium: iron deficiency
- *Documents:* [AGA Clinical Practice Update on Management of Iron Deficiency Anemia: Expert Review](https://doi.org/10.1016/j.cgh.2024.03.046) (2024)
- <sub>`hemato-298`, draft</sub>

**When to recheck ferritin and blood count after an iron infusion?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* About a month / Two to three months / Earlier because of bleeding or new weakness
- *It depends on:* date and product of the infusion, starting hemoglobin, ongoing bleeding, symptoms, pregnancy or surgery date, low phosphate risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGA: iron deficiency anemia; US expert panel: intravenous iron
- <sub>`hemato-299`, draft</sub>

**Who makes sure the cause of iron loss is found once iron is ordered?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Refer to gastroenterology now / Refer to gynecology / Family doctor with a dated recall / Hematology keeps and tracks it
- *It depends on:* age and sex, periods, bowel symptoms, past scopes, blood thinner use, family doctor in place
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGA: gastrointestinal evaluation of iron deficiency anemia
- <sub>`hemato-300`, draft</sub>

</details>

<details>
<summary><b>Less common lymphomas</b> (6)</summary>

**Start treatment tonight for suspected Burkitt lymphoma before staging is finished?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* tumor lysis prevention and low-dose lead-in treatment now / same-day transfer with tumor lysis prevention started / biopsy tonight, then treat
- *It depends on:* lactate dehydrogenase, uric acid, potassium and creatinine, airway or bowel blockage, biopsy result so far, HIV status, nerve symptoms
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: B-cell lymphomas
- <sub>`hemato-137`, checked by an AI acting as a specialist</sub>

**Cut immunosuppression alone first, or add rituximab at once, for lymphoma after organ transplant?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* reduce immunosuppression and recheck in weeks / reduce and add rituximab / reduce and add rituximab plus chemotherapy / surgery or radiation for one site
- *It depends on:* biopsy type and CD20, organ transplanted and rejection risk, symptoms and bulk, Epstein-Barr virus status, organ function, age
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: B-cell lymphomas; AST: post-transplant lymphoproliferative disorders
- *Documents:* [The IPTA Nashville consensus conference on post-transplant lymphoproliferative disorders after…](https://doi.org/10.1111/petr.14781) (2024)
- <sub>`hemato-138`, checked by an AI acting as a specialist</sub>

**Include own-cell transplant in the first treatment of a fit adult with mantle cell lymphoma?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* BTK inhibitor plus chemoimmunotherapy without transplant / same plus transplant / BTK inhibitor and antibody without chemotherapy / watch slow disease
- *It depends on:* TP53 status, growth rate and cell type, age and fitness, residual disease after induction, heart rhythm problem, symptoms
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: B-cell lymphomas
- *Documents:* [B-Cell Lymphomas, Version 4.2026, NCCN Clinical Practice Guidelines In Oncology](https://doi.org/10.6004/jnccn.2026.0042) (2026)
- <sub>`hemato-139`, checked by an AI acting as a specialist</sub>

**Which first treatment for peripheral T-cell lymphoma, and transplant in first remission?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* brentuximab-based chemotherapy / standard chemotherapy with or without etoposide / either, then own-cell transplant in first remission / trial
- *It depends on:* lymphoma subtype, CD30 on the cells, ALK status, age and fitness, stage and risk score, nerve damage
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: T-cell lymphomas
- <sub>`hemato-140`, checked by an AI acting as a specialist</sub>

**Which follow-on treatment after primary brain lymphoma responds to methotrexate?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* thiotepa-based own-cell transplant / chemotherapy without transplant / reduced-dose whole-brain radiation / tablet maintenance or observation
- *It depends on:* response on MRI, age and daily function, memory and thinking, kidney and heart function, spinal fluid or eye disease, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASTCT: transplantation and cell therapy in large B-cell lymphoma; NCCN: central nervous system cancers
- *Documents:* [ASTCT Clinical Practice Recommendations for Transplantation and Cellular Therapies in Diffuse…](https://doi.org/10.1016/j.jtct.2023.06.012) (2023)
- <sub>`hemato-141`, checked by an AI acting as a specialist</sub>

**Treat marginal zone lymphoma of the stomach with antibiotics alone, or add radiation?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* antibiotics, then repeat endoscopy / radiation / rituximab-based treatment for wider disease / treat as large B-cell lymphoma if transformed
- *It depends on:* Helicobacter pylori result, chromosome 11;18 change, stage and depth, bleeding, large cell change on biopsy, response on repeat endoscopy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: B-cell lymphomas
- <sub>`hemato-271`, draft</sub>

</details>

<details>
<summary><b>Light chain amyloidosis</b> (2)</summary>

**Sample belly fat and marrow first, or go straight to a heart or kidney biopsy?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* fat plus marrow sampling, organ biopsy if negative / heart or kidney biopsy first / test stored tissue from an earlier biopsy
- *It depends on:* free light chain ratio and immunofixation, heart markers and echocardiogram, urine protein, bleeding risk, family history of amyloidosis, typing available
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASH: diagnosis of light chain amyloidosis guideline
- *Documents:* [American Society of Hematology 2026 guidelines on diagnosis of light chain amyloidosis](https://doi.org/10.1182/bloodadvances.2025017073) (2026)
- <sub>`hemato-142`, checked by an AI acting as a specialist</sub>

**Give the full four-drug regimen or a gentler start when the heart is badly affected?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* full daratumumab-based four-drug regimen / same drugs at lower or stepwise doses / daratumumab alone first / comfort-focused care
- *It depends on:* heart stage by troponin and natriuretic peptide, blood pressure, ejection fraction, nerve damage, clone genetics, fitness for transplant
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* FDA: daratumumab and hyaluronidase label; NCCN: systemic light chain amyloidosis
- *Documents:* [Oncology (Cancer)/Hematologic Malignancies Approval Notifications](https://www.fda.gov/drugs/resources-information-approved-drugs/oncology-cancerhematologic-malignancies-approval-notifications) (2026)
- <sub>`hemato-143`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Lymphoma</b> (13)</summary>

**Is a needle biopsy enough for a suspicious lymph node, or remove the whole node?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* core needle biopsy / whole node removal / observe and rescan
- *It depends on:* node site and size, PET activity, urgency, prior biopsy result, bleeding risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: B-cell lymphomas
- *Also faced in:* [Pathology and laboratory](pathology-and-laboratory.md)
- <sub>`hemato-023`, checked by an AI acting as a specialist</sub>

**Choose a polatuzumab-based regimen, standard or more intensive chemotherapy for new large B-cell lymphoma?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* polatuzumab-based regimen / standard rituximab-based chemotherapy / infusional intensified regimen / fewer cycles for low-risk early disease
- *It depends on:* prognostic index, cell of origin, stage and bulk, MYC and BCL2 rearrangement, nerve damage, heart function
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* Canadian Hematology Consensus Group: first-line large B-cell lymphoma; NCCN: B-cell lymphomas
- *Documents:* [Canadian Hematology Consensus Group (CHCG) Recommendations for First-Line Management of…](https://doi.org/10.3390/curroncol33110644) (2026); [Oncology (Cancer)/Hematologic Malignancies Approval Notifications](https://www.fda.gov/drugs/resources-information-approved-drugs/oncology-cancerhematologic-malignancies-approval-notifications) (2026)
- <sub>`hemato-144`, checked by an AI acting as a specialist</sub>

**Give high-dose methotrexate to prevent brain relapse in high-risk large B-cell lymphoma?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* no preventive treatment / brain MRI and spinal fluid test, then decide / high-dose methotrexate after main treatment
- *It depends on:* brain relapse risk score, testis, kidney or adrenal involvement, nerve symptoms, kidney function, age, risk of delaying main treatment
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* Canadian Hematology Consensus Group: first-line large B-cell lymphoma; NCCN: B-cell lymphomas
- *Documents:* [Canadian Hematology Consensus Group (CHCG) Recommendations for First-Line Management of…](https://doi.org/10.3390/curroncol33110644) (2026)
- <sub>`hemato-145`, checked by an AI acting as a specialist</sub>

**Go on to own-cell transplant after an immunotherapy-based response in relapsed Hodgkin lymphoma?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* own-cell transplant after complete response / more salvage treatment first / continue immunotherapy without transplant / donor transplant referral
- *It depends on:* PET response, time to relapse, earlier brentuximab or nivolumab, age and fitness, lung function, patient preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASTCT: transplantation in classical Hodgkin lymphoma; NCCN: Hodgkin lymphoma
- *Documents:* [American Society of Transplantation and Cellular Therapy Clinical Practice Recommendations for…](https://doi.org/10.1016/j.jtct.2025.12.944) (2026)
- <sub>`hemato-146`, checked by an AI acting as a specialist</sub>

**Leave out radiation in early-stage Hodgkin lymphoma with a clear interim PET scan?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* chemotherapy alone / shorter chemotherapy plus radiation / more chemotherapy without radiation
- *It depends on:* Deauville score, tumor bulk, number of sites, age and sex, closeness to breast, heart or lung, smoking
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* NCCN: Hodgkin lymphoma
- *Documents:* [Hodgkin Lymphoma, Version 1.2026, NCCN Clinical Practice Guidelines In Oncology](https://doi.org/10.6004/jnccn.2026.0006) (2026)
- <sub>`hemato-147`, checked by an AI acting as a specialist</sub>

**Start treatment or observe a patient with symptom-free advanced follicular lymphoma?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* observe / rituximab alone / chemoimmunotherapy
- *It depends on:* tumor bulk, symptoms, blood counts, organ compression, rate of growth, patient preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: B-cell lymphomas
- <sub>`hemato-058`, checked by an AI acting as a specialist</sub>

**Which first regimen for advanced Hodgkin lymphoma?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* nivolumab-based chemotherapy / brentuximab-based chemotherapy / escalated regimen guided by PET / bleomycin-based chemotherapy, reduced by PET
- *It depends on:* age, lung function, nerve damage, autoimmune disease, risk score, fertility wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: Hodgkin lymphoma; FDA: nivolumab label
- *Documents:* [Hodgkin Lymphoma, Version 1.2026, NCCN Clinical Practice Guidelines In Oncology](https://doi.org/10.6004/jnccn.2026.0006) (2026); [Oncology (Cancer)/Hematologic Malignancies Approval Notifications](https://www.fda.gov/drugs/resources-information-approved-drugs/oncology-cancerhematologic-malignancies-approval-notifications) (2026)
- <sub>`hemato-148`, checked by an AI acting as a specialist</sub>

**Which treatment at first relapse of large B-cell lymphoma?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* engineered T-cell (CAR-T) therapy / salvage chemotherapy then own-cell transplant / bispecific antibody combination / palliative treatment
- *It depends on:* time from first treatment to relapse, fitness, prior response, heart and kidney function, access to a cell therapy center
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: B-cell lymphomas
- *Documents:* [ASTCT Clinical Practice Recommendations for Transplantation and Cellular Therapies in Diffuse…](https://doi.org/10.1016/j.jtct.2023.06.012) (2023)
- <sub>`hemato-057`, checked by an AI acting as a specialist</sub>

**Which treatment for follicular lymphoma at first relapse?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* watch if no symptoms / lenalidomide-rituximab plus epcoritamab or tafasitamab / different chemoimmunotherapy / own-cell transplant if early relapse
- *It depends on:* repeat biopsy for transformation, symptoms and bulk, relapse within two years, earlier drugs, infection risk, travel for injections
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Canadian Hematology Consensus Group: relapsed follicular lymphoma; NCCN: B-cell lymphomas
- *Documents:* [Canadian Hematology Consensus Group Recommendations for the Management of Relapsed and/or…](https://doi.org/10.3390/curroncol33080451) (2026); [Oncology (Cancer)/Hematologic Malignancies Approval Notifications](https://www.fda.gov/drugs/resources-information-approved-drugs/oncology-cancerhematologic-malignancies-approval-notifications) (2026)
- <sub>`hemato-149`, checked by an AI acting as a specialist</sub>

**Which treatment when large B-cell lymphoma returns after CAR-T cell therapy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* bispecific antibody / antibody-drug combination / radiation to limited disease, with or without drugs / comfort-focused care or trial
- *It depends on:* time since cell therapy, CD19 and CD20 on new biopsy, blood counts and infections, number of sites, earlier drugs, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: B-cell lymphomas; FDA: epcoritamab label
- *Documents:* [Oncology (Cancer)/Hematologic Malignancies Approval Notifications](https://www.fda.gov/drugs/resources-information-approved-drugs/oncology-cancerhematologic-malignancies-approval-notifications) (2026)
- <sub>`hemato-150`, checked by an AI acting as a specialist</sub>

**Reduce the dose or leave out doxorubicin for a frail or over-80 patient with large B-cell lymphoma?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* reduced-dose regimen after steroid lead-in / regimen without doxorubicin / full dose with support / comfort-focused care
- *It depends on:* geriatric assessment, ejection fraction, daily function before illness, albumin, response to steroid lead-in, patient goals
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* Canadian Hematology Consensus Group: first-line large B-cell lymphoma; NCCN: B-cell lymphomas
- *Documents:* [Canadian Hematology Consensus Group (CHCG) Recommendations for First-Line Management of…](https://doi.org/10.3390/curroncol33110644) (2026)
- <sub>`hemato-151`, checked by an AI acting as a specialist</sub>

**Biopsy, rescan or radiate a spot still active on PET at the end of large B-cell lymphoma treatment?**

- *When:* Monitor · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* biopsy the spot / repeat scan in weeks / radiate a single remaining spot / start second-line treatment if biopsy is positive
- *It depends on:* Deauville score, change from earlier scan, single or many spots, biopsy safety, infection or healing, time since last cycle
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Canadian Hematology Consensus Group: first-line large B-cell lymphoma; NCCN: B-cell lymphomas
- *Documents:* [Canadian Hematology Consensus Group (CHCG) Recommendations for First-Line Management of…](https://doi.org/10.3390/curroncol33110644) (2026)
- <sub>`hemato-152`, checked by an AI acting as a specialist</sub>

**Cut back or step up advanced Hodgkin lymphoma treatment after the interim PET scan?**

- *When:* Monitor · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* reduce treatment / continue unchanged / escalate / biopsy residual uptake
- *It depends on:* Deauville score, stage, regimen, age, lung function, infection or inflammation
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* NCCN: Hodgkin lymphoma
- *Documents:* [Hodgkin Lymphoma, Version 1.2026, NCCN Clinical Practice Guidelines In Oncology](https://doi.org/10.6004/jnccn.2026.0006) (2026)
- <sub>`hemato-024`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Massive bleeding</b> (3)</summary>

**Give RhD-positive red cells to a bleeding woman of childbearing age whose blood type is unknown?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* give RhD-negative units / give RhD-positive units / wait for type-specific blood
- *It depends on:* age and sex, RhD-negative stock, bleeding rate, time to blood type result, known antibodies
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`hemato-059`, checked by an AI acting as a specialist</sub>

**Give tranexamic acid for major bleeding that is not from injury or childbirth?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* give tranexamic acid / hold it and control the source / use local or topical tranexamic acid
- *It depends on:* bleeding site, hours since onset, past clot or stent, seizures, kidney function, blood in the urinary tract
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`hemato-153`, checked by an AI acting as a specialist</sub>

**Replace fibrinogen in major bleeding, and with cryoprecipitate or concentrate?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* cryoprecipitate / fibrinogen concentrate / continue plasma-based transfusion and recheck
- *It depends on:* fibrinogen level or clot-strength test, bleeding rate, cause such as childbirth or heart surgery, products already given, thaw time and stock, clot risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ISTH: factor concentrates for perioperative bleeding
- *Documents:* [Use of factor concentrates for the management of perioperative bleeding: guidance from the…](https://doi.org/10.1016/j.jtha.2026.07.030) (2026); [Circular of Information for the Use of Human Blood and Blood Components](https://www.aabb.org/docs/default-source/default-document-library/resources/circular-of-information-watermark.pdf?sfvrsn=7f5d28ab_5)
- *Also faced in:* [Pathology and laboratory](pathology-and-laboratory.md)
- <sub>`hemato-154`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Mastocytosis and histiocytic disease</b> (2)</summary>

**Treat the mast cells or the linked blood cancer first in advanced systemic mastocytosis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* avapritinib / midostaurin / treat the linked blood cancer first / donor transplant after response
- *It depends on:* KIT D816V result, platelet count, organ damage, linked blood cancer type and risk, past brain bleed, fitness for transplant
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: systemic mastocytosis; FDA: avapritinib label
- *Documents:* [NCCN Guidelines® Insights: Systemic Mastocytosis, Version 3.2024](https://doi.org/10.6004/jnccn.2024.0030) (2024)
- <sub>`hemato-155`, checked by an AI acting as a specialist</sub>

**Use a BRAF or MEK blocker for Erdheim-Chester or adult Langerhans cell disease?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* BRAF blocker / MEK blocker / cladribine or cytarabine / local treatment, stopping smoking or watching limited disease
- *It depends on:* BRAF V600E and related mutations, organs involved, brain or heart disease, symptoms, ejection fraction, smoking with lung disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: histiocytic neoplasms; Histiocyte Society: Langerhans cell histiocytosis in adults
- *Documents:* [Erdheim-Chester disease: consensus recommendations for evaluation, diagnosis, and treatment in…](https://doi.org/10.1182/blood.2019003507) (2020); [International expert consensus recommendations for the diagnosis and treatment of Langerhans…](https://doi.org/10.1182/blood.2021014343) (2022)
- <sub>`hemato-156`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Megaloblastic anemia</b> (1)</summary>

**Treat a borderline vitamin B12 level, or test methylmalonic acid first?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* treat now / add methylmalonic acid then decide / test and treat the same day / repeat level later
- *It depends on:* numbness or memory change, blood count and red cell size, kidney function, metformin or acid blocker use, nitrous oxide use, folate level
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`hemato-157`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Myelodysplastic syndromes</b> (6)</summary>

**Start a hypomethylating drug now or watch when myelodysplastic syndrome causes few symptoms?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* watch with regular counts / start a hypomethylating drug / refer for transplant before choosing / trial
- *It depends on:* risk score with gene results, blast percentage, neutrophil and platelet counts, speed of change, transplant plans, age and patient goals
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* NCCN: myelodysplastic syndromes
- *Documents:* [Myelodysplastic Syndromes: 2026 Update on Diagnosis, Risk-Stratification and Management](https://doi.org/10.1002/ajh.70405) (2026); [NCCN Guidelines® Insights: Myelodysplastic Syndromes, Version 2.2025](https://doi.org/10.6004/jnccn.2025.0013) (2025)
- <sub>`hemato-260`, draft</sub>

**Go to donor transplant now or wait in myelodysplastic syndrome?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* transplant now / hypomethylating drug first then transplant / delay until progression / no transplant
- *It depends on:* risk score with gene results, TP53 status, blast percentage, age and other illnesses, donor availability, patient goals
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ASTCT: transplant for myelodysplastic syndrome; NCCN: myelodysplastic syndromes
- *Documents:* [Hematopoietic Cell Transplantation in the Management of Myelodysplastic Syndrome: An…](https://doi.org/10.1016/j.jtct.2022.11.014) (2023); [Myelodysplastic Syndromes: 2026 Update on Diagnosis, Risk-Stratification and Management](https://doi.org/10.1002/ajh.70405) (2026)
- <sub>`hemato-158`, checked by an AI acting as a specialist</sub>

**Start lenalidomide for transfusion-dependent anemia with chromosome 5q loss?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* lenalidomide / erythropoietin-type drug or luspatercept / refer for transplant
- *It depends on:* other chromosome changes, TP53 mutation, neutrophil and platelet counts, kidney function, clot history, pregnancy potential
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: myelodysplastic syndromes; FDA: lenalidomide label
- *Documents:* [NCCN Guidelines® Insights: Myelodysplastic Syndromes, Version 2.2025](https://doi.org/10.6004/jnccn.2025.0013) (2025); [Myelodysplastic Syndromes: 2026 Update on Diagnosis, Risk-Stratification and Management](https://doi.org/10.1002/ajh.70405) (2026)
- <sub>`hemato-159`, checked by an AI acting as a specialist</sub>

**Start luspatercept or an erythropoietin-type drug for anemia in lower-risk myelodysplastic syndrome?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* erythropoietin-type drug / luspatercept / watch until symptoms
- *It depends on:* erythropoietin level, ring sideroblasts or SF3B1 mutation, transfusion burden, blood pressure and clot history, visits, symptoms
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: myelodysplastic syndromes; FDA: luspatercept label
- *Documents:* [FDA Approves Luspatercept-aamt as First-Line Treatment for Adult Patients With Lower-Risk MDS…](https://ascopost.com/news/august-2023/fda-approves-luspatercept-aamt-as-first-line-treatment-for-adult-patients-with-lower-risk-mds-and-anemia-who-may-require-transfusions) (2023); [Myelodysplastic Syndromes: 2026 Update on Diagnosis, Risk-Stratification and Management](https://doi.org/10.1002/ajh.70405) (2026); [NCCN Guidelines® Insights: Myelodysplastic Syndromes, Version 2.2025](https://doi.org/10.6004/jnccn.2025.0013) (2025)
- <sub>`hemato-160`, checked by an AI acting as a specialist</sub>

**Change to another treatment, transplant or comfort care when a hypomethylating drug stops working?**

- *When:* Monitor · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* trial / venetoclax or mutation-targeted drug / transplant / stop and give supportive care
- *It depends on:* months on drug, blast percentage, new treatable mutation, fitness and frailty, infections, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: myelodysplastic syndromes
- *Documents:* [Myelodysplastic Syndromes: 2026 Update on Diagnosis, Risk-Stratification and Management](https://doi.org/10.1002/ajh.70405) (2026)
- <sub>`hemato-161`, checked by an AI acting as a specialist</sub>

**Which drug next when lower-risk myelodysplastic syndrome still needs transfusions after first treatment?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* imetelstat / luspatercept / hypomethylating drug / repeat marrow and refer for transplant
- *It depends on:* earlier drugs, ring sideroblasts, neutrophil and platelet counts, new mutations or blasts, chromosome 5q loss, transplant fitness
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: myelodysplastic syndromes; FDA: imetelstat label
- *Documents:* [FDA approves imetelstat for low- to intermediate-1 risk myelodysplastic syndromes with…](https://www.fda.gov/drugs/resources-information-approved-drugs/fda-approves-imetelstat-low-intermediate-1-risk-myelodysplastic-syndromes-transfusion-dependent) (2024); [Myelodysplastic Syndromes: 2026 Update on Diagnosis, Risk-Stratification and Management](https://doi.org/10.1002/ajh.70405) (2026)
- <sub>`hemato-162`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Myeloma</b> (13)</summary>

**Start myeloma treatment today for kidney failure from light chains before the marrow result is back?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* dexamethasone plus bortezomib-based treatment now / fluids and steroids now, rest after marrow / urgent kidney biopsy first / add light chain removal
- *It depends on:* free light chain level, creatinine and urine output, calcium, urine protein type, anti-inflammatory or contrast exposure, infection
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IMWG: myeloma kidney impairment; NCCN: multiple myeloma
- *Documents:* [Management of multiple myeloma-related renal impairment: recommendations from the…](https://doi.org/10.1016/s1470-2045%2823%2900223-1) (2023)
- <sub>`hemato-163`, checked by an AI acting as a specialist</sub>

**Start steroids and urgent radiotherapy for back pain with possible spinal cord compression?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* steroids now and MRI within hours / steroids plus radiotherapy / steroids plus surgical decompression / steroids plus urgent systemic therapy
- *It depends on:* leg weakness, bladder or bowel change, whole-spine MRI, spinal stability, known myeloma
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: multiple myeloma
- <sub>`hemato-025`, checked by an AI acting as a specialist</sub>

**Does an abnormal blood protein need marrow and imaging, or only follow-up?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* annual or less frequent blood tests / marrow and whole-body imaging / urgent referral
- *It depends on:* protein level and type, free light chain ratio, hemoglobin, calcium, creatinine, bone pain
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* NCCN: multiple myeloma
- <sub>`hemato-026`, checked by an AI acting as a specialist</sub>

**Give aspirin, an anticoagulant or neither when starting lenalidomide-type myeloma treatment?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* aspirin / preventive-dose anticoagulant / full-dose anticoagulant for a recent clot / no drug while bleeding risk is high
- *It depends on:* past clot, steroid dose and other myeloma drugs, recent surgery or fracture, body weight and mobility, platelet count and bleeding, kidney function
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* NCCN: cancer-associated venous thromboembolic disease; NCCN: multiple myeloma
- *Documents:* [Comparative Analysis and Validation of the IMPEDED VTE, IMPEDE VTE, and SAVED Risk Models in…](https://doi.org/10.3390/diagnostics15050633) (2025)
- <sub>`hemato-258`, draft</sub>

**Add drug treatment to radiation for a single plasma cell tumor?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Radiation alone, then monitoring / Radiation plus drug treatment or a trial for high-risk features / Surgery for instability or soft tissue tumor plus radiation / Treat as myeloma if more disease is found
- *It depends on:* bone or soft tissue site, clonal cells in marrow, whole-body PET or MRI, tumor size, light chain ratio, spine or fracture risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* European expert panel: solitary plasmacytoma; NCCN: multiple myeloma
- *Documents:* [International Myeloma Working Group Recommendations for the Diagnosis and Management of…](https://doi.org/10.1200/jco-26-00410) (2026)
- <sub>`hemato-164`, checked by an AI acting as a specialist</sub>

**Do an early stem cell transplant or defer it to first relapse?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* early transplant / collect cells and defer / no transplant
- *It depends on:* age and fitness, genetic risk, residual disease, kidney function, response to first treatment, patient preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: multiple myeloma; ASTCT: transplantation and cellular therapy in multiple myeloma
- *Documents:* [Treatment of Multiple Myeloma: ASCO-Ontario Health (Cancer Care Ontario) Living Guideline](https://doi.org/10.1200/jco-25-02587) (2026); [First Line Treatment of Newly Diagnosed Transplant Eligible Multiple Myeloma Recommendations…](https://doi.org/10.1016/j.clml.2024.10.012) (2025)
- <sub>`hemato-027`, checked by an AI acting as a specialist</sub>

**Treat a small plasma cell or B-cell clone thought to be damaging the kidneys, nerves or skin?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* treat the clone / biopsy the affected organ first / treat other causes and watch
- *It depends on:* biopsy proof of the link, organ function trend, antibody type, clone cell type, other causes, frailty
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`hemato-165`, checked by an AI acting as a specialist</sub>

**Treat high-risk smoldering myeloma or keep monitoring?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* active monitoring / daratumumab / trial
- *It depends on:* marrow plasma cell percentage, blood protein level, free light chain ratio, genetic risk, imaging, patient preference
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* NCCN: multiple myeloma; FDA: daratumumab and hyaluronidase label
- *Documents:* [Treatment of Multiple Myeloma: ASCO-Ontario Health (Cancer Care Ontario) Living Guideline](https://doi.org/10.1200/jco-25-02587) (2026); [Oncology (Cancer)/Hematologic Malignancies Approval Notifications](https://www.fda.gov/drugs/resources-information-approved-drugs/oncology-cancerhematologic-malignancies-approval-notifications) (2026)
- <sub>`hemato-061`, checked by an AI acting as a specialist</sub>

**Use four, three or two drugs for new myeloma in an older adult not having transplant?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* four-drug treatment with anti-CD38 antibody / daratumumab, lenalidomide and dexamethasone / two drugs or reduced doses
- *It depends on:* frailty score, daily function, infections and falls, nerve damage, kidney function, travel and support
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ASCO: multiple myeloma treatment; FDA: daratumumab and hyaluronidase label
- *Documents:* [Treatment of Multiple Myeloma: ASCO-Ontario Health (Cancer Care Ontario) Living Guideline](https://doi.org/10.1200/jco-25-02587) (2026); [Oncology (Cancer)/Hematologic Malignancies Approval Notifications](https://www.fda.gov/drugs/resources-information-approved-drugs/oncology-cancerhematologic-malignancies-approval-notifications) (2026)
- <sub>`hemato-166`, checked by an AI acting as a specialist</sub>

**Which treatment at first relapse of myeloma?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* ciltacabtagene cell therapy / teclistamab plus daratumumab / three-drug pomalidomide- or carfilzomib-based treatment / talquetamab plus daratumumab
- *It depends on:* lenalidomide resistance, anti-CD38 antibody resistance, speed of relapse, frailty and infections, earlier BCMA treatment, distance to center
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: multiple myeloma treatment; FDA: teclistamab label
- *Documents:* [Treatment of Multiple Myeloma: ASCO-Ontario Health (Cancer Care Ontario) Living Guideline](https://doi.org/10.1200/jco-25-02587) (2026); [Treatment of Multiple Myeloma: ASCO Living Guideline, Version 2026.1.3](https://doi.org/10.1200/jco-26-02399) (2027); [Treatment of Multiple Myeloma: ASCO Living Guideline, Version 2026.1.1](https://doi.org/10.1200/jco-26-01139) (2026); [Oncology (Cancer)/Hematologic Malignancies Approval Notifications](https://www.fda.gov/drugs/resources-information-approved-drugs/oncology-cancerhematologic-malignancies-approval-notifications) (2026)
- <sub>`hemato-167`, checked by an AI acting as a specialist</sub>

**Start a bone-strengthening drug in new myeloma, and which one?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* zoledronic acid or pamidronate / denosumab / dental treatment first, then start / no bone drug for now
- *It depends on:* bone damage or low bone density on imaging, eGFR, calcium and vitamin D, dental disease or planned extraction, past bone drugs, disease response
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO: bone-modifying agents in multiple myeloma; NCCN: multiple myeloma
- <sub>`hemato-275`, draft</sub>

**Space out or pause a bispecific antibody after repeated infections in myeloma?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* pause until recovered, then longer interval / continue and add immunoglobulin / stop and watch in deep remission
- *It depends on:* infection type and severity, depth of response, IgG level, neutrophil count, months on treatment, vaccines and preventive drugs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: teclistamab label; NCCN: multiple myeloma
- <sub>`hemato-168`, checked by an AI acting as a specialist</sub>

**Stop maintenance treatment after years of deep myeloma remission?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* continue lenalidomide / lower the dose / stop and monitor closely
- *It depends on:* residual disease on repeat tests, genetic risk, years on treatment, infections or low counts, second cancer, patient preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: multiple myeloma treatment
- *Documents:* [Treatment of Multiple Myeloma: ASCO-Ontario Health (Cancer Care Ontario) Living Guideline](https://doi.org/10.1200/jco-25-02587) (2026)
- <sub>`hemato-169`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Myeloproliferative neoplasms</b> (10)</summary>

**Test for a JAK2 mutation or look for another cause of a high hematocrit first?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* JAK2 test and erythropoietin level together / stop or treat the cause and recheck / urgent phlebotomy while testing
- *It depends on:* erythropoietin level, oxygen level and sleep apnea, smoking, testosterone or gliflozin use, platelet and white cell count, spleen size or clot
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: myeloproliferative neoplasms
- <sub>`hemato-170`, checked by an AI acting as a specialist</sub>

**Refer a patient with myelofibrosis for transplant advice now, or only if a kinase inhibitor fails?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* refer now and start a kinase inhibitor for symptoms / refer now without a kinase inhibitor / kinase inhibitor and refer later / observe
- *It depends on:* risk score, high-risk gene or chromosome changes, age and fitness, blast percentage, transfusion need, spleen size and symptoms
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ASH: myelofibrosis guideline; NCCN: myeloproliferative neoplasms
- *Documents:* [American Society of Hematology 2026 guidelines for the management of myelofibrosis in adults](https://doi.org/10.1182/bloodadvances.2026021650) (2026)
- <sub>`hemato-062`, checked by an AI acting as a specialist</sub>

**Add a cell-lowering drug to phlebotomy and aspirin in polycythemia vera?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* phlebotomy and aspirin only / add hydroxyurea / add interferon
- *It depends on:* age, prior clot, hematocrit control, platelet and white cell counts, spleen symptoms, pregnancy plans
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* NCCN: myeloproliferative neoplasms
- <sub>`hemato-063`, checked by an AI acting as a specialist</sub>

**Start a platelet-lowering drug in essential thrombocythemia, and which one?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* aspirin or watch only / hydroxyurea / interferon / anagrelide
- *It depends on:* age over 60, past clot, JAK2 or other driver mutation, platelet count, heart disease risks, pregnancy plans
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* NCCN: myeloproliferative neoplasms; FDA: ropeginterferon label
- *Documents:* [FDA Approves New Treatment for Essential Thrombocythemia](https://www.aabb.org/news-resources/news/article/2026/09/02/fda-approves-new-treatment-for-essential-thrombocythemia) (2026)
- <sub>`hemato-171`, checked by an AI acting as a specialist</sub>

**Stop aspirin when a very high platelet count comes with bleeding?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* stop aspirin and lower platelets by drug / stop aspirin and add platelet removal by apheresis / keep aspirin and watch
- *It depends on:* bleeding site, platelet count, von Willebrand factor activity, past clot, urgent surgery, other blood thinners
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: myeloproliferative neoplasms
- <sub>`hemato-172`, checked by an AI acting as a specialist</sub>

**Treat for transplant or for comfort when a myeloproliferative disease turns into leukemia?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* intensive chemotherapy then transplant / hypomethylating drug plus venetoclax or targeted drug / trial / supportive care
- *It depends on:* age and fitness, donor, TP53 and targetable mutations, spleen size, earlier drugs, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: myeloproliferative neoplasms
- <sub>`hemato-173`, checked by an AI acting as a specialist</sub>

**Which kinase inhibitor to start in symptomatic myelofibrosis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* ruxolitinib / fedratinib / momelotinib / pacritinib
- *It depends on:* platelet count, hemoglobin and transfusions, spleen size, symptom score, kidney function, nerve disease or thiamine level
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASH: myelofibrosis guideline; NCCN: myeloproliferative neoplasms
- *Documents:* [American Society of Hematology 2026 guidelines for the management of myelofibrosis in adults](https://doi.org/10.1182/bloodadvances.2026021650) (2026)
- <sub>`hemato-174`, checked by an AI acting as a specialist</sub>

**Which treatment through pregnancy with thrombocythemia or polycythemia?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* aspirin with blood removal if needed, heparin after birth / aspirin plus heparin through pregnancy and after birth / add interferon to either plan, stopping hydroxyurea
- *It depends on:* past clot, past pregnancy loss or preeclampsia, platelet count, hematocrit, bleeding, drug taken at conception
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: myeloproliferative neoplasms
- <sub>`hemato-175`, checked by an AI acting as a specialist</sub>

**Switch drug or treat the anemia when hemoglobin falls on ruxolitinib for myelofibrosis?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* keep the drug and treat anemia / switch to momelotinib or pacritinib / lower the dose / repeat marrow for progression
- *It depends on:* weeks since starting, spleen and symptom control, transfusion need, platelet count, erythropoietin level, new blasts or mutations
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASH: myelofibrosis guideline
- *Documents:* [American Society of Hematology 2026 guidelines for the management of myelofibrosis in adults](https://doi.org/10.1182/bloodadvances.2026021650) (2026)
- <sub>`hemato-176`, checked by an AI acting as a specialist</sub>

**Which change when polycythemia vera is not controlled or hydroxyurea is not tolerated?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* ruxolitinib / ropeginterferon / add rusfertide / adjust hydroxyurea and phlebotomy
- *It depends on:* hematocrit and phlebotomies per year, skin ulcers or low counts, itch and spleen symptoms, iron deficiency symptoms, clot, pregnancy plans
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: myeloproliferative neoplasms; FDA: rusfertide label
- *Documents:* [FDA Approves First-of-its-Kind Drug for Polycythemia Vera](https://www.aabb.org/news-resources/news/article/2026/08/31/fda-approves-first-of-its-kind-drug-for-polycythemia-vera) (2026)
- <sub>`hemato-177`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Neutropenia</b> (3)</summary>

**Admit a well-looking infant with fever and long-standing autoimmune neutropenia?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* admit for intravenous antibiotics / one antibiotic dose, observe and next-day review
- *It depends on:* age in months, neutrophil count, appearance, source of fever, past serious infection, antibodies or marrow already confirmed
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`hemato-178`, checked by an AI acting as a specialist</sub>

**Accept a lifelong mildly low neutrophil count as Duffy-null, or investigate further?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Duffy typing and no further tests if null / repeat counts over several weeks / marrow and gene tests
- *It depends on:* Duffy blood type, earlier counts, serious infections or mouth ulcers, other cell lines, new medicines, family history
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Establishing Absolute Neutrophil Count and White Blood Cell Count Reference Intervals for the…](https://doi.org/10.1182/bloodadvances.2026020900) (2026)
- <sub>`hemato-180`, checked by an AI acting as a specialist</sub>

**Refer a child with severe congenital neutropenia for transplant, or stay on growth factor?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* continue growth factor with yearly marrow / raise growth factor dose / refer for transplant
- *It depends on:* growth factor dose needed, serious infections, gene involved, new chromosome or receptor mutation in marrow, donor match, organ function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`hemato-181`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>New hematology referral</b> (2)</summary>

**Which new hematology referral gets this week's urgent slot?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Same-day call or admission / Visit this week / Routine visit / Ask for repeat tests first
- *It depends on:* blasts or abnormal cells seen, more than one low count, fever or bleeding, calcium or kidney change, large nodes, speed of change
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`hemato-296`, draft</sub>

**Answer a mild blood count question by electronic consult, or see the patient?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Electronic advice only / Advice with repeat tests and a return trigger / Clinic or video visit
- *It depends on:* count and trend, symptoms, smear result, drugs and alcohol, family history, tests already done
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`hemato-297`, draft</sub>

</details>

<details>
<summary><b>Paroxysmal nocturnal hemoglobinuria</b> (5)</summary>

**Take the home antibiotic supply first or come straight in for fever on a complement blocker?**

- *When:* Triage · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* take home antibiotics now and travel in / come straight in for antibiotics within the hour / call an ambulance
- *It depends on:* temperature, headache or rash, blood pressure, vaccine dates, daily preventive antibiotic, time to hospital
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: complement inhibitor labels
- <sub>`hemato-182`, checked by an AI acting as a specialist</sub>

**Send flow cytometry for paroxysmal nocturnal hemoglobinuria in this patient?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* send flow cytometry now / complete other hemolysis tests first / do not test
- *It depends on:* direct antiglobulin test, dark urine, clot at an unusual site, marrow failure, lactate dehydrogenase, unexplained low counts
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Expert Consensus on the Diagnosis and Monitoring of Paroxysmal Nocturnal Hemoglobinuria (PNH):…](https://doi.org/10.1111/ejh.70294) (2027); [IPIG Modified Delphi Panel Consensus Recommendations for the Diagnosis and Management of…](https://doi.org/10.1002/ajh.70561) (2026)
- <sub>`hemato-183`, checked by an AI acting as a specialist</sub>

**Start a complement blocker or keep watching when a hemoglobinuria clone is found?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* start a complement blocker / repeat tests and watch / treat the marrow failure first
- *It depends on:* clone size, lactate dehydrogenase, clot history, transfusion need, kidney function, marrow failure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: complement inhibitor labels
- *Documents:* [Expert Consensus on the Diagnosis and Monitoring of Paroxysmal Nocturnal Hemoglobinuria (PNH):…](https://doi.org/10.1111/ejh.70294) (2027); [IPIG Modified Delphi Panel Consensus Recommendations for the Diagnosis and Management of…](https://doi.org/10.1002/ajh.70561) (2026)
- <sub>`hemato-184`, checked by an AI acting as a specialist</sub>

**Which complement blocker, or a switch, for paroxysmal nocturnal hemoglobinuria?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* ravulizumab or another C5 blocker / iptacopan / pegcetacoplan / add danicopan to a C5 blocker
- *It depends on:* hemoglobin and reticulocytes on treatment, ability to take tablets without missing doses, infusion access, past serious infection, pregnancy plans, body weight
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: complement inhibitor labels
- <sub>`hemato-185`, checked by an AI acting as a specialist</sub>

**Give an extra complement blocker dose for new dark urine and falling hemoglobin on treatment?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* give an extra or early dose / treat the trigger, transfuse if needed and watch / change dose schedule or drug class
- *It depends on:* time since last dose, missed tablets, infection or surgery trigger, lactate dehydrogenase, hemoglobin, clot symptoms
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: complement inhibitor labels
- *Documents:* [IPIG Modified Delphi Panel Consensus Recommendations for the Diagnosis and Management of…](https://doi.org/10.1002/ajh.70561) (2026); [Expert Consensus on the Diagnosis and Monitoring of Paroxysmal Nocturnal Hemoglobinuria (PNH):…](https://doi.org/10.1111/ejh.70294) (2027)
- <sub>`hemato-186`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Plasma transfusion</b> (1)</summary>

**Give plasma to correct a mildly raised INR before a procedure in a patient who is not bleeding?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* proceed without plasma / give vitamin K and recheck / give plasma first
- *It depends on:* INR, procedure bleeding risk, liver disease, warfarin use, platelet count and fibrinogen, fluid overload risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AABB: plasma transfusion
- <sub>`hemato-064`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Platelet transfusion</b> (3)</summary>

**Is a poor platelet rise after transfusion immune, and are matched platelets needed?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* repeat with fresh group-matched platelets and a one-hour count / order tissue-matched or crossmatched platelets / treat other causes and transfuse only for bleeding
- *It depends on:* count one hour after transfusion, infection or large spleen, tissue-type antibody test, blood group match and age of units, past pregnancies or transfusions, bleeding
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AABB: platelet transfusion
- *Documents:* [Platelet Transfusion: 2025 AABB and ICTMG International Clinical Practice Guidelines](https://doi.org/10.1001/jama.2025.7529) (2025)
- *Also faced in:* [Pathology and laboratory](pathology-and-laboratory.md)
- <sub>`hemato-187`, checked by an AI acting as a specialist</sub>

**Give platelets to prevent bleeding at a very low count after chemotherapy or transplant?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* transfuse one dose now / no transfusion and watch for bleeding / transfuse at a higher threshold for added risks
- *It depends on:* platelet count, bleeding signs, fever or infection, own-cell or donor transplant, inpatient or outpatient, planned procedures
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AABB: platelet transfusion
- *Documents:* [Platelet Transfusion: 2025 AABB and ICTMG International Clinical Practice Guidelines](https://doi.org/10.1001/jama.2025.7529) (2025)
- <sub>`hemato-189`, checked by an AI acting as a specialist</sub>

**Give platelets before a central line or lumbar puncture when the count is low?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* proceed without platelets / transfuse first / delay procedure
- *It depends on:* platelet count, procedure type, cause of low count, anticoagulant or antiplatelet use, active bleeding
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AABB: platelet transfusion
- *Documents:* [Platelet Transfusion: 2025 AABB and ICTMG International Clinical Practice Guidelines](https://doi.org/10.1001/jama.2025.7529) (2025)
- *Also faced in:* [Critical care](critical-care.md)
- <sub>`hemato-028`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Rare clotting and platelet disorders</b> (4)</summary>

**Look for an inherited cause before treating long-standing low platelets as immune again?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* gene panel for inherited low platelets / repeat immune treatment / observe without treatment
- *It depends on:* lifelong low count, relatives affected, platelet size on smear, response to immune globulin or steroids, hearing or kidney problems, blood cancer in family
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`hemato-190`, checked by an AI acting as a specialist</sub>

**Give plasma or concentrate before surgery in factor XI deficiency, or tranexamic acid alone?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* tranexamic acid alone / plasma before surgery / factor XI concentrate where licensed / low-dose recombinant factor VIIa for an inhibitor
- *It depends on:* personal bleeding history, factor XI level, surgery site, inhibitor or past plasma exposure, heart failure, clot risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`hemato-191`, checked by an AI acting as a specialist</sub>

**How to cover surgery in Glanzmann thrombasthenia or Bernard-Soulier syndrome?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* tranexamic acid plus local measures / matched platelets / recombinant factor VIIa / matched platelets plus tranexamic acid
- *It depends on:* size of surgery, platelet antibodies, earlier transfusion response, platelet count, future pregnancy or transplant plans, past clot
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: coagulation factor VIIa label
- *Documents:* [Preoperative diagnosis and management of inherited bleeding disorders in female adolescents…](https://doi.org/10.1503/cjs.005922) (2023)
- <sub>`hemato-192`, checked by an AI acting as a specialist</sub>

**Give this vaccine into muscle or under the skin in a bleeding disorder?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Muscle, fine needle and firm pressure / Under the skin if the label allows / Time it just after a factor dose
- *It depends on:* vaccine label, factor or platelet level, time of last factor dose, past muscle bleed, blood thinner use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: general best practices for immunization
- <sub>`hemato-314`, draft</sub>

</details>

<details>
<summary><b>Red cell transfusion</b> (13)</summary>

**How to proceed when a bleeding patient, or a child's parent, refuses blood?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* honor refusal and use alternatives / seek urgent court order for a child / transfuse under emergency rules
- *It depends on:* decision-making capacity, age, advance directive, urgency, which blood products are acceptable, alternatives available
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* Local policy
- <sub>`hemato-029`, checked by an AI acting as a specialist</sub>

**Transfuse red cells in a stable hospital patient with a low hemoglobin?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* do not transfuse / give one unit and reassess / give more than one unit
- *It depends on:* hemoglobin, symptoms, heart disease or acute heart attack, active bleeding, age, patient wishes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AABB: red cell transfusion
- *Documents:* [Red Blood Cell Transfusion: 2023 AABB International Guidelines](https://doi.org/10.1001/jama.2023.12914) (2023); [Red Cell Transfusion in Acute Myocardial Infarction: AABB International Clinical Practice…](https://doi.org/10.7326/annals-25-00706) (2025)
- *Also faced in:* [Critical care](critical-care.md)
- <sub>`hemato-030`, checked by an AI acting as a specialist</sub>

**Transfuse to a higher hemoglobin target during a heart attack?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* transfuse at the higher threshold / keep the lower restrictive threshold / transfuse slowly with a diuretic
- *It depends on:* hemoglobin, ongoing chest pain, type of heart attack, heart failure or fluid overload, bleeding, antibodies to red cells
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AABB: red cell transfusion in acute myocardial infarction
- *Documents:* [Red Cell Transfusion in Acute Myocardial Infarction: AABB International Clinical Practice…](https://doi.org/10.7326/annals-25-00706) (2025)
- <sub>`hemato-193`, checked by an AI acting as a specialist</sub>

**Which hemoglobin level should trigger regular clinic transfusion in chronic marrow failure?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* transfuse at the usual restrictive level / use a higher personal level for symptoms or heart disease / time-limited trial of a higher level / transfuse only for symptoms
- *It depends on:* symptoms and daily function, heart disease, hemoglobin trend, red cell antibodies, iron load, travel and patient preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AABB: red cell transfusion
- *Documents:* [Red Blood Cell Transfusion: 2023 AABB International Guidelines](https://doi.org/10.1001/jama.2023.12914) (2023)
- <sub>`hemato-278`, draft</sub>

**Is the earlier transfusion consent still good for today's blood?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Go ahead on the existing consent / Hold a new consent talk / Ask the legal decision maker / Use the emergency rule and document it
- *It depends on:* date and scope of the consent, same illness or new one, capacity now, known refusal or faith, emergency, state and hospital rules
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* Joint Commission: informed consent; AABB: transfusion service standards
- <sub>`hemato-286`, draft</sub>

**Give this red cell transfusion tonight, or wait for daytime staff?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Transfuse now / Wait until morning / Repeat the blood count first
- *It depends on:* hemoglobin and trend, bleeding, chest pain or breathlessness, night staffing, procedure or discharge tomorrow, sleep and confusion
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`hemato-288`, draft</sub>

**Slow, split or add a diuretic when transfusing someone at risk of fluid overload?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* single unit at slow rate / slow unit plus diuretic / split unit / postpone if stable
- *It depends on:* heart failure, kidney failure, age and body weight, fluid balance today, units planned, blood pressure and oxygen level
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Canadian Blood Services: clinical guide to transfusion
- *Documents:* [Clinical Guide to Transfusion, Chapter 10: Transfusion reactions](https://profedu.blood.ca/en/node/991032224) (2022)
- <sub>`hemato-194`, checked by an AI acting as a specialist</sub>

**Which special red cells to order: irradiated, washed or antigen-matched?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* standard unit / irradiated unit / washed unit / antigen-matched unit
- *It depends on:* stem cell transplant or cellular therapy, purine drug or Hodgkin lymphoma, severe past allergic reaction, sickle cell or thalassemia, red cell antibodies, urgency
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Canadian Blood Services: clinical guide to transfusion
- *Documents:* [Clinical Guide to Transfusion, Chapter 10: Transfusion reactions](https://profedu.blood.ca/en/node/991032224) (2022)
- <sub>`hemato-195`, checked by an AI acting as a specialist</sub>

**Order one red cell unit and recheck, or order more at once?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* One unit, then reassess / Two units together / Set a volume by weight for a small person
- *It depends on:* active bleeding, hemoglobin and target, symptoms, body size, heart or kidney failure, distance to the blood supply
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AABB: red cell transfusion; AABB: Choosing Wisely
- <sub>`hemato-287`, draft</sub>

**Where should a stable patient with long-term anemia get regular blood?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Outpatient infusion center / Hospital day stay / Home transfusion service / Local hospital nearer home
- *It depends on:* past reactions, antibodies, heart failure, distance, hours the center is open, help at home
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AABB: transfusion service standards
- <sub>`hemato-295`, draft</sub>

**When to recheck the blood count after this transfusion?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Soon after the unit ends / Next morning / At the next clinic visit / Only if symptoms return
- *It depends on:* bleeding, reason for transfusion, discharge plan, next dose decision, blood lost to testing, clinic visit date
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`hemato-294`, draft</sub>

**Continue transfusions when a patient with advanced blood cancer moves to hospice care?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* continue transfusions for symptoms / stop transfusions / time-limited trial
- *It depends on:* symptoms relieved by transfusion, transfusion frequency, patient goals, hospice policy, travel burden, prognosis
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* Local policy
- <sub>`hemato-065`, checked by an AI acting as a specialist</sub>

**Give Rh immune globulin after RhD-positive platelets or red cells go to an RhD-negative girl or woman?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* no immune globulin and repeat antibody screen / immune globulin after platelets / red cell exchange plus immune globulin after red cells
- *It depends on:* age and childbearing potential, product and volume given, existing anti-D antibody, time since transfusion, platelet count and bleeding, patient wishes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AABB: Rh immune globulin use
- *Documents:* [Circular of Information for the Use of Human Blood and Blood Components](https://www.aabb.org/docs/default-source/default-document-library/resources/circular-of-information-watermark.pdf?sfvrsn=7f5d28ab_5); [Association Bulletin #24-02: Use of Rh Immune Globulin and Considerations in the Setting of…](https://www.aabb.org/docs/default-source/default-document-library/resources/association-bulletins/ab24-02.pdf) (2024)
- *Also faced in:* [Pathology and laboratory](pathology-and-laboratory.md)
- <sub>`hemato-196`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Sickle cell disease</b> (29)</summary>

**Is this child with sickle cell disease due for brain artery ultrasound to screen for stroke risk?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* scan now / repeat early / routine yearly scan / MRI instead
- *It depends on:* age, genotype, last velocity result, prior stroke, current transfusion or hydroxyurea
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ASH: sickle cell disease cerebrovascular guideline; NIH: sickle cell disease expert panel
- *Documents:* [American Society of Hematology 2020 guidelines for sickle cell disease: prevention, diagnosis,…](https://doi.org/10.1182/bloodadvances.2019001142) (2020); [Evidence-Based Management of Sickle Cell Disease: Expert Panel Report, 2014](https://www.nhlbi.nih.gov/health-topics/evidence-based-management-sickle-cell-disease) (2014); [Health Supervision for Children and Adolescents With Sickle Cell Disease: Clinical Report](https://www.hscsnhealthplan.org/sites/default/files/SCD%20-%20Health%20Supervision%20for%20Children%20%26%20Adolescents%20with%20SCD.pdf) (2024)
- <sub>`hemato-031`, checked by an AI acting as a specialist</sub>

**Stop daily penicillin when a child with sickle cell disease turns five?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* stop penicillin / complete vaccines then stop / continue long term
- *It depends on:* spleen removed or not, past serious pneumococcal infection, pneumococcal vaccines completed, genotype, speed of access to care for fever, family preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: health supervision in sickle cell disease; NIH: sickle cell disease expert panel
- *Documents:* [Health Supervision for Children and Adolescents With Sickle Cell Disease: Clinical Report](https://www.hscsnhealthplan.org/sites/default/files/SCD%20-%20Health%20Supervision%20for%20Children%20%26%20Adolescents%20with%20SCD.pdf) (2024); [Evidence-Based Management of Sickle Cell Disease: Expert Panel Report, 2014](https://www.nhlbi.nih.gov/health-topics/evidence-based-management-sickle-cell-disease) (2014)
- <sub>`hemato-197`, checked by an AI acting as a specialist</sub>

**Transfuse before planned surgery in sickle cell disease, and by simple or exchange transfusion?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* simple transfusion / exchange transfusion / no transfusion
- *It depends on:* length and type of surgery, hemoglobin level, genotype, past chest syndrome or stroke, red cell antibodies, organ damage
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASH: sickle cell disease transfusion guideline
- *Documents:* [American Society of Hematology 2020 guidelines for sickle cell disease: transfusion support](https://doi.org/10.1182/bloodadvances.2019001143) (2020)
- <sub>`hemato-198`, checked by an AI acting as a specialist</sub>

**Can a child with sickle cell disease and fever go home after antibiotics, or must they be admitted?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* admit / treat and discharge with next-day review / observe in the emergency department
- *It depends on:* temperature, appearance, white cell count, oxygen level, vaccine and penicillin adherence, access to return care
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NIH: sickle cell disease expert panel
- *Documents:* [Evidence-Based Management of Sickle Cell Disease: Expert Panel Report, 2014](https://www.nhlbi.nih.gov/health-topics/evidence-based-management-sickle-cell-disease) (2014)
- <sub>`hemato-032`, checked by an AI acting as a specialist</sub>

**Start exchange transfusion for new stroke signs in sickle cell disease before brain imaging is done?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* exchange transfusion now / simple transfusion while arranging exchange / imaging first
- *It depends on:* neurologic deficit, age, hemoglobin and hemoglobin S percentage, time since onset, apheresis and line access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASH: sickle cell disease cerebrovascular guideline
- *Documents:* [American Society of Hematology 2020 guidelines for sickle cell disease: prevention, diagnosis,…](https://doi.org/10.1182/bloodadvances.2019001142) (2020)
- <sub>`hemato-066`, checked by an AI acting as a specialist</sub>

**Transfuse now or watch closely a child with sickle cell disease and a suddenly larger spleen?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* small-volume transfusion then recheck / cautious fluids until blood arrives then small transfusion / admit with frequent spleen and blood checks
- *It depends on:* spleen size against usual, hemoglobin fall from baseline, pulse and blood pressure, platelet count, reticulocyte count, red cell antibodies
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: health supervision in sickle cell disease; NIH: sickle cell disease expert panel
- *Documents:* [Health Supervision for Children and Adolescents With Sickle Cell Disease: Clinical Report](https://www.hscsnhealthplan.org/sites/default/files/SCD%20-%20Health%20Supervision%20for%20Children%20%26%20Adolescents%20with%20SCD.pdf) (2024); [Evidence-Based Management of Sickle Cell Disease: Expert Panel Report, 2014](https://www.nhlbi.nih.gov/health-topics/evidence-based-management-sickle-cell-disease) (2014)
- <sub>`hemato-199`, checked by an AI acting as a specialist</sub>

**Send an adult with a typical sickle cell pain crisis to an infusion center or the emergency department?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* infusion center or day hospital / emergency department / home plan with a call back within hours
- *It depends on:* fever, chest pain or low oxygen, weakness or confusion, pain like past crises, center open now and travel time, individual pain plan
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASH: sickle cell disease pain guideline
- *Documents:* [American Society of Hematology 2020 guidelines for sickle cell disease: management of acute…](https://doi.org/10.1182/bloodadvances.2020001851) (2020); [Treatment of Acute Pain in Adults With Sickle Cell Disease in an Infusion Center Versus the…](https://doi.org/10.7326/M20-7171) (2021)
- <sub>`hemato-267`, draft</sub>

**Move a patient in sickle cell pain ahead of others in the waiting room?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Room and treat at once / Start the care plan from triage / Send to the sickle cell day unit if open
- *It depends on:* pain score, fever, oxygen level, chest pain or nerve signs, time since arrival, personal care plan on file
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NHLBI: sickle cell disease expert panel; ASH: sickle cell pain
- *Documents:* [American Society of Hematology 2020 guidelines for sickle cell disease: management of acute…](https://doi.org/10.1182/bloodadvances.2020001851) (2020)
- <sub>`hemato-302`, draft</sub>

**Order a heart ultrasound to look for high lung pressure in an adult with sickle cell disease?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* echocardiogram now / no scan while symptom-free / walk test and natriuretic peptide first
- *It depends on:* breathlessness, walking distance, natriuretic peptide level, oxygen level, past lung clot, sleep apnea
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASH: sickle cell disease cardiopulmonary and kidney guideline
- *Documents:* [American Society of Hematology 2019 guidelines for sickle cell disease: cardiopulmonary and…](https://doi.org/10.1182/bloodadvances.2019000916) (2019)
- <sub>`hemato-200`, checked by an AI acting as a specialist</sub>

**Is new chest pain with a lung shadow acute chest syndrome, pneumonia or a clot?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* treat as acute chest syndrome / CT angiogram for clot / treat pneumonia and watch
- *It depends on:* oxygen level, chest imaging, fever, hemoglobin fall, recent pain crisis, leg symptoms
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NIH: sickle cell disease expert panel; ASH: sickle cell disease transfusion guideline
- *Documents:* [Evidence-Based Management of Sickle Cell Disease: Expert Panel Report, 2014](https://www.nhlbi.nih.gov/health-topics/evidence-based-management-sickle-cell-disease) (2014)
- <sub>`hemato-033`, checked by an AI acting as a specialist</sub>

**Send home or admit an adult with a sickle cell pain crisis, given the chance of chest syndrome?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* home with medicines and a next-day check / short observation stay / admit with breathing exercises and oxygen checks
- *It depends on:* pain after repeat opioid doses, back or chest pain and its severity, reticulocyte and white cell counts, oxygen level and fever, past chest syndrome, support and return access
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ASH: sickle cell disease pain guideline; NIH: sickle cell disease expert panel
- *Documents:* [Validation and Application of a Predictive Score of Acute Chest Syndrome.](https://doi.org/10.1056/EVIDoa2500074) (2026)
- <sub>`hemato-261`, draft</sub>

**Start monthly red cell exchange in an adult whose sickle cell disease has damaged lungs or kidneys?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* regular exchange plus usual care / improve drug treatment first and review / refer for transplant or gene therapy / no regular exchange
- *It depends on:* high lung artery pressure, eGFR and urine protein, emergency visits per year, red cell antibodies, vein access and iron load, response to hydroxyurea
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASH: sickle cell disease transfusion guideline
- *Documents:* [Long-Term Red-Cell Exchange in High-Risk Adults with Sickle Cell Disease.](https://doi.org/10.1056/NEJMoa2606549) (2026)
- <sub>`hemato-262`, draft</sub>

**Pursue gene therapy or donor transplant instead of continuing disease-modifying drugs?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* gene therapy / matched sibling transplant / half-matched donor transplant / continue drug therapy
- *It depends on:* age, crisis frequency, organ damage, matched sibling donor, fertility wishes, stroke history
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ASH: sickle cell disease stem cell transplantation guideline; FDA: sickle cell gene therapy labeling
- *Documents:* [American Society of Hematology 2021 guidelines for sickle cell disease: stem cell…](https://doi.org/10.1182/bloodadvances.2021004394c) (2021); [FDA Approves First Gene Therapy for Young Children with Sickle Cell Disease](https://www.fda.gov/news-events/press-announcements/fda-approves-first-gene-therapy-young-children-sickle-cell-disease) (2026)
- *Also faced in:* [Genetics and rare disease](genetics-and-rare-disease.md)
- <sub>`hemato-036`, checked by an AI acting as a specialist</sub>

**Remove the spleen after a splenic crisis in a child with sickle cell disease?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* remove the spleen / teach parents spleen checks and wait / regular transfusions until older
- *It depends on:* number and severity of episodes, age, vaccines completed, lasting low counts from the spleen, genotype, distance from hospital
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: health supervision in sickle cell disease; NIH: sickle cell disease expert panel
- *Documents:* [Health Supervision for Children and Adolescents With Sickle Cell Disease: Clinical Report](https://www.hscsnhealthplan.org/sites/default/files/SCD%20-%20Health%20Supervision%20for%20Children%20%26%20Adolescents%20with%20SCD.pdf) (2024); [Evidence-Based Management of Sickle Cell Disease: Expert Panel Report, 2014](https://www.nhlbi.nih.gov/health-topics/evidence-based-management-sickle-cell-disease) (2014)
- <sub>`hemato-201`, checked by an AI acting as a specialist</sub>

**Start hydroxyurea in a young child who has no symptoms?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* start now / wait for symptoms / discuss at next visit
- *It depends on:* age, genotype, fetal hemoglobin level, blood counts, family preference, ability to monitor
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NIH: sickle cell disease expert panel
- *Documents:* [Evidence-Based Management of Sickle Cell Disease: Expert Panel Report, 2014](https://www.nhlbi.nih.gov/health-topics/evidence-based-management-sickle-cell-disease) (2014); [Health Supervision for Children and Adolescents With Sickle Cell Disease: Clinical Report](https://www.hscsnhealthplan.org/sites/default/files/SCD%20-%20Health%20Supervision%20for%20Children%20%26%20Adolescents%20with%20SCD.pdf) (2024); [National Alliance of Sickle Cell Centers Consensus Recommendations on Sickle Cell Disease…](https://jamanetwork.com/journals/jamanetworkopen/fullarticle/2841331) (2025)
- <sub>`hemato-035`, checked by an AI acting as a specialist</sub>

**Start regular transfusions after an abnormal brain artery ultrasound in a child with sickle cell disease?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* regular transfusions for at least a year / regular transfusions, then hydroxyurea if arteries are normal / hydroxyurea alone where transfusion is not possible
- *It depends on:* velocity result and repeat, age, genotype, brain MRI and artery imaging, red cell antibodies, access to transfusion and iron monitoring
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ASH: sickle cell disease cerebrovascular guideline
- *Documents:* [American Society of Hematology 2020 guidelines for sickle cell disease: prevention, diagnosis,…](https://doi.org/10.1182/bloodadvances.2019001142) (2020)
- *Also faced in:* [Neurology and stroke](neurology-and-stroke.md)
- <sub>`hemato-202`, checked by an AI acting as a specialist</sub>

**Start regular transfusions during pregnancy with sickle cell disease?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* transfuse only for complications / start regular simple transfusion / start regular exchange
- *It depends on:* past severe crises or pregnancy loss, complications this pregnancy, hemoglobin, red cell antibodies or past transfusion reaction, iron load, stroke history
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASH: sickle cell disease transfusion guideline; SMFM: sickle cell disease in pregnancy
- *Documents:* [American Society of Hematology 2020 guidelines for sickle cell disease: transfusion support](https://doi.org/10.1182/bloodadvances.2019001143) (2020); [Consult Series #68: Sickle cell disease in pregnancy](https://www.smfm.org/news/smfm-consult-series-68--sickle-cell-disease-in-pregnancy) (2023)
- <sub>`hemato-203`, checked by an AI acting as a specialist</sub>

**Use exchange rather than simple transfusion for acute chest syndrome?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* simple transfusion / automated exchange / manual exchange / hold transfusion
- *It depends on:* oxygen need, speed of decline, starting hemoglobin, hemoglobin S percentage, vascular access, antibody history
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASH: sickle cell disease transfusion guideline
- *Documents:* [American Society of Hematology 2020 guidelines for sickle cell disease: transfusion support](https://doi.org/10.1182/bloodadvances.2019001143) (2020)
- *Also faced in:* [Pathology and laboratory](pathology-and-laboratory.md)
- <sub>`hemato-034`, checked by an AI acting as a specialist</sub>

**Give oxygen in a pain crisis when the reading is normal?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* No oxygen and keep checking / Start low-flow oxygen / Check a blood gas and chest X-ray first
- *It depends on:* oxygen level and trend, breathing rate, chest pain or cough, usual level, opioid dose, oximeter accuracy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NHLBI: sickle cell disease expert panel
- <sub>`hemato-304`, draft</sub>

**Raise, hold or keep the hydroxyurea dose at this blood count in sickle cell disease?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* raise the dose / keep the dose / hold until counts recover then restart lower
- *It depends on:* neutrophil and platelet count, reticulocyte count, red cell size and fetal hemoglobin, eGFR, recent crises, missed doses
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NIH: sickle cell disease expert panel; AAP: health supervision in sickle cell disease
- *Documents:* [Evidence-Based Management of Sickle Cell Disease: Expert Panel Report, 2014](https://www.nhlbi.nih.gov/health-topics/evidence-based-management-sickle-cell-disease) (2014); [Health Supervision for Children and Adolescents With Sickle Cell Disease: Clinical Report](https://www.hscsnhealthplan.org/sites/default/files/SCD%20-%20Health%20Supervision%20for%20Children%20%26%20Adolescents%20with%20SCD.pdf) (2024); [National Alliance of Sickle Cell Centers Consensus Recommendations on Sickle Cell Disease…](https://jamanetwork.com/journals/jamanetworkopen/fullarticle/2841331) (2025)
- <sub>`hemato-204`, checked by an AI acting as a specialist</sub>

**Which opioid and route should be used now for a pain crisis that is not settling?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* repeat same opioid / start patient-controlled infusion / add low-dose ketamine / regional block
- *It depends on:* individual pain plan, home opioid use, prior doses and response, sedation, kidney function, oxygen level
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASH: sickle cell disease pain guideline
- *Documents:* [American Society of Hematology 2020 guidelines for sickle cell disease: management of acute…](https://doi.org/10.1182/bloodadvances.2020001851) (2020)
- <sub>`hemato-037`, checked by an AI acting as a specialist</sub>

**Continue, taper or stop long-term daily opioids for chronic sickle cell pain?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* continue with shared goals and naloxone / slow taper while adding other pain treatment / switch to buprenorphine
- *It depends on:* daily function, benefit the patient reports, dose and sedating drugs, sleep apnea, signs of misuse, bone or nerve cause of pain
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASH: sickle cell disease pain guideline
- *Documents:* [American Society of Hematology 2020 guidelines for sickle cell disease: management of acute…](https://doi.org/10.1182/bloodadvances.2020001851) (2020)
- <sub>`hemato-205`, checked by an AI acting as a specialist</sub>

**Stop hydroxyurea when a patient with sickle cell disease plans pregnancy or finds she is pregnant?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* stop and monitor / stop and begin regular transfusions / continue or restart later after specialist discussion
- *It depends on:* weeks of pregnancy, severity before treatment, past chest syndrome or stroke, ability to transfuse, breastfeeding plans, patient wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SMFM: sickle cell disease in pregnancy
- *Documents:* [Consult Series #68: Sickle cell disease in pregnancy](https://www.smfm.org/news/smfm-consult-series-68--sickle-cell-disease-in-pregnancy) (2023)
- <sub>`hemato-206`, checked by an AI acting as a specialist</sub>

**Which step to take when sickle cell crises continue on hydroxyurea?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* improve adherence and raise the dose / add L-glutamine or crizanlizumab / start regular transfusions / refer for transplant or gene therapy
- *It depends on:* missed doses and fetal hemoglobin response, crises per year, age, organ damage, antibody history, donor and gene therapy eligibility
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NIH: sickle cell disease expert panel; FDA: L-glutamine and crizanlizumab labels
- *Documents:* [Evidence-Based Management of Sickle Cell Disease: Expert Panel Report, 2014](https://www.nhlbi.nih.gov/health-topics/evidence-based-management-sickle-cell-disease) (2014)
- <sub>`hemato-207`, checked by an AI acting as a specialist</sub>

**Withhold blood or transfuse again when hemoglobin falls after a transfusion in sickle cell disease?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* withhold blood and give immune globulin and steroids with erythropoietin / add eculizumab when hemolysis continues / transfuse matched blood with immune treatment for life-threatening anemia
- *It depends on:* days since transfusion, hemoglobin against pre-transfusion level, hemoglobin A percentage, reticulocyte count, heart strain or confusion, new antibodies
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASH: sickle cell disease transfusion guideline
- *Documents:* [American Society of Hematology 2020 guidelines for sickle cell disease: transfusion support](https://doi.org/10.1182/bloodadvances.2019001143) (2020); [How do we manage hyperhemolysis syndrome](https://doi.org/10.1111/trf.17995) (2024)
- <sub>`hemato-208`, checked by an AI acting as a specialist</sub>

**How soon to recheck pain and redose during a sickle cell crisis?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Within half an hour / Within an hour / Change to a patient-controlled pump
- *It depends on:* pain score and function, sleepiness and breathing, oxygen level, last drug and route, usual opioid use, kidney function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASH: sickle cell pain; NHLBI: sickle cell disease expert panel
- *Documents:* [American Society of Hematology 2020 guidelines for sickle cell disease: management of acute…](https://doi.org/10.1182/bloodadvances.2020001851) (2020)
- <sub>`hemato-303`, draft</sub>

**Change from the pain pump to tablets today and plan for home?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Change to tablets today / Lower the pump and overlap tablets / Keep the pump another day
- *It depends on:* pump use in the last day, pain and walking, oxygen off, fever, tablets at home, clinic visit booked
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASH: sickle cell pain
- <sub>`hemato-305`, draft</sub>

**How often to check blood counts on a steady hydroxyurea dose?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Every month / Every two to three months / Now because of fever or bruising
- *It depends on:* months at this dose, last neutrophil and platelet count, kidney function, child or adult, recent infection, missed doses
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NHLBI: sickle cell disease expert panel; ASH: sickle cell disease
- <sub>`hemato-306`, draft</sub>

**Move a young adult with sickle cell disease to the adult clinic now?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Move now with a booked first visit / Joint visits for a few months / Delay until stable
- *It depends on:* age, recent crises or transfusions, knows own drugs and care plan, adult clinic found, insurance change, school or job move
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: sickle cell health supervision; ASH: transition of care toolkit
- *Documents:* [Health Supervision for Children and Adolescents With Sickle Cell Disease: Clinical Report](https://www.hscsnhealthplan.org/sites/default/files/SCD%20-%20Health%20Supervision%20for%20Children%20%26%20Adolescents%20with%20SCD.pdf) (2024)
- <sub>`hemato-307`, draft</sub>

</details>

<details>
<summary><b>Stem cell transplant</b> (14)</summary>

**Prevent cytomegalovirus with letermovir after donor transplant, or test often and treat early?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* letermovir with regular blood tests / regular blood tests and early treatment / extend letermovir for lasting high risk
- *It depends on:* recipient and donor antibody status, donor match, graft-versus-host disease, days since transplant, drug interactions, past cytomegalovirus
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: letermovir label; NCCN: prevention and treatment of cancer-related infections
- <sub>`hemato-272`, draft</sub>

**Is new diarrhea or rash after donor transplant graft-versus-host disease?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* start steroids now and biopsy within a day / biopsy first if mild / treat infection or drug cause and hold steroids
- *It depends on:* days since transplant, stool volume, bilirubin, infection tests including cytomegalovirus and C. difficile, new medicines, immune suppressant level
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: hematopoietic cell transplantation
- *Documents:* [Clinical Management of Acute Graft-Versus-Host Disease: An Evidence-Based Review from the…](https://doi.org/10.1016/j.jtct.2026.04.053) (2026)
- <sub>`hemato-038`, checked by an AI acting as a specialist</sub>

**Full-intensity, reduced-intensity or no donor transplant for an older adult in remission?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* reduced-intensity transplant / full-intensity transplant / build fitness, then reassess / non-transplant treatment
- *It depends on:* comorbidity index, geriatric assessment, relapse risk, residual disease, heart, lung and liver function, caregiver support
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* NCCN: hematopoietic cell transplantation
- <sub>`hemato-209`, checked by an AI acting as a specialist</sub>

**Start full-dose, lower-dose or skin-only steroids for new acute graft-versus-host disease?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* steroid cream and close review for limited skin disease / lower-dose steroids with early review / full-dose steroids / trial for high-risk disease
- *It depends on:* skin area, stool volume, bilirubin, clinical risk group and blood biomarkers, active infection, leukemia relapse risk
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ASTCT: acute graft-versus-host disease
- *Documents:* [Clinical Management of Acute Graft-Versus-Host Disease: An Evidence-Based Review from the…](https://doi.org/10.1016/j.jtct.2026.04.053) (2026)
- <sub>`hemato-259`, draft</sub>

**Which donor for a patient without a matched sibling?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* matched unrelated donor / half-matched relative / mismatched unrelated donor / cord blood
- *It depends on:* tissue match, donor age, donor-specific antibodies, urgency, inherited blood cancer risk in relatives, patient weight and cell dose
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NMDP: allogeneic donor selection
- *Documents:* [Allogeneic Hematopoietic Cell Donor Selection: Contemporary Guidelines from the NMDP/CIBMTR](https://doi.org/10.1016/j.jtct.2025.07.004) (2025)
- <sub>`hemato-210`, checked by an AI acting as a specialist</sub>

**Which plan to prevent graft-versus-host disease?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* cyclophosphamide after transplant plus other drugs / calcineurin blocker plus methotrexate, with or without abatacept or antithymocyte globulin / regulatory T-cell graft product with tacrolimus alone
- *It depends on:* donor match, blood or marrow graft, conditioning intensity, relapse risk, heart disease, access to graft processing
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: hematopoietic cell transplantation; FDA: abatacept label
- *Documents:* [Oncology (Cancer)/Hematologic Malignancies Approval Notifications](https://www.fda.gov/drugs/resources-information-approved-drugs/oncology-cancerhematologic-malignancies-approval-notifications) (2026)
- <sub>`hemato-211`, checked by an AI acting as a specialist</sub>

**Start transplant chemotherapy on schedule when the patient has a new cold or fever?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Start on schedule / Delay a few days and repeat tests / Treat the infection and rebook
- *It depends on:* virus test result, lung signs and CT, relapse risk if delayed, donor cells frozen or due, transplant type, fever source
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASTCT: transplant infection guidelines
- <sub>`hemato-316`, draft</sub>

**Add a second drug when acute graft-versus-host disease does not improve on steroids?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* ruxolitinib / remestemcel-L in a child / continue steroids and recheck in days / trial
- *It depends on:* days on steroids, skin, gut and liver stage, platelet count, active infection, blood biomarkers, age under 18
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASTCT: acute graft-versus-host disease; FDA: ruxolitinib label
- *Documents:* [Clinical Management of Acute Graft-Versus-Host Disease: An Evidence-Based Review from the…](https://doi.org/10.1016/j.jtct.2026.04.053) (2026); [Oncology (Cancer)/Hematologic Malignancies Approval Notifications](https://www.fda.gov/drugs/resources-information-approved-drugs/oncology-cancerhematologic-malignancies-approval-notifications) (2026)
- <sub>`hemato-212`, checked by an AI acting as a specialist</sub>

**Give donor lymphocytes when donor cells fall or leukemia returns after transplant?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* taper immune suppression / donor lymphocytes with or without drug treatment / targeted or hypomethylating drug / second transplant
- *It depends on:* donor cell percentage and trend, residual disease, active graft-versus-host disease, immune suppressant level, time since transplant, target mutation
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: hematopoietic cell transplantation
- <sub>`hemato-213`, checked by an AI acting as a specialist</sub>

**Start a complement blocker for suspected small-vessel clotting disease after transplant?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* narsoplimab / eculizumab / change calcineurin drug and control blood pressure, recheck in days
- *It depends on:* lactate dehydrogenase and platelets, red cell fragments, urine protein, blood pressure, terminal complement level, calcineurin drug level
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: narsoplimab label
- *Documents:* [FDA approves first drug to treat serious complication of stem cell transplant](https://www.fda.gov/drugs/news-events-human-drugs/fda-approves-first-drug-treat-serious-complication-stem-cell-transplant) (2026)
- <sub>`hemato-214`, checked by an AI acting as a specialist</sub>

**Start defibrotide now for weight gain, painful liver and rising bilirubin after transplant?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* defibrotide now / fluid restriction and recheck within hours / treat another cause such as infection, drug injury or graft-versus-host disease
- *It depends on:* days since transplant, bilirubin trend, weight gain and fluid, liver ultrasound, kidney or lung failure, active bleeding
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: defibrotide label
- <sub>`hemato-215`, checked by an AI acting as a specialist</sub>

**Which next drug for chronic graft-versus-host disease when steroids are not enough?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* ruxolitinib / belumosudil / axatilimab / light treatment of blood cells (photopheresis)
- *It depends on:* organs involved, lung function trend, blood counts, infections, earlier drugs, drug interactions
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: hematopoietic cell transplantation; FDA: axatilimab label
- *Documents:* [Oncology (Cancer)/Hematologic Malignancies Approval Notifications](https://www.fda.gov/drugs/resources-information-approved-drugs/oncology-cancerhematologic-malignancies-approval-notifications) (2026)
- <sub>`hemato-216`, checked by an AI acting as a specialist</sub>

**Bring in tonight a transplant patient who phones unwell from home?**

- *When:* Monitor · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Ambulance or nearest emergency department, with the transplant team calling ahead / Come to the transplant hospital now / Transplant clinic first thing tomorrow / Advice and a call back in hours
- *It depends on:* temperature, days since transplant, drinking and vomiting, rash or diarrhea, missed immune drugs, distance and driver, breathlessness confusion or bleeding
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASTCT: transplant practice recommendations
- <sub>`hemato-317`, draft</sub>

**Restart childhood vaccines now, or wait, after a stem cell transplant?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* start nonlive vaccines now / wait and check immune recovery / give live vaccines once criteria are met / vaccinate household contacts meanwhile
- *It depends on:* months since transplant, own-cell or donor transplant, graft-versus-host disease, immune drugs and recent rituximab, immunoglobulin treatment, measles or flu spread nearby
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: vaccination of the immunocompromised host
- <sub>`hemato-273`, draft</sub>

</details>

<details>
<summary><b>Thalassemia</b> (8)</summary>

**Is it safe to try for pregnancy now with transfusion-dependent thalassemia?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* go ahead and stop chelators at conception / delay for intensive chelation / advise against pregnancy
- *It depends on:* heart T2\* and ejection fraction, liver iron, diabetes and thyroid function, partner carrier test, chelator in use, red cell antibodies
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: hemoglobinopathies in pregnancy
- <sub>`hemato-217`, checked by an AI acting as a specialist</sub>

**Is small red cell size due to thalassemia trait rather than iron deficiency?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* give trial of iron / order hemoglobin analysis / order alpha globin gene test
- *It depends on:* red cell count and size, ferritin, hemoglobin analysis, ancestry, family history
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACOG: hemoglobinopathies in pregnancy; CDC: thalassemia
- <sub>`hemato-039`, checked by an AI acting as a specialist</sub>

**Add mitapivat or luspatercept for anemia or transfusion need in an adult with thalassemia?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* continue current care / mitapivat with liver monitoring / luspatercept
- *It depends on:* alpha or beta type, transfusion need, cirrhosis and liver tests, past clot and spleen removal, blood-forming masses outside bone, pregnancy plans
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: mitapivat label for thalassemia; FDA: luspatercept label
- *Documents:* [AQVESME (mitapivat) prescribing information](https://www.accessdata.fda.gov/drugsatfda_docs/label/2026/216196Orig1s007lbl.pdf) (2026)
- <sub>`hemato-218`, checked by an AI acting as a specialist</sub>

**Choose donor transplant, gene therapy or lifelong transfusion for a child with severe thalassemia?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* matched sibling transplant / gene therapy / continue transfusion and chelation / other donor transplant
- *It depends on:* age, matched sibling donor, liver iron and scarring, heart iron, fertility wishes, family view of chemotherapy risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: thalassemia gene therapy labels
- *Documents:* [FDA Approves First Gene Therapy for Young Children with Sickle Cell Disease](https://www.fda.gov/news-events/press-announcements/fda-approves-first-gene-therapy-young-children-sickle-cell-disease) (2026)
- <sub>`hemato-219`, checked by an AI acting as a specialist</sub>

**Start regular transfusions in a child with beta thalassemia, or keep watching?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* start regular transfusions / see every few months without transfusion / time-limited transfusion trial
- *It depends on:* hemoglobin on two separate checks, growth and puberty, facial bone change or fractures, spleen size, genotype, symptoms
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Thalassemia Western Consortium: transfusion in beta thalassemia
- *Documents:* [The transfusion management of beta thalassemia in the United States](https://pmc.ncbi.nlm.nih.gov/articles/9292563) (2021)
- <sub>`hemato-220`, checked by an AI acting as a specialist</sub>

**Which iron chelation when heart iron is high and the heart is failing in thalassemia?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* continuous deferoxamine plus deferiprone / continuous deferoxamine alone / raise deferasirox dose with early rescan
- *It depends on:* heart T2\* on MRI, ejection fraction, rhythm problems, neutrophil count, kidney function, current chelator and adherence
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: deferiprone and deferoxamine labels
- *Documents:* [TIF Guidelines for the Management of Transfusion-Dependent β-Thalassemia](https://doi.org/10.1002/hem3.70095) (2025)
- <sub>`hemato-221`, checked by an AI acting as a specialist</sub>

**Hold the iron chelator when a patient with thalassemia develops a fever?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* hold chelator, check counts and give broad antibiotics now / hold chelator, check counts today and treat by the result
- *It depends on:* which chelator, neutrophil count today, abdominal pain or diarrhea, spleen removed, central line, blood pressure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: deferiprone label
- *Documents:* [TIF Guidelines for the Management of Transfusion-Dependent β-Thalassemia](https://doi.org/10.1002/hem3.70095) (2025)
- <sub>`hemato-222`, checked by an AI acting as a specialist</sub>

**Start or intensify iron chelation in a regularly transfused patient?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* start one chelator / combine chelators / continue and rescan / reduce dose
- *It depends on:* liver iron on MRI, heart T2\* on MRI, ferritin trend, units transfused, kidney and liver function, adherence
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: deferasirox labeling
- *Documents:* [TIF Guidelines for the Management of Transfusion-Dependent β-Thalassemia](https://doi.org/10.1002/hem3.70095) (2025)
- <sub>`hemato-040`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Thrombotic microangiopathy</b> (7)</summary>

**Start plasma exchange before the ADAMTS13 enzyme result is back?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* plasma exchange and steroids / plasma exchange, steroids and caplacizumab / steroids and caplacizumab with exchange on standby / treat another cause while awaiting result
- *It depends on:* platelet count, red cell fragments, creatinine, PLASMIC score, neurologic or heart signs, cancer or transplant history
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ISTH: thrombotic thrombocytopenic purpura guideline; ASFA: therapeutic apheresis guidelines
- *Documents:* [2025 focused update of the 2020 ISTH guidelines for management of thrombotic thrombocytopenic…](https://doi.org/10.1016/j.jtha.2025.06.002) (2025); [Guidelines on the Use of Therapeutic Apheresis in Clinical Practice-Evidence-Based Approach…](https://doi.org/10.1002/jca.70141) (2026)
- *Also faced in:* [Pathology and laboratory](pathology-and-laboratory.md)
- <sub>`hemato-041`, checked by an AI acting as a specialist</sub>

**Place a patient with new thrombotic thrombocytopenic purpura in ICU or on a monitored ward?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* ICU with plasma exchange / monitored ward with plasma exchange / urgent transfer to an exchange center, plasma infusion meanwhile
- *It depends on:* troponin and ECG, confusion or stroke signs, age, lactate dehydrogenase, plasma exchange access on site, response to first exchange
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`hemato-264`, draft</sub>

**Start a complement blocker for suspected atypical hemolytic uremic syndrome?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* start complement blocker / continue plasma exchange / supportive care
- *It depends on:* ADAMTS13 activity, stool Shiga toxin test, kidney function, pregnancy or postpartum, trigger drugs, vaccination status
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: eculizumab labeling; KDIGO: atypical hemolytic uremic syndrome
- *Documents:* [The role of complement in kidney disease: conclusions from a Kidney Disease: Improving Global…](https://doi.org/10.1016/j.kint.2024.05.015) (2024)
- <sub>`hemato-042`, checked by an AI acting as a specialist</sub>

**Start regular recombinant ADAMTS13 in congenital disease between attacks?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* regular recombinant enzyme / regular plasma infusions / watch and treat attacks
- *It depends on:* enzyme level and gene result, attacks and organ damage, pregnancy, plasma reactions, vein access, drug access
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ISTH: thrombotic thrombocytopenic purpura guideline; FDA: recombinant ADAMTS13 label
- *Documents:* [2025 focused update of the 2020 ISTH guidelines for management of thrombotic thrombocytopenic…](https://doi.org/10.1016/j.jtha.2025.06.002) (2025)
- <sub>`hemato-223`, checked by an AI acting as a specialist</sub>

**Treat immune thrombotic thrombocytopenic purpura with caplacizumab instead of plasma exchange?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* plasma exchange plus caplacizumab plus immune suppression / caplacizumab plus immune suppression with exchange on standby / plasma exchange plus immune suppression
- *It depends on:* ADAMTS13 activity, coma or stroke or seizure, troponin and heart rhythm, age under 18, bleeding, time to an exchange center
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ISTH: thrombotic thrombocytopenic purpura guideline; FDA: caplacizumab label
- *Documents:* [2025 focused update of the 2020 ISTH guidelines for management of thrombotic thrombocytopenic…](https://doi.org/10.1016/j.jtha.2025.06.002) (2025); [FDA Expands Caplacizumab Use in aTTP Without Plasma Exchange](https://www.pharmacytimes.com/view/fda-expands-caplacizumab-use-in-attp-without-plasma-exchange) (2026)
- <sub>`hemato-224`, checked by an AI acting as a specialist</sub>

**Give rituximab when ADAMTS13 falls but the patient still feels well?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* give rituximab / repeat enzyme sooner and wait / use another immune suppressant
- *It depends on:* ADAMTS13 activity trend, past relapses, time since last rituximab, infection and hepatitis B status, pregnancy plans, platelet count
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ISTH: thrombotic thrombocytopenic purpura guideline
- *Documents:* [2025 focused update of the 2020 ISTH guidelines for management of thrombotic thrombocytopenic…](https://doi.org/10.1016/j.jtha.2025.06.002) (2025)
- <sub>`hemato-225`, checked by an AI acting as a specialist</sub>

**Stop caplacizumab now, or continue until the ADAMTS13 enzyme recovers?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* stop now / continue and repeat enzyme weekly / continue and strengthen immune suppression
- *It depends on:* ADAMTS13 activity trend, platelet count, days since last exchange, bleeding, immune suppression given, exchange used or not
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: caplacizumab label
- *Documents:* [FDA Expands Caplacizumab Use in aTTP Without Plasma Exchange](https://www.pharmacytimes.com/view/fda-expands-caplacizumab-use-in-attp-without-plasma-exchange) (2026)
- <sub>`hemato-226`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Transfusion reaction</b> (5)</summary>

**Is falling hemoglobin days after transfusion a delayed hemolytic reaction or bleeding?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* repeat antibody tests and hold transfusion if stable / transfuse antigen-negative units / search for bleeding / start immune treatment for hyperhemolysis
- *It depends on:* days since transfusion, jaundice or dark urine, new antibody or positive antiglobulin test, sickle cell disease, bleeding signs, reticulocyte count
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Canadian Blood Services: clinical guide to transfusion
- *Documents:* [Clinical Guide to Transfusion, Chapter 10: Transfusion reactions](https://profedu.blood.ca/en/node/991032224) (2022)
- <sub>`hemato-227`, checked by an AI acting as a specialist</sub>

**Is new breathlessness during transfusion fluid overload, lung injury or allergy?**

- *When:* Monitor · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* stop and give diuretic / stop and support breathing / treat anaphylaxis
- *It depends on:* blood pressure, temperature, chest X-ray, fluid balance, heart function, rash or wheeze
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Canadian Blood Services: clinical guide to transfusion
- *Documents:* [Clinical Guide to Transfusion, Chapter 10: Transfusion reactions](https://profedu.blood.ca/en/node/991032224) (2022)
- <sub>`hemato-043`, checked by an AI acting as a specialist</sub>

**Restart the same unit after mild hives settle?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* restart slowly under watch / stop for good and report / stop and treat as anaphylaxis
- *It depends on:* rash extent, wheeze or throat swelling, blood pressure, fever, response to antihistamine, time left on unit
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Canadian Blood Services: clinical guide to transfusion
- *Documents:* [Clinical Guide to Transfusion, Chapter 10: Transfusion reactions](https://profedu.blood.ca/en/node/991032224) (2022)
- <sub>`hemato-228`, checked by an AI acting as a specialist</sub>

**Start antibiotics at once for fever and shaking chills during a transfusion?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* stop, culture patient and unit, start antibiotics / stop and treat as acute hemolysis / stop and give fever medicine while testing
- *It depends on:* temperature rise, blood pressure, product type, back pain or dark urine, neutrophil count, label and identity check
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Canadian Blood Services: clinical guide to transfusion
- *Documents:* [Clinical Guide to Transfusion, Chapter 10: Transfusion reactions](https://profedu.blood.ca/en/node/991032224) (2022)
- <sub>`hemato-229`, checked by an AI acting as a specialist</sub>

**Premedicate, wash the unit or do neither for the next transfusion after an allergic reaction?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* standard unit without premedication / antihistamine first / washed or plasma-reduced unit / washed unit with epinephrine ready
- *It depends on:* severity of past reaction, number of reactions, plasma content of product, haptoglobin or IgA deficiency, urgency
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Canadian Blood Services: clinical guide to transfusion
- *Documents:* [Clinical Guide to Transfusion, Chapter 10: Transfusion reactions](https://profedu.blood.ca/en/node/991032224) (2022)
- <sub>`hemato-230`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Tumor lysis syndrome</b> (3)</summary>

**Give rasburicase rather than allopurinol before starting leukemia or lymphoma treatment?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* allopurinol and fluids / rasburicase and fluids / delay treatment
- *It depends on:* uric acid, tumor type and bulk, white cell count, kidney function, G6PD status, treatment planned
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: B-cell lymphomas; FDA: rasburicase labeling
- <sub>`hemato-044`, checked by an AI acting as a specialist</sub>

**Start dialysis for tumor lysis, or keep going with fluids and rasburicase?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* dialysis now / rasburicase and fluids, repeat tests within hours / move to intensive care with dialysis on standby
- *It depends on:* potassium and ECG, urine output, phosphate and calcium, creatinine trend, fluid overload, cancer treatment still running
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`hemato-231`, checked by an AI acting as a specialist</sub>

**Start venetoclax for chronic lymphocytic leukemia in hospital or in the clinic?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* clinic start with timed blood tests / hospital stay for the first doses / shrink disease first, then start
- *It depends on:* largest node, lymphocyte count, kidney function, uric acid and potassium, interacting drugs, ability to return for same-day blood tests
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* FDA: venetoclax label
- *Documents:* [VENCLEXTA (venetoclax) prescribing information](https://www.accessdata.fda.gov/drugsatfda_docs/label/2026/208573s032lbl.pdf) (2026)
- <sub>`hemato-232`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Unexplained low blood counts</b> (5)</summary>

**Admit today or arrange an urgent clinic visit for newly found low counts in more than one cell line?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* admit now / hematology visit within days / repeat count and review
- *It depends on:* neutrophil count, platelet count, fever, bleeding, blasts on smear, rate of change
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`hemato-045`, checked by an AI acting as a specialist</sub>

**Do a bone marrow biopsy now, or look for reversible causes first?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* biopsy now / correct causes and recheck / blood-based gene panel first
- *It depends on:* B12 and folate, copper, medicines, alcohol use, smear findings, duration of low counts
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: myelodysplastic syndromes
- <sub>`hemato-046`, checked by an AI acting as a specialist</sub>

**Do a marrow test before giving steroids to a child with more than one low blood count?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* marrow test before any steroid / steroids now for organ-threatening swelling with leukemia team / watch and repeat counts
- *It depends on:* smear and blast cells, bone pain or limp, liver, spleen or node size, chest mass, bleeding, neutrophil count and fever
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`hemato-233`, checked by an AI acting as a specialist</sub>

**Which test comes first for low counts with a large spleen?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* liver ultrasound with vein flow / blood flow cytometry and gene tests / marrow biopsy / infection tests
- *It depends on:* liver disease signs, lymph nodes, fever or travel, blood smear, blood protein or lymphocyte clone, ancestry and bone pain
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`hemato-234`, checked by an AI acting as a specialist</sub>

**Refer or simply follow a person whose gene test shows a blood cell clone but normal counts?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* yearly blood count with heart risk care / refer to hematology / marrow now
- *It depends on:* gene and size of clone, number of mutations, blood counts and red cell size, past or planned chemotherapy, age, heart disease risk
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* NCCN: myelodysplastic syndromes
- *Documents:* [Clonal Hematopoiesis of Indeterminate Potential and Clonal Cytopenias of Undetermined…](https://doi.org/10.1002/ajh.70205) (2026)
- <sub>`hemato-235`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Venous thromboembolism</b> (20)</summary>

**Test a healthy relative for a family clotting disorder before the pill, pregnancy or surgery?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* no test and usual advice / test for the known family disorder only / avoid estrogen or give prevention without testing
- *It depends on:* which clotting disorder runs in the family, closeness of the relative, relative's own clot history, planned estrogen or pregnancy, other clot risks, wish to know
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASH: thrombophilia testing guideline
- *Documents:* [American Society of Hematology 2023 guidelines for management of venous thromboembolism:…](https://doi.org/10.1182/bloodadvances.2023010177) (2023)
- <sub>`hemato-274`, draft</sub>

**Can a clot be ruled out with D-dimer, or is imaging needed?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* D-dimer only / leg ultrasound / CT pulmonary angiogram / lung scan
- *It depends on:* clinical probability score, age, pregnancy, active cancer, recent surgery, symptom duration
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ASH: venous thromboembolism diagnosis guideline
- *Documents:* [American Society of Hematology 2018 guidelines for management of venous thromboembolism:…](https://doi.org/10.1182/bloodadvances.2018024828) (2018)
- <sub>`hemato-048`, checked by an AI acting as a specialist</sub>

**Can a patient with a new lung clot be treated at home?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* discharge on oral anticoagulant / observe briefly / admit
- *It depends on:* blood pressure and heart rate, oxygen level, right heart strain and troponin, bleeding risk, cancer, home support
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AHA/ACC: acute pulmonary embolism guideline; ASH: venous thromboembolism treatment guideline
- *Documents:* [2026 AHA/ACC/ACCP/ACEP/CHEST/SCAI/SHM/SIR/SVM/SVN Guideline for the Evaluation and Management…](https://doi.org/10.1016/j.jacc.2025.11.005) (2026); [American Society of Hematology 2020 guidelines for management of venous thromboembolism:…](https://doi.org/10.1182/bloodadvances.2020001830) (2020)
- <sub>`hemato-049`, checked by an AI acting as a specialist</sub>

**Treat a new leg vein clot at home, or admit?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* home treatment with early review / one dose and next-day clinic visit / admit for monitoring or a procedure
- *It depends on:* limb color and swelling, clot extent, breathlessness or oxygen level, bleeding risk, kidney function, home support and drug access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASH: venous thromboembolism treatment guideline; CHEST: antithrombotic therapy for venous thromboembolism
- *Documents:* [American Society of Hematology 2020 guidelines for management of venous thromboembolism:…](https://doi.org/10.1182/bloodadvances.2020001830) (2020); [Antithrombotic Therapy for VTE Disease: Second Update of the CHEST Guideline and Expert Panel…](https://doi.org/10.1016/j.chest.2021.07.055) (2021)
- *Also faced in:* [Emergency medicine](emergency-medicine.md)
- <sub>`hemato-263`, draft</sub>

**Anticoagulate a portal or gut vein clot found by chance on a scan?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* anticoagulate now / screen varices while starting anticoagulant / repeat scan in weeks to months / urgent surgical review for gut ischemia
- *It depends on:* new or old clot, extent and gut vein involvement, cirrhosis, varices, cancer or marrow disease, belly pain
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AGA: portal vein thrombosis in cirrhosis
- *Documents:* [AGA Clinical Practice Update on Management of Portal Vein Thrombosis in Patients With…](https://doi.org/10.1053/j.gastro.2024.10.038) (2025); [Anticoagulation for stroke prevention in atrial fibrillation and treatment of venous…](https://doi.org/10.1016/j.jtha.2024.05.023) (2024)
- <sub>`hemato-236`, checked by an AI acting as a specialist</sub>

**Give an anticoagulant for a superficial vein clot in the leg?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* pain relief and repeat ultrasound / low-dose fondaparinux or rivaroxaban for weeks / full-dose anticoagulant
- *It depends on:* clot length, distance from the deep vein junction, varicose veins, cancer or past clot, pregnancy, bleeding risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CHEST: antithrombotic therapy for venous thromboembolism
- *Documents:* [Antithrombotic Therapy for VTE Disease: Second Update of the CHEST Guideline and Expert Panel…](https://doi.org/10.1016/j.chest.2021.07.055) (2021)
- <sub>`hemato-237`, checked by an AI acting as a specialist</sub>

**Remove a central line that has caused an arm vein clot, or keep it and anticoagulate?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* keep line and anticoagulate / anticoagulate and remove line / remove line without anticoagulant if bleeding risk is high
- *It depends on:* line still needed and working, line infection, arm or face swelling, platelet count and bleeding, other vein access, cancer
- *AI:* ● recommends. Today: early research
- *Guidance to check:* American Venous Forum: upper extremity deep vein thrombosis
- *Documents:* [The American Venous Forum clinical practice guideline on the care of patients with upper…](https://doi.org/10.1016/j.jvsv.2026.102461) (2026)
- <sub>`hemato-238`, checked by an AI acting as a specialist</sub>

**Treat a clot limited to the calf veins, or repeat the ultrasound first?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* anticoagulant for three months / short anticoagulant course / repeat ultrasound within a week without treatment
- *It depends on:* symptoms, clot length and distance from knee vein, active cancer, past clot, bleeding risk, hospital stay or immobility
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CHEST: antithrombotic therapy for venous thromboembolism
- *Documents:* [Antithrombotic Therapy for VTE Disease: Second Update of the CHEST Guideline and Expert Panel…](https://doi.org/10.1016/j.chest.2021.07.055) (2021)
- <sub>`hemato-239`, checked by an AI acting as a specialist</sub>

**Which anticoagulant for a new clot in someone with severe kidney failure?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* unfractionated heparin then warfarin / apixaban / low molecular weight heparin at reduced dose with levels
- *It depends on:* eGFR or dialysis, body weight, bleeding history, clot severity, planned procedures, interacting drugs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASH: optimal management of anticoagulation therapy guideline; FDA: apixaban label
- *Documents:* [American Society of Hematology 2018 guidelines for management of venous thromboembolism:…](https://doi.org/10.1182/bloodadvances.2018024893) (2018); [Direct Oral Anticoagulants in Primary and Secondary Prevention of Thrombotic Events: 2026 ACC…](https://doi.org/10.1016/j.jacc.2026.05.033) (2026)
- <sub>`hemato-240`, checked by an AI acting as a specialist</sub>

**Give a full-dose anticoagulant for a clot when chemotherapy has dropped the platelet count?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* full dose with platelet transfusion support / reduced dose while the count is low / pause the anticoagulant until the count recovers
- *It depends on:* platelet count and expected duration, days since the clot, clot site and size, bleeding, blood cancer or transplant, platelet transfusion support
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ISTH: cancer-associated clots with low platelets
- <sub>`hemato-241`, checked by an AI acting as a specialist</sub>

**Schedule the birth for a pregnant patient on full-dose heparin, or await labor?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* scheduled birth with heparin stopped beforehand / await labor and stop at first contractions / switch to unfractionated heparin near birth
- *It depends on:* time since clot, dose and timing of last injection, cervix and past births, epidural wish, distance from hospital, bleeding risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASH: venous thromboembolism in pregnancy guideline; ACOG: thromboembolism in pregnancy
- *Documents:* [American Society of Hematology 2018 guidelines for management of venous thromboembolism:…](https://doi.org/10.1182/bloodadvances.2018024802) (2018)
- <sub>`hemato-242`, checked by an AI acting as a specialist</sub>

**Get a patient with a new leg clot walking today, or wait?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Walk now / Walk after the first treatment doses take effect / Bed exercises until stable
- *It depends on:* blood thinner started and when, oxygen and pulse, leg pain, clot in the lung, falls risk, bleeding
- *AI:* ● recommends. Today: early research
- *Guidance to check:* APTA: venous thromboembolism guideline
- <sub>`hemato-321`, draft</sub>

**Wear a compression stocking after a leg clot?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No stocking / Use one for symptom relief / Use one after an artery check
- *It depends on:* swelling and pain, artery disease in the legs, skin condition, able to put it on, cost, patient preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASH: deep vein thrombosis treatment
- *Documents:* [American Society of Hematology 2020 guidelines for management of venous thromboembolism:…](https://doi.org/10.1182/bloodadvances.2020001830) (2020)
- <sub>`hemato-322`, draft</sub>

**Change treatment when a new clot forms despite taking an anticoagulant?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* continue and fix adherence / switch to low molecular weight heparin / raise heparin dose / switch to warfarin for antiphospholipid syndrome
- *It depends on:* missed doses, drug and dose, drug interactions or poor absorption, cancer, antiphospholipid antibodies, proof the clot is new
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASH: venous thromboembolism treatment guideline
- *Documents:* [American Society of Hematology 2020 guidelines for management of venous thromboembolism:…](https://doi.org/10.1182/bloodadvances.2020001830) (2020)
- <sub>`hemato-243`, checked by an AI acting as a specialist</sub>

**Stop anticoagulation at six weeks, or continue, in a child with a provoked clot?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* stop at six weeks / continue to three months / continue while line or trigger remains
- *It depends on:* blocked vein on repeat scan, lung clot, trigger still present, cancer, past clot, antiphospholipid antibodies
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASH: pediatric venous thromboembolism guideline
- *Documents:* [American Society of Hematology/International Society on Thrombosis and Haemostasis 2024…](https://doi.org/10.1182/bloodadvances.2024015328) (2025)
- <sub>`hemato-244`, checked by an AI acting as a specialist</sub>

**Stop anticoagulation at three to six months, or continue long term?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* stop / continue full dose / continue reduced dose
- *It depends on:* provoking factor, sex, bleeding risk, prior clots, D-dimer after stopping, patient preference
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ASH: venous thromboembolism treatment guideline; CHEST: antithrombotic therapy for venous thromboembolism
- *Documents:* [American Society of Hematology 2020 guidelines for management of venous thromboembolism:…](https://doi.org/10.1182/bloodadvances.2020001830) (2020); [Antithrombotic Therapy for VTE Disease: Second Update of the CHEST Guideline and Expert Panel…](https://doi.org/10.1016/j.chest.2021.07.055) (2021)
- <sub>`hemato-050`, checked by an AI acting as a specialist</sub>

**Stop anticoagulation in a woman whose clot came with the pill, pregnancy or hormone therapy?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* stop after primary treatment / test inherited clotting risk then decide / continue long term
- *It depends on:* hormone stopped, clot site, inherited clotting result, family history, future pregnancy plans, bleeding or heavy periods
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASH: thrombophilia testing guideline
- *Documents:* [American Society of Hematology 2023 guidelines for management of venous thromboembolism:…](https://doi.org/10.1182/bloodadvances.2023010177) (2023)
- <sub>`hemato-245`, checked by an AI acting as a specialist</sub>

**Test for inherited or antiphospholipid clotting disorders after a first clot?**

- *When:* Hand over and follow up · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* no testing / antiphospholipid tests only / full panel
- *It depends on:* provoking factor, age, clot site, pregnancy losses, family history, whether result changes treatment
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASH: thrombophilia testing guideline
- *Documents:* [American Society of Hematology 2023 guidelines for management of venous thromboembolism:…](https://doi.org/10.1182/bloodadvances.2023010177) (2023)
- <sub>`hemato-051`, checked by an AI acting as a specialist</sub>

**Repeat the leg ultrasound when clot treatment ends, as a new baseline?**

- *When:* Hand over and follow up · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Scan now as a baseline / Scan only if new symptoms / Scan because of lasting swelling
- *It depends on:* lasting swelling, drug to be stopped, size of first clot, risk of return, cancer, access to old scans
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Society of Radiologists in Ultrasound: lower extremity deep vein thrombosis
- <sub>`hemato-320`, draft</sub>

**Who decides at three months whether the blood thinner goes on, and how is it booked?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Hematology or clot clinic visit / Family doctor visit with a written plan / Pharmacist review by phone
- *It depends on:* cause of the clot, cancer, bleeding events, family doctor in place, prescription end date, clinic waiting time
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`hemato-323`, draft</sub>

</details>

<details>
<summary><b>Von Willebrand disease</b> (8)</summary>

**Do a desmopressin trial before relying on it for bleeding or surgery?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* trial with timed levels / skip trial and plan von Willebrand concentrate / use tranexamic acid alone for minor bleeds
- *It depends on:* disease type, baseline von Willebrand level, age under 2, heart or artery disease, past low sodium or seizures, pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASH: von Willebrand disease management guideline; National Bleeding Disorders Foundation: licensed bleeding disorder products
- *Documents:* [ASH ISTH NHF WFH 2021 guidelines on the management of von Willebrand disease](https://doi.org/10.1182/bloodadvances.2020003264) (2021); [MASAC Document 299: Recommendations Concerning Products Licensed for the Treatment of…](https://www.bleeding.org/sites/default/files/document/files/MASAC-Products-Licensed.pdf) (2026)
- <sub>`hemato-246`, checked by an AI acting as a specialist</sub>

**Order extra tests for type 2B or 2N disease before giving desmopressin?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* targeted gene test / platelet or factor VIII binding test / treat bleeds with concentrate until type is known
- *It depends on:* platelet count, activity to antigen ratio, factor VIII level, earlier diagnosis of mild hemophilia A, inheritance pattern in family
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASH: von Willebrand disease diagnosis guideline
- *Documents:* [ASH ISTH NHF WFH 2021 guidelines on the diagnosis of von Willebrand disease](https://doi.org/10.1182/bloodadvances.2020003265) (2021)
- <sub>`hemato-247`, checked by an AI acting as a specialist</sub>

**Test for von Willebrand disease now when an adult reports easy bruising or heavy bleeding?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* score bleeding first and test only if raised / test von Willebrand levels and factor VIII now / look for a medicine or other cause first
- *It depends on:* bleeding score, family history, heavy periods or bleeding after birth, bleeding after surgery or dental work, medicines, planned surgery
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ASH: von Willebrand disease diagnosis guideline
- *Documents:* [ASH ISTH NHF WFH 2021 guidelines on the diagnosis of von Willebrand disease](https://doi.org/10.1182/bloodadvances.2020003265) (2021)
- <sub>`hemato-248`, checked by an AI acting as a specialist</sub>

**Diagnose type 1 disease from one mildly low von Willebrand level, or repeat the tests?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* repeat when well / diagnose type 1 and plan treatment / test platelet function for another bleeding disorder
- *It depends on:* level and activity, bleeding history, recent illness or stress, pregnancy or estrogen use, age and earlier levels, family history
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASH: von Willebrand disease diagnosis guideline
- *Documents:* [ASH ISTH NHF WFH 2021 guidelines on the diagnosis of von Willebrand disease](https://doi.org/10.1182/bloodadvances.2020003265) (2021)
- <sub>`hemato-249`, checked by an AI acting as a specialist</sub>

**Start regular von Willebrand factor infusions for repeated joint, gut or nose bleeds?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* treat bleeds as they come / regular concentrate infusions / tranexamic acid plus local treatment / endoscopy for treatable gut lesions
- *It depends on:* bleeds per year, bleeding site, disease type, iron and transfusion need, vein access, age
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASH: von Willebrand disease management guideline; National Bleeding Disorders Foundation: licensed bleeding disorder products
- *Documents:* [ASH ISTH NHF WFH 2021 guidelines on the management of von Willebrand disease](https://doi.org/10.1182/bloodadvances.2020003264) (2021); [MASAC Document 299: Recommendations Concerning Products Licensed for the Treatment of…](https://www.bleeding.org/sites/default/files/document/files/MASAC-Products-Licensed.pdf) (2026)
- <sub>`hemato-250`, checked by an AI acting as a specialist</sub>

**Which treatment for heavy periods in a woman with von Willebrand disease?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* hormonal treatment (intrauterine device or pill) / tranexamic acid / hormonal treatment plus tranexamic acid / desmopressin or concentrate
- *It depends on:* wish to conceive, clot risk, hemoglobin and ferritin, desmopressin response, earlier treatment, uterine cause
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASH: von Willebrand disease management guideline
- *Documents:* [ASH ISTH NHF WFH 2021 guidelines on the management of von Willebrand disease](https://doi.org/10.1182/bloodadvances.2020003264) (2021); [Preoperative diagnosis and management of inherited bleeding disorders in female adolescents…](https://doi.org/10.1503/cjs.005922) (2023)
- <sub>`hemato-251`, checked by an AI acting as a specialist</sub>

**Raise von Willebrand levels before a labor epidural, or use other pain relief?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* epidural without treatment / give concentrate then epidural / avoid epidural and use other pain relief
- *It depends on:* third-trimester level and activity, disease type, platelet count, bleeding history, time to delivery, concentrate on site
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASH: von Willebrand disease management guideline; National Bleeding Disorders Foundation: perinatal care in bleeding disorders
- *Documents:* [ASH ISTH NHF WFH 2021 guidelines on the management of von Willebrand disease](https://doi.org/10.1182/bloodadvances.2020003264) (2021); [MASAC Document 265: Guidelines for Pregnancy and Perinatal Management of Women with Inherited…](https://www.bleeding.org/sites/default/files/document/files/265_0.pdf) (2021)
- <sub>`hemato-252`, checked by an AI acting as a specialist</sub>

**Which cover for surgery in von Willebrand disease, and for how many days?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* tranexamic acid alone / desmopressin plus tranexamic acid / von Willebrand concentrate with daily level checks / concentrate plus tranexamic acid
- *It depends on:* size and site of surgery, disease type, baseline levels, desmopressin trial result, past clot, bleeding with earlier surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASH: von Willebrand disease management guideline
- *Documents:* [ASH ISTH NHF WFH 2021 guidelines on the management of von Willebrand disease](https://doi.org/10.1182/bloodadvances.2020003264) (2021); [Preoperative diagnosis and management of inherited bleeding disorders in female adolescents…](https://doi.org/10.1503/cjs.005922) (2023)
- <sub>`hemato-253`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Waldenstrom macroglobulinemia</b> (2)</summary>

**Start plasma exchange tonight for blurred vision or nosebleeds before the viscosity result?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* plasma exchange now / eye exam and urgent viscosity test, exchange line ready / small blood removal while arranging exchange
- *It depends on:* IgM level, retinal veins, bleeding, confusion or headache, heart failure, planned red cell transfusion
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASFA: therapeutic apheresis guidelines; NCCN: Waldenstrom macroglobulinemia
- *Documents:* [Guidelines on the Use of Therapeutic Apheresis in Clinical Practice-Evidence-Based Approach…](https://doi.org/10.1002/jca.70141) (2026)
- <sub>`hemato-254`, checked by an AI acting as a specialist</sub>

**Which first treatment for Waldenstrom macroglobulinemia, or keep watching?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* watch if no symptoms / continuous BTK inhibitor / bendamustine plus rituximab / proteasome inhibitor-based treatment
- *It depends on:* symptoms and hemoglobin, IgM level and flare risk, MYD88 and CXCR4 results, heart rhythm or bleeding problem, nerve damage, preference on duration
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: Waldenstrom macroglobulinemia
- *Documents:* [Waldenström Macroglobulinemia/Lymphoplasmacytic Lymphoma, Version 2.2024, NCCN Clinical…](https://doi.org/10.6004/jnccn.2024.0001) (2024)
- <sub>`hemato-255`, checked by an AI acting as a specialist</sub>

</details>

## Documents behind this page

210 of 317 decisions name a document. When one of these changes, the decisions that use it need another look.

<details>
<summary>See all 126 documents</summary>

| Document | From | Decisions | How far AI read it |
| :--- | :--- | ---: | :--- |
| [Oncology (Cancer)/Hematologic Malignancies Approval Notifications](https://www.fda.gov/drugs/resources-information-approved-drugs/oncology-cancerhematologic-malignancies-approval-notifications) (2026) | FDA | 17 | AI opened the full text |
| [Evidence-Based Management of Sickle Cell Disease: Expert Panel Report, 2014](https://www.nhlbi.nih.gov/health-topics/evidence-based-management-sickle-cell-disease) (2014) | NIH (NHLBI) | 9 | AI saw it only in search results |
| [Clinical Guide to Transfusion, Chapter 10: Transfusion reactions](https://profedu.blood.ca/en/node/991032224) (2022) | Canadian Blood Services | 7 | AI opened the full text |
| [Health Supervision for Children and Adolescents With Sickle Cell Disease: Clinical Report](https://www.hscsnhealthplan.org/sites/default/files/SCD%20-%20Health%20Supervision%20for%20Children%20%26%20Adolescents%20with%20SCD.pdf) (2024) | AAP | 7 | AI opened the full text |
| [American Society of Hematology 2018 guidelines for management of venous thromboembolism: optimal management of anticoagulation therapy](https://doi.org/10.1182/bloodadvances.2018024893) (2018) | ASH | 6 | AI read the summary |
| [Myelodysplastic Syndromes: 2026 Update on Diagnosis, Risk-Stratification and Management](https://doi.org/10.1002/ajh.70405) (2026) | Am J Hematol review | 6 | AI read the summary |
| [ASH ISTH NHF WFH 2021 guidelines on the management of von Willebrand disease](https://doi.org/10.1182/bloodadvances.2020003264) (2021) | ASH/ISTH/NHF/WFH | 5 | AI read the summary |
| [American Society of Hematology 2020 guidelines for management of venous thromboembolism: treatment of deep vein thrombosis and pulmonary embolism](https://doi.org/10.1182/bloodadvances.2020001830) (2020) | ASH | 5 | AI read the summary |
| [American Society of Hematology 2020 guidelines for sickle cell disease: management of acute and chronic pain](https://doi.org/10.1182/bloodadvances.2020001851) (2020) | ASH | 5 | AI opened the full text |
| [American Society of Hematology 2026 guidelines for frontline management of acute lymphoblastic leukemia in adolescents and young adults](https://doi.org/10.1182/bloodadvances.2021006469) (2026) | ASH | 5 | AI opened the full text |
| [American Society of Hematology 2026 guidelines for the diagnosis and management of severe and very severe acquired aplastic anemia](https://doi.org/10.1182/bloodadvances.2025019051) (2026) | ASH | 5 | AI opened the full text |
| [Chronic Myeloid Leukemia, Version 2.2024, NCCN Clinical Practice Guidelines in Oncology](https://doi.org/10.6004/jnccn.2024.0007) (2024) | NCCN | 5 | AI read the summary |
| [MASAC Document 299: Recommendations Concerning Products Licensed for the Treatment of Hemophilia and Selected Disorders of the Coagulation System](https://www.bleeding.org/sites/default/files/document/files/MASAC-Products-Licensed.pdf) (2026) | NBDF | 5 | AI opened the full text |
| [Treatment of Multiple Myeloma: ASCO-Ontario Health (Cancer Care Ontario) Living Guideline](https://doi.org/10.1200/jco-25-02587) (2026) | ASCO and Ontario Health | 5 | AI read the summary |
| [2025 focused update of the 2020 ISTH guidelines for management of thrombotic thrombocytopenic purpura](https://doi.org/10.1016/j.jtha.2025.06.002) (2025) | ISTH | 4 | AI opened the full text |
| [AGA Clinical Practice Update on Management of Iron Deficiency Anemia: Expert Review](https://doi.org/10.1016/j.cgh.2024.03.046) (2024) | AGA | 4 | AI read the summary |
| [American Society of Hematology 2020 guidelines for sickle cell disease: transfusion support](https://doi.org/10.1182/bloodadvances.2019001143) (2020) | ASH | 4 | AI opened the full text |
| [American Society of Hematology 2026 guidelines for immune thrombocytopenia: initial and second-line therapy for adults with primary ITP](https://doi.org/10.1182/bloodadvances.2026021269) (2026) | ASH | 4 | AI opened the full text |
| [Antithrombotic Therapy for VTE Disease: Second Update of the CHEST Guideline and Expert Panel Report](https://doi.org/10.1016/j.chest.2021.07.055) (2021) | CHEST | 4 | AI read the summary |
| [Canadian Hematology Consensus Group (CHCG) Recommendations for First-Line Management of Diffuse Large B-Cell Lymphoma](https://doi.org/10.3390/curroncol33110644) (2026) | Canadian Hematology Consensus Group | 4 | AI opened the full text |
| [Management of Acute Myeloid Leukemia in Older Patients: An Updated Canadian Consensus](https://doi.org/10.3390/curroncol33070429) (2026) | Canadian Leukemia Study Group | 4 | AI opened the full text |
| [Platelet Transfusion: 2025 AABB and ICTMG International Clinical Practice Guidelines](https://doi.org/10.1001/jama.2025.7529) (2025) | AABB/ICTMG | 4 | AI read the summary |
| [2020 ACC Expert Consensus Decision Pathway on Management of Bleeding in Patients on Oral Anticoagulants: A Report of the American College of Cardiology Solution Set Oversight Committee](https://doi.org/10.1016/j.jacc.2020.04.053) (2020) | ACC | 3 | AI saw it only in search results |
| [2027 ELN Recommendations for the Diagnosis and Management of Acute Myeloid Leukemia in Adults](https://doi.org/10.1182/blood.2026036780) (2026) | ELN | 3 | AI read the summary |
| [ASH ISTH NHF WFH 2021 guidelines on the diagnosis of von Willebrand disease](https://doi.org/10.1182/bloodadvances.2020003265) (2021) | ASH/ISTH/NHF/WFH | 3 | AI read the summary |
| [ASTCT Clinical Practice Recommendations for Transplantation and Cellular Therapies in Diffuse Large B Cell Lymphoma](https://doi.org/10.1016/j.jtct.2023.06.012) (2023) | ASTCT | 3 | AI read the summary |
| [ASTCT Consensus Grading for Toxicities after Immune Effector Cell Therapy](https://doi.org/10.1016/j.jtct.2026.05.020) (2026) | ASTCT | 3 | AI read the summary |
| [Acute Promyelocytic Leukemia, Clinical Practice LYHE-008, Version 3](https://www.albertahealthservices.ca/assets/info/hp/cancer/if-hp-cancer-guide-lyhe008-apl.pdf) (2025) | Cancer Care Alberta | 3 | AI opened the full text |
| [American Society of Hematology 2018 guidelines for management of venous thromboembolism: heparin-induced thrombocytopenia](https://doi.org/10.1182/bloodadvances.2018024489) (2018) | ASH | 3 | AI read the summary |
| [American Society of Hematology 2019 guidelines for immune thrombocytopenia](https://doi.org/10.1182/bloodadvances.2019000966) (2019) | ASH | 3 | AI read the summary |
| [American Society of Hematology 2020 guidelines for sickle cell disease: prevention, diagnosis, and treatment of cerebrovascular disease in children and adults](https://doi.org/10.1182/bloodadvances.2019001142) (2020) | ASH | 3 | AI read the summary |
| [American Society of Hematology 2023 guidelines for management of venous thromboembolism: thrombophilia testing](https://doi.org/10.1182/bloodadvances.2023010177) (2023) | ASH | 3 | AI opened the full text |
| [American Society of Hematology 2025 guidelines for treating newly diagnosed acute myeloid leukemia in older adults](https://doi.org/10.1182/bloodadvances.2025017934) (2026) | ASH | 3 | AI opened the full text |
| [American Society of Hematology 2026 guidelines for the management of myelofibrosis in adults](https://doi.org/10.1182/bloodadvances.2026021650) (2026) | ASH | 3 | AI opened the full text |
| [Chronic Lymphocytic Leukemia/Small Lymphocytic Lymphoma: Mayo Clinic Systematic Management and Risk-Adapted Therapy for Lymphoid Malignancies (lySMART) Consensus Guidelines 2026](https://doi.org/10.1016/j.mayocp.2026.03.001) (2026) | Mayo Clinic | 3 | AI read the summary |
| [Clinical Management of Acute Graft-Versus-Host Disease: An Evidence-Based Review from the ASTCT Committee on Practice Guidelines](https://doi.org/10.1016/j.jtct.2026.04.053) (2026) | ASTCT | 3 | AI read the summary |
| [Diagnosis and treatment of autoimmune hemolytic anemia in adults: Recommendations from the First International Consensus Meeting](https://doi.org/10.1016/j.blre.2019.100648) (2020) | First International Consensus Meeting | 3 | AI read the summary |
| [Expert Consensus on the Diagnosis and Monitoring of Paroxysmal Nocturnal Hemoglobinuria (PNH): An Algorithmic Approach in an Era of New Treatments](https://doi.org/10.1111/ejh.70294) (2027) | Italian expert panel | 3 | AI opened the full text |
| [Guidelines on the Use of Therapeutic Apheresis in Clinical Practice-Evidence-Based Approach From the Writing Committee of the American Society for Apheresis: The Tenth Special Issue](https://doi.org/10.1002/jca.70141) (2026) | ASFA | 3 | AI read the summary |
| [Hodgkin Lymphoma, Version 1.2026, NCCN Clinical Practice Guidelines In Oncology](https://doi.org/10.6004/jnccn.2026.0006) (2026) | NCCN | 3 | AI read the summary |
| [IPIG Modified Delphi Panel Consensus Recommendations for the Diagnosis and Management of Paroxysmal Nocturnal Hemoglobinuria](https://doi.org/10.1002/ajh.70561) (2026) | International PNH Interest Group | 3 | AI read the summary |
| [MASAC Document 265: Guidelines for Pregnancy and Perinatal Management of Women with Inherited Bleeding Disorders and Carriers of Hemophilia A or B](https://www.bleeding.org/sites/default/files/document/files/265_0.pdf) (2021) | NBDF | 3 | AI opened the full text |
| [MASAC Document 292: Clinical Practice Recommendations on the Off-Label Use of Emicizumab for the Treatment of Acquired Hemophilia A](https://www.bleeding.org/healthcare-professionals/guidelines-on-care/masac-documents/masac-document-292-national-bleeding-disorder-clinical-practice-recommendations-on-the-off-label-use-of-emicizumab-for-the-treatment-of-acquired-hemophilia-a) (2025) | NBDF | 3 | AI opened the full text |
| [MASAC Document 295: Recommendation on the Use and Management of Antithrombin Inhibitor](https://www.bleeding.org/healthcare-professionals/guidelines-on-care/masac-documents/masac-document-295-recommendation-on-the-use-and-management-of-antithrombin-inhibitor) (2025) | NBDF | 3 | AI opened the full text |
| [NCCN Guidelines® Insights: Chronic Lymphocytic Leukemia/Small Lymphocytic Lymphoma, Version 2.2026](https://doi.org/10.6004/jnccn.2026.0012) (2026) | NCCN | 3 | AI read the summary |
| [NCCN Guidelines® Insights: Myelodysplastic Syndromes, Version 2.2025](https://doi.org/10.6004/jnccn.2025.0013) (2025) | NCCN | 3 | AI read the summary |
| [Preoperative diagnosis and management of inherited bleeding disorders in female adolescents and adults](https://doi.org/10.1503/cjs.005922) (2023) | Canadian Journal of Surgery (review) | 3 | AI opened the full text |
| [TIF Guidelines for the Management of Transfusion-Dependent β-Thalassemia](https://doi.org/10.1002/hem3.70095) (2025) | Thalassaemia International Federation | 3 | AI saw it only in search results |
| [Allogeneic Hematopoietic Cell Transplantation for the Treatment of Severe Aplastic Anemia: Evidence-Based Guidelines From the American Society for Transplantation and Cellular Therapy](https://doi.org/10.1016/j.jtct.2024.09.017) (2024) | ASTCT | 2 | AI read the summary |
| [Circular of Information for the Use of Human Blood and Blood Components](https://www.aabb.org/docs/default-source/default-document-library/resources/circular-of-information-watermark.pdf?sfvrsn=7f5d28ab_5) | AABB and others | 2 | AI opened the full text |
| [Consensus-Based Guidelines for the Recognition, Diagnosis, and Management of Hemophagocytic Lymphohistiocytosis in Critically Ill Children and Adults](https://doi.org/10.1097/ccm.0000000000005361) (2022) | Histiocyte Society, endorsed by SCCM | 2 | AI read the summary |
| [Consult Series #68: Sickle cell disease in pregnancy](https://www.smfm.org/news/smfm-consult-series-68--sickle-cell-disease-in-pregnancy) (2023) | SMFM | 2 | AI saw it only in search results |
| [Expanded Clinical Pharmacogenetics Implementation Consortium Guideline for Medication Use in the Context of G6PD Genotype](https://doi.org/10.1002/cpt.2735) (2023) | CPIC | 2 | AI opened the full text |
| [Expert consensus guidelines: Intravenous iron uses, formulations, administration, and management of reactions](https://doi.org/10.1002/ajh.27220) (2024) | US expert panel | 2 | AI read the summary |
| [FDA Approves First Gene Therapy for Young Children with Sickle Cell Disease](https://www.fda.gov/news-events/press-announcements/fda-approves-first-gene-therapy-young-children-sickle-cell-disease) (2026) | FDA | 2 | AI opened the full text |
| [FDA Expands Caplacizumab Use in aTTP Without Plasma Exchange](https://www.pharmacytimes.com/view/fda-expands-caplacizumab-use-in-attp-without-plasma-exchange) (2026) | FDA (reported by Pharmacy Times) | 2 | AI opened the full text |
| [International Society on Thrombosis and Haemostasis clinical practice guideline for treatment of congenital hemophilia A and B based on the Grading of Recommendations Assessment, Development, and Evaluation methodology](https://doi.org/10.1016/j.jtha.2024.05.026) (2024) | ISTH | 2 | AI read the summary |
| [Intravenous iron administration and management of adverse events: a systematic review and Network for the Advancement of Patient Blood Management, Haemostasis and Thrombosis consensus recommendations](https://doi.org/10.1016/j.bja.2026.04.073) (2026) | NATA | 2 | AI read the summary |
| [Management of Serious/Life-threatening Bleeding and Urgent Surgery in Patients Taking Oral Anticoagulant Therapy: An American College of Chest Physicians Clinical Practice Guideline](https://doi.org/10.1016/j.chest.2026.11.048) (2026) | CHEST | 2 | AI read the summary |
| [National Alliance of Sickle Cell Centers Consensus Recommendations on Sickle Cell Disease Health Maintenance: A Consensus Statement](https://jamanetwork.com/journals/jamanetworkopen/fullarticle/2841331) (2025) | National Alliance of Sickle Cell Centers | 2 | AI opened the full text |
| [Perioperative Management of Antithrombotic Therapy: An American College of Chest Physicians Clinical Practice Guideline](https://doi.org/10.1016/j.chest.2022.07.025) (2022) | CHEST | 2 | AI read the summary |
| [Red Blood Cell Transfusion: 2023 AABB International Guidelines](https://doi.org/10.1001/jama.2023.12914) (2023) | AABB | 2 | AI read the summary |
| [Red Cell Transfusion in Acute Myocardial Infarction: AABB International Clinical Practice Guidelines](https://doi.org/10.7326/annals-25-00706) (2025) | AABB | 2 | AI read the summary |
| [Surgical and procedural bleed risk stratification for anticoagulated patients undergoing planned surgery: guidance from the ISTH SSC Subcommittee on Perioperative and Critical Care Thrombosis and Hemostasis](https://doi.org/10.1016/j.jtha.2025.12.031) (2026) | ISTH | 2 | AI read the summary |
| [VENCLEXTA (venetoclax) prescribing information](https://www.accessdata.fda.gov/drugsatfda_docs/label/2026/208573s032lbl.pdf) (2026) | FDA | 2 | AI opened the full text |
| [2026 AHA/ACC/ACCP/ACEP/CHEST/SCAI/SHM/SIR/SVM/SVN Guideline for the Evaluation and Management of Acute Pulmonary Embolism in Adults: A Report of the American College of Cardiology/American Heart Association Joint Committee on Clinical Practice Guidelines](https://doi.org/10.1016/j.jacc.2025.11.005) (2026) | AHA/ACC and partners | 1 | AI read the summary |
| [AGA Clinical Practice Update on Management of Portal Vein Thrombosis in Patients With Cirrhosis: Expert Review](https://doi.org/10.1053/j.gastro.2024.10.038) (2025) | AGA | 1 | AI read the summary |
| [AQVESME (mitapivat) prescribing information](https://www.accessdata.fda.gov/drugsatfda_docs/label/2026/216196Orig1s007lbl.pdf) (2026) | FDA | 1 | AI saw it only in search results |
| [Allogeneic Hematopoietic Cell Donor Selection: Contemporary Guidelines from the NMDP/CIBMTR](https://doi.org/10.1016/j.jtct.2025.07.004) (2025) | NMDP and CIBMTR | 1 | AI opened the full text |
| [American Society of Hematology 2018 guidelines for management of venous thromboembolism: diagnosis of venous thromboembolism](https://doi.org/10.1182/bloodadvances.2018024828) (2018) | ASH | 1 | AI read the summary |
| [American Society of Hematology 2018 guidelines for management of venous thromboembolism: venous thromboembolism in the context of pregnancy](https://doi.org/10.1182/bloodadvances.2018024802) (2018) | ASH | 1 | AI read the summary |
| [American Society of Hematology 2019 guidelines for sickle cell disease: cardiopulmonary and kidney disease](https://doi.org/10.1182/bloodadvances.2019000916) (2019) | ASH | 1 | AI opened the full text |
| [American Society of Hematology 2021 guidelines for sickle cell disease: stem cell transplantation](https://doi.org/10.1182/bloodadvances.2021004394c) (2021) | ASH | 1 | AI read the summary |
| [American Society of Hematology 2026 guidelines for diagnosis of iron deficiency](https://doi.org/10.1182/bloodadvances.2025015950) (2026) | ASH | 1 | AI opened the full text |
| [American Society of Hematology 2026 guidelines for management of relapsed/refractory acute lymphoblastic leukemia in adolescents and young adults](https://doi.org/10.1182/bloodadvances.2021006479) (2026) | ASH | 1 | AI opened the full text |
| [American Society of Hematology 2026 guidelines on diagnosis of light chain amyloidosis](https://doi.org/10.1182/bloodadvances.2025017073) (2026) | ASH | 1 | AI opened the full text |
| [American Society of Hematology/International Society on Thrombosis and Haemostasis 2024 updated guidelines for treatment of venous thromboembolism in pediatric patients](https://doi.org/10.1182/bloodadvances.2024015328) (2025) | ASH/ISTH | 1 | AI opened the full text |
| [American Society of Transplantation and Cellular Therapy Clinical Practice Recommendations for Transplantation in Classical Hodgkin Lymphoma](https://doi.org/10.1016/j.jtct.2025.12.944) (2026) | ASTCT | 1 | AI read the summary |
| [Anticoagulation for stroke prevention in atrial fibrillation and treatment of venous thromboembolism and portal vein thrombosis in cirrhosis: guidance from the SSC of the ISTH](https://doi.org/10.1016/j.jtha.2024.05.023) (2024) | ISTH | 1 | AI read the summary |
| [Association Bulletin #24-02: Use of Rh Immune Globulin and Considerations in the Setting of Supply Shortages and Limited Availability](https://www.aabb.org/docs/default-source/default-document-library/resources/association-bulletins/ab24-02.pdf) (2024) | AABB | 1 | AI saw it only in search results |
| [B-Cell Lymphomas, Version 4.2026, NCCN Clinical Practice Guidelines In Oncology](https://doi.org/10.6004/jnccn.2026.0042) (2026) | NCCN | 1 | AI read the summary |
| [BioMarin pulls Roctavian hemophilia A gene therapy from US market](https://www.bleeding.org/news/biomarin-pulls-roctavian-hemophilia-a-gene-therapy-from-us-market) (2026) | NBDF | 1 | AI saw it only in search results |
| [Canadian Hematology Consensus Group Recommendations for the Management of Relapsed and/or Refractory Follicular Lymphoma](https://doi.org/10.3390/curroncol33080451) (2026) | Canadian Hematology Consensus Group | 1 | AI opened the full text |
| [Clinical Practice Recommendations on the Role Of Allogeneic Hematopoietic Cell Transplantation and Chimeric Antigen Receptor T-Cell Therapy in Patients With Chronic Lymphocytic Leukemia on Behalf of the American Society for Transplantation and Cellular Therapy](https://doi.org/10.1016/j.jtct.2025.06.002) (2025) | ASTCT | 1 | AI read the summary |
| [Clonal Hematopoiesis of Indeterminate Potential and Clonal Cytopenias of Undetermined Significance: 2026 Update on Clinical Associations and Management Recommendations](https://doi.org/10.1002/ajh.70205) (2026) | Am J Hematol review | 1 | AI read the summary |
| [Comparative Analysis and Validation of the IMPEDED VTE, IMPEDE VTE, and SAVED Risk Models in Predicting Venous Thromboembolism in Multiple Myeloma Patients: A Retrospective Study in Türkiye.](https://doi.org/10.3390/diagnostics15050633) (2025) | Diagnostics (Basel) cohort study | 1 | AI read the summary |
| [Diagnosis and management of cold agglutinin disease](https://doi.org/10.1182/hematology.2025000718) (2025) | ASH Education Program | 1 | AI read the summary |
| [Direct Oral Anticoagulants in Primary and Secondary Prevention of Thrombotic Events: 2026 ACC Scientific Statement: A Report of the American College of Cardiology](https://doi.org/10.1016/j.jacc.2026.05.033) (2026) | ACC | 1 | AI read the summary |
| [Erdheim-Chester disease: consensus recommendations for evaluation, diagnosis, and treatment in the molecular era](https://doi.org/10.1182/blood.2019003507) (2020) | Erdheim-Chester Disease Global Alliance | 1 | AI read the summary |
| [Establishing Absolute Neutrophil Count and White Blood Cell Count Reference Intervals for the Duffy Null Population](https://doi.org/10.1182/bloodadvances.2026020900) (2026) | Multicenter US study | 1 | AI read the summary |
| [FDA Approves First Drug for Warm Autoimmune Hemolytic Anemia](https://www.fda.gov/drugs/news-events-human-drugs/fda-approves-first-drug-warm-autoimmune-hemolytic-anemia) (2026) | FDA | 1 | AI opened the full text |
| [FDA Approves First-of-its-Kind Drug for Polycythemia Vera](https://www.aabb.org/news-resources/news/article/2026/08/31/fda-approves-first-of-its-kind-drug-for-polycythemia-vera) (2026) | AABB (FDA news) | 1 | AI saw it only in search results |
| [FDA Approves Luspatercept-aamt as First-Line Treatment for Adult Patients With Lower-Risk MDS and Anemia Who May Require Transfusions](https://ascopost.com/news/august-2023/fda-approves-luspatercept-aamt-as-first-line-treatment-for-adult-patients-with-lower-risk-mds-and-anemia-who-may-require-transfusions) (2023) | ASCO Post (FDA news) | 1 | AI saw it only in search results |
| [FDA Approves New Treatment for Essential Thrombocythemia](https://www.aabb.org/news-resources/news/article/2026/09/02/fda-approves-new-treatment-for-essential-thrombocythemia) (2026) | AABB (FDA news) | 1 | AI saw it only in search results |
| [FDA approves first drug to treat serious complication of stem cell transplant](https://www.fda.gov/drugs/news-events-human-drugs/fda-approves-first-drug-treat-serious-complication-stem-cell-transplant) (2026) | FDA | 1 | AI saw it only in search results |
| [FDA approves imetelstat for low- to intermediate-1 risk myelodysplastic syndromes with transfusion-dependent anemia](https://www.fda.gov/drugs/resources-information-approved-drugs/fda-approves-imetelstat-low-intermediate-1-risk-myelodysplastic-syndromes-transfusion-dependent) (2024) | FDA | 1 | AI saw it only in search results |
| [First Line Treatment of Newly Diagnosed Transplant Eligible Multiple Myeloma Recommendations From a Canadian Consensus Guideline Consortium](https://doi.org/10.1016/j.clml.2024.10.012) (2025) | Canadian Consensus Guideline Consortium | 1 | AI read the summary |
| [Hematopoietic Cell Transplantation in the Management of Myelodysplastic Syndrome: An Evidence-Based Review from the American Society for Transplantation and Cellular Therapy Committee on Practice Guidelines](https://doi.org/10.1016/j.jtct.2022.11.014) (2023) | ASTCT | 1 | AI read the summary |
| [How do we manage hyperhemolysis syndrome](https://doi.org/10.1111/trf.17995) (2024) | Transfusion (single center) | 1 | AI read the summary |
| [International Myeloma Working Group Recommendations for the Diagnosis and Management of Solitary Plasmacytomas](https://doi.org/10.1200/jco-26-00410) (2026) | International Myeloma Working Group | 1 | AI opened the full text |
| [International evidence-based consensus diagnostic and treatment guidelines for unicentric Castleman disease.](https://doi.org/10.1182/bloodadvances.2020003334) (2020) | International Castleman working group | 1 | AI read the summary |
| [International expert consensus recommendations for the diagnosis and treatment of Langerhans cell histiocytosis in adults](https://doi.org/10.1182/blood.2021014343) (2022) | Histiocyte Society | 1 | AI opened the full text |
| [International, evidence-based consensus treatment guidelines for idiopathic multicentric Castleman disease.](https://doi.org/10.1182/blood-2018-07-862334) (2018) | Castleman Disease Collaborative Network | 1 | AI read the summary |
| [Long-Term Red-Cell Exchange in High-Risk Adults with Sickle Cell Disease.](https://doi.org/10.1056/NEJMoa2606549) (2026) | NEJM randomized trial | 1 | AI read the summary |
| [Management of iron deficiency in children, adults, and pregnant individuals: evidence-based and expert consensus recommendations](https://doi.org/10.1016/s2352-3026%2825%2900038-9) (2025) | OHSU Iron Consortium | 1 | AI read the summary |
| [Management of multiple myeloma-related renal impairment: recommendations from the International Myeloma Working Group](https://doi.org/10.1016/s1470-2045%2823%2900223-1) (2023) | IMWG | 1 | AI read the summary |
| [Molecular-Based Ecosystem to Improve Personalized Medicine in Chronic Myelomonocytic Leukemia](https://doi.org/10.1200/jco-25-02116) (2026) | J Clin Oncol study | 1 | AI read the summary |
| [NCCN Guidelines® Insights: Acute Myeloid Leukemia, Version 3.2026](https://doi.org/10.6004/jnccn.2026.0028) (2026) | NCCN | 1 | AI read the summary |
| [NCCN Guidelines® Insights: Systemic Mastocytosis, Version 3.2024](https://doi.org/10.6004/jnccn.2024.0030) (2024) | NCCN | 1 | AI read the summary |
| [Package Insert and Medication Guide - CARVYKTI](https://www.fda.gov/media/156560/download) (2025) | FDA | 1 | AI saw it only in search results |
| [Palliative Care for Patients With Cancer: ASCO Guideline Update](https://doi.org/10.1200/jco.24.00542) (2024) | ASCO | 1 | AI read the summary |
| [Pediatric Acute Lymphoblastic Leukemia, Version 2.2025, NCCN Clinical Practice Guidelines In Oncology](https://doi.org/10.6004/jnccn.2025.0006) (2025) | NCCN | 1 | AI read the summary |
| [REVUFORJ (revumenib) prescribing information](https://www.accessdata.fda.gov/drugsatfda_docs/label/2024/218944s000lbl.pdf) (2024) | FDA | 1 | AI saw it only in search results |
| [The American Venous Forum clinical practice guideline on the care of patients with upper extremity deep venous thrombosis](https://doi.org/10.1016/j.jvsv.2026.102461) (2026) | AVF | 1 | AI opened the full text |
| [The CAR-HEMATOTOX score as a prognostic model of toxicity and response in patients receiving BCMA-directed CAR-T for relapsed/refractory multiple myeloma.](https://doi.org/10.1186/s13045-023-01465-x) (2023) | J Hematol Oncol cohort study | 1 | AI read the summary |
| [The CAR-HEMATOTOX score identifies patients at high risk for hematological toxicity, infectious complications, and poor treatment outcomes following brexucabtagene autoleucel for relapsed or refractory MCL.](https://doi.org/10.1002/ajh.27056) (2023) | Am J Hematol cohort study | 1 | AI read the summary |
| [The IPTA Nashville consensus conference on post-transplant lymphoproliferative disorders after solid organ transplantation in children: IV-consensus guidelines for the management of post-transplant lymphoproliferative disorders in children and adolescents](https://doi.org/10.1111/petr.14781) (2024) | International Pediatric Transplant Association | 1 | AI read the summary |
| [The role of complement in kidney disease: conclusions from a Kidney Disease: Improving Global Outcomes (KDIGO) Controversies Conference](https://doi.org/10.1016/j.kint.2024.05.015) (2024) | KDIGO | 1 | AI read the summary |
| [The transfusion management of beta thalassemia in the United States](https://pmc.ncbi.nlm.nih.gov/articles/9292563) (2021) | Thalassemia Western Consortium | 1 | AI opened the full text |
| [Treatment of Acute Pain in Adults With Sickle Cell Disease in an Infusion Center Versus the Emergency Department : A Multicenter Prospective Cohort Study.](https://doi.org/10.7326/M20-7171) (2021) | Ann Intern Med cohort study | 1 | AI read the summary |
| [Treatment of Multiple Myeloma: ASCO Living Guideline, Version 2026.1.1](https://doi.org/10.1200/jco-26-01139) (2026) | ASCO | 1 | AI saw it only in search results |
| [Treatment of Multiple Myeloma: ASCO Living Guideline, Version 2026.1.3](https://doi.org/10.1200/jco-26-02399) (2027) | ASCO | 1 | AI saw it only in search results |
| [Use of direct oral anticoagulants in patients with obesity for treatment and prevention of venous thromboembolism: Updated communication from the ISTH SSC Subcommittee on Control of Anticoagulation](https://doi.org/10.1111/jth.15358) (2021) | ISTH | 1 | AI read the summary |
| [Use of factor concentrates for the management of perioperative bleeding: guidance from the ISTH SSC Subcommittee on Perioperative and Critical Care Thrombosis and Hemostasis](https://doi.org/10.1016/j.jtha.2026.07.030) (2026) | ISTH | 1 | AI read the summary |
| [Validation and Application of a Predictive Score of Acute Chest Syndrome.](https://doi.org/10.1056/EVIDoa2500074) (2026) | NEJM Evidence validation study | 1 | AI read the summary |
| [Waldenström Macroglobulinemia/Lymphoplasmacytic Lymphoma, Version 2.2024, NCCN Clinical Practice Guidelines in Oncology](https://doi.org/10.6004/jnccn.2024.0001) (2024) | NCCN | 1 | AI read the summary |

</details>

## Shared with other specialties

These decisions come up here too. Each is kept once, on the page of the specialty that usually makes it.

- Delay elective major surgery to treat anemia found at the preoperative visit? ([Anesthesia and pain](anesthesia-and-pain.md))
- Place a labor epidural in a patient with a low platelet count? ([Anesthesia and pain](anesthesia-and-pain.md))
- Add catheter or clot-dissolving treatment to anticoagulation for a lung clot with right heart strain? ([Cardiology](cardiology.md))
- Activate massive transfusion now, or give red cells guided by tests? ([Critical care](critical-care.md))
- Reverse a direct oral anticoagulant or stop it and support when bleeding is serious? ([Emergency medicine](emergency-medicine.md))
- Admit and give growth factor when a new drug drops the neutrophils to near zero? ([Medication safety and care transitions](medication-safety-and-care-transitions.md))
- Give a medical inpatient heparin injections to prevent clots? ([Medication safety and care transitions](medication-safety-and-care-transitions.md))
- Start an ACE inhibitor or ARB for albumin in the urine in sickle cell disease? ([Nephrology](nephrology.md))
- Give platelets or desmopressin for a brain bleed in a patient on antiplatelet drugs? ([Neurology and stroke](neurology-and-stroke.md))
- Give preventive heparin during pregnancy after a past clot or with an inherited clotting disorder? ([Obstetrics and gynecology](obstetrics-and-gynecology.md))
- Test a teenager with heavy periods for a bleeding disorder before starting hormones? ([Obstetrics and gynecology](obstetrics-and-gynecology.md))
- Can this patient with low neutrophils and fever go home on oral antibiotics? ([Oncology](oncology.md))
- Start a preventive anticoagulant in an outpatient beginning chemotherapy? ([Oncology](oncology.md))
- Use a direct oral anticoagulant or injected heparin for a new clot in someone with cancer? ([Oncology](oncology.md))
- Do the pre-sorted white cells on this smear need reclassifying before the differential is reported? ([Pathology and laboratory](pathology-and-laboratory.md))
