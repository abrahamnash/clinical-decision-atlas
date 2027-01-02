# Primary care and prevention

[← Clinic, records and messages](clinic-records-and-messages.md) · [All specialties](README.md) · [Emergency medicine →](emergency-medicine.md)

[Studies, code and data for this specialty](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/library/landscape/specialties/primary-care-and-prevention.md)

**371 decisions across 115 clinical problems.** Open a problem to see its decisions, in order of care.

■ AI acts, a clinician checks samples: 7 · ● AI recommends, the clinician decides: 266 · ▲ AI informs, the clinician decides: 98

AI might help with 348 of these. The other 23 rest on human judgment.

> **Research only. No clinician has reviewed it. Never use it for patient care.** AI wrote it. Each decision says how far it has been checked.

<details>
<summary><b>Abnormal blood count or enzymes</b> (6)</summary>

**Repeat mildly raised liver enzymes, or start a full work-up now?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* repeat within weeks / hepatitis, iron and fibrosis score tests plus ultrasound now / stop a suspected medicine and recheck / same-day hospital assessment for jaundice or raised clotting time
- *It depends on:* pattern and height of the rise, alcohol, new medicines or supplements, weight and diabetes, hepatitis risk, jaundice or raised clotting time
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACG: abnormal liver chemistries; ACR: Appropriateness Criteria for abnormal liver function tests
- *Documents:* [ACG Clinical Guideline: Evaluation of Abnormal Liver Chemistries](https://doi.org/10.1038/ajg.2016.517) (2017); [ACR Appropriateness Criteria® Abnormal Liver Function Tests](https://doi.org/10.1016/j.jacr.2023.08.023) (2023)
- <sub>`primar-068`, checked by an AI acting as a specialist</sub>

**Which tests for large red cells without anemia?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* vitamin B12, folate, thyroid and liver tests / cut alcohol or review medicines and recheck / smear and hematology referral
- *It depends on:* cell size and trend, alcohol intake, medicines such as methotrexate or metformin, diet or stomach surgery, liver and thyroid disease, other low counts
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`primar-069`, checked by an AI acting as a specialist</sub>

**Which tests first for new anemia with normal-sized red cells?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Ferritin, kidney, B12 and young red cell tests / Repeat in weeks after a recent illness / Add myeloma tests and hematology referral / Hospital today for bleeding or severe symptoms
- *It depends on:* hemoglobin level and speed of fall, bleeding or black stools, eGFR, recent illness or inflammation, other blood counts, bone pain or high calcium, pregnancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASH: diagnosis of iron deficiency; Local policy
- <sub>`primar-323`, draft</sub>

**Repeat, test further or refer for a mildly low platelet count found by chance?**

- *When:* Diagnose · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* repeat with smear within weeks / test for HIV, hepatitis C and liver disease / routine hematology referral / same-day review if falling fast or other counts abnormal
- *It depends on:* count and trend, clumping on smear, bruising or bleeding, new medicine or alcohol, liver disease or large spleen, pregnancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`primar-070`, checked by an AI acting as a specialist</sub>

**Repeat, test further or refer for a raised white cell count in a well adult?**

- *When:* Diagnose · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* repeat after a few weeks / flow cytometry for persistent lymphocytes / gene test for a chronic marrow cancer / same-day hematology call
- *It depends on:* which cell type is raised, count and trend, smoking or steroid use, recent infection, large nodes or spleen, immature cells on smear
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`primar-071`, checked by an AI acting as a specialist</sub>

**Scope the bowel early when software flags falling blood counts before anemia appears?**

- *When:* Risk and prognosis · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Ferritin and symptom review first, then decide / Colonoscopy now / Usual screening on schedule
- *It depends on:* hemoglobin and cell size trend, age, last colonoscopy or stool test, ferritin, bleeding or bowel habit change, family history, fitness for sedation
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* Local policy
- *Documents:* [Early Colorectal Cancer Detected by Machine Learning Model Using Gender, Age, and Complete…](https://doi.org/10.1007/s10620-017-4722-8) (2017)
- <sub>`primar-312`, draft</sub>

</details>

<details>
<summary><b>Acute cough</b> (5)</summary>

**Bring in today a patient who is more breathless on day five of a viral illness?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* emergency department now / same-day visit with oxygen check and exam / home oxygen checks with a call tomorrow
- *It depends on:* oxygen reading, breathless at rest or unable to finish sentences, chest pain, confusion, age and other illnesses, fever returning after improvement
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: outpatients with acute respiratory illness; Local policy
- *Documents:* [Clinical Guidance for Outpatients With Acute Respiratory Illness at Higher Risk of Severe…](https://cdc.gov/flu/hcp/clinical-guidance/testing-guidance-for-outpatient.html)
- <sub>`primar-072`, checked by an AI acting as a specialist</sub>

**Order a chest X-ray to look for pneumonia in an adult with acute cough?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* No imaging / Chest X-ray / Lung ultrasound by a trained clinician / Treat without imaging
- *It depends on:* temperature, heart rate, oxygen level, chest findings, age, immune suppression
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ATS: community-acquired pneumonia in adults; ACR: Appropriateness Criteria for acute respiratory illness
- *Documents:* [Diagnosis and Management of Community-acquired Pneumonia: An Official American Thoracic…](https://doi.org/10.1164/rccm.202507-1692st) (2026); [ACR Appropriateness Criteria® Acute Respiratory Illness in Immunocompetent Patients: 2024…](https://doi.org/10.1016/j.jacr.2025.02.014) (2025)
- <sub>`primar-001`, checked by an AI acting as a specialist</sub>

**Test for flu or COVID-19 in the clinic, treat without a test, or advise home care?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* test and treat if positive / start an antiviral without waiting / no test and home care
- *It depends on:* days since onset, high-risk condition, age or pregnancy, local virus activity, interacting medicines, breathlessness
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: outpatients with acute respiratory illness; IDSA: seasonal influenza
- *Documents:* [Clinical Guidance for Outpatients With Acute Respiratory Illness at Higher Risk of Severe…](https://cdc.gov/flu/hcp/clinical-guidance/testing-guidance-for-outpatient.html); [Guide for considering influenza testing when influenza viruses are circulating in the community](https://cdc.gov/flu/hcp/testing-methods/consider-influenza-testing.html)
- <sub>`primar-073`, checked by an AI acting as a specialist</sub>

**Give a delayed antibiotic prescription for acute bronchitis, or none?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* no antibiotic with symptom advice / delayed prescription with clear triggers / antibiotic now for suspected pneumonia or lung disease flare
- *It depends on:* age, chronic lung disease or immune suppression, vital signs and chest findings, days of cough, patient expectation, ease of return
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: outpatient antibiotic prescribing in adults; ACP/CDC: antibiotics for acute respiratory infection in adults
- <sub>`primar-074`, checked by an AI acting as a specialist</sub>

**Prescribe an inhaler for cough from acute bronchitis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* no inhaler / short trial of a reliever inhaler / breathing test for undiagnosed asthma or chronic lung disease
- *It depends on:* wheeze on exam, past asthma or repeated bronchitis, smoking, tremor or heart rhythm problems, days of cough
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACCP: acute cough due to acute bronchitis
- <sub>`primar-075`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Acute pain in the clinic</b> (1)</summary>

**Avoid or limit an opioid for acute pain when the risk of long-term use is high?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Non-opioid treatment only / Opioid for a few days with a planned check / Short opioid supply plus naloxone and safe storage
- *It depends on:* cause and expected days of severe pain, past substance use, depression or anxiety, sedative use or sleep apnea, earlier opioid use, kidney or ulcer risk with anti-inflammatories
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: prescribing opioids for pain
- *Documents:* [CDC Clinical Practice Guideline for Prescribing Opioids for Pain - United States, 2022](https://doi.org/10.15585/mmwr.rr7103a1) (2022)
- <sub>`primar-315`, draft</sub>

</details>

<details>
<summary><b>Adult vaccination</b> (11)</summary>

**Give an RSV vaccine to an adult aged 50 to 74, or wait until 75?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Give one dose now / Wait until 75 when no risk condition is present / No dose because one was given before
- *It depends on:* age, chronic heart or lung disease, diabetes with complications or severe obesity, immune suppression, nursing home residence, any earlier RSV dose
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: RSV vaccination in adults; AAFP: adult immunization schedule
- *Documents:* [Recommended Adult Immunization Schedule for ages 19 years or older, United States, 2025](https://www.cdc.gov/vaccines/hcp/imz-schedules/adult-age.html) (2025); [Changes to CDC Vaccine Recommendations in 2025 and 2026](https://www.everycrsreport.com/files/2026-12-11_IN12684_d36d9b7b3d570de4f1810db6126a6b93fa773bc3.html) (2026)
- *Also faced in:* [Public health, travel and occupational medicine](public-health-travel-and-occupational-medicine.md)
- <sub>`primar-076`, checked by an AI acting as a specialist</sub>

**Give hepatitis B vaccine to an adult of 60 or over with no listed risk?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Vaccinate / Do a three-part blood test and vaccinate the same day / Do not vaccinate unless risk appears
- *It depends on:* diabetes, dialysis or liver disease, partner or household exposure, travel plans, past vaccine or blood tests, patient's wish for protection
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: adult immunization schedule; AAFP: adult immunization schedule
- *Documents:* [Recommended Adult Immunization Schedule for ages 19 years or older, United States, 2025](https://www.cdc.gov/vaccines/hcp/imz-schedules/adult-age.html) (2025)
- <sub>`primar-077`, checked by an AI acting as a specialist</sub>

**Give the shingles vaccine before age 50 because of immune suppression?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Give now, before treatment starts / Give at the drug's quietest point / Wait until age 50 / Check chickenpox immunity first
- *It depends on:* disease or drug causing it, planned treatment start date, chickenpox or varicella vaccine history, recent shingles, pregnancy, transplant date
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: shingles vaccination in immunocompromised adults
- *Documents:* [Recommended Adult Immunization Schedule for ages 19 years or older, United States, 2025](https://www.cdc.gov/vaccines/hcp/imz-schedules/adult-age.html) (2025)
- <sub>`primar-078`, checked by an AI acting as a specialist</sub>

**Give the whooping cough booster now, although a tetanus shot was recent or the date is unknown?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Give the combined booster now / Give tetanus-diphtheria only / Wait until the 10-year date / Restart a full series when no record exists
- *It depends on:* date and type of last tetanus shot, pregnancy week, newborn at home, wound today, past severe arm swelling or nerve illness after a dose
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: tetanus, diphtheria and pertussis vaccination; AAFP: adult immunization schedule
- <sub>`primar-079`, checked by an AI acting as a specialist</sub>

**Give this season's COVID-19 vaccine to a healthy adult under 65?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Give now / Wait some months after a recent infection / Leave it this season after a talk
- *It depends on:* risk conditions, pregnancy, last dose or infection, frail person at home, past heart inflammation after a dose, state pharmacy and insurance rules
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAFP: adult immunization schedule; CDC: COVID-19 vaccination
- *Documents:* [Changes to CDC Vaccine Recommendations in 2025 and 2026](https://www.everycrsreport.com/files/2026-12-11_IN12684_d36d9b7b3d570de4f1810db6126a6b93fa773bc3.html) (2026)
- <sub>`primar-080`, checked by an AI acting as a specialist</sub>

**Offer a pneumococcal vaccine now, and which product given past doses?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Conjugate vaccine now / Complete an earlier series / No further dose
- *It depends on:* age, previous vaccine types and dates, immune status, chronic lung or heart disease, spleen function
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: pneumococcal vaccination; AAFP: adult immunization schedule
- *Documents:* [Recommended Adult Immunization Schedule for ages 19 years or older, United States, 2025](https://www.cdc.gov/vaccines/hcp/imz-schedules/adult-age.html) (2025)
- *Also faced in:* [Public health, travel and occupational medicine](public-health-travel-and-occupational-medicine.md)
- <sub>`primar-003`, checked by an AI acting as a specialist</sub>

**Offer the HPV vaccine to an adult aged 27 to 45 who was never vaccinated?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Vaccinate with a three-dose series / Do not vaccinate when new exposure is unlikely / Wait until after pregnancy
- *It depends on:* age, doses already given, new or multiple partners expected, immune suppression, pregnancy, cost and coverage
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* CDC: HPV vaccination for adults
- *Documents:* [Recommended Adult Immunization Schedule for ages 19 years or older, United States, 2025](https://www.cdc.gov/vaccines/hcp/imz-schedules/adult-age.html) (2025)
- <sub>`primar-081`, checked by an AI acting as a specialist</sub>

**Vaccinate again, or check antibodies first, when an adult has no vaccine records?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Search registries, then vaccinate / Vaccinate today without blood tests / Check antibodies for measles, chickenpox or hepatitis B first
- *It depends on:* registry or school record search, birth year and country, pregnancy plan, immune suppression, job or college deadline, chance of returning
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: general best practices for immunization
- <sub>`primar-082`, checked by an AI acting as a specialist</sub>

**Which flu vaccine to give an older adult, or one with a past reaction to a flu shot?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* High-dose or adjuvanted vaccine / Recombinant or mRNA vaccine / Standard vaccine now if nothing else is in stock / Hold and refer after a severe reaction to a flu vaccine
- *It depends on:* age 65 or over, type of past reaction, nerve illness within weeks of a flu shot, immune suppression or transplant, products in stock today
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: seasonal influenza vaccination; AAFP: adult immunization schedule
- *Documents:* [Recommended Adult Immunization Schedule for ages 19 years or older; 2025 U.S.](https://www.cdc.gov/vaccines/hcp/imz-schedules/downloads/adult/adult-combined-schedule.pdf) (2025)
- <sub>`primar-083`, checked by an AI acting as a specialist</sub>

**Which vaccines before or after losing the spleen, and when?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Give before planned surgery / Give after recovery from emergency surgery / Catch up now and supply standby antibiotics / Give only the boosters now due
- *It depends on:* planned or emergency removal, days to or since surgery, past pneumococcal and meningococcal doses, blood cancer treatment, distance from hospital, antibiotic allergy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: vaccination and altered immunocompetence; CDC: adult immunization schedule
- *Documents:* [Altered Immunocompetence (General Best Practices for Immunization)](https://cdc.gov/vaccines/hcp/imz-best-practices/altered-immunocompetence.html) (2023)
- <sub>`primar-084`, checked by an AI acting as a specialist</sub>

**Withhold a live vaccine because of immune suppression or pregnancy?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Give now / Withhold / Give before treatment starts / Use a non-live alternative
- *It depends on:* which live vaccine, suppressing drug and time since it stopped, pregnancy or HIV CD4 count, immunity on blood test, planned treatment date, exposure risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: vaccination and altered immunocompetence; CDC: adult immunization schedule
- *Documents:* [Altered Immunocompetence (General Best Practices for Immunization)](https://cdc.gov/vaccines/hcp/imz-best-practices/altered-immunocompetence.html) (2023)
- *Also faced in:* [Infectious disease](infectious-disease.md)
- <sub>`primar-002`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Aneurysm and artery screening</b> (3)</summary>

**Order a carotid scan for a neck bruit or risk factors without symptoms?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Decline the scan and treat risk factors / Order an ultrasound only if surgery would be considered / Same-day stroke assessment for recent symptoms
- *It depends on:* recent weakness, speech or one-eye vision loss, bruit, past stroke or neck radiation, fitness and wish for surgery, current statin and blood pressure control
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* USPSTF: carotid artery stenosis screening
- *Documents:* [Screening for Asymptomatic Carotid Artery Stenosis: US Preventive Services Task Force…](https://doi.org/10.1001/jama.2020.26988) (2021)
- <sub>`primar-086`, checked by an AI acting as a specialist</sub>

**Order a one-time aortic ultrasound for a man of 65 to 75 who has smoked?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Order the ultrasound / Use an existing scan instead / Do not screen when repair would not be possible / Emergency assessment for pain
- *It depends on:* lifetime smoking, close relative with an aneurysm, recent CT or ultrasound that showed the aorta, fitness for repair, life expectancy, belly or back pain
- *AI:* ● recommends. Today: early research
- *Guidance to check:* USPSTF: abdominal aortic aneurysm screening
- *Documents:* [Screening for Abdominal Aortic Aneurysm: US Preventive Services Task Force Recommendation…](https://doi.org/10.1001/jama.2019.18928) (2019)
- <sub>`primar-085`, checked by an AI acting as a specialist</sub>

**When to repeat the ultrasound for a small belly aneurysm found at screening?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat in months / Repeat in a year or longer / Refer to a vascular surgeon now / Stop checking when repair would not be offered or wanted
- *It depends on:* width now, growth since last scan, sex, smoking, fitness for repair, family history
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SVS: abdominal aortic aneurysm
- <sub>`primar-350`, draft</sub>

</details>

<details>
<summary><b>Anxiety in primary care</b> (3)</summary>

**Offer an anxiety questionnaire to an adult aged 65 or older who reports no symptoms?**

- *When:* Prevent and screen · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Screen now / Ask only if clues appear / Screen for depression alone
- *It depends on:* age, recent loss or illness, falls or new disability, sedative use, memory problems, access to treatment
- *AI:* ● recommends. Today: early research
- *Guidance to check:* USPSTF: anxiety screening in adults
- *Documents:* [Screening for Anxiety Disorders in Adults: US Preventive Services Task Force Recommendation…](https://doi.org/10.1001/jama.2023.9301) (2023)
- <sub>`primar-087`, checked by an AI acting as a specialist</sub>

**Treat a high anxiety questionnaire score as a disorder now, or look for another explanation first?**

- *When:* Diagnose · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Confirm by clinical interview then treat / Repeat the questionnaire in a few weeks / Assess first for trauma, substance use or a drug effect
- *It depends on:* score and loss of function, months of worry, recent stress or trauma, low mood or past elevated mood, alcohol or caffeine or cannabis use, new medicines
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* USPSTF: anxiety screening in adults; Anxiety Disorders Association of Canada: anxiety disorders
- *Documents:* [Screening for Anxiety Disorders in Adults: US Preventive Services Task Force Recommendation…](https://doi.org/10.1001/jama.2023.9301) (2023)
- <sub>`primar-088`, checked by an AI acting as a specialist</sub>

**Refer to mental health when anxiety has not settled on first treatment, or keep managing in clinic?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Adjust treatment in clinic / Collaborative care or electronic consult / Refer to psychiatry or a therapist
- *It depends on:* weeks of treatment, adherence, suicidal thoughts, substance use, trauma or bipolar features, work and home function
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Anxiety Disorders Association of Canada: anxiety disorders
- *Documents:* [Canadian clinical practice guidelines for the management of anxiety, posttraumatic stress and…](https://doi.org/10.1186/1471-244x-14-s1-s1) (2014)
- <sub>`primar-089`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Asthma</b> (4)</summary>

**Treat an adult's asthma attack in the clinic with home steroids, or send to emergency care?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Steroid tablets at home with review in one to two days / Observe after repeat reliever doses / Emergency department by ambulance
- *It depends on:* speech and breathing rate, oxygen level, peak flow after reliever, past intensive care stay, symptoms overnight, help at home
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* NIH: asthma management focused updates; CTS: asthma
- <sub>`primar-090`, checked by an AI acting as a specialist</sub>

**Replace an albuterol-only inhaler with a steroid-containing reliever or daily steroid in asthma?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* As-needed steroid-formoterol / As-needed steroid with albuterol / Daily inhaled steroid plus reliever / Steroid-formoterol for maintenance and relief
- *It depends on:* symptom days and night waking, attacks in the past year, albuterol canisters used, age, inhaler technique, cost and coverage
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATS: as-needed inhaled corticosteroids in asthma; VA/DoD: asthma
- *Documents:* [As-needed inhaled corticosteroids in asthma: an official American Thoracic Society Clinical…](https://doi.org/10.1093/ajrccm/aamag577) (2027); [A Synopsis of the 2025 U.S. Department of Veterans Affairs and U.S. Department of Defense…](https://doi.org/10.7326/annals-25-03080) (2026)
- <sub>`primar-052`, checked by an AI acting as a specialist</sub>

**Treat reflux, nose disease or obesity before stepping up asthma inhalers?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Treat the other condition first / Step up inhalers now / Do both together / Refer
- *It depends on:* reflux symptoms, blocked nose or polyps, body mass index, inhaler technique and missed doses, attacks in the past year, smoke or allergen exposure
- *AI:* ● recommends. Today: early research
- *Guidance to check:* VA/DoD: asthma; NIH: asthma management focused updates
- *Documents:* [A Synopsis of the 2025 U.S. Department of Veterans Affairs and U.S. Department of Defense…](https://doi.org/10.7326/annals-25-03080) (2026)
- <sub>`primar-091`, checked by an AI acting as a specialist</sub>

**Refer an adult with asthma to a specialist, or adjust treatment in the clinic?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Adjust treatment and review / Electronic consult / Refer to a specialist / Urgent referral
- *It depends on:* steroid courses and hospital stays in the past year, current step, inhaler technique, doubt about the diagnosis, work link, eosinophil count or IgE
- *AI:* ● recommends. Today: early research
- *Guidance to check:* VA/DoD: asthma; NIH: asthma management focused updates
- *Documents:* [A Synopsis of the 2025 U.S. Department of Veterans Affairs and U.S. Department of Defense…](https://doi.org/10.7326/annals-25-03080) (2026)
- <sub>`primar-092`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Atrial fibrillation</b> (2)</summary>

**Look for atrial fibrillation in an older adult who feels well?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* No screening beyond a pulse check / Single ECG in the clinic / Two-week patch monitor
- *It depends on:* age, heart failure, high blood pressure or diabetes, past stroke, irregular pulse, bleeding risk if treated, wish to act on a result
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* USPSTF: atrial fibrillation screening; ACC/AHA: atrial fibrillation
- *Documents:* [Screening for Atrial Fibrillation: US Preventive Services Task Force Recommendation Statement](https://doi.org/10.1001/jama.2021.23732) (2022); [2023 ACC/AHA/ACCP/HRS Guideline for the Diagnosis and Management of Atrial Fibrillation: A…](https://doi.org/10.1161/cir.0000000000001193) (2024)
- <sub>`primar-318`, draft</sub>

**Start a blood thinner for newly found atrial fibrillation?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Direct oral anticoagulant / Warfarin / No anticoagulant / Refer for appendage closure
- *It depends on:* stroke risk score, mechanical valve or mitral stenosis, bleeding history, kidney function, falls and frailty, patient preference
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACC/AHA: atrial fibrillation; CCS: atrial fibrillation
- *Documents:* [2023 ACC/AHA/ACCP/HRS Guideline for the Diagnosis and Management of Atrial Fibrillation: A…](https://doi.org/10.1161/cir.0000000000001193) (2024); [The 2020 Canadian Cardiovascular Society/Canadian Heart Rhythm Society Comprehensive…](https://doi.org/10.1016/j.cjca.2020.09.001) (2020)
- <sub>`primar-053`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Before-surgery visit</b> (2)</summary>

**Order blood tests, an ECG or a chest X-ray before low-risk surgery in a well adult?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* No tests / Only tests that history or drugs call for / Full panel because the surgeon asks
- *It depends on:* type of operation, exercise ability, heart or lung or kidney disease, drugs taken, bleeding history, pregnancy possible
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASA: preanesthesia evaluation; ACC/AHA: perioperative management for noncardiac surgery
- *Documents:* [2026 AHA/ACC/ACS/ASNC/HRS/SCA/SCCT/SCMR/SVM Guideline for Perioperative Cardiovascular…](https://doi.org/10.1016/j.jacc.2026.06.017) (2026)
- <sub>`primar-093`, checked by an AI acting as a specialist</sub>

**Postpone elective surgery because of high blood pressure at the clinic visit?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Go ahead and adjust tablets now / Recheck at home first / Postpone until controlled
- *It depends on:* average of repeat or home readings, symptoms, new kidney or heart damage, missed medicines, type of operation, weeks until surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: perioperative management for noncardiac surgery
- *Documents:* [2026 AHA/ACC/ACS/ASNC/HRS/SCA/SCCT/SCMR/SVM Guideline for Perioperative Cardiovascular…](https://doi.org/10.1016/j.jacc.2026.06.017) (2026)
- <sub>`primar-094`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Belly pain in the clinic</b> (2)</summary>

**Send a clinic patient with new belly pain to the emergency department tonight?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* emergency department now / same-day blood tests and scan / treat and recheck within a day
- *It depends on:* rigid or guarded belly, abnormal pulse or temperature or blood pressure, possible pregnancy, age over 65, vomiting or no gas passed, steroids or immune suppression
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: Appropriateness Criteria for acute abdominal pain; Local policy
- <sub>`primar-095`, checked by an AI acting as a specialist</sub>

**Scan, scope or treat as functional when belly pain keeps returning and first tests are normal?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* treat as functional or belly wall pain with planned reviews / ultrasound for gallstones / endoscopy / gastroenterology referral
- *It depends on:* weight loss or anemia, link with meals or bowel movements, age over 45, pain worse on tensing the belly wall, past surgery, earlier scans and opioid use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACG: irritable bowel syndrome; ACG: dyspepsia
- <sub>`primar-096`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Blood thinner clinic</b> (1)</summary>

**When to repeat the INR after this result?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Within days / In one to two weeks / In a month / Stretch to a longer gap
- *It depends on:* how far out of range, recent dose change, new drug or antibiotic, diet or illness, past stability, bleeding
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASH: anticoagulation management; CHEST: antithrombotic therapy
- <sub>`primar-356`, draft</sub>

</details>

<details>
<summary><b>Breast cancer screening</b> (4)</summary>

**Keep going with mammograms after age 74 in a woman in good health?**

- *When:* Prevent and screen · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Continue every two years / Stop and examine only new symptoms / Stop now and review if health or wishes change
- *It depends on:* life expectancy over 10 years, past biopsies or breast cancer, last mammogram, fitness for treatment, distress from recalls, her wishes
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* USPSTF: breast cancer screening; ACS: breast cancer screening
- *Documents:* [Screening for Breast Cancer: US Preventive Services Task Force Recommendation Statement](https://doi.org/10.1001/jama.2024.5534) (2024)
- <sub>`primar-097`, checked by an AI acting as a specialist</sub>

**Start mammograms at 40, and repeat every year or every two years?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Every two years from 40 / Every year from 40 / Start at 45 yearly, then every two years / Wait, by informed choice, and review the date
- *It depends on:* age, close relative with breast or ovarian cancer, Black race or Ashkenazi ancestry, breast density, past chest radiation or biopsy, view on false alarms
- *AI:* ● recommends. Today: early research
- *Guidance to check:* USPSTF: breast cancer screening; ACS: breast cancer screening
- *Documents:* [Screening for Breast Cancer: US Preventive Services Task Force Recommendation Statement](https://doi.org/10.1001/jama.2024.5534) (2024)
- <sub>`primar-098`, checked by an AI acting as a specialist</sub>

**Who chases a woman called back for more breast pictures who has not come?**

- *When:* Prevent and screen · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Imaging center calls again / Clinic nurse phones and books / Clinician speaks to her directly / Certified letter and recorded refusal
- *It depends on:* level of concern in the report, days since the callback, phone and language details, cost or transport barrier, reminders already tried, next step booked elsewhere
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: mammography callback and follow-up
- <sub>`primar-349`, draft</sub>

**Judge a woman's breast cancer risk as high enough to offer MRI or genetic counseling?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Standard mammography / Genetic counseling, then testing if advised / Yearly breast MRI plus mammography / Refer to high-risk clinic, including risk-lowering drugs
- *It depends on:* family history, known gene variant, breast density, previous biopsy, chest radiation, risk model estimate
- *AI:* ● recommends. Today: authorized product, such as Clairity Breast
- *Guidance to check:* USPSTF: BRCA-related cancer risk assessment; ACR: breast cancer screening in women at higher-than-average risk
- *Documents:* [Risk Assessment, Genetic Counseling, and Genetic Testing for BRCA-Related Cancer: US…](https://doi.org/10.1001/jama.2019.10987) (2019)
- <sub>`primar-054`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Breast symptom</b> (5)</summary>

**Image and refer, test hormones or reassure for nipple discharge?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Reassure and stop squeezing / Diagnostic mammogram and ultrasound, then surgeon / Prolactin, thyroid and pregnancy tests with a drug review
- *It depends on:* one duct or both sides, spontaneous or only when squeezed, blood-stained or clear, age and sex, lump, pregnancy or drugs that raise prolactin
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: evaluation of nipple discharge
- *Documents:* [ACR Appropriateness Criteria® Evaluation of Nipple Discharge: 2022 Update](https://doi.org/10.1016/j.jacr.2022.09.020) (2022)
- <sub>`primar-099`, checked by an AI acting as a specialist</sub>

**Order imaging for a man with a breast lump or swelling?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Drug and hormone review without imaging for typical breast tissue growth / Mammogram, with ultrasound if needed / Urgent breast clinic referral
- *It depends on:* lump off-center or under the nipple, one side or both, nipple discharge or skin change, age, drugs such as spironolactone, family gene variant
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: symptomatic male breast
- *Documents:* [Patient-Friendly Summary of the ACR Appropriateness Criteria®: Evaluation of the Symptomatic…](https://doi.org/10.1016/j.jacr.2024.04.020) (2024)
- <sub>`primar-100`, checked by an AI acting as a specialist</sub>

**Which first imaging test for a new breast lump?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Ultrasound first / Diagnostic mammogram plus ultrasound / Short recheck after a period in a very young woman with a soft, changing lump
- *It depends on:* age under 30 or over 40, pregnancy or breastfeeding, family history or gene variant, time since last mammogram, skin or nipple change, previous breast cancer
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: palpable breast masses; ACR: breast imaging during lactation
- *Documents:* [ACR Appropriateness Criteria® Palpable Breast Masses: 2022 Update](https://doi.org/10.1016/j.jacr.2023.02.013) (2023); [ACR Appropriateness Criteria® Breast Imaging During Lactation](https://doi.org/10.1016/j.jacr.2026.03.002) (2026)
- <sub>`primar-101`, checked by an AI acting as a specialist</sub>

**Refer a woman with a worrying breast lump when mammogram and ultrasound are clear?**

- *When:* Diagnose · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Refer now for a breast surgeon's exam and biopsy / Repeat the targeted scan / Re-examine in weeks when the lump feels benign
- *It depends on:* lump hard or fixed, growth over weeks, skin dimpling or armpit node, dense breasts, age and family history, whether the scan targeted the lump
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: palpable breast masses
- *Documents:* [ACR Appropriateness Criteria® Palpable Breast Masses: 2022 Update](https://doi.org/10.1016/j.jacr.2023.02.013) (2023)
- <sub>`primar-102`, checked by an AI acting as a specialist</sub>

**Treat a red, swollen breast as infection, or look for abscess or inflammatory cancer?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Milk-flow care and antibiotic if bacterial, with review in days / Ultrasound now and drain an abscess / Urgent mammogram, ultrasound and skin biopsy / Hospital for spreading infection or sepsis
- *It depends on:* breastfeeding, fever and how unwell, days since onset, orange-peel skin, response to antibiotic, soft fluctuant lump
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ABM: mastitis; NCCN: breast cancer
- *Documents:* [Academy of Breastfeeding Medicine Clinical Protocol #36: The Mastitis Spectrum, Revised 2022](https://doi.org/10.1089/bfm.2022.29207.kbm) (2022); [American Society of Breast Surgeons, Society of Breast Imaging, and College of American…](https://doi.org/10.1001/jamasurg.2026.0613) (2026)
- *Also faced in:* [Oncology](oncology.md)
- <sub>`primar-103`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Cardiovascular prevention</b> (1)</summary>

**Stop daily aspirin in an older adult who has never had a heart attack or stroke?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop / Continue / Clarify the indication with cardiology
- *It depends on:* age, bleeding history, reason it was started, stents or vascular disease, other blood thinners
- *AI:* ● recommends. Today: early research
- *Guidance to check:* USPSTF: aspirin use to prevent cardiovascular disease; ACC/AHA: primary prevention of cardiovascular disease
- *Documents:* [Antiplatelet Therapy in the Management of Atherosclerotic Cardiovascular Disease: 2026 ACC…](https://doi.org/10.1016/j.jacc.2026.05.037) (2026)
- <sub>`primar-005`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Cervical cancer screening</b> (1)</summary>

**Which cervical screening test and interval for an average-risk patient aged 21 to 65?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Clinician-collected HPV test every 5 years / Self-collected HPV test at a shorter interval / Smear every 3 years / HPV test plus smear every 5 years
- *It depends on:* age, past HPV and smear results, HPV vaccination, immune suppression or HIV, hysterectomy with cervix removed, willingness for a pelvic exam
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACS: cervical cancer screening; USPSTF: cervical cancer screening
- *Documents:* [Self-collected vaginal specimens for human papillomavirus testing and guidance on screening…](https://doi.org/10.3322/caac.70041) (2026); [ACOG updates cervical cancer screening guidance to include self-collection option (news report)](https://www.healio.com/news/womens-health-ob-gyn/20260424/acog-updates-cervical-cancer-screening-guidance-to-include-selfcollection-option) (2026); [New Cervical Cancer Screening Guidelines Strengthen Women's Preventive Health](https://www.hrsa.gov/es/node/30495) (2026)
- *Also faced in:* [Obstetrics and gynecology](obstetrics-and-gynecology.md)
- <sub>`primar-104`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Change in bowel habit</b> (2)</summary>

**Order a scope for blood on the paper in an adult under 45, or treat as hemorrhoids first?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* examine, treat and recheck in weeks / flexible sigmoidoscopy / full colonoscopy
- *It depends on:* exam findings, blood on paper or mixed with stool, bowel habit change, iron deficiency, family history of colorectal cancer, bleeding after treatment
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCRS: management of hemorrhoids
- <sub>`primar-105`, checked by an AI acting as a specialist</sub>

**Which first tests for loose stools lasting over four weeks in an adult under 45?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* stool inflammation test plus celiac blood test / stool infection tests / stop a suspected medicine and review / colonoscopy
- *It depends on:* blood in stool, waking at night to go, weight loss, family history of bowel disease, travel or recent antibiotics, metformin or other new medicine
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGA: laboratory evaluation of functional diarrhea; ACG: irritable bowel syndrome
- *Documents:* [AGA Clinical Practice Guidelines on the Laboratory Evaluation of Functional Diarrhea and…](https://doi.org/10.1053/j.gastro.2019.07.004) (2019)
- <sub>`primar-106`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Chest pain</b> (1)</summary>

**Send a clinic patient with new chest pain to the emergency department by ambulance?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Ambulance to emergency department / Outpatient cardiac testing / Treat a non-cardiac cause
- *It depends on:* pain character and timing, ECG, vital signs, vascular risk factors, exertional pattern, chest wall tenderness
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACC/AHA: evaluation and diagnosis of chest pain
- *Documents:* [2021 AHA/ACC/ASE/CHEST/SAEM/SCCT/SCMR Guideline for the Evaluation and Diagnosis of Chest…](https://doi.org/10.1161/cir.0000000000001029) (2021)
- <sub>`primar-006`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Child ADHD</b> (1)</summary>

**Start a stimulant for a school-age child with ADHD, or behavior therapy first?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Parent training in behavior management / Stimulant with behavior support / Non-stimulant drug / Refer
- *It depends on:* age, rating scales from home and school, heart history, tics or anxiety, sleep, family preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: ADHD in children and adolescents
- *Documents:* [Clinical Practice Guideline for the Diagnosis, Evaluation, and Treatment of…](https://doi.org/10.1542/peds.2019-2528) (2019)
- <sub>`primar-055`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Child development</b> (1)</summary>

**Refer a toddler with a positive autism screen for evaluation, or rescreen?**

- *When:* Diagnose · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Refer for evaluation plus early intervention / Follow-up interview and rescreen / Routine surveillance
- *It depends on:* screen score, follow-up interview result, parent concern, language milestones, loss of skills, sibling with autism
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AAP: identification of children with autism spectrum disorder
- *Documents:* [Identification, Evaluation, and Management of Children With Autism Spectrum Disorder](https://doi.org/10.1542/peds.2019-3447) (2020)
- <sub>`primar-056`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Child ear infection</b> (1)</summary>

**Watch and wait instead of giving antibiotics to a child with acute ear infection?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Observe with follow-up / Observe with a safety-net prescription / Antibiotics now
- *It depends on:* age, one or both ears, ear discharge, fever, severity of pain, reliable follow-up
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: acute otitis media; CDC: outpatient antibiotic prescribing in children
- *Documents:* [The diagnosis and management of acute otitis media](https://doi.org/10.1542/peds.2012-3488) (2013)
- <sub>`primar-007`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Child maltreatment</b> (1)</summary>

**Report suspected abuse when a young child has unexplained bruising?**

- *When:* Triage · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Report to child protection and send for hospital evaluation today / Call a child abuse specialist now for advice / Record as accidental when site and story fit
- *It depends on:* age and mobility, bruise location and pattern, explanation given, previous injuries, other children at home, state or provincial law
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AAP: evaluation of suspected child physical abuse
- *Documents:* [The evaluation of suspected child physical abuse](https://doi.org/10.1542/peds.2015-0356) (2015)
- <sub>`primar-057`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Child vaccination</b> (1)</summary>

**Which catch-up vaccines does a child who is behind schedule need at this visit?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Give all due vaccines today / Staged catch-up plan / Defer a vaccine for a contraindication / Check the registry or blood immunity first
- *It depends on:* age, vaccine record, minimum intervals, immune status, previous reaction, which schedule the state or province follows
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: child and adolescent immunization schedule; CDC: catch-up immunization schedule
- *Documents:* [Recommended Childhood and Adolescent Immunization Schedule: United States, 2026: Policy…](https://doi.org/10.1542/peds.2025-075754) (2026)
- <sub>`primar-058`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Child well visit concerns</b> (4)</summary>

**Use an anxiety questionnaire for a school-age child at a routine visit, or wait for signs?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Screen now / Ask open questions only / Assess fully because signs are already present
- *It depends on:* age 8 or older, school absence, stomach aches or headaches, parent concern, family history, access to therapy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* USPSTF: anxiety screening in children and adolescents
- *Documents:* [Screening for Anxiety in Children and Adolescents: US Preventive Services Task Force…](https://doi.org/10.1001/jama.2022.16936) (2022)
- <sub>`primar-107`, checked by an AI acting as a specialist</sub>

**Order tests for a young child who is gaining weight poorly, or add calories and recheck first?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Add calories with feeding support and recheck / Tests aimed at a suspected cause / Admit for observed feeding
- *It depends on:* weight and length trend, feeding history, vomiting or loose stools, development, birth history, food access and home stress
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP/NASPGHAN: faltering weight
- *Documents:* [Clinical Practice Guideline for Diagnosis and Management of Faltering Weight](https://doi.org/10.1542/peds.2025-075764) (2026)
- <sub>`primar-108`, checked by an AI acting as a specialist</sub>

**Refer a preschool child who fails or cannot finish a vision check, or repeat it?**

- *When:* Diagnose · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Repeat within months / Refer to an eye specialist / Urgent referral for a white pupil or new eye turn
- *It depends on:* age, one or both eyes affected, eye turn or white pupil, cooperation, family history of lazy eye, screening method
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AAP: visual system assessment in children; USPSTF: vision screening in young children
- <sub>`primar-109`, checked by an AI acting as a specialist</sub>

**Refer a child aged 6 or older with obesity to an intensive program, or counsel in clinic?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Intensive behavior program / Clinic counseling with frequent visits / Program plus medicine or surgery review from the teenage years
- *It depends on:* body mass index for age, blood pressure and glucose, family readiness, travel and cost, weight stigma or disordered eating, age for medicine or surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* USPSTF: high body mass index in children; AAP: childhood obesity
- *Documents:* [Interventions for High Body Mass Index in Children and Adolescents: US Preventive Services…](https://doi.org/10.1001/jama.2024.11146) (2024)
- <sub>`primar-110`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Chronic kidney disease</b> (5)</summary>

**Repeat the kidney tests before labeling new kidney disease, or act on one result now?**

- *When:* Diagnose · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat within two weeks / Repeat in three months with urine albumin / Add a cystatin C test / Same-day assessment
- *It depends on:* size of the eGFR fall from earlier results, urine albumin, recent illness or dehydration, pain relievers or other new drugs, potassium, trouble passing urine
- *AI:* ● recommends. Today: early research
- *Guidance to check:* VA/DoD: chronic kidney disease; NKF: chronic kidney disease evaluation and management
- *Documents:* [2025 U.S. Department of Veterans Affairs and U.S. Department of Defense Clinical Practice…](https://doi.org/10.7326/annals-25-03499) (2026)
- <sub>`primar-111`, checked by an AI acting as a specialist</sub>

**Start an ACE inhibitor and an SGLT2 inhibitor together or one at a time for urine albumin?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* ACE inhibitor or angiotensin receptor blocker first / SGLT2 inhibitor first / Both together with early blood tests
- *It depends on:* urine albumin level, eGFR and potassium, blood pressure, diabetes and its type, diuretic use, genital infection or ketoacidosis history
- *AI:* ● recommends. Today: early research
- *Guidance to check:* VA/DoD: chronic kidney disease; ADA: Standards of Care in Diabetes
- *Documents:* [2025 U.S. Department of Veterans Affairs and U.S. Department of Defense Clinical Practice…](https://doi.org/10.7326/annals-25-03499) (2026)
- <sub>`primar-112`, checked by an AI acting as a specialist</sub>

**Which pain reliever for arthritis or back pain in a patient with kidney disease?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Acetaminophen or skin-applied anti-inflammatory / Short oral anti-inflammatory course with blood tests / Duloxetine for lasting pain / Exercise therapy or injection
- *It depends on:* eGFR, ACE inhibitor and diuretic use, heart failure, stomach bleed history, liver disease, site and length of pain
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NKF: chronic kidney disease evaluation and management; ACR: osteoarthritis of the hand, hip and knee
- *Documents:* [2019 American College of Rheumatology/Arthritis Foundation Guideline for the Management of…](https://doi.org/10.1002/art.41142) (2020)
- <sub>`primar-113`, checked by an AI acting as a specialist</sub>

**Pause the ACE inhibitor and diuretic during vomiting or diarrhea at home?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Pause and restart when eating again / Continue / Same-day blood tests / Emergency department
- *It depends on:* days of illness, able to drink or not, blood pressure and dizziness, eGFR, heart failure, urine output
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NKF: chronic kidney disease evaluation and management; ADA: Standards of Care in Diabetes
- <sub>`primar-114`, checked by an AI acting as a specialist</sub>

**Refer to nephrology now, or keep managing in primary care?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Primary care follow-up / Electronic consult / Routine referral / Urgent referral
- *It depends on:* eGFR and rate of fall, urine albumin, blood in urine, potassium, kidney failure risk score, resistant hypertension
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* VA/DoD: chronic kidney disease; NKF: chronic kidney disease evaluation and management
- *Documents:* [2025 U.S. Department of Veterans Affairs and U.S. Department of Defense Clinical Practice…](https://doi.org/10.7326/annals-25-03499) (2026)
- *Also faced in:* [Nephrology](nephrology.md)
- <sub>`primar-008`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Chronic pain</b> (5)</summary>

**Start an opioid trial for chronic noncancer pain when other treatments have not helped enough?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue non-opioid and non-drug care / Time-limited trial with goals and naloxone / Buprenorphine for pain / Refer to a pain program
- *It depends on:* treatments tried, pain and function goals, substance use history, sedative use or sleep apnea, depression, pregnancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: prescribing opioids for pain; VA/DoD: opioids in chronic pain
- *Documents:* [CDC Clinical Practice Guideline for Prescribing Opioids for Pain - United States, 2022](https://doi.org/10.15585/mmwr.rr7103a1) (2022); [VA/DoD Clinical Practice Guideline for the Use of Opioids in the Management of Chronic Pain](https://www.healthquality.va.gov/guidelines/Pain/cot/VADoDOpioidsCPG.pdf) (2022); [FDA is requiring opioid pain medicine manufacturers to update prescribing information…](https://www.fda.gov/drugs/drug-safety-communications/fda-requiring-opioid-pain-medicine-manufacturers-update-prescribing-information-regarding-long-term) (2025)
- *Also faced in:* [Anesthesia and pain](anesthesia-and-pain.md)
- <sub>`primar-115`, checked by an AI acting as a specialist</sub>

**Which first plan for widespread pain that has lasted over three months?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Graded exercise with pain education / Add cognitive behavioral therapy / Add a non-opioid medicine / Test for another disease first
- *It depends on:* sleep and fatigue, joint swelling or weakness, inflammation and thyroid tests, mood or trauma, activity level, past treatments
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: prescribing opioids for pain; Canadian Pain Society: fibromyalgia
- *Documents:* [CDC Clinical Practice Guideline for Prescribing Opioids for Pain - United States, 2022](https://doi.org/10.15585/mmwr.rr7103a1) (2022)
- <sub>`primar-116`, checked by an AI acting as a specialist</sub>

**Act on a urine drug test that shows an unexpected drug or no prescribed opioid?**

- *When:* Monitor · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Confirm with a specific lab test / Talk it through and adjust the plan / Assess for opioid use disorder and offer treatment
- *It depends on:* test type and its blind spots, last dose taken, other medicines and foods, prescription monitoring data, behavior and function, overdose risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: prescribing opioids for pain; ASAM: drug testing in addiction medicine
- *Documents:* [CDC Clinical Practice Guideline for Prescribing Opioids for Pain - United States, 2022](https://doi.org/10.15585/mmwr.rr7103a1) (2022); [VA/DoD Clinical Practice Guideline for the Use of Opioids in the Management of Chronic Pain](https://www.healthquality.va.gov/guidelines/Pain/cot/VADoDOpioidsCPG.pdf) (2022)
- *Also faced in:* [Anesthesia and pain](anesthesia-and-pain.md)
- <sub>`primar-117`, checked by an AI acting as a specialist</sub>

**Offer naloxone to a patient on a stable long-term opioid who feels no need for it?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Prescribe with household teaching / Explain nonprescription supply / Discuss again at the next visit
- *It depends on:* daily dose, sedative or alcohol use, sleep apnea, past overdose, kidney function and age, others at home including children
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* CDC: prescribing opioids for pain; FDA: opioid analgesic labels
- *Documents:* [CDC Clinical Practice Guideline for Prescribing Opioids for Pain - United States, 2022](https://doi.org/10.15585/mmwr.rr7103a1) (2022)
- <sub>`primar-118`, checked by an AI acting as a specialist</sub>

**Taper long-term opioids, or keep the current dose?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue with naloxone and closer review / Slow agreed taper with naloxone / Switch to buprenorphine
- *It depends on:* pain and function, daily dose, sedative use, overdose or misuse signs, pregnancy, patient agreement
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: prescribing opioids for pain; VA/DoD: opioids in chronic pain
- *Documents:* [CDC Clinical Practice Guideline for Prescribing Opioids for Pain - United States, 2022](https://doi.org/10.15585/mmwr.rr7103a1) (2022)
- <sub>`primar-009`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Clinic closure</b> (1)</summary>

**Which booked patients still need care today when the clinic must close suddenly?**

- *When:* Hand over and follow up · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Move to another site today / Phone or video today / Rebook within the week / Rebook routinely
- *It depends on:* reason for the visit, drug or injection due, fresh symptoms, wound or test check, phone contact works, other site open
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`primar-371`, draft</sub>

</details>

<details>
<summary><b>Clinic emergency</b> (1)</summary>

**Call 911, start treatment or move the patient first when someone collapses in the clinic?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start resuscitation while another person calls 911 / Call 911 and give first treatment where the patient lies / Move to a treatment room and assess
- *It depends on:* responsive and breathing, pulse, staff present, defibrillator and drugs on site, likely cause, safe space around the patient
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AHA: basic life support; AAFP: office emergencies
- <sub>`primar-336`, draft</sub>

</details>

<details>
<summary><b>Clinical trial offer</b> (1)</summary>

**Tell a clinic patient about a trial that seems to match the record?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Refer to the trial team with consent / Give information and decide later / Stay with usual care
- *It depends on:* fit with the entry rules, control on present treatment, other illnesses and drugs, treatment that would have to stop, travel and time, interest in research
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`primar-326`, draft</sub>

</details>

<details>
<summary><b>Colorectal cancer screening</b> (7)</summary>

**Offer a blood test for colon cancer to someone who declines stool tests and colonoscopy?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Offer the approved blood test / Address the barrier and offer a mailed stool test again / No screening, and ask again next visit
- *It depends on:* reason for declining, age 45 or over and average risk, willingness to have colonoscopy after a positive result, symptoms, insurance cover, past screening
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACS: colorectal cancer screening
- *Documents:* [Colorectal cancer screening: An update to the American Cancer Society guideline, 2026](https://doi.org/10.3322/caac.70083) (2026); [AGA Clinical Practice Update on Current Role of Blood Tests for Colorectal Cancer Screening:…](https://doi.org/10.1016/j.cgh.2025.04.003) (2025)
- *Also faced in:* [Gastroenterology and liver](gastroenterology-and-liver.md)
- <sub>`primar-119`, checked by an AI acting as a specialist</sub>

**Offer colonoscopy or a stool test for average-risk colorectal cancer screening?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Colonoscopy / Stool blood, DNA or RNA test / CT colonography or sigmoidoscopy / Blood-based DNA test if these are declined
- *It depends on:* age, family history, previous polyps, bowel symptoms, bleeding or sedation risk, readiness for colonoscopy after a positive test
- *AI:* ● recommends. Today: early research
- *Guidance to check:* USPSTF: colorectal cancer screening; ACS: colorectal cancer screening
- *Documents:* [Screening for Colorectal Cancer: US Preventive Services Task Force Recommendation Statement](https://doi.org/10.1001/jama.2021.6238) (2021); [Colorectal cancer screening: An update to the American Cancer Society guideline, 2026](https://doi.org/10.3322/caac.70083) (2026)
- *Also faced in:* [Gastroenterology and liver](gastroenterology-and-liver.md)
- <sub>`primar-010`, checked by an AI acting as a specialist</sub>

**Start colonoscopy before age 45 because a relative had colon cancer or advanced polyps?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Colonoscopy at 40 or 10 years before the relative's age / Genetic counseling plus earlier colonoscopy / Usual start at 45 / Investigate symptoms now
- *It depends on:* relative's age at diagnosis, number of close relatives, polyp type, known family gene variant, uterine cancer in the family, bleeding or bowel change
- *AI:* ● recommends. Today: early research
- *Guidance to check:* US Multi-Society Task Force: colorectal cancer screening and family history
- *Documents:* [AGA Clinical Practice Update on Risk Stratification for Colorectal Cancer Screening and…](https://doi.org/10.1053/j.gastro.2023.06.033) (2023)
- *Also faced in:* [Gastroenterology and liver](gastroenterology-and-liver.md)
- <sub>`primar-120`, checked by an AI acting as a specialist</sub>

**What next for a patient who never sent back the stool test kit?**

- *When:* Prevent and screen · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Send a new kit / Phone with help to do it / Offer another test at the next visit / Stop reminders this cycle
- *It depends on:* reminders already sent, address and language correct, past screening, family history, age and health, reason given
- *AI:* ■ acts. Today: early research
- *Guidance to check:* CDC: colorectal cancer screening outreach; ACS: colorectal cancer screening
- <sub>`primar-347`, draft</sub>

**Who gets colonoscopy first among patients waiting after a positive stool test?**

- *When:* Choose tests · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Next open slot / Within the usual target time / Visit first to settle health or medicines
- *It depends on:* stool blood level if reported, bleeding or anemia, days since the positive test, family history, last colonoscopy, fitness for bowel prep
- *AI:* ● recommends. Today: early research
- *Guidance to check:* USMSTF: colorectal cancer screening follow-up
- <sub>`primar-348`, draft</sub>

**Repeat colonoscopy for a positive stool test when the last one was recent and clear?**

- *When:* Diagnose · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat colonoscopy now / Review the last report and repeat only if quality was poor / Return to the usual interval without more tests
- *It depends on:* months since last colonoscopy, how complete and clean it was, polyps removed, type of stool test, iron deficiency or bleeding, fitness for sedation
- *AI:* ● recommends. Today: early research
- *Guidance to check:* US Multi-Society Task Force: colorectal cancer screening
- <sub>`primar-121`, checked by an AI acting as a specialist</sub>

**Escalate when a positive stool test has not been followed by colonoscopy?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Expedite colonoscopy / Address barriers and rebook / Document informed refusal
- *It depends on:* weeks since the result, stool test type, reason for delay, fitness for colonoscopy, recent colonoscopy, new symptoms
- *AI:* ● recommends. Today: early research
- *Guidance to check:* US Multi-Society Task Force: colorectal cancer screening; USPSTF: colorectal cancer screening
- *Documents:* [Colorectal cancer screening: An update to the American Cancer Society guideline, 2026](https://doi.org/10.3322/caac.70083) (2026)
- <sub>`primar-011`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Contraception in the clinic</b> (6)</summary>

**Prescribe contraception to a teenager who asks that parents not be told?**

- *When:* Prevent and screen · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Prescribe confidentially / Help the teenager involve a parent, then prescribe / Send to a confidential family planning clinic / Report suspected abuse and still give care
- *It depends on:* age, state or provincial consent law, insurance statement sent home, partner's age and any pressure, medical risk with estrogen, chance a parent could be involved
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAP: contraception for adolescents; ACOG: confidentiality in adolescent health care
- *Documents:* [Confidentiality in the Care of Adolescents: Policy Statement](https://doi.org/10.1542/peds.2024-066326) (2024)
- <sub>`primar-122`, checked by an AI acting as a specialist</sub>

**Prescribe the combined pill by phone or portal without a clinic blood pressure reading?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Prescribe after a home or pharmacy reading / Offer a progestin-only or over-the-counter pill meanwhile / Book a visit before prescribing
- *It depends on:* recent blood pressure from home or pharmacy, age and smoking, migraine with aura, past clot, weeks since birth, access to a clinic
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: contraceptive practice recommendations; CDC: medical eligibility for contraceptive use
- *Documents:* [U.S. Selected Practice Recommendations for Contraceptive Use, 2024](https://doi.org/10.15585/mmwr.rr7303a1) (2024); [U.S. Medical Eligibility Criteria for Contraceptive Use, 2024](https://www.cdc.gov/mmwr/volumes/73/rr/rr7304a1.htm) (2024)
- <sub>`primar-123`, checked by an AI acting as a specialist</sub>

**Start a new contraceptive today, or wait for the next period?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start today with backup and a later pregnancy test / Give emergency contraception, then start with backup / Bridge with another method until pregnancy is excluded / Wait for the next period
- *It depends on:* date of last period, unprotected sex since then, blood pressure, migraine with aura or past clot, method wanted, emergency pill in the past 5 days
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: contraceptive practice recommendations
- *Documents:* [U.S. Selected Practice Recommendations for Contraceptive Use, 2024](https://doi.org/10.15585/mmwr.rr7303a1) (2024)
- <sub>`primar-124`, checked by an AI acting as a specialist</sub>

**Add backup or switch from the pill when starting tirzepatide or an antiseizure drug?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Add a barrier method for the start and dose increases / Switch to an intrauterine device or injection / Choose a non-interacting drug / Keep the pill unchanged
- *It depends on:* which new drug, whether it speeds hormone breakdown, dose-raising schedule, vomiting or diarrhea, lamotrigine use, other methods acceptable
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: tirzepatide label; CDC: medical eligibility for contraceptive use
- *Documents:* [Pharmacologic treatment of obesity in adults: Standards of care in overweight and obesity](https://doi.org/10.1136/bmjdrc-2025-005729) (2026)
- *Also faced in:* [Nutrition and obesity medicine](nutrition-and-obesity-medicine.md)
- <sub>`primar-125`, checked by an AI acting as a specialist</sub>

**Reassure, treat or change method for irregular bleeding on hormonal contraception?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Reassure and continue / Short course of medicine to settle bleeding / Test for pregnancy, infection or another cause / Change method
- *It depends on:* method and months of use, missed doses, pregnancy test, infection risk or pain, new interacting drug, how much the bleeding bothers her
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: contraceptive practice recommendations
- *Documents:* [U.S. Selected Practice Recommendations for Contraceptive Use, 2024](https://doi.org/10.15585/mmwr.rr7303a1) (2024)
- <sub>`primar-126`, checked by an AI acting as a specialist</sub>

**Stop contraception around age 50, or continue until menopause is clear?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue the same method / Switch from estrogen to a progestin-only or copper method / Stop once periods have been absent long enough without hormones / Continue to the mid-50s, then stop
- *It depends on:* age, months since last natural period, method that hides periods, smoking or blood pressure, heavy bleeding control, hormone therapy planned
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: contraceptive practice recommendations; ACOG: contraception
- *Documents:* [U.S. Selected Practice Recommendations for Contraceptive Use, 2024](https://doi.org/10.15585/mmwr.rr7303a1) (2024)
- <sub>`primar-127`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>COPD in primary care</b> (4)</summary>

**Order spirometry for a person who smokes and has a lasting cough or breathlessness?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Spirometry with bronchodilator / Chest X-ray plus spirometry / Wait until the infection clears then test / No spirometry when symptom-free
- *It depends on:* symptoms or none, pack-years and other dust or smoke exposure, age, recent chest infection, past asthma, warning signs such as weight loss or blood
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* USPSTF: chronic obstructive pulmonary disease screening; CTS: chronic obstructive pulmonary disease
- <sub>`primar-128`, checked by an AI acting as a specialist</sub>

**Trust this clinic breathing test, or repeat it before making a diagnosis?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Accept and report / Coach and repeat today / Rebook without the inhaler / Send to a lung function lab
- *It depends on:* number of good blows, how alike they are, cough during the test, inhaler taken that morning, machine check done, fits the symptoms
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ATS: spirometry standards
- <sub>`primar-367`, draft</sub>

**Start one or two long-acting inhalers for newly confirmed COPD?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* One long-acting bronchodilator / Two bronchodilators in one inhaler / Triple inhaler with steroid / Short-acting inhaler only
- *It depends on:* breathlessness score, flares in the past year, blood eosinophil count, any asthma history, ability to use the device, cost
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CTS: chronic obstructive pulmonary disease; VA/DoD: chronic obstructive pulmonary disease
- *Documents:* [Implementing the 2023 Canadian Thoracic Society guideline on pharmacotherapy in patients with…](https://doi.org/10.46747/cfp.7210610) (2026); [2026 REPORT Global Strategy for the Diagnosis, Management, and Prevention of (COPD; title cut…](https://goldcopd.org/wp-content/uploads/2026/01/GOLD-REPORT-2026-v1.3-8Dec2025_WMV2.pdf) (2026)
- *Also faced in:* [Pulmonology and sleep](pulmonology-and-sleep.md)
- <sub>`primar-129`, checked by an AI acting as a specialist</sub>

**Give a standby pack of steroids and antibiotics to a patient with repeated COPD flares?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Written plan plus standby pack / Written plan and same-day call or visit / No standby medicines
- *It depends on:* flares and hospital stays in the past year, understanding of the action plan, home support, diabetes, heart rhythm risk or drug interactions, access to same-day care
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CTS: chronic obstructive pulmonary disease; VA/DoD: chronic obstructive pulmonary disease
- <sub>`primar-130`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Depression</b> (7)</summary>

**Give every adult a depression questionnaire, or ask only when clues appear?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Questionnaire for all adults / Ask about mood when clues appear / Full assessment because symptoms are present
- *It depends on:* time since last screen, pregnancy or recent birth, chronic illness or loss, past depression, follow-up care in place, which country's guidance applies
- *AI:* ● recommends. Today: early research
- *Guidance to check:* USPSTF: depression and suicide risk screening; CTFPHC: depression screening in adults
- *Documents:* [Screening for Depression and Suicide Risk in Adults: US Preventive Services Task Force…](https://doi.org/10.1001/jama.2023.9297) (2023)
- *Also faced in:* [Psychiatry and addiction](psychiatry-and-addiction.md)
- <sub>`primar-131`, checked by an AI acting as a specialist</sub>

**Allow a patient with suicidal thoughts to go home with a safety plan?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home with safety plan, locked-away means and early contact / Same-day psychiatric or mobile crisis review / Emergency department
- *It depends on:* intent and plan, past attempts, access to firearms or pills, support at home, intoxication, psychosis
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* VA/DoD: suicide risk assessment and management
- *Documents:* [Clinical Practice Guideline for Assessment and Management of Patients at Risk for Suicide:…](https://www.healthquality.va.gov/guidelines/MH/srb/VADoD-CPG-Suicide-Risk-Provider-Summary-2024_Final_508.pdf) (2024)
- <sub>`primar-012`, checked by an AI acting as a specialist</sub>

**Rule out bipolar disorder before starting an antidepressant?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Start antidepressant / Structured mania screen / Refer to psychiatry
- *It depends on:* past elevated mood, family history, age at onset, response to past antidepressants, substance use
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* VA/DoD: major depressive disorder; USPSTF: depression and suicide risk screening
- <sub>`primar-013`, checked by an AI acting as a specialist</sub>

**Enroll a patient with depression in collaborative care, treat alone or refer to psychiatry?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Collaborative care in the clinic / Usual care by the clinician / Refer to psychiatry
- *It depends on:* severity and suicidal thoughts, past treatment failures, chronic illness, bipolar or psychotic features, care manager available, coverage
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CANMAT: major depressive disorder; VA/DoD: major depressive disorder
- *Documents:* [Canadian Network for Mood and Anxiety Treatments (CANMAT) 2023 Update on Clinical Guidelines…](https://doi.org/10.1177/07067437241245384) (2024)
- <sub>`primar-132`, checked by an AI acting as a specialist</sub>

**Treat mild depression now, or offer support and recheck in a few weeks?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Active monitoring with an early recheck / Talking therapy or supervised exercise / Antidepressant
- *It depends on:* symptom score and duration, suicidal thoughts, past episodes, work and home function, pregnancy or recent birth, patient preference
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* CANMAT: major depressive disorder; VA/DoD: major depressive disorder
- *Documents:* [Canadian Network for Mood and Anxiety Treatments (CANMAT) 2023 Update on Clinical Guidelines…](https://doi.org/10.1177/07067437241245384) (2024)
- <sub>`primar-133`, checked by an AI acting as a specialist</sub>

**Raise the dose, switch or add treatment when an antidepressant has not worked?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Continue and recheck soon / Raise the dose / Switch antidepressant / Add psychotherapy or a second drug
- *It depends on:* symptom score change, weeks on current dose, adherence, side effects, bipolar features or alcohol use, patient preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* VA/DoD: major depressive disorder; CANMAT: major depressive disorder
- *Documents:* [Canadian Network for Mood and Anxiety Treatments (CANMAT) 2023 Update on Clinical Guidelines…](https://doi.org/10.1177/07067437241245384) (2024)
- <sub>`primar-059`, checked by an AI acting as a specialist</sub>

**How soon, and by whom, to check a patient who has just started an antidepressant?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Nurse call within a week / Clinician visit within two weeks / Questionnaire by portal in a month / Mental health team contact now
- *It depends on:* suicidal thoughts, past attempt, age under 25, severity score, lives alone, side effects last time
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: antidepressant boxed warning; VA/DoD: major depressive disorder
- <sub>`primar-358`, draft</sub>

</details>

<details>
<summary><b>Dizziness in the clinic</b> (3)</summary>

**Send a clinic patient with new dizziness to the emergency department, or assess here?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* emergency department now / bedside eye movement and position tests here / treat a clear benign cause with review in days
- *It depends on:* constant or in brief spells, unable to walk unaided, new headache or neck pain, double vision or slurred speech, faint or chest symptoms, stroke risk factors
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SAEM: acute dizziness and vertigo; ACR: Appropriateness Criteria for dizziness and ataxia
- *Documents:* [Guidelines for reasonable and appropriate care in the emergency department 3 (GRACE-3): Acute…](https://doi.org/10.1111/acem.14728) (2023); [ACR Appropriateness Criteria® Dizziness and Ataxia: 2023 Update](https://doi.org/10.1016/j.jacr.2024.02.018) (2024)
- <sub>`primar-134`, checked by an AI acting as a specialist</sub>

**Stop meclizine or a similar tablet in a patient still dizzy after a few days?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* stop and treat the cause with a maneuver or balance therapy / keep a few tablets for severe attacks only / continue daily
- *It depends on:* vertigo type and bedside position test, days used, falls, age, sedation or confusion, urinary retention or glaucoma
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO-HNS: benign paroxysmal positional vertigo; AGS: Beers Criteria
- *Documents:* [Clinical Practice Guideline: Benign Paroxysmal Positional Vertigo (Update)](https://doi.org/10.1177/0194599816689667) (2017)
- <sub>`primar-135`, checked by an AI acting as a specialist</sub>

**Which first change for lightheadedness on standing with a proven pressure drop?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* lower, stop or retime a medicine / add fluids, salt and compression / test for bleeding, heart or nerve disease / add a pressure-raising drug
- *It depends on:* size of the drop and pulse response, water tablets or prostate drugs, bleeding or anemia, Parkinson disease or diabetes, heart failure, high pressure lying down
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA: orthostatic hypotension in adults with hypertension; ACC/AHA: syncope
- <sub>`primar-136`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Ear wax</b> (1)</summary>

**Soften, flush, suction or leave wax that blocks the ear?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Leave alone / Drops first and recheck / Flush in clinic / Refer for suction
- *It depends on:* ear pain or discharge, hole in the eardrum or ear tubes, past ear surgery, hearing aid, diabetes or weak immunity, can sit still
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO-HNS: cerumen impaction
- *Documents:* [Clinical Practice Guideline (Update): Earwax (Cerumen Impaction)](https://doi.org/10.1177/0194599816671491) (2017)
- <sub>`primar-363`, draft</sub>

</details>

<details>
<summary><b>Exercise and diet advice</b> (1)</summary>

**Order a heart test before an inactive adult starts hard exercise?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Start gently and build up without tests / Clinical review with ECG first / Exercise stress test / Stop exercise and send for urgent review
- *It depends on:* chest pain, fainting or breathlessness on effort, known heart or kidney disease or diabetes, age and usual activity, planned intensity, sudden death in the family
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACSM: exercise screening; USPSTF: cardiovascular screening with ECG
- <sub>`primar-137`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Fainting</b> (1)</summary>

**Send a clinic patient who has just fainted to the emergency department, or assess here?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Emergency department now / ECG and standing blood pressure here, then reassure / Urgent cardiology visit
- *It depends on:* fainting on exertion or lying down, ECG, known heart disease, sudden death in the family, blood loss or pregnancy, injury, warning signs such as nausea and standing
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA/HRS: syncope
- *Documents:* [2017 ACC/AHA/HRS Guideline for the Evaluation and Management of Patients With Syncope:…](https://doi.org/10.1161/cir.0000000000000498) (2017)
- <sub>`primar-321`, draft</sub>

</details>

<details>
<summary><b>Falls, hearing and vision screening</b> (3)</summary>

**Order an eye exam for an older adult who reports no vision problem?**

- *When:* Prevent and screen · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Refer for a full eye exam / Read an eye chart in the clinic / No test unless a concern appears
- *It depends on:* last eye exam, diabetes or glaucoma risk, falls or car crashes, trouble reading labels, memory loss that hides symptoms, insurance cover
- *AI:* ■ acts. Today: early research
- *Guidance to check:* USPSTF: visual acuity screening in older adults; AAO: comprehensive adult eye evaluation
- *Documents:* [Screening for Impaired Visual Acuity in Older Adults: US Preventive Services Task Force…](https://doi.org/10.1001/jama.2022.7015) (2022)
- <sub>`primar-138`, checked by an AI acting as a specialist</sub>

**Test hearing in an older adult who reports no hearing trouble?**

- *When:* Prevent and screen · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* No test unless a concern appears / Single question or whispered voice test in clinic / Handheld or app hearing check / Refer for a full hearing test
- *It depends on:* age, family or caregiver concern, memory loss or low mood, noise exposure, trouble on the phone or in groups, willingness to use a hearing aid
- *AI:* ■ acts. Today: early research
- *Guidance to check:* USPSTF: hearing loss screening in older adults
- *Documents:* [Screening for Hearing Loss in Older Adults: US Preventive Services Task Force Recommendation…](https://doi.org/10.1001/jama.2021.2566) (2021)
- *Also faced in:* [Geriatrics and palliative care](geriatrics-and-palliative-care.md)
- <sub>`primar-139`, checked by an AI acting as a specialist</sub>

**Which fall prevention step for an adult of 65 or over who has fallen or feels unsteady?**

- *When:* Prevent and screen · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Exercise program for balance and strength / Exercise plus tailored review of medicines, vision, feet and home / Work-up for fainting or a new nerve problem / Advice only when risk is low
- *It depends on:* falls in the past year and injury, walking and balance test, sedating or blood pressure drugs, standing blood pressure, vision and foot problems, home hazards
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* USPSTF: falls prevention in older adults; CDC: older adult fall prevention
- *Documents:* [Interventions to Prevent Falls in Community-Dwelling Older Adults: US Preventive Services Task…](https://doi.org/10.1001/jama.2024.8481) (2024)
- <sub>`primar-140`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Fitness forms and leave</b> (4)</summary>

**Sign a medical exemption from a school vaccine when a parent asks?**

- *When:* Prevent and screen · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Sign for a true contraindication, time-limited / Decline and discuss the concerns / Allergy or immunology review first
- *It depends on:* vaccine and past reaction, immune status, true contraindication, state or provincial exemption law, local outbreak, parent's reason
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: immunization exemptions; CDC: vaccine contraindications and precautions
- *Documents:* [Medical vs Nonmedical Immunization Exemptions for Child Care and School Attendance: Policy…](https://doi.org/10.1542/peds.2025-072714) (2025)
- <sub>`primar-141`, checked by an AI acting as a specialist</sub>

**Certify time off work, suggest lighter duties, or decline a sick note?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Lighter duties or a graded return / Full time off with an end date / Decline and explain / Refer to occupational health
- *It depends on:* diagnosis and expected recovery, job tasks and safety risk, exam findings, infection risk to others, past absence, employer's options
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ACOEM: return to work and stay at work; Canadian Medical Association: return to work
- <sub>`primar-142`, checked by an AI acting as a specialist</sub>

**Sign a driver's medical form after a faint, seizure or severe low glucose?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Certify fit / Temporarily unfit with a review date / Specialist or on-road assessment first / Report to the agency
- *It depends on:* cause found and treated, time since the event, warning signs, commercial license, glucose-lowering drugs, state or provincial rule
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Canadian Medical Association: fitness to drive; FMCSA: commercial driver medical standards
- *Documents:* [Canadian Cardiovascular Society 2023 Guidelines on the Fitness to Drive](https://doi.org/10.1016/j.cjca.2023.09.033) (2024); [Medical Examiner's Handbook 2024 Edition](https://www.fmcsa.dot.gov/sites/fmcsa.dot.gov/files/2024-01/Medical%20Examiner%27s%20Handbook%202024%20Edition_0.pdf) (2024)
- <sub>`primar-143`, checked by an AI acting as a specialist</sub>

**Support a disability claim when the exam does not match the reported limits?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Report only documented facts / Refer for functional or specialist assessment / State that the limits cannot be supported
- *It depends on:* treating relationship, tests and exam findings, daily function, mental illness or fluctuating disease, treatment tried, form's exact question
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* Social Security Administration: disability evaluation; Local policy
- <sub>`primar-144`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Follow-up after hospital</b> (1)</summary>

**See a patient within days of leaving hospital, or within two weeks?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Visit within a week / Visit within two weeks / Nurse call now, then decide / Home visit
- *It depends on:* reason for the stay, length of stay, readmission risk score, medicine changes, help at home, tests or wounds to check
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* CMS: transitional care management; AHRQ: readmission prevention
- <sub>`primar-343`, draft</sub>

</details>

<details>
<summary><b>Headache</b> (4)</summary>

**Investigate urgently for a dangerous cause of new headache?**

- *When:* Triage · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* No tests / Urgent brain imaging / Inflammatory markers plus steroids / Emergency department
- *It depends on:* sudden onset, age over 50 with scalp or jaw pain, neurological signs, fever, cancer or immune suppression, pregnancy or recent birth
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: Appropriateness Criteria for headache; ACEP: acute headache
- *Documents:* [ACR Appropriateness Criteria® Headache: 2022 Update](https://doi.org/10.1016/j.jacr.2023.02.018) (2023)
- <sub>`primar-014`, checked by an AI acting as a specialist</sub>

**Send a pregnant clinic patient with a new or changed headache to hospital today?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* hospital today / same-day blood pressure, urine and blood tests here / treat as known migraine with early review
- *It depends on:* weeks of pregnancy or days since birth, blood pressure, vision change or upper belly pain, sudden onset or nerve signs, likeness to past migraine, clot history
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: headaches in pregnancy and postpartum; ACOG: gestational hypertension and preeclampsia
- *Documents:* [Gestational Hypertension and Preeclampsia: ACOG Practice Bulletin, Number 222](https://doi.org/10.1097/aog.0000000000003891) (2020)
- <sub>`primar-145`, checked by an AI acting as a specialist</sub>

**Which first preventive drug for frequent migraine started in primary care?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* beta-blocker or candesartan / amitriptyline or venlafaxine / topiramate with reliable contraception / CGRP-targeting drug
- *It depends on:* headache days per month, blood pressure and asthma, pregnancy plans, depression or poor sleep, weight and kidney stones, coverage and past drugs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACP: episodic migraine prevention; AAN/AHS: migraine prevention in adults
- *Documents:* [Prevention of Episodic Migraine Headache Using Pharmacologic Treatments in Outpatient…](https://doi.org/10.7326/annals-24-01052) (2025); [Pharmacologic Treatment for Migraine Prevention in Adults Practice Guideline Recommendations:…](https://doi.org/10.1111/head.70199) (2026); [2023 U.S. Department of Veterans Affairs and U.S. Department of Defense Clinical Practice…](https://doi.org/10.7326/annals-24-00551) (2024)
- <sub>`primar-146`, checked by an AI acting as a specialist</sub>

**Treat near-daily headache from frequent painkillers in the clinic, or refer for supervised withdrawal?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* limit painkiller days and start a preventive here / start a preventive first and cut painkillers later / refer for supervised withdrawal
- *It depends on:* days per month and drug type, opioid or butalbital use, underlying headache type, low mood or anxiety, earlier failed attempts, pregnancy plans
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAN/AHS: migraine prevention in adults; VA/DoD: headache
- *Documents:* [Pharmacologic Treatment for Migraine Prevention in Adults Practice Guideline Recommendations:…](https://doi.org/10.1111/head.70199) (2026)
- <sub>`primar-147`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Heart failure in primary care</b> (5)</summary>

**Send worsening heart failure from the clinic to hospital, or treat as an outpatient?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Higher tablet dose and review within days / Outpatient diuretic by vein or under the skin / Emergency department now
- *It depends on:* oxygen level, blood pressure, breathlessness at rest, creatinine and potassium, chest pain or fast rhythm, support at home
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: heart failure; ACC: worsening heart failure in outpatients
- <sub>`primar-148`, checked by an AI acting as a specialist</sub>

**Order a natriuretic peptide test, an echocardiogram or both for new breathlessness on exertion?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Natriuretic peptide first / Echocardiogram whatever the blood test / Both together / Treat another cause first
- *It depends on:* swelling or breathlessness lying flat, obesity, atrial fibrillation, past heart attack, age and kidney function, lung disease
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACC/AHA: heart failure; ACC: heart failure with preserved ejection fraction
- *Documents:* [The 2026 American College of Cardiology Expert Consensus Decision Pathway for Heart Failure…](https://doi.org/10.1053/j.jvca.2026.08.160) (2027)
- <sub>`primar-149`, checked by an AI acting as a specialist</sub>

**Is heart failure risk high enough to test an adult with diabetes or hypertension who feels well?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Natriuretic peptide, then echocardiogram if raised / Echocardiogram now / Treat risk factors without testing
- *It depends on:* 10-year heart failure risk estimate, years with diabetes, urine albumin and eGFR, blood pressure control, obesity, atrial fibrillation
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ADA: Standards of Care in Diabetes; ACC/AHA: heart failure
- *Documents:* [The American Diabetes Association Releases the Standards of Care in Diabetes-2027](https://diabetes.org/newsroom/press-releases/american-diabetes-association-releases-standards-care-diabetes-2027) (2026); [Development and Validation of the American Heart Association's PREVENT Equations](https://doi.org/10.1161/CIRCULATIONAHA.123.067626) (2024)
- *Also faced in:* [Cardiology](cardiology.md)
- <sub>`primar-313`, draft</sub>

**Start heart failure drugs in the clinic while waiting for the echocardiogram?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Loop diuretic only / Loop diuretic plus SGLT2 inhibitor / No drug until the echocardiogram / Same-day hospital assessment
- *It depends on:* degree of fluid overload, natriuretic peptide level, blood pressure, eGFR and potassium, past ejection fraction, type 1 diabetes or past ketoacidosis, weeks to the test
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: heart failure
- <sub>`primar-150`, checked by an AI acting as a specialist</sub>

**Change the diuretic by phone when a heart failure patient reports weight gain?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Extra diuretic with recheck in days / Same-day clinic visit / Emergency department / No change and repeat the weight
- *It depends on:* kilograms gained and over how many days, breathlessness at rest, home blood pressure, last creatinine and potassium, missed tablets or salty food, new anti-inflammatory drug
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: heart failure
- <sub>`primar-151`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Heart murmur</b> (1)</summary>

**Order an echocardiogram for a newly heard murmur?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Reassure / Echocardiogram / Urgent cardiology review / Blood cultures and hospital assessment for suspected valve infection
- *It depends on:* timing and loudness, breathlessness or fainting, age, fever, pregnancy, known valve disease
- *AI:* ▲ informs. Today: authorized product, such as Eko Murmur Analysis Software
- *Guidance to check:* ACC/AHA: valvular heart disease; ASE: appropriate use of echocardiography
- *Documents:* [2020 ACC/AHA Guideline for the Management of Patients With Valvular Heart Disease](https://www.ahajournals.org/doi/10.1161/CIR.0000000000000923) (2021)
- <sub>`primar-015`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Hepatitis B and C screening</b> (2)</summary>

**Test every adult once for hepatitis B, or only those at risk?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Three-part blood test once, whatever the risk / Test only if a risk factor is present / Test and give the first vaccine dose the same day / Repeat tests while risk goes on
- *It depends on:* previous hepatitis B test, vaccine record, birth country of patient and parents, injection drug use or partner risk, HIV or hepatitis C, planned immune-suppressing drug
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: hepatitis B screening and testing; USPSTF: hepatitis B screening
- *Documents:* [Screening and Testing for Hepatitis B Virus Infection: CDC Recommendations - United States,…](https://doi.org/10.15585/mmwr.rr7201a1) (2023); [Screening for Hepatitis B Virus Infection in Adolescents and Adults: US Preventive Services…](https://doi.org/10.1001/jama.2020.22980) (2020)
- <sub>`primar-152`, checked by an AI acting as a specialist</sub>

**What next for a positive hepatitis C antibody with no virus found?**

- *When:* Diagnose · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Record as cleared and stop antibody testing / Repeat the virus test in a few months / Retest the virus yearly while risk goes on / Check for liver scarring after past treatment
- *It depends on:* exposure in the past 6 months, ongoing injection drug use, past treatment, immune suppression or dialysis, liver enzymes, how the sample was handled
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: hepatitis C testing; AASLD/IDSA: hepatitis C testing
- *Documents:* [Clinical Screening and Diagnosis for Hepatitis C](https://www.cdc.gov/hepatitis/hcv/labtesting.htm); [Hepatitis C Guidance 2023 Update: AASLD-IDSA Recommendations for Testing, Managing, and…](https://doi.org/10.1093/cid/ciad319) (2023)
- <sub>`primar-153`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>High cholesterol</b> (10)</summary>

**Order a coronary calcium scan when cardiovascular risk leaves the statin decision unclear?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* No scan and start statin / No scan and defer statin / Calcium scan then decide
- *It depends on:* 10-year risk estimate, age, family history, lipoprotein(a), patient reluctance, diabetes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: dyslipidemia management; USPSTF: cardiovascular risk with nontraditional factors
- *Documents:* [2026 ACC/AHA multisociety Guideline on the Management of Dyslipidemia](https://www.jacc.org/doi/full/10.1016/j.jacc.2025.11.016) (2026); [2026 ACC/AHA/AACVPR/ABC/ACPM/ADA/AGS/APhA/ASPC/NLA/PCNA Guideline on the Management of…](https://doi.org/10.1161/cir.0000000000001423) (2026)
- *Also faced in:* [Cardiology](cardiology.md)
- <sub>`primar-016`, checked by an AI acting as a specialist</sub>

**Measure lipoprotein(a) once in an adult having a cholesterol test?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Test once now / Test only with family history or unclear risk / No test because full treatment is already planned
- *It depends on:* early heart disease in the family, 10-year risk estimate, LDL level, past heart attack or stroke, any earlier result, whether treatment would change
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: dyslipidemia management; NLA: lipoprotein(a)
- *Documents:* [2026 ACC/AHA multisociety Guideline on the Management of Dyslipidemia](https://www.jacc.org/doi/full/10.1016/j.jacc.2025.11.016) (2026)
- <sub>`primar-324`, draft</sub>

**Accept a supplement instead of a statin when the patient prefers it?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Explain and offer a low-dose statin / Offer a non-statin drug / Agree a time-limited diet trial with retest / Respect refusal and revisit
- *It depends on:* 10-year cardiovascular risk estimate, LDL level, reason for refusing, past side effects, product chosen such as red yeast rice, liver disease or interacting drugs
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ACC/AHA: dyslipidemia management
- *Documents:* [2026 ACC/AHA multisociety Guideline on the Management of Dyslipidemia](https://www.jacc.org/doi/full/10.1016/j.jacc.2025.11.016) (2026)
- <sub>`primar-154`, checked by an AI acting as a specialist</sub>

**Give a moderate or high-strength statin to an adult with diabetes?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Moderate-strength statin / High-strength statin / Statin plus ezetimibe / No statin yet
- *It depends on:* age, years with diabetes, urine albumin or eGFR, eye or nerve damage, other risk factors, past statin side effects
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACC/AHA: dyslipidemia management; ADA: Standards of Care in Diabetes
- *Documents:* [2026 ACC/AHA multisociety Guideline on the Management of Dyslipidemia](https://www.jacc.org/doi/full/10.1016/j.jacc.2025.11.016) (2026); [The American Diabetes Association Releases the Standards of Care in Diabetes-2027](https://diabetes.org/newsroom/press-releases/american-diabetes-association-releases-standards-care-diabetes-2027) (2026)
- <sub>`primar-155`, checked by an AI acting as a specialist</sub>

**Start a statin for primary prevention in an adult aged 40 to 75?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start statin / Lifestyle and reassess / Further risk testing
- *It depends on:* 10-year cardiovascular risk estimate, LDL level, diabetes, lipoprotein(a), family history, patient preference
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* USPSTF: statin use for primary prevention; ACC/AHA: dyslipidemia management
- *Documents:* [2026 ACC/AHA multisociety Guideline on the Management of Dyslipidemia](https://www.jacc.org/doi/full/10.1016/j.jacc.2025.11.016) (2026)
- <sub>`primar-017`, checked by an AI acting as a specialist</sub>

**Start a statin in an adult under 40 with a very high LDL cholesterol?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start a statin now / Lifestyle change and recheck / Treat a secondary cause first / Statin plus genetic testing
- *It depends on:* LDL level on repeat, family history of early heart disease, tendon lumps, thyroid or kidney or drug cause, pregnancy plans, 30-year risk estimate
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACC/AHA: dyslipidemia management; NLA: familial hypercholesterolemia
- *Documents:* [2026 ACC/AHA multisociety Guideline on the Management of Dyslipidemia](https://www.jacc.org/doi/full/10.1016/j.jacc.2025.11.016) (2026)
- <sub>`primar-156`, checked by an AI acting as a specialist</sub>

**Start a statin in an adult with HIV whose estimated cardiovascular risk is low to moderate?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Pitavastatin / Another statin that fits the HIV drugs / Change the HIV drug then start / No statin and reassess
- *It depends on:* age, 10-year risk estimate, HIV drugs that interact, diabetes, liver disease, pill burden
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* NIH: statin therapy in people with HIV; ACC/AHA: dyslipidemia management
- *Documents:* [2026 ACC/AHA multisociety Guideline on the Management of Dyslipidemia](https://www.jacc.org/doi/full/10.1016/j.jacc.2025.11.016) (2026)
- <sub>`primar-157`, checked by an AI acting as a specialist</sub>

**Start or continue a statin for primary prevention after age 75?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start a statin / Continue the current statin / Stop the statin
- *It depends on:* life expectancy, frailty, current tolerance, coronary calcium score, pill burden, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* USPSTF: statin use for primary prevention; ACC/AHA: dyslipidemia management
- *Documents:* [2026 ACC/AHA multisociety Guideline on the Management of Dyslipidemia](https://www.jacc.org/doi/full/10.1016/j.jacc.2025.11.016) (2026)
- <sub>`primar-018`, checked by an AI acting as a specialist</sub>

**Recheck LDL cholesterol weeks after starting a statin, or only yearly?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Recheck in 4 to 12 weeks / Recheck yearly / No repeat test
- *It depends on:* baseline LDL, statin strength, goal for this risk level, missed doses, side effects, diabetes or past heart attack
- *AI:* ■ acts. Today: early research
- *Guidance to check:* ACC/AHA: dyslipidemia management; VA/DoD: dyslipidemia
- *Documents:* [2026 ACC/AHA multisociety Guideline on the Management of Dyslipidemia](https://www.jacc.org/doi/full/10.1016/j.jacc.2025.11.016) (2026)
- <sub>`primar-158`, checked by an AI acting as a specialist</sub>

**Stop, switch or rechallenge the statin when a patient reports muscle pain?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue / Pause then rechallenge / Switch statin or lower dose / Change to a non-statin
- *It depends on:* symptom timing and pattern, creatine kinase level, interacting drugs, thyroid function, baseline cardiovascular risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: dyslipidemia management; VA/DoD: dyslipidemia
- *Documents:* [2026 ACC/AHA multisociety Guideline on the Management of Dyslipidemia](https://www.jacc.org/doi/full/10.1016/j.jacc.2025.11.016) (2026)
- *Also faced in:* [Cardiology](cardiology.md)
- <sub>`primar-019`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>High-need patient</b> (1)</summary>

**Enroll a patient in care management because a score predicts a hospital stay?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Nurse-led care management / Fix one clear gap in usual care / Home-based primary care / No added program and review later
- *It depends on:* hospital and emergency visits in the past year, number and severity of long-term illnesses, missed medicines, memory or mood problem, housing and help at home, whether the score predicts illness or only cost
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* CMS: chronic care management; AAFP: risk-stratified care management
- *Documents:* [Health Care Hotspotting - A Randomized, Controlled Trial](https://doi.org/10.1056/NEJMsa1906848) (2020); [Dissecting racial bias in an algorithm used to manage the health of populations](https://doi.org/10.1126/science.aax2342) (2019)
- <sub>`primar-311`, draft</sub>

</details>

<details>
<summary><b>HIV prevention</b> (1)</summary>

**Offer preventive HIV medicine, and as tablets or a long-acting injection?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Daily or on-demand tablets / Injection every 2 or 6 months / Post-exposure course first / No drug now, with repeat testing
- *It depends on:* HIV test result and recent flu-like illness, exposure in the past 72 hours, partner HIV status, injection drug use or recent infection, kidney function and hepatitis B, adherence
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* USPSTF: HIV pre-exposure prophylaxis; CDC: HIV pre-exposure prophylaxis
- *Documents:* [Preexposure Prophylaxis to Prevent Acquisition of HIV: US Preventive Services Task Force…](https://doi.org/10.1001/jama.2023.14461) (2023)
- <sub>`primar-020`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Home nursing and equipment</b> (1)</summary>

**Certify a patient for home nursing or therapy under Medicare rules?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Certify with a dated plan / Send to outpatient therapy / Arrange personal care or community services instead
- *It depends on:* ability to leave home, skilled need, recent visit on record, skilled care goal: improve or maintain function or slow decline, caregiver at home, other programs available
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CMS: home health services
- <sub>`primar-331`, draft</sub>

</details>

<details>
<summary><b>Hypertension</b> (20)</summary>

**Confirm a raised clinic blood pressure with home or 24-hour readings before diagnosing?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Diagnose now / Home monitoring / 24-hour ambulatory monitoring / Repeat in clinic
- *It depends on:* clinic reading level, repeat readings, symptoms, signs of organ damage, access to a validated cuff
- *AI:* ● recommends. Today: early research
- *Guidance to check:* USPSTF: hypertension screening in adults; ACC/AHA: high blood pressure in adults
- *Documents:* [2025 AHA/ACC/AANP/AAPA/ABC/ACCP/ACPM/AGS/AMA/ASPC/NMA/PCNA/SGIM Guideline for the Prevention,…](https://doi.org/10.1016/j.jacc.2025.05.007) (2025); [The 2025 AHA/ACC Hypertension Guidelines: Key Updates, Historical Context, and Clinical…](https://doi.org/10.1007/s11886-026-02413-0) (2026)
- <sub>`primar-021`, checked by an AI acting as a specialist</sub>

**Send a patient with severely high blood pressure in clinic to the emergency department?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Emergency department now / Adjust tablets and recheck within days / Restart missed medicines
- *It depends on:* blood pressure on repeat, chest pain or breathlessness, neurological symptoms, pregnancy or recent birth, vision change, missed medicines
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: high blood pressure in adults; ACEP: asymptomatic elevated blood pressure
- *Documents:* [The 2025 AHA/ACC Hypertension Guidelines: Key Updates, Historical Context, and Clinical…](https://doi.org/10.1007/s11886-026-02413-0) (2026)
- <sub>`primar-022`, checked by an AI acting as a specialist</sub>

**Test for primary aldosteronism or another secondary cause of hypertension?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* No testing / Aldosterone and renin blood test / Wider secondary work-up / Refer
- *It depends on:* resistant or stage 2 hypertension, potassium level, age at onset, sleep apnea, adrenal nodule, family history of early hypertension or stroke
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Endocrine Society: primary aldosteronism; ACC/AHA: high blood pressure in adults
- *Documents:* [The 2025 AHA/ACC Hypertension Guidelines: Key Updates, Historical Context, and Clinical…](https://doi.org/10.1007/s11886-026-02413-0) (2026); [2025 AHA/ACC/AANP/AAPA/ABC/ACCP/ACPM/AGS/AMA/ASPC/NMA/PCNA/SGIM Guideline for the Prevention,…](https://doi.org/10.1161/cir.0000000000001356) (2025)
- *Also faced in:* [Cardiology](cardiology.md), [Endocrinology and diabetes](endocrinology-and-diabetes.md)
- <sub>`primar-023`, checked by an AI acting as a specialist</sub>

**Treat, monitor or leave alone when clinic and home blood pressures disagree?**

- *When:* Diagnose · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* No drug and yearly home readings / 24-hour monitoring / Start or raise treatment
- *It depends on:* which reading is higher, number of home readings, cuff accuracy, organ damage or urine albumin, cardiovascular risk estimate, current treatment
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: high blood pressure in adults; Hypertension Canada: hypertension in adults
- *Documents:* [2025 AHA/ACC/AANP/AAPA/ABC/ACCP/ACPM/AGS/AMA/ASPC/NMA/PCNA/SGIM Guideline for the Prevention,…](https://doi.org/10.1016/j.jacc.2025.05.007) (2025); [The 2025 AHA/ACC Hypertension Guidelines: Key Updates, Historical Context, and Clinical…](https://doi.org/10.1007/s11886-026-02413-0) (2026)
- <sub>`primar-159`, checked by an AI acting as a specialist</sub>

**Act on this high clinic reading, or repeat it with better technique first?**

- *When:* Diagnose · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Act on it as it stands / Rest and repeat with the right cuff / Average several readings taken alone / Arrange home readings
- *It depends on:* cuff size for the arm, rested and seated, talking or full bladder, recent caffeine or smoking, past readings, symptoms
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA: blood pressure measurement
- <sub>`primar-346`, draft</sub>

**Aim for systolic pressure under 120 rather than under 130 in an adult at high cardiovascular risk?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Aim under 130 / Aim under 120 with closer blood tests / Accept a higher goal
- *It depends on:* 10-year cardiovascular risk estimate, standing blood pressure, falls or fainting, kidney function, how the pressure is measured, number of drugs and side effects
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACC/AHA: high blood pressure in adults; Hypertension Canada: hypertension in adults
- *Documents:* [The 2025 AHA/ACC Hypertension Guidelines: Key Updates, Historical Context, and Clinical…](https://doi.org/10.1007/s11886-026-02413-0) (2026)
- <sub>`primar-160`, checked by an AI acting as a specialist</sub>

**Start tablets now for stage 1 hypertension, or try lifestyle change first?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Lifestyle change and recheck in 3 to 6 months / Start one drug alongside lifestyle change
- *It depends on:* past heart disease or stroke, 10-year cardiovascular risk estimate, diabetes, kidney disease, average blood pressure, patient preference
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACC/AHA: high blood pressure in adults; VA/DoD: hypertension
- *Documents:* [The 2025 AHA/ACC Hypertension Guidelines: Key Updates, Historical Context, and Clinical…](https://doi.org/10.1007/s11886-026-02413-0) (2026); [2025 AHA/ACC/AANP/AAPA/ABC/ACCP/ACPM/AGS/AMA/ASPC/NMA/PCNA/SGIM Guideline for the Prevention,…](https://doi.org/10.1161/cir.0000000000001356) (2025)
- *Also faced in:* [Cardiology](cardiology.md)
- <sub>`primar-024`, checked by an AI acting as a specialist</sub>

**Start two blood pressure drugs in one combination pill rather than a single drug?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* One drug / Two-drug combination pill / Two separate pills
- *It depends on:* starting blood pressure, frailty, history of fainting, kidney function, pregnancy potential, pill burden
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: high blood pressure in adults; Hypertension Canada: hypertension in adults
- *Documents:* [The 2025 AHA/ACC Hypertension Guidelines: Key Updates, Historical Context, and Clinical…](https://doi.org/10.1007/s11886-026-02413-0) (2026)
- <sub>`primar-025`, checked by an AI acting as a specialist</sub>

**Switch an ACE inhibitor before trying for pregnancy, or at the first positive test?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Switch now to labetalol or nifedipine / Continue and stop at the first positive test / Stop and monitor without a drug / Refer for preconception advice
- *It depends on:* time frame for pregnancy, contraception, urine albumin or heart reason for the drug, blood pressure level, cycle regularity and early testing, past preeclampsia
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: chronic hypertension in pregnancy; ACC/AHA: high blood pressure in adults
- *Documents:* [ACOG Practice Bulletin No. 203: Chronic Hypertension in Pregnancy](https://doi.org/10.1097/aog.0000000000003020) (2019); [The 2025 AHA/ACC Hypertension Guidelines: Key Updates, Historical Context, and Clinical…](https://doi.org/10.1007/s11886-026-02413-0) (2026)
- <sub>`primar-161`, checked by an AI acting as a specialist</sub>

**Which drug class first for high blood pressure?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* ACE inhibitor or angiotensin receptor blocker / Long-acting calcium channel blocker / Thiazide-type diuretic / Beta blocker for a heart reason
- *It depends on:* kidney disease or urine albumin, pregnancy potential, gout or low sodium, ankle swelling, heart disease or heart failure, past drug reactions
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: high blood pressure in adults; Hypertension Canada: hypertension in adults
- *Documents:* [The 2025 AHA/ACC Hypertension Guidelines: Key Updates, Historical Context, and Clinical…](https://doi.org/10.1007/s11886-026-02413-0) (2026)
- <sub>`primar-162`, checked by an AI acting as a specialist</sub>

**Move blood pressure tablets to bedtime, or keep the morning dose?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Take them when easiest to remember / Morning dose / Bedtime dose
- *It depends on:* doses missed by time of day, night trips to the toilet on a diuretic, dizziness or falls at night, 24-hour readings, glaucoma, other tablets
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: high blood pressure in adults
- *Documents:* [Cardiovascular outcomes in adults with hypertension with evening versus morning dosing of…](https://doi.org/10.1016/S0140-6736%2822%2901786-X) (2022)
- <sub>`primar-328`, draft</sub>

**Let a nurse or pharmacist adjust blood pressure tablets by protocol, or keep changes with the doctor?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Nurse or pharmacist protocol visits / Protocol with doctor sign-off each time / Doctor visits only
- *It depends on:* number of drugs already taken, kidney function and potassium, pregnancy, dizziness or falls, suspected secondary cause, missed doses
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA/ACC: high blood pressure; CDC: pharmacist team care for blood pressure
- <sub>`primar-345`, draft</sub>

**Add another drug, or fix missed doses and interfering substances first?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Fix missed doses with a single pill / Remove the interfering substance / Add or raise a drug / Order 24-hour monitoring
- *It depends on:* refill record, home readings, cuff size and technique, pain relievers, decongestants, alcohol or licorice, side effects, cost
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: high blood pressure in adults; VA/DoD: hypertension
- *Documents:* [The 2025 AHA/ACC Hypertension Guidelines: Key Updates, Historical Context, and Clinical…](https://doi.org/10.1007/s11886-026-02413-0) (2026)
- <sub>`primar-163`, checked by an AI acting as a specialist</sub>

**Change blood pressure drugs from home readings sent in, or wait for a visit?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Adjust remotely by team protocol / Pharmacist or nurse visit / Clinic visit first / Repeat readings and no change
- *It depends on:* number and spread of readings, validated upper-arm cuff, dizziness or other symptoms, last kidney and potassium tests, irregular heart rhythm, pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: high blood pressure in adults; VA/DoD: hypertension
- *Documents:* [2025 AHA/ACC/AANP/AAPA/ABC/ACCP/ACPM/AGS/AMA/ASPC/NMA/PCNA/SGIM Guideline for the Prevention,…](https://doi.org/10.1016/j.jacc.2025.05.007) (2025); [The 2025 AHA/ACC Hypertension Guidelines: Key Updates, Historical Context, and Clinical…](https://doi.org/10.1007/s11886-026-02413-0) (2026)
- <sub>`primar-164`, checked by an AI acting as a specialist</sub>

**Cut back blood pressure drugs after large weight loss or a run of low readings?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Stop one drug and monitor at home / Lower a dose / Keep all drugs
- *It depends on:* home and standing readings, weight lost and whether stable, dizziness or falls, heart failure or kidney reason for each drug, number of drugs, rebound risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: high blood pressure in adults; VA/DoD: hypertension
- *Documents:* [2025 AHA/ACC/AANP/AAPA/ABC/ACCP/ACPM/AGS/AMA/ASPC/NMA/PCNA/SGIM Guideline for the Prevention,…](https://doi.org/10.1016/j.jacc.2025.05.007) (2025)
- <sub>`primar-165`, checked by an AI acting as a specialist</sub>

**Hold the ACE inhibitor when creatinine or potassium rises after starting it?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue and recheck / Lower the potassium and continue / Reduce dose / Stop and investigate
- *It depends on:* size of creatinine rise, potassium level, volume status, other interacting drugs, possible renal artery narrowing, reason for the drug
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: high blood pressure in adults; VA/DoD: chronic kidney disease
- *Documents:* [KDOQI Commentary on the 2025 AHA/ACC Guideline for the Prevention, Detection, Evaluation, and…](https://doi.org/10.1053/j.ajkd.2026.07.006) (2026)
- *Also faced in:* [Nephrology](nephrology.md)
- <sub>`primar-026`, checked by an AI acting as a specialist</sub>

**Lower, switch or add a drug when amlodipine causes ankle swelling?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Lower the dose / Add or raise an ACE inhibitor or angiotensin receptor blocker / Switch to another class / Continue and raise the legs
- *It depends on:* dose, one or both legs, breathlessness, current ACE inhibitor use, kidney function, blood pressure control
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: high blood pressure in adults
- *Documents:* [2025 AHA/ACC/AANP/AAPA/ABC/ACCP/ACPM/AGS/AMA/ASPC/NMA/PCNA/SGIM Guideline for the Prevention,…](https://doi.org/10.1016/j.jacc.2025.05.007) (2025)
- <sub>`primar-166`, checked by an AI acting as a specialist</sub>

**Relax the blood pressure target in a frail older adult with falls or dizziness on standing?**

- *When:* Monitor · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Keep intensive target / Accept a higher target / Remove a drug and recheck
- *It depends on:* standing blood pressure, falls, frailty, life expectancy, stroke or heart failure history, patient priorities
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: high blood pressure in adults; VA/DoD: hypertension
- *Documents:* [The 2025 AHA/ACC Hypertension Guidelines: Key Updates, Historical Context, and Clinical…](https://doi.org/10.1007/s11886-026-02413-0) (2026)
- <sub>`primar-027`, checked by an AI acting as a specialist</sub>

**Switch an ACE inhibitor for a new dry cough, or look for another cause first?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Switch to an angiotensin receptor blocker / Switch to another class / Continue and investigate the cough / Stop today and assess urgently for lip or tongue swelling
- *It depends on:* when the cough began, smoking, recent infection, reflux or asthma, heart failure or kidney reason for the drug, any lip or tongue swelling
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: high blood pressure in adults; ACCP: chronic cough in adults
- *Documents:* [2025 AHA/ACC/AANP/AAPA/ABC/ACCP/ACPM/AGS/AMA/ASPC/NMA/PCNA/SGIM Guideline for the Prevention,…](https://doi.org/10.1016/j.jacc.2025.05.007) (2025)
- <sub>`primar-167`, checked by an AI acting as a specialist</sub>

**How soon to recheck blood pressure after a tablet is started or changed?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Within a few weeks in clinic / Home readings reviewed remotely / Next routine visit / Earlier blood test and visit together
- *It depends on:* how high the last readings were, which drug class, age and frailty, kidney function, home monitor available, past side effects
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA/ACC: high blood pressure
- *Documents:* [2025 AHA/ACC/AANP/AAPA/ABC/ACCP/ACPM/AGS/AMA/ASPC/NMA/PCNA/SGIM Guideline for the Prevention,…](https://doi.org/10.1161/cir.0000000000001356) (2025)
- <sub>`primar-344`, draft</sub>

</details>

<details>
<summary><b>Hypothyroidism</b> (1)</summary>

**How soon to repeat the thyroid test after a change in levothyroxine dose?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat in about four weeks / Repeat in six to eight weeks / Repeat sooner for symptoms with free hormone / Return to yearly
- *It depends on:* pregnancy, size of the change, heart disease, symptoms now, missed doses, new interacting medicine
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATA: hypothyroidism treatment
- <sub>`primar-357`, draft</sub>

</details>

<details>
<summary><b>Incidental finding</b> (5)</summary>

**What to do on finding an old scan report nobody acted on?**

- *When:* Diagnose · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Tell the patient now and book urgent tests / Compare later scans today, then tell the patient / Direct specialist referral with the error explained
- *It depends on:* months lost, nature of the finding, later scans that show it, symptoms now, patient's present health, other clinicians involved
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHRQ: communication after patient harm; ACR: communication of imaging findings
- <sub>`primar-168`, checked by an AI acting as a specialist</sub>

**Accept a patient's refusal of follow-up for a finding that could be cancer?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Address cost or fear and rebook / Offer a simpler test or later date / Accept and record the informed refusal / Assess capacity
- *It depends on:* chance of cancer, understanding of the risk, memory or mood problem, cost or fear behind it, less invasive test available, family role
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ACP: ethics manual
- <sub>`primar-169`, checked by an AI acting as a specialist</sub>

**Chase several small scan findings in a frail older person, or stop?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Follow only findings that could change care / Stop follow-up by agreement / One specialist review to rank them / Follow each as advised
- *It depends on:* life expectancy, chance each finding is cancer, symptoms, fitness for treatment, burden of travel and scans, patient's goals
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ACR: incidental findings; AGS: Choosing Wisely
- <sub>`primar-170`, checked by an AI acting as a specialist</sub>

**Follow up, refer or ignore an incidental lung nodule on a scan done for another reason?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No follow-up / Repeat CT at an interval / PET-CT or biopsy through a nodule clinic
- *It depends on:* nodule size and type, smoking history, age, cancer history or immune suppression, previous scans, life expectancy
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* Fleischner Society: incidental pulmonary nodules; ACR: incidental findings
- *Documents:* [Guidelines for Management of Incidental Pulmonary Nodules Detected on CT Images: From the…](https://doi.org/10.1148/radiol.2017161659) (2017)
- *Also faced in:* [Pulmonology and sleep](pulmonology-and-sleep.md)
- <sub>`primar-028`, checked by an AI acting as a specialist</sub>

**Take over the follow-up of a finding reported by another hospital or clinic?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Book the test yourself / Hand back only after the ordering clinician accepts / Refer directly to a specialist and track the visit
- *It depends on:* what was found and how soon, who ordered the scan, whether anyone has accepted it, patient told or not, insurance and distance, copy of the images
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: communication of imaging findings
- <sub>`primar-171`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Infant fever</b> (1)</summary>

**Send a well-looking infant aged 8 to 60 days with fever for hospital tests?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Emergency department work-up / Urine and blood tests in clinic then decide / Home after normal tests, with review within a day
- *It depends on:* age in days, temperature, appearance, prematurity, urine result, inflammatory markers
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AAP: febrile infants 8 to 60 days old
- *Documents:* [Evaluation and Management of Well-Appearing Febrile Infants 8 to 60 Days Old](https://doi.org/10.1542/peds.2021-052228) (2021)
- <sub>`primar-060`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Infection in the clinic</b> (2)</summary>

**Send an unwell adult with an infection from the clinic to hospital as possible sepsis?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Ambulance now with staff staying alongside / Same-day blood tests and recheck within hours / Treat at home with next-day review
- *It depends on:* breathing rate and oxygen level, blood pressure and pulse, new confusion, little urine passed, immune suppression or recent chemotherapy, likely source
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCCM: Surviving Sepsis Campaign; CDC: sepsis
- <sub>`primar-320`, draft</sub>

**Who needs a next-day call after being sent home with an infection?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Call next day / Call in two to three days / Patient calls if worse / Book a recheck visit
- *It depends on:* how unwell at the visit, age and other illness, diagnosis uncertain, lives alone, understood the warning signs, test results awaited
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`primar-370`, draft</sub>

</details>

<details>
<summary><b>Infection screening by risk</b> (5)</summary>

**Add throat and rectal swabs to a urine test for gonorrhea and chlamydia?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Swab every exposed site / Urine or vaginal sample only / Patient collects the swabs at home or in clinic
- *It depends on:* sites of sexual contact, sex of partners, HIV prevention drug use, symptoms at each site, known exposure, comfort with self-swabbing
- *AI:* ■ acts. Today: early research
- *Guidance to check:* CDC: sexually transmitted infection screening
- *Documents:* [STI Screening Recommendations](https://www.cdc.gov/std/treatment-guidelines/screening-recommendations.htm)
- <sub>`primar-172`, checked by an AI acting as a specialist</sub>

**Order one-time HIV and hepatitis C tests for an adult who reports no risk?**

- *When:* Prevent and screen · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Test once for both now / Test now and repeat while risk goes on / No test after a documented earlier result / Record a refusal and offer again
- *It depends on:* age, any earlier test, pregnancy, injection drug use ever, new or multiple partners, consent to opt-out testing
- *AI:* ● recommends. Today: early research
- *Guidance to check:* USPSTF: HIV screening; USPSTF: hepatitis C screening
- *Documents:* [Screening for HIV Infection: US Preventive Services Task Force Recommendation Statement](https://doi.org/10.1001/jama.2019.6587) (2019); [Screening for Hepatitis C Virus Infection in Adolescents and Adults: US Preventive Services…](https://doi.org/10.1001/jama.2020.1123) (2020)
- <sub>`primar-173`, checked by an AI acting as a specialist</sub>

**Repeat HIV, syphilis, gonorrhea and chlamydia tests yearly or every 3 to 6 months?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Yearly tests / Tests every 3 to 6 months / Test only with symptoms or a new partner
- *It depends on:* number of new partners, recent infection, HIV prevention drug use, HIV status, partner's risk, local syphilis rate
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: sexually transmitted infection screening; USPSTF: chlamydia and gonorrhea screening
- *Documents:* [Screening for Chlamydia and Gonorrhea: US Preventive Services Task Force Recommendation…](https://doi.org/10.1001/jama.2021.14081) (2021); [STI Screening Recommendations](https://www.cdc.gov/std/treatment-guidelines/screening-recommendations.htm)
- <sub>`primar-174`, checked by an AI acting as a specialist</sub>

**Repeat the syphilis test later in pregnancy after a negative first test?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat in the third trimester and at birth / Repeat only if risk is raised / No repeat test
- *It depends on:* weeks of pregnancy, local syphilis rate, new partner or drug use, no early prenatal care, state testing law, past treated syphilis
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: syphilis screening in pregnancy; USPSTF: syphilis screening in pregnancy
- *Documents:* [Screening for Syphilis Infection During Pregnancy: US Preventive Services Task Force…](https://doi.org/10.1001/jama.2025.5009) (2025)
- <sub>`primar-175`, checked by an AI acting as a specialist</sub>

**Which tuberculosis test, if any, before a job, travel or an immune-suppressing drug?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Blood test / Skin test / Symptom review and chest X-ray when a past test was positive / No test when risk is low
- *It depends on:* birth or long stay in a high-rate country, past positive test, childhood BCG vaccine, drug planned and start date, cough or weight loss, job rule
- *AI:* ● recommends. Today: early research
- *Guidance to check:* USPSTF: latent tuberculosis screening; CDC: tuberculosis testing
- *Documents:* [Screening for Latent Tuberculosis Infection in Adults: US Preventive Services Task Force…](https://doi.org/10.1001/jama.2023.4899) (2023)
- <sub>`primar-176`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Insurance refusal</b> (1)</summary>

**Appeal, switch or find another route when an insurer refuses a prescribed drug or scan?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Switch to an equal covered option / Appeal with records and a doctor-to-doctor call / Ask for an urgent review with a bridging supply
- *It depends on:* reason given, harm from delay, equal option that is covered, treatments already tried and recorded, appeal deadline, patient's cost
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CMS: prior authorization and appeals
- <sub>`primar-325`, draft</sub>

</details>

<details>
<summary><b>Intimate partner violence</b> (4)</summary>

**Ask about partner violence at this visit, or arrange to see the patient alone?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Ask now in private / Use a private written or tablet screen / Separate the patient for a routine test, then ask / Rebook alone with a trained interpreter
- *It depends on:* partner or child in the room, video visit or language barrier, pregnancy or recent birth, injuries or repeated missed visits, depression or pelvic pain, support service on hand
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* USPSTF: intimate partner violence screening
- *Documents:* [Screening for Intimate Partner Violence and Caregiver Abuse of Older or Vulnerable Adults: US…](https://doi.org/10.1001/jama.2025.9009) (2025)
- <sub>`primar-177`, checked by an AI acting as a specialist</sub>

**Break confidentiality or call authorities when a patient discloses partner violence?**

- *When:* Triage · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Safety plan and support referral / Emergency protection / Mandatory report
- *It depends on:* immediate danger, wound from a weapon or crime, children at home, patient wishes, dependent adult status, state or provincial law
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ACOG: intimate partner violence
- <sub>`primar-029`, checked by an AI acting as a specialist</sub>

**Call child protection when a child lives with partner violence but looks unharmed?**

- *When:* Triage · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Report with the parent told first when safe / No report, with family violence services and early review / Emergency protection for both tonight
- *It depends on:* child's age and injury, child in the line of attack, weapon or threats, the parent's safety plan, state or provincial reporting law, earlier reports
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAP: intimate partner violence and children
- <sub>`primar-178`, checked by an AI acting as a specialist</sub>

**Write partner violence in the record when the partner may see the patient portal?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Record in full and block the note from the portal / Record with neutral visit titles agreed with the patient / Close shared access first, then record
- *It depends on:* who has portal access, shared phone or insurance, patient's wishes, need for evidence in court, child's linked record, automatic visit summary
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* HHS: information blocking exceptions; ACOG: intimate partner violence
- <sub>`primar-179`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Knee pain</b> (4)</summary>

**Order X-rays at the first visit for lasting knee pain, or treat on exam findings alone?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* no imaging and start exercise therapy / weight-bearing X-rays / X-rays then MRI for locking or suspected bone injury
- *It depends on:* age over 45, morning stiffness, night pain or past cancer, swelling, locking or giving way, whether the result would change treatment
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: Appropriateness Criteria for chronic knee pain
- *Documents:* [ACR Appropriateness Criteria® Chronic Knee Pain: Update 2026](https://doi.org/10.1016/j.jacr.2026.05.002) (2026)
- <sub>`primar-180`, checked by an AI acting as a specialist</sub>

**Order an MRI for a suspected meniscus tear in an adult over 45, or start exercise therapy?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* exercise therapy first / weight-bearing X-rays first / MRI now / orthopedic referral for a locked knee
- *It depends on:* true locking, recent twisting injury, arthritis on X-ray, swelling, weeks of supervised exercise done, willingness to have surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: Appropriateness Criteria for chronic knee pain; AMSSM: Choosing Wisely on knee MRI
- *Documents:* [ACR Appropriateness Criteria® Chronic Knee Pain: Update 2026](https://doi.org/10.1016/j.jacr.2026.05.002) (2026)
- <sub>`primar-181`, checked by an AI acting as a specialist</sub>

**X-ray a teenager with a sore bump below the kneecap, or treat as growth-related pain?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* less loading and exercises without X-ray / knee X-ray / knee and hip X-rays / same-day orthopedic review
- *It depends on:* one or both sides, sudden pop or cannot straighten, night pain or fever, limp or limited hip movement, recent growth and sport load
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`primar-182`, checked by an AI acting as a specialist</sub>

**Which next step when knee arthritis still hurts after exercise and anti-inflammatory gel?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* anti-inflammatory tablet with stomach protection / steroid injection / duloxetine / brace plus weight loss program
- *It depends on:* kidney and heart disease, past ulcer or blood thinner, diabetes, joint swelling, body weight, mood and widespread pain
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR/Arthritis Foundation: osteoarthritis of hand, hip and knee; AAOS: non-surgical care of knee osteoarthritis
- *Documents:* [2019 American College of Rheumatology/Arthritis Foundation Guideline for the Management of…](https://doi.org/10.1002/art.41142) (2020); [AAOS Clinical Practice Guideline Summary: Management of Osteoarthritis of the Knee…](https://doi.org/10.5435/jaaos-d-21-01233) (2022)
- <sub>`primar-183`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Lasting cough</b> (2)</summary>

**Order a chest X-ray and breathing test for cough at 3 weeks, or wait until 8 weeks?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* wait and recheck by 8 weeks / chest X-ray now / chest X-ray plus spirometry / stop the ACE inhibitor and recheck
- *It depends on:* coughing blood, smoking, ACE inhibitor use, weight loss or fever, wheeze, tuberculosis exposure
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACCP: classification and management of cough
- <sub>`primar-184`, checked by an AI acting as a specialist</sub>

**Test for whooping cough in an adult with two weeks of coughing fits, and treat while waiting?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* nose swab plus antibiotic now / nose swab and treat if positive / no test and supportive care
- *It depends on:* weeks since onset, vomiting or whoop after coughing, contact with an infant or pregnant person, local outbreak, last vaccine, health care work
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: pertussis
- <sub>`primar-185`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Leg cramps and poor circulation</b> (2)</summary>

**Order an ankle pressure test for leg pain on walking or weak foot pulses?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Resting ankle-brachial index / Index plus toe pressure or exercise test / Urgent vascular referral / Look for a spine or joint cause
- *It depends on:* pain pattern with walking and rest, foot pulses, smoking, diabetes or kidney disease, foot wound or rest pain, back pain eased by bending
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACC/AHA: lower extremity peripheral artery disease; USPSTF: peripheral artery disease screening
- *Documents:* [PAD Guideline 2026: What Primary Care Must Know](https://cmetravelacademy.com/peripheral-artery-disease-guideline-primary-care-2026/) (2026)
- <sub>`primar-186`, checked by an AI acting as a specialist</sub>

**Treat night leg cramps with stretching, a supplement or a change of medicines?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stretching and reassurance / Stop or swap a likely drug / Time-limited magnesium or vitamin K2 trial / Blood tests for a cause
- *It depends on:* nights per week and sleep loss, diuretic or long-acting inhaler use, kidney disease, pregnancy, warfarin use, restless legs features
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAN: muscle cramps; FDA: quinine sulfate label
- <sub>`primar-187`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Leg swelling</b> (3)</summary>

**Order a D-dimer or go straight to leg ultrasound for suspected deep vein clot?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* D-dimer first / Ultrasound today / Start a blood thinner and scan the next day / No testing
- *It depends on:* clinical probability score, active cancer or recent surgery, pregnancy, blood thinner already taken, same-day scan access, bleeding risk
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ASH: diagnosis of venous thromboembolism; ACR: Appropriateness Criteria on suspected leg deep vein thrombosis
- *Documents:* [American Society of Hematology 2018 guidelines for management of venous thromboembolism:…](https://doi.org/10.1182/bloodadvances.2018024828) (2018)
- <sub>`primar-030`, checked by an AI acting as a specialist</sub>

**Which tests first when both legs are swollen?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Natriuretic peptide then echocardiogram / Urine albumin, kidney and liver tests / Stop a likely drug and recheck / No tests and treat as vein disease
- *It depends on:* breathlessness and neck veins, urine protein, liver disease signs, calcium channel blocker or gabapentin use, snoring and obesity, skin changes of vein disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: heart failure; SVS: varicose veins and chronic venous disease
- <sub>`primar-188`, checked by an AI acting as a specialist</sub>

**Give a diuretic, compression or neither for leg swelling caused by leaky veins?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Compression and leg raising / Short diuretic course / Refer for vein ultrasound and treatment / No treatment
- *It depends on:* ankle-brachial index or foot pulses, heart failure excluded, skin damage or ulcer, kidney function, falls or low blood pressure, ability to put on stockings
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SVS: varicose veins and chronic venous disease
- *Documents:* [The 2023 Society for Vascular Surgery, American Venous Forum, and American Vein and Lymphatic…](https://doi.org/10.1016/j.jvsv.2023.08.011) (2024)
- <sub>`primar-189`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Long-term acid blocker</b> (1)</summary>

**Step down or stop a daily acid blocker taken for years?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop outright / Taper or use as needed / Switch to a weaker acid drug / Continue and record why
- *It depends on:* reason it was started, Barrett's or past bleeding ulcer, anti-inflammatory or blood thinner use, symptoms on missed days, past failed attempts
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGA: de-prescribing of proton pump inhibitors
- *Documents:* [AGA Clinical Practice Update on De-Prescribing of Proton Pump Inhibitors: Expert Review](https://doi.org/10.1053/j.gastro.2021.12.247) (2022)
- <sub>`primar-353`, draft</sub>

</details>

<details>
<summary><b>Low back pain</b> (5)</summary>

**Order an MRI for new low back pain, or treat first without imaging?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* No imaging / Routine MRI after a treatment trial / Emergency MRI
- *It depends on:* leg weakness, bladder or bowel change, cancer history, fever or drug injection, trauma, duration
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: Appropriateness Criteria for low back pain; VA/DoD: low back pain
- *Documents:* [ACR Appropriateness Criteria® Low Back Pain: 2021 Update](https://doi.org/10.1016/j.jacr.2021.08.002) (2021); [Diagnosis and Treatment of Low Back Pain: Synopsis of the 2021 US Department of Veterans…](https://doi.org/10.1097/phm.0000000000002356) (2024)
- <sub>`primar-031`, checked by an AI acting as a specialist</sub>

**X-ray the spine of an older adult with new back pain after a minor fall or no injury?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* spine X-ray now / treat and recheck within 2 weeks / MRI when cancer, infection or nerve signs are present
- *It depends on:* age, steroid use, past fragility fracture or height loss, midline tenderness, past cancer, leg weakness or fever
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: Appropriateness Criteria for low back pain; ACR: Appropriateness Criteria for vertebral compression fractures
- *Documents:* [ACR Appropriateness Criteria® Low Back Pain: 2021 Update](https://doi.org/10.1016/j.jacr.2021.08.002) (2021); [ACR Appropriateness Criteria® Management of Vertebral Compression Fractures: 2022 Update](https://doi.org/10.1016/j.jacr.2023.02.015) (2023)
- <sub>`primar-190`, checked by an AI acting as a specialist</sub>

**Refer a young adult with back pain over three months and morning stiffness to rheumatology?**

- *When:* Diagnose · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* HLA-B27, inflammation marker and pelvis X-ray first / refer now / anti-inflammatory and exercise trial with review
- *It depends on:* age at onset, relief with exercise, night waking, psoriasis or eye inflammation or bowel disease, blood tests and pelvis X-ray
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR/SAA/SPARTAN: axial spondyloarthritis; ACR: Appropriateness Criteria for inflammatory back pain
- *Also faced in:* [Rheumatology](rheumatology.md)
- <sub>`primar-191`, checked by an AI acting as a specialist</sub>

**Which medicine, if any, for new low back pain when heat and movement are not enough?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* anti-inflammatory tablet / short muscle relaxant course / hands-on therapy without medicine / suzetrigine when the others are unsafe
- *It depends on:* kidney and heart disease, past ulcer or blood thinner, age and falls, sedating medicines, past opioid use, driving or machine work
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACP: noninvasive treatments for low back pain; FDA: suzetrigine label
- *Documents:* [Noninvasive Treatments for Acute, Subacute, and Chronic Low Back Pain: A Clinical Practice…](https://doi.org/10.7326/m16-2367) (2017)
- <sub>`primar-192`, checked by an AI acting as a specialist</sub>

**Refer sciatica that has lasted over six weeks to a spine clinic, or continue exercise?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* continue supervised exercise with review / MRI and injection opinion / MRI and surgical opinion / emergency assessment
- *It depends on:* leg weakness and trend, bladder or saddle symptoms, pain trend, work and sleep loss, MRI match with symptoms, wish for injection or surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: Appropriateness Criteria for low back pain; VA/DoD: low back pain
- *Documents:* [ACR Appropriateness Criteria® Low Back Pain: 2021 Update](https://doi.org/10.1016/j.jacr.2021.08.002) (2021); [Diagnosis and Treatment of Low Back Pain: Synopsis of the 2021 US Department of Veterans…](https://doi.org/10.1097/phm.0000000000002356) (2024)
- <sub>`primar-193`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Lung cancer screening</b> (2)</summary>

**Offer lung screening to a former smoker who quit more than 15 years ago?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Offer yearly low-dose CT under the wider cancer society rule / Do not screen / Decide from a personal risk score
- *It depends on:* pack-years, years since quitting, age 50 to 80, emphysema or family lung cancer, fitness for lung surgery, insurance cover
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACS: lung cancer screening; USPSTF: lung cancer screening
- *Documents:* [Screening for Lung Cancer: US Preventive Services Task Force Recommendation Statement](https://doi.org/10.1001/jama.2021.1117) (2021); [Screening for lung cancer: 2023 guideline update from the American Cancer Society](https://doi.org/10.3322/caac.21811) (2024)
- <sub>`primar-194`, checked by an AI acting as a specialist</sub>

**Offer yearly low-dose CT to a current or former heavy smoker?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Offer low-dose CT / Do not screen / Diagnostic imaging for symptoms
- *It depends on:* age, pack-years, years since quitting, life expectancy, fitness for lung surgery, current symptoms
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* USPSTF: lung cancer screening; CMS: lung cancer screening with low-dose CT
- *Documents:* [Screening for Lung Cancer: US Preventive Services Task Force Recommendation Statement](https://doi.org/10.1001/jama.2021.1117) (2021); [Screening for lung cancer: 2023 guideline update from the American Cancer Society](https://doi.org/10.3322/caac.21811) (2024)
- <sub>`primar-032`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Many painful joints</b> (3)</summary>

**Which tests before referral when many joints hurt?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* inflammation marker, rheumatoid tests and X-rays / viral and hepatitis tests for a short illness / no tests for typical wear-related pain
- *It depends on:* joint swelling seen, morning stiffness, weeks of symptoms, rash or recent viral illness, hepatitis or sexual infection risk, finger-end joint pattern
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: Choosing Wisely on antinuclear antibody and Lyme tests; ACR: Appropriateness Criteria for suspected inflammatory arthritis
- *Documents:* [ACR Appropriateness Criteria® Chronic Extremity Joint Pain-Suspected Inflammatory Arthritis,…](https://doi.org/10.1016/j.jacr.2023.02.020) (2023)
- <sub>`primar-195`, checked by an AI acting as a specialist</sub>

**Start a steroid for swollen joints before the rheumatology visit?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* anti-inflammatory tablet and no steroid / short low-dose steroid agreed with rheumatology / joint injection / no new drug until seen
- *It depends on:* days until the visit, infection excluded, diabetes, severity and lost function, effect on diagnosis, kidney or ulcer risk with anti-inflammatories
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: treatment of rheumatoid arthritis; Local policy
- *Also faced in:* [Rheumatology](rheumatology.md)
- <sub>`primar-196`, checked by an AI acting as a specialist</sub>

**Ask for an urgent rheumatology visit for new swollen joints, or recheck in a few weeks?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* urgent referral without waiting for all tests / recheck in 2 to 4 weeks / same-day call for fever, one hot joint or organ signs
- *It depends on:* number of swollen joints, over six weeks of swelling, morning stiffness, raised markers or antibodies, fever or organ signs, function at work
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CRA: rheumatoid arthritis; Local policy
- *Also faced in:* [Rheumatology](rheumatology.md)
- <sub>`primar-197`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Medicine request</b> (4)</summary>

**Prescribe a stimulant for an adult whose ADHD was diagnosed by an online clinic?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Repeat a full assessment first / Continue after reviewing the report / Offer a non-stimulant / Refer to psychiatry
- *It depends on:* childhood symptoms, written assessment, blood pressure and heart history, past psychosis or mania, substance misuse, prescription monitoring data
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CADDRA: ADHD; FDA: stimulant labels
- <sub>`primar-198`, checked by an AI acting as a specialist</sub>

**Refill a controlled drug early when it is reported lost or a trip is planned?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Refill early once and record why / Give a short bridging supply / Hold to the due date with a visit / Assess for a use disorder
- *It depends on:* state prescription record, past early requests, withdrawal risk, travel dates, other sedating drugs, treatment agreement
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: opioid prescribing; DEA: controlled substance prescriptions
- <sub>`primar-369`, draft</sub>

**Continue a new patient's long-term opioid or sedative while old records are checked?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Short bridging supply with naloxone and early review / Take over the full plan / Assess for opioid use disorder and offer buprenorphine / Begin a slow agreed taper
- *It depends on:* prescription monitoring data, dose and last fill, both drugs together, withdrawal or overdose risk, pain diagnosis, pregnancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: prescribing opioids for pain; ASAM: benzodiazepine tapering
- *Documents:* [CDC Clinical Practice Guideline for Prescribing Opioids for Pain - United States, 2022](https://doi.org/10.15585/mmwr.rr7103a1) (2022); [Joint Clinical Practice Guideline on Benzodiazepine Tapering: Considerations When Risks…](https://doi.org/10.1007/s11606-025-09499-2) (2025)
- <sub>`primar-199`, checked by an AI acting as a specialist</sub>

**Refill a long-term medicine without a visit when monitoring tests are overdue?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Short refill with tests booked / Full refill / Hold until tests are back / Pharmacist-led review
- *It depends on:* drug and its danger, months since the last test, new symptoms, harm if stopped, past missed visits, access barriers
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`primar-200`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Memory concerns</b> (4)</summary>

**Do a short memory test today when a patient or relative reports forgetfulness, or recheck later?**

- *When:* Choose tests · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Short validated test plus a relative's account / Treat hearing, mood or drug causes then retest / Same-day delirium assessment
- *It depends on:* who noticed and how fast, daily tasks lost, sedating or anticholinergic drugs, mood and hearing, language and schooling, recent illness or confusion
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* Alzheimer's Association: evaluation of cognitive impairment; CCCDTD: dementia diagnosis
- *Documents:* [Alzheimer's Association clinical practice guideline for the Diagnostic Evaluation, Testing,…](https://doi.org/10.1002/alz.14333) (2025)
- <sub>`primar-201`, checked by an AI acting as a specialist</sub>

**Order a brain MRI or CT for slowly worsening memory, or skip imaging?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* MRI / CT when MRI is unsuitable / No imaging when it would not change care
- *It depends on:* age at onset, speed of decline, fall or blood thinner, walking or bladder change, focal signs, anti-amyloid treatment considered
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: Appropriateness Criteria for dementia; Alzheimer's Association: evaluation of cognitive impairment
- *Documents:* [ACR Appropriateness Criteria® Dementia: 2024 Update](https://doi.org/10.1016/j.jacr.2025.02.031) (2025); [Alzheimer's Association clinical practice guideline for the Diagnostic Evaluation, Testing,…](https://doi.org/10.1002/alz.14333) (2025)
- <sub>`primar-202`, checked by an AI acting as a specialist</sub>

**Order an Alzheimer blood test or refer when memory loss is confirmed on testing?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Basic work-up and recheck / Basic work-up plus blood biomarker test / Refer to memory clinic
- *It depends on:* cognitive test score, loss of daily function, age 55 or over, depression or sleep apnea, sedating medicines, interest in anti-amyloid treatment
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Alzheimer's Association: blood-based biomarker tests; FDA: Elecsys pTau217 plasma test
- *Documents:* [Alzheimer's Association clinical practice guideline for the Diagnostic Evaluation, Testing,…](https://doi.org/10.1002/alz.14333) (2025); [Alzheimer's Association Clinical Practice Guideline on the use of blood-based biomarkers in…](https://doi.org/10.1002/alz.70535) (2025)
- <sub>`primar-061`, checked by an AI acting as a specialist</sub>

**Advise a patient with memory problems to stop driving, or report to the licensing agency?**

- *When:* Diagnose · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Continue driving / On-road driving assessment / Advise stopping / Report
- *It depends on:* cognitive test result, recent crashes, family concerns, vision, insight, state or provincial reporting law
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AGS/NHTSA: older driver safety; Canadian Medical Association: fitness to drive
- <sub>`primar-033`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Midlife symptoms</b> (2)</summary>

**Diagnose menopause from symptoms, or order hormone and thyroid tests first?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Diagnose from symptoms without hormone tests / Thyroid, blood count and pregnancy tests / Repeat hormone tests for possible early menopause / Look for infection or cancer
- *It depends on:* age under 40 or 45, period pattern, chance of pregnancy, hormonal method or hysterectomy, weight loss or fast heartbeat, fever or drenching night sweats
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Endocrine Society: treatment of menopause symptoms; ACOG: menopause symptoms
- <sub>`primar-203`, checked by an AI acting as a specialist</sub>

**Which first treatment for low mood and poor sleep around menopause?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Cognitive behavioral therapy / Antidepressant / Hormone therapy when hot flashes drive the symptoms / Therapy plus medicine
- *It depends on:* suicidal thoughts, past depression, hot flashes that wake her, breast cancer or clot history, snoring or alcohol use, patient preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* The Menopause Society: perimenopausal depression
- <sub>`primar-204`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Minor injury in the clinic</b> (2)</summary>

**Send a well person on a blood thinner for head CT after a minor bump?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* emergency department for CT now / urgent outpatient CT today / home watch with written warning signs
- *It depends on:* which blood thinner and last dose, hours since injury, age over 65, headache or vomiting or confusion, someone to watch at home
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACEP: mild traumatic brain injury in adults
- *Documents:* [Clinical Policy: Critical Issues in the Management of Adult Patients Presenting to the…](https://doi.org/10.1016/j.annemergmed.2023.01.014) (2023)
- <sub>`primar-205`, checked by an AI acting as a specialist</sub>

**Which first pain relief for a sprain or strain?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* anti-inflammatory gel / anti-inflammatory tablet / acetaminophen / ice, support and movement alone
- *It depends on:* kidney disease, past ulcer or blood thinner, broken skin, pregnancy, pain severity, past opioid use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACP/AAFP: acute pain from musculoskeletal injuries
- *Documents:* [Nonpharmacologic and Pharmacologic Management of Acute Pain From Non-Low Back, Musculoskeletal…](https://doi.org/10.7326/m19-3602) (2020)
- <sub>`primar-206`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Minor procedure in the clinic</b> (2)</summary>

**Remove this skin lump in clinic, or send to a surgeon?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Remove in clinic / Ultrasound first / Refer to a surgeon / Leave and recheck
- *It depends on:* size and depth, growing or painful, near a nerve or on the face, blood thinner, clinician's experience, past imaging
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAFP: office skin procedures
- <sub>`primar-364`, draft</sub>

**Is it safe to inject this joint with a steroid today?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Inject today / Postpone to a set date / Take fluid for tests first / Choose another treatment
- *It depends on:* skin infection or fever, joint replacement planned, last injection date, diabetes control, blood thinner level, diagnosis certain
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAOS: knee osteoarthritis injections; ACR: osteoarthritis management
- <sub>`primar-365`, draft</sub>

</details>

<details>
<summary><b>Newborn jaundice</b> (1)</summary>

**Recheck bilirubin, or admit a jaundiced newborn for phototherapy?**

- *When:* Diagnose · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Recheck bilirubin within a day / Feeding support and routine follow-up / Home phototherapy with daily checks / Admit for phototherapy
- *It depends on:* age in hours, bilirubin level, gestational age, neurotoxicity risk factors, feeding and weight loss, blood group mismatch
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AAP: hyperbilirubinemia in the newborn
- *Documents:* [Clinical Practice Guideline Revision: Management of Hyperbilirubinemia in the Newborn Infant…](https://doi.org/10.1542/peds.2022-058859) (2022)
- <sub>`primar-062`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Obesity</b> (3)</summary>

**Test for liver scarring or sleep apnea at a first visit for obesity?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Blood pressure, A1c and cholesterol only / Add a liver scarring score / Add a sleep study / Add both
- *It depends on:* diabetes, liver enzymes and platelet count, snoring or daytime sleepiness, resistant high blood pressure, waist size, alcohol use
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AASLD: metabolic dysfunction-associated steatotic liver disease; AASM: obstructive sleep apnea diagnosis
- *Documents:* [Screening, Diagnosis, Evaluation, and Staging of Obesity in Adults: Standards of Care in…](https://doi.org/10.1136/bmjdrc-2026-006247) (2026); [American Association of Clinical Endocrinology Consensus Statement: Algorithm for the…](https://doi.org/10.1016/j.eprac.2025.07.017) (2025)
- *Also faced in:* [Nutrition and obesity medicine](nutrition-and-obesity-medicine.md)
- <sub>`primar-207`, checked by an AI acting as a specialist</sub>

**Start a GLP-1 weight loss drug, or refer for bariatric surgery?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Lifestyle program / GLP-1 based injection or pill / Other weight loss drug / Refer for surgery
- *It depends on:* body mass index, diabetes or heart disease or sleep apnea, past weight loss attempts, thyroid cancer or pancreatitis history, pregnancy plans, coverage
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGA: pharmacological interventions for adults with obesity; ASMBS: indications for metabolic and bariatric surgery
- *Documents:* [2022 American Society for Metabolic and Bariatric Surgery (ASMBS) and International Federation…](https://doi.org/10.1016/j.soard.2022.08.013) (2022); [Pharmacologic treatment of obesity in adults: Standards of care in overweight and obesity](https://doi.org/10.1136/bmjdrc-2025-005729) (2026)
- *Also faced in:* [Endocrinology and diabetes](endocrinology-and-diabetes.md)
- <sub>`primar-034`, checked by an AI acting as a specialist</sub>

**Which fallback when cost or a shortage ends a weekly weight-loss injection?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Switch to another approved injection or daily tablet / Lower dose or longer interval / Older weight-loss drug / Stop with a lifestyle program
- *It depends on:* weight lost so far, diabetes or heart disease, coverage of other products, side effects, past regain, pregnancy plans
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: Standards of Care in Diabetes; FDA: orforglipron label
- *Documents:* [FDA Approves First New Molecular Entity Under National Priority Voucher Program](https://fda.gov/news-events/press-announcements/fda-approves-first-new-molecular-entity-under-national-priority-voucher-program) (2026); [Pharmacologic treatment of obesity in adults: Standards of care in overweight and obesity](https://doi.org/10.1136/bmjdrc-2025-005729) (2026)
- <sub>`primar-208`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Opioid use disorder</b> (3)</summary>

**Start buprenorphine in the clinic for opioid use disorder, or refer?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start in clinic / Home start with instructions / Long-acting injection / Refer for methadone
- *It depends on:* opioid used including fentanyl, hours since last use, withdrawal score, pregnancy, sedative or alcohol use, patient goals
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASAM: opioid use disorder; SAMHSA: buprenorphine for opioid use disorder
- *Documents:* [The ASAM National Practice Guideline for the Treatment of Opioid Use Disorder: 2020 Focused…](https://doi.org/10.1097/adm.0000000000000633) (2020); [ASAM Clinical Considerations: Buprenorphine Treatment of Opioid Use Disorder for Individuals…](https://doi.org/10.1097/adm.0000000000001202) (2023)
- <sub>`primar-063`, checked by an AI acting as a specialist</sub>

**Restart buprenorphine at the previous dose after several missed days, or build up again?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Resume the previous dose / Restart low and build up / Wait for withdrawal then start again / Switch to a long-acting injection
- *It depends on:* days missed, return to fentanyl or other opioids, withdrawal score, previous dose, sedative or alcohol use, pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASAM: opioid use disorder; CRISM: opioid use disorder
- *Documents:* [The ASAM National Practice Guideline for the Treatment of Opioid Use Disorder: 2020 Focused…](https://doi.org/10.1097/adm.0000000000000633) (2020); [Management of opioid use disorder: 2024 update to the national clinical practice guideline](https://doi.org/10.1503/cmaj.241173) (2024)
- <sub>`primar-209`, checked by an AI acting as a specialist</sub>

**Keep prescribing buprenorphine when visits are missed or other drugs show in the urine?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue with closer or easier visits / Long-acting injection / Transfer to a program with more support
- *It depends on:* overdose risk if stopped, which drugs, buprenorphine present in urine, housing and transport, mental illness, signs of selling
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASAM: opioid use disorder; SAMHSA: buprenorphine for opioid use disorder
- *Documents:* [The ASAM National Practice Guideline for the Treatment of Opioid Use Disorder: 2020 Focused…](https://doi.org/10.1097/adm.0000000000000633) (2020)
- <sub>`primar-210`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Osteoporosis</b> (6)</summary>

**Order a bone density scan before age 65 in a postmenopausal woman?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Scan now / Wait until 65 / Treat without a scan
- *It depends on:* fracture risk score, body weight, steroid use, parental hip fracture, early menopause, previous fracture
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* USPSTF: osteoporosis screening; Osteoporosis Canada: osteoporosis and fracture prevention
- *Documents:* [Screening for Osteoporosis to Prevent Fractures: US Preventive Services Task Force…](https://doi.org/10.1001/jama.2024.27154) (2025)
- *Also faced in:* [Endocrinology and diabetes](endocrinology-and-diabetes.md)
- <sub>`primar-035`, checked by an AI acting as a specialist</sub>

**Order a bone density scan for a man?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Scan now / Fracture risk score first, then scan if raised / No scan while risk is low
- *It depends on:* age 70 or over, broken bone after 50, prostate cancer hormone treatment, steroid use, low testosterone, alcohol and body weight
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* Endocrine Society: osteoporosis in men; USPSTF: osteoporosis screening
- *Documents:* [Screening for Osteoporosis to Prevent Fractures: US Preventive Services Task Force…](https://doi.org/10.1001/jama.2024.27154) (2025)
- <sub>`primar-211`, checked by an AI acting as a specialist</sub>

**When to repeat a bone density scan after a normal or mildly low first result?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat in a few years / Repeat after many years / Repeat early for a new risk / No repeat
- *It depends on:* first score, age, fracture since then, steroid or hormone-blocking drug, weight loss, time since menopause
- *AI:* ● recommends. Today: early research
- *Guidance to check:* BHOF: osteoporosis prevention and treatment; ISCD: bone density testing
- <sub>`primar-351`, draft</sub>

**Start a bone drug for low bone density that is not yet osteoporosis?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Bone drug / Exercise, protein and fall prevention with a repeat scan / Spine X-ray to look for a silent fracture first
- *It depends on:* 10-year fracture risk, age over 65, past fracture, falls, steroid use, kidney function
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* BHOF: osteoporosis treatment; ACP: treatment of low bone mass and osteoporosis
- *Documents:* [Pharmacologic Treatment of Primary Osteoporosis or Low Bone Mass to Prevent Fractures in…](https://doi.org/10.7326/annals-26-02740) (2026); [The clinician's guide to prevention and treatment of osteoporosis](https://doi.org/10.1007/s00198-021-05900-y) (2022); [Pharmacologic Treatment of Primary Osteoporosis or Low Bone Mass to Prevent Fractures in…](https://doi.org/10.7326/m22-1034) (2023)
- *Also faced in:* [Endocrinology and diabetes](endocrinology-and-diabetes.md)
- <sub>`primar-212`, checked by an AI acting as a specialist</sub>

**Which first osteoporosis drug when kidneys, gullet or planned dental surgery limit the usual tablet?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Bisphosphonate tablet / Yearly bisphosphonate infusion / Denosumab with a plan never to miss doses / Refer for a bone-building drug
- *It depends on:* eGFR, swallowing trouble or reflux, tooth removal planned, calcium and vitamin D level, reliable 6-month injections, very high fracture risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* BHOF: osteoporosis treatment; FDA: denosumab label
- *Documents:* [The clinician's guide to prevention and treatment of osteoporosis](https://doi.org/10.1007/s00198-021-05900-y) (2022); [Pharmacologic Treatment of Primary Osteoporosis or Low Bone Mass to Prevent Fractures in…](https://doi.org/10.7326/m22-1034) (2023)
- <sub>`primar-213`, checked by an AI acting as a specialist</sub>

**Pause the weekly osteoporosis tablet after several years, or carry on?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Pause and recheck in a few years / Carry on / Change to another drug
- *It depends on:* years taken, hip score now, fracture on treatment, age, steroid use, thigh or jaw symptoms
- *AI:* ● recommends. Today: early research
- *Guidance to check:* BHOF: osteoporosis prevention and treatment; ACP: osteoporosis treatment
- *Documents:* [The clinician's guide to prevention and treatment of osteoporosis](https://doi.org/10.1007/s00198-021-05900-y) (2022)
- <sub>`primar-352`, draft</sub>

</details>

<details>
<summary><b>Overdue preventive care</b> (2)</summary>

**Which overdue preventive step comes first when one visit cannot cover them all?**

- *When:* Prevent and screen · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Treat smoking or blood pressure first / Give vaccines and mailed kits by standing order today / Patient's priority first and the rest booked
- *It depends on:* expected benefit for this person, age and life expectancy, smoking and blood pressure, which steps are overdue, patient's own priority, steps a nurse or mailed kit can cover
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`primar-317`, draft</sub>

**Raise vaccines and screening again with a patient who has refused before?**

- *When:* Prevent and screen · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Ask permission and explore the reason / Offer one small step today / Record the refusal and ask next year
- *It depends on:* reason for refusing, time since last asked, new risk or outbreak, trust in the clinic, understands what is at stake
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAFP: shared decision making; CDC: vaccine conversations
- <sub>`primar-362`, draft</sub>

</details>

<details>
<summary><b>Palpitations</b> (4)</summary>

**Send a clinic patient with palpitations to emergency care or same-day cardiology?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Emergency department now / Same-day or urgent cardiology / Clinic work-up
- *It depends on:* fainting, chest pain or breathlessness, heart rate and blood pressure now, ECG findings, known heart disease, family history of sudden death
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ACC/HRS: ventricular arrhythmias and sudden cardiac death; ACC/AHA/HRS: syncope
- *Documents:* [Palpitations: Evaluation, Management, and Wearable Smart Devices](https://www.aafp.org/afp/2024/0900/palpitations) (2024); [Palpitations: A Practical Approach](https://doi.org/10.7759/cureus.97748) (2025)
- <sub>`primar-214`, checked by an AI acting as a specialist</sub>

**Order blood tests for palpitations with a normal ECG, or deal with a likely trigger first?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Thyroid, blood count and electrolyte tests / Stop the trigger and review / Screen for and treat panic / Blood tests plus trigger change
- *It depends on:* weight loss or heat intolerance, heavy periods or pallor, diuretic use, caffeine, stimulant or decongestant use, panic symptoms
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Palpitations: A Practical Approach](https://doi.org/10.7759/cureus.97748) (2025)
- <sub>`primar-215`, checked by an AI acting as a specialist</sub>

**Which heart rhythm monitor, and for how long, for unexplained palpitations?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* One or two day monitor / Two-week patch or event monitor / Smartwatch or handheld ECG during symptoms / Implanted recorder through cardiology
- *It depends on:* how often and how long attacks last, fainting, ability to trigger a recording, own smartwatch, known heart disease, coverage
- *AI:* ● recommends. Today: early research
- *Guidance to check:* HRS: ambulatory ECG monitoring; ACC/AHA/HRS: supraventricular tachycardia
- *Documents:* [Palpitations: Evaluation, Management, and Wearable Smart Devices](https://www.aafp.org/afp/2024/0900/palpitations) (2024); [Palpitations: A Practical Approach](https://doi.org/10.7759/cureus.97748) (2025)
- <sub>`primar-216`, checked by an AI acting as a specialist</sub>

**Reassure or investigate when a smartwatch tracing shows extra beats?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Reassure / Standard ECG in clinic / Standard ECG plus longer monitor and echocardiogram / Refer to cardiology
- *It depends on:* tracing quality after clinician review, how many extra beats, symptoms on exertion, known heart disease, family history of sudden death, electrolyte or drug cause
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA/ACC/HRS: ventricular arrhythmias and sudden cardiac death; HRS: mobile health technology in arrhythmia management
- *Documents:* [Palpitations: Evaluation, Management, and Wearable Smart Devices](https://www.aafp.org/afp/2024/0900/palpitations) (2024)
- <sub>`primar-217`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Patient message or result triage</b> (8)</summary>

**Act tonight on a portal message or questionnaire that hints at suicidal thoughts?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Phone now and assess risk / Emergency services or welfare check / Mobile crisis team or emergency department tonight / Crisis line and next-day visit once a call shows low risk
- *It depends on:* words used, plan and means, past attempts, alcohol or drugs, who is with the patient, time since sent
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* VA/DoD: suicide risk assessment and management
- *Documents:* [Clinical Practice Guideline for Assessment and Management of Patients at Risk for Suicide:…](https://www.healthquality.va.gov/guidelines/MH/srb/VADoD-CPG-Suicide-Risk-Provider-Summary-2024_Final_508.pdf) (2024)
- <sub>`primar-218`, checked by an AI acting as a specialist</sub>

**Phone the patient at once when a portal message mentions chest pain or sudden weakness?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Phone now and send an ambulance if ongoing / Same-day visit after a phone assessment / Request a welfare check when unreachable
- *It depends on:* exact symptom words, time sent and symptom onset, heart or stroke history, age, phone answered or not, who is with the patient
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`primar-219`, checked by an AI acting as a specialist</sub>

**Which visit for a new adult symptom phoned in: office, video, nurse advice or emergency?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Emergency care now / Office visit today / Routine office visit within days / Video or phone visit, or nurse advice with a call back
- *It depends on:* symptom and time of onset, warning signs, need for an exam or test, age and other illnesses, hearing, language or internet limits, transport
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`primar-322`, draft</sub>

**Send a patient to hospital tonight for an abnormal lab result that arrives after the clinic closes?**

- *When:* Diagnose · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Emergency department now / Phone assessment then repeat test in the morning / Change a medicine tonight and recheck
- *It depends on:* which test and how far from last value, symptoms now, drugs that explain it, sample problem such as red cell breakdown, distance and help at home
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Joint Commission: critical test results
- <sub>`primar-220`, checked by an AI acting as a specialist</sub>

**Escalate a referral that still has no appointment or report weeks later?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Call the specialist for an earlier slot / Send elsewhere / Electronic consult meanwhile / Cancel because it is no longer needed
- *It depends on:* reason and urgency, date sent, specialist wait, new or worse symptoms, insurance approval, patient still wants it
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IHI: closing the loop on referrals
- <sub>`primar-221`, checked by an AI acting as a specialist</sub>

**Keep chasing a patient who misses the visit booked for an abnormal test result?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Phone and rebook now / Letter plus portal message / Outreach worker or home visit / Record an informed refusal
- *It depends on:* how serious the result could be, days overdue, contact attempts so far, language or transport barriers, patient's understanding, stated refusal
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHRQ: laboratory testing follow-up in the office; Local policy
- <sub>`primar-222`, checked by an AI acting as a specialist</sub>

**Phone before a possible cancer result reaches the patient portal, or let it release?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Phone first, then release / Release with an explanatory message / Agree on the plan before the test is done
- *It depends on:* result and certainty, release timing under federal rules, patient's stated preference, support at home, next step already arranged
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* HHS: information blocking rule
- <sub>`primar-223`, checked by an AI acting as a specialist</sub>

**Send an AI-drafted reply to a patient, edit it, or phone instead?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Send after checking it against the chart / Edit then send / Discard and phone or arrange a visit
- *It depends on:* symptom in the message, match with the chart, drug or dose named, bad news in the reply, language and reading level, patient told about AI use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Patients accept AI-drafted portal messages, but only with clinician review](https://telehealth.org/news/patients-accept-ai-drafted-portal-messages-but-only-with-clinician-review/)
- <sub>`primar-224`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Persistent fatigue</b> (3)</summary>

**Order blood tests at the first visit for fatigue with a normal exam, or wait and recheck?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* focused blood tests now / recheck in about a month before testing / treat the likely sleep, mood or medicine cause first
- *It depends on:* duration, weight loss or fever, heavy periods or other blood loss, snoring and sleep hours, new medicines, low mood
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`primar-225`, checked by an AI acting as a specialist</sub>

**Stop testing or look further when fatigue persists and the first blood tests are normal?**

- *When:* Diagnose · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* stop testing and plan regular reviews / sleep study / treat depression or poor sleep / targeted second tests or referral
- *It depends on:* new physical signs, weight trend, snoring or sleepiness while driving, mood and alcohol, fatigue after exertion, age and cancer screening status
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AASM: diagnostic testing for obstructive sleep apnea; Local policy
- <sub>`primar-226`, checked by an AI acting as a specialist</sub>

**Give iron for fatigue when ferritin is low but hemoglobin is normal?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* iron tablets plus a search for the cause / intravenous iron if tablets fail or are not absorbed / no iron and look for another cause
- *It depends on:* ferritin level, inflammation marker, heavy periods, pregnancy or endurance sport, bowel symptoms or age needing a scope, past iron tolerance
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASH: diagnosis of iron deficiency
- *Documents:* [American Society of Hematology 2026 guidelines for diagnosis of iron deficiency](https://doi.org/10.1182/bloodadvances.2025015950) (2026)
- <sub>`primar-227`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Pneumonia</b> (3)</summary>

**Treat community-acquired pneumonia at home or send to hospital?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home antibiotics / Home with next-day review / Hospital
- *It depends on:* pneumonia severity score, oxygen level, confusion, blood pressure, other illnesses, support at home
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ATS/IDSA: community-acquired pneumonia in adults
- <sub>`primar-036`, checked by an AI acting as a specialist</sub>

**Change the antibiotic or send to hospital when pneumonia is no better after three days at home?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* hospital now / same-day X-ray and change of antibiotic / continue with next-day review
- *It depends on:* oxygen level, breathing rate and blood pressure, doses taken and kept down, first antibiotic, fluid around the lung, travel or tuberculosis risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATS/IDSA: community-acquired pneumonia in adults
- <sub>`primar-228`, checked by an AI acting as a specialist</sub>

**Order follow-up chest imaging after an adult recovers from pneumonia at home?**

- *When:* Hand over and follow up · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* no routine repeat imaging / chest X-ray after 6 to 8 weeks / chest CT / yearly lung cancer screening if eligible
- *It depends on:* age over 50, smoking, symptoms beyond six weeks, mass or collapse on the first film, repeated pneumonia in one spot, lung screening eligibility
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: Appropriateness Criteria for acute respiratory illness; ATS/IDSA: community-acquired pneumonia in adults
- *Documents:* [ACR Appropriateness Criteria® Acute Respiratory Illness in Immunocompetent Patients: 2024…](https://doi.org/10.1016/j.jacr.2025.02.014) (2025)
- <sub>`primar-229`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Polypharmacy</b> (4)</summary>

**Add a drug for a new symptom, or stop the drug that may be causing it?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stop or lower the suspect drug / Treat the symptom and keep the drug / Test for another cause first
- *It depends on:* timing after the last drug change, known side effects, danger of stopping, symptom severity, kidney function, other causes tested
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGS: Beers Criteria; Canadian Medication Appropriateness and Deprescribing Network: prescribing cascades
- <sub>`primar-230`, checked by an AI acting as a specialist</sub>

**Change a medicine another specialist started when it conflicts with the rest of the plan?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Call the specialist and agree on a change / Change now and inform the specialist / Continue with closer monitoring
- *It depends on:* harm happening now, original reason, bleeding or low blood pressure or low sodium, withdrawal risk, specialist reachable, patient view
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGS: care of older adults with multiple chronic conditions
- <sub>`primar-231`, checked by an AI acting as a specialist</sub>

**Stop a long-term sedative or strongly anticholinergic drug in an older adult?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Gradual taper / Stop at once when the drug causes no withdrawal / Swap to a safer drug / Continue with a review date
- *It depends on:* falls, memory problems, years of use, original reason, withdrawal risk, patient view
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AGS: Beers Criteria; ASAM: benzodiazepine tapering
- *Documents:* [Joint Clinical Practice Guideline on Benzodiazepine Tapering: Considerations When Risks…](https://doi.org/10.1007/s11606-025-09499-2) (2025)
- <sub>`primar-037`, checked by an AI acting as a specialist</sub>

**Which medicine to stop first at an older adult's yearly review?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stop drugs with no current reason / Taper the drug causing most harm / Lower doses for kidney function / Pharmacist-led review first
- *It depends on:* current reason for each drug, falls or bleeding or confusion, kidney function, withdrawal risk, life expectancy, what matters to the patient
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AGS: Beers Criteria; Canadian Medication Appropriateness and Deprescribing Network: deprescribing
- *Documents:* [American Geriatrics Society 2023 updated AGS Beers Criteria® for potentially inappropriate…](https://doi.org/10.1111/jgs.18372) (2023)
- <sub>`primar-232`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Prediabetes</b> (4)</summary>

**Retest for diabetes in one year or in three years after this result?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Retest in one year / Retest in three years / Retest within months / No routine retest
- *It depends on:* last A1c or glucose value, past gestational diabetes, weight gain, antipsychotic or steroid use, family history, polycystic ovary syndrome
- *AI:* ■ acts. Today: early research
- *Guidance to check:* ADA: Standards of Care in Diabetes; USPSTF: prediabetes and type 2 diabetes screening
- *Documents:* [The American Diabetes Association Releases the Standards of Care in Diabetes-2027](https://diabetes.org/newsroom/press-releases/american-diabetes-association-releases-standards-care-diabetes-2027) (2026)
- <sub>`primar-233`, checked by an AI acting as a specialist</sub>

**Add metformin or a weight-loss medicine to the lifestyle program for prediabetes?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Lifestyle program alone / Lifestyle program plus metformin / Lifestyle program plus weight-loss medicine
- *It depends on:* A1c and fasting glucose, body mass index, age, past gestational diabetes, weight change so far in the program, eGFR
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: Standards of Care in Diabetes; USPSTF: prediabetes and type 2 diabetes screening
- *Documents:* [The American Diabetes Association Releases the Standards of Care in Diabetes-2027](https://diabetes.org/newsroom/press-releases/american-diabetes-association-releases-standards-care-diabetes-2027) (2026)
- <sub>`primar-234`, checked by an AI acting as a specialist</sub>

**Refer to a group diabetes prevention program, a digital program or a dietitian?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* In-person group program / Online or app-based program / Dietitian visits / Clinic coaching only
- *It depends on:* A1c, body mass index, internet access and digital skills, work hours and transport, language, insurance coverage
- *AI:* ■ acts. Today: early research
- *Guidance to check:* ADA: Standards of Care in Diabetes; CDC: National Diabetes Prevention Program
- *Documents:* [The American Diabetes Association Releases the Standards of Care in Diabetes-2027](https://diabetes.org/newsroom/press-releases/american-diabetes-association-releases-standards-care-diabetes-2027) (2026)
- <sub>`primar-235`, checked by an AI acting as a specialist</sub>

**Treat mild prediabetes in an adult over 75, or leave it alone?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* No treatment and no label / Gentle activity and diet advice with yearly check / Lifestyle program / Add metformin
- *It depends on:* A1c level and trend, life expectancy, frailty or weight loss, body mass index, pill burden, patient priorities
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: Standards of Care in Diabetes; AGS: diabetes in older adults
- *Documents:* [The American Diabetes Association Releases the Standards of Care in Diabetes-2027](https://diabetes.org/newsroom/press-releases/american-diabetes-association-releases-standards-care-diabetes-2027) (2026)
- <sub>`primar-236`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Pregnancy</b> (6)</summary>

**Book urgent specialist care or a routine first visit after a new positive pregnancy test?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Routine prenatal booking / High-risk obstetric visit this week with a drug change today / Same-day assessment for pain or bleeding
- *It depends on:* diabetes or high blood pressure, epilepsy or past clots, harmful drug or alcohol taken now, past ectopic or preterm birth, pain or bleeding, weeks since last period
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: prepregnancy counseling; ADA: diabetes in pregnancy
- <sub>`primar-237`, checked by an AI acting as a specialist</sub>

**See today, or send in, a new mother whose home blood pressure is high?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Emergency obstetric care now / Same-day visit with blood tests and a tablet change / Recheck at rest and continue home readings
- *It depends on:* days since birth, how high and repeated, headache or vision change or breathlessness, preeclampsia in this pregnancy, current tablets, breastfeeding
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: postpartum hypertension; AHA: hypertension in pregnancy
- *Documents:* [Gestational Hypertension and Preeclampsia: ACOG Practice Bulletin, Number 222](https://doi.org/10.1097/aog.0000000000003891) (2020); [ACOG Committee Opinion No. 767: Emergent Therapy for Acute-Onset, Severe Hypertension During…](https://doi.org/10.1097/aog.0000000000003075) (2019)
- <sub>`primar-238`, checked by an AI acting as a specialist</sub>

**Send a patient with pain or bleeding in early pregnancy for same-day assessment?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Emergency department now / Same-day ultrasound and hormone level / Repeat hormone level in 2 days
- *It depends on:* pain severity, vital signs, weeks since last period, previous ectopic or tubal surgery, pregnancy hormone level, ultrasound access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: tubal ectopic pregnancy; ACOG: early pregnancy loss
- <sub>`primar-065`, checked by an AI acting as a specialist</sub>

**Treat a pregnant patient with fever and cough at home, or send to hospital?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Start antiviral treatment today with a call tomorrow / Chest X-ray and blood tests today / Hospital now by ambulance or car
- *It depends on:* oxygen level and breathing rate, pulse and blood pressure, weeks of pregnancy, baby's movements, asthma or immune suppression, flu or COVID-19 contact
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: influenza antivirals in pregnancy; ACOG: influenza in pregnancy
- *Documents:* [ACOG Committee Opinion No. 753: Assessment and Treatment of Pregnant Women With Suspected or…](https://doi.org/10.1097/aog.0000000000002872) (2018)
- <sub>`primar-239`, checked by an AI acting as a specialist</sub>

**Refer a well pregnant patient for counseling because her risk of depression is high?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Preventive cognitive behavioral or interpersonal therapy / Repeat questionnaires with no referral / Full assessment because symptoms are present
- *It depends on:* past depression, mild symptoms now, partner violence or little support, low income or young age, unplanned pregnancy, access and language
- *AI:* ● recommends. Today: early research
- *Guidance to check:* USPSTF: perinatal depression prevention; ACOG: perinatal mental health
- *Documents:* [Interventions to Prevent Perinatal Depression: US Preventive Services Task Force…](https://doi.org/10.1001/jama.2019.0007) (2019)
- *Also faced in:* [Psychiatry and addiction](psychiatry-and-addiction.md)
- <sub>`primar-316`, draft</sub>

**Which next step for a patient unsure about continuing a new pregnancy?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Private talk about all options with an early return visit / Dating ultrasound first / Prompt abortion care or referral / Begin prenatal care
- *It depends on:* weeks of pregnancy, state law and legal deadline, pressure from others, medical danger, how sure the patient is, travel and cost
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ACOG: abortion access and counseling
- <sub>`primar-240`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Pregnancy check before treatment</b> (1)</summary>

**Order a pregnancy test before this drug, vaccine, X-ray or device?**

- *When:* Choose tests · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Test now before going ahead / Go ahead on a clear history / Delay and retest in weeks / Choose a safer option
- *It depends on:* last period, contraception used reliably, recent sex, harm of the treatment in pregnancy, age, how urgent treatment is
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: contraceptive practice recommendations; FDA: pregnancy labeling
- <sub>`primar-366`, draft</sub>

</details>

<details>
<summary><b>Prostate cancer screening</b> (3)</summary>

**Order a PSA blood test after discussing benefits and harms?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Order PSA now / Set a later age or interval / Do not screen
- *It depends on:* age, family history, African ancestry, life expectancy, last PSA level, patient values
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACS: prostate cancer early detection; USPSTF: prostate cancer screening
- *Documents:* [American Cancer Society guideline for the early detection of prostate cancer, 2026](https://doi.org/10.3322/caac.70112) (2026)
- <sub>`primar-038`, checked by an AI acting as a specialist</sub>

**Act on a PSA that looks normal in a man taking finasteride or dutasteride?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Double the value and use the usual cutoff / Compare with the lowest value and refer on a confirmed rise / Repeat after steady use of the drug
- *It depends on:* months on the drug, missed doses, lowest PSA since starting, PSA before starting, prostate exam, family history or Black race
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA: early detection of prostate cancer; FDA: finasteride label
- *Documents:* [Early Detection of Prostate Cancer: AUA/SUO Guideline Part I: Prostate Cancer Screening](https://doi.org/10.1097/ju.0000000000003491) (2023)
- <sub>`primar-241`, checked by an AI acting as a specialist</sub>

**Repeat a mildly raised PSA, or refer to urology now?**

- *When:* Diagnose · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat PSA first / Prostate MRI or biomarker test after a confirmed rise / Refer to urology now for an abnormal exam or very high level
- *It depends on:* PSA level and trend, age, recent urine infection, prostate exam, drugs that lower PSA, family history or Black race
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACS: prostate cancer early detection; AUA: early detection of prostate cancer
- *Documents:* [American Cancer Society guideline for the early detection of prostate cancer, 2026](https://doi.org/10.3322/caac.70112) (2026)
- <sub>`primar-039`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Requested test without benefit</b> (5)</summary>

**Agree to a whole-body MRI scan for a healthy adult who asks for one?**

- *When:* Prevent and screen · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Decline and complete proven screening / Investigate the symptom or family risk instead / Agree after a talk about false alarms and who follows up
- *It depends on:* current symptoms, known cancer gene variant, usual screening up to date, anxiety about cancer, readiness for more tests, cost
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ACR: whole-body MRI screening
- <sub>`primar-242`, checked by an AI acting as a specialist</sub>

**Order the approved multi-cancer blood test for a patient who asks for it?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Decline and complete usual screening first / Order it on top of usual screening after a talk about limits / Investigate the symptom directly
- *It depends on:* age 50 or over, symptoms now, usual cancer screening up to date, cancer history, readiness for scans after a positive result, cost
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: Galleri multi-cancer detection test
- *Documents:* [First FDA Approval for Multi-Cancer Detection Blood Test for Adults Aged 50 and Older](https://www.fda.gov/news-events/press-announcements/first-fda-approval-multi-cancer-detection-blood-test-adults-aged-50-and-older) (2026)
- <sub>`primar-243`, checked by an AI acting as a specialist</sub>

**Order a broad vitamin, hormone or food-reaction panel for a patient who feels run down?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* History and exam without a panel / A few tests aimed at findings / Decline the panel and plan a review visit
- *It depends on:* weight loss or fever, diet and bowel disease, drugs and supplements, periods or erectile symptoms, mood and sleep, tests in the past year
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Choosing Wisely Canada: family medicine; Endocrine Society: vitamin D for prevention of disease
- <sub>`primar-244`, checked by an AI acting as a specialist</sub>

**Which work-up after a multi-cancer blood test reports a cancer signal?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Scans and scope aimed at the predicted organ / Whole-body PET-CT / Refer to a rapid cancer diagnosis clinic / Planned recheck when full work-up is clear
- *It depends on:* predicted organ, symptoms and exam, recent screening results, cancer history, kidney function for contrast scans, life expectancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: Galleri multi-cancer detection test
- *Documents:* [First FDA Approval for Multi-Cancer Detection Blood Test for Adults Aged 50 and Older](https://www.fda.gov/news-events/press-announcements/first-fda-approval-multi-cancer-detection-blood-test-adults-aged-50-and-older) (2026)
- <sub>`primar-245`, checked by an AI acting as a specialist</sub>

**What to do with a coronary calcium score the patient paid for privately?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Start or strengthen a statin after a full risk review / No drug when score and risk are low / Test for blocked arteries only when symptoms suggest it
- *It depends on:* score and percentile for age, chest pain or breathlessness, LDL level, diabetes, statin use now, bleeding risk
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACC/AHA: primary prevention of cardiovascular disease
- *Documents:* [2026 ACC/AHA multisociety Guideline on the Management of Dyslipidemia](https://www.jacc.org/doi/full/10.1016/j.jacc.2025.11.016) (2026)
- <sub>`primar-246`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Serious illness</b> (3)</summary>

**Ask a healthy adult to name a health care decision maker at this visit?**

- *When:* Prevent and screen · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Name one and complete the form now / Give information and return to it / Fuller planning talk because illness is present
- *It depends on:* age and planned surgery, family conflict or no close family, early memory change, existing document, state or provincial form, readiness to talk
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* CMS: advance care planning; NCP: quality palliative care
- <sub>`primar-247`, checked by an AI acting as a specialist</sub>

**Visit at home, send to hospital or call hospice when a homebound patient with advanced illness worsens?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Urgent home visit with treatment / Hospital-at-home program / Emergency department / Hospice visit today
- *It depends on:* stated goals and orders, reversible cause, symptom control, caregiver strain, oxygen level and alertness, night cover available
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCP: quality palliative care
- <sub>`primar-248`, checked by an AI acting as a specialist</sub>

**Raise goals of care and resuscitation wishes with a patient whose illness is advancing?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Discuss at this visit / Plan a visit with family present / Refer to palliative care
- *It depends on:* prognosis, recent hospital stays, functional decline, patient readiness, decision-making capacity, existing directive
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* NCP: quality palliative care; CMS: advance care planning
- <sub>`primar-066`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Several problems in one visit</b> (1)</summary>

**Which problem comes first when a patient brings a long list to a short visit?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start with the most dangerous item / Start with the patient's main worry / Agree two items now and book the rest / Extend the visit
- *It depends on:* red flags in any item, what worries the patient most, how long each has gone on, tests already due, chance of coming back soon
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAFP: visit agenda setting
- <sub>`primar-339`, draft</sub>

</details>

<details>
<summary><b>Sexually transmitted infection</b> (1)</summary>

**Treat for chlamydia and gonorrhea before test results are back?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Treat now / Wait for results / Treat as pelvic inflammatory disease
- *It depends on:* symptoms, known exposure, likelihood of return, pregnancy, drug allergy, pelvic tenderness
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: sexually transmitted infections treatment
- *Documents:* [Sexually Transmitted Infections Treatment Guidelines, 2021](https://doi.org/10.15585/mmwr.rr7004a1) (2021)
- <sub>`primar-040`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Shoulder pain</b> (3)</summary>

**Look for a heart, lung or belly cause when moving the arm does not bring on the shoulder pain?**

- *When:* Triage · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* ECG now and emergency transfer if abnormal or unwell / chest X-ray / neck exam and nerve tests / belly ultrasound
- *It depends on:* pain with exertion or sweating, breathlessness, smoking with arm numbness or small pupil, belly pain or fever, neck movement effect, vascular risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: evaluation and diagnosis of chest pain
- <sub>`primar-249`, checked by an AI acting as a specialist</sub>

**X-ray a shoulder that has hurt for weeks without injury, or start exercises first?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* exercises and pain relief without imaging / shoulder X-rays / X-rays then ultrasound or MRI for weakness
- *It depends on:* age, night pain or past cancer, loss of outward turning, weakness, earlier dislocation, weeks of exercise done
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: Appropriateness Criteria for chronic shoulder pain
- *Documents:* [ACR Appropriateness Criteria® Chronic Shoulder Pain: 2022 Update](https://doi.org/10.1016/j.jacr.2023.02.017) (2023)
- <sub>`primar-250`, checked by an AI acting as a specialist</sub>

**Start steroids for suspected polymyalgia over age 50, or test and refer first?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* same-week blood tests and fast rheumatology visit before steroids / start a low-dose steroid after blood tests / urgent high-dose treatment for signs of giant cell arteritis
- *It depends on:* both-sided stiffness and inflammation markers, headache with jaw pain or vision change, diabetes, how soon rheumatology can see them, infection or cancer signs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* EULAR/ACR: polymyalgia rheumatica; ACR/Vasculitis Foundation: giant cell arteritis
- *Documents:* [Recommendations for early referral of individuals with suspected polymyalgia rheumatica: an…](https://doi.org/10.1136/ard-2023-225134) (2024)
- <sub>`primar-251`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Sick child by phone</b> (5)</summary>

**Judge a child's rash from a photo, or insist on seeing the child?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Advice from the photo with a follow-up check / Clinic visit today with infection precautions / Emergency department now
- *It depends on:* fever and alertness, fades on pressure or not, skin pain or mouth sores, measles exposure and vaccines, new drug, age
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: pediatric telephone triage; CDC: measles clinical overview
- <sub>`primar-252`, checked by an AI acting as a specialist</sub>

**Keep a vomiting child at home with small sips, or have the child seen tonight?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home with oral rehydration and a call back / Clinic visit today / Emergency department now
- *It depends on:* age, hours since last urine, green or bloody vomit, belly pain or sleepiness, head injury or diabetes, able to keep sips down
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: pediatric telephone triage
- <sub>`primar-253`, checked by an AI acting as a specialist</sub>

**Send an ambulance, book today or advise home care when a coughing child breathes noisily on the phone?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Ambulance now / Emergency department by car / Clinic visit today / Home care with a call back
- *It depends on:* age, pauses or blue color, chest pulling in, speech and feeding, sudden choking, asthma or prematurity
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: pediatric telephone triage
- <sub>`primar-254`, checked by an AI acting as a specialist</sub>

**Which children with fever can stay home after a phone call, and who must be seen tonight?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Emergency department now / Clinic visit today / Home care with a planned call back
- *It depends on:* age in weeks or months, temperature and days, drinking and urine, alertness and breathing, vaccines and immune status, parent's level of worry
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: pediatric telephone triage; AAP: febrile infants 8 to 60 days old
- <sub>`primar-255`, checked by an AI acting as a specialist</sub>

**Prescribe an antibiotic for a child by phone or video when the parent asks for one?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Comfort care and safety advice / Examine or test in person first / Prescribe now / Delayed prescription with clear rules
- *It depends on:* age, days of symptoms, ear pain or discharge, breathing, known strep exposure, recent antibiotics or allergy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: outpatient antibiotic prescribing in children; AAP: judicious antibiotic use
- <sub>`primar-256`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Sinus infection</b> (2)</summary>

**Prescribe antibiotics for sinus symptoms, or watch and wait?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Symptom relief only / Delayed prescription / Antibiotics now / Urgent imaging or referral
- *It depends on:* days of symptoms, worsening after improvement, fever, facial swelling, immune suppression, patient expectation
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO-HNS: adult sinusitis; CDC: outpatient antibiotic prescribing in adults
- *Documents:* [Clinical Practice Guideline: Adult Sinusitis Update](https://doi.org/10.1002/ohn.1344) (2025)
- <sub>`primar-041`, checked by an AI acting as a specialist</sub>

**Change antibiotic, image or refer when sinus infection is no better after a week of treatment?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* recheck the diagnosis and stop antibiotics if viral or allergic / switch antibiotic / nasal endoscopy or CT / emergency department for eye or brain signs
- *It depends on:* eye swelling or double vision or severe headache, doses taken, pus seen in the nose, immune suppression, allergy to first-choice drugs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO-HNS: adult sinusitis
- *Documents:* [Clinical Practice Guideline: Adult Sinusitis Update](https://doi.org/10.1002/ohn.1344) (2025)
- <sub>`primar-257`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Skin lesion</b> (3)</summary>

**Which biopsy for a dark skin lesion in the clinic?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* remove it all with a narrow margin / deep shave of the whole lesion / punch the worst area of a large lesion / refer without biopsy
- *It depends on:* size, body site, flat or raised, suspicion of melanoma, clinician skill, dermatology wait
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAD: primary cutaneous melanoma
- *Documents:* [Guidelines of care for the management of primary cutaneous melanoma](https://doi.org/10.1016/j.jaad.2018.08.055) (2019)
- <sub>`primar-258`, checked by an AI acting as a specialist</sub>

**Refer, biopsy or watch a skin lesion that looks suspicious for cancer?**

- *When:* Diagnose · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch with photos / Biopsy in clinic / Urgent dermatology referral
- *It depends on:* change over time, border and color, size, personal or family skin cancer, age, dermatology wait
- *AI:* ● recommends. Today: authorized product, such as DermaSensor
- *Guidance to check:* AAD: primary cutaneous melanoma
- *Documents:* [Guidelines of care for the management of primary cutaneous melanoma](https://doi.org/10.1016/j.jaad.2018.08.055) (2019)
- *Also faced in:* [Dermatology](dermatology.md), [Oncology](oncology.md)
- <sub>`primar-067`, checked by an AI acting as a specialist</sub>

**Freeze a rough scaly sun spot in the clinic, or biopsy it first?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* freeze and recheck / biopsy first / field cream for many spots / refer to dermatology
- *It depends on:* thickness and tenderness, fast growth or bleeding, lip or ear site, immune suppression, past skin cancer, failed freezing
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAD: actinic keratosis
- *Documents:* [Guidelines of care for the management of actinic keratosis](https://doi.org/10.1016/j.jaad.2021.02.082) (2021)
- <sub>`primar-259`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Social needs</b> (4)</summary>

**Ask every patient about running short of food, or only when clues appear?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Screen everyone with a short tool / Ask when clues appear / Offer resource information to all without screening
- *It depends on:* clinic's ability to help, weight change or low glucose, children or pregnancy, recent job or benefit loss, patient privacy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* USPSTF: food insecurity screening; AAP: food insecurity
- *Documents:* [Screening for Food Insecurity: US Preventive Services Task Force Recommendation Statement](https://doi.org/10.1001/jama.2025.0879) (2025)
- <sub>`primar-260`, checked by an AI acting as a specialist</sub>

**Sign a letter that cutting off power or water would endanger this patient?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Sign today with the facts on file / Ask for more facts first / Decline and link to bill help
- *It depends on:* powered medical device at home, drug needing a refrigerator, infant or frail person in the home, state rules, date of shutoff, patient's consent
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* Local policy
- <sub>`primar-372`, draft</sub>

**Which change when cost makes a patient skip or stretch long-term medicines?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Switch to a cheaper equivalent / Assistance program or discount supply / Stop low-value drugs first
- *It depends on:* which drugs are skipped, danger of missed doses, insurance and copay, generic or combination options, program eligibility, low-value drugs on the list
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: Standards of Care in Diabetes; Local policy
- <sub>`primar-261`, checked by an AI acting as a specialist</sub>

**Offer a home visit, video visit or arranged ride when a patient keeps missing care?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Arranged ride to clinic / Video or phone visit / Home visit or community health worker / Mobile or street clinic
- *It depends on:* reason for missed visits, need for examination or tests, phone and internet access, mobility, insurance ride benefit, safety at home
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CMS: non-emergency medical transportation
- <sub>`primar-262`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Sore throat</b> (2)</summary>

**Send a throat culture after a negative rapid strep test?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* no further test / backup culture / repeat with a molecular test
- *It depends on:* age, rapid antigen or molecular test, strep risk score, past rheumatic fever, outbreak or close contact, quality of the swab
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: group A streptococcal pharyngitis; CDC: group A strep pharyngitis
- *Also faced in:* [Pathology and laboratory](pathology-and-laboratory.md)
- <sub>`primar-263`, checked by an AI acting as a specialist</sub>

**Swab for strep throat, treat, or do neither?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* No test and no antibiotic / Rapid or molecular strep test, treat if positive / Look for a deep neck infection
- *It depends on:* fever, cough, tonsil exudate, neck nodes, age, known exposure
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* IDSA: group A streptococcal pharyngitis; CDC: group A strep pharyngitis
- *Documents:* [2025 Clinical Practice Guideline Update by the Infectious Diseases Society of America on Group…](https://doi.org/10.1093/cid/ciaf668) (2026)
- *Also faced in:* [Emergency medicine](emergency-medicine.md)
- <sub>`primar-042`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Specialist referral</b> (2)</summary>

**Answer a specialist referral by electronic consult, or book a visit?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Electronic consult with a written plan / Urgent visit / Routine visit after first tests / Redirect to a better-suited clinic
- *It depends on:* question being asked, warning signs, tests already done, need for an exam or procedure, wait for a visit, language or internet limits
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Electronic consultations (E-consults) and their outcomes: a systematic review](https://doi.org/10.1093/jamia/ocz185) (2020)
- <sub>`primar-329`, draft</sub>

**Take a stable patient back from specialist follow-up into primary care?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Return with a written plan and fast route back / Shared follow-up with named tasks / Stay with the specialist
- *It depends on:* time stable, tests and drugs that need watching, who acts on results, relapse warning signs, route back to the specialist, patient's wish
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`primar-330`, draft</sub>

</details>

<details>
<summary><b>Standing orders</b> (1)</summary>

**Can this patient be treated under the nurse standing order without seeing a clinician?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Treat under the standing order / Ask the clinician on duty first / Book a visit today
- *It depends on:* symptoms fit the protocol, red flags, pregnancy, drug allergy, recent treatment for the same problem, age within the protocol
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`primar-338`, draft</sub>

</details>

<details>
<summary><b>Stopping cancer screening</b> (2)</summary>

**Stop cervical screening at 65 when past tests are missing or incomplete?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop / HPV test now and at a set interval / Self-collected HPV test / Continue under high-risk follow-up
- *It depends on:* HPV and smear results since 55, treated precancer, immune suppression or HIV, hysterectomy with cervix removed, life expectancy, self-collection acceptable
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACS: cervical cancer screening; USPSTF: cervical cancer screening
- *Documents:* [Self-collected vaginal specimens for human papillomavirus testing and guidance on screening…](https://doi.org/10.3322/caac.70041) (2026)
- <sub>`primar-264`, checked by an AI acting as a specialist</sub>

**Stop routine cancer screening in an older adult with limited life expectancy?**

- *When:* Prevent and screen · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Stop all screening / Stop selected tests / Continue
- *It depends on:* age, life expectancy, other illnesses, past screening results, patient wishes
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* USPSTF: colorectal cancer screening; ACP: cancer screening in average-risk adults
- *Documents:* [Screening for Colorectal Cancer: US Preventive Services Task Force Recommendation Statement](https://doi.org/10.1001/jama.2021.6238) (2021); [Colorectal cancer screening: An update to the American Cancer Society guideline, 2026](https://doi.org/10.3322/caac.70083) (2026); [Choosing Wisely: 10 Things Physicians and Patients Should Question](https://healthinaging.org/choosing-wisely)
- *Also faced in:* [Geriatrics and palliative care](geriatrics-and-palliative-care.md)
- <sub>`primar-043`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Subclinical hyperthyroidism</b> (1)</summary>

**Watch, investigate or treat a low TSH with normal thyroid hormone levels?**

- *When:* Diagnose · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat in two to three months / Lower the levothyroxine / Antibody test or thyroid scan / Refer for treatment
- *It depends on:* how low the TSH is on repeat, age, atrial fibrillation, bone density, levothyroxine or biotin use, pregnancy, nodules
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATA: hyperthyroidism and other causes of thyrotoxicosis
- *Documents:* [2016 American Thyroid Association Guidelines for Diagnosis and Management of Hyperthyroidism…](https://doi.org/10.1089/thy.2016.0229) (2016)
- *Also faced in:* [Endocrinology and diabetes](endocrinology-and-diabetes.md)
- <sub>`primar-265`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Subclinical hypothyroidism</b> (4)</summary>

**Repeat thyroid tests in weeks or months, or treat after one mildly raised TSH?**

- *When:* Diagnose · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat with thyroid antibodies in two to three months / Repeat within weeks / Remove a drug or supplement cause first / Treat without repeating
- *It depends on:* TSH level, free thyroid hormone, recent illness, amiodarone or lithium or biotin use, pregnancy or plans, past thyroid surgery or radiation
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATA: hypothyroidism in adults
- *Documents:* [Subclinical Hypothyroidism: Who Should Be Treated and Who Can Be Observed?](https://doi.org/10.7759/cureus.118302) (2026)
- <sub>`primar-266`, checked by an AI acting as a specialist</sub>

**Start levothyroxine for a mildly raised TSH in a patient trying to conceive?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Wait and repeat in four to six weeks / Start a low dose now / No treatment and test in early pregnancy
- *It depends on:* TSH on repeat, weeks able to wait, past miscarriage, fertility treatment planned, thyroid antibodies, past thyroid disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATA: thyroid disease in pregnancy; ACOG: thyroid disease in pregnancy
- *Documents:* [Subclinical Hypothyroidism: Who Should Be Treated and Who Can Be Observed?](https://doi.org/10.7759/cureus.118302) (2026); [Subclinical hypothyroidism in the infertile female population: a guideline](https://doi.org/10.1016/j.fertnstert.2023.12.038) (2024)
- <sub>`primar-267`, checked by an AI acting as a specialist</sub>

**Start levothyroxine when a mildly raised TSH is confirmed on repeat with normal thyroid hormone?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Monitor TSH at set intervals / Start levothyroxine / No further action
- *It depends on:* TSH level on repeat, age, symptoms, pregnancy or plans, thyroid antibodies, heart rhythm problems
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATA: hypothyroidism in adults
- *Documents:* [Subclinical Hypothyroidism: Who Should Be Treated and Who Can Be Observed?](https://doi.org/10.7759/cureus.118302) (2026)
- *Also faced in:* [Endocrinology and diabetes](endocrinology-and-diabetes.md)
- <sub>`primar-044`, checked by an AI acting as a specialist</sub>

**Try stopping levothyroxine started years ago for a borderline TSH?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop and recheck in six to eight weeks / Lower the dose stepwise / Continue
- *It depends on:* TSH before treatment, current dose and TSH, thyroid antibodies, past thyroid surgery or iodine treatment, atrial fibrillation or bone loss, patient view
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATA: hypothyroidism in adults
- <sub>`primar-268`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Swollen lymph node</b> (3)</summary>

**Which tests come before biopsy when lymph nodes are swollen in several areas?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* blood count with HIV, syphilis and mono tests / stop a suspected medicine and recheck / go straight to biopsy referral
- *It depends on:* fever and sore throat, new sexual partner, new medicine, joint pain or rash, blood count and spleen size, travel or animal contact
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: HIV testing; Local policy
- <sub>`primar-269`, checked by an AI acting as a specialist</sub>

**Image an armpit node that appears after a vaccine in the same arm, or recheck later?**

- *When:* Diagnose · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* recheck in a few weeks to months / ultrasound plus mammogram now / biopsy if it persists or looks abnormal
- *It depends on:* weeks since the vaccine, same or opposite side, breast lump, past breast cancer or lymphoma, mammogram due, node size
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Society of Breast Imaging: armpit nodes after vaccination
- <sub>`primar-270`, checked by an AI acting as a specialist</sub>

**Watch an enlarged armpit or groin node for a few weeks, or test now?**

- *When:* Diagnose · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* recheck in 3 to 4 weeks / ultrasound and blood count now / urgent biopsy referral
- *It depends on:* size and growth, weeks present, hard or fixed feel, night sweats or weight loss, skin wound or infection nearby, past cancer
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: Appropriateness Criteria for imaging of the axilla; Local policy
- <sub>`primar-271`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Teenager health visit</b> (4)</summary>

**Give a due vaccine to a teenager who comes without a parent or written consent?**

- *When:* Prevent and screen · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Phone the parent and vaccinate / Vaccinate on the teenager's own consent where the law allows / Postpone and book a visit
- *It depends on:* age, which vaccine, state or provincial consent law, reachable parent, recent exposure or outbreak, past reaction
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAP: confidentiality in adolescent care; Local policy
- *Documents:* [Confidentiality in the Care of Adolescents: Policy Statement](https://doi.org/10.1542/peds.2024-066326) (2024)
- <sub>`primar-272`, checked by an AI acting as a specialist</sub>

**See a teenager alone for part of the visit when the parent objects?**

- *When:* Triage · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* See alone after explaining the rules to both / Joint visit now with a private slot booked / Keep the parent present
- *It depends on:* age and maturity, reason for the visit, safety concern, state or provincial consent law, parent's worry, developmental disability
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAP: confidentiality in adolescent care; SAHM: confidential care
- *Documents:* [Confidentiality in the Care of Adolescents: Policy Statement](https://doi.org/10.1542/peds.2024-066326) (2024)
- <sub>`primar-273`, checked by an AI acting as a specialist</sub>

**Which next step when a teenager at a routine visit has lost weight and is skipping meals?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Hospital today / Blood tests and ECG today with weekly review / Eating disorder program or family-based treatment / Look for a bowel, thyroid or other medical cause
- *It depends on:* speed and amount of weight loss, heart rate and standing blood pressure, fainting, missed periods, vomiting or laxatives, suicidal thoughts
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: eating disorders in children and adolescents; SAHM: restrictive eating disorders
- *Documents:* [Medical Management of Restrictive Eating Disorders in Adolescents and Young Adults](https://doi.org/10.1016/j.jadohealth.2022.08.006) (2022)
- <sub>`primar-274`, checked by an AI acting as a specialist</sub>

**Which response when a teenager's depression questionnaire is positive at a routine visit?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Same-day safety assessment and crisis care / Clinical interview, support and recheck in weeks / Therapy referral with or without an antidepressant / Collaborative care or psychiatry referral
- *It depends on:* score and item on self-harm thoughts, plan or access to means, school and home function, substance use, bullying or abuse, parent involvement and privacy
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* USPSTF: depression and suicide risk screening in children and adolescents; AAP: adolescent depression in primary care
- *Documents:* [Screening for Depression and Suicide Risk in Children and Adolescents: US Preventive Services…](https://doi.org/10.1001/jama.2022.16946) (2022)
- <sub>`primar-275`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Tobacco use</b> (8)</summary>

**Is relapse likely enough to add extra calls after this quit date?**

- *When:* Prevent and screen · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Quitline or text program only / Add clinic calls in the first two weeks / Refer to an intensive program
- *It depends on:* past quit attempts, minutes to first cigarette, others smoking at home, depression or alcohol use, medicine in hand, stress ahead
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* USPSTF: tobacco cessation; CDC: quitline services
- <sub>`primar-373`, draft</sub>

**Add medicine to counseling for a teenager who vapes nicotine every day?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Counseling or text program alone / Add nicotine replacement / Add varenicline in an older teenager / Refer to a youth program
- *It depends on:* age, dependence signs, readiness to stop, mood or attention disorder, cannabis use, privacy wishes and parental consent
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: tobacco and nicotine use in adolescents; USPSTF: tobacco use in children and adolescents
- *Documents:* [UW-CTRI contributes to new guidelines to treat adolescent vaping](https://ctri.wisc.edu/2025/10/02/uw-ctri-contributes-to-new-guidelines-to-treat-adolescent-vaping/) (2025); [Varenicline for Youth Nicotine Vaping Cessation: A Randomized Clinical Trial](https://doi.org/10.1001/jama.2025.3810) (2025)
- *Also faced in:* [Psychiatry and addiction](psychiatry-and-addiction.md)
- <sub>`primar-276`, checked by an AI acting as a specialist</sub>

**Add nicotine replacement when counseling has not stopped smoking in pregnancy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* More counseling, with incentives if available / Nicotine replacement with supervision / Bupropion after specialist advice
- *It depends on:* weeks of pregnancy, cigarettes per day, past attempts, mood disorder, seizure history, patient view of the risks
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: tobacco and nicotine cessation during pregnancy; USPSTF: tobacco smoking cessation in adults
- <sub>`primar-277`, checked by an AI acting as a specialist</sub>

**Choose varenicline, combination nicotine replacement or bupropion for quitting smoking?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Varenicline, with or without a nicotine patch / Combination nicotine replacement / Bupropion / Counseling alone
- *It depends on:* nicotine dependence, seizure history, pregnancy, kidney function, past attempts, cost
- *AI:* ● recommends. Today: early research
- *Guidance to check:* VA/DoD: tobacco use treatment; ATS: pharmacologic treatment of tobacco dependence
- *Documents:* [Tobacco Use Treatment: Synopsis of the 2026 U.S. Department of Veterans Affairs and U.S.…](https://doi.org/10.7326/annals-26-01499) (2026)
- <sub>`primar-045`, checked by an AI acting as a specialist</sub>

**Start quit-smoking medicine in a person who is not ready to stop?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Varenicline while cutting down / Nicotine replacement while cutting down / Motivational talk only / Revisit at the next visit
- *It depends on:* willingness to cut down, cigarettes per day, past attempts, pregnancy, kidney function, seizure history
- *AI:* ● recommends. Today: early research
- *Guidance to check:* VA/DoD: tobacco use treatment; ATS: pharmacologic treatment of tobacco dependence
- *Documents:* [Tobacco Use Treatment: Synopsis of the 2026 U.S. Department of Veterans Affairs and U.S.…](https://doi.org/10.7326/annals-26-01499) (2026)
- *Also faced in:* [Psychiatry and addiction](psychiatry-and-addiction.md)
- <sub>`primar-278`, checked by an AI acting as a specialist</sub>

**Support an e-cigarette as a quitting aid when approved medicines have failed?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Retry approved medicines in combination / Support a full switch with an end date / Advise against e-cigarettes
- *It depends on:* medicines tried properly or not, age, pregnancy, cigarettes per day, lung or heart disease, plan to stop vaping later
- *AI:* ● recommends. Today: early research
- *Guidance to check:* USPSTF: tobacco smoking cessation in adults; CTFPHC: tobacco smoking in adults
- <sub>`primar-279`, checked by an AI acting as a specialist</sub>

**Which treatment for an adult who wants to stop vaping nicotine?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Varenicline / Nicotine replacement / Counseling or text program alone / Stepwise nicotine reduction
- *It depends on:* nicotine strength and time to first use, cigarettes as well, pregnancy, past attempts, kidney function, risk of return to smoking
- *AI:* ● recommends. Today: early research
- *Guidance to check:* VA/DoD: tobacco use treatment
- *Documents:* [Tobacco Use Treatment: Synopsis of the 2026 U.S. Department of Veterans Affairs and U.S.…](https://doi.org/10.7326/annals-26-01499) (2026)
- <sub>`primar-280`, checked by an AI acting as a specialist</sub>

**Extend, repeat or switch the quit-smoking medicine after a relapse?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Repeat the same medicine for longer / Switch medicine / Combine medicines / Add intensive counseling to any of these
- *It depends on:* which medicine and how long, doses missed, side effects, time to relapse, low mood or alcohol use, others smoking at home
- *AI:* ● recommends. Today: early research
- *Guidance to check:* VA/DoD: tobacco use treatment; ATS: pharmacologic treatment of tobacco dependence
- *Documents:* [Tobacco Use Treatment: Synopsis of the 2026 U.S. Department of Veterans Affairs and U.S.…](https://doi.org/10.7326/annals-26-01499) (2026)
- <sub>`primar-281`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Trainee and team supervision</b> (1)</summary>

**Ask the supervising doctor to see this patient before a trainee or new clinician sends them home?**

- *When:* Hand over and follow up · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* See the patient together now / Discuss by phone before the patient leaves / Go ahead and review the chart later
- *It depends on:* vital signs, how certain the diagnosis is, second visit for the same problem, high-risk complaint, clinician's experience, patient or family worry
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACGME: supervision of residents
- <sub>`primar-337`, draft</sub>

</details>

<details>
<summary><b>Transient neurological symptoms</b> (1)</summary>

**Send a patient whose stroke-like symptoms have resolved to the emergency department?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Emergency department now / Rapid-access clinic within 2 days / Outpatient work-up
- *It depends on:* hours since symptoms, weakness or speech loss, duration, atrial fibrillation, stroke risk score, same-day imaging access
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AHA/ASA: transient ischemic attack; Canadian Stroke Best Practices: secondary prevention of stroke
- *Documents:* [Diagnosis, Workup, Risk Reduction of Transient Ischemic Attack in the Emergency Department…](https://doi.org/10.1161/str.0000000000000418) (2023)
- <sub>`primar-046`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Trouble sleeping</b> (2)</summary>

**Treat poor sleep as insomnia, or test for sleep apnea, restless legs or low mood first?**

- *When:* Choose tests · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Sleep diary and insomnia therapy / Sleep study / Iron test for restless legs / Treat mood, pain or substance cause first
- *It depends on:* months of poor sleep, snoring and daytime sleepiness, urge to move the legs, mood, caffeine or alcohol or stimulant use, shift work
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* VA/DoD: chronic insomnia and obstructive sleep apnea
- *Documents:* [Clinical Practice Guideline for the Management of Chronic Insomnia Disorder and Obstructive…](https://www.healthquality.va.gov/HEALTHQUALITY/guidelines/CD/insomnia/I-OSA-CPG_2025-Guideline_final_20250915.pdf) (2025)
- <sub>`primar-282`, checked by an AI acting as a specialist</sub>

**Prescribe a sleeping tablet for a few nights during a sudden crisis, or avoid it?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Sleep advice and early review / Short supply of a sleep medicine / Treat acute stress or grief first
- *It depends on:* days without sleep, suicidal thoughts, alcohol or opioid use, sleep apnea, age and falls, pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`primar-283`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Type 2 diabetes</b> (14)</summary>

**Which patient with diabetes should the nurse call first from the overdue list?**

- *When:* Prevent and screen · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Phone this week / Book with pharmacist or educator / Text or letter reminder / Wait for the visit already booked
- *It depends on:* last A1c and date, emergency visits, insulin or sulfonylurea use, unfilled prescriptions, foot or eye disease, past response to calls
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAFP: panel management; CDC: diabetes care gaps
- <sub>`primar-355`, draft</sub>

**Send a clinic patient with a very high glucose to hospital, or start treatment here?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Emergency department now / Same-day blood tests and insulin start with a call tomorrow / Adjust tablets and review within days
- *It depends on:* glucose and ketone level, vomiting or belly pain, drowsiness or fast breathing, dehydration and blood pressure, SGLT2 inhibitor use or possible type 1, infection or missed insulin
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ADA: Standards of Care in Diabetes; ADA: hyperglycemic crises in adults
- *Documents:* [The American Diabetes Association Releases the Standards of Care in Diabetes-2027](https://diabetes.org/newsroom/press-releases/american-diabetes-association-releases-standards-care-diabetes-2027) (2026)
- <sub>`primar-284`, checked by an AI acting as a specialist</sub>

**Diagnose diabetes when A1c and glucose results disagree?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Start diabetes care / Repeat the abnormal test / Order a glucose tolerance test / Offer a diabetes prevention program
- *It depends on:* A1c, fasting glucose, anemia or recent transfusion, hemoglobin variant, kidney disease, symptoms
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: Standards of Care in Diabetes; USPSTF: prediabetes and type 2 diabetes screening
- *Documents:* [The American Diabetes Association Releases the Standards of Care in Diabetes-2027](https://diabetes.org/newsroom/press-releases/american-diabetes-association-releases-standards-care-diabetes-2027) (2026)
- <sub>`primar-047`, checked by an AI acting as a specialist</sub>

**Refer to an eye specialist after a retinal photo taken in clinic?**

- *When:* Diagnose · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Repeat photo in a year / Routine referral / Urgent referral / Retake image
- *It depends on:* image result, image quality, vision symptoms, pregnancy, diabetes duration, last eye exam
- *AI:* ● recommends. Today: authorized product, such as LumineticsCore
- *Guidance to check:* ADA: Standards of Care in Diabetes; AAO: diabetic retinopathy
- *Documents:* [12. Retinopathy, Neuropathy, and Foot Care: Standards of Care in Diabetes-2027](https://doi.org/10.2337/dc27-s012) (2027)
- <sub>`primar-048`, checked by an AI acting as a specialist</sub>

**Agree a tighter or looser A1c goal than usual in an adult with type 2 diabetes?**

- *When:* Risk and prognosis · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Agree a tighter goal / Keep the usual goal / Agree a looser goal
- *It depends on:* years with diabetes, drugs that cause low glucose, heart, kidney or eye complications, life expectancy, pregnancy plans, support and preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ADA: Standards of Care in Diabetes; VA/DoD: type 2 diabetes
- *Documents:* [The American Diabetes Association Releases the Standards of Care in Diabetes-2027](https://diabetes.org/newsroom/press-releases/american-diabetes-association-releases-standards-care-diabetes-2027) (2026)
- <sub>`primar-285`, checked by an AI acting as a specialist</sub>

**Recheck in a year or refer after a diabetic foot check in the clinic?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Yearly check with foot care advice / Podiatry with fitted shoes / Vascular tests / Same-day foot or emergency service
- *It depends on:* loss of feeling, foot pulses, deformity or callus, past ulcer or amputation, kidney failure, open wound, heat or redness
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ADA: Standards of Care in Diabetes; SVS: diabetic foot
- *Documents:* [The American Diabetes Association Releases the Standards of Care in Diabetes-2027](https://diabetes.org/newsroom/press-releases/american-diabetes-association-releases-standards-care-diabetes-2027) (2026)
- <sub>`primar-286`, checked by an AI acting as a specialist</sub>

**Add an SGLT2 inhibitor or a GLP-1 drug for heart or kidney protection regardless of A1c?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* SGLT2 inhibitor / GLP-1 drug / Both / Neither
- *It depends on:* heart failure, eGFR, urine albumin, vascular disease, weight, history of ketoacidosis
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: Standards of Care in Diabetes; ACP: newer pharmacologic treatments in type 2 diabetes
- *Documents:* [The American Diabetes Association Releases the Standards of Care in Diabetes-2027](https://diabetes.org/newsroom/press-releases/american-diabetes-association-releases-standards-care-diabetes-2027) (2026)
- *Also faced in:* [Endocrinology and diabetes](endocrinology-and-diabetes.md)
- <sub>`primar-049`, checked by an AI acting as a specialist</sub>

**Which medicine first for newly found type 2 diabetes without a very high A1c?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Metformin, alone or with a second drug / GLP-1 based medicine / SGLT2 inhibitor / Lifestyle plan with early recheck
- *It depends on:* A1c, heart, kidney or liver disease, body mass index, eGFR, pregnancy plans, cost and coverage
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: Standards of Care in Diabetes; ACP: newer pharmacologic treatments in type 2 diabetes
- *Documents:* [The American Diabetes Association Releases the Standards of Care in Diabetes-2027](https://diabetes.org/newsroom/press-releases/american-diabetes-association-releases-standards-care-diabetes-2027) (2026)
- <sub>`primar-287`, checked by an AI acting as a specialist</sub>

**Which step next when A1c stays high on three diabetes drugs?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Fix missed doses and side effects / Add or strengthen a GLP-1 based drug / Start basal insulin / Test for another diabetes type and refer
- *It depends on:* missed doses, thirst or weight loss, body mass index, GLP-1 drug already used or not, eGFR, low glucose risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: Standards of Care in Diabetes; VA/DoD: type 2 diabetes
- *Documents:* [The American Diabetes Association Releases the Standards of Care in Diabetes-2027](https://diabetes.org/newsroom/press-releases/american-diabetes-association-releases-standards-care-diabetes-2027) (2026)
- <sub>`primar-288`, checked by an AI acting as a specialist</sub>

**Change diabetes treatment before a course of steroid tablets at home?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Extra glucose checks only / Raise or add a short-term tablet / Short-term morning insulin / Avoid or shorten the steroid
- *It depends on:* steroid dose and days, current diabetes drugs, A1c, eGFR, home glucose testing, high glucose on past courses
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: Standards of Care in Diabetes
- *Documents:* [The American Diabetes Association Releases the Standards of Care in Diabetes-2027](https://diabetes.org/newsroom/press-releases/american-diabetes-association-releases-standards-care-diabetes-2027) (2026)
- <sub>`primar-289`, checked by an AI acting as a specialist</sub>

**Offer a glucose sensor to an adult with type 2 diabetes who does not use insulin?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Long-term sensor / Sensor for two weeks now and then / Fingerstick checks / A1c only
- *It depends on:* sulfonylurea use or low glucose episodes, A1c against goal, recent treatment change, willingness to act on readings, skin reaction, cost
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: Standards of Care in Diabetes; AAFP: Choosing Wisely home glucose testing
- *Documents:* [The American Diabetes Association Releases the Standards of Care in Diabetes-2027](https://diabetes.org/newsroom/press-releases/american-diabetes-association-releases-standards-care-diabetes-2027) (2026)
- *Also faced in:* [Endocrinology and diabetes](endocrinology-and-diabetes.md)
- <sub>`primar-290`, checked by an AI acting as a specialist</sub>

**Reduce sulfonylurea or insulin in an older adult with a low A1c?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Stop sulfonylurea / Reduce insulin / Swap to a lower-risk drug / Continue
- *It depends on:* A1c, low glucose episodes, kidney function, cognition, living alone, life expectancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: Standards of Care in Diabetes; AGS: Beers Criteria
- *Documents:* [The American Diabetes Association Releases the Standards of Care in Diabetes-2027](https://diabetes.org/newsroom/press-releases/american-diabetes-association-releases-standards-care-diabetes-2027) (2026); [American Geriatrics Society 2023 updated AGS Beers Criteria® for potentially inappropriate…](https://doi.org/10.1111/jgs.18372) (2023)
- *Also faced in:* [Geriatrics and palliative care](geriatrics-and-palliative-care.md)
- <sub>`primar-050`, checked by an AI acting as a specialist</sub>

**Stop diabetes drugs when A1c returns to normal after weight loss?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop all and recheck in three months / Stop drugs that cause lows first / Keep drugs that protect heart and kidney / Continue all
- *It depends on:* A1c on repeat tests, which drugs and their low glucose risk, heart failure or kidney disease, weight still changing, years with diabetes, anemia affecting A1c
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: Standards of Care in Diabetes
- *Documents:* [The American Diabetes Association Releases the Standards of Care in Diabetes-2027](https://diabetes.org/newsroom/press-releases/american-diabetes-association-releases-standards-care-diabetes-2027) (2026)
- <sub>`primar-291`, checked by an AI acting as a specialist</sub>

**Stop routine fingerstick checks in an adult with type 2 diabetes who takes no insulin?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop routine checks / Check only when ill or drugs change / Keep a short planned check period / Carry on daily
- *It depends on:* drugs that can cause lows, recent A1c, illness or steroid course, patient acts on the numbers, cost of strips
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAFP: Choosing Wisely; ADA: glucose monitoring
- <sub>`primar-354`, draft</sub>

</details>

<details>
<summary><b>Unclear rash</b> (3)</summary>

**See an adult today for a rash sent by photo, or treat by message?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* emergency department now / same-day visit / treat by message with warning signs explained / send photos to dermatology
- *It depends on:* fever or looks unwell, skin pain with blisters or mouth sores, spots that do not fade when pressed, new medicine, pregnancy or immune suppression, photo quality
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAD: teledermatology
- <sub>`primar-292`, checked by an AI acting as a specialist</sub>

**Scrape a ring-shaped scaly rash before treatment, or start antifungal cream?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* antifungal cream now / microscope scraping first / culture or resistance testing plus dermatology advice
- *It depends on:* earlier steroid cream, scalp or nail involvement, area covered, failed antifungal, travel or sexual contact, pets or contact sport
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: ringworm and resistant skin fungus
- <sub>`primar-293`, checked by an AI acting as a specialist</sub>

**Which steroid cream strength suits this rash, body site and age?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* mild steroid / medium-strength steroid / strong steroid for a short course / steroid-free prescription cream
- *It depends on:* face or palm or skin fold site, skin thickness, age, area to cover, weeks already used, fungal infection excluded
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAD: topical treatment of atopic dermatitis; AAD: topical treatment of psoriasis
- *Documents:* [Guidelines of care for the management of atopic dermatitis in adults with topical therapies](https://doi.org/10.1016/j.jaad.2022.12.029) (2023); [Joint AAD-NPF Guidelines of care for the management and treatment of psoriasis with topical…](https://doi.org/10.1016/j.jaad.2020.07.087) (2021)
- <sub>`primar-294`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Unexplained weight loss</b> (3)</summary>

**Which first tests for unintended weight loss when the exam gives no clue?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* blood, urine and stool blood tests plus chest X-ray / CT of chest, belly and pelvis at once / confirm the loss on a scale and recheck within weeks
- *It depends on:* percent lost and over how long, age, smoking, appetite and swallowing, bowel symptoms, low mood or alcohol
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`primar-295`, checked by an AI acting as a specialist</sub>

**Scan or scope further, or watch, when first tests for weight loss are normal?**

- *When:* Diagnose · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* weigh again and review over 3 to 6 months / CT of chest, belly and pelvis / endoscopy guided by symptoms
- *It depends on:* continued loss on repeat weights, age, smoking, abnormal inflammation marker or anemia, gut symptoms, overdue cancer screening
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`primar-296`, checked by an AI acting as a specialist</sub>

**Stop a medicine that blunts appetite before testing further in an older adult losing weight?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* stop or swap the medicine and reweigh / test for disease first / stop the medicine and test together
- *It depends on:* which medicine, when loss began compared with its start, swallowing and dental problems, low mood or memory loss, access to food, cancer warning signs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGS: Choosing Wisely on appetite loss in older adults
- *Documents:* [Choosing Wisely: 10 Things Physicians and Patients Should Question](https://healthinaging.org/choosing-wisely)
- <sub>`primar-297`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Unhealthy alcohol use</b> (5)</summary>

**Order an alcohol blood marker when reported drinking and the clinical picture disagree?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* No test, ask again without judgment / Blood phosphatidylethanol test / Start alcohol assessment without a marker
- *It depends on:* reported drinks, liver enzymes, red cell size, drugs that interact with alcohol, safety-critical work or transplant plans, patient agreement
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AASLD: alcohol-associated liver disease
- <sub>`primar-298`, checked by an AI acting as a specialist</sub>

**Give brief advice, assess for alcohol use disorder or start treatment after a positive alcohol screen?**

- *When:* Diagnose · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Brief advice with a recheck / Full assessment for alcohol use disorder / Offer medicine or program referral / Plan supervised withdrawal first
- *It depends on:* screening score, drinks per week and binges, loss of control or morning drinking, past withdrawal or seizures, pregnancy, liver disease or interacting drugs
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* USPSTF: unhealthy alcohol use screening and counseling; CRISM: high-risk drinking and alcohol use disorder
- *Documents:* [Screening and Behavioral Counseling Interventions to Reduce Unhealthy Alcohol Use in…](https://doi.org/10.1001/jama.2018.16789) (2018); [Screening for high-risk drinking and alcohol use disorder: update of the 2023 national…](https://doi.org/10.1503/cmaj.251759) (2026); [Canadian guideline for the clinical management of high-risk drinking and alcohol use disorder](https://doi.org/10.1503/cmaj.230715) (2023)
- *Also faced in:* [Psychiatry and addiction](psychiatry-and-addiction.md)
- <sub>`primar-299`, checked by an AI acting as a specialist</sub>

**Check for liver scarring in a heavy drinker whose liver enzymes are normal or slightly raised?**

- *When:* Risk and prognosis · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Fibrosis blood score first / Liver stiffness scan / Repeat enzymes after cutting down / Refer to liver clinic
- *It depends on:* years and amount of drinking, platelet count, fibrosis blood score, diabetes and obesity, viral hepatitis, signs of liver disease
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AASLD: noninvasive liver disease assessment; AGA: alcohol-associated liver disease
- <sub>`primar-300`, checked by an AI acting as a specialist</sub>

**Start a medicine for alcohol use disorder at this clinic visit, or refer to a program first?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start medicine today plus counseling and follow-up / Refer first and wait / Counseling alone
- *It depends on:* severity of the disorder, opioid use, kidney and liver function, withdrawal risk, pregnancy, stop or cut-down goal
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CRISM: high-risk drinking and alcohol use disorder; APA: pharmacological treatment of alcohol use disorder
- *Documents:* [Canadian guideline for the clinical management of high-risk drinking and alcohol use disorder](https://doi.org/10.1503/cmaj.230715) (2023)
- <sub>`primar-301`, checked by an AI acting as a specialist</sub>

**Tell a heavy drinker to stop driving, or report to the licensing agency?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Advise not driving and document it / Report to the agency / Refer for a fitness-to-drive assessment / Continue driving with a treatment plan
- *It depends on:* recent impaired driving, withdrawal seizures, commercial license, insight, treatment progress, state or provincial reporting law
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* Canadian Medical Association: fitness to drive; FMCSA: commercial driver medical standards
- <sub>`primar-302`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Unhealthy drug use</b> (1)</summary>

**Ask every adult about drug use, or only when a clue appears?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Short questionnaire for all adults / Ask when a clue appears / Full assessment because use is already disclosed
- *It depends on:* treatment service within reach, pregnancy and state reporting law, opioid or sedative prescribed, mental illness, privacy in the room, earlier answers
- *AI:* ● recommends. Today: early research
- *Guidance to check:* USPSTF: unhealthy drug use screening
- *Documents:* [Screening for Unhealthy Drug Use: US Preventive Services Task Force Recommendation Statement](https://doi.org/10.1001/jama.2020.8020) (2020)
- *Also faced in:* [Psychiatry and addiction](psychiatry-and-addiction.md)
- <sub>`primar-319`, draft</sub>

</details>

<details>
<summary><b>Urinary tract infection</b> (8)</summary>

**Change the catheter before taking urine from a catheter user at home with a new fever?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* new catheter then culture and antibiotics / sample from the current port and treat / look for another source first / send to hospital
- *It depends on:* days the catheter has been in, blockage, blood pressure and alertness, other fever source, past resistant culture, who can change it today
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: catheter-associated urinary tract infection; CDC: catheter-associated urinary tract infection prevention
- *Also faced in:* [Infectious disease](infectious-disease.md)
- <sub>`primar-303`, checked by an AI acting as a specialist</sub>

**Treat burning urination in a man as a bladder infection, or test for prostate or sexual infection?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* urine culture plus a short bladder course / urine culture plus a longer prostate course / add gonorrhea and chlamydia tests before treating
- *It depends on:* fever or pain behind the scrotum, discharge or new partner, weak stream or retention, catheter or recent procedure, tender prostate or testicle, past culture
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: complicated urinary tract infection; CDC: sexually transmitted infections treatment
- *Documents:* [Clinical Practice Guidelines by Infectious Diseases Society of America (IDSA): 2025 Guidelines…](https://doi.org/10.1093/cid/ciaf462) (2026)
- <sub>`primar-304`, checked by an AI acting as a specialist</sub>

**Repeat, treat or ignore a urine culture that grew mixed bacteria?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Ignore when well / Repeat with a cleaner sample / Treat on symptoms and review
- *It depends on:* symptoms now, pregnancy, how the sample was taken, antibiotic already started, catheter, urology procedure planned
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: urinary tract infection
- <sub>`primar-368`, draft</sub>

**Treat a woman's bladder infection symptoms by phone without a urine sample?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* antibiotic by phone / urine test and culture first / see in person / pain relief and wait a day or two
- *It depends on:* typical burning without vaginal discharge, fever or flank pain or vomiting, pregnancy, resistant or recent infection, diabetes or kidney problems
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: uncomplicated cystitis in women; AUA/CUA/SUFU: recurrent urinary infection in women
- *Documents:* [Recurrent Uncomplicated Urinary Tract Infections in Women: AUA/CUA/SUFU Guideline (full text)](https://www.auanet.org/documents/Guidelines/PDF/2025%20Guidelines/rUTI%20Update/rUTI%202025%20Unabridged%20Final.pdf) (2025)
- <sub>`primar-305`, checked by an AI acting as a specialist</sub>

**Treat bacteria in the urine of a patient without urinary symptoms?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No treatment / Treat / Repeat culture / Look for another cause
- *It depends on:* symptoms, pregnancy, planned urological procedure, catheter, new confusion, kidney transplant
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: asymptomatic bacteriuria; USPSTF: asymptomatic bacteriuria screening
- *Documents:* [Clinical Practice Guideline for the Management of Asymptomatic Bacteriuria: 2019 Update by the…](https://doi.org/10.1093/cid/ciy1121) (2019)
- *Also faced in:* [Infectious disease](infectious-disease.md)
- <sub>`primar-051`, checked by an AI acting as a specialist</sub>

**Which first antibiotic for a bladder infection in a woman who is not pregnant?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* nitrofurantoin / fosfomycin / trimethoprim-sulfamethoxazole / pivmecillinam, or gepotidacin or sulopenem when resistance limits choice
- *It depends on:* allergy, eGFR, past urine culture and recent antibiotics, local resistance, heart rhythm risk or interacting drugs, cost
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: uncomplicated cystitis in women; WikiGuidelines: urinary tract infections
- *Documents:* [Guidelines for the Prevention, Diagnosis, and Management of Urinary Tract Infections in…](https://doi.org/10.1001/jamanetworkopen.2024.44495) (2024); [Treatment of Antimicrobial Resistant Gram-Negative Infections](https://www.guidelinecentral.com/insights/aug-2026-idsa-treatmentofamrgramnegativeinfections-guideline-video/) (2026)
- <sub>`primar-306`, checked by an AI acting as a specialist</sub>

**Give a short or a longer antibiotic course to a woman with a kidney infection treated at home?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Short course with advice on when to call / Longer course for a slow response or weaker drug / Urgent scan or hospital review when not improving
- *It depends on:* drug chosen and culture result, response by day three, pregnancy, immune suppression, stone or blockage, past relapse
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: complicated urinary tract infection; ACP: short-course antibiotics in common infections
- *Documents:* [Clinical Practice Guidelines by Infectious Diseases Society of America (IDSA): 2025 Guidelines…](https://doi.org/10.1093/cid/ciaf462) (2026); [Appropriate Use of Short-Course Antibiotics in Common Infections: Best Practice Advice From…](https://doi.org/10.7326/M20-7355) (2021)
- <sub>`primar-327`, draft</sub>

**Switch antibiotics or look for another cause when bladder symptoms persist after treatment?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* culture and switch to match it / swab for vaginal or sexual infection / check emptying or scan the urinary tract / pain relief and watch if culture is negative
- *It depends on:* days since treatment ended, culture result, vaginal symptoms or new partner, blood in urine, fever or flank pain, bladder emptying
- *AI:* ● recommends. Today: early research
- *Guidance to check:* WikiGuidelines: urinary tract infections; AUA/CUA/SUFU: recurrent urinary infection in women
- *Documents:* [Guidelines for the Prevention, Diagnosis, and Management of Urinary Tract Infections in…](https://doi.org/10.1001/jamanetworkopen.2024.44495) (2024); [Recurrent Uncomplicated Urinary Tract Infections in Women: AUA/CUA/SUFU Guideline (full text)](https://www.auanet.org/documents/Guidelines/PDF/2025%20Guidelines/rUTI%20Update/rUTI%202025%20Unabridged%20Final.pdf) (2025)
- <sub>`primar-307`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Vaccination visit</b> (3)</summary>

**Give this adult's vaccine here, or send the patient to a pharmacy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Give here now / Send to a pharmacy and check the registry later / Order in and book a date
- *It depends on:* which part of insurance pays, vaccine in stock, likely to make the extra trip, past reaction, age limits for pharmacists
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* CMS: Medicare vaccine coverage; CDC: adult immunization
- <sub>`primar-361`, draft</sub>

**Give a due vaccine today when the patient has a mild illness or is on antibiotics?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Give today / Give some and hold the live one / Put off and book a date
- *It depends on:* fever and how unwell, which vaccine, live or not, recent immune globulin or steroid, chance of coming back, outbreak nearby
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: vaccine contraindications and precautions
- *Documents:* [Contraindications and Precautions, General Best Practices for Immunization](https://www.cdc.gov/vaccines/hcp/imz-best-practices/contraindications-precautions.html) (2024)
- <sub>`primar-359`, draft</sub>

**How long should this person stay in the clinic after a vaccine?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Leave after a short seated wait / Stay longer and lie down / Longer watch with allergy drugs at hand
- *It depends on:* past faint with needles, past allergic reaction, teenager, feels dizzy now, driving home, weight and age
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: general best practices for immunization
- *Documents:* [General Best Practice Guidelines for Immunization](https://www.cdc.gov/vaccines/hcp/acip-recs/general-recs/downloads/general-recs.pdf) (2022)
- <sub>`primar-360`, draft</sub>

</details>

<details>
<summary><b>Vaginal discharge</b> (2)</summary>

**Treat vaginal itch or discharge by phone, or swab or examine first?**

- *When:* Triage · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Treat as yeast by phone / Self-collected swab before treatment / Clinic exam this week / Same-day visit for pelvic pain or fever
- *It depends on:* pregnancy, pelvic pain or fever, new partner or infection risk, same symptoms confirmed before, episodes this year, diabetes or immune suppression
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: vaginal discharge; ACOG: vaginitis in nonpregnant patients
- *Documents:* [Sexually Transmitted Infections Treatment Guidelines, 2021](https://doi.org/10.15585/mmwr.rr7004a1) (2021)
- <sub>`primar-308`, checked by an AI acting as a specialist</sub>

**What next when vaginal itch goes on but the swabs are normal?**

- *When:* Diagnose · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stop irritants and use a plain moisturizer / Examine the vulva and biopsy a suspicious area / Vaginal estrogen for low-estrogen dryness / Yeast culture and a targeted drug
- *It depends on:* soap or cream use, white or scarred skin, menopause or breastfeeding, sores or a lump, yeast culture done, past eczema or psoriasis
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: vulvar skin disorders; ACOG: vaginitis in nonpregnant patients
- *Documents:* [Diagnosis and Management of Vulvar Skin Disorders: ACOG Practice Bulletin, Number 224](https://doi.org/10.1097/aog.0000000000003944) (2020)
- <sub>`primar-309`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Vague symptoms and cancer risk</b> (1)</summary>

**Refer for fast cancer tests when several vague symptoms together raise the risk of cancer?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Targeted tests led by the main symptom / Rapid diagnosis clinic or urgent specialist visit / Recheck in two to four weeks with a booked date
- *It depends on:* age and smoking, weight loss, new tiredness or night sweats, bloating or lasting pain, raised platelets or new diabetes, family history, how often the patient has come back
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* Local policy
- <sub>`primar-314`, draft</sub>

</details>

<details>
<summary><b>Vitamin supplements for prevention</b> (1)</summary>

**Advise stopping a daily multivitamin, vitamin E or beta carotene taken to prevent disease?**

- *When:* Prevent and screen · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Stop beta carotene or vitamin E / Leave a standard multivitamin as the patient's choice / Replace with the one nutrient needed / Check for drug interactions first
- *It depends on:* which product and dose, smoking, pregnancy plans, warfarin or cancer treatment, diet limits or bowel surgery, cost to the patient
- *AI:* ● recommends. Today: early research
- *Guidance to check:* USPSTF: vitamin supplements to prevent disease
- *Documents:* [Vitamin, Mineral, and Multivitamin Supplementation to Prevent Cardiovascular Disease and…](https://doi.org/10.1001/jama.2022.8970) (2022)
- <sub>`primar-310`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Walk-in and same-day care</b> (4)</summary>

**Which walk-in patient does the clinic nurse bring back first when several arrive at once?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Take straight to a room and get the clinician / Nurse assessment next / Wait in turn with a timed recheck
- *It depends on:* main complaint, vital signs, looks ill or in distress, age or pregnancy, weak immunity, time already waited
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`primar-332`, draft</sub>

**Who gets the last same-day visit of the afternoon when several callers want it?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Give the last slot / Nurse or video visit today / First slot tomorrow with warning signs explained / Send to urgent or emergency care
- *It depends on:* symptoms and red flags, how fast it is changing, age and other illness, can travel tomorrow, suits video or nurse care
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`primar-333`, draft</sub>

**Interrupt the clinician in another room for this vital sign or complaint found at check-in?**

- *When:* Triage · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Interrupt now / Recheck within minutes, then decide / Flag it for the coming visit
- *It depends on:* which vital sign and how far off, patient's usual values, symptoms with it, looks unwell, repeat reading, age or pregnancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`primar-334`, draft</sub>

**Wait for the patient's own doctor, or see another clinician sooner?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Book own doctor / Book another team member sooner / Nurse or video check now, then own doctor
- *It depends on:* how urgent the problem is, new or long-running problem, number of conditions, days until own doctor is free, patient's preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAFP: continuity of care
- <sub>`primar-335`, draft</sub>

</details>

<details>
<summary><b>Yearly check</b> (3)</summary>

**Deal with a new problem during the yearly wellness visit, or book a separate visit?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Deal with it now and explain any added charge / Start tests now and book follow-up / Finish the wellness visit and rebook the problem
- *It depends on:* how urgent the problem is, time left, extra cost to the patient, chance of coming back, preventive steps still undone
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* CMS: annual wellness visit
- <sub>`primar-340`, draft</sub>

**Order routine blood tests before a healthy adult's yearly check?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Order only screening tests that are due / Order tests for a named risk or drug / Order none this year
- *It depends on:* age, past results and dates, family history, current medicines, symptoms, patient's expectation
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAFP: Choosing Wisely; USPSTF: preventive screening recommendations
- <sub>`primar-341`, draft</sub>

**How often should a patient with stable long-term conditions come in?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Every three months / Twice a year / Once a year with remote checks between / Nurse or pharmacist visits between
- *It depends on:* control of each condition, number of conditions, medicines that need monitoring, recent hospital stay, self-care ability, travel burden
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`primar-342`, draft</sub>

</details>

## Documents behind this page

239 of 371 decisions name a document. When one of these changes, the decisions that use it need another look.

<details>
<summary>See all 184 documents</summary>

| Document | From | Decisions | How far AI read it |
| :--- | :--- | ---: | :--- |
| [The American Diabetes Association Releases the Standards of Care in Diabetes-2027](https://diabetes.org/newsroom/press-releases/american-diabetes-association-releases-standards-care-diabetes-2027) (2026) | ADA | 17 | AI saw it only in search results |
| [The 2025 AHA/ACC Hypertension Guidelines: Key Updates, Historical Context, and Clinical Implications](https://doi.org/10.1007/s11886-026-02413-0) (2026) | Review of AHA/ACC | 12 | AI opened the full text |
| [2026 ACC/AHA multisociety Guideline on the Management of Dyslipidemia](https://www.jacc.org/doi/full/10.1016/j.jacc.2025.11.016) (2026) | ACC/AHA | 11 | AI saw it only in search results |
| [CDC Clinical Practice Guideline for Prescribing Opioids for Pain - United States, 2022](https://doi.org/10.15585/mmwr.rr7103a1) (2022) | CDC | 7 | AI opened the full text |
| [2025 AHA/ACC/AANP/AAPA/ABC/ACCP/ACPM/AGS/AMA/ASPC/NMA/PCNA/SGIM Guideline for the Prevention, Detection, Evaluation, and Management of High Blood Pressure in Adults: A Report of the American College of Cardiology/American Heart Association Joint Committee on Clinical Practice Guidelines](https://doi.org/10.1016/j.jacc.2025.05.007) (2025) | AHA/ACC | 6 | AI saw it only in search results |
| [Recommended Adult Immunization Schedule for ages 19 years or older, United States, 2025](https://www.cdc.gov/vaccines/hcp/imz-schedules/adult-age.html) (2025) | CDC | 5 | AI saw it only in search results |
| [Colorectal cancer screening: An update to the American Cancer Society guideline, 2026](https://doi.org/10.3322/caac.70083) (2026) | ACS | 4 | AI read the summary |
| [Tobacco Use Treatment: Synopsis of the 2026 U.S. Department of Veterans Affairs and U.S. Department of Defense Clinical Practice Guideline](https://doi.org/10.7326/annals-26-01499) (2026) | VA/DoD | 4 | AI read the summary |
| [U.S. Selected Practice Recommendations for Contraceptive Use, 2024](https://doi.org/10.15585/mmwr.rr7303a1) (2024) | CDC | 4 | AI opened the full text |
| [2025 AHA/ACC/AANP/AAPA/ABC/ACCP/ACPM/AGS/AMA/ASPC/NMA/PCNA/SGIM Guideline for the Prevention, Detection, Evaluation and Management of High Blood Pressure in Adults: A Report of the American College of Cardiology/American Heart Association Joint Committee on Clinical Practice Guidelines](https://doi.org/10.1161/cir.0000000000001356) (2025) | AHA/ACC | 3 | AI read the summary |
| [2025 U.S. Department of Veterans Affairs and U.S. Department of Defense Clinical Practice Guideline for the Primary Care Management of Chronic Kidney Disease](https://doi.org/10.7326/annals-25-03499) (2026) | VA/DoD | 3 | AI read the summary |
| [A Synopsis of the 2025 U.S. Department of Veterans Affairs and U.S. Department of Defense Clinical Practice Guideline for the Primary Care Management of Asthma](https://doi.org/10.7326/annals-25-03080) (2026) | VA/DoD | 3 | AI read the summary |
| [ACR Appropriateness Criteria® Low Back Pain: 2021 Update](https://doi.org/10.1016/j.jacr.2021.08.002) (2021) | ACR | 3 | AI read the summary |
| [Alzheimer's Association clinical practice guideline for the Diagnostic Evaluation, Testing, Counseling, and Disclosure of Suspected Alzheimer's Disease and Related Disorders (DETeCD-ADRD): Executive summary of recommendations for primary care](https://doi.org/10.1002/alz.14333) (2025) | Alzheimer's Association | 3 | AI opened the full text |
| [Canadian Network for Mood and Anxiety Treatments (CANMAT) 2023 Update on Clinical Guidelines for Management of Major Depressive Disorder in Adults: Réseau canadien pour les traitements de l'humeur et de l'anxiété (CANMAT) 2023 : Mise à jour des lignes directrices cliniques pour la prise en charge du trouble dépressif majeur chez les adultes](https://doi.org/10.1177/07067437241245384) (2024) | CANMAT | 3 | AI opened the full text |
| [Confidentiality in the Care of Adolescents: Policy Statement](https://doi.org/10.1542/peds.2024-066326) (2024) | AAP | 3 | AI read the summary |
| [Palpitations: A Practical Approach](https://doi.org/10.7759/cureus.97748) (2025) | Review | 3 | AI opened the full text |
| [Palpitations: Evaluation, Management, and Wearable Smart Devices](https://www.aafp.org/afp/2024/0900/palpitations) (2024) | AAFP | 3 | AI saw it only in search results |
| [Pharmacologic treatment of obesity in adults: Standards of care in overweight and obesity](https://doi.org/10.1136/bmjdrc-2025-005729) (2026) | ADA Obesity Association | 3 | AI opened the full text |
| [Subclinical Hypothyroidism: Who Should Be Treated and Who Can Be Observed?](https://doi.org/10.7759/cureus.118302) (2026) | Review | 3 | AI opened the full text |
| [The ASAM National Practice Guideline for the Treatment of Opioid Use Disorder: 2020 Focused Update](https://doi.org/10.1097/adm.0000000000000633) (2020) | ASAM | 3 | AI saw it only in search results |
| [The clinician's guide to prevention and treatment of osteoporosis](https://doi.org/10.1007/s00198-021-05900-y) (2022) | BHOF | 3 | AI opened the full text |
| [2019 American College of Rheumatology/Arthritis Foundation Guideline for the Management of Osteoarthritis of the Hand, Hip, and Knee](https://doi.org/10.1002/art.41142) (2020) | ACR/Arthritis Foundation | 2 | AI read the summary |
| [2023 ACC/AHA/ACCP/HRS Guideline for the Diagnosis and Management of Atrial Fibrillation: A Report of the American College of Cardiology/American Heart Association Joint Committee on Clinical Practice Guidelines](https://doi.org/10.1161/cir.0000000000001193) (2024) | ACC/AHA/ACCP/HRS | 2 | AI opened the full text |
| [2026 AHA/ACC/ACS/ASNC/HRS/SCA/SCCT/SCMR/SVM Guideline for Perioperative Cardiovascular Management for Noncardiac Surgery: A Report of the American College of Cardiology/American Heart Association Joint Committee on Clinical Practice Guidelines](https://doi.org/10.1016/j.jacc.2026.06.017) (2026) | AHA/ACC and partners | 2 | AI read the summary |
| [ACR Appropriateness Criteria® Acute Respiratory Illness in Immunocompetent Patients: 2024 Update](https://doi.org/10.1016/j.jacr.2025.02.014) (2025) | ACR | 2 | AI read the summary |
| [ACR Appropriateness Criteria® Chronic Knee Pain: Update 2026](https://doi.org/10.1016/j.jacr.2026.05.002) (2026) | ACR | 2 | AI read the summary |
| [ACR Appropriateness Criteria® Palpable Breast Masses: 2022 Update](https://doi.org/10.1016/j.jacr.2023.02.013) (2023) | ACR | 2 | AI read the summary |
| [Altered Immunocompetence (General Best Practices for Immunization)](https://cdc.gov/vaccines/hcp/imz-best-practices/altered-immunocompetence.html) (2023) | CDC | 2 | AI saw it only in search results |
| [American Cancer Society guideline for the early detection of prostate cancer, 2026](https://doi.org/10.3322/caac.70112) (2026) | ACS | 2 | AI read the summary |
| [American Geriatrics Society 2023 updated AGS Beers Criteria® for potentially inappropriate medication use in older adults](https://doi.org/10.1111/jgs.18372) (2023) | AGS | 2 | AI opened the full text |
| [Canadian guideline for the clinical management of high-risk drinking and alcohol use disorder](https://doi.org/10.1503/cmaj.230715) (2023) | CRISM (Canada) | 2 | AI opened the full text |
| [Changes to CDC Vaccine Recommendations in 2025 and 2026](https://www.everycrsreport.com/files/2026-12-11_IN12684_d36d9b7b3d570de4f1810db6126a6b93fa773bc3.html) (2026) | CRS | 2 | AI opened the full text |
| [Choosing Wisely: 10 Things Physicians and Patients Should Question](https://healthinaging.org/choosing-wisely) | AGS | 2 | AI saw it only in search results |
| [Clinical Guidance for Outpatients With Acute Respiratory Illness at Higher Risk of Severe COVID-19 and/or Influenza](https://cdc.gov/flu/hcp/clinical-guidance/testing-guidance-for-outpatient.html) | CDC | 2 | AI saw it only in search results |
| [Clinical Practice Guideline for Assessment and Management of Patients at Risk for Suicide: Provider Summary](https://www.healthquality.va.gov/guidelines/MH/srb/VADoD-CPG-Suicide-Risk-Provider-Summary-2024_Final_508.pdf) (2024) | VA/DoD | 2 | AI opened the full text |
| [Clinical Practice Guideline: Adult Sinusitis Update](https://doi.org/10.1002/ohn.1344) (2025) | American Academy of Otolaryngology-Head and Neck Surgery | 2 | AI read the summary |
| [Clinical Practice Guidelines by Infectious Diseases Society of America (IDSA): 2025 Guidelines on Management and Treatment of Complicated Urinary Tract Infections--Duration of Antibiotics for Complicated UTI](https://doi.org/10.1093/cid/ciaf462) (2026) | IDSA | 2 | AI read the summary |
| [Diagnosis and Treatment of Low Back Pain: Synopsis of the 2021 US Department of Veterans Affairs and US Department of Defense Clinical Practice Guideline](https://doi.org/10.1097/phm.0000000000002356) (2024) | VA/DoD | 2 | AI read the summary |
| [First FDA Approval for Multi-Cancer Detection Blood Test for Adults Aged 50 and Older](https://www.fda.gov/news-events/press-announcements/first-fda-approval-multi-cancer-detection-blood-test-adults-aged-50-and-older) (2026) | FDA | 2 | AI saw it only in search results |
| [Gestational Hypertension and Preeclampsia: ACOG Practice Bulletin, Number 222](https://doi.org/10.1097/aog.0000000000003891) (2020) | ACOG | 2 | AI read the summary |
| [Guidelines for the Prevention, Diagnosis, and Management of Urinary Tract Infections in Pediatrics and Adults: A WikiGuidelines Group Consensus Statement](https://doi.org/10.1001/jamanetworkopen.2024.44495) (2024) | WikiGuidelines | 2 | AI read the summary |
| [Guidelines of care for the management of primary cutaneous melanoma](https://doi.org/10.1016/j.jaad.2018.08.055) (2019) | AAD | 2 | AI read the summary |
| [Joint Clinical Practice Guideline on Benzodiazepine Tapering: Considerations When Risks Outweigh Benefits](https://doi.org/10.1007/s11606-025-09499-2) (2025) | ASAM and nine partner societies | 2 | AI opened the full text |
| [Pharmacologic Treatment for Migraine Prevention in Adults Practice Guideline Recommendations: Report of the AAN Guidelines Subcommittee and the American Headache Society](https://doi.org/10.1111/head.70199) (2026) | AAN/AHS | 2 | AI read the summary |
| [Pharmacologic Treatment of Primary Osteoporosis or Low Bone Mass to Prevent Fractures in Adults: A Living Clinical Guideline From the American College of Physicians](https://doi.org/10.7326/m22-1034) (2023) | ACP | 2 | AI opened the full text |
| [Recurrent Uncomplicated Urinary Tract Infections in Women: AUA/CUA/SUFU Guideline (full text)](https://www.auanet.org/documents/Guidelines/PDF/2025%20Guidelines/rUTI%20Update/rUTI%202025%20Unabridged%20Final.pdf) (2025) | AUA/CUA/SUFU | 2 | AI saw it only in search results |
| [STI Screening Recommendations](https://www.cdc.gov/std/treatment-guidelines/screening-recommendations.htm) | CDC | 2 | AI saw it only in search results |
| [Screening for Anxiety Disorders in Adults: US Preventive Services Task Force Recommendation Statement](https://doi.org/10.1001/jama.2023.9301) (2023) | USPSTF | 2 | AI read the summary |
| [Screening for Breast Cancer: US Preventive Services Task Force Recommendation Statement](https://doi.org/10.1001/jama.2024.5534) (2024) | USPSTF | 2 | AI read the summary |
| [Screening for Colorectal Cancer: US Preventive Services Task Force Recommendation Statement](https://doi.org/10.1001/jama.2021.6238) (2021) | USPSTF | 2 | AI read the summary |
| [Screening for Lung Cancer: US Preventive Services Task Force Recommendation Statement](https://doi.org/10.1001/jama.2021.1117) (2021) | USPSTF | 2 | AI read the summary |
| [Screening for Osteoporosis to Prevent Fractures: US Preventive Services Task Force Recommendation Statement](https://doi.org/10.1001/jama.2024.27154) (2025) | USPSTF | 2 | AI read the summary |
| [Screening for lung cancer: 2023 guideline update from the American Cancer Society](https://doi.org/10.3322/caac.21811) (2024) | ACS | 2 | AI read the summary |
| [Self-collected vaginal specimens for human papillomavirus testing and guidance on screening exit: An update to the American Cancer Society cervical cancer screening guideline](https://doi.org/10.3322/caac.70041) (2026) | ACS | 2 | AI read the summary |
| [Sexually Transmitted Infections Treatment Guidelines, 2021](https://doi.org/10.15585/mmwr.rr7004a1) (2021) | CDC | 2 | AI opened the full text |
| [VA/DoD Clinical Practice Guideline for the Use of Opioids in the Management of Chronic Pain](https://www.healthquality.va.gov/guidelines/Pain/cot/VADoDOpioidsCPG.pdf) (2022) | VA/DoD | 2 | AI saw it only in search results |
| [12. Retinopathy, Neuropathy, and Foot Care: Standards of Care in Diabetes-2027](https://doi.org/10.2337/dc27-s012) (2027) | ADA | 1 | AI read the summary |
| [2016 American Thyroid Association Guidelines for Diagnosis and Management of Hyperthyroidism and Other Causes of Thyrotoxicosis](https://doi.org/10.1089/thy.2016.0229) (2016) | ATA | 1 | AI read the summary |
| [2017 ACC/AHA/HRS Guideline for the Evaluation and Management of Patients With Syncope: Executive Summary: A Report of the American College of Cardiology/American Heart Association Task Force on Clinical Practice Guidelines and the Heart Rhythm Society](https://doi.org/10.1161/cir.0000000000000498) (2017) | ACC/AHA/HRS | 1 | AI saw it only in search results |
| [2020 ACC/AHA Guideline for the Management of Patients With Valvular Heart Disease](https://www.ahajournals.org/doi/10.1161/CIR.0000000000000923) (2021) | ACC/AHA | 1 | AI opened the full text |
| [2021 AHA/ACC/ASE/CHEST/SAEM/SCCT/SCMR Guideline for the Evaluation and Diagnosis of Chest Pain: A Report of the American College of Cardiology/American Heart Association Joint Committee on Clinical Practice Guidelines](https://doi.org/10.1161/cir.0000000000001029) (2021) | AHA/ACC/ASE/CHEST/SAEM/SCCT/SCMR | 1 | AI read the summary |
| [2022 American Society for Metabolic and Bariatric Surgery (ASMBS) and International Federation for the Surgery of Obesity and Metabolic Disorders (IFSO): Indications for Metabolic and Bariatric Surgery](https://doi.org/10.1016/j.soard.2022.08.013) (2022) | ASMBS/IFSO | 1 | AI read the summary |
| [2023 U.S. Department of Veterans Affairs and U.S. Department of Defense Clinical Practice Guideline for the Management of Headache](https://doi.org/10.7326/annals-24-00551) (2024) | VA/DoD | 1 | AI read the summary |
| [2025 Clinical Practice Guideline Update by the Infectious Diseases Society of America on Group A Streptococcal Pharyngitis: Risk Assessment Using Clinical Scoring Systems in Children and Adults](https://doi.org/10.1093/cid/ciaf668) (2026) | IDSA | 1 | AI read the summary |
| [2026 ACC/AHA/AACVPR/ABC/ACPM/ADA/AGS/APhA/ASPC/NLA/PCNA Guideline on the Management of Dyslipidemia: A Report of the American College of Cardiology/American Heart Association Joint Committee on Clinical Practice Guidelines](https://doi.org/10.1161/cir.0000000000001423) (2026) | ACC/AHA | 1 | AI read the summary |
| [2026 REPORT Global Strategy for the Diagnosis, Management, and Prevention of (COPD; title cut in search result)](https://goldcopd.org/wp-content/uploads/2026/01/GOLD-REPORT-2026-v1.3-8Dec2025_WMV2.pdf) (2026) | GOLD | 1 | AI saw it only in search results |
| [AAOS Clinical Practice Guideline Summary: Management of Osteoarthritis of the Knee (Nonarthroplasty), Third Edition](https://doi.org/10.5435/jaaos-d-21-01233) (2022) | AAOS | 1 | AI read the summary |
| [ACG Clinical Guideline: Evaluation of Abnormal Liver Chemistries](https://doi.org/10.1038/ajg.2016.517) (2017) | ACG | 1 | AI read the summary |
| [ACOG Committee Opinion No. 753: Assessment and Treatment of Pregnant Women With Suspected or Confirmed Influenza](https://doi.org/10.1097/aog.0000000000002872) (2018) | ACOG | 1 | AI read the summary |
| [ACOG Committee Opinion No. 767: Emergent Therapy for Acute-Onset, Severe Hypertension During Pregnancy and the Postpartum Period](https://doi.org/10.1097/aog.0000000000003075) (2019) | ACOG | 1 | AI read the summary |
| [ACOG Practice Bulletin No. 203: Chronic Hypertension in Pregnancy](https://doi.org/10.1097/aog.0000000000003020) (2019) | ACOG | 1 | AI read the summary |
| [ACOG updates cervical cancer screening guidance to include self-collection option (news report)](https://www.healio.com/news/womens-health-ob-gyn/20260424/acog-updates-cervical-cancer-screening-guidance-to-include-selfcollection-option) (2026) | ACOG | 1 | AI saw it only in search results |
| [ACR Appropriateness Criteria® Abnormal Liver Function Tests](https://doi.org/10.1016/j.jacr.2023.08.023) (2023) | ACR | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Breast Imaging During Lactation](https://doi.org/10.1016/j.jacr.2026.03.002) (2026) | ACR | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Chronic Extremity Joint Pain-Suspected Inflammatory Arthritis, Crystalline Arthritis, or Erosive Osteoarthritis: 2022 Update](https://doi.org/10.1016/j.jacr.2023.02.020) (2023) | ACR | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Chronic Shoulder Pain: 2022 Update](https://doi.org/10.1016/j.jacr.2023.02.017) (2023) | ACR | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Dementia: 2024 Update](https://doi.org/10.1016/j.jacr.2025.02.031) (2025) | ACR | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Dizziness and Ataxia: 2023 Update](https://doi.org/10.1016/j.jacr.2024.02.018) (2024) | ACR | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Evaluation of Nipple Discharge: 2022 Update](https://doi.org/10.1016/j.jacr.2022.09.020) (2022) | ACR | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Headache: 2022 Update](https://doi.org/10.1016/j.jacr.2023.02.018) (2023) | ACR | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Management of Vertebral Compression Fractures: 2022 Update](https://doi.org/10.1016/j.jacr.2023.02.015) (2023) | ACR | 1 | AI read the summary |
| [AGA Clinical Practice Guidelines on the Laboratory Evaluation of Functional Diarrhea and Diarrhea-Predominant Irritable Bowel Syndrome in Adults (IBS-D)](https://doi.org/10.1053/j.gastro.2019.07.004) (2019) | AGA | 1 | AI saw it only in search results |
| [AGA Clinical Practice Update on Current Role of Blood Tests for Colorectal Cancer Screening: Commentary](https://doi.org/10.1016/j.cgh.2025.04.003) (2025) | AGA | 1 | AI read the summary |
| [AGA Clinical Practice Update on De-Prescribing of Proton Pump Inhibitors: Expert Review](https://doi.org/10.1053/j.gastro.2021.12.247) (2022) | AGA | 1 | AI read the summary |
| [AGA Clinical Practice Update on Risk Stratification for Colorectal Cancer Screening and Post-Polypectomy Surveillance: Expert Review](https://doi.org/10.1053/j.gastro.2023.06.033) (2023) | AGA | 1 | AI opened the full text |
| [ASAM Clinical Considerations: Buprenorphine Treatment of Opioid Use Disorder for Individuals Using High-potency Synthetic Opioids](https://doi.org/10.1097/adm.0000000000001202) (2023) | ASAM | 1 | AI read the summary |
| [Academy of Breastfeeding Medicine Clinical Protocol #36: The Mastitis Spectrum, Revised 2022](https://doi.org/10.1089/bfm.2022.29207.kbm) (2022) | Academy of Breastfeeding Medicine | 1 | AI read the summary |
| [Alzheimer's Association Clinical Practice Guideline on the use of blood-based biomarkers in the diagnostic workup of suspected Alzheimer's disease within specialized care settings](https://doi.org/10.1002/alz.70535) (2025) | Alzheimer's Association | 1 | AI read the summary |
| [American Association of Clinical Endocrinology Consensus Statement: Algorithm for the Evaluation and Treatment of Adults with Obesity/Adiposity-Based Chronic Disease - 2025 Update](https://doi.org/10.1016/j.eprac.2025.07.017) (2025) | AACE | 1 | AI read the summary |
| [American Society of Breast Surgeons, Society of Breast Imaging, and College of American Pathology 2025 Guidelines for the Management of Infectious and Inflammatory Lesions of the Breast](https://doi.org/10.1001/jamasurg.2026.0613) (2026) | American Society of Breast Surgeons; SBI; CAP | 1 | AI read the summary |
| [American Society of Hematology 2018 guidelines for management of venous thromboembolism: diagnosis of venous thromboembolism](https://doi.org/10.1182/bloodadvances.2018024828) (2018) | ASH | 1 | AI read the summary |
| [American Society of Hematology 2026 guidelines for diagnosis of iron deficiency](https://doi.org/10.1182/bloodadvances.2025015950) (2026) | ASH | 1 | AI opened the full text |
| [Antiplatelet Therapy in the Management of Atherosclerotic Cardiovascular Disease: 2026 ACC Scientific Statement: A Report of the American College of Cardiology](https://doi.org/10.1016/j.jacc.2026.05.037) (2026) | ACC | 1 | AI read the summary |
| [Appropriate Use of Short-Course Antibiotics in Common Infections: Best Practice Advice From the American College of Physicians](https://doi.org/10.7326/M20-7355) (2021) | ACP | 1 | AI read the summary |
| [As-needed inhaled corticosteroids in asthma: an official American Thoracic Society Clinical Practice Guideline](https://doi.org/10.1093/ajrccm/aamag577) (2027) | ATS | 1 | AI read the summary |
| [Canadian Cardiovascular Society 2023 Guidelines on the Fitness to Drive](https://doi.org/10.1016/j.cjca.2023.09.033) (2024) | CCS | 1 | AI read the summary |
| [Canadian clinical practice guidelines for the management of anxiety, posttraumatic stress and obsessive-compulsive disorders](https://doi.org/10.1186/1471-244x-14-s1-s1) (2014) | Anxiety Disorders Association of Canada | 1 | AI read the summary |
| [Cardiovascular outcomes in adults with hypertension with evening versus morning dosing of usual antihypertensives in the UK (TIME study): a prospective, randomised, open-label, blinded-endpoint clinical trial](https://doi.org/10.1016/S0140-6736%2822%2901786-X) (2022) | TIME trial | 1 | AI read the summary |
| [Clinical Policy: Critical Issues in the Management of Adult Patients Presenting to the Emergency Department With Mild Traumatic Brain Injury: Approved by ACEP Board of Directors, February 1, 2023 Clinical Policy Endorsed by the Emergency Nurses Association (April 5, 2023)](https://doi.org/10.1016/j.annemergmed.2023.01.014) (2023) | ACEP | 1 | AI read the summary |
| [Clinical Practice Guideline (Update): Earwax (Cerumen Impaction)](https://doi.org/10.1177/0194599816671491) (2017) | AAO-HNS | 1 | AI read the summary |
| [Clinical Practice Guideline Revision: Management of Hyperbilirubinemia in the Newborn Infant 35 or More Weeks of Gestation](https://doi.org/10.1542/peds.2022-058859) (2022) | AAP | 1 | AI saw it only in search results |
| [Clinical Practice Guideline for Diagnosis and Management of Faltering Weight](https://doi.org/10.1542/peds.2025-075764) (2026) | AAP/NASPGHAN | 1 | AI read the summary |
| [Clinical Practice Guideline for the Diagnosis, Evaluation, and Treatment of Attention-Deficit/Hyperactivity Disorder in Children and Adolescents](https://doi.org/10.1542/peds.2019-2528) (2019) | AAP | 1 | AI read the summary |
| [Clinical Practice Guideline for the Management of Asymptomatic Bacteriuria: 2019 Update by the Infectious Diseases Society of America](https://doi.org/10.1093/cid/ciy1121) (2019) | IDSA | 1 | AI read the summary |
| [Clinical Practice Guideline for the Management of Chronic Insomnia Disorder and Obstructive Sleep Apnea](https://www.healthquality.va.gov/HEALTHQUALITY/guidelines/CD/insomnia/I-OSA-CPG_2025-Guideline_final_20250915.pdf) (2025) | VA/DoD | 1 | AI opened the full text |
| [Clinical Practice Guideline: Benign Paroxysmal Positional Vertigo (Update)](https://doi.org/10.1177/0194599816689667) (2017) | AAO-HNS | 1 | AI read the summary |
| [Clinical Screening and Diagnosis for Hepatitis C](https://www.cdc.gov/hepatitis/hcv/labtesting.htm) | CDC | 1 | AI saw it only in search results |
| [Contraindications and Precautions, General Best Practices for Immunization](https://www.cdc.gov/vaccines/hcp/imz-best-practices/contraindications-precautions.html) (2024) | CDC | 1 | AI saw it only in search results |
| [Development and Validation of the American Heart Association's PREVENT Equations](https://doi.org/10.1161/CIRCULATIONAHA.123.067626) (2024) | AHA | 1 | AI read the summary |
| [Diagnosis and Management of Community-acquired Pneumonia: An Official American Thoracic Society Clinical Practice Guideline](https://doi.org/10.1164/rccm.202507-1692st) (2026) | ATS | 1 | AI read the summary |
| [Diagnosis and Management of Vulvar Skin Disorders: ACOG Practice Bulletin, Number 224](https://doi.org/10.1097/aog.0000000000003944) (2020) | ACOG | 1 | AI read the summary |
| [Diagnosis, Workup, Risk Reduction of Transient Ischemic Attack in the Emergency Department Setting: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/str.0000000000000418) (2023) | AHA | 1 | AI read the summary |
| [Dissecting racial bias in an algorithm used to manage the health of populations](https://doi.org/10.1126/science.aax2342) (2019) | Science study | 1 | AI read the summary |
| [Early Colorectal Cancer Detected by Machine Learning Model Using Gender, Age, and Complete Blood Count Data](https://doi.org/10.1007/s10620-017-4722-8) (2017) | Validation study | 1 | AI read the summary |
| [Early Detection of Prostate Cancer: AUA/SUO Guideline Part I: Prostate Cancer Screening](https://doi.org/10.1097/ju.0000000000003491) (2023) | AUA/SUO | 1 | AI opened the full text |
| [Electronic consultations (E-consults) and their outcomes: a systematic review](https://doi.org/10.1093/jamia/ocz185) (2020) | Systematic review | 1 | AI read the summary |
| [Evaluation and Management of Well-Appearing Febrile Infants 8 to 60 Days Old](https://doi.org/10.1542/peds.2021-052228) (2021) | AAP | 1 | AI read the summary |
| [FDA Approves First New Molecular Entity Under National Priority Voucher Program](https://fda.gov/news-events/press-announcements/fda-approves-first-new-molecular-entity-under-national-priority-voucher-program) (2026) | FDA | 1 | AI saw it only in search results |
| [FDA is requiring opioid pain medicine manufacturers to update prescribing information regarding long-term use](https://www.fda.gov/drugs/drug-safety-communications/fda-requiring-opioid-pain-medicine-manufacturers-update-prescribing-information-regarding-long-term) (2025) | FDA | 1 | AI saw it only in search results |
| [General Best Practice Guidelines for Immunization](https://www.cdc.gov/vaccines/hcp/acip-recs/general-recs/downloads/general-recs.pdf) (2022) | ACIP | 1 | AI saw it only in search results |
| [Guide for considering influenza testing when influenza viruses are circulating in the community](https://cdc.gov/flu/hcp/testing-methods/consider-influenza-testing.html) | CDC | 1 | AI saw it only in search results |
| [Guidelines for Management of Incidental Pulmonary Nodules Detected on CT Images: From the Fleischner Society 2017](https://doi.org/10.1148/radiol.2017161659) (2017) | Fleischner Society | 1 | AI read the summary |
| [Guidelines for reasonable and appropriate care in the emergency department 3 (GRACE-3): Acute dizziness and vertigo in the emergency department](https://doi.org/10.1111/acem.14728) (2023) | SAEM | 1 | AI read the summary |
| [Guidelines of care for the management of actinic keratosis](https://doi.org/10.1016/j.jaad.2021.02.082) (2021) | AAD | 1 | AI read the summary |
| [Guidelines of care for the management of atopic dermatitis in adults with topical therapies](https://doi.org/10.1016/j.jaad.2022.12.029) (2023) | American Academy of Dermatology | 1 | AI read the summary |
| [Health Care Hotspotting - A Randomized, Controlled Trial](https://doi.org/10.1056/NEJMsa1906848) (2020) | NEJM trial | 1 | AI read the summary |
| [Hepatitis C Guidance 2023 Update: AASLD-IDSA Recommendations for Testing, Managing, and Treating Hepatitis C Virus Infection](https://doi.org/10.1093/cid/ciad319) (2023) | AASLD and IDSA | 1 | AI read the summary |
| [Identification, Evaluation, and Management of Children With Autism Spectrum Disorder](https://doi.org/10.1542/peds.2019-3447) (2020) | AAP | 1 | AI read the summary |
| [Implementing the 2023 Canadian Thoracic Society guideline on pharmacotherapy in patients with stable chronic obstructive pulmonary disease in primary care](https://doi.org/10.46747/cfp.7210610) (2026) | CTS | 1 | AI read the summary |
| [Interventions for High Body Mass Index in Children and Adolescents: US Preventive Services Task Force Recommendation Statement](https://doi.org/10.1001/jama.2024.11146) (2024) | USPSTF | 1 | AI read the summary |
| [Interventions to Prevent Falls in Community-Dwelling Older Adults: US Preventive Services Task Force Recommendation Statement](https://doi.org/10.1001/jama.2024.8481) (2024) | USPSTF | 1 | AI read the summary |
| [Interventions to Prevent Perinatal Depression: US Preventive Services Task Force Recommendation Statement](https://doi.org/10.1001/jama.2019.0007) (2019) | USPSTF | 1 | AI read the summary |
| [Joint AAD-NPF Guidelines of care for the management and treatment of psoriasis with topical therapy and alternative medicine modalities for psoriasis severity measures](https://doi.org/10.1016/j.jaad.2020.07.087) (2021) | AAD/NPF | 1 | AI read the summary |
| [KDOQI Commentary on the 2025 AHA/ACC Guideline for the Prevention, Detection, Evaluation, and Management of High Blood Pressure in Adults](https://doi.org/10.1053/j.ajkd.2026.07.006) (2026) | KDOQI | 1 | AI read the summary |
| [Management of opioid use disorder: 2024 update to the national clinical practice guideline](https://doi.org/10.1503/cmaj.241173) (2024) | CRISM (Canada) | 1 | AI opened the full text |
| [Medical Examiner's Handbook 2024 Edition](https://www.fmcsa.dot.gov/sites/fmcsa.dot.gov/files/2024-01/Medical%20Examiner%27s%20Handbook%202024%20Edition_0.pdf) (2024) | FMCSA | 1 | AI saw it only in search results |
| [Medical Management of Restrictive Eating Disorders in Adolescents and Young Adults](https://doi.org/10.1016/j.jadohealth.2022.08.006) (2022) | SAHM | 1 | AI opened the full text |
| [Medical vs Nonmedical Immunization Exemptions for Child Care and School Attendance: Policy Statement](https://doi.org/10.1542/peds.2025-072714) (2025) | AAP | 1 | AI read the summary |
| [New Cervical Cancer Screening Guidelines Strengthen Women's Preventive Health](https://www.hrsa.gov/es/node/30495) (2026) | HRSA | 1 | AI saw it only in search results |
| [Noninvasive Treatments for Acute, Subacute, and Chronic Low Back Pain: A Clinical Practice Guideline From the American College of Physicians](https://doi.org/10.7326/m16-2367) (2017) | ACP | 1 | AI read the summary |
| [Nonpharmacologic and Pharmacologic Management of Acute Pain From Non-Low Back, Musculoskeletal Injuries in Adults: A Clinical Guideline From the American College of Physicians and American Academy of Family Physicians](https://doi.org/10.7326/m19-3602) (2020) | ACP/AAFP | 1 | AI read the summary |
| [PAD Guideline 2026: What Primary Care Must Know](https://cmetravelacademy.com/peripheral-artery-disease-guideline-primary-care-2026/) (2026) | Summary of ACC/AHA | 1 | AI saw it only in search results |
| [Patient-Friendly Summary of the ACR Appropriateness Criteria®: Evaluation of the Symptomatic Male Breast](https://doi.org/10.1016/j.jacr.2024.04.020) (2024) | ACR | 1 | AI saw it only in search results |
| [Patients accept AI-drafted portal messages, but only with clinician review](https://telehealth.org/news/patients-accept-ai-drafted-portal-messages-but-only-with-clinician-review/) | telehealth.org news | 1 | AI saw it only in search results |
| [Pharmacologic Treatment of Primary Osteoporosis or Low Bone Mass to Prevent Fractures in Adults: A Living Clinical Guideline From the American College of Physicians (Version 1: Update Alert 2)](https://doi.org/10.7326/annals-26-02740) (2026) | ACP | 1 | AI saw it only in search results |
| [Preexposure Prophylaxis to Prevent Acquisition of HIV: US Preventive Services Task Force Recommendation Statement](https://doi.org/10.1001/jama.2023.14461) (2023) | USPSTF | 1 | AI read the summary |
| [Prevention of Episodic Migraine Headache Using Pharmacologic Treatments in Outpatient Settings: A Clinical Guideline From the American College of Physicians](https://doi.org/10.7326/annals-24-01052) (2025) | ACP | 1 | AI read the summary |
| [Recommendations for early referral of individuals with suspected polymyalgia rheumatica: an initiative from the international giant cell arteritis and polymyalgia rheumatica study group](https://doi.org/10.1136/ard-2023-225134) (2024) | International GCA/PMR Study Group | 1 | AI read the summary |
| [Recommended Adult Immunization Schedule for ages 19 years or older; 2025 U.S.](https://www.cdc.gov/vaccines/hcp/imz-schedules/downloads/adult/adult-combined-schedule.pdf) (2025) | CDC | 1 | AI saw it only in search results |
| [Recommended Childhood and Adolescent Immunization Schedule: United States, 2026: Policy Statement](https://doi.org/10.1542/peds.2025-075754) (2026) | AAP | 1 | AI saw it only in search results |
| [Risk Assessment, Genetic Counseling, and Genetic Testing for BRCA-Related Cancer: US Preventive Services Task Force Recommendation Statement](https://doi.org/10.1001/jama.2019.10987) (2019) | USPSTF | 1 | AI read the summary |
| [Screening and Behavioral Counseling Interventions to Reduce Unhealthy Alcohol Use in Adolescents and Adults: US Preventive Services Task Force Recommendation Statement](https://doi.org/10.1001/jama.2018.16789) (2018) | USPSTF | 1 | AI read the summary |
| [Screening and Testing for Hepatitis B Virus Infection: CDC Recommendations - United States, 2023](https://doi.org/10.15585/mmwr.rr7201a1) (2023) | CDC | 1 | AI opened the full text |
| [Screening for Abdominal Aortic Aneurysm: US Preventive Services Task Force Recommendation Statement](https://doi.org/10.1001/jama.2019.18928) (2019) | USPSTF | 1 | AI read the summary |
| [Screening for Anxiety in Children and Adolescents: US Preventive Services Task Force Recommendation Statement](https://doi.org/10.1001/jama.2022.16936) (2022) | USPSTF | 1 | AI read the summary |
| [Screening for Asymptomatic Carotid Artery Stenosis: US Preventive Services Task Force Recommendation Statement](https://doi.org/10.1001/jama.2020.26988) (2021) | USPSTF | 1 | AI read the summary |
| [Screening for Atrial Fibrillation: US Preventive Services Task Force Recommendation Statement](https://doi.org/10.1001/jama.2021.23732) (2022) | USPSTF | 1 | AI read the summary |
| [Screening for Chlamydia and Gonorrhea: US Preventive Services Task Force Recommendation Statement](https://doi.org/10.1001/jama.2021.14081) (2021) | USPSTF | 1 | AI read the summary |
| [Screening for Depression and Suicide Risk in Adults: US Preventive Services Task Force Recommendation Statement](https://doi.org/10.1001/jama.2023.9297) (2023) | USPSTF | 1 | AI read the summary |
| [Screening for Depression and Suicide Risk in Children and Adolescents: US Preventive Services Task Force Recommendation Statement](https://doi.org/10.1001/jama.2022.16946) (2022) | USPSTF | 1 | AI read the summary |
| [Screening for Food Insecurity: US Preventive Services Task Force Recommendation Statement](https://doi.org/10.1001/jama.2025.0879) (2025) | USPSTF | 1 | AI read the summary |
| [Screening for HIV Infection: US Preventive Services Task Force Recommendation Statement](https://doi.org/10.1001/jama.2019.6587) (2019) | USPSTF | 1 | AI read the summary |
| [Screening for Hearing Loss in Older Adults: US Preventive Services Task Force Recommendation Statement](https://doi.org/10.1001/jama.2021.2566) (2021) | USPSTF | 1 | AI read the summary |
| [Screening for Hepatitis B Virus Infection in Adolescents and Adults: US Preventive Services Task Force Recommendation Statement](https://doi.org/10.1001/jama.2020.22980) (2020) | USPSTF | 1 | AI read the summary |
| [Screening for Hepatitis C Virus Infection in Adolescents and Adults: US Preventive Services Task Force Recommendation Statement](https://doi.org/10.1001/jama.2020.1123) (2020) | USPSTF | 1 | AI read the summary |
| [Screening for Impaired Visual Acuity in Older Adults: US Preventive Services Task Force Recommendation Statement](https://doi.org/10.1001/jama.2022.7015) (2022) | USPSTF | 1 | AI read the summary |
| [Screening for Intimate Partner Violence and Caregiver Abuse of Older or Vulnerable Adults: US Preventive Services Task Force Recommendation Statement](https://doi.org/10.1001/jama.2025.9009) (2025) | USPSTF | 1 | AI read the summary |
| [Screening for Latent Tuberculosis Infection in Adults: US Preventive Services Task Force Recommendation Statement](https://doi.org/10.1001/jama.2023.4899) (2023) | USPSTF | 1 | AI read the summary |
| [Screening for Syphilis Infection During Pregnancy: US Preventive Services Task Force Reaffirmation Recommendation Statement](https://doi.org/10.1001/jama.2025.5009) (2025) | USPSTF | 1 | AI read the summary |
| [Screening for Unhealthy Drug Use: US Preventive Services Task Force Recommendation Statement](https://doi.org/10.1001/jama.2020.8020) (2020) | USPSTF | 1 | AI read the summary |
| [Screening for high-risk drinking and alcohol use disorder: update of the 2023 national clinical practice guideline](https://doi.org/10.1503/cmaj.251759) (2026) | CRISM (Canada) | 1 | AI opened the full text |
| [Screening, Diagnosis, Evaluation, and Staging of Obesity in Adults: Standards of Care in Overweight and Obesity-2026](https://doi.org/10.1136/bmjdrc-2026-006247) (2026) | ADA Obesity Association | 1 | AI opened the full text |
| [Subclinical hypothyroidism in the infertile female population: a guideline](https://doi.org/10.1016/j.fertnstert.2023.12.038) (2024) | ASRM | 1 | AI read the summary |
| [The 2020 Canadian Cardiovascular Society/Canadian Heart Rhythm Society Comprehensive Guidelines for the Management of Atrial Fibrillation](https://doi.org/10.1016/j.cjca.2020.09.001) (2020) | CCS/CHRS | 1 | AI read the summary |
| [The 2023 Society for Vascular Surgery, American Venous Forum, and American Vein and Lymphatic Society clinical practice guidelines for the management of varicose veins of the lower extremities. Part II: Endorsed by the Society of Interventional Radiology and the Society for Vascular Medicine](https://doi.org/10.1016/j.jvsv.2023.08.011) (2024) | SVS/AVF/AVLS | 1 | AI opened the full text |
| [The 2026 American College of Cardiology Expert Consensus Decision Pathway for Heart Failure with Preserved Ejection Fraction: Implications for Cardiothoracic and Vascular Anesthesia](https://doi.org/10.1053/j.jvca.2026.08.160) (2027) | JCVA | 1 | AI read the summary |
| [The diagnosis and management of acute otitis media](https://doi.org/10.1542/peds.2012-3488) (2013) | AAP | 1 | AI read the summary |
| [The evaluation of suspected child physical abuse](https://doi.org/10.1542/peds.2015-0356) (2015) | AAP | 1 | AI read the summary |
| [Treatment of Antimicrobial Resistant Gram-Negative Infections](https://www.guidelinecentral.com/insights/aug-2026-idsa-treatmentofamrgramnegativeinfections-guideline-video/) (2026) | IDSA | 1 | AI saw it only in search results |
| [U.S. Medical Eligibility Criteria for Contraceptive Use, 2024](https://www.cdc.gov/mmwr/volumes/73/rr/rr7304a1.htm) (2024) | CDC | 1 | AI saw it only in search results |
| [UW-CTRI contributes to new guidelines to treat adolescent vaping](https://ctri.wisc.edu/2025/10/02/uw-ctri-contributes-to-new-guidelines-to-treat-adolescent-vaping/) (2025) | ATS, reported by UW-CTRI | 1 | AI saw it only in search results |
| [Varenicline for Youth Nicotine Vaping Cessation: A Randomized Clinical Trial](https://doi.org/10.1001/jama.2025.3810) (2025) | JAMA trial | 1 | AI saw it only in search results |
| [Vitamin, Mineral, and Multivitamin Supplementation to Prevent Cardiovascular Disease and Cancer: US Preventive Services Task Force Recommendation Statement](https://doi.org/10.1001/jama.2022.8970) (2022) | USPSTF | 1 | AI read the summary |

</details>

## Shared with other specialties

These decisions come up here too. Each is kept once, on the page of the specialty that usually makes it.

- Delay elective major surgery to treat anemia found at the preoperative visit? ([Anesthesia and pain](anesthesia-and-pain.md))
- Postpone elective surgery to improve a high A1c found weeks before the operation? ([Anesthesia and pain](anesthesia-and-pain.md))
- Start rabies prevention now or wait for animal observation or testing? ([Emergency medicine](emergency-medicine.md))
- Offer systemic hormone therapy for severe hot flashes? ([Endocrinology and diabetes](endocrinology-and-diabetes.md))
- Pause the bisphosphonate after several years of treatment, or continue? ([Endocrinology and diabetes](endocrinology-and-diabetes.md))
- Do both upper and lower endoscopy for iron deficiency anemia without gut symptoms? ([Gastroenterology and liver](gastroenterology-and-liver.md))
- Tell a person with dementia the diagnosis when the family asks you not to? ([Neurology and stroke](neurology-and-stroke.md))
- Give the RSV vaccine in late pregnancy, or rely on the antibody shot for the baby? ([Obstetrics and gynecology](obstetrics-and-gynecology.md))
- Start low-dose aspirin early in pregnancy to prevent preeclampsia? ([Obstetrics and gynecology](obstetrics-and-gynecology.md))
- Which contraceptive is safe with migraine, high blood pressure, smoking or a past clot? ([Obstetrics and gynecology](obstetrics-and-gynecology.md))
- Prescribe a stimulant, benzodiazepine or buprenorphine by video without an in-person visit? ([Psychiatry and addiction](psychiatry-and-addiction.md))
- Treat alcohol withdrawal at home rather than in hospital? ([Psychiatry and addiction](psychiatry-and-addiction.md))
- Give vaginal estrogen to a breast cancer survivor with repeated bladder infections? ([Urology](urology.md))
