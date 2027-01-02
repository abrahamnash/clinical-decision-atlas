# Infectious disease

[← Allergy and immunology](allergy-and-immunology.md) · [All specialties](README.md) · [Oncology →](oncology.md)

[Studies, code and data for this specialty](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/library/landscape/specialties/infectious-disease.md)

**359 decisions across 76 clinical problems.** Open a problem to see its decisions, in order of care.

■ AI acts, a clinician checks samples: 0 · ● AI recommends, the clinician decides: 212 · ▲ AI informs, the clinician decides: 147

AI might help with 337 of these. The other 22 rest on human judgment.

> **Research only. No clinician has reviewed it. Never use it for patient care.** AI wrote it. Each decision says how far it has been checked.

<details>
<summary><b>Active tuberculosis</b> (12)</summary>

**Send home a stable patient with suspected tuberculosis, or keep in isolation until tests return?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home with a health department plan / Hospital airborne isolation / Supervised housing with isolation
- *It depends on:* cough and sputum smear, young children at home, weak immunity at home, housing, health department plan, treatment started
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* NTCA: respiratory isolation for tuberculosis; CDC: tuberculosis infection control
- *Documents:* [NTCA Guidelines for Respiratory Isolation and Restrictions to Reduce Transmission of Pulmonary…](https://doi.org/10.1093/cid/ciae199) (2024)
- <sub>`infect-469`, draft</sub>

**Add dexamethasone for tuberculous meningitis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* add dexamethasone with a taper / tuberculosis drugs without steroid / start, then stop if another cause is found
- *It depends on:* HIV status and CD4 count, consciousness, spinal fluid findings, other fungal or bacterial cause, hepatitis B or strongyloides risk, brain swelling or mass on imaging
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATS/CDC/IDSA: drug-susceptible tuberculosis treatment; HHS: opportunistic infections in adults with HIV
- *Documents:* [Adjunctive Dexamethasone for Tuberculous Meningitis in HIV-Positive Adults](https://doi.org/10.1056/nejmoa2216218) (2023); [Official American Thoracic Society/Centers for Disease Control and Prevention/Infectious…](https://doi.org/10.1093/cid/ciw376) (2016)
- <sub>`infect-062`, checked by an AI acting as a specialist</sub>

**Include pyrazinamide in tuberculosis treatment during pregnancy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* standard four drugs including pyrazinamide for six months / three drugs without pyrazinamide for nine months / specialist individual regimen for resistance
- *It depends on:* severity and site of disease, HIV status, drug resistance results, liver tests, weeks of pregnancy, patient's view of uncertain safety data
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATS/CDC/IDSA: drug-susceptible tuberculosis treatment; CDC: tuberculosis in pregnancy
- *Documents:* [Official American Thoracic Society/Centers for Disease Control and Prevention/Infectious…](https://doi.org/10.1093/cid/ciw376) (2016)
- <sub>`infect-063`, checked by an AI acting as a specialist</sub>

**Start tuberculosis treatment before the diagnosis is confirmed?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* start four-drug treatment / await culture / bronchoscopy or biopsy first
- *It depends on:* chest imaging, molecular test, sputum smear, severity, HIV status, exposure history
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATS/CDC/ERS/IDSA: tuberculosis treatment
- *Documents:* [Official American Thoracic Society/Centers for Disease Control and Prevention/Infectious…](https://doi.org/10.1093/cid/ciw376) (2016)
- <sub>`infect-001`, checked by an AI acting as a specialist</sub>

**Treat a child's tuberculosis for four or six months?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* four-month regimen / six-month regimen / longer regimen for brain or bone disease / resistant-disease regimen with expert help
- *It depends on:* disease confined to one lobe or lymph node, cavities, smear result, age, brain or bone disease, exposure to resistant tuberculosis
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATS/CDC/ERS/IDSA: tuberculosis treatment; AAP: Red Book
- *Documents:* [Updates on the Treatment of Drug-Susceptible and Drug-Resistant Tuberculosis: An Official…](https://doi.org/10.1164/rccm.202410-2096st) (2025)
- <sub>`infect-064`, checked by an AI acting as a specialist</sub>

**Which regimen for lung tuberculosis: 4-month, 6-month or one for resistant disease?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* standard 6-month regimen / 4-month rifapentine-moxifloxacin regimen / 6-month all-oral regimen for rifampin resistance / longer individual regimen for resistance
- *It depends on:* rifampin resistance on molecular test, fluoroquinolone resistance, HIV status and CD4 count, pregnancy, disease outside the lung, age
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATS/CDC/ERS/IDSA: tuberculosis treatment
- *Documents:* [Updates on the Treatment of Drug-Susceptible and Drug-Resistant Tuberculosis: An Official…](https://doi.org/10.1164/rccm.202410-2096st) (2025); [Treatment of Drug-Resistant Tuberculosis. An Official ATS/CDC/ERS/IDSA Clinical Practice…](https://doi.org/10.1164/rccm.201909-1874st) (2019)
- <sub>`infect-047`, checked by an AI acting as a specialist</sub>

**Which regimen when tuberculosis is resistant to isoniazid but not rifampin?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* rifampin, ethambutol and pyrazinamide plus a later fluoroquinolone / the same with a shorter pyrazinamide phase / rifampin, ethambutol and pyrazinamide without a fluoroquinolone
- *It depends on:* full susceptibility results, fluoroquinolone resistance, cavities, liver disease, QT interval, pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATS/CDC/ERS/IDSA: drug-resistant tuberculosis treatment
- *Documents:* [Treatment of Drug-Resistant Tuberculosis. An Official ATS/CDC/ERS/IDSA Clinical Practice…](https://doi.org/10.1164/rccm.201909-1874st) (2019)
- <sub>`infect-065`, checked by an AI acting as a specialist</sub>

**Extend tuberculosis treatment beyond six months for spine, brain or slow-responding disease?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* stop at six months / extend to nine months / extend to about twelve months for brain or spine disease
- *It depends on:* site of disease, cavity and culture at two months, implants or undrained pus, HIV status, clinical response, drugs left out of the regimen
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATS/CDC/IDSA: drug-susceptible tuberculosis treatment
- *Documents:* [Official American Thoracic Society/Centers for Disease Control and Prevention/Infectious…](https://doi.org/10.1093/cid/ciw376) (2016)
- <sub>`infect-066`, checked by an AI acting as a specialist</sub>

**Restart or continue tuberculosis treatment after missed doses?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* continue and add the missed doses / restart from the beginning / repeat cultures and resistance tests, then decide
- *It depends on:* phase of treatment, days and doses missed, smear and culture status, drug resistance results, HIV status, reason for the gap
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATS/CDC/IDSA: drug-susceptible tuberculosis treatment
- *Documents:* [Official American Thoracic Society/Centers for Disease Control and Prevention/Infectious…](https://doi.org/10.1093/cid/ciw376) (2016)
- <sub>`infect-067`, checked by an AI acting as a specialist</sub>

**Lower or stop linezolid in a resistant tuberculosis regimen when nerve or blood toxicity starts?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* continue with closer checks / lower the dose or pause / stop linezolid and finish with the other drugs / change to a longer individual regimen
- *It depends on:* weeks of treatment done, numbness or vision change, hemoglobin and platelet trend, culture conversion, other active drugs left, linezolid blood level
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATS/CDC/ERS/IDSA: tuberculosis treatment
- *Documents:* [Updates on the Treatment of Drug-Susceptible and Drug-Resistant Tuberculosis: An Official…](https://doi.org/10.1164/rccm.202410-2096st) (2025)
- <sub>`infect-068`, checked by an AI acting as a specialist</sub>

**Stop tuberculosis drugs when liver enzymes rise during treatment?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* continue and recheck / stop all liver-toxic drugs / switch to liver-sparing regimen / restart one at a time
- *It depends on:* enzyme level, symptoms, bilirubin, baseline liver disease, alcohol, disease severity
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATS: hepatotoxicity of antituberculosis therapy; ATS/CDC/ERS/IDSA: tuberculosis treatment
- *Documents:* [Official American Thoracic Society/Centers for Disease Control and Prevention/Infectious…](https://doi.org/10.1093/cid/ciw376) (2016)
- <sub>`infect-002`, checked by an AI acting as a specialist</sub>

**Release a tuberculosis patient from airborne isolation?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* end isolation / home isolation with public health support / remain in airborne room
- *It depends on:* smear or molecular results, days of effective treatment, clinical response, drug resistance, home contacts under 5
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: tuberculosis infection control; NTCA: tuberculosis infectiousness and isolation
- *Documents:* [NTCA Guidelines for Respiratory Isolation and Restrictions to Reduce Transmission of Pulmonary…](https://doi.org/10.1093/cid/ciae199) (2024)
- <sub>`infect-003`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Acute febrile illness</b> (2)</summary>

**Take blood cultures from a feverish ward patient now, sample the likely source, or do both?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* two blood culture sets now / two blood culture sets plus the likely source, before antibiotics when this causes no harmful delay / culture the likely source only / no cultures, examine and recheck soon
- *It depends on:* shaking chills or low blood pressure, likely infection site, central line or heart device, weak immunity, cultures already taken, antibiotics about to start
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* IDSA/ASM: Microbiology laboratory use
- *Documents:* [Does This Patient Need Blood Cultures? A Scoping Review of Indications for Blood Cultures in…](https://doi.org/10.1093/cid/ciaa039) (2020); [A Diagnostic Stewardship Intervention To Improve Blood Culture Use among Adult Nonneutropenic…](https://doi.org/10.1128/JCM.01053-20) (2020)
- <sub>`infect-322`, draft</sub>

**Is this emergency department adult with suspected acute infection bacterial, viral or neither?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* start antibiotics / withhold antibiotics and observe / repeat assessment in hours
- *It depends on:* host-response test scores, symptom pattern, vital signs, white cell count, viral swab, immune status
- *AI:* ▲ informs. Today: authorized product, such as TriVerity
- *Guidance to check:* CDC: antibiotic stewardship
- <sub>`infect-048`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Advanced HIV infections</b> (6)</summary>

**Give preventive azithromycin for Mycobacterium avium when the CD4 count is below 50?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* no preventive drug when HIV treatment starts at once / give azithromycin until the virus is suppressed / take blood cultures for active disease first
- *It depends on:* HIV drugs starting now or delayed, viral suppression, active disease excluded, QT interval, drug interactions
- *AI:* ● recommends. Today: early research
- *Guidance to check:* HHS: opportunistic infections in adults with HIV
- *Documents:* [What's New in the Guidelines (adult and adolescent opportunistic infections, May 27, 2026)](https://clinicalinfo.hiv.gov/en/guidelines/hiv-clinical-guidelines-adult-and-adolescent-opportunistic-infections/whats-new) (2026)
- <sub>`infect-069`, checked by an AI acting as a specialist</sub>

**Add eye injections to whole-body treatment for cytomegalovirus retinitis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* oral valganciclovir alone / eye injections plus valganciclovir / intravenous ganciclovir with or without eye injections
- *It depends on:* distance of damage from the macula or optic nerve, vision, other eye, neutrophil count, eGFR, time since HIV drugs started
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* HHS: opportunistic infections in adults with HIV
- *Documents:* [Update to the Guidelines for the Prevention and Treatment of Opportunistic Infections in…](https://www.hiv.gov/blog/update-to-the-guidelines-for-the-prevention-and-treatment-of-opportunistic-infections-in-adults-and-adolescents-with-hiv-071625) (2025)
- <sub>`infect-070`, checked by an AI acting as a specialist</sub>

**Give steroids for an immune flare after starting HIV drugs?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* treat the infection and watch / anti-inflammatory drug or drainage / steroid course while HIV drugs continue / rule out resistance or a new infection first
- *It depends on:* infection behind the flare, brain or airway involvement, drug resistance or new infection excluded, Kaposi sarcoma, time since starting, hepatitis B or strongyloides risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* HHS: opportunistic infections in adults with HIV; HHS: antiretroviral guidelines
- <sub>`infect-071`, checked by an AI acting as a specialist</sub>

**Treat for brain toxoplasmosis first, or biopsy, when advanced HIV and a brain mass are found?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* treat for toxoplasmosis and repeat imaging in about two weeks / spinal fluid tests first if safe / early brain biopsy
- *It depends on:* toxoplasma antibody, CD4 count, preventive drug use, single or several lesions on MRI, Epstein-Barr DNA in spinal fluid, brain swelling
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* HHS: opportunistic infections in adults with HIV
- <sub>`infect-072`, checked by an AI acting as a specialist</sub>

**Use HIV drugs alone or add chemotherapy for Kaposi sarcoma?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* HIV drugs alone / HIV drugs plus local treatment / HIV drugs plus liposomal doxorubicin or paclitaxel
- *It depends on:* lung or gut involvement, swelling or pain, pace of growth, CD4 count, months on HIV drugs, heart function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* HHS: opportunistic infections in adults with HIV
- <sub>`infect-073`, checked by an AI acting as a specialist</sub>

**Stop Pneumocystis prevention when HIV is suppressed but the CD4 count stays at 100 to 200?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* stop now with CD4 checks / continue until the count passes 200 for months / change to a better tolerated drug
- *It depends on:* months of viral suppression, CD4 count trend, past Pneumocystis pneumonia, toxoplasma antibody, side effects of the drug, adherence
- *AI:* ● recommends. Today: early research
- *Guidance to check:* HHS: opportunistic infections in adults with HIV
- *Documents:* [What's New in the Guidelines (adult and adolescent opportunistic infections, May 27, 2026)](https://clinicalinfo.hiv.gov/en/guidelines/hiv-clinical-guidelines-adult-and-adolescent-opportunistic-infections/whats-new) (2026)
- <sub>`infect-074`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Antibiotic narrowing</b> (5)</summary>

**Restart antibiotics in an ICU patient when fever returns soon after they were stopped?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* culture and re-image before any antibiotic / restart the earlier drug / start broader drugs after cultures / stop another drug causing the fever
- *It depends on:* blood pressure and lactate, original infection site, undrained collection, new line or drug, neutrophil count, days since stopping
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA/SCCM: new fever in adult ICU patients
- *Documents:* [Society of Critical Care Medicine and the Infectious Diseases Society of America Guidelines…](https://doi.org/10.1097/ccm.0000000000006022) (2023)
- <sub>`infect-075`, checked by an AI acting as a specialist</sub>

**Stop broad antibiotics at 48 hours when cultures are negative but the source is unclear?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* stop and observe / narrow to likely source / continue and search further
- *It depends on:* clinical trend, antibiotics before cultures, neutropenia, alternative diagnosis, procalcitonin trend, shock
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: antibiotic stewardship; SCCM: Surviving Sepsis Campaign
- *Documents:* [Surviving Sepsis Campaign: International Guidelines for Management of Sepsis and Septic Shock…](https://doi.org/10.1097/ccm.0000000000007075) (2026)
- <sub>`infect-004`, checked by an AI acting as a specialist</sub>

**Stop metronidazole when the patient already receives a drug that covers anaerobes?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* stop metronidazole / keep it for C. difficile or amebic infection / stop the broad drug and use ceftriaxone plus metronidazole
- *It depends on:* current antibiotic, C. difficile infection, brain abscess, amebic infection, planned narrowing, nerve symptoms
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA/SHEA: antibiotic stewardship programs; SIS: intra-abdominal infection
- <sub>`infect-076`, checked by an AI acting as a specialist</sub>

**Call the prescriber about this antibiotic order today, or leave it alone?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* call now to change a drug that misses the organism / advise narrowing or stopping on rounds / suggest a specialist consult / leave it and recheck tomorrow
- *It depends on:* culture and rapid test results, organism not covered by current drug, days of treatment, infection site, kidney function, specialist already involved
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: hospital antibiotic stewardship core elements; IDSA/SHEA: antibiotic stewardship programs
- *Documents:* [Mixed methods evaluation of handshake antimicrobial stewardship on adult inpatient medicine…](https://doi.org/10.1017/ash.2023.465) (2023)
- <sub>`infect-323`, draft</sub>

**Stop the second drug in double gram-negative cover once sensitivities are back?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop the second drug / Keep both for a set time and review / Change to a different single drug
- *It depends on:* organism, sensitivity report, how stable the patient is, infection site, kidney function, neutrophil count
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: resistant gram-negative infection treatment guidance
- <sub>`infect-439`, draft</sub>

</details>

<details>
<summary><b>Antibiotic stewardship</b> (2)</summary>

**Release a restricted antibiotic tonight, or first get approval from the infection team?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Release now and review in the morning / Release one dose while calling / Call before release and offer a stocked alternative
- *It depends on:* how sick the patient is, past resistant germs, allergies, suspected source, other drugs available, time to reach the approver
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: Core Elements of Hospital Antibiotic Stewardship; IDSA: antibiotic stewardship
- <sub>`infect-438`, draft</sub>

**Which patients on antibiotics get a stewardship review today when the team can't review all?**

- *When:* Monitor · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Review today with a call to the prescriber / Leave a chart note only / Recheck tomorrow
- *It depends on:* drug breadth, days on treatment, culture results, kidney function, overlapping drugs, ward pharmacist cover
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: Core Elements of Hospital Antibiotic Stewardship; IDSA: antibiotic stewardship
- <sub>`infect-437`, draft</sub>

</details>

<details>
<summary><b>Bacterial meningitis</b> (5)</summary>

**Get a head CT before lumbar puncture in suspected meningitis?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* puncture now without CT / antibiotics then CT then puncture / defer puncture
- *It depends on:* focal deficit, reduced consciousness, new seizure, papilledema, immune suppression, bleeding risk
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* IDSA: bacterial meningitis
- *Documents:* [Practice guidelines for the management of bacterial meningitis](https://doi.org/10.1086/425368) (2004)
- *Also faced in:* [Neurology and stroke](neurology-and-stroke.md)
- <sub>`infect-005`, checked by an AI acting as a specialist</sub>

**Add ampicillin for Listeria in suspected bacterial meningitis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* add ampicillin now / trimethoprim-sulfamethoxazole instead for severe allergy / standard drugs without Listeria cover
- *It depends on:* age over 50 or newborn, pregnancy, steroids or other immune drugs, alcohol use or cirrhosis, food outbreak, penicillin allergy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: Bacterial meningitis
- *Documents:* [Practice guidelines for the management of bacterial meningitis](https://doi.org/10.1086/425368) (2004)
- <sub>`infect-077`, checked by an AI acting as a specialist</sub>

**Give, continue or stop dexamethasone with antibiotics for suspected bacterial meningitis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* give with first antibiotic dose / continue full course / stop once organism known
- *It depends on:* age, organism found, antibiotic doses already given, immune status, setting
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: bacterial meningitis; AAP: Red Book
- *Documents:* [Practice guidelines for the management of bacterial meningitis](https://doi.org/10.1086/425368) (2004)
- <sub>`infect-006`, checked by an AI acting as a specialist</sub>

**Repeat the lumbar puncture after two days of meningitis treatment?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* repeat now / no repeat when improving / brain scan first
- *It depends on:* clinical response, resistant pneumococcus, dexamethasone given, gram-negative or shunt infection, raised pressure signs, blood thinner
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: Bacterial meningitis
- *Documents:* [Practice guidelines for the management of bacterial meningitis](https://doi.org/10.1086/425368) (2004)
- <sub>`infect-078`, checked by an AI acting as a specialist</sub>

**Stop meningitis antibiotics when the spinal fluid panel is negative but antibiotics came first?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* stop and observe / continue until cultures finish / complete a full course for likely treated bacterial infection
- *It depends on:* hours of antibiotics before puncture, cell count and glucose, blood culture, virus found, organisms the panel misses, recent brain surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: Bacterial meningitis; IDSA/ASM: Microbiology laboratory use
- *Documents:* [Practice guidelines for the management of bacterial meningitis](https://doi.org/10.1086/425368) (2004); [Guide to Utilization of the Microbiology Laboratory for Diagnosis of Infectious Diseases: 2024…](https://doi.org/10.1093/cid/ciae104) (2024)
- <sub>`infect-079`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Bacterial STI prevention</b> (1)</summary>

**Offer doxycycline after sex to prevent bacterial sexually transmitted infection?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* offer with regular testing / do not offer / discuss benefit and resistance risk, then decide together where evidence is thin
- *It depends on:* sexual behavior, infection in past year, gender and anatomy, pregnancy, drug intolerance, resistance concern
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: doxycycline postexposure prophylaxis for bacterial STI
- *Documents:* [CDC Clinical Guidelines on the Use of Doxycycline Postexposure Prophylaxis for Bacterial…](https://doi.org/10.15585/mmwr.rr7302a1) (2024)
- <sub>`infect-007`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Bone infection</b> (2)</summary>

**Give antibiotics for bone infection under a pressure ulcer when no flap surgery is planned?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* wound care and pressure relief without antibiotics / short course for skin infection only / full course after bone removal and closure plan
- *It depends on:* sepsis or spreading skin infection, abscess, bone sample result, blood supply and nutrition, ability to relieve pressure, goals of care
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NPIAP: Pressure injury; WikiGuidelines: Osteomyelitis in adults
- *Documents:* [2025 Update to WikiGuidelines for the management of pyogenic osteomyelitis in adults](https://doi.org/10.1016/j.amjmed.2025.10.040) (2026); [Executive Summary: State-of-the-Art Review: Evaluation and Management of Pelvic Osteomyelitis…](https://doi.org/10.1093/cid/ciae397) (2024)
- *Also faced in:* [Rehabilitation medicine](rehabilitation-medicine.md)
- <sub>`infect-195`, checked by an AI acting as a specialist</sub>

**Use oral instead of intravenous antibiotics for bone or joint infection in an adult?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* oral after about the first week / intravenous throughout / long-acting injection
- *It depends on:* susceptibility to a well-absorbed drug, bloodstream infection, dead bone removed, implant in place, absorption and interactions, adherence
- *AI:* ● recommends. Today: early research
- *Guidance to check:* WikiGuidelines: Osteomyelitis in adults
- *Documents:* [2025 Update to WikiGuidelines for the management of pyogenic osteomyelitis in adults](https://doi.org/10.1016/j.amjmed.2025.10.040) (2026)
- <sub>`infect-196`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Brain abscess</b> (4)</summary>

**Hold antibiotics until a brain abscess is aspirated, or start them now?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* start now after blood cultures / hold until aspiration within a day when stable / start now and aspirate later for a small or deep abscess
- *It depends on:* sepsis or meningitis signs, consciousness and mass effect, hours until neurosurgery, abscess size and site, blood culture result, immune suppression
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [European society of Clinical Microbiology and Infectious Diseases guidelines on diagnosis and…](https://doi.org/10.1016/j.cmi.2023.08.016) (2024)
- <sub>`infect-080`, checked by an AI acting as a specialist</sub>

**Add fungal, Nocardia or toxoplasma treatment for a brain abscess after organ or stem cell transplant?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* voriconazole plus high-dose trimethoprim-sulfamethoxazole added now / antibacterial drugs until an urgent sample / treat lung biopsy result
- *It depends on:* lung nodules, time since transplant, preventive drugs taken, toxoplasma antibodies, blood fungal markers, time to brain sample
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AST: Nocardia in solid organ transplant; IDSA: Aspergillosis
- <sub>`infect-081`, checked by an AI acting as a specialist</sub>

**Which first antibiotics for a brain abscess, by likely source?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* ceftriaxone plus metronidazole / add resistant staph cover / antipseudomonal drug plus resistant staph cover after surgery
- *It depends on:* tooth, sinus or ear disease, recent brain surgery or trauma, heart valve or shunt inside the heart, resistant staph risk, kidney function, seizure history
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [European society of Clinical Microbiology and Infectious Diseases guidelines on diagnosis and…](https://doi.org/10.1016/j.cmi.2023.08.016) (2024)
- <sub>`infect-082`, checked by an AI acting as a specialist</sub>

**Change a brain abscess from intravenous to oral drugs, or stop, when the scan still shows a ring?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* continue intravenously and rescan / oral switch once shrinking / stop at the planned end despite a faint ring
- *It depends on:* weeks treated, abscess drained, size trend on scans, symptoms and seizures, oral drug that reaches the brain, organism
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [European society of Clinical Microbiology and Infectious Diseases guidelines on diagnosis and…](https://doi.org/10.1016/j.cmi.2023.08.016) (2024)
- <sub>`infect-083`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Central line infection</b> (4)</summary>

**Use an antimicrobial lock to prevent another bloodstream infection from a long-term line?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* better line care alone / taurolidine-heparin lock for hemodialysis / ethanol or antibiotic lock / change to another access
- *It depends on:* past line infections, hemodialysis or home nutrition or chemotherapy, line care technique, heparin allergy, fistula plan, product access
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: taurolidine and heparin catheter lock label; IDSA: Catheter-related infection
- *Documents:* [Clinical practice guidelines for the diagnosis and management of intravascular…](https://doi.org/10.1086/599376) (2009)
- <sub>`infect-084`, checked by an AI acting as a specialist</sub>

**Remove the central line or try to save it when blood cultures are positive?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* remove now / keep with antibiotic lock therapy / exchange over a wire
- *It depends on:* organism, shock, line type, tunnel infection, other access options, persistent positive cultures
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: catheter-related infection
- *Documents:* [Clinical practice guidelines for the diagnosis and management of intravascular…](https://doi.org/10.1086/599376) (2009)
- <sub>`infect-008`, checked by an AI acting as a specialist</sub>

**When to put in a new long-term line after an infected line comes out?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* wait for negative repeat cultures / temporary line or tablets during a line-free break / same-day new site for vital access
- *It depends on:* repeat blood cultures, fever and blood pressure, organism, need for vital drugs or dialysis, other vein options, echo result
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: Catheter-related infection
- *Documents:* [Clinical practice guidelines for the diagnosis and management of intravascular…](https://doi.org/10.1086/599376) (2009)
- <sub>`infect-085`, checked by an AI acting as a specialist</sub>

**Treat an infected vein clot after line removal with antibiotics alone, or add a blood thinner?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* weeks of intravenous antibiotics alone / antibiotics plus anticoagulant / surgical vein removal when still septic
- *It depends on:* organism, days of positive cultures, clot site and size, lung emboli, bleeding risk and platelets, pus in the vein
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: Catheter-related infection
- *Documents:* [Clinical practice guidelines for the diagnosis and management of intravascular…](https://doi.org/10.1086/599376) (2009)
- <sub>`infect-086`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Chlamydia and urethritis</b> (5)</summary>

**Extend doxycycline to three weeks for bowel chlamydia with bleeding, pain or ulcers?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* three-week course now / one-week course / send type-specific testing and start the three-week course
- *It depends on:* bloody discharge, ulcers or swollen groin nodes, HIV status, type-specific chlamydia test access, herpes and syphilis tests, pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: sexually transmitted infections treatment
- *Documents:* [Sexually Transmitted Infections Treatment Guidelines, 2021](https://doi.org/10.15585/mmwr.rr7004a1) (2021)
- <sub>`infect-087`, checked by an AI acting as a specialist</sub>

**Use doxycycline or single-dose azithromycin for chlamydia?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* doxycycline for a week / single-dose azithromycin / levofloxacin if neither can be used
- *It depends on:* pregnancy, rectal infection or exposure, likelihood of finishing a week of pills, allergy, breastfeeding, other infections present
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: sexually transmitted infections treatment
- *Documents:* [Sexually Transmitted Infections Treatment Guidelines, 2021](https://doi.org/10.15585/mmwr.rr7004a1) (2021)
- <sub>`infect-088`, checked by an AI acting as a specialist</sub>

**Which drug for confirmed Mycoplasma genitalium?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* doxycycline then moxifloxacin / doxycycline then azithromycin if macrolide-sensitive / specialist advice on minocycline after moxifloxacin failure / no treatment if found without symptoms
- *It depends on:* macrolide resistance test, earlier azithromycin or moxifloxacin, pregnancy, QT interval, tendon or aneurysm risk, pelvic infection
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: sexually transmitted infections treatment
- *Documents:* [Sexually Transmitted Infections Treatment Guidelines, 2021](https://doi.org/10.15585/mmwr.rr7004a1) (2021)
- <sub>`infect-089`, checked by an AI acting as a specialist</sub>

**Which next step when trichomonas persists after treatment?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* repeat the standard course and treat partners / longer high-dose metronidazole or tinidazole / send resistance testing to CDC / desensitize for true allergy
- *It depends on:* re-exposure to untreated partner, doses missed, single dose or week-long course used, HIV status, metronidazole allergy, pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: sexually transmitted infections treatment
- *Documents:* [Sexually Transmitted Infections Treatment Guidelines, 2021](https://doi.org/10.15585/mmwr.rr7004a1) (2021)
- <sub>`infect-090`, checked by an AI acting as a specialist</sub>

**Which next step when urethral symptoms persist after doxycycline?**

- *When:* Monitor · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* confirm inflammation, then test for Mycoplasma genitalium and trichomonas / repeat treatment for re-exposure or missed doses / reassure when no inflammation is found / refer to urology
- *It depends on:* visible discharge or white cells on smear, doses missed, re-exposure to untreated partner, sex with women, Mycoplasma genitalium test, urinary or prostate symptoms
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: sexually transmitted infections treatment
- *Documents:* [Sexually Transmitted Infections Treatment Guidelines, 2021](https://doi.org/10.15585/mmwr.rr7004a1) (2021)
- <sub>`infect-091`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Clostridioides difficile infection</b> (10)</summary>

**Give oral vancomycin to prevent C. difficile relapse during a new antibiotic course?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* give during and shortly after the antibiotic / no prevention and watch / choose a lower-risk antibiotic instead
- *It depends on:* number and date of past episodes, new antibiotic and its length, age, immune status, resistant enterococcus carriage
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACG: Clostridioides difficile infection
- *Documents:* [ACG Clinical Guidelines: Prevention, Diagnosis, and Treatment of Clostridioides difficile…](https://doi.org/10.14309/ajg.0000000000001278) (2021)
- <sub>`infect-092`, checked by an AI acting as a specialist</sub>

**Does a positive C. difficile gene test with a negative toxin test need treatment?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* treat / observe as carrier / retest or look for another cause
- *It depends on:* stool frequency, laxative use, white cell count, recent antibiotics, prior episodes, colon dilation
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA/SHEA: Clostridioides difficile infection; ACG: Clostridioides difficile infection
- *Documents:* [ACG Clinical Guidelines: Prevention, Diagnosis, and Treatment of Clostridioides difficile…](https://doi.org/10.14309/ajg.0000000000001278) (2021); [Clinical Practice Guidelines for Clostridium difficile Infection in Adults and Children: 2017…](https://doi.org/10.1093/cid/cix1085) (2018)
- <sub>`infect-009`, checked by an AI acting as a specialist</sub>

**Treat a child under 2 whose stool test is positive for C. difficile?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* do not treat and look for another cause / treat only with severe or gut-disease risk / repeat with a toxin test
- *It depends on:* age in months, bowel disease or Hirschsprung disease, recent antibiotics, other germs found, blood in stool, colon dilation
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA/SHEA: Clostridioides difficile infection; AAP: Red Book
- *Documents:* [Clinical Practice Guidelines for Clostridium difficile Infection in Adults and Children: 2017…](https://doi.org/10.1093/cid/cix1085) (2018)
- <sub>`infect-093`, checked by an AI acting as a specialist</sub>

**Is relapse likely enough after a first C. difficile infection to choose the longer fidaxomicin plan?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* standard course with relapse advice / extended-pulsed fidaxomicin / standard course plus a planned review in the weeks after
- *It depends on:* age over 65, weak immunity, severity, other antibiotics that must continue, kidney disease, cost and coverage
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA/SHEA: Clostridioides difficile infection
- <sub>`infect-311`, draft</sub>

**Add microbiome therapy after repeat C. difficile infection?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* standard course only / extended or tapered course / add an approved microbiome product after antibiotics / conventional fecal transplant when immune suppression is mild or moderate
- *It depends on:* number of recurrences, age, degree of immune suppression, ongoing antibiotics, severity, cost and access
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGA: fecal microbiota-based therapies; ACG: Clostridioides difficile infection
- *Documents:* [AGA Clinical Practice Guideline on Fecal Microbiota-Based Therapies for Select…](https://doi.org/10.1053/j.gastro.2024.01.008) (2024)
- *Also faced in:* [Gastroenterology and liver](gastroenterology-and-liver.md)
- <sub>`infect-010`, checked by an AI acting as a specialist</sub>

**Which added treatment when severe C. difficile infection is not improving on vancomycin?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* IV metronidazole plus rectal vancomycin / conventional fecal transplant / tigecycline / colon surgery
- *It depends on:* shock, ileus, colon dilation, white cells and lactate, days of treatment, access to screened donor stool
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AGA: fecal microbiota-based therapies; ACG: Clostridioides difficile infection
- *Documents:* [AGA Clinical Practice Guideline on Fecal Microbiota-Based Therapies for Select…](https://doi.org/10.1053/j.gastro.2024.01.008) (2024)
- <sub>`infect-094`, checked by an AI acting as a specialist</sub>

**Which antibiotic plan for a first recurrence of C. difficile infection?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* fidaxomicin standard course / fidaxomicin extended-pulsed course / vancomycin taper and pulse / standard vancomycin after earlier metronidazole
- *It depends on:* drug used last time, weeks since treatment ended, age, immune status, ongoing antibiotics, cost and insurance
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA/SHEA: Clostridioides difficile infection; ACG: Clostridioides difficile infection
- *Documents:* [Clinical Practice Guideline by the Infectious Diseases Society of America (IDSA) and Society…](https://doi.org/10.1093/cid/ciab549) (2021)
- *Also faced in:* [Gastroenterology and liver](gastroenterology-and-liver.md)
- <sub>`infect-095`, checked by an AI acting as a specialist</sub>

**Which drug for a first episode of C. difficile infection?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* fidaxomicin / oral vancomycin / oral vancomycin plus IV metronidazole with surgical review
- *It depends on:* white cell count, creatinine, age, immune status, ongoing antibiotics, ileus or colon dilation
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA/SHEA: Clostridioides difficile infection; ACG: Clostridioides difficile infection
- *Documents:* [Clinical Practice Guideline by the Infectious Diseases Society of America (IDSA) and Society…](https://doi.org/10.1093/cid/ciab549) (2021)
- <sub>`infect-011`, checked by an AI acting as a specialist</sub>

**Stop, change or continue the original antibiotic when C. difficile infection starts?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* stop it / switch to a lower-risk drug / continue and extend C. difficile treatment
- *It depends on:* reason for the antibiotic, days left, lower-risk drug available, infection source controlled, C. difficile severity, acid-blocking drug
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA/SHEA: Clostridioides difficile infection; ACG: Clostridioides difficile infection
- *Documents:* [ACG Clinical Guidelines: Prevention, Diagnosis, and Treatment of Clostridioides difficile…](https://doi.org/10.14309/ajg.0000000000001278) (2021); [Clinical Practice Guidelines for Clostridium difficile Infection in Adults and Children: 2017…](https://doi.org/10.1093/cid/cix1085) (2018)
- <sub>`infect-096`, checked by an AI acting as a specialist</sub>

**Repeat the C. difficile test when stools stay loose after treatment?**

- *When:* Monitor · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Do not test and look for another cause / Retest and restart treatment for clear relapse / Treat as relapse while the test is pending
- *It depends on:* stools per day, days since treatment ended, fever or belly pain, laxatives, tube feeds, past bowel disease
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* IDSA/SHEA: Clostridioides difficile infection
- *Documents:* [Clinical Practice Guidelines for Clostridium difficile Infection in Adults and Children: 2017…](https://doi.org/10.1093/cid/cix1085) (2018)
- <sub>`infect-450`, draft</sub>

</details>

<details>
<summary><b>Community-acquired pneumonia</b> (5)</summary>

**Test for Legionella by urine antigen alone, by an airway sample too, or not at all?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* no test when mild with no exposure / urine antigen only / urine antigen plus lower airway culture or gene test
- *It depends on:* severity, travel or hotel stay, linked cases nearby, low sodium or diarrhea, immune suppression, onset in hospital
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATS/IDSA: community-acquired pneumonia; CDC: Legionella testing
- *Documents:* [Diagnosis and Management of Community-acquired Pneumonia: An Official American Thoracic…](https://doi.org/10.1164/rccm.202507-1692st) (2026)
- <sub>`infect-097`, checked by an AI acting as a specialist</sub>

**Add cover for resistant staph and Pseudomonas in pneumonia caught outside hospital?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* standard cover only / add broad cover and take cultures / add broad cover only if a rapid test is positive
- *It depends on:* prior culture results, recent hospital stay with IV antibiotics, severity, chronic lung disease, local resistance rates
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ATS/IDSA: community-acquired pneumonia
- <sub>`infect-012`, checked by an AI acting as a specialist</sub>

**Change the drugs for pneumonia after contact with birds, birthing livestock or rabbits?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* add doxycycline while tests are pending / add an aminoglycoside or fluoroquinolone for tularemia and alert the laboratory / standard treatment and send tests
- *It depends on:* animal contact, days since exposure, severity, pregnancy, heart valve disease, others ill from same source
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: Q fever; CDC: tularemia
- <sub>`infect-098`, checked by an AI acting as a specialist</sub>

**Stop antibiotics in nonsevere ward pneumonia once a virus is found and bacterial tests are clean?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* stop at about 48 hours / finish a short course / withhold from the start and re-examine
- *It depends on:* virus found, severity, lobar or patchy imaging, procalcitonin trend, cultures and antigen results, chronic lung or immune disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATS: community-acquired pneumonia; IDSA: community-acquired pneumonia position statement
- *Documents:* [Diagnosis and Management of Community-acquired Pneumonia: An Official American Thoracic…](https://doi.org/10.1164/rccm.202507-1692st) (2026); [Infectious Diseases Society of America (IDSA) Position Statement: Why IDSA Did Not Endorse the…](https://doi.org/10.1093/cid/ciaf625) (2026)
- <sub>`infect-099`, checked by an AI acting as a specialist</sub>

**Stop pneumonia antibiotics at day 3 to 5 or continue the course?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* stop at day 5 / stop at day 3 if stable and not severe / extend and re-image for a complication
- *It depends on:* days without fever, vital sign stability, severity at onset, organism found, empyema or abscess, immune status
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATS: community-acquired pneumonia; CDC: antibiotic stewardship
- *Documents:* [Diagnosis and Management of Community-acquired Pneumonia: An Official American Thoracic…](https://doi.org/10.1164/rccm.202507-1692st) (2026)
- *Also faced in:* [Pulmonology and sleep](pulmonology-and-sleep.md)
- <sub>`infect-013`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Cryptococcal meningitis</b> (3)</summary>

**Do a lumbar puncture for a positive blood cryptococcal antigen without headache?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* lumbar puncture before treatment / fluconazole without puncture for a low titer and no symptoms / treat as meningitis if puncture is unsafe or refused
- *It depends on:* antigen titer, CD4 count, subtle confusion or vision change, brain imaging, HIV or transplant, ability to return
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* HHS: opportunistic infections in adults with HIV; IDSA: cryptococcal disease
- <sub>`infect-100`, checked by an AI acting as a specialist</sub>

**Which first drug plan for cryptococcal meningitis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* liposomal amphotericin plus flucytosine for two weeks / single high-dose liposomal amphotericin with flucytosine and fluconazole / amphotericin plus fluconazole when flucytosine is unavailable / longer first phase for brain masses or slow clearing
- *It depends on:* HIV, transplant or neither, kidney function and potassium, flucytosine access and blood counts, consciousness and opening pressure, fungal burden in spinal fluid, pregnancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* HHS: opportunistic infections in adults with HIV; IDSA: cryptococcal disease
- <sub>`infect-101`, checked by an AI acting as a specialist</sub>

**Repeat lumbar puncture or place a drain for raised pressure in cryptococcal meningitis?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* daily puncture until pressure and symptoms settle / temporary lumbar drain / permanent shunt / repeat only if symptoms return once pressure is normal
- *It depends on:* opening pressure, headache, vision or hearing change, consciousness, CT findings, days of daily punctures
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* HHS: opportunistic infections in adults with HIV; IDSA: cryptococcal disease
- <sub>`infect-014`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Cytomegalovirus after transplant</b> (5)</summary>

**Prevent cytomegalovirus after organ transplant with daily drugs or regular blood tests?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* valganciclovir / letermovir / regular viral load tests and early treatment / no plan needed for a low-risk pair
- *It depends on:* donor and recipient antibody status, organ transplanted, antibody drugs against T cells, white cell count, access to weekly tests, kidney function
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AST: cytomegalovirus in solid organ transplant; FDA: letermovir label
- *Documents:* [The Fourth International Consensus Guidelines on the Management of Cytomegalovirus in Solid…](https://doi.org/10.1097/tp.0000000000005374) (2025); [Cytomegalovirus in solid organ transplant recipients-Guidelines of the American Society of…](https://doi.org/10.1111/ctr.13512) (2019)
- *Also faced in:* [Nephrology](nephrology.md)
- <sub>`infect-102`, checked by an AI acting as a specialist</sub>

**Scope and biopsy the gut for cytomegalovirus when the blood viral load is negative?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* scope with biopsy / start treatment while biopsy is arranged / lower mycophenolate and recheck / test for other gut infections first
- *It depends on:* diarrhea or bleeding, donor and recipient status, mycophenolate use, stool tests, platelet count, graft-versus-host signs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AST: cytomegalovirus in solid organ transplant
- *Documents:* [Cytomegalovirus in solid organ transplant recipients-Guidelines of the American Society of…](https://doi.org/10.1111/ctr.13512) (2019)
- <sub>`infect-103`, checked by an AI acting as a specialist</sub>

**Which drug when cytomegalovirus stops responding to ganciclovir?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* maribavir / foscarnet / higher-dose ganciclovir / lower immune suppression plus a drug change
- *It depends on:* resistance gene result, viral load height and trend, eye or brain disease, kidney function, tacrolimus or sirolimus level, weeks on treatment
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AST: cytomegalovirus in solid organ transplant; FDA: maribavir label
- *Documents:* [Cytomegalovirus in solid organ transplant recipients-Guidelines of the American Society of…](https://doi.org/10.1111/ctr.13512) (2019)
- <sub>`infect-104`, checked by an AI acting as a specialist</sub>

**Extend cytomegalovirus prevention past the usual end date, or stop and monitor?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* stop and test viral load regularly / extend letermovir or valganciclovir / stop and test only for symptoms
- *It depends on:* donor and recipient status, graft-versus-host disease or rejection treatment, half-matched donor, low white cells, early virus episodes, T-cell immunity test
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASTCT: cytomegalovirus after stem cell transplant; AST: cytomegalovirus in solid organ transplant
- *Documents:* [Cytomegalovirus in solid organ transplant recipients-Guidelines of the American Society of…](https://doi.org/10.1111/ctr.13512) (2019)
- <sub>`infect-105`, checked by an AI acting as a specialist</sub>

**Treat a rising cytomegalovirus level after transplant, or lower immune suppression first?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* start antiviral treatment / start antiviral treatment and lower immune suppression / lower immune suppression alone / recheck within a week
- *It depends on:* viral load trend, symptoms, donor and recipient status, white cell count, rejection risk, current preventive drug
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AST: cytomegalovirus in solid organ transplant; ASTCT: cytomegalovirus after stem cell transplant
- *Documents:* [Cytomegalovirus in solid organ transplant recipients-Guidelines of the American Society of…](https://doi.org/10.1111/ctr.13512) (2019)
- <sub>`infect-015`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Diabetic foot bone infection</b> (4)</summary>

**Take a bone sample before antibiotics for suspected diabetic foot bone infection?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* bone sample first when stable / treat from deep tissue culture / start now and sample at surgery
- *It depends on:* probe to bone and X-ray, sepsis or spreading infection, recent antibiotics, blood supply, surgery already planned, past resistant organisms
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IWGDF/IDSA: Diabetes-related foot infection
- *Documents:* [IWGDF/IDSA Guidelines on the Diagnosis and Treatment of Diabetes-related Foot Infections…](https://doi.org/10.1093/cid/ciad527) (2023)
- <sub>`infect-106`, checked by an AI acting as a specialist</sub>

**Give antibiotics for a diabetic foot ulcer that is open but not clearly infected?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* no antibiotic, with offloading and wound care / recheck in days / treat when two or more infection signs appear
- *It depends on:* redness, warmth, pus or pain, depth and exposed bone, blood supply, inflammatory markers, swab growth only
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IWGDF/IDSA: Diabetes-related foot infection
- *Documents:* [IWGDF/IDSA Guidelines on the Diagnosis and Treatment of Diabetes-related Foot Infections…](https://doi.org/10.1093/cid/ciad527) (2023)
- <sub>`infect-107`, checked by an AI acting as a specialist</sub>

**Treat diabetic foot bone infection with antibiotics alone or remove bone?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* antibiotics alone / limited bone resection plus antibiotics / amputation / revascularize first
- *It depends on:* blood supply, extent on MRI, dead bone, soft tissue infection, patient goals, foot function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IWGDF/IDSA: diabetes-related foot infection; ADA: foot care
- *Documents:* [IWGDF/IDSA Guidelines on the Diagnosis and Treatment of Diabetes-related Foot Infections…](https://doi.org/10.1093/cid/ciad527) (2023)
- <sub>`infect-016`, checked by an AI acting as a specialist</sub>

**How long to give antibiotics after toe or foot amputation for bone infection?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* few days when all infected bone is out / one to three weeks for remaining soft tissue infection / up to six weeks for infected margin or bone left / further bone removal
- *It depends on:* bone margin culture and pathology, remaining infected bone, soft tissue infection, blood supply, bloodstream infection
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IWGDF/IDSA: Diabetes-related foot infection
- *Documents:* [IWGDF/IDSA Guidelines on the Diagnosis and Treatment of Diabetes-related Foot Infections…](https://doi.org/10.1093/cid/ciad527) (2023)
- <sub>`infect-108`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Encephalitis</b> (7)</summary>

**Start acyclovir before spinal fluid results in suspected viral encephalitis?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* start now, before puncture if it is delayed / puncture within minutes, then start at once / hold and treat another cause when suspicion is low
- *It depends on:* altered mental state, fever, seizure, temporal lobe change on MRI, spinal fluid cell count, kidney function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: encephalitis
- *Documents:* [The management of encephalitis: clinical practice guidelines by the Infectious Diseases…](https://doi.org/10.1086/589747) (2008)
- <sub>`infect-049`, checked by an AI acting as a specialist</sub>

**Start treatment for brain-eating ameba before proof in fast-worsening meningitis?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* ameba drugs including miltefosine plus bacterial cover now, and call CDC / bacterial cover now and fresh spinal fluid exam within the hour / bacterial cover alone when no water exposure
- *It depends on:* warm fresh water or nose rinsing in the past two weeks, speed of decline, fresh spinal fluid under the microscope, bacterial stain and gene tests, raised pressure signs, miltefosine supply
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: Naegleria fowleri infection
- <sub>`infect-321`, draft</sub>

**Which insect-borne virus tests to add for encephalitis, by place and season?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* West Nile antibody in blood and spinal fluid / add West Nile gene test when immunity is weak / add Powassan and other regional tests through public health
- *It depends on:* state or travel, month, tick or mosquito exposure, limb weakness or tremor, rituximab or transplant, days since onset
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: West Nile virus; IDSA: Encephalitis
- *Documents:* [The management of encephalitis: clinical practice guidelines by the Infectious Diseases…](https://doi.org/10.1086/589747) (2008); [CSF Testing for Neuroinvasive West Nile Virus and Measures to Improve Guideline Adherence](https://doi.org/10.1212/cpj.0000000000200634) (2026)
- <sub>`infect-109`, checked by an AI acting as a specialist</sub>

**Add a multiplex gene panel to spinal fluid that has few or no white cells?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Send the panel now / Hold the sample and send only if cells or cultures are abnormal / Send only targeted single tests
- *It depends on:* white cell count, weak immunity, age, seizures or confusion, fever, antibiotics before the tap
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA/ASM: microbiology laboratory use
- *Documents:* [Guide to Utilization of the Microbiology Laboratory for Diagnosis of Infectious Diseases: 2024…](https://doi.org/10.1093/cid/ciae104) (2024)
- <sub>`infect-449`, draft</sub>

**Is recovery from severe infectious encephalitis likely enough to continue long intensive care?**

- *When:* Risk and prognosis · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* continue full care with tracheostomy and rehabilitation / time-limited trial with a set review date / change to comfort-focused care
- *It depends on:* organism found, days before acyclovir started, consciousness off sedation, extent of damage on MRI, immune status, age, known wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCCM: family-centered care
- *Documents:* [Characteristics, management, and outcomes of patients with infectious encephalitis requiring…](https://doi.org/10.1016/j.jcrc.2023.154300) (2023)
- <sub>`infect-310`, draft</sub>

**Start steroids or immune globulin for possible autoimmune encephalitis before infection tests are back?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* wait for infection tests while on acyclovir / start immune treatment alongside acyclovir / plasma exchange when infection risk is high
- *It depends on:* movement disorder or psychosis, seizures, herpes gene test result, MRI pattern, ovarian tumor or cancer, tuberculosis or fungal risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: encephalitis
- *Documents:* [The management of encephalitis: clinical practice guidelines by the Infectious Diseases…](https://doi.org/10.1086/589747) (2008); [Autoimmune encephalitis: proposed best practice recommendations for diagnosis and acute…](https://doi.org/10.1136/jnnp-2020-325300) (2021)
- <sub>`infect-110`, checked by an AI acting as a specialist</sub>

**Stop acyclovir after one negative herpes test of the spinal fluid?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* stop when another cause is clear and suspicion is low / continue and repeat the puncture in days / complete the course despite negative tests
- *It depends on:* day of illness at the puncture, temporal lobe changes on MRI, cell count, seizures or worsening, other diagnosis proven, weak immunity
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: Encephalitis
- *Documents:* [The management of encephalitis: clinical practice guidelines by the Infectious Diseases…](https://doi.org/10.1086/589747) (2008)
- *Also faced in:* [Neurology and stroke](neurology-and-stroke.md)
- <sub>`infect-111`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Fever in a returned traveler</b> (6)</summary>

**Which first tests, beyond malaria, for fever after tropical travel?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* blood cultures, counts, liver tests and dengue test / add area-specific tests and stored serum / isolate first, then test for reportable viruses
- *It depends on:* travel area and dates, animal, water and insect contact, rash, liver enzymes, vaccines taken, sick contacts
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: Yellow Book travel illness
- <sub>`infect-112`, checked by an AI acting as a specialist</sub>

**Admit or send home a patient with suspected dengue?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* home with daily checks and return advice / admit for observation / intensive care for shock or bleeding
- *It depends on:* warning signs, day of illness, hematocrit and platelet trend, pregnancy or infancy, drinking and urine output, home distance and support
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: dengue
- *Documents:* [Clinical Care of Dengue](https://www.cdc.gov/dengue/hcp/clinical-care/index.html) (2026); [Dengue Case Management (pocket guide)](https://www.cdc.gov/dengue/media/pdfs/342849-A_Dengue_PocketGuide_UPDATE_2024.pdf) (2024)
- <sub>`infect-113`, checked by an AI acting as a specialist</sub>

**Give steroids first or praziquantel now for fever weeks after freshwater swimming in Africa?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* steroid now, praziquantel later and repeated / praziquantel with steroid cover / symptom care, then praziquantel when mature
- *It depends on:* weeks since exposure, eosinophil count, nerve or spinal cord signs, wheeze, malaria excluded, strongyloides risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: schistosomiasis
- <sub>`infect-114`, checked by an AI acting as a specialist</sub>

**Start doxycycline before proof for possible rickettsia, scrub typhus or leptospirosis after travel?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* start now and store serum / start with ceftriaxone when severe / send tests and review next day if well
- *It depends on:* dark scab or rash, travel area, freshwater or animal contact, severity, malaria test result, pregnancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: Yellow Book travel illness
- <sub>`infect-115`, checked by an AI acting as a specialist</sub>

**Which first drug for suspected typhoid in a returned traveler?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* ceftriaxone / azithromycin / carbapenem for resistant-strain areas / carbapenem plus azithromycin when severe
- *It depends on:* travel to Pakistan or Iraq, severity, blood culture result, confusion or shock, vomiting, pregnancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: typhoid fever; IDSA: infectious diarrhea
- *Documents:* [2017 Infectious Diseases Society of America Clinical Practice Guidelines for the Diagnosis and…](https://doi.org/10.1093/cid/cix669) (2017)
- <sub>`infect-116`, checked by an AI acting as a specialist</sub>

**Give fluid by mouth, slow IV fluid or a bolus as dengue fever settles?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* oral fluid only / limited IV fluid with frequent rechecks / fast IV bolus for shock / blood when bleeding
- *It depends on:* blood pressure and pulse gap, hematocrit trend, urine output, able to drink, fluid in chest or belly, bleeding
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: dengue
- *Documents:* [Dengue Case Management (pocket guide)](https://www.cdc.gov/dengue/media/pdfs/342849-A_Dengue_PocketGuide_UPDATE_2024.pdf) (2024)
- <sub>`infect-117`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Fever of unknown origin</b> (2)</summary>

**Which next test when fever has lasted three weeks and first tests are unrevealing?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* whole-body PET with CT / CT of chest, belly and pelvis / targeted biopsy of a node, artery, liver or marrow / watch without treatment when stable
- *It depends on:* clues from history and exam, inflammatory markers, age, travel and animal contact, immune status, weight loss or night sweats
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`infect-118`, checked by an AI acting as a specialist</sub>

**Try a steroid or tuberculosis drugs for fever of unknown origin before a diagnosis is made?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* keep looking without drugs while stable / steroid for suspected giant cell arteritis or Still disease / trial of tuberculosis drugs after cultures / repeat PET scan or biopsy first
- *It depends on:* pace of decline, vision loss or jaw pain, tuberculosis exposure, biopsy done or planned, lymphoma risk, endocarditis excluded
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`infect-318`, draft</sub>

</details>

<details>
<summary><b>Genital ulcers and herpes</b> (4)</summary>

**Treat a new genital sore for herpes or syphilis before test results return?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* treat for syphilis today / treat for herpes today / treat for both today / test and wait when follow-up is certain
- *It depends on:* painful blisters or painless sore, sex with men, local syphilis rate, known exposure, chance of return, mpox exposure or rash
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: sexually transmitted infections treatment
- *Documents:* [Sexually Transmitted Infections Treatment Guidelines, 2021](https://doi.org/10.15585/mmwr.rr7004a1) (2021)
- <sub>`infect-119`, checked by an AI acting as a specialist</sub>

**Seek tecovirimat for mpox, or give pain relief and wound care only?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* supportive care with isolation / tecovirimat through CDC expanded access for severe disease or weak immunity / combined antivirals with CDC advice for severe disease
- *It depends on:* CD4 count or other immune weakness, eye or throat or rectal disease, spread of sores, pregnancy, days since onset, HIV treatment status
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: mpox treatment; HHS: opportunistic infections in adults with HIV
- *Documents:* [Update to the Guidelines for the Prevention and Treatment of Opportunistic Infections in…](https://www.hiv.gov/blog/update-to-the-guidelines-for-the-prevention-and-treatment-of-opportunistic-infections-in-adults-and-adolescents-with-hiv-071625) (2025)
- <sub>`infect-120`, checked by an AI acting as a specialist</sub>

**Switch from acyclovir when herpes sores do not heal in a person with weak immunity?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* raise the dose or give acyclovir intravenously / send resistance test and biopsy / change to foscarnet / topical or intravenous cidofovir
- *It depends on:* days on full dose, absorption and adherence, resistance test on culture, CD4 count or transplant drugs, eGFR, other cause on biopsy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: sexually transmitted infections treatment; HHS: opportunistic infections in adults with HIV
- *Documents:* [Sexually Transmitted Infections Treatment Guidelines, 2021](https://doi.org/10.15585/mmwr.rr7004a1) (2021)
- <sub>`infect-121`, checked by an AI acting as a specialist</sub>

**Take daily herpes medicine or treat each genital outbreak?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* treat each outbreak early / daily suppressive medicine / no antiviral, with advice only
- *It depends on:* outbreaks per year, virus type, partner without infection, HIV status, distress, eGFR
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: sexually transmitted infections treatment
- *Documents:* [Sexually Transmitted Infections Treatment Guidelines, 2021](https://doi.org/10.15585/mmwr.rr7004a1) (2021)
- <sub>`infect-122`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Gonorrhea</b> (4)</summary>

**Admit a patient with suspected gonorrhea in the blood or joints?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* admit for intravenous ceftriaxone / admit and drain the joint / daily injections as an outpatient with close review
- *It depends on:* pus in a joint, heart or brain signs, diagnosis uncertain, adherence, complement inhibitor use, pregnancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: sexually transmitted infections treatment
- *Documents:* [Sexually Transmitted Infections Treatment Guidelines, 2021](https://doi.org/10.15585/mmwr.rr7004a1) (2021)
- <sub>`infect-123`, checked by an AI acting as a specialist</sub>

**Give oral treatment through the patient to a gonorrhea partner who will not come in?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* bring the partner in for an injection / send oral cefixime with written advice / ask the health department to reach the partner
- *It depends on:* state law, partner's sex and sexual network, partner pregnancy or symptoms, drug allergy, throat exposure, chlamydia status of patient
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: expedited partner therapy; CDC: sexually transmitted infections treatment
- *Documents:* [Sexually Transmitted Infections Treatment Guidelines, 2021](https://doi.org/10.15585/mmwr.rr7004a1) (2021)
- <sub>`infect-124`, checked by an AI acting as a specialist</sub>

**Which drug for gonorrhea when ceftriaxone cannot be used or has failed?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* gentamicin plus azithromycin / single-dose zoliflodacin or oral gepotidacin / oral cefixime when injection is not possible / repeat ceftriaxone at higher dose with culture
- *It depends on:* infection site such as throat or rectum, severe beta-lactam allergy, culture susceptibility, pregnancy, age and weight, drug availability
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: sexually transmitted infections treatment; FDA: zoliflodacin and gepotidacin labels
- *Documents:* [Sexually Transmitted Infections Treatment Guidelines, 2021](https://doi.org/10.15585/mmwr.rr7004a1) (2021); [FDA Approves Two Oral Therapies to Treat Gonorrhea](https://www.fda.gov/news-events/press-announcements/fda-approves-two-oral-therapies-treat-gonorrhea) (2025); [Dear Colleague letter: new gonorrhea treatment options, April 13, 2026](https://www.nyc.gov/assets/doh/downloads/pdf/std/new-gonorrhea-treatment-options.pdf) (2026)
- <sub>`infect-050`, checked by an AI acting as a specialist</sub>

**Repeat testing soon after gonorrhea treatment, or only at three months?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* test of cure at one to two weeks / retest at three months only / culture with susceptibility testing now for suspected failure
- *It depends on:* throat infection, symptoms that persist, drug used, re-exposure to untreated partner, pregnancy, culture availability
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: sexually transmitted infections treatment
- *Documents:* [Sexually Transmitted Infections Treatment Guidelines, 2021](https://doi.org/10.15585/mmwr.rr7004a1) (2021)
- <sub>`infect-125`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Gram-negative bloodstream infection</b> (3)</summary>

**Scan for a hidden source when gram-negative bacteria in the blood have no clear origin?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* CT of belly and pelvis now / ultrasound of kidneys and bile ducts first / treat and scan only if not improving
- *It depends on:* urine result, belly pain or liver tests, organism and liver abscess risk, line or stent in place, response at 72 hours, neutropenia
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: sepsis imaging
- <sub>`infect-126`, checked by an AI acting as a specialist</sub>

**Give 7 or 14 days for gram-negative bloodstream infection?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* 7 days / 14 days / longer with imaging for a deep or undrained focus
- *It depends on:* source controlled, clinical response, organism, weak immunity, active drug from start, heart device or valve
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: Complicated urinary tract infection; IDSA: Antimicrobial-resistant gram-negative infections
- *Documents:* [Clinical Practice Guidelines by Infectious Diseases Society of America (IDSA): 2025 Guidelines…](https://doi.org/10.1093/cid/ciaf462) (2026); [Comparing different methods for analysing hierarchical composite endpoints: two illustrative…](https://doi.org/10.1016/j.cmi.2025.11.027) (2026)
- <sub>`infect-017`, checked by an AI acting as a specialist</sub>

**Which oral drug to finish treatment of a gram-negative bloodstream infection?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* fluoroquinolone / trimethoprim-sulfamethoxazole / high-dose oral beta-lactam / stay intravenous
- *It depends on:* susceptibility report, absorption, infection source and control, long QT or tendon risk, kidney function and potassium, drug interactions
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: Complicated urinary tract infection; IDSA: Antimicrobial-resistant gram-negative infections
- *Documents:* [Clinical Practice Guidelines by Infectious Diseases Society of America: 2025 Guidelines on…](https://doi.org/10.1093/cid/ciaf461) (2026); [Oral Stepdown Therapy for Gram-Negative Bloodstream Infections: A Systematic Review and…](https://doi.org/10.1111/eci.70244) (2026)
- <sub>`infect-127`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Heart device infection</b> (3)</summary>

**When to put in a new pacemaker or defibrillator after an infected one is removed?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* no new device / new site once repeat cultures are clear / temporary external pacing as a bridge / leadless or under-skin device
- *It depends on:* still needs the device, repeat blood cultures, valve or lead infection, pacing dependence, pocket healing, leadless or under-skin option
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: Cardiovascular implantable electronic device infections
- *Documents:* [Update on Cardiovascular Implantable Electronic Device Infections and Their Prevention,…](https://doi.org/10.1161/cir.0000000000001187) (2024); [Delphi consensus recommendations for preventing and treating cardiac implantable electronic…](https://doi.org/10.1038/s41598-026-49515-x) (2026)
- <sub>`infect-128`, checked by an AI acting as a specialist</sub>

**Give lifelong antibiotics when an infected pacemaker or defibrillator cannot be removed?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* long-term oral suppression / refer again to a lead extraction center / fixed course then stop and watch / comfort-focused care
- *It depends on:* surgical risk, patient goals, organism with an oral option, blood cultures cleared, bloodstream relapse, drug side effects
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: Cardiovascular implantable electronic device infections
- *Documents:* [Update on Cardiovascular Implantable Electronic Device Infections and Their Prevention,…](https://doi.org/10.1161/cir.0000000000001187) (2024); [Delphi consensus recommendations for preventing and treating cardiac implantable electronic…](https://doi.org/10.1038/s41598-026-49515-x) (2026)
- <sub>`infect-129`, checked by an AI acting as a specialist</sub>

**Stop or continue antibiotics after a heart pump driveline infection improves?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* stop after a short course for surface infection / continue suppression until transplant / surgical cleaning or driveline move plus antibiotics
- *It depends on:* surface or deep infection on scan, bloodstream infection, organism, earlier relapse, transplant prospect, drug interactions with warfarin
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ISHLT: Infection in mechanical circulatory support
- *Documents:* [The 2023 International Society for Heart and Lung Transplantation Guidelines for Mechanical…](https://doi.org/10.1016/j.healun.2022.12.004) (2023)
- <sub>`infect-130`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>HIV care gaps</b> (1)</summary>

**Which people with HIV who are out of care should the outreach team call first?**

- *When:* Hand over and follow up · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Call and visit this week / Send a message and call next week / Check transfer of care before calling
- *It depends on:* last viral load, months since last visit, drug refill gaps, pregnancy, CD4 count, housing
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: Data to Care; HHS: HIV care continuum
- <sub>`infect-466`, draft</sub>

</details>

<details>
<summary><b>HIV diagnosis</b> (5)</summary>

**Which HIV virus tests, and when, for a baby exposed at birth or through breast milk?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* standard infant schedule after birth / add a test at birth for high risk / extend testing until months after breastfeeding stops
- *It depends on:* parent's viral load near delivery, prevention drugs given to baby, breastfeeding and stop date, prematurity, parent's HIV treatment start, symptoms
- *AI:* ● recommends. Today: early research
- *Guidance to check:* HHS: pediatric antiretroviral guidelines; AAP: Red Book
- *Documents:* [Update to the Guidelines for the Use of Antiretroviral Agents in Pediatric HIV Infection](https://www.hiv.gov/blog/update-to-the-guidelines-for-the-use-of-antiretroviral-agents-in-pediatric-hiv-infection-062926) (2026)
- <sub>`infect-131`, checked by an AI acting as a specialist</sub>

**Does a reactive HIV screen with a negative confirmatory test mean very early infection?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* send viral load now / repeat antibody testing later / treat as early HIV while waiting
- *It depends on:* recent exposure, symptoms, viral load test, use of prevention drugs, pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: laboratory testing for HIV infection
- *Documents:* [Sexually Transmitted Infections Treatment Guidelines, 2021](https://doi.org/10.15585/mmwr.rr7004a1) (2021)
- <sub>`infect-018`, checked by an AI acting as a specialist</sub>

**Is an unclear HIV test in a person on prevention injections a true early infection?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* repeat both tests on a new sample before the next injection / start full HIV treatment while tests are repeated / give the injection on time and retest
- *It depends on:* repeat antigen and antibody result, repeat HIV RNA on a new sample, injection dates and delays, recent exposure, symptoms, HIV DNA result if sent
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: HIV preexposure prophylaxis; HHS: antiretroviral guidelines
- *Documents:* [Clinical updates: PrEP (page for providers)](https://www.sf.gov/cityclinic-providers-clinical-updates-prep) (2026)
- <sub>`infect-132`, checked by an AI acting as a specialist</sub>

**Which way to notify partners after a new HIV diagnosis?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* patient tells partners / health department tells partners without naming the patient / tell partners together with a clinician / delay contact while a safety plan is made
- *It depends on:* risk of partner violence, partners named and reachable, state reporting and disclosure law, partner exposure within 72 hours, partner pregnancy, patient's wishes
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* CDC: partner services for HIV and sexually transmitted infections
- *Documents:* [Sexually Transmitted Infections Treatment Guidelines, 2021](https://doi.org/10.15585/mmwr.rr7004a1) (2021)
- <sub>`infect-133`, checked by an AI acting as a specialist</sub>

**Give a new positive HIV result by phone, in person or after a portal hold?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Call now and offer a same-day visit / Ask the patient to come in today / Arrange a private video visit with a counselor
- *It depends on:* patient's stated wish, time until portal release, safety at home, suicide risk, language, same-day treatment slot
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* CDC: HIV testing and linkage to care; Local policy
- <sub>`infect-468`, draft</sub>

</details>

<details>
<summary><b>HIV exposure</b> (4)</summary>

**Give emergency HIV drugs when the source's virus is known to be suppressed?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* no drugs, with follow-up testing / full course after shared decision / start now and stop once suppression is confirmed
- *It depends on:* date and value of source's last viral load, months on treatment, source adherence, exposure type including shared needles, hours since exposure, exposed person's wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: nonoccupational HIV postexposure prophylaxis
- *Documents:* [Antiretroviral Postexposure Prophylaxis After Sexual, Injection Drug Use, or Other…](https://doi.org/10.15585/mmwr.rr7401a1) (2025)
- <sub>`infect-134`, checked by an AI acting as a specialist</sub>

**Start emergency HIV prevention drugs after this sexual or needle exposure?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* start now for 28 days / start now and stop if the source is negative / no drugs, with testing and prevention advice
- *It depends on:* hours since exposure, exposure type, source HIV status and viral load, baseline HIV test, current HIV prevention drug use, repeated exposures
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: nonoccupational HIV postexposure prophylaxis; US Public Health Service: occupational HIV postexposure prophylaxis
- *Documents:* [Antiretroviral Postexposure Prophylaxis After Sexual, Injection Drug Use, or Other…](https://doi.org/10.15585/mmwr.rr7401a1) (2025)
- <sub>`infect-019`, checked by an AI acting as a specialist</sub>

**Which emergency HIV drug regimen for this exposed person?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* single bictegravir-based pill / dolutegravir plus tenofovir and emtricitabine or lamivudine / boosted darunavir plus tenofovir and emtricitabine
- *It depends on:* eGFR, liver disease and hepatitis B status, pregnancy, drug interactions including antacids and rifampin, past cabotegravir injections, source's resistance or treatment history
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: nonoccupational HIV postexposure prophylaxis
- *Documents:* [Antiretroviral Postexposure Prophylaxis After Sexual, Injection Drug Use, or Other…](https://doi.org/10.15585/mmwr.rr7401a1) (2025)
- <sub>`infect-135`, checked by an AI acting as a specialist</sub>

**When to test again for HIV after emergency prevention drugs are finished?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Test at four to six weeks and again at twelve weeks / Add an early test for symptoms / Test now and start ongoing prevention
- *It depends on:* exposure date, missed doses, ongoing risk, move to longer-term prevention, symptoms, type of test available
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* CDC: nonoccupational HIV postexposure prophylaxis
- *Documents:* [Antiretroviral Postexposure Prophylaxis After Sexual, Injection Drug Use, or Other…](https://doi.org/10.15585/mmwr.rr7401a1) (2025)
- <sub>`infect-465`, draft</sub>

</details>

<details>
<summary><b>HIV in pregnancy</b> (4)</summary>

**Give intravenous zidovudine at once for a reactive HIV test in labor?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* start zidovudine now and send confirmatory tests / start zidovudine and plan cesarean if birth is not imminent / start zidovudine plus a full oral regimen / wait for a rapid confirmatory result when birth is many hours away
- *It depends on:* time to expected birth, confirmatory and RNA tests pending, ruptured membranes, no prior HIV treatment, recent exposure, stage of labor
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* HHS: perinatal HIV guidelines; ACOG: prenatal and perinatal HIV testing
- *Documents:* [What's New in the Guidelines (perinatal HIV guidelines, June 25, 2026)](https://clinicalinfo.hiv.gov/en/node/9453) (2026)
- <sub>`infect-136`, checked by an AI acting as a specialist</sub>

**Keep or change current HIV drugs when pregnancy is confirmed?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* continue the same drugs with usual checks / continue with more frequent viral load tests / change to a dolutegravir-based three-drug regimen
- *It depends on:* viral load now, cobicistat in the regimen, long-acting injections, two-drug regimen, weeks of pregnancy, resistance history
- *AI:* ● recommends. Today: early research
- *Guidance to check:* HHS: perinatal HIV guidelines; HHS: antiretroviral guidelines
- *Documents:* [What's New in the Guidelines (adult and adolescent antiretroviral guidelines)](https://clinicalinfo.hiv.gov/en/guidelines/adult-and-adolescent-arv/) (2026); [What's New in the Guidelines (perinatal HIV guidelines, June 25, 2026)](https://clinicalinfo.hiv.gov/en/node/9453) (2026)
- <sub>`infect-137`, checked by an AI acting as a specialist</sub>

**Stop breastfeeding when the parent's HIV viral load becomes detectable?**

- *When:* Monitor · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* stop for good and give the baby three drugs / pause with stored or donor milk while the test is repeated / continue with a repeat test in days for a very low value
- *It depends on:* viral load value and repeat, missed doses, baby's preventive drugs, baby's age and other feeding, mastitis, stored milk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* HHS: perinatal HIV guidelines; AAP: infant feeding with HIV
- *Documents:* [What's New in the Guidelines (perinatal HIV guidelines, June 25, 2026)](https://clinicalinfo.hiv.gov/en/node/9453) (2026)
- <sub>`infect-138`, checked by an AI acting as a specialist</sub>

**Support breastfeeding for a parent with HIV and an undetectable viral load?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* formula or donor milk / breastfeed with monitoring and infant preventive drugs
- *It depends on:* sustained viral suppression, adherence, parent preference, infant preventive drug plan, access to viral load monitoring
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* HHS: perinatal HIV guidelines; AAP: infant feeding with HIV
- *Documents:* [What's New in the Guidelines (perinatal HIV guidelines, June 25, 2026)](https://clinicalinfo.hiv.gov/en/node/9453) (2026)
- <sub>`infect-051`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>HIV prevention</b> (6)</summary>

**Start HIV prevention drugs today, or first rule out infection from a recent exposure?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* start today and send HIV RNA / give a 28-day emergency course first, then prevention / wait for the HIV RNA result / start a full treatment regimen while results are pending
- *It depends on:* days since last exposure, fever or rash or sore throat, antigen and antibody test result, HIV RNA result or delay, recent prevention or emergency drugs, chance of return visit
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: HIV preexposure prophylaxis; CDC: nonoccupational HIV postexposure prophylaxis
- *Documents:* [Clinical updates: PrEP (page for providers)](https://www.sf.gov/cityclinic-providers-clinical-updates-prep) (2026); [Antiretroviral Postexposure Prophylaxis After Sexual, Injection Drug Use, or Other…](https://doi.org/10.15585/mmwr.rr7401a1) (2025)
- <sub>`infect-139`, checked by an AI acting as a specialist</sub>

**Which HIV prevention drug for someone pregnant, breastfeeding or trying to conceive?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* daily tenofovir disoproxil pill / long-acting injection / daily tenofovir alafenamide pill after shared decision / rely on a partner with lasting viral suppression
- *It depends on:* partner viral load, exposure type, hepatitis B status, eGFR, current prevention drug and response, preference for pills or injection
- *AI:* ● recommends. Today: early research
- *Guidance to check:* HHS: perinatal HIV guidelines; ACOG: HIV preexposure prophylaxis
- *Documents:* [What's New in the Guidelines (perinatal HIV guidelines, June 25, 2026)](https://clinicalinfo.hiv.gov/en/node/9453) (2026); [Clinical updates: PrEP (page for providers)](https://www.sf.gov/cityclinic-providers-clinical-updates-prep) (2026)
- <sub>`infect-140`, checked by an AI acting as a specialist</sub>

**Which HIV prevention option suits this person: daily pill, on-demand pill or injection?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* daily oral drug / on-demand oral drug for sex between men / cabotegravir injection every two months / lenacapavir injection every six months
- *It depends on:* exposure type, eGFR, hepatitis B status, body weight and age, drug interactions, adherence and visit access
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: HIV preexposure prophylaxis; USPSTF: HIV preexposure prophylaxis
- *Documents:* [Clinical Recommendation for the Use of Injectable Lenacapavir as HIV Preexposure Prophylaxis -…](https://doi.org/10.15585/mmwr.mm7435a1) (2025); [Antiretroviral Drugs for Treatment and Prevention of HIV in Adults: 2024 Recommendations of…](https://doi.org/10.1001/jama.2024.24543) (2025); [Clinical updates: PrEP (page for providers)](https://www.sf.gov/cityclinic-providers-clinical-updates-prep) (2026)
- <sub>`infect-021`, checked by an AI acting as a specialist</sub>

**Stop tenofovir-based HIV prevention pills in a person who also has hepatitis B?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* continue the tenofovir-based pill / move to a prevention injection plus a separate hepatitis B drug / stop with liver tests over the following months
- *It depends on:* hepatitis B DNA level, liver scarring, liver enzymes, eGFR, ongoing HIV exposure, access to monitoring
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: HIV preexposure prophylaxis; AASLD: chronic hepatitis B
- <sub>`infect-141`, checked by an AI acting as a specialist</sub>

**Which next step when an HIV prevention injection is overdue?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* inject today and send HIV tests / restart with the loading schedule after testing / bridge with pills until the next injection / change to daily pills
- *It depends on:* which drug and weeks since last injection, exposure since the due date, HIV antigen and RNA tests, oral bridging doses taken, reason for delay, wish to continue
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: HIV preexposure prophylaxis; FDA: lenacapavir and cabotegravir prevention labels
- *Documents:* [Clinical updates: PrEP (page for providers)](https://www.sf.gov/cityclinic-providers-clinical-updates-prep) (2026)
- <sub>`infect-142`, checked by an AI acting as a specialist</sub>

**Refill HIV prevention drugs when the three-month HIV test is overdue?**

- *When:* Monitor · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Give a short refill and test this week / Test today and refill the same day / Hold the refill and see urgently for possible infection
- *It depends on:* days overdue, missed doses, recent fever or rash, kidney function, ease of getting a test, drug form
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* CDC: HIV preexposure prophylaxis
- <sub>`infect-464`, draft</sub>

</details>

<details>
<summary><b>HIV treatment change</b> (7)</summary>

**Start a statin in a person with HIV aged 40 to 75 whose calculated heart risk is low?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* start a moderate-intensity statin / get a coronary calcium scan first / lifestyle change and recheck risk yearly
- *It depends on:* age, LDL cholesterol, smoking and blood pressure, diabetes risk, HIV drug interactions with statins, patient's view on another pill
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACC/AHA: dyslipidemia management; HHS: antiretroviral guidelines
- *Documents:* [What's New in the Guidelines (adult and adolescent antiretroviral guidelines)](https://clinicalinfo.hiv.gov/en/guidelines/adult-and-adolescent-arv/) (2026); [Antiretroviral Drugs for Treatment of HIV Infection in Adults: 2026 Recommendations of the…](https://doi.org/10.1001/jama.2026.19722) (2026)
- <sub>`infect-143`, checked by an AI acting as a specialist</sub>

**Change HIV drugs before chemotherapy or a transplant?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* change to an integrase inhibitor regimen without a booster / keep the regimen and adjust the other drugs by level / choose a different cancer or anti-rejection drug
- *It depends on:* booster in the current regimen, planned cancer or anti-rejection drugs, resistance history, hepatitis B status, eGFR, time before treatment starts
- *AI:* ● recommends. Today: early research
- *Guidance to check:* HHS: antiretroviral guidelines; IAS-USA: antiretroviral treatment
- *Documents:* [Antiretroviral Drugs for Treatment of HIV Infection in Adults: 2026 Recommendations of the…](https://doi.org/10.1001/jama.2026.19722) (2026)
- <sub>`infect-144`, checked by an AI acting as a specialist</sub>

**Simplify a complex multi-pill HIV regimen in an older adult who is suppressed?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* stay on the current regimen / change to bictegravir plus lenacapavir / change to dolutegravir with one or two active partners / ask an HIV resistance expert first
- *It depends on:* all past resistance results, other medicines and boosted-drug interactions, eGFR, hepatitis B status, falls or memory problems, pill burden
- *AI:* ● recommends. Today: early research
- *Guidance to check:* HHS: antiretroviral guidelines; IAS-USA: antiretroviral treatment
- *Documents:* [What's New in the Guidelines (adult and adolescent antiretroviral guidelines)](https://clinicalinfo.hiv.gov/en/guidelines/adult-and-adolescent-arv/) (2026); [Antiretroviral Drugs for Treatment of HIV Infection in Adults: 2026 Recommendations of the…](https://doi.org/10.1001/jama.2026.19722) (2026)
- <sub>`infect-145`, checked by an AI acting as a specialist</sub>

**Switch a suppressed patient from daily HIV pills to long-acting injections?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* stay on pills / switch to injections every 2 months / simplify to a different pill
- *It depends on:* duration of viral suppression, prior resistance or failure, hepatitis B status, body mass index, visit reliability, pregnancy plans
- *AI:* ● recommends. Today: early research
- *Guidance to check:* HHS: antiretroviral guidelines; FDA: cabotegravir and rilpivirine label
- *Documents:* [What's New in the Guidelines (adult and adolescent antiretroviral guidelines)](https://clinicalinfo.hiv.gov/en/guidelines/adult-and-adolescent-arv/) (2026); [Antiretroviral Drugs for Treatment and Prevention of HIV in Adults: 2024 Recommendations of…](https://doi.org/10.1001/jama.2024.24543) (2025)
- <sub>`infect-052`, checked by an AI acting as a specialist</sub>

**Switch a suppressed person from a three-drug to a two-drug HIV pill?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* stay on the three-drug pill / change to dolutegravir plus lamivudine / change to doravirine plus islatravir
- *It depends on:* old resistance tests including lamivudine resistance, past treatment failure, hepatitis B status, CD4 count, eGFR and bone disease, drug interactions
- *AI:* ● recommends. Today: early research
- *Guidance to check:* HHS: antiretroviral guidelines; IAS-USA: antiretroviral treatment
- *Documents:* [What's New in the Guidelines (adult and adolescent antiretroviral guidelines)](https://clinicalinfo.hiv.gov/en/guidelines/adult-and-adolescent-arv/) (2026); [Antiretroviral Drugs for Treatment of HIV Infection in Adults: 2026 Recommendations of the…](https://doi.org/10.1001/jama.2026.19722) (2026)
- <sub>`infect-146`, checked by an AI acting as a specialist</sub>

**Change HIV drugs because of weight gain since starting treatment?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* stay on the regimen and treat weight with diet and activity / keep the regimen and add a weight-loss drug / change the regimen
- *It depends on:* amount and pace of weight gain, weight before treatment, current drugs, A1c and blood pressure, resistance history, other weight-raising medicines
- *AI:* ● recommends. Today: early research
- *Guidance to check:* HHS: antiretroviral guidelines; IAS-USA: antiretroviral treatment
- *Documents:* [Antiretroviral Drugs for Treatment and Prevention of HIV in Adults: 2024 Recommendations of…](https://doi.org/10.1001/jama.2024.24543) (2025)
- <sub>`infect-147`, checked by an AI acting as a specialist</sub>

**Keep, simplify or stop HIV drugs when a person with HIV enters hospice?**

- *When:* Monitor · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* continue while tablets are easy to take / simplify to one pill / stop and treat symptoms
- *It depends on:* days or weeks expected, swallowing, pill burden and side effects, hepatitis B status, interactions with comfort drugs, person's wishes
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* HHS: antiretroviral guidelines
- <sub>`infect-326`, draft</sub>

</details>

<details>
<summary><b>HIV treatment failure</b> (5)</summary>

**Start long-acting HIV injections in a person with ongoing virus who cannot take daily pills?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* cabotegravir plus rilpivirine injections with close viral load checks / cabotegravir plus lenacapavir injections / supervised oral treatment / address housing, drug use or mood first
- *It depends on:* viral load and CD4 count, resistance to rilpivirine and integrase drugs, hepatitis B status, barriers to pills, visit reliability, body mass index
- *AI:* ● recommends. Today: early research
- *Guidance to check:* HHS: antiretroviral guidelines; IAS-USA: antiretroviral treatment
- *Documents:* [Antiretroviral Drugs for Treatment and Prevention of HIV in Adults: 2024 Recommendations of…](https://doi.org/10.1001/jama.2024.24543) (2025)
- <sub>`infect-148`, checked by an AI acting as a specialist</sub>

**Which new-class drug to add for HIV resistant to several drug classes?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* optimize the oral regimen alone / add lenacapavir / add fostemsavir / add ibalizumab, alone or with another new class
- *It depends on:* active drugs left on resistance testing, viral load, CD4 count, injection or infusion access, drug interactions, past use of each drug
- *AI:* ● recommends. Today: early research
- *Guidance to check:* HHS: antiretroviral guidelines; FDA: lenacapavir, fostemsavir and ibalizumab labels
- <sub>`infect-149`, checked by an AI acting as a specialist</sub>

**Which regimen after virus breaks through on an integrase inhibitor, taken as pills or injections?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* continue the same pill with adherence support / change to a boosted darunavir regimen / use higher-frequency dolutegravir with active partner drugs / return from injections to a fully active pill regimen
- *It depends on:* resistance test including integrase, pill adherence or injection dates, all past regimens, hepatitis B status, drug interactions, pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* HHS: antiretroviral guidelines; IAS-USA: HIV drug resistance testing
- <sub>`infect-150`, checked by an AI acting as a specialist</sub>

**Change the HIV regimen for a detectable viral load, or work on adherence first?**

- *When:* Monitor · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* adherence support and repeat test / resistance test then decide / change regimen now
- *It depends on:* viral load level and trend, missed doses, resistance test, drug interactions, absorption, current regimen
- *AI:* ● recommends. Today: early research
- *Guidance to check:* HHS: antiretroviral guidelines
- <sub>`infect-022`, checked by an AI acting as a specialist</sub>

**Does a viral load that stays between 50 and 200 need a change of HIV treatment?**

- *When:* Monitor · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* stay on treatment and repeat / correct interactions and adherence, then repeat / send a resistance test on proviral DNA / change regimen if resistance is found
- *It depends on:* repeat viral load values, missed doses, minerals or antacids and other interactions, current regimen, past resistance, assay used
- *AI:* ● recommends. Today: early research
- *Guidance to check:* HHS: antiretroviral guidelines
- <sub>`infect-151`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>HIV treatment monitoring</b> (1)</summary>

**How often to check viral load in a person with long-term HIV control?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Every three months / Every six months / Once a year with pharmacy refill checks
- *It depends on:* years suppressed, missed doses, recent drug change, pregnancy, long-acting injections, visit attendance
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* HHS: antiretroviral guidelines laboratory monitoring
- <sub>`infect-467`, draft</sub>

</details>

<details>
<summary><b>Home intravenous antibiotics</b> (10)</summary>

**Is return to hospital likely enough on home antibiotics to plan closer follow-up or another setting?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* weekly blood tests and usual clinic visit / early clinic or video visit plus nurse calls / nursing facility or infusion center / change to an oral drug
- *It depends on:* hospital stays in the past year, resistant organism, aminoglycoside or vancomycin use, age, kidney function, home support and drug use
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* IDSA: outpatient parenteral antimicrobial therapy
- *Documents:* [2018 Infectious Diseases Society of America Clinical Practice Guideline for the Management of…](https://doi.org/10.1093/cid/ciy745) (2019); [Prediction model for 30-day hospital readmissions among patients discharged receiving…](https://doi.org/10.1093/cid/cit920) (2014); [Utility of a risk assessment model in predicting 30 day unplanned hospital readmission in…](https://doi.org/10.1093/jacamr/dlad019) (2023)
- <sub>`infect-306`, draft</sub>

**Does a person who injects drugs qualify for antibiotics at home through a long line?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Go home with the line and close support / Use tablets or a long-acting injection / Give treatment in a supervised facility
- *It depends on:* recent injecting, treatment for opioid use, safe housing, tablets or long-acting drug available, patient preference, phone contact
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: outpatient parenteral antimicrobial therapy
- *Documents:* [2018 Infectious Diseases Society of America Clinical Practice Guideline for the Management of…](https://doi.org/10.1093/cid/ciy745) (2019)
- <sub>`infect-456`, draft</sub>

**Place an arm long line (PICC) for weeks of antibiotics in advanced kidney disease?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* small tunneled neck line / antibiotic given at dialysis / oral or long-acting drug instead / PICC after kidney team agreement
- *It depends on:* kidney function, dialysis plans, dosing possible at dialysis, oral option, past arm vein clot, course length
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASN: Choosing Wisely; IDSA: outpatient parenteral antimicrobial therapy
- <sub>`infect-152`, checked by an AI acting as a specialist</sub>

**Give the first dose of a new intravenous antibiotic at home, or under supervision?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Give at home with a nurse present / Give in an infusion center / Give before leaving hospital
- *It depends on:* past drug allergies, past use of the same class, drug given, nurse present at home, emergency kit, distance to help
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* IDSA: outpatient parenteral antimicrobial therapy
- *Documents:* [2018 Infectious Diseases Society of America Clinical Practice Guideline for the Management of…](https://doi.org/10.1093/cid/ciy745) (2019)
- <sub>`infect-454`, draft</sub>

**Change the home antibiotic when weekly blood tests become abnormal?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* repeat within days / lower the dose or change drug class / stop early and watch / bring to hospital today
- *It depends on:* which test changed and how fast, drug and level, weeks left, fever or rash, other drugs, infection site
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: outpatient parenteral antimicrobial therapy
- <sub>`infect-153`, checked by an AI acting as a specialist</sub>

**Who chases the weekly blood tests when home antibiotic results have not arrived?**

- *When:* Monitor · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Clinic nurse calls the home agency / Pharmacist calls the patient and lab / Send the patient to a walk-in lab today
- *It depends on:* drug in use, days overdue, last kidney function and blood count, home nurse agency, working phone number, clinic date
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* IDSA: outpatient parenteral antimicrobial therapy
- <sub>`infect-451`, draft</sub>

**Bring in tonight a patient with a home antibiotic line who phones with fever or chills?**

- *When:* Monitor · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Send to the emergency department now / Send a nurse for cultures and review today / See in clinic in the morning
- *It depends on:* temperature, chills during line flushing, redness at the line, blood pressure at home, days on treatment, distance to hospital
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* IDSA: outpatient parenteral antimicrobial therapy
- <sub>`infect-452`, draft</sub>

**Take out the arm long line on the last antibiotic day, or keep it for now?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Remove on the last day / Keep until an early clinic check with a fixed date / Change to a simpler line
- *It depends on:* planned follow-up test, chance of more treatment, clot or infection signs, kidney disease, other uses of the line, who can remove it
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* IDSA: outpatient parenteral antimicrobial therapy; INS: infusion therapy standards
- <sub>`infect-453`, draft</sub>

**Discharge on home intravenous antibiotics, or use another plan?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* home infusion / oral regimen / long-acting injection in clinic / nursing facility or stay in hospital
- *It depends on:* oral option, line safety, home support, injection drug use, monitoring access, kidney function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: outpatient parenteral antimicrobial therapy
- <sub>`infect-023`, checked by an AI acting as a specialist</sub>

**How soon should the first clinic visit be after going home on intravenous antibiotics?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Visit within one week / Visit within two weeks / Video visit first with blood tests reviewed
- *It depends on:* drug toxicity, type of infection, kidney function, age and frailty, line problems in hospital, home support
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: outpatient parenteral antimicrobial therapy
- <sub>`infect-455`, draft</sub>

</details>

<details>
<summary><b>Hospital outbreak</b> (3)</summary>

**Test and restrict hospital water after a single hospital-acquired Legionella case?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* test water and review cases / also stop showers and fit filters now / superheat or chlorinate the system / review cases only
- *It depends on:* days in hospital before onset, transplant or cancer unit, other recent cases, water test history, sputum culture for matching, construction
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: Legionella in healthcare facilities
- <sub>`infect-154`, checked by an AI acting as a specialist</sub>

**Is this cluster of the same organism a true outbreak that needs action?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* declare outbreak and investigate / screen contacts first / enhanced watching / treat as chance
- *It depends on:* baseline rate, shared ward or device, genome relatedness, testing changes, organism type, time window
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: healthcare-associated infection outbreak investigation; SHEA: outbreak response
- <sub>`infect-024`, checked by an AI acting as a specialist</sub>

**Close the ward to new admissions during an outbreak?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* keep open with cohorting and cleaning / stop new admissions / close and move patients out
- *It depends on:* number and pace of new cases, organism and severity, control steps already failing, vulnerable patients, bed supply elsewhere, staff illness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SHEA: outbreak response; CDC: healthcare-associated infection outbreak investigation
- <sub>`infect-155`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Hospital-acquired pneumonia</b> (5)</summary>

**Treat bacteria grown from a ventilated patient's airway when the chest X-ray is unchanged?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* no antibiotics and look for another source / repeat imaging and a deeper sample / treat as infected airways
- *It depends on:* new lung shadow, oxygen need, sputum change, fever, colony count, other fever source
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA/ATS: hospital-acquired and ventilator-associated pneumonia
- *Documents:* [Management of Adults With Hospital-acquired and Ventilator-associated Pneumonia: 2016 Clinical…](https://doi.org/10.1093/cid/ciw353) (2016)
- <sub>`infect-156`, checked by an AI acting as a specialist</sub>

**Add inhaled antibiotics for ventilator pneumonia from a highly resistant gram-negative germ?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* IV drug alone / add inhaled aminoglycoside or colistin / switch to a newer active IV drug
- *It depends on:* susceptibility report, access to newer IV drugs, response so far, kidney function, airway spasm, ventilator type
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA/ATS: hospital-acquired and ventilator-associated pneumonia; IDSA: antimicrobial-resistant gram-negative infections
- *Documents:* [Management of Adults With Hospital-acquired and Ventilator-associated Pneumonia: 2016 Clinical…](https://doi.org/10.1093/cid/ciw353) (2016); [Infectious Diseases Society of America 2026 Guidance on the Treatment of…](https://doi.org/10.1093/cid/ciag481) (2026)
- <sub>`infect-157`, checked by an AI acting as a specialist</sub>

**Start antibiotics for suspected ventilator pneumonia, and how broad?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* one antipseudomonal drug / add resistant staph cover / two gram-negative drugs plus staph cover / culture and watch
- *It depends on:* oxygenation change, new infiltrate, sputum Gram stain, IV antibiotics in past 90 days, shock, unit resistance rates
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA/ATS: hospital-acquired and ventilator-associated pneumonia
- *Documents:* [Management of Adults With Hospital-acquired and Ventilator-associated Pneumonia: 2016 Clinical…](https://doi.org/10.1093/cid/ciw353) (2016)
- <sub>`infect-053`, checked by an AI acting as a specialist</sub>

**Which first antibiotics for hospital-acquired pneumonia in a patient not on a ventilator?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* one drug active against Pseudomonas / add resistant staph cover / two gram-negative drugs plus staph cover / narrower drug when early and low risk
- *It depends on:* IV antibiotics in past 90 days, shock or need for breathing support, prior resistant germs, unit resistance rates, days in hospital, allergy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA/ATS: hospital-acquired and ventilator-associated pneumonia
- *Documents:* [Management of Adults With Hospital-acquired and Ventilator-associated Pneumonia: 2016 Clinical…](https://doi.org/10.1093/cid/ciw353) (2016)
- <sub>`infect-158`, checked by an AI acting as a specialist</sub>

**Stop resistant staph cover in hospital pneumonia when the nasal swab is negative?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* stop now / continue until the airway culture is final / complete the course
- *It depends on:* swab gene test result, swab taken before or after antibiotics, airway culture, shock, lung cavity, prior resistant staph
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA/ATS: hospital-acquired and ventilator-associated pneumonia; CDC: antibiotic stewardship
- *Documents:* [Management of Adults With Hospital-acquired and Ventilator-associated Pneumonia: 2016 Clinical…](https://doi.org/10.1093/cid/ciw353) (2016)
- <sub>`infect-159`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Infection after transplant</b> (1)</summary>

**Who acts when a donor culture turns positive after the organ is already implanted?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Transplant team changes treatment today / Organ procurement group alerts the other centers / Infection team reviews and watches without change
- *It depends on:* germ and sensitivities, site of the donor culture, recipient's current antibiotics, organ received, other recipients, time since surgery
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* OPTN: donor-derived disease reporting; AST: donor-derived infections
- <sub>`infect-460`, draft</sub>

</details>

<details>
<summary><b>Infection consult service</b> (2)</summary>

**Which new infection consult should be seen first this morning?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* See now / See later today / Give phone advice first and see tomorrow
- *It depends on:* vital signs and trend, blood culture result, suspected source, weak immunity, hours since request, whether current treatment covers the germ
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`infect-435`, draft</sub>

**Answer this infection question by phone advice, or do a full bedside consult?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Give brief phone advice / Write an electronic consult from the chart / See the patient in person
- *It depends on:* germ and where it grew, how sick the patient is, clarity of the question, chart completeness, implanted devices, treatment length expected
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: infectious disease consultation
- <sub>`infect-436`, draft</sub>

</details>

<details>
<summary><b>Infection risk before immune drugs</b> (3)</summary>

**Add daily antibiotics to meningococcal vaccines when starting a complement blocker?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* vaccines alone when complete in time / vaccines plus antibiotic until two weeks after vaccination / vaccines plus antibiotic for the whole treatment
- *It depends on:* time before first dose, vaccine doses completed, urgency of treatment, penicillin allergy, other immune drugs, local meningococcal resistance
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: meningococcal vaccination and complement inhibitors; FDA: eculizumab label
- <sub>`infect-160`, checked by an AI acting as a specialist</sub>

**Prescribe daily antibiotics, a standby supply or neither for someone without a working spleen?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* daily penicillin / standby antibiotic with emergency plan / daily penicillin plus standby supply / vaccines and education only
- *It depends on:* age, years since spleen loss, past severe pneumococcal infection, other immune problem, vaccines complete, distance from care
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: asplenia and vaccination; AAP: Red Book
- <sub>`infect-161`, checked by an AI acting as a specialist</sub>

**Which infection checks before starting a biologic, high-dose steroid or targeted immune drug?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* hepatitis B, HIV and tuberculosis tests / these plus strongyloides and regional fungus tests / no repeat when recent results are on file
- *It depends on:* drug class, birthplace and travel, past tuberculosis contact, vaccine history, steroid dose planned, urgency of treatment
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGA: hepatitis B reactivation; ATS/IDSA/CDC: diagnosis of tuberculosis
- *Documents:* [AGA Clinical Practice Guideline on the Prevention and Treatment of Hepatitis B Virus…](https://doi.org/10.1053/j.gastro.2024.11.008) (2025)
- <sub>`infect-162`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Infectious diarrhea</b> (4)</summary>

**Give antibiotics for bloody diarrhea before the Shiga toxin result is back?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* hold antibiotics, give fluids and recheck blood counts / start azithromycin for high fever or severe travel illness / broad IV antibiotic for sepsis
- *It depends on:* fever, travel, sepsis signs, age, white cell and platelet counts, kidney function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: infectious diarrhea; CDC: Shiga toxin-producing E. coli
- *Documents:* [2017 Infectious Diseases Society of America Clinical Practice Guidelines for the Diagnosis and…](https://doi.org/10.1093/cid/cix669) (2017)
- *Also faced in:* [Gastroenterology and liver](gastroenterology-and-liver.md)
- <sub>`infect-163`, checked by an AI acting as a specialist</sub>

**Treat nontyphoid Salmonella found in stool, or let it clear?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* no antibiotic / treat by mouth after blood cultures / admit for IV treatment
- *It depends on:* age under 3 months or over 50, immune suppression, sickle cell disease, artificial joint or vessel graft, fever, blood culture
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: infectious diarrhea; AAP: Red Book
- *Documents:* [2017 Infectious Diseases Society of America Clinical Practice Guidelines for the Diagnosis and…](https://doi.org/10.1093/cid/cix669) (2017)
- <sub>`infect-164`, checked by an AI acting as a specialist</sub>

**Which next step when giardia symptoms continue after a first drug?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* retest before more drugs / switch to another drug class / combine two drugs / trial without milk sugar
- *It depends on:* repeat antigen result, missed doses, sick household or reinfection, immunoglobulin level, milk intolerance, pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: giardiasis; IDSA: infectious diarrhea
- *Documents:* [2017 Infectious Diseases Society of America Clinical Practice Guidelines for the Diagnosis and…](https://doi.org/10.1093/cid/cix669) (2017)
- <sub>`infect-165`, checked by an AI acting as a specialist</sub>

**Which treatment for cryptosporidium diarrhea when immunity is weak?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* restore immunity first with fluids and stool-slowing drugs / add nitazoxanide / lower transplant drugs plus nitazoxanide
- *It depends on:* CD4 count or transplant drugs, weight loss, bile duct symptoms, antiviral drug access, tacrolimus level, kidney function
- *AI:* ● recommends. Today: early research
- *Guidance to check:* HHS: opportunistic infections in adults with HIV; IDSA: infectious diarrhea
- *Documents:* [2017 Infectious Diseases Society of America Clinical Practice Guidelines for the Diagnosis and…](https://doi.org/10.1093/cid/cix669) (2017)
- <sub>`infect-166`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Infective endocarditis</b> (8)</summary>

**Start antibiotics now in suspected endocarditis, or hold until enough blood cultures are taken?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* three culture sets then start at once / hold and repeat cultures over a day or two when stable / start now after one set when septic
- *It depends on:* shock or heart failure, embolic stroke, weeks of illness, prosthetic valve, recent antibiotics, blood cultures already drawn
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: Infective endocarditis
- *Documents:* [Infective Endocarditis: Diagnosis, Antibiotic Therapy, and Management: A Scientific Statement…](https://doi.org/10.1161/cir.0000000000001466) (2026)
- <sub>`infect-167`, checked by an AI acting as a specialist</sub>

**Which tests when endocarditis looks likely but blood cultures stay negative?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* repeat cultures plus Q fever and Bartonella blood tests / add gene sequencing of blood or removed valve / lupus, clotting and cancer tests for a sterile cause
- *It depends on:* antibiotics before cultures, cat, cattle or sheep contact, homelessness or body lice, travel, prosthetic valve, valve tissue available
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA: Infective endocarditis
- *Documents:* [Infective Endocarditis: Diagnosis, Antibiotic Therapy, and Management: A Scientific Statement…](https://doi.org/10.1161/cir.0000000000001466) (2026)
- *Also faced in:* [Cardiology](cardiology.md)
- <sub>`infect-168`, checked by an AI acting as a specialist</sub>

**Admit a person who injects drugs with fever and no clear source, or send home?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* admit until blood cultures are read / observe overnight with opioid treatment started / home after repeat blood culture sets with review next day
- *It depends on:* murmur or signs of emboli, chest imaging, back pain or weakness, past endocarditis or prosthetic valve, opioid withdrawal, phone and housing
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: Infective endocarditis in people who inject drugs
- <sub>`infect-312`, draft</sub>

**Add gentamicin, rifampin or both for staph infection of a prosthetic valve?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* main drug alone / main drug plus rifampin once blood is clear / main drug plus rifampin and short gentamicin
- *It depends on:* staph species and susceptibility, kidney function and hearing, days since blood cleared, warfarin or other interactions, valve surgery planned, liver tests
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA: Infective endocarditis
- *Documents:* [Infective Endocarditis: Diagnosis, Antibiotic Therapy, and Management: A Scientific Statement…](https://doi.org/10.1161/cir.0000000000001466) (2026)
- <sub>`infect-169`, checked by an AI acting as a specialist</sub>

**Which drug pair for enterococcal endocarditis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* ampicillin plus ceftriaxone / ampicillin plus gentamicin / vancomycin or daptomycin based treatment
- *It depends on:* ampicillin and penicillin susceptibility, high-level gentamicin resistance, kidney function, hearing, penicillin allergy, prosthetic valve
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA: Infective endocarditis
- *Documents:* [Infective Endocarditis: Diagnosis, Antibiotic Therapy, and Management: A Scientific Statement…](https://doi.org/10.1161/cir.0000000000001466) (2026)
- <sub>`infect-170`, checked by an AI acting as a specialist</sub>

**Move to oral antibiotics partway through endocarditis treatment?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* finish intravenously / supervised oral step-down / long-acting injection
- *It depends on:* organism, valve complications, days since cultures cleared, absorption, reliability of follow-up
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: infective endocarditis
- *Documents:* [Infective Endocarditis: Diagnosis, Antibiotic Therapy, and Management: A Scientific Statement…](https://doi.org/10.1161/cir.0000000000001466) (2026)
- <sub>`infect-025`, checked by an AI acting as a specialist</sub>

**How often to repeat the ECG while aortic valve endocarditis is being treated?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Daily ECG / ECG twice a week / Continuous heart monitoring
- *It depends on:* valve involved, PR interval trend, abscess on echo, prosthetic valve, days on treatment, new fainting or fever
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AHA: infective endocarditis
- <sub>`infect-445`, draft</sub>

**How to finish endocarditis treatment when a patient who injects drugs wants to leave hospital?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* stay with opioid treatment and addiction care / oral plan with weekly visits / long-acting injection in clinic / home or residential infusion with support
- *It depends on:* days of treatment done, left or right side, organism, opioid treatment started, housing and phone, own goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: Infective endocarditis in people who inject drugs
- *Documents:* [Management of Infective Endocarditis in People Who Inject Drugs: A Scientific Statement From…](https://doi.org/10.1161/cir.0000000000001090) (2022); [The Impact of MOUD Initiation in Patients With Injection Drug Use-Associated Infective…](https://doi.org/10.1093/ofid/ofag288) (2026)
- *Also faced in:* [Cardiology](cardiology.md)
- <sub>`infect-172`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Intra-abdominal infection</b> (5)</summary>

**Send abdominal fluid for culture at the time of drainage or surgery?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* no culture in low-risk disease / culture for bacteria / culture for bacteria and fungi
- *It depends on:* perforated or simple disease, hospital onset, prior antibiotics, immune suppression, past resistant germs, local resistance rates
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: complicated intra-abdominal infection
- *Documents:* [2024 Clinical Practice Guideline Update by the Infectious Diseases Society of America on…](https://doi.org/10.1093/cid/ciae353) (2024)
- <sub>`infect-173`, checked by an AI acting as a specialist</sub>

**Treat a liver abscess as amebic or bacterial while tests are pending?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* broad antibiotics that also cover ameba, then sample / metronidazole without drainage / urgent drainage plus broad antibiotics
- *It depends on:* travel or birth country, single or multiple abscesses, sepsis, bile duct disease, amebic blood test, size and rupture risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: amebiasis; SIS: intra-abdominal infection
- <sub>`infect-174`, checked by an AI acting as a specialist</sub>

**Which first antibiotics for abdominal infection: narrow, enterococcus-active or carbapenem?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* narrow drug plus anaerobic cover / broader drug active against Pseudomonas and enterococcus / carbapenem / carbapenem plus separate enterococcus cover
- *It depends on:* community or hospital onset, shock, recent antibiotics, prior resistant germs, artificial valve or transplant, allergy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SIS: intra-abdominal infection
- *Documents:* [The Surgical Infection Society Guidelines on the Management of Intra-Abdominal Infection: 2024…](https://doi.org/10.1089/sur.2024.137) (2024)
- <sub>`infect-175`, checked by an AI acting as a specialist</sub>

**Stop antibiotics about 4 days after source control of an abdominal infection?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* stop at about 4 days / continue and re-image / continue for bloodstream infection
- *It depends on:* adequacy of source control, fever and white cell trend, bloodstream infection, immune status, residual collection on imaging
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SIS: intra-abdominal infection
- *Documents:* [The Surgical Infection Society Guidelines on the Management of Intra-Abdominal Infection: 2024…](https://doi.org/10.1089/sur.2024.137) (2024)
- <sub>`infect-026`, checked by an AI acting as a specialist</sub>

**Which next step when fever persists a week after abdominal infection was drained?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* repeat CT and drain any new collection / return to surgery / stop antibiotics and look elsewhere / change antibiotics by new cultures
- *It depends on:* new scan findings, drain output, germs and susceptibility, antibiotic days so far, other sites such as lines or lung, immune status
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SIS: intra-abdominal infection; IDSA: complicated intra-abdominal infection
- *Documents:* [2024 Clinical Practice Guideline Update by the Infectious Diseases Society of America on…](https://doi.org/10.1093/cid/ciae351) (2024)
- <sub>`infect-176`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Intravenous to oral switch</b> (2)</summary>

**Switch from intravenous to oral antibiotics today?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* switch today / stay intravenous / switch after source control
- *It depends on:* gut absorption, organism susceptibility, source control, bioavailability of oral option, fever trend, infection site
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: antibiotic stewardship; IDSA/SHEA: antibiotic stewardship programs
- *Also faced in:* [Medication safety and care transitions](medication-safety-and-care-transitions.md)
- <sub>`infect-027`, checked by an AI acting as a specialist</sub>

**Trust oral antibiotics in a patient with bowel surgery, tube feeding or bad diarrhea?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* well-absorbed oral drug / oral or tube dose with a blood level check / stay intravenous / long-acting injection
- *It depends on:* bowel length left, tube tip position, drug bioavailability, feeds or minerals that bind drugs, infection site, drug level testing
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA/SHEA: antibiotic stewardship programs
- <sub>`infect-177`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Invasive candidiasis</b> (6)</summary>

**Order a dilated eye exam for everyone with Candida in the blood, or only with eye symptoms?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* eye exam for everyone / exam only for symptoms or patients who cannot report / repeat exam after neutrophils recover
- *It depends on:* eye symptoms, ability to report vision change, days of positive cultures, neutropenia, species, planned echinocandin alone
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: candidiasis; AAO: endogenous Candida endophthalmitis screening
- *Documents:* [Global guideline for the diagnosis and management of candidiasis: an initiative of the ECMM in…](https://doi.org/10.1016/s1473-3099%2824%2900749-7) (2025)
- <sub>`infect-178`, checked by an AI acting as a specialist</sub>

**Does Candida grown from belly fluid or a drain need treatment?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* no antifungal / echinocandin / fluconazole for a stable patient / repeat source control and fresh sample first
- *It depends on:* sample from surgery or an old drain, repeat bowel leak, upper gut perforation, shock, pancreas or liver transplant, bloodstream result
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: candidiasis; SIS: intra-abdominal infection
- *Documents:* [Global guideline for the diagnosis and management of candidiasis: an initiative of the ECMM in…](https://doi.org/10.1016/s1473-3099%2824%2900749-7) (2025)
- <sub>`infect-179`, checked by an AI acting as a specialist</sub>

**Does Candida in the urine need treatment?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* no drug, change or remove the catheter / fluconazole / scan for fungus ball or blockage and take blood cultures
- *It depends on:* urinary symptoms, urinary catheter, neutropenia, planned urology procedure, urinary blockage or kidney transplant, very low birth weight
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: candidiasis
- *Documents:* [Global guideline for the diagnosis and management of candidiasis: an initiative of the ECMM in…](https://doi.org/10.1016/s1473-3099%2824%2900749-7) (2025)
- <sub>`infect-180`, checked by an AI acting as a specialist</sub>

**Start empiric antifungal treatment for suspected Candida infection in the ICU?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* treat only if cultures or markers are positive / start an echinocandin now after cultures / start and stop early if markers are negative
- *It depends on:* persistent fever on antibiotics, shock, abdominal surgery, feeding through a vein, Candida colonization, beta-glucan
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* IDSA: candidiasis; ATS: invasive aspergillosis and candidiasis in critical care
- *Documents:* [Treatment of Invasive Pulmonary Aspergillosis and Preventive and Empirical Therapy for…](https://doi.org/10.1164/rccm.202410-2045st) (2025)
- *Also faced in:* [Critical care](critical-care.md)
- <sub>`infect-028`, checked by an AI acting as a specialist</sub>

**Which treatment for Candida auris or echinocandin-resistant Candida in the blood?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* echinocandin while results are awaited / liposomal amphotericin / echinocandin plus amphotericin / trial or expanded-access drug
- *It depends on:* susceptibility results, prior antifungal exposure, clinical response, days of positive cultures, kidney function, line or deep focus
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: Candida auris treatment; IDSA: candidiasis
- *Documents:* [Global guideline for the diagnosis and management of candidiasis: an initiative of the ECMM in…](https://doi.org/10.1016/s1473-3099%2824%2900749-7) (2025)
- <sub>`infect-181`, checked by an AI acting as a specialist</sub>

**Step down from an echinocandin to an oral azole for Candida in the blood?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* oral fluconazole / oral voriconazole for a less sensitive species / stay on echinocandin / weekly rezafungin
- *It depends on:* species and susceptibility, repeat cultures clear, clinical stability, gut absorption, eye, heart or brain involvement, interacting drugs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: candidiasis; AST: Candida infections in transplant
- *Documents:* [Candida infections in solid organ transplantation: Guidelines from the American Society of…](https://doi.org/10.1111/ctr.13623) (2019)
- <sub>`infect-182`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Invasive mold infection</b> (10)</summary>

**Which antifungal prevention during acute leukemia, donor stem cell transplant or graft-versus-host disease?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* mold-active azole / fluconazole / echinocandin / no drug, with regular galactomannan and CT
- *It depends on:* expected neutropenia, steroid dose, interacting leukemia drugs such as venetoclax, QT interval, liver tests, local mold rates
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO/IDSA: antimicrobial prophylaxis in cancer; POGO: antibacterial and antifungal prophylaxis in children
- *Documents:* [Clinical Practice Guideline for Systemic Antibacterial and Antifungal Prophylaxis in Pediatric…](https://doi.org/10.1200/jco-26-00720) (2027); [Antimicrobial Prophylaxis for Adult Patients With Cancer-Related Immunosuppression: ASCO and…](https://doi.org/10.1200/jco.18.00374) (2018)
- <sub>`infect-183`, checked by an AI acting as a specialist</sub>

**Scope the lungs for mold when a ventilated patient with flu or COVID-19 gets worse?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* bronchoscopy with galactomannan and culture now / start mold treatment now and sample when safe / tracheal sample and CT first / treat bacterial pneumonia and watch
- *It depends on:* days on ventilator, steroid or tocilizumab use, new nodules or cavities on CT, oxygen need and safety of bronchoscopy, airway ulcers, blood galactomannan
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATS: diagnosis of fungal infections
- <sub>`infect-314`, draft</sub>

**Does a positive galactomannan or beta-glucan blood test mean this patient needs mold treatment?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* chest CT and repeat test / bronchoscopy with galactomannan / start treatment now while testing / disregard as a likely false positive
- *It depends on:* neutropenia or transplant, chest CT, number and level of positive tests, mold-active prevention drug, recent immunoglobulin or dialysis, Candida or Pneumocystis risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: aspergillosis; ATS: diagnosis of fungal infections
- <sub>`infect-184`, checked by an AI acting as a specialist</sub>

**Cut out infected tissue at once in suspected mucormycosis, or start amphotericin and confirm first?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* amphotericin now plus urgent surgery with tissue sampling / amphotericin now and biopsy, then surgery if confirmed / amphotericin with an added azole when surgery is not possible
- *It depends on:* site such as sinus, lung or skin, black or dead tissue, high glucose or ketoacidosis, neutrophil and platelet counts, spread to eye or brain, fitness for surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AST: emerging fungal infections in transplant; ASTCT: non-Aspergillus mold infection
- *Documents:* [Emerging fungal infections in solid organ transplant recipients: Guidelines of the American…](https://doi.org/10.1111/ctr.13525) (2019)
- <sub>`infect-185`, checked by an AI acting as a specialist</sub>

**Treat a lung nodule as invasive mold infection before tissue proof?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* treat now and arrange bronchoscopy / bronchoscopy or biopsy first / treat now without sampling when bleeding risk is high / watch with repeat CT
- *It depends on:* neutropenia or transplant, CT pattern, galactomannan, bronchoscopy result, mold-active prophylaxis, bleeding risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: aspergillosis; NCCN: prevention and treatment of cancer-related infections
- <sub>`infect-029`, checked by an AI acting as a specialist</sub>

**Which first drug for invasive aspergillosis, and should a second drug be added?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* voriconazole / isavuconazole or posaconazole / azole plus an echinocandin / liposomal amphotericin
- *It depends on:* liver tests, QT interval, interacting cancer or transplant drugs, prior mold-active azole, galactomannan level, kidney function
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: aspergillosis; ATS: invasive aspergillosis and candidiasis in critical care
- *Documents:* [Treatment of Invasive Pulmonary Aspergillosis and Preventive and Empirical Therapy for…](https://doi.org/10.1164/rccm.202410-2045st) (2025)
- <sub>`infect-186`, checked by an AI acting as a specialist</sub>

**Which treatment when mold infection breaks through a preventive azole?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* liposomal amphotericin plus bronchoscopy / a different mold-active azole / raise the azole dose after a low level / amphotericin plus an echinocandin
- *It depends on:* azole blood level, missed doses or poor absorption, CT pattern, species found, kidney function, neutrophil count
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: aspergillosis; ASTCT: non-Aspergillus mold infection
- <sub>`infect-187`, checked by an AI acting as a specialist</sub>

**Change the voriconazole dose or the drug after the first blood level?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* keep the dose and repeat the level / raise or lower the dose / change to isavuconazole or posaconazole
- *It depends on:* level and time since last dose, liver tests, hallucinations or vision change, CYP2C19 result, interacting drugs, response on CT
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: aspergillosis
- <sub>`infect-325`, draft</sub>

**Stop, slow or treat through shaking chills during an amphotericin infusion?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Stop and assess for allergy / Pause, give relief drugs and restart slower / Continue at a slower rate with close checks
- *It depends on:* blood pressure, oxygen level, type of amphotericin, past reactions, hives or wheeze, infusion rate
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* Local policy; FDA: amphotericin B product labels
- <sub>`infect-459`, draft</sub>

**Stop mold treatment now, or keep an antifungal going through the next chemotherapy or transplant?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* stop and repeat CT / continue full treatment / continue at a preventive dose / delay chemotherapy or transplant until the lesion is smaller
- *It depends on:* weeks treated, change on CT, planned immune suppression, neutrophil recovery, galactomannan trend, drug side effects
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: aspergillosis
- <sub>`infect-188`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Isolation precautions</b> (3)</summary>

**Clear the waiting room and trace everyone there after a possible measles patient walks in?**

- *When:* Triage · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* move patient to an airborne room, close the area and trace all / isolate patient and list contacts until the test returns / see patient outside or by separate entrance
- *It depends on:* rash and fever pattern, measles exposure, vaccine status, minutes in the room, infants, pregnant or immune-suppressed people present, room airflow
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: measles infection control
- <sub>`infect-189`, checked by an AI acting as a specialist</sub>

**Put this patient with fever and rash in airborne isolation before tests return?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* airborne isolation now / airborne plus contact isolation now / droplet precautions / standard precautions
- *It depends on:* rash pattern, vaccination history, known exposure, travel, immune status, room availability
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: isolation precautions; CDC: measles infection control
- <sub>`infect-030`, checked by an AI acting as a specialist</sub>

**End isolation for flu, COVID-19 or C. difficile while the patient is still in hospital?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* end by days and symptoms / continue until discharge / end after negative tests in weak immunity
- *It depends on:* organism, days since onset, fever and symptoms, weak immunity, bowel movements, shared room or high-risk unit
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: isolation precautions; SHEA: duration of contact precautions
- <sub>`infect-190`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Latent tuberculosis</b> (5)</summary>

**Give preventive drugs to a healthy contact of multidrug-resistant tuberculosis?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* fluoroquinolone for six to twelve months / fluoroquinolone plus a second active drug / observe closely for two years
- *It depends on:* source's fluoroquinolone susceptibility, closeness of contact, age, immune weakness, pregnancy, tendon or QT risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATS/CDC/ERS/IDSA: drug-resistant tuberculosis treatment
- *Documents:* [Treatment of Drug-Resistant Tuberculosis. An Official ATS/CDC/ERS/IDSA Clinical Practice…](https://doi.org/10.1164/rccm.201909-1874st) (2019)
- <sub>`infect-191`, checked by an AI acting as a specialist</sub>

**What next when the tuberculosis blood test is indeterminate or borderline?**

- *When:* Diagnose · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* repeat the same blood test / use the other blood test or a skin test / treat as infected for high risk / no treatment for low risk
- *It depends on:* failed positive or negative control, immune drugs or lymphocyte count, exposure risk, BCG vaccine, chest imaging, planned immune treatment
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATS/IDSA/CDC: diagnosis of tuberculosis; CDC: tuberculosis blood tests
- *Documents:* [Official American Thoracic Society/Infectious Diseases Society of America/Centers for Disease…](https://doi.org/10.1093/cid/ciw694) (2017)
- <sub>`infect-192`, checked by an AI acting as a specialist</sub>

**Delay a biologic or transplant to treat latent tuberculosis first?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* complete a month of preventive treatment first / start both together / go ahead and treat after transplant or later / choose a lower-risk immune drug
- *It depends on:* urgency of the immune drug or transplant, type of immune drug, chest imaging, liver function, rifamycin interactions, exposure history
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: latent tuberculosis treatment; AST: tuberculosis in solid organ transplant
- *Documents:* [Guidelines for the Treatment of Latent Tuberculosis Infection: Recommendations from the…](https://doi.org/10.15585/mmwr.rr6901a1) (2020)
- <sub>`infect-193`, checked by an AI acting as a specialist</sub>

**Give preventive treatment after a positive latent tuberculosis test?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* treat with a short rifamycin course / repeat or use the other test type / rule out active disease first / do not treat
- *It depends on:* exposure risk, prior BCG vaccine, age, immune suppression, chest X-ray and symptoms, liver disease
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* NTCA/CDC: latent tuberculosis treatment; USPSTF: latent tuberculosis screening
- *Documents:* [Guidelines for the Treatment of Latent Tuberculosis Infection: Recommendations from the…](https://doi.org/10.15585/mmwr.rr6901a1) (2020)
- <sub>`infect-031`, checked by an AI acting as a specialist</sub>

**Which preventive tuberculosis regimen for this person?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* weekly isoniazid plus rifapentine for three months / daily rifampin for four months, or with isoniazid for three / daily isoniazid plus rifapentine for one month / isoniazid alone for six or nine months
- *It depends on:* drug interactions including HIV drugs and warfarin, age and alcohol use, liver disease, pregnancy, contact's drug resistance, support for weekly dosing
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NTCA/CDC: latent tuberculosis treatment; HHS: opportunistic infections in adults with HIV
- *Documents:* [Guidelines for the Treatment of Latent Tuberculosis Infection: Recommendations from the…](https://doi.org/10.15585/mmwr.rr6901a1) (2020)
- *Also faced in:* [Public health, travel and occupational medicine](public-health-travel-and-occupational-medicine.md)
- <sub>`infect-194`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Leaving hospital early</b> (1)</summary>

**What to offer when a patient leaves against advice partway through treatment for a serious infection?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Supply tablets with an early visit / Give a long-acting antibiotic dose before leaving / Fix the reason for leaving and agree to stay
- *It depends on:* germ and site, days completed, tablet options, reason for leaving, phone and housing, withdrawal symptoms
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: infections in people who inject drugs; Local policy
- <sub>`infect-457`, draft</sub>

</details>

<details>
<summary><b>Malaria</b> (8)</summary>

**Test for malaria here today, or send elsewhere tonight, for fever after travel to a malaria area?**

- *When:* Triage · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* same-day smear and rapid test here / transfer now to a hospital with same-day testing / no malaria test when travel area and timing rule it out
- *It depends on:* travel area and dates, confusion, jaundice or fast breathing, smear or rapid test available on site, pregnancy or young child, preventive drug use, hours to a hospital that can test
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: malaria diagnosis and treatment
- *Documents:* [Treatment of Malaria: Guidelines for Clinicians (United States)](https://stacks.cdc.gov/view/cdc/131221/cdc_131221_DS1.pdf); [CDC Yellow Book: Malaria](https://www.cdc.gov/yellow-book/hcp/travel-associated-infections-diseases/malaria.html) (2026)
- *Also faced in:* [Public health, travel and occupational medicine](public-health-travel-and-occupational-medicine.md)
- <sub>`infect-054`, checked by an AI acting as a specialist</sub>

**Start IV artesunate for suspected severe malaria before the smear is read?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* start now and take blood first / rapid test within the hour then treat / oral drug as a bridge while artesunate arrives
- *It depends on:* consciousness, travel to a malaria area, hours until a result, breathing or kidney failure, platelet count, drug stock
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: malaria diagnosis and treatment
- *Documents:* [Treatment of Severe Malaria](https://www.cdc.gov/malaria/hcp/clinical-guidance/treatment-of-severe-malaria-1.html) (2026)
- <sub>`infect-197`, checked by an AI acting as a specialist</sub>

**Admit a patient with falciparum malaria who looks well, or treat at home?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* admit for supervised tablets and daily smears / observe until doses stay down, then daily review / treat at home with a smear next day / intensive care when danger signs appear
- *It depends on:* parasite percentage, keeping tablets down, pregnancy or young child, weak immunity or no spleen, next-day smear possible, adult at home and distance to hospital
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: malaria diagnosis and treatment
- <sub>`infect-305`, draft</sub>

**Treat this malaria with IV artesunate or with oral tablets?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* oral combination tablets / IV artesunate then an oral course / oral drug now while IV drug is obtained
- *It depends on:* parasite percentage, consciousness, kidney function, species, vomiting, pregnancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: malaria diagnosis and treatment; FDA: artesunate label
- *Documents:* [Treatment of Severe Malaria](https://www.cdc.gov/malaria/hcp/clinical-guidance/treatment-of-severe-malaria-1.html) (2026); [Treatment of Uncomplicated Malaria](https://www.cdc.gov/malaria/hcp/clinical-guidance/treatment-of-uncomplicated-malaria.html) (2026)
- <sub>`infect-055`, checked by an AI acting as a specialist</sub>

**Which drug to clear liver-stage malaria from vivax or ovale infection?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* two-week primaquine / single-dose tafenoquine with chloroquine / weekly primaquine for partial G6PD deficiency / weekly chloroquine when neither is safe
- *It depends on:* quantitative G6PD level, pregnancy, breastfed infant's G6PD level, age under 16, blood-stage drug used, psychiatric history
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: malaria diagnosis and treatment; FDA: tafenoquine label
- *Documents:* [Treatment of Uncomplicated Malaria](https://www.cdc.gov/malaria/hcp/clinical-guidance/treatment-of-uncomplicated-malaria.html) (2026); [Treatment of Malaria: Guidelines for Clinicians (United States)](https://stacks.cdc.gov/view/cdc/131221/cdc_131221_DS1.pdf); [Guidance for Using Tafenoquine for Prevention and Antirelapse Therapy for Malaria - United…](https://doi.org/10.15585/mmwr.mm6846a4) (2019)
- <sub>`infect-198`, checked by an AI acting as a specialist</sub>

**Which oral drug for uncomplicated malaria in pregnancy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* artemether-lumefantrine / chloroquine for sensitive species / quinine plus clindamycin / mefloquine
- *It depends on:* trimester, species, chloroquine resistance in travel area, vomiting, parasite count, preventive drug taken
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: malaria diagnosis and treatment
- *Documents:* [Treatment of Malaria: Guidelines for Clinicians (United States)](https://stacks.cdc.gov/view/cdc/131221/cdc_131221_DS1.pdf)
- <sub>`infect-199`, checked by an AI acting as a specialist</sub>

**Is malaria still on the smear after treatment slow clearance, drug failure or relapse?**

- *When:* Monitor · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* repeat smears and finish the course / switch drug class and send resistance tests / IV artesunate for rising count or severe signs
- *It depends on:* days since treatment, parasite count trend, species, sexual forms only, vomited or missed doses, travel area
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: malaria diagnosis and treatment
- *Documents:* [Treatment of Malaria: Guidelines for Clinicians (United States)](https://stacks.cdc.gov/view/cdc/131221/cdc_131221_DS1.pdf)
- <sub>`infect-200`, checked by an AI acting as a specialist</sub>

**How closely to follow blood counts after IV artesunate?**

- *When:* Hand over and follow up · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* weekly blood tests for four weeks / more frequent tests when counts are falling / same-day hospital review for dark urine, paleness or breathlessness
- *It depends on:* peak parasite count, hemoglobin at discharge, transfusion given, urine color, age, access to a laboratory
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: malaria diagnosis and treatment; FDA: artesunate label
- <sub>`infect-201`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Missing or weak spleen</b> (1)</summary>

**Bring in tonight a patient without a working spleen who phones with fever?**

- *When:* Triage · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Take the standby dose and come in now / Come in now by ambulance / Come in now by own transport
- *It depends on:* temperature, vaccines up to date, standby antibiotic at home, minutes to hospital, how the patient sounds, recent animal bite
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* CDC: asplenia and infection risk; Local policy
- <sub>`infect-458`, draft</sub>

</details>

<details>
<summary><b>Native joint infection</b> (2)</summary>

**Which first antibiotic for a hot native joint once fluid has been taken?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* staph cover including resistant strains / ceftriaxone for suspected gonococcus / staph plus Pseudomonas cover / hold when stable with crystals and few cells
- *It depends on:* Gram stain and crystals, sexual exposure or rash, past resistant staph, injection drug use, bite or trauma, kidney function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: Methicillin-resistant Staphylococcus aureus infections; CDC: Sexually transmitted infections treatment
- <sub>`infect-202`, checked by an AI acting as a specialist</sub>

**Give two or four weeks after washout of a native joint infection in an adult?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* two weeks / three to four weeks / six weeks for bone involvement
- *It depends on:* hand or large joint, organism, bloodstream infection, nearby bone infection, number of washouts, weak immunity
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: Methicillin-resistant Staphylococcus aureus infections
- <sub>`infect-203`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Neutropenic fever</b> (6)</summary>

**Give a preventive antibiotic during chemotherapy expected to cause long neutropenia?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* no preventive antibiotic / levofloxacin until counts recover / other oral antibiotic when levofloxacin cannot be used
- *It depends on:* expected days of neutropenia, cancer type, stem cell transplant, QT interval, prior C. difficile infection, fluoroquinolone resistance carried
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO/IDSA: antimicrobial prophylaxis in cancer; POGO: antibacterial and antifungal prophylaxis in children
- *Documents:* [Clinical Practice Guideline for Systemic Antibacterial and Antifungal Prophylaxis in Pediatric…](https://doi.org/10.1200/jco-26-00720) (2027); [Clinical practice guideline for the use of antimicrobial agents in neutropenic patients with…](https://doi.org/10.1093/cid/cir073) (2011); [Antimicrobial Prophylaxis for Adult Patients With Cancer-Related Immunosuppression: ASCO and…](https://doi.org/10.1200/jco.18.00374) (2018)
- <sub>`infect-204`, checked by an AI acting as a specialist</sub>

**Add vancomycin to the first antibiotic for neutropenic fever?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* leave it out / add now and stop in 2 to 3 days if cultures are negative / add linezolid or daptomycin instead because of prior resistant enterococcus
- *It depends on:* low blood pressure, line site redness, skin or soft tissue infection, pneumonia on imaging, prior resistant staph, severe mouth sores
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: fever and neutropenia
- *Documents:* [Clinical practice guideline for the use of antimicrobial agents in neutropenic patients with…](https://doi.org/10.1093/cid/cir073) (2011)
- <sub>`infect-205`, checked by an AI acting as a specialist</sub>

**Which first antibiotic for neutropenic fever in someone known to carry a resistant organism?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* usual antipseudomonal beta-lactam with early culture review / carbapenem / newer drug matched to the carried organism / usual drug plus an aminoglycoside
- *It depends on:* organism carried and its susceptibilities, blood pressure, recent antibiotics, kidney function, unit resistance rates, penicillin reaction history
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: fever and neutropenia; IDSA: antimicrobial-resistant gram-negative infections
- *Documents:* [Clinical practice guideline for the use of antimicrobial agents in neutropenic patients with…](https://doi.org/10.1093/cid/cir073) (2011)
- <sub>`infect-206`, checked by an AI acting as a specialist</sub>

**Add antifungal cover when fever persists after 4 to 7 days of antibiotics in neutropenia?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* CT and markers then treat only if positive / start mold-active antifungal now / continue antibiotics alone
- *It depends on:* days of fever, expected neutropenia length, chest CT, fungal markers, mold-active prophylaxis, clinical stability
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: fever and neutropenia; NCCN: prevention and treatment of cancer-related infections
- *Documents:* [Guideline for the Management of Fever and Neutropenia in Pediatric Patients With Cancer and…](https://doi.org/10.1200/jco.22.02224) (2023); [Clinical practice guideline for the use of antimicrobial agents in neutropenic patients with…](https://doi.org/10.1093/cid/cir073) (2011)
- <sub>`infect-056`, checked by an AI acting as a specialist</sub>

**Stop antibiotics before neutrophils recover when the fever has gone and cultures are negative?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* stop and watch in hospital / step down to a preventive antibiotic / continue until counts recover
- *It depends on:* hours without fever, clinical stability, infection site found, expected length of neutropenia, mouth or gut damage, age
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: fever and neutropenia; ASCO/IDSA: antimicrobial prophylaxis in cancer
- *Documents:* [Guideline for the Management of Fever and Neutropenia in Pediatric Patients With Cancer and…](https://doi.org/10.1200/jco.22.02224) (2023); [Clinical practice guideline for the use of antimicrobial agents in neutropenic patients with…](https://doi.org/10.1093/cid/cir073) (2011)
- <sub>`infect-207`, checked by an AI acting as a specialist</sub>

**Which change when a patient on antibiotics for neutropenic fever goes into shock?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* carbapenem plus an aminoglycoside and vancomycin / newer gram-negative drug matched to carriage plus vancomycin / the same broad change plus an antifungal
- *It depends on:* current antibiotics, resistant organisms carried, central line, belly pain or diarrhea, days of neutropenia, mold prevention drug
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: fever and neutropenia; SCCM: Surviving Sepsis Campaign
- *Documents:* [Clinical practice guideline for the use of antimicrobial agents in neutropenic patients with…](https://doi.org/10.1093/cid/cir073) (2011)
- <sub>`infect-208`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Nocardia and rare mycobacteria</b> (4)</summary>

**Operate, give drugs or both for fast-growing mycobacteria after surgery, injection or a tattoo?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* two or more drugs by susceptibility / drugs plus surgery or implant removal / remove a single small lesion and watch
- *It depends on:* depth and number of lesions, implant present, species and macrolide resistance, immune suppression, transplant, other cases from the same place
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATS/IDSA: nontuberculous mycobacterial disease; AST: nontuberculous mycobacteria in transplant
- *Documents:* [Management of infections due to nontuberculous mycobacteria in solid organ transplant…](https://doi.org/10.1111/ctr.13588) (2019)
- <sub>`infect-209`, checked by an AI acting as a specialist</sub>

**Start one drug or a combination for nocardia infection?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* sulfa-based drug alone / sulfa-based drug plus imipenem / three drugs including amikacin or linezolid
- *It depends on:* brain MRI result, skin only or lung, transplant or steroid use, species and susceptibility, kidney function, sulfa allergy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AST: Nocardia in solid organ transplant
- *Documents:* [Nocardia infections in solid organ transplantation: Guidelines from the Infectious Diseases…](https://doi.org/10.1111/ctr.13509) (2019)
- <sub>`infect-210`, checked by an AI acting as a specialist</sub>

**Start steroids for a leprosy reaction, or another drug, while continuing leprosy treatment?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* steroids / thalidomide under its safety program / higher-dose clofazimine / pain relief and early review
- *It depends on:* new nerve pain or weakness, painful nodules with fever, eye inflammation, pregnancy potential, diabetes, latent tuberculosis or strongyloides
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* HRSA: Hansen's disease; FDA: thalidomide label
- <sub>`infect-211`, checked by an AI acting as a specialist</sub>

**Stop nocardia treatment at 3 to 6 months, or continue for a year or more?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* stop and watch / continue full treatment / continue a preventive sulfa dose
- *It depends on:* site including brain, change on MRI or CT, ongoing immune suppression, drug side effects, past relapse
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AST: Nocardia in solid organ transplant
- *Documents:* [Nocardia infections in solid organ transplantation: Guidelines from the Infectious Diseases…](https://doi.org/10.1111/ctr.13509) (2019)
- <sub>`infect-212`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Other infection after transplant</b> (7)</summary>

**Give a live measles or chickenpox vaccine to a child who already has a transplant?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* do not give / give after specialist immune checks / rely on household vaccination and immune globulin after exposure
- *It depends on:* years since transplant, organ, immune suppression level, recent rejection, antibody and T-cell results, local measles outbreak
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AST: vaccination and safe living in solid organ transplant; AAP: Red Book
- *Documents:* [Vaccination and safe living strategies for solid organ transplant candidates and recipients:…](https://doi.org/10.1016/j.ajt.2026.07.033) (2027)
- <sub>`infect-213`, checked by an AI acting as a specialist</sub>

**Give a preventive azole to a transplant recipient at risk of valley fever or histoplasmosis?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* fluconazole / itraconazole / regular blood and urine tests without drugs / no special plan
- *It depends on:* residence or travel in the area, past infection or antibodies, donor results, time since transplant, tacrolimus interaction, liver tests
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AST: endemic fungal infections in solid organ transplant; IDSA: coccidioidomycosis
- *Documents:* [Endemic fungal infections in solid organ transplant recipients-Guidelines from the American…](https://doi.org/10.1111/ctr.13553) (2019)
- <sub>`infect-214`, checked by an AI acting as a specialist</sub>

**Which infections to test for first in fever after organ transplant, given the time since surgery?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* surgical site imaging, line and blood cultures and donor results / viral load, fungal markers and chest CT / community virus tests with lymph node exam and imaging
- *It depends on:* weeks since transplant, organ, recent rejection treatment, preventive drugs taken, donor culture results, travel and animal contact
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AST: fever and infection after solid organ transplant
- <sub>`infect-215`, checked by an AI acting as a specialist</sub>

**Is a rising adenovirus level after stem cell transplant risky enough to start cidofovir?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* repeat weekly and lower immune suppression / cidofovir with kidney protection / virus-specific T cells through a trial or expanded access
- *It depends on:* viral load height and pace, lymphocyte count, stool virus level, T-cell depletion, graft-versus-host disease, eGFR
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AST: adenovirus in solid organ transplant; Local policy
- <sub>`infect-313`, draft</sub>

**Accept an organ from a donor with a bloodstream infection or meningitis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* accept and treat the recipient / decline / wait for organism identification before deciding
- *It depends on:* organism and susceptibility, hours of active treatment in the donor, donor brain illness explained, organ involved, recipient urgency, consent
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AST: donor-derived infection; OPTN: donor-derived disease transmission
- *Documents:* [Updates on management of pretransplant and peritransplant infections: Guidance from the…](https://doi.org/10.1016/j.ajt.2026.10.019) (2027)
- <sub>`infect-216`, checked by an AI acting as a specialist</sub>

**Accept a kidney or liver from a donor with HIV for a candidate who has HIV?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* accept after resistance review and a drug plan / decline and wait for a donor without HIV / list for both kinds of donor
- *It depends on:* candidate's viral suppression, donor's treatment and resistance history, expected wait and illness severity, past serious HIV infections, drug options without a booster, candidate's wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* OPTN: HIV Organ Policy Equity Act; HHS: antiretroviral guidelines
- <sub>`infect-315`, draft</sub>

**Does a rising Epstein-Barr virus level after transplant need action before a lump or fever appears?**

- *When:* Monitor · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* repeat test in one to two weeks / lower immune suppression / scan and biopsy any node / rituximab
- *It depends on:* donor and recipient status, viral load trend, age, T-cell depleting drugs, swollen nodes or weight loss, rejection risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AST: Epstein-Barr virus and lymphoma after transplant
- *Documents:* [AST guideline on post-transplant lymphoproliferative disorders and Epstein-Barr virus (full…](https://typeset.io/journals/clinical-transplantation-3k9686au/2019) (2019)
- <sub>`infect-217`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Pelvic inflammatory disease</b> (1)</summary>

**Admit for intravenous treatment of pelvic inflammatory disease or treat at home?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* outpatient treatment with early review / admit / urgent gynecology review
- *It depends on:* pregnancy, abscess on ultrasound, vomiting, fever severity, surgical emergency not excluded, failed oral treatment
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: sexually transmitted infections treatment
- *Documents:* [Sexually Transmitted Infections Treatment Guidelines, 2021](https://doi.org/10.15585/mmwr.rr7004a1) (2021)
- <sub>`infect-032`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Phage therapy</b> (1)</summary>

**Seek phage therapy for an implant infection that antibiotics and surgery have not cured?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* request matched phage, added to antibiotics and surgery, through a trial or FDA expanded access / repeat surgery (washout or staged exchange) with antibiotics / continue suppressive antibiotics / remove the implant or limb, or comfort-focused care
- *It depends on:* stored organism for matching, surgical options left, active antibiotics left, severity and time available, immune status, trial or expanded access route
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: expanded access; Local policy
- *Documents:* [Considerations for the Use of Phage Therapy in Clinical Practice](https://doi.org/10.1128/AAC.02071-21) (2022)
- <sub>`infect-316`, draft</sub>

</details>

<details>
<summary><b>Pneumocystis pneumonia</b> (2)</summary>

**Treat suspected Pneumocystis pneumonia before a lung sample is taken?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* start now and sample within days / sample first, then decide / start now without a sample when too sick for bronchoscopy
- *It depends on:* oxygen level, CT pattern, CD4 count or steroid dose, preventive drug taken, beta-glucan, wait for bronchoscopy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* HHS: opportunistic infections in adults with HIV; AST: Pneumocystis in solid organ transplant
- *Documents:* [Pneumocystis jiroveci in solid organ transplantation: Guidelines from the American Society of…](https://doi.org/10.1111/ctr.13587) (2019)
- <sub>`infect-219`, checked by an AI acting as a specialist</sub>

**Add steroids for Pneumocystis pneumonia in a patient without HIV?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* add a steroid course / keep the current steroid dose / no added steroid / lower other immune drugs
- *It depends on:* oxygen level, hours since antibiotics began, current steroid dose, ventilation, other infection such as mold or cytomegalovirus, glucose control
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AST: Pneumocystis in solid organ transplant
- *Documents:* [Pneumocystis jiroveci in solid organ transplantation: Guidelines from the American Society of…](https://doi.org/10.1111/ctr.13587) (2019)
- <sub>`infect-220`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Pneumocystis prevention</b> (4)</summary>

**Start Pneumocystis prevention for someone on long-term steroids or other immune suppression?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* start sulfa-based drug / use alternative drug / no prevention
- *It depends on:* steroid dose and duration, second immune drug, lymphocyte count, transplant, sulfa allergy, kidney function
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: prevention and treatment of cancer-related infections; AST: Pneumocystis in solid organ transplant
- *Documents:* [Pneumocystis jiroveci in solid organ transplantation: Guidelines from the American Society of…](https://doi.org/10.1111/ctr.13587) (2019)
- <sub>`infect-033`, checked by an AI acting as a specialist</sub>

**Which drug for Pneumocystis prevention when sulfa cannot be used?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* rechallenge or desensitize to the sulfa drug / atovaquone / dapsone / monthly inhaled pentamidine
- *It depends on:* type of sulfa reaction, G6PD level, kidney function and potassium, asthma, toxoplasma antibody, blood counts
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AST: Pneumocystis in solid organ transplant; HHS: opportunistic infections in adults with HIV
- *Documents:* [Pneumocystis jiroveci in solid organ transplantation: Guidelines from the American Society of…](https://doi.org/10.1111/ctr.13587) (2019)
- <sub>`infect-218`, checked by an AI acting as a specialist</sub>

**Keep the sulfa-based drug for Pneumocystis prevention in early pregnancy or near birth?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* continue with folic acid and detailed ultrasound / change drug for the first trimester / continue and alert the newborn team about jaundice
- *It depends on:* weeks of pregnancy, CD4 count or immune drug, folic acid use, G6PD status, toxoplasma antibody, past Pneumocystis
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* HHS: opportunistic infections in adults with HIV
- <sub>`infect-221`, checked by an AI acting as a specialist</sub>

**Stop Pneumocystis prevention after transplant or immune drugs, or keep it going for longer?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* stop / continue for a set time / continue for life / change drug because of side effects
- *It depends on:* organ transplanted, steroid dose now, time since transplant or rituximab, recent rejection treatment, lymphocyte count, past Pneumocystis
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AST: Pneumocystis in solid organ transplant; NCCN: prevention and treatment of cancer-related infections
- *Documents:* [Pneumocystis jiroveci in solid organ transplantation: Guidelines from the American Society of…](https://doi.org/10.1111/ctr.13587) (2019)
- <sub>`infect-222`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Positive blood culture</b> (6)</summary>

**Repeat blood cultures during treatment of a gram-negative bloodstream infection?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* no repeat when improving with a controlled source / repeat once at one to two days / repeat until clear and look for a hidden source
- *It depends on:* source controlled, fever after 48 hours, central line or heart device, resistant organism, weak immunity, false-positive risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [The impact of follow-up blood cultures on mortality and management in patients with…](https://doi.org/10.1186/s12879-026-13579-x) (2026); [Follow-up blood cultures in Gram-negative bloodstream infections: predictors of collection and…](https://doi.org/10.1007/s15010-026-02953-1) (2026)
- <sub>`infect-223`, checked by an AI acting as a specialist</sub>

**Which heart echo, if any, for enterococcus or mouth-type strep in the blood?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* no echo with watching / surface echo / esophageal echo
- *It depends on:* number of positive cultures, unknown source, valve disease or prosthetic valve, new murmur or emboli, symptoms over a week, strep species
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AHA: Infective endocarditis
- *Documents:* [Infective Endocarditis: Diagnosis, Antibiotic Therapy, and Management: A Scientific Statement…](https://doi.org/10.1161/cir.0000000000001466) (2026)
- <sub>`infect-224`, checked by an AI acting as a specialist</sub>

**Is a skin-type staph in one blood culture bottle a contaminant?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* treat as contaminant / repeat cultures before deciding / treat as true infection
- *It depends on:* number of positive sets, time to positivity, central line or implant, fever, repeat cultures
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: catheter-related infection; CDC: blood culture contamination prevention
- <sub>`infect-034`, checked by an AI acting as a specialist</sub>

**Change antibiotics tonight on a rapid gene result from a positive blood culture?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* broaden now / narrow now / keep current drugs until full susceptibility
- *It depends on:* organism and resistance genes reported, resistance enzymes the panel cannot see, shock, current drugs, past cultures, source and mixed infection
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA/SHEA: Antibiotic stewardship programs
- <sub>`infect-225`, checked by an AI acting as a specialist</sub>

**Arrange a colonoscopy after a blood culture grows a bacterium linked to bowel cancer?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* colonoscopy once recovered / CT scan now for a gut source, then colonoscopy / no colonoscopy when a recent good one exists
- *It depends on:* species such as Streptococcus gallolyticus or Clostridium septicum, last colonoscopy, anemia or bowel symptoms, other clear source, fitness and life expectancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA: Infective endocarditis
- *Documents:* [Infective Endocarditis: Diagnosis, Antibiotic Therapy, and Management: A Scientific Statement…](https://doi.org/10.1161/cir.0000000000001466) (2026)
- <sub>`infect-226`, checked by an AI acting as a specialist</sub>

**Call back tonight a patient sent home whose blood culture has turned positive?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* return now for exam and treatment / visit next morning with repeat cultures / phone advice only for a likely contaminant in a well patient
- *It depends on:* organism or Gram stain, number of positive bottles, current symptoms by phone, valve, line or implant, weak immunity, antibiotic already given
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`infect-227`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Prosthetic joint infection</b> (4)</summary>

**Add rifampin for staph infection when the joint replacement is kept or exchanged in one stage?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* add rifampin with a partner drug once the wound is dry / partner drug alone / avoid rifampin because of interactions and use another pair
- *It depends on:* staph susceptibility to rifampin, wound dry and blood cleared, partner drug such as a fluoroquinolone, warfarin and other interacting drugs, liver tests, implant kept or exchanged
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: prosthetic joint infection
- *Documents:* [Diagnosis and management of prosthetic joint infection: clinical practice guidelines by the…](https://doi.org/10.1093/cid/cis803) (2013)
- *Also faced in:* [Orthopedics and sports medicine](orthopedics-and-sports-medicine.md)
- <sub>`infect-228`, checked by an AI acting as a specialist</sub>

**Clean out and keep the infected joint replacement, or remove it?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* debride and retain / exchange the joint in one or two stages / remove without a new joint, or amputate / long-term suppression without cure
- *It depends on:* symptom duration, implant stability, sinus tract, organism, soft tissue quality and bone loss, surgical fitness and goals
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* IDSA: prosthetic joint infection; MSIS: periprosthetic joint infection
- *Documents:* [Diagnosis and management of prosthetic joint infection: clinical practice guidelines by the…](https://doi.org/10.1093/cid/cis803) (2013)
- <sub>`infect-035`, checked by an AI acting as a specialist</sub>

**How long to give antibiotics after surgery for an infected joint replacement?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* six weeks / twelve weeks / three to six months
- *It depends on:* operation type such as retention, one-stage or two-stage exchange, organism, rifampin use, hip or knee, bone involvement, amputation level
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: Prosthetic joint infection
- *Documents:* [Diagnosis and management of prosthetic joint infection: clinical practice guidelines by the…](https://doi.org/10.1093/cid/cis803) (2013); [(Antimicrobial therapy of periprosthetic joint infection : Summary of AE guidelines (2026))](https://doi.org/10.1007/s00132-026-04851-8) (2026)
- <sub>`infect-229`, checked by an AI acting as a specialist</sub>

**Stop long-term suppressive antibiotics in a patient whose infected joint was kept?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* continue for life / stop with a relapse plan / lower the dose or change drug
- *It depends on:* years without symptoms, organism, side effects, fitness for more surgery, patient goals, loosening on X-ray
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: Prosthetic joint infection
- *Documents:* [Diagnosis and management of prosthetic joint infection: clinical practice guidelines by the…](https://doi.org/10.1093/cid/cis803) (2013)
- <sub>`infect-230`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Q fever and brucellosis</b> (2)</summary>

**Is the risk of heart infection after acute Q fever high enough to treat for about a year?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* short doxycycline course with repeat antibody tests / doxycycline plus hydroxychloroquine for about a year / echo first, then decide
- *It depends on:* valve disease on echo, artificial valve or vessel graft, age, antibody titer trend, pregnancy, eye disease and G6PD level
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: Q fever
- *Documents:* [Diagnosis and management of Q fever--United States, 2013: recommendations from CDC and the Q…](https://pubmed.ncbi.nlm.nih.gov/23535757/) (2013); [Evolution from acute Q fever to endocarditis is associated with underlying valvulopathy and…](https://doi.org/10.1093/cid/cit419) (2013)
- <sub>`infect-309`, draft</sub>

**Which drug combination for brucellosis, and for how long?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* doxycycline plus rifampin / doxycycline plus an aminoglycoside / three drugs for months for spine, heart or brain disease / trimethoprim-sulfamethoxazole based plan when doxycycline is unsuitable
- *It depends on:* spine or joint disease, heart valve or brain disease, pregnancy, age under 8, kidney function and hearing, past relapse
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: brucellosis
- <sub>`infect-319`, draft</sub>

</details>

<details>
<summary><b>Resistant gram-negative infection</b> (9)</summary>

**Is a carrier of carbapenem-resistant bacteria at high enough risk to start a newer drug before cultures?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* newer drug matched to the carried strain now / usual broad drug plus a rapid gene test / no antibiotic while another cause is sought when stable
- *It depends on:* number of body sites carrying it, intensive care stay, recent abdominal procedure, chemotherapy or radiation, shock, resistance enzyme of the carried strain
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* IDSA: antimicrobial-resistant gram-negative infections
- *Documents:* [Risk factors for carbapenem-resistant Klebsiella pneumoniae bloodstream infection among rectal…](https://doi.org/10.1111/1469-0691.12747) (2014)
- <sub>`infect-307`, draft</sub>

**Is a beta-lactamase-producing germ likely enough in this bloodstream infection to start a carbapenem?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Start a carbapenem now / Use a standard drug and wait for the result / Ask the lab for a rapid resistance test first
- *It depends on:* past resistant cultures, recent antibiotic days, recent hospital care abroad, long-term lines or devices, age, how sick the patient is
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* IDSA: resistant gram-negative infection treatment guidance
- *Documents:* [A Clinical Decision Tree to Predict Whether a Bacteremic Patient Is Infected With an…](https://pubmed.ncbi.nlm.nih.gov/27358356/) (2016)
- <sub>`infect-443`, draft</sub>

**Change ceftriaxone when Enterobacter or a similar organism grows but tests sensitive?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* continue ceftriaxone to finish / change to cefepime / change to a carbapenem / oral fluoroquinolone or sulfa drug once stable
- *It depends on:* species, infection site, source controlled, clinical response, cefepime test result, brain or heart valve infection
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: antimicrobial-resistant gram-negative infections
- *Documents:* [Infectious Diseases Society of America 2026 Guidance on the Treatment of…](https://doi.org/10.1093/cid/ciag481) (2026); [Aug 2026 IDSA Treatment of Antimicrobial Resistant Gram-Negative Infections guideline spotlight](https://www.guidelinecentral.com/insights/aug-2026-idsa-treatmentamrgramnegitiveinfection-guideline-spotlight/) (2026)
- <sub>`infect-231`, checked by an AI acting as a specialist</sub>

**Use a carbapenem when the organism makes an extended-spectrum beta-lactamase?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* carbapenem / non-carbapenem active drug / oral step-down once stable, including tebipenem for urinary infection
- *It depends on:* infection site, severity, susceptibility report, carbapenem-resistance history, allergy, oral option available
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: antimicrobial-resistant gram-negative infections; FDA: tebipenem pivoxil label
- *Documents:* [Infectious Diseases Society of America 2026 Guidance on the Treatment of…](https://doi.org/10.1093/cid/ciag481) (2026); [Aug 2026 IDSA Treatment of Antimicrobial Resistant Gram-Negative Infections guideline spotlight](https://www.guidelinecentral.com/insights/aug-2026-idsa-treatmentamrgramnegitiveinfection-guideline-spotlight/) (2026)
- <sub>`infect-036`, checked by an AI acting as a specialist</sub>

**Use an older drug instead of a newest one for a carbapenem-resistant urinary infection?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* aminoglycoside / oral drug such as fosfomycin or pivmecillinam for cystitis / newer beta-lactam combination, including cefepime-zidebactam / cefiderocol
- *It depends on:* cystitis or kidney infection, blood culture, susceptibility to aminoglycosides and oral drugs, kidney function, stent or blockage, pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: antimicrobial-resistant gram-negative infections; FDA: cefepime-zidebactam label
- *Documents:* [Infectious Diseases Society of America 2026 Guidance on the Treatment of…](https://doi.org/10.1093/cid/ciag481) (2026); [Aug 2026 IDSA Treatment of Antimicrobial Resistant Gram-Negative Infections guideline spotlight](https://www.guidelinecentral.com/insights/aug-2026-idsa-treatmentamrgramnegitiveinfection-guideline-spotlight/) (2026)
- <sub>`infect-232`, checked by an AI acting as a specialist</sub>

**Use one drug or two for Stenotrophomonas infection?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* cefiderocol / aztreonam-avibactam plus a second drug / sulfa-based drug or minocycline plus a second drug / levofloxacin plus a second drug
- *It depends on:* neutropenia, bleeding or fast-worsening pneumonia, true infection or airway carriage, susceptibility result, QT interval, kidney function
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: antimicrobial-resistant gram-negative infections
- *Documents:* [Infectious Diseases Society of America 2026 Guidance on the Treatment of…](https://doi.org/10.1093/cid/ciag481) (2026); [Aug 2026 IDSA Treatment of Antimicrobial Resistant Gram-Negative Infections guideline spotlight](https://www.guidelinecentral.com/insights/aug-2026-idsa-treatmentamrgramnegitiveinfection-guideline-spotlight/) (2026)
- <sub>`infect-233`, checked by an AI acting as a specialist</sub>

**Which drug for Pseudomonas resistant to all the usual beta-lactams?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* ceftolozane-tazobactam / ceftazidime-avibactam / imipenem-relebactam / cefiderocol
- *It depends on:* infection site such as lung, urine or blood, carbapenemase test, susceptibility to newer drugs, past newer-drug exposure, kidney function
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: antimicrobial-resistant gram-negative infections
- *Documents:* [Infectious Diseases Society of America 2026 Guidance on the Treatment of…](https://doi.org/10.1093/cid/ciag481) (2026); [Aug 2026 IDSA Treatment of Antimicrobial Resistant Gram-Negative Infections guideline spotlight](https://www.guidelinecentral.com/insights/aug-2026-idsa-treatmentamrgramnegitiveinfection-guideline-spotlight/) (2026)
- <sub>`infect-234`, checked by an AI acting as a specialist</sub>

**Which newer drug for carbapenem-resistant gut bacteria, given the resistance enzyme found?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* ceftazidime-avibactam or meropenem-vaborbactam / aztreonam-avibactam / ceftazidime-avibactam plus aztreonam / cefiderocol
- *It depends on:* carbapenemase type or none, species, susceptibility results, infection site, past newer-drug exposure, kidney function
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: antimicrobial-resistant gram-negative infections; FDA: aztreonam-avibactam label
- *Documents:* [Infectious Diseases Society of America 2026 Guidance on the Treatment of…](https://doi.org/10.1093/cid/ciag481) (2026); [Aug 2026 IDSA Treatment of Antimicrobial Resistant Gram-Negative Infections guideline spotlight](https://www.guidelinecentral.com/insights/aug-2026-idsa-treatmentamrgramnegitiveinfection-guideline-spotlight/) (2026)
- <sub>`infect-037`, checked by an AI acting as a specialist</sub>

**Which treatment for severe carbapenem-resistant Acinetobacter infection?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* sulbactam-durlobactam plus a carbapenem / high-dose ampicillin-sulbactam with a partner until it arrives / cefiderocol with a partner / polymyxin-based combination as a last resort
- *It depends on:* true infection or carriage, sulbactam-durlobactam access and result, metallo-enzyme found, infection site, kidney function, seizure risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: antimicrobial-resistant gram-negative infections; FDA: sulbactam-durlobactam label
- *Documents:* [Infectious Diseases Society of America 2026 Guidance on the Treatment of…](https://doi.org/10.1093/cid/ciag481) (2026); [Aug 2026 IDSA Treatment of Antimicrobial Resistant Gram-Negative Infections guideline spotlight](https://www.guidelinecentral.com/insights/aug-2026-idsa-treatmentamrgramnegitiveinfection-guideline-spotlight/) (2026)
- <sub>`infect-235`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Resistant organism screening</b> (3)</summary>

**Screen roommates and unit when a resistant organism is found after days without precautions?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* screen roommates only / screen the whole unit repeatedly / isolate contacts until results / flag discharged contacts for testing
- *It depends on:* organism such as Candida auris or carbapenemase producer, days shared, shared bathroom or device, contacts already discharged, care needs, transfer facility
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: multidrug-resistant organism containment; CDC: Candida auris screening
- *Documents:* [Interim Guidance for a Public Health Response to Contain Novel or Targeted Multidrug-resistant…](https://www.cdc.gov/hai/containment/guidelines.html) (2022)
- <sub>`infect-237`, checked by an AI acting as a specialist</sub>

**Screen this admission for Candida auris or carbapenem-resistant bacteria?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* screen and isolate until results / screen without isolation / no screening
- *It depends on:* recent care abroad or in a long-term acute care facility, ventilator or tracheostomy, prior colonization, outbreak at sending facility, unit type
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: Candida auris screening; CDC: multidrug-resistant organism containment
- <sub>`infect-057`, checked by an AI acting as a specialist</sub>

**Use antiseptic baths and nasal treatment for every ICU patient, or only known carriers?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* every ICU patient / carriers found by screening / antiseptic baths alone / standard hygiene only
- *It depends on:* unit staph and bloodstream infection rates, admission screening in place, mupirocin resistance, skin reactions, age, length of stay
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SHEA/IDSA/APIC: resistant staph prevention in hospitals; CDC: Staph aureus prevention strategies
- <sub>`infect-236`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Resistant staph and enterococcus</b> (4)</summary>

**Give linezolid to a patient taking an antidepressant or methadone?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* give linezolid with close watching / stop the antidepressant and give linezolid / choose another antibiotic / use tedizolid
- *It depends on:* antidepressant type and dose, number of serotonin drugs, other active drugs, planned length, opioid use, ability to watch closely
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: linezolid label
- *Documents:* [FDA Drug Safety Communication: Serious CNS reactions possible when linezolid (Zyvox) is given…](https://www.fda.gov/Drugs/DrugSafety/ucm265305.htm) (2011)
- *Also faced in:* [Medication safety and care transitions](medication-safety-and-care-transitions.md)
- <sub>`infect-238`, checked by an AI acting as a specialist</sub>

**Which drug for vancomycin-resistant enterococcus in the blood?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* high-dose daptomycin / linezolid / daptomycin plus a beta-lactam / ampicillin for a sensitive strain
- *It depends on:* species, daptomycin susceptibility, heart valve infection, lung focus, platelet count, serotonin drugs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA: infective endocarditis; IDSA: catheter-related infection
- <sub>`infect-239`, checked by an AI acting as a specialist</sub>

**Guide vancomycin dosing by total daily exposure or by trough level?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* total exposure from software with one or two levels / two timed levels and a formula / trough only for short courses / change to another drug
- *It depends on:* severity of resistant staph infection, kidney function and trend, obesity or dialysis, age, other kidney-toxic drugs, software access
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ASHP/IDSA/PIDS/SIDP: vancomycin monitoring
- *Documents:* [Therapeutic Monitoring of Vancomycin for Serious Methicillin-resistant Staphylococcus aureus…](https://doi.org/10.1093/cid/ciaa303) (2020)
- <sub>`infect-240`, checked by an AI acting as a specialist</sub>

**Stop linezolid when platelets fall or numbness starts?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* continue with twice-weekly counts / lower the dose by blood level / change to tedizolid / change to another drug class
- *It depends on:* weeks of treatment, platelet trend, kidney function, nerve or vision symptoms, lactate, remaining course
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: linezolid label
- <sub>`infect-241`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Respiratory viral infection</b> (11)</summary>

**Give a preventive antiviral after household exposure to COVID-19?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* no drug, with testing if symptoms start / ensitrelvir course started within three days of contact / test now and treat as infection if positive
- *It depends on:* hours since contact, age and risk conditions, immune suppression, pregnancy potential, interacting drugs, symptoms or positive test already
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: ensitrelvir label
- <sub>`infect-242`, checked by an AI acting as a specialist</sub>

**Give preventive flu drugs to a person living with someone who has influenza?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* preventive oseltamivir course / single-dose baloxavir / treat at the first symptom / no drug
- *It depends on:* hours since exposure, own risk conditions, vaccination this season, immune suppression, pregnancy, age
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: influenza antiviral drugs; IDSA: seasonal influenza
- *Documents:* [Table 2. Recommended Dosage and Duration of Influenza Antiviral Medications for Treatment or…](https://www.cdc.gov/flu/pdf/professionals/antivirals/Antiviral-Medications-Table2.pdf); [2018 Update on Diagnosis, Treatment, Chemoprophylaxis, and Institutional Outbreak Management…](https://www.idsociety.org/globalassets/idsa/practice-guidelines/2018-seasonal-influenza.pdf) (2018)
- <sub>`infect-243`, checked by an AI acting as a specialist</sub>

**Test and treat for bird flu a patient who is ill after contact with sick cattle or poultry?**

- *When:* Triage · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* isolate, send a public health bird flu test and start oseltamivir / test for seasonal flu only / monitor for ten days without testing when well
- *It depends on:* type and date of animal contact, red eyes or breathing symptoms, protective equipment worn, severity, household contacts at risk, seasonal flu test result
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: avian influenza
- *Documents:* [Highly Pathogenic Avian Influenza A(H5N1) Virus: Interim Recommendations for Prevention,…](https://www.cdc.gov/bird-flu/prevention/hpai-interim-recommendations.html)
- <sub>`infect-244`, checked by an AI acting as a specialist</sub>

**Add baricitinib, tocilizumab or neither to dexamethasone in worsening COVID-19?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* add baricitinib / add tocilizumab / dexamethasone alone and reassess / abatacept or infliximab when neither can be used
- *It depends on:* oxygen support level and pace, inflammatory markers, kidney function, clot risk, active second infection, other immune drugs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: COVID-19 treatment; FDA: baricitinib label
- *Documents:* [2025 Clinical Practice Guideline Update by the Infectious Diseases Society of America on the…](https://doi.org/10.1093/cid/ciaf681) (2026)
- <sub>`infect-245`, checked by an AI acting as a specialist</sub>

**Give remdesivir to a patient admitted with COVID-19?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* give and stop at discharge or course end / give a short course when no oxygen is needed but risk is high / do not give when ventilated or late
- *It depends on:* oxygen need, day of illness, immune suppression, ventilator use, liver enzymes, reason for admission
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: COVID-19 treatment; FDA: remdesivir label
- <sub>`infect-246`, checked by an AI acting as a specialist</sub>

**Give ribavirin for RSV after stem cell or lung transplant?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* supportive care and close review / oral ribavirin / inhaled ribavirin / ribavirin with immune globulin
- *It depends on:* transplant type and time since, lymphocyte count, chest imaging, oxygen need, graft-versus-host disease, pregnancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AST: respiratory viruses in transplant; FDA: ribavirin inhalation label
- <sub>`infect-247`, checked by an AI acting as a specialist</sub>

**Start an antiviral for influenza or COVID-19 in this outpatient?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* start oral antiviral / no antiviral with safety-net advice / refer for IV antiviral
- *It depends on:* virus found or suspected, days since symptom onset, age, pregnancy or other risk condition, immune suppression, drug interactions and kidney function
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: influenza antiviral drugs; IDSA: COVID-19 treatment
- *Documents:* [Influenza Antiviral Medications: Summary for Clinicians](https://www.cdc.gov/flu/hcp/antivirals/summary-clinicians.html) (2026); [2025 Clinical Practice Guideline Update by the Infectious Diseases Society of America on the…](https://doi.org/10.1093/cid/ciaf680) (2026)
- <sub>`infect-058`, checked by an AI acting as a specialist</sub>

**Start dexamethasone for COVID-19 when oxygen levels are borderline?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* start and stop when off oxygen / hold and recheck oxygen / keep the usual steroid dose only
- *It depends on:* oxygen saturation on room air, usual oxygen level, day of illness, steroid already taken, diabetes, strongyloides risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: COVID-19 treatment
- <sub>`infect-248`, checked by an AI acting as a specialist</sub>

**Which antiviral plan for influenza in hospital: oseltamivir alone, longer or combined?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* oseltamivir for the standard course / longer oseltamivir course / add baloxavir / peramivir by vein when the gut cannot absorb
- *It depends on:* gut absorption, breathing support, immune suppression, continued viral shedding, resistance result, kidney function
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: influenza antiviral drugs; IDSA: seasonal influenza
- *Documents:* [Influenza Antiviral Medications: Summary for Clinicians](https://www.cdc.gov/flu/hcp/antivirals/summary-clinicians.html) (2026); [Table 2. Recommended Dosage and Duration of Influenza Antiviral Medications for Treatment or…](https://www.cdc.gov/flu/pdf/professionals/antivirals/Antiviral-Medications-Table2.pdf); [2018 Update on Diagnosis, Treatment, Chemoprophylaxis, and Institutional Outbreak Management…](https://www.idsociety.org/globalassets/idsa/practice-guidelines/2018-seasonal-influenza.pdf) (2018)
- *Also faced in:* [Critical care](critical-care.md)
- <sub>`infect-249`, checked by an AI acting as a specialist</sub>

**Which COVID-19 antiviral plan when nirmatrelvir clashes with the patient's regular drugs?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* pause or lower the regular drug during treatment / remdesivir by vein for three days / molnupiravir when neither is possible / no antiviral when risk is low
- *It depends on:* name of the clashing drug, safety of pausing it, day of illness, transplant drug levels, kidney function, infusion access
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: COVID-19 treatment; FDA: nirmatrelvir-ritonavir label
- *Documents:* [2025 Clinical Practice Guideline Update by the Infectious Diseases Society of America on the…](https://doi.org/10.1093/cid/ciaf680) (2026)
- <sub>`infect-250`, checked by an AI acting as a specialist</sub>

**Treat again or for longer when COVID-19 persists for weeks in a patient with weak immunity?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* longer or combined antivirals / add high-titer convalescent plasma / reduce immune suppression where possible / watch when well with falling virus
- *It depends on:* weeks positive and viral load, symptoms and lung imaging, B-cell drug use, antibody level, prior antiviral courses, planned chemotherapy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: COVID-19 treatment; AST: respiratory viruses in transplant
- <sub>`infect-251`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Sepsis</b> (4)</summary>

**Keep trying for blood cultures before the first antibiotic when veins are very hard?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Draw from another site and then treat / Give the antibiotic now and culture right after / Call a skilled drawer with a strict time limit
- *It depends on:* blood pressure, failed attempts so far, minutes since sepsis was recognized, existing lines, suspected heart valve infection, skilled staff nearby
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* SCCM: sepsis blood cultures and antimicrobial timing
- *Documents:* [Surviving Sepsis Campaign: International Guidelines for Management of Sepsis and Septic Shock…](https://doi.org/10.1097/ccm.0000000000007075) (2026)
- <sub>`infect-441`, draft</sub>

**Is this emergency patient with a blood culture ordered at high risk of sepsis within 24 hours?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* antibiotics now and ICU review / rapid assessment then antibiotics within 3 hours / monitor without antibiotics
- *It depends on:* sepsis risk score, vital signs, lactate, white cell and platelet counts, likely source, immune status
- *AI:* ▲ informs. Today: authorized product, such as Sepsis ImmunoScore
- *Guidance to check:* SCCM: Surviving Sepsis Campaign
- *Documents:* [DEN230036 Sepsis ImmunoScore](https://www.accessdata.fda.gov/cdrh_docs/pdf23/DEN230036.pdf) (2024)
- <sub>`infect-059`, checked by an AI acting as a specialist</sub>

**Which sepsis antibiotic goes in first when there is only one working vein?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Give the broad fast drug first / Give both together through compatible tubing / Place a second line or bone needle and give both
- *It depends on:* likely source, breadth of each drug, infusion time, drug compatibility, allergy history, speed of getting a second line
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* SCCM: sepsis antimicrobials; Local policy
- <sub>`infect-440`, draft</sub>

**Run this penicillin-type or carbapenem dose quickly, or over several hours?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Give a short infusion / Give a first quick dose then long infusions / Run a continuous infusion
- *It depends on:* illness severity, resistance of the germ, kidney function, number of free lines, drug stability, other infusions due
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SCCM: sepsis beta-lactam infusion
- *Documents:* [Surviving Sepsis Campaign: International Guidelines for Management of Sepsis and Septic Shock…](https://doi.org/10.1097/ccm.0000000000007075) (2026)
- <sub>`infect-442`, draft</sub>

</details>

<details>
<summary><b>Sexual health clinic</b> (3)</summary>

**Which walk-in at a sexual health clinic is seen first when slots run short?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* See a clinician now / Send to nurse-only testing / Book a visit within days
- *It depends on:* symptoms, recent exposure within days, pregnancy, known positive result, age, chance of not returning
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: sexually transmitted infections clinical services
- <sub>`infect-461`, draft</sub>

**Use express testing without an exam, or see a clinician for this visit?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Express self-collected testing / Full clinician visit / Testing now with a phone visit later
- *It depends on:* symptoms, known contact with infection, pregnancy, HIV prevention need, past infections, patient wish
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: sexually transmitted infections express visits
- <sub>`infect-462`, draft</sub>

**Which next step when a patient with a positive gonorrhea or syphilis test can't be reached?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Try another agreed contact route / Ask health department staff to find the patient / Send a letter with no result shown
- *It depends on:* test result, pregnancy, days since the result, contact attempts made, consent for messages, partners at risk
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* CDC: partner services; CDC: STI Treatment Guidelines
- <sub>`infect-463`, draft</sub>

</details>

<details>
<summary><b>Shingles and chickenpox</b> (2)</summary>

**Which protection after chickenpox exposure in a pregnant or immune-suppressed person without immunity?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* varicella immune globulin / oral acyclovir or valacyclovir course / vaccine when not pregnant and immunity is normal / watch and treat at first spot
- *It depends on:* antibody result or vaccine history, days since exposure, pregnancy, type of immune suppression, closeness of contact
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: varicella postexposure prophylaxis; AAP: Red Book
- *Documents:* [Updated recommendations for use of VariZIG--United States, 2013](https://pubmed.ncbi.nlm.nih.gov/23863705/) (2013); [Practice bulletin no. 151: Cytomegalovirus, parvovirus B19, varicella zoster, and…](https://doi.org/10.1097/01.aog.0000466430.19823.53) (2015)
- *Also faced in:* [Obstetrics and gynecology](obstetrics-and-gynecology.md)
- <sub>`infect-252`, checked by an AI acting as a specialist</sub>

**Give intravenous acyclovir or tablets for shingles in a person with weak immunity?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* oral valacyclovir at home with early review / admit for intravenous acyclovir with airborne and contact isolation / same-day eye review plus antiviral
- *It depends on:* number of skin areas involved or spread, eye, ear or brain signs, type and depth of immune suppression, kidney function, days since rash began, ability to take tablets
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: shingles clinical guidance; HHS: opportunistic infections in adults with HIV
- <sub>`infect-253`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Skin and soft tissue infection</b> (9)</summary>

**Offer staph clearance washes and nasal ointment for repeated boils?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* hygiene and wound covering only / nasal mupirocin plus antiseptic washes / treat the whole household / short oral course added
- *It depends on:* number of episodes, household members affected, culture result, groin or armpit pattern of hidradenitis, shared towels or sports, skin tolerance
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: Skin and soft tissue infections; IDSA: Methicillin-resistant Staphylococcus aureus infections
- *Documents:* [Practice guidelines for the diagnosis and management of skin and soft tissue infections: 2014…](https://doi.org/10.1093/cid/ciu444) (2014)
- <sub>`infect-254`, checked by an AI acting as a specialist</sub>

**Start long-term penicillin after repeated leg cellulitis?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* treat swelling and toe web disease first / add daily or monthly penicillin / standby antibiotic at home
- *It depends on:* episodes per year, leg swelling, toe web fungus, body mass index, penicillin allergy, episodes truly infection
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: Skin and soft tissue infections
- *Documents:* [Practice guidelines for the diagnosis and management of skin and soft tissue infections: 2014…](https://doi.org/10.1093/cid/ciu444) (2014)
- <sub>`infect-255`, checked by an AI acting as a specialist</sub>

**Take a surface swab, a deep sample or no culture from this draining wound?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Take no culture / Clean the wound and take deep tissue / Swab fresh pus after cleaning
- *It depends on:* signs of spreading infection, wound depth, bone exposed, recent antibiotics, past resistant germs, plan for surgery
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* IDSA/ASM: microbiology laboratory use; IDSA: skin and soft tissue infections
- *Documents:* [Guide to Utilization of the Microbiology Laboratory for Diagnosis of Infectious Diseases: 2024…](https://doi.org/10.1093/cid/ciae104) (2024)
- <sub>`infect-446`, draft</sub>

**Add clindamycin, linezolid or immune globulin for severe group A strep infection with shock?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* penicillin plus clindamycin / penicillin plus linezolid / add immune globulin to the toxin-blocking pair
- *It depends on:* toxic shock features, clindamycin resistance locally, surgery done, kidney function, serotonin drugs, hours since onset
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: Skin and soft tissue infections; CDC: Streptococcal toxic shock syndrome
- *Documents:* [Practice guidelines for the diagnosis and management of skin and soft tissue infections: 2014…](https://doi.org/10.1093/cid/ciu444) (2014)
- <sub>`infect-256`, checked by an AI acting as a specialist</sub>

**Add methicillin-resistant staph cover for cellulitis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* strep-focused drug only / add resistant staph cover / drain and culture first
- *It depends on:* pus or abscess, prior resistant staph, injection drug use, systemic illness, failed first antibiotic
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: skin and soft tissue infections
- *Documents:* [Practice guidelines for the diagnosis and management of skin and soft tissue infections: 2014…](https://doi.org/10.1093/cid/ciu444) (2014)
- <sub>`infect-038`, checked by an AI acting as a specialist</sub>

**Cover Vibrio, Aeromonas or fish-tank germs in a wound infection after water contact?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* doxycycline plus ceftriaxone now with surgical review / fluoroquinolone or similar for fresh water / biopsy and culture for a slow nodule
- *It depends on:* salt, brackish or fresh water, liver disease or iron overload, blood blisters or shock, hours or weeks since injury, raw shellfish eaten, fish tank or medicinal leech
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: Vibrio infection; IDSA: Skin and soft tissue infections
- *Documents:* [Practice guidelines for the diagnosis and management of skin and soft tissue infections: 2014…](https://doi.org/10.1093/cid/ciu444) (2014)
- <sub>`infect-257`, checked by an AI acting as a specialist</sub>

**Give one long-acting antibiotic dose for skin infection instead of a hospital stay?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* oral antibiotics at home / single dalbavancin or oritavancin dose with recheck / admit for intravenous treatment
- *It depends on:* sepsis or deep infection, resistant staph risk, vein access, kidney function, reliable recheck in two days, cost and coverage
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: dalbavancin label; FDA: oritavancin label
- <sub>`infect-258`, checked by an AI acting as a specialist</sub>

**Stop cellulitis antibiotics at day 5 when the skin is still red?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* stop and elevate the leg / extend to 7 to 10 days / scan for abscess or change drug
- *It depends on:* warmth, pain and edge shrinking, fever gone, abscess, lymphedema or obesity, weak immunity, mimic such as stasis
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: Skin and soft tissue infections
- *Documents:* [Practice guidelines for the diagnosis and management of skin and soft tissue infections: 2014…](https://doi.org/10.1093/cid/ciu444) (2014)
- <sub>`infect-259`, checked by an AI acting as a specialist</sub>

**Call a surgeon tonight when skin redness keeps spreading past the marked line?**

- *When:* Monitor · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Call the surgeon now / Recheck the line within one to two hours / Change the antibiotic and recheck the same day
- *It depends on:* speed of spread, pain out of proportion, numb or dusky skin, blood pressure, lactate, hours on antibiotics
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: skin and soft tissue infections; Surgical Infection Society: skin and soft tissue infection
- *Documents:* [Practice guidelines for the diagnosis and management of skin and soft tissue infections: 2014…](https://doi.org/10.1093/cid/ciu444) (2014)
- <sub>`infect-447`, draft</sub>

</details>

<details>
<summary><b>Spinal epidural abscess</b> (1)</summary>

**Get an emergency whole-spine MRI for back pain with fever or infection risk?**

- *When:* Triage · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* whole-spine MRI now / transfer tonight for MRI / inflammatory markers first and MRI if raised, when there is no nerve deficit
- *It depends on:* new weakness or bladder change, fever, injection drug use or recent bloodstream infection, inflammatory markers, recent spine procedure, MRI available on site
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: low back pain imaging; IDSA: vertebral osteomyelitis
- *Documents:* [2015 Infectious Diseases Society of America (IDSA) Clinical Practice Guidelines for the…](https://doi.org/10.1093/cid/civ482) (2015)
- <sub>`infect-039`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Staph aureus bloodstream infection</b> (11)</summary>

**Is an echo through the esophagus needed in Staph aureus bloodstream infection?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* surface echo only / add esophageal echo / repeat echo in about a week
- *It depends on:* surface echo quality, prosthetic valve or pacemaker, days of positive cultures, community onset, embolic signs
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* IDSA: Staphylococcus aureus bacteremia; AHA: infective endocarditis
- *Documents:* [Infective Endocarditis: Diagnosis, Antibiotic Therapy, and Management: A Scientific Statement…](https://doi.org/10.1161/cir.0000000000001466) (2026)
- <sub>`infect-040`, checked by an AI acting as a specialist</sub>

**Order a heart echo in a child with Staph aureus bloodstream infection?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* surface echo now / no echo when cultures clear fast and a bone focus explains it / add esophageal echo
- *It depends on:* days of positive cultures, congenital heart disease, new murmur or embolic signs, central line, bone or joint focus found, methicillin resistance
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: Staphylococcus aureus bacteremia
- <sub>`infect-260`, checked by an AI acting as a specialist</sub>

**Scan the whole body for hidden spread in Staph aureus bloodstream infection, or only where it hurts?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* scan only where symptoms point / PET with CT of the whole body / CT of chest and belly plus spine MRI when PET is not available
- *It depends on:* days of positive cultures, community onset, implants or grafts, back pain or other focal signs, fever at 72 hours, kidney function and contrast risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: Staphylococcus aureus bacteremia
- <sub>`infect-261`, checked by an AI acting as a specialist</sub>

**Take blood cultures when Staph aureus grows in the urine?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* blood cultures today before antibiotics / treat as urine infection and review / remove catheter and repeat urine culture
- *It depends on:* fever or chills, urinary catheter or recent urinary procedure, urinary symptoms, heart valve or implant, back pain, recent intravenous line
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`infect-262`, checked by an AI acting as a specialist</sub>

**Is this Staph aureus bloodstream infection low risk enough for a 2-week course?**

- *When:* Risk and prognosis · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* treat for 2 weeks / treat for 4 to 6 weeks / whole-body imaging before deciding
- *It depends on:* follow-up culture clearance, echo result, implants or grafts, deep or spread focus, fever at 72 hours, dialysis
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: Staphylococcus aureus bacteremia
- <sub>`infect-041`, checked by an AI acting as a specialist</sub>

**Which first drug for a methicillin-resistant Staph aureus bloodstream infection?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* vancomycin / daptomycin when the lung is not the source / ceftobiprole
- *It depends on:* lung infection, kidney function, vancomycin susceptibility and past exposure, brain or valve involvement, muscle enzyme and statin use, drug-level monitoring available
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: Methicillin-resistant Staphylococcus aureus infections; FDA: ceftobiprole label
- <sub>`infect-263`, checked by an AI acting as a specialist</sub>

**Which main drug for a Staph aureus bloodstream infection sensitive to methicillin?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* cefazolin / nafcillin or oxacillin / penicillin when the laboratory confirms susceptibility
- *It depends on:* brain or spine cord involvement, penicillin susceptibility confirmed by the laboratory, kidney function, allergy history, size of undrained infection, sodium and liver tests
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA: Infective endocarditis
- *Documents:* [Benzylpenicillin versus flucloxacillin or cloxacillin for the treatment of…](https://doi.org/10.1016/s0140-6736%2826%2900761-0) (2026); [Effectiveness and safety of cefazolin vs antistaphylococcal penicillins for…](https://doi.org/10.1128/aac.01765-25) (2026)
- <sub>`infect-264`, checked by an AI acting as a specialist</sub>

**Use a video infection specialist or transfer the patient for Staph aureus in the blood at a small hospital?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* bedside specialist visit here / video specialist plus a care checklist / transfer to a larger hospital
- *It depends on:* specialist on site, esophageal echo and MRI on site, valve or implant, days of positive cultures, surgery likely, patient and family wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: telehealth in infectious diseases
- *Documents:* [Successful Use of Telemedicine Infectious Diseases Consultation With an Antimicrobial…](https://doi.org/10.1093/ofid/ofab229) (2021)
- <sub>`infect-317`, draft</sub>

**Finish Staph aureus bloodstream treatment with dalbavancin, tablets or daily intravenous drug?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* daily intravenous drug / two spaced dalbavancin doses / tablets with close follow-up
- *It depends on:* blood cultures cleared, brain infection or left-sided valve infection, retained infected implant, kidney function, home infusion safety, tablet absorption and reliability
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: Staphylococcus aureus bacteremia; AHA: Infective endocarditis
- *Documents:* [Infective Endocarditis: Diagnosis, Antibiotic Therapy, and Management: A Scientific Statement…](https://doi.org/10.1161/cir.0000000000001466) (2026); [Dalbavancin for Treatment of Staphylococcus aureus Bacteremia: The DOTS Randomized Clinical…](https://doi.org/10.1001/jama.2025.12543) (2025)
- <sub>`infect-265`, checked by an AI acting as a specialist</sub>

**Change or add drugs when Staph aureus blood cultures stay positive for days?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* find and drain a focus first / switch drug / add a second drug
- *It depends on:* days positive, undrained focus, drug levels, susceptibility, lung involvement, retained device
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: Staphylococcus aureus bacteremia
- <sub>`infect-042`, checked by an AI acting as a specialist</sub>

**How soon to repeat blood cultures in Staph aureus bloodstream infection, and when to stop?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat every day until clear / Repeat every two days until clear / Stop once clear and repeat only if fever returns
- *It depends on:* date of last positive culture, fever, source removed or not, heart valve or device, drug in use, new pain
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* IDSA: methicillin-resistant Staph aureus infections
- <sub>`infect-444`, draft</sub>

</details>

<details>
<summary><b>Starting HIV treatment</b> (7)</summary>

**Is the risk of an immune flare high enough to add prednisone when HIV drugs start during tuberculosis?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* add a short preventive prednisone course / start HIV drugs without a steroid and review early / use the separate steroid plan for brain disease
- *It depends on:* CD4 count, weeks of tuberculosis treatment, rifampin resistance, brain involvement, Kaposi sarcoma, hepatitis B or strongyloides risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* HHS: opportunistic infections in adults with HIV
- *Documents:* [Prednisone for the Prevention of Paradoxical Tuberculosis-Associated IRIS](https://doi.org/10.1056/NEJMoa1800762) (2018)
- <sub>`infect-308`, draft</sub>

**Delay HIV treatment when tuberculosis or cryptococcal meningitis is present?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* start HIV drugs within two weeks / start later, within about two months / hold until brain infection is controlled
- *It depends on:* CD4 count, infection site, brain involvement, weeks of infection treatment so far, response to infection treatment, drug interactions
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* HHS: opportunistic infections in adults with HIV; HHS: antiretroviral guidelines
- <sub>`infect-043`, checked by an AI acting as a specialist</sub>

**Start HIV drugs in a person whose virus stays undetectable without treatment?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* start treatment / observe with regular viral load and CD4 count / refer to a research study while observing
- *It depends on:* years of control, brief viral rises, CD4 count trend, heart or cancer risk, pregnancy plans, patient preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* HHS: antiretroviral guidelines; IAS-USA: antiretroviral treatment
- *Documents:* [Antiretroviral Drugs for Treatment of HIV Infection in Adults: 2026 Recommendations of the…](https://doi.org/10.1001/jama.2026.19722) (2026)
- <sub>`infect-266`, checked by an AI acting as a specialist</sub>

**Which HIV drugs to combine with a rifamycin during tuberculosis treatment?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* dolutegravir at adjusted dose with rifampin / efavirenz-based regimen / change rifampin to rifabutin and adjust
- *It depends on:* rifampin or rifapentine or rifabutin, current HIV regimen, resistance history, pregnancy, hepatitis B status, long-acting injections in use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* HHS: antiretroviral guidelines; HHS: opportunistic infections in adults with HIV
- <sub>`infect-267`, checked by an AI acting as a specialist</sub>

**Which first HIV regimen to start on the day of diagnosis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* integrase inhibitor based pill / boosted protease inhibitor regimen pending resistance test / two-drug regimen once results are known
- *It depends on:* prior cabotegravir prevention injections, hepatitis B status, pregnancy potential, kidney function, viral load, drug interactions
- *AI:* ● recommends. Today: early research
- *Guidance to check:* HHS: antiretroviral guidelines
- *Documents:* [What's New in the Guidelines (adult and adolescent antiretroviral guidelines)](https://clinicalinfo.hiv.gov/en/guidelines/adult-and-adolescent-arv/) (2026); [Antiretroviral Drugs for Treatment of HIV Infection in Adults: 2026 Recommendations of the…](https://doi.org/10.1001/jama.2026.19722) (2026)
- <sub>`infect-060`, checked by an AI acting as a specialist</sub>

**Which first HIV regimen when chronic hepatitis B is also present?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* integrase inhibitor with tenofovir alafenamide and emtricitabine / integrase inhibitor with tenofovir disoproxil and lamivudine / HIV regimen without tenofovir plus entecavir
- *It depends on:* hepatitis B DNA level, liver scarring, eGFR, bone disease, HIV resistance test, hepatitis D test
- *AI:* ● recommends. Today: early research
- *Guidance to check:* HHS: antiretroviral guidelines; AASLD: chronic hepatitis B
- *Documents:* [What's New in the Guidelines (adult and adolescent antiretroviral guidelines)](https://clinicalinfo.hiv.gov/en/guidelines/adult-and-adolescent-arv/) (2026)
- <sub>`infect-268`, checked by an AI acting as a specialist</sub>

**Restart HIV drugs today, or test first, when a person returns after months without treatment?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* restart the last regimen today and send tests / start a high-barrier regimen today / wait for resistance results / rule out brain or lung infection first
- *It depends on:* last regimen and why it stopped, past resistance, headache or cough or vision change, last CD4 count, hepatitis B status, barriers to staying in care
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* HHS: antiretroviral guidelines
- <sub>`infect-324`, draft</sub>

</details>

<details>
<summary><b>Syphilis</b> (8)</summary>

**Do a lumbar puncture in syphilis with eye, ear or neurologic symptoms?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* puncture then treat / treat as neurologic syphilis without puncture for isolated eye or ear disease / same-day eye or hearing exam, then decide
- *It depends on:* cranial nerve signs, vision or hearing loss, eye exam confirms disease, HIV status, titer, treatment delay
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: sexually transmitted infections treatment
- *Documents:* [Sexually Transmitted Infections Treatment Guidelines, 2021](https://doi.org/10.15585/mmwr.rr7004a1) (2021)
- *Also faced in:* [Ophthalmology](ophthalmology.md)
- <sub>`infect-044`, checked by an AI acting as a specialist</sub>

**Add a second penicillin dose a week later for early syphilis in pregnancy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* standard single dose for the stage / add a second dose one week later / three weekly doses when the length of infection is unknown
- *It depends on:* stage of syphilis, weeks of pregnancy, fetal ultrasound signs, antibody titer, true penicillin allergy, penicillin supply
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: sexually transmitted infections treatment; ACOG: syphilis in pregnancy
- *Documents:* [Sexually Transmitted Infections Treatment Guidelines, 2021](https://doi.org/10.15585/mmwr.rr7004a1) (2021)
- <sub>`infect-270`, checked by an AI acting as a specialist</sub>

**Give one or three weekly penicillin injections for syphilis found without symptoms?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* one injection as early infection / three weekly injections as unknown length / nerve and eye exam with lumbar puncture first if signs
- *It depends on:* date of last negative test, symptoms or known contact in the past year, antibody titer, earlier treatment, pregnancy, nerve or eye signs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: sexually transmitted infections treatment
- *Documents:* [Sexually Transmitted Infections Treatment Guidelines, 2021](https://doi.org/10.15585/mmwr.rr7004a1) (2021)
- <sub>`infect-271`, checked by an AI acting as a specialist</sub>

**Treat a sexual partner exposed to syphilis before blood results are back?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* treat today and send blood tests / test and wait for results / send tests and treat only if follow-up is uncertain
- *It depends on:* days since last contact, stage in the index patient, chance of follow-up, pregnancy, past syphilis and titer, symptoms, penicillin allergy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: sexually transmitted infections treatment
- *Documents:* [Sexually Transmitted Infections Treatment Guidelines, 2021](https://doi.org/10.15585/mmwr.rr7004a1) (2021)
- <sub>`infect-269`, checked by an AI acting as a specialist</sub>

**Use doxycycline instead of penicillin injections for syphilis with allergy or short supply?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* penicillin injection after allergy testing or desensitization / doxycycline for two or four weeks / ceftriaxone course / imported penicillin product through public health
- *It depends on:* pregnancy, stage of syphilis, nerve, eye or ear signs, type of allergic reaction, HIV status, likelihood of finishing weeks of pills
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: sexually transmitted infections treatment
- *Documents:* [Sexually Transmitted Infections Treatment Guidelines, 2021](https://doi.org/10.15585/mmwr.rr7004a1) (2021)
- <sub>`infect-272`, checked by an AI acting as a specialist</sub>

**Which drug for syphilis of the eye, ear or brain?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* intravenous penicillin / penicillin after desensitization / intramuscular procaine penicillin with probenecid if available / daily ceftriaxone
- *It depends on:* true penicillin allergy, vision or hearing loss, pregnancy, access to inpatient or home infusion, adherence, eGFR
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: sexually transmitted infections treatment
- *Documents:* [Sexually Transmitted Infections Treatment Guidelines, 2021](https://doi.org/10.15585/mmwr.rr7004a1) (2021)
- <sub>`infect-273`, checked by an AI acting as a specialist</sub>

**Restart the three-injection penicillin course when a weekly syphilis dose is late?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* give the next dose and carry on / restart the whole course / change to daily doxycycline if not pregnant
- *It depends on:* days since last dose, pregnancy, doses already given, penicillin supply, chance of return
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: sexually transmitted infections treatment
- *Documents:* [Sexually Transmitted Infections Treatment Guidelines, 2021](https://doi.org/10.15585/mmwr.rr7004a1) (2021)
- <sub>`infect-274`, checked by an AI acting as a specialist</sub>

**Is a syphilis titer that has not fallen a treatment failure, reinfection or slow response?**

- *When:* Monitor · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* observe with repeat titers / retreat / lumbar puncture and retreat
- *It depends on:* titer change, months since treatment, stage treated, new exposure, HIV status, symptoms
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: sexually transmitted infections treatment
- *Documents:* [Sexually Transmitted Infections Treatment Guidelines, 2021](https://doi.org/10.15585/mmwr.rr7004a1) (2021)
- <sub>`infect-045`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Tick-borne infection</b> (9)</summary>

**Give one preventive dose of doxycycline after this tick bite?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* single dose / watch for rash and fever for 30 days / remove tick and reassure when low risk
- *It depends on:* tick type, hours attached, hours since removal, Lyme rate in area, pregnancy, age
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA/AAN/ACR: Lyme disease
- *Documents:* [Clinical Practice Guidelines by the Infectious Diseases Society of America (IDSA), American…](https://doi.org/10.1093/cid/ciaa1215) (2021)
- <sub>`infect-275`, checked by an AI acting as a specialist</sub>

**Start doxycycline today for possible spotted fever in an adult or child before a rash appears?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* start doxycycline now / start with meningitis or sepsis drugs / blood tests now and recheck within a day when very low risk
- *It depends on:* fever and headache in tick season, area, platelet, sodium and liver results, day of illness, pregnancy, sepsis or meningitis signs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: tickborne rickettsial diseases; AAP: Red Book
- *Documents:* [Diagnosis and Management of Tickborne Rickettsial Diseases: Rocky Mountain Spotted Fever and…](https://doi.org/10.15585/mmwr.rr6502a1) (2016)
- <sub>`infect-276`, checked by an AI acting as a specialist</sub>

**Treat a spreading rash as Lyme disease without a blood test?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* treat now without testing / paired blood tests when the rash is atypical / treat as skin infection or another rash
- *It depends on:* rash size and pace, tick area and season, days since bite, multiple spots, travel to southern states, tenderness or blistering
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA/AAN/ACR: Lyme disease
- *Documents:* [Clinical Practice Guidelines by the Infectious Diseases Society of America (IDSA), American…](https://doi.org/10.1093/cid/ciaa1215) (2021)
- <sub>`infect-277`, checked by an AI acting as a specialist</sub>

**Admit a patient with Lyme disease and a slow or blocked heartbeat for monitoring?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* oral doxycycline at home for mild delay without symptoms / admit with continuous ECG and IV ceftriaxone / temporary pacing, not a permanent pacemaker
- *It depends on:* PR interval on ECG, degree of heart block, fainting or breathlessness or chest pain, age, tick area and rash, troponin or heart function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA/AAN/ACR: Lyme disease
- *Documents:* [Clinical Practice Guidelines by the Infectious Diseases Society of America (IDSA), American…](https://doi.org/10.1093/cid/ciaa1215) (2021)
- <sub>`infect-278`, checked by an AI acting as a specialist</sub>

**Add exchange transfusion to drug treatment for severe babesiosis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* drugs alone with daily smears / red cell exchange plus drugs / simple transfusion plus drugs
- *It depends on:* parasite percentage, hemolysis, lung, kidney or liver failure, no spleen, response to drugs, pregnancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: babesiosis; ASFA: therapeutic apheresis
- *Documents:* [Clinical Practice Guidelines by the Infectious Diseases Society of America (IDSA): 2020…](https://doi.org/10.1093/cid/ciaa1216) (2021); [Guidelines on the Use of Therapeutic Apheresis in Clinical Practice-Evidence-Based Approach…](https://doi.org/10.1002/jca.70141) (2026)
- <sub>`infect-279`, checked by an AI acting as a specialist</sub>

**Treat Lyme facial palsy with doxycycline alone, or do a spinal tap first?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* oral doxycycline / spinal tap then decide / IV ceftriaxone for brain or cord disease
- *It depends on:* headache or stiff neck, both sides affected, brain or cord signs, Lyme blood test, pregnancy, days since onset
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA/AAN/ACR: Lyme disease
- *Documents:* [Clinical Practice Guidelines by the Infectious Diseases Society of America (IDSA), American…](https://doi.org/10.1093/cid/ciaa1215) (2021)
- <sub>`infect-280`, checked by an AI acting as a specialist</sub>

**Extend babesiosis treatment beyond the usual course in a person with weak immunity?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* stop at the usual end and watch / continue for weeks until smears stay clear / change the drug pair when parasites persist
- *It depends on:* B-cell drug use or lymphoma, no spleen, parasites on repeat smears, symptoms, past relapse, QT interval
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: babesiosis
- *Documents:* [Clinical Practice Guidelines by the Infectious Diseases Society of America (IDSA): 2020…](https://doi.org/10.1093/cid/ciaa1216) (2021)
- <sub>`infect-320`, draft</sub>

**Give more antibiotics for fatigue and pain months after treated Lyme disease?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* no antibiotics, symptom care and rehabilitation / test for another illness / retreat only with objective signs or reinfection
- *It depends on:* objective signs such as swelling or nerve change, first treatment given, new tick bite, sleep and mood, other illness tests
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA/AAN/ACR: Lyme disease; CDC: Lyme disease
- *Documents:* [Clinical Practice Guidelines by the Infectious Diseases Society of America (IDSA), American…](https://doi.org/10.1093/cid/ciaa1215) (2021)
- <sub>`infect-281`, checked by an AI acting as a specialist</sub>

**Which next treatment when Lyme arthritis persists after one antibiotic course?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* watch when mild / second oral course / IV ceftriaxone when little or no response / rheumatology drugs after repeat treatment fails
- *It depends on:* swelling severity, missed doses, improvement so far, joint fluid result, courses given, other joint disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA/AAN/ACR: Lyme disease
- *Documents:* [Clinical Practice Guidelines by the Infectious Diseases Society of America (IDSA), American…](https://doi.org/10.1093/cid/ciaa1215) (2021)
- *Also faced in:* [Rheumatology](rheumatology.md)
- <sub>`infect-282`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Urinary tract infection</b> (7)</summary>

**Test for and treat urine bacteria before this operation in a patient without symptoms?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* culture and brief targeted treatment before urologic surgery / no test or treatment before other surgery / usual surgical dose only
- *It depends on:* urologic surgery with bleeding expected, joint or other surgery, urinary catheter or stent, past resistant organisms, usual surgical dose planned
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: Asymptomatic bacteriuria
- *Documents:* [Clinical Practice Guideline for the Management of Asymptomatic Bacteriuria: 2019 Update by the…](https://doi.org/10.1093/cid/ciy1121) (2019)
- <sub>`infect-283`, checked by an AI acting as a specialist</sub>

**Treat bacteria in the urine of a kidney transplant recipient without symptoms?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* no treatment and watch / treat in the first weeks after transplant / repeat culture and scan when creatinine rises
- *It depends on:* weeks since transplant, creatinine change, stent or catheter, past graft infection, resistant organism, repeat culture result
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: Asymptomatic bacteriuria; AST: Urinary tract infection in solid organ transplant
- *Documents:* [Clinical Practice Guideline for the Management of Asymptomatic Bacteriuria: 2019 Update by the…](https://doi.org/10.1093/cid/ciy1121) (2019)
- <sub>`infect-284`, checked by an AI acting as a specialist</sub>

**Which first antibiotic for kidney infection or urinary infection with fever?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* narrow IV or oral agent / broader agent for resistance risk / carbapenem or newer agent for shock with resistance risk
- *It depends on:* sepsis or shock, resistance on prior urine cultures, recent antibiotic exposure, local resistance rates, allergy, kidney function
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: complicated urinary tract infection
- *Documents:* [Clinical Practice Guidelines by Infectious Diseases Society of America: 2025 Guideline on…](https://doi.org/10.1093/cid/ciaf460) (2026)
- <sub>`infect-061`, checked by an AI acting as a specialist</sub>

**Which tablet for a prostate infection when fluoroquinolones cannot be used?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* trimethoprim-sulfamethoxazole / repeated-dose fosfomycin / doxycycline when susceptible / intravenous drug throughout
- *It depends on:* susceptibility report, allergy or tendon and QT risk, kidney function and potassium, resistant enzyme producer, abscess, sexually transmitted cause
- *AI:* ● recommends. Today: early research
- *Guidance to check:* WikiGuidelines: Urinary tract infection
- *Documents:* [Guidelines for the Prevention, Diagnosis, and Management of Urinary Tract Infections in…](https://doi.org/10.1001/jamanetworkopen.2024.44495) (2024)
- <sub>`infect-285`, checked by an AI acting as a specialist</sub>

**Which tablet for a woman's bladder infection resistant to the usual drugs?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* nitrofurantoin or fosfomycin / pivmecillinam / gepotidacin / sulopenem with probenecid
- *It depends on:* susceptibility report, fever or flank pain, pregnancy, kidney function, long QT and interacting drugs, gout or uric acid stones
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: Antimicrobial-resistant gram-negative infections; FDA: gepotidacin label
- *Documents:* [Gepotidacin (Blujepa) for the Treatment of Uncomplicated UTIs in Female Patients](https://www.aafp.org/afp/2026/1100/steps-gepotidacin-uncomplicated-utis-female-patients) (2026); [Evidentiary Standards for Newly Approved Antibiotics for Uncomplicated Urinary Tract Infections](https://www.mdpi.com/2079-6382/15/3/238) (2026); [Treatment of Antimicrobial Resistant Gram-Negative Infections](https://www.guidelinecentral.com/insights/aug-2026-idsa-treatmentofamrgramnegativeinfections-guideline-video/) (2026)
- <sub>`infect-286`, checked by an AI acting as a specialist</sub>

**Give one week or longer to a man with a urine infection?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* about seven days / ten to fourteen days for suspected prostate infection / prostate scan and longer course when not improving
- *It depends on:* fever, prostate tenderness or retention, drug that reaches the prostate, response by day 3, bloodstream infection, abscess or blockage
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: Complicated urinary tract infection
- *Documents:* [Clinical Practice Guidelines by Infectious Diseases Society of America (IDSA): 2025 Guidelines…](https://doi.org/10.1093/cid/ciaf462) (2026)
- <sub>`infect-287`, checked by an AI acting as a specialist</sub>

**Scan the kidneys when fever lasts three days into treatment of a kidney infection?**

- *When:* Monitor · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Order a CT scan today / Order an ultrasound today / Change the antibiotic by culture and recheck tomorrow
- *It depends on:* urine culture sensitivity, blood pressure, kidney stones or blockage, diabetes, pregnancy, creatinine trend
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: complicated urinary tract infection; ACR: acute pyelonephritis imaging
- <sub>`infect-448`, draft</sub>

</details>

<details>
<summary><b>Valley fever and histoplasmosis</b> (8)</summary>

**Test for valley fever before a biologic or other immune drug in someone from the endemic area?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* antibody test and chest X-ray first / start with regular antibody checks / preventive fluconazole after past infection / treat active disease and delay
- *It depends on:* time lived in the endemic area, past infection, antibody test, chest X-ray, planned drug class, liver tests
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: coccidioidomycosis
- *Documents:* [2016 Infectious Diseases Society of America (IDSA) Clinical Practice Guideline for the…](https://doi.org/10.1093/cid/ciw360) (2016)
- <sub>`infect-288`, checked by an AI acting as a specialist</sub>

**Give antifungal drugs for a histoplasma lung nodule found by chance?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* no antifungal / no drug but repeat CT / treat before planned immune suppression
- *It depends on:* symptoms, calcium in nodule, immune suppression now or planned, growth on scans, cancer excluded, smoking history
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: histoplasmosis
- *Documents:* [2025 Clinical Practice Guideline Update by the Infectious Diseases Society of America on…](https://doi.org/10.1093/cid/ciaf256) (2026)
- <sub>`infect-289`, checked by an AI acting as a specialist</sub>

**Start amphotericin or an azole for histoplasmosis or blastomycosis with spread or low oxygen?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* liposomal amphotericin then itraconazole / itraconazole from the start when mild / amphotericin then a brain-active azole / add a steroid for lung failure
- *It depends on:* oxygen need, brain involvement, immune suppression, kidney function, heart failure, gut absorption
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: histoplasmosis; IDSA: blastomycosis
- <sub>`infect-290`, checked by an AI acting as a specialist</sub>

**Treat mild or moderate acute lung histoplasmosis, or watch?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* watch without drugs / itraconazole course / treat now when immune suppressed
- *It depends on:* weeks of symptoms, oxygen level, immune suppression, spread outside lung, large lymph nodes, pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: histoplasmosis
- *Documents:* [2025 Clinical Practice Guideline Update by the Infectious Diseases Society of America on…](https://doi.org/10.1093/cid/ciaf256) (2026)
- <sub>`infect-291`, checked by an AI acting as a specialist</sub>

**Treat mild valley fever of the lung, or watch?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* watch with repeat titers and X-ray / fluconazole for months / search for spread before deciding
- *It depends on:* weeks of symptoms, weight loss, antibody titer, immune suppression or diabetes, pregnancy, size of lung shadow
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: coccidioidomycosis
- *Documents:* [2016 Infectious Diseases Society of America (IDSA) Clinical Practice Guideline for the…](https://doi.org/10.1093/cid/ciw360) (2016)
- <sub>`infect-292`, checked by an AI acting as a specialist</sub>

**Which plan for valley fever or histoplasmosis diagnosed in pregnancy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* close watch without drugs / amphotericin / azole after the first trimester / treat after delivery with placenta and baby checked
- *It depends on:* trimester, lung only or spread, meningitis, titer trend, oxygen level, azole already taken
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: coccidioidomycosis; IDSA: histoplasmosis
- *Documents:* [2016 Infectious Diseases Society of America (IDSA) Clinical Practice Guideline for the…](https://doi.org/10.1093/cid/ciw360) (2016)
- <sub>`infect-293`, checked by an AI acting as a specialist</sub>

**Stop the azole after a year for controlled histoplasmosis or valley fever outside the brain?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* stop and recheck markers / continue at a lower dose / continue while immune suppression lasts
- *It depends on:* months treated, antigen or titer trend, ongoing immune suppression, CD4 count, bone or spread disease, past relapse
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: histoplasmosis; IDSA: coccidioidomycosis
- *Documents:* [2016 Infectious Diseases Society of America (IDSA) Clinical Practice Guideline for the…](https://doi.org/10.1093/cid/ciw360) (2016); [2025 Clinical Practice Guideline Update by the Infectious Diseases Society of America on…](https://doi.org/10.1093/cid/ciaf256) (2026)
- <sub>`infect-294`, checked by an AI acting as a specialist</sub>

**Which change when valley fever meningitis worsens on fluconazole?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* raise the fluconazole dose / switch to another azole / add amphotericin into spinal fluid / drain or shunt raised pressure plus drug change
- *It depends on:* spinal fluid pressure and antibody titer, ventricle size, missed doses, drug level, interacting drugs, stroke
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: coccidioidomycosis
- *Documents:* [2016 Infectious Diseases Society of America (IDSA) Clinical Practice Guideline for the…](https://doi.org/10.1093/cid/ciw360) (2016)
- <sub>`infect-295`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Vertebral osteomyelitis</b> (4)</summary>

**Hold antibiotics until a spine biopsy is taken in suspected vertebral infection?**

- *When:* Choose tests · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* hold until biopsy / start now / treat on blood cultures without biopsy
- *It depends on:* neurologic deficit, sepsis, blood culture result, biopsy delay, recent antibiotics
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: vertebral osteomyelitis
- *Documents:* [2015 Infectious Diseases Society of America (IDSA) Clinical Practice Guidelines for the…](https://doi.org/10.1093/cid/civ482) (2015)
- <sub>`infect-046`, checked by an AI acting as a specialist</sub>

**Repeat the spine biopsy after a negative first sample?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* second needle biopsy after a drug-free gap / open or camera-assisted biopsy / treat for likely organisms without more sampling
- *It depends on:* antibiotics before the first sample, blood cultures, nerve deficit, tuberculosis or Brucella exposure, needle or open sample, pain and marker trend
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: Vertebral osteomyelitis
- *Documents:* [2015 Infectious Diseases Society of America (IDSA) Clinical Practice Guidelines for the…](https://doi.org/10.1093/cid/civ482) (2015)
- <sub>`infect-296`, checked by an AI acting as a specialist</sub>

**Give six weeks or longer for spine bone infection?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* six weeks / eight to twelve weeks / long suppression with retained hardware
- *It depends on:* undrained abscess, methicillin-resistant Staph aureus, dialysis or weak immunity, spinal hardware, inflammatory marker trend, tuberculosis or Brucella
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: Vertebral osteomyelitis
- *Documents:* [2015 Infectious Diseases Society of America (IDSA) Clinical Practice Guidelines for the…](https://doi.org/10.1093/cid/civ482) (2015)
- <sub>`infect-297`, checked by an AI acting as a specialist</sub>

**Change treatment when a follow-up spine MRI looks worse but the patient feels better?**

- *When:* Monitor · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* finish the planned course / repeat biopsy or cultures / extend antibiotics and rescan / call spine surgeon for new weakness or instability
- *It depends on:* pain and nerve exam, inflammatory markers at four weeks, soft tissue or abscess change, bone change only, drug adherence, original organism known
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: Vertebral osteomyelitis
- *Documents:* [2015 Infectious Diseases Society of America (IDSA) Clinical Practice Guidelines for the…](https://doi.org/10.1093/cid/civ482) (2015)
- <sub>`infect-298`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Worms and parasites</b> (6)</summary>

**Test an adult who has lived in Latin America for Chagas disease?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* blood test now, confirmed by a second type / test only with heart or gut signs / no test when no exposure
- *It depends on:* country and months lived there, relative with Chagas, ECG block or weak heart, childbearing plans, planned immune suppression, kissing bug contact
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: Chagas disease; AHA: Chagas cardiomyopathy
- *Documents:* [Recommendations for Screening and Diagnosis of Chagas Disease in the United States](https://doi.org/10.1093/infdis/jiab513) (2022)
- <sub>`infect-299`, checked by an AI acting as a specialist</sub>

**Test for strongyloides, or give ivermectin now, before steroids or chemotherapy?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* test and wait when steroids can wait / ivermectin now without waiting / check for Loa loa before ivermectin
- *It depends on:* birthplace or travel, eosinophil count, hours until steroids, steroid dose and length, Central Africa stay and Loa loa, pregnancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: strongyloidiasis; AST: parasitic infections in transplant
- *Documents:* [Intestinal Parasites: refugee health domestic guidance](https://www.cdc.gov/immigrant-refugee-health/hcp/domestic-guidance/intestinal-parasites.html) (2025)
- <sub>`infect-300`, checked by an AI acting as a specialist</sub>

**Give antiparasitic drugs for brain cysts from pork tapeworm, or hold them?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* steroid then albendazole / steroid then albendazole plus praziquantel / hold antiparasitics and control pressure or remove cyst / seizure drug only for calcified cysts
- *It depends on:* number and stage of cysts, raised pressure or blocked fluid, cyst site, eye cysts, seizures, strongyloides and tuberculosis tests
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA/ASTMH: neurocysticercosis
- *Documents:* [Diagnosis and Treatment of Neurocysticercosis: 2017 Clinical Practice Guidelines by the…](https://doi.org/10.1093/cid/cix1084) (2018)
- <sub>`infect-301`, checked by an AI acting as a specialist</sub>

**Give antiparasitic treatment for long-standing Chagas disease in an adult?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* benznidazole / nifurtimox / heart follow-up without drug / delay until after pregnancy
- *It depends on:* age, ECG and heart function, pregnancy plans, immune suppression, liver and kidney tests, drug reaction risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: Chagas disease; AHA: Chagas cardiomyopathy
- *Documents:* [Clinical Care of Chagas Disease](https://www.cdc.gov/chagas/hcp/clinical-care/index.html) (2026)
- <sub>`infect-302`, checked by an AI acting as a specialist</sub>

**Which ivermectin plan for overwhelming strongyloides when the gut is not absorbing?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* ivermectin by mouth or tube daily until clear / add rectal ivermectin / injected veterinary form with FDA permission / add albendazole
- *It depends on:* ileus, larvae in sputum or blood, gram-negative sepsis or meningitis, steroid need, Loa loa risk, veterinary drug access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: strongyloidiasis; AST: parasitic infections in transplant
- *Documents:* [Intestinal Parasites: refugee health domestic guidance](https://www.cdc.gov/immigrant-refugee-health/hcp/domestic-guidance/intestinal-parasites.html) (2025)
- <sub>`infect-303`, checked by an AI acting as a specialist</sub>

**Which treatment for a skin sore from leishmaniasis: watch, local or whole-body?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* watch a healing sore / heat, freezing or injections / oral miltefosine / IV liposomal amphotericin
- *It depends on:* species and travel area, number and size of sores, face or joint site, nose or mouth signs, immune suppression, pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA/ASTMH: leishmaniasis; FDA: miltefosine label
- *Documents:* [Diagnosis and Treatment of Leishmaniasis: Clinical Practice Guidelines by the Infectious…](https://doi.org/10.1093/cid/ciw670) (2016)
- <sub>`infect-304`, checked by an AI acting as a specialist</sub>

</details>

## Documents behind this page

255 of 359 decisions name a document. When one of these changes, the decisions that use it need another look.

<details>
<summary>See all 133 documents</summary>

| Document | From | Decisions | How far AI read it |
| :--- | :--- | ---: | :--- |
| [Sexually Transmitted Infections Treatment Guidelines, 2021](https://doi.org/10.15585/mmwr.rr7004a1) (2021) | CDC | 23 | AI opened the full text |
| [Infective Endocarditis: Diagnosis, Antibiotic Therapy, and Management: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/cir.0000000000001466) (2026) | AHA | 9 | AI read the summary |
| [Infectious Diseases Society of America 2026 Guidance on the Treatment of Antimicrobial-Resistant Gram-Negative Infections](https://doi.org/10.1093/cid/ciag481) (2026) | IDSA | 8 | AI read the summary |
| [Aug 2026 IDSA Treatment of Antimicrobial Resistant Gram-Negative Infections guideline spotlight](https://www.guidelinecentral.com/insights/aug-2026-idsa-treatmentamrgramnegitiveinfection-guideline-spotlight/) (2026) | Guideline Central (summary of IDSA) | 7 | AI opened the full text |
| [Practice guidelines for the diagnosis and management of skin and soft tissue infections: 2014 update by the Infectious Diseases Society of America](https://doi.org/10.1093/cid/ciu444) (2014) | IDSA | 7 | AI read the summary |
| [What's New in the Guidelines (adult and adolescent antiretroviral guidelines)](https://clinicalinfo.hiv.gov/en/guidelines/adult-and-adolescent-arv/) (2026) | HHS | 7 | AI read the summary |
| [Antiretroviral Drugs for Treatment of HIV Infection in Adults: 2026 Recommendations of the International Antiviral Society-USA Panel](https://doi.org/10.1001/jama.2026.19722) (2026) | IAS-USA | 6 | AI read the summary |
| [Clinical Practice Guidelines by the Infectious Diseases Society of America (IDSA), American Academy of Neurology (AAN), and American College of Rheumatology (ACR): 2020 Guidelines for the Prevention, Diagnosis and Treatment of Lyme Disease](https://doi.org/10.1093/cid/ciaa1215) (2021) | IDSA/AAN/ACR | 6 | AI read the summary |
| [Clinical practice guideline for the use of antimicrobial agents in neutropenic patients with cancer: 2010 update by the infectious diseases society of america](https://doi.org/10.1093/cid/cir073) (2011) | IDSA | 6 | AI saw it only in search results |
| [Official American Thoracic Society/Centers for Disease Control and Prevention/Infectious Diseases Society of America Clinical Practice Guidelines: Treatment of Drug-Susceptible Tuberculosis](https://doi.org/10.1093/cid/ciw376) (2016) | ATS/CDC/IDSA | 6 | AI read the summary |
| [2015 Infectious Diseases Society of America (IDSA) Clinical Practice Guidelines for the Diagnosis and Treatment of Native Vertebral Osteomyelitis in Adults](https://doi.org/10.1093/cid/civ482) (2015) | IDSA | 5 | AI read the summary |
| [2016 Infectious Diseases Society of America (IDSA) Clinical Practice Guideline for the Treatment of Coccidioidomycosis](https://doi.org/10.1093/cid/ciw360) (2016) | IDSA | 5 | AI read the summary |
| [2017 Infectious Diseases Society of America Clinical Practice Guidelines for the Diagnosis and Management of Infectious Diarrhea](https://doi.org/10.1093/cid/cix669) (2017) | IDSA | 5 | AI read the summary |
| [Antiretroviral Postexposure Prophylaxis After Sexual, Injection Drug Use, or Other Nonoccupational Exposure to HIV - CDC Recommendations, United States, 2025](https://doi.org/10.15585/mmwr.rr7401a1) (2025) | CDC | 5 | AI opened the full text |
| [Clinical updates: PrEP (page for providers)](https://www.sf.gov/cityclinic-providers-clinical-updates-prep) (2026) | San Francisco City Clinic | 5 | AI opened the full text |
| [Cytomegalovirus in solid organ transplant recipients-Guidelines of the American Society of Transplantation Infectious Diseases Community of Practice](https://doi.org/10.1111/ctr.13512) (2019) | AST | 5 | AI read the summary |
| [Management of Adults With Hospital-acquired and Ventilator-associated Pneumonia: 2016 Clinical Practice Guidelines by the Infectious Diseases Society of America and the American Thoracic Society](https://doi.org/10.1093/cid/ciw353) (2016) | IDSA/ATS | 5 | AI read the summary |
| [Pneumocystis jiroveci in solid organ transplantation: Guidelines from the American Society of Transplantation Infectious Diseases Community of Practice](https://doi.org/10.1111/ctr.13587) (2019) | AST | 5 | AI read the summary |
| [Practice guidelines for the management of bacterial meningitis](https://doi.org/10.1086/425368) (2004) | IDSA | 5 | AI saw it only in search results |
| [What's New in the Guidelines (perinatal HIV guidelines, June 25, 2026)](https://clinicalinfo.hiv.gov/en/node/9453) (2026) | HHS | 5 | AI saw it only in search results |
| [Antiretroviral Drugs for Treatment and Prevention of HIV in Adults: 2024 Recommendations of the International Antiviral Society-USA Panel](https://doi.org/10.1001/jama.2024.24543) (2025) | IAS-USA | 4 | AI read the summary |
| [Clinical Practice Guidelines for Clostridium difficile Infection in Adults and Children: 2017 Update by the Infectious Diseases Society of America (IDSA) and Society for Healthcare Epidemiology of America (SHEA)](https://doi.org/10.1093/cid/cix1085) (2018) | IDSA/SHEA | 4 | AI read the summary |
| [Clinical practice guidelines for the diagnosis and management of intravascular catheter-related infection: 2009 Update by the Infectious Diseases Society of America](https://doi.org/10.1086/599376) (2009) | IDSA | 4 | AI read the summary |
| [Diagnosis and management of prosthetic joint infection: clinical practice guidelines by the Infectious Diseases Society of America](https://doi.org/10.1093/cid/cis803) (2013) | IDSA | 4 | AI read the summary |
| [Global guideline for the diagnosis and management of candidiasis: an initiative of the ECMM in cooperation with ISHAM and ASM](https://doi.org/10.1016/s1473-3099%2824%2900749-7) (2025) | ECMM/ISHAM/ASM | 4 | AI read the summary |
| [IWGDF/IDSA Guidelines on the Diagnosis and Treatment of Diabetes-related Foot Infections (IWGDF/IDSA 2023)](https://doi.org/10.1093/cid/ciad527) (2023) | IWGDF/IDSA | 4 | AI read the summary |
| [The management of encephalitis: clinical practice guidelines by the Infectious Diseases Society of America](https://doi.org/10.1086/589747) (2008) | IDSA | 4 | AI read the summary |
| [Treatment of Malaria: Guidelines for Clinicians (United States)](https://stacks.cdc.gov/view/cdc/131221/cdc_131221_DS1.pdf) | CDC | 4 | AI saw it only in search results |
| [2018 Infectious Diseases Society of America Clinical Practice Guideline for the Management of Outpatient Parenteral Antimicrobial Therapy](https://doi.org/10.1093/cid/ciy745) (2019) | IDSA | 3 | AI read the summary |
| [2025 Clinical Practice Guideline Update by the Infectious Diseases Society of America on Histoplasmosis: Treatment of Asymptomatic Histoplasma Pulmonary Nodules (Histoplasmomas) and Mild or Moderate Acute Pulmonary Histoplasmosis in Adults, Children, and Pregnant People](https://doi.org/10.1093/cid/ciaf256) (2026) | IDSA | 3 | AI read the summary |
| [ACG Clinical Guidelines: Prevention, Diagnosis, and Treatment of Clostridioides difficile Infections](https://doi.org/10.14309/ajg.0000000000001278) (2021) | ACG | 3 | AI read the summary |
| [Diagnosis and Management of Community-acquired Pneumonia: An Official American Thoracic Society Clinical Practice Guideline](https://doi.org/10.1164/rccm.202507-1692st) (2026) | ATS | 3 | AI read the summary |
| [European society of Clinical Microbiology and Infectious Diseases guidelines on diagnosis and treatment of brain abscess in children and adults](https://doi.org/10.1016/j.cmi.2023.08.016) (2024) | European Society of Clinical Microbiology and Infectious Diseases | 3 | AI read the summary |
| [Guide to Utilization of the Microbiology Laboratory for Diagnosis of Infectious Diseases: 2024 Update by the Infectious Diseases Society of America (IDSA) and the American Society for Microbiology (ASM)](https://doi.org/10.1093/cid/ciae104) (2024) | IDSA/ASM | 3 | AI read the summary |
| [Guidelines for the Treatment of Latent Tuberculosis Infection: Recommendations from the National Tuberculosis Controllers Association and CDC, 2020](https://doi.org/10.15585/mmwr.rr6901a1) (2020) | NTCA/CDC | 3 | AI opened the full text |
| [Surviving Sepsis Campaign: International Guidelines for Management of Sepsis and Septic Shock 2026](https://doi.org/10.1097/ccm.0000000000007075) (2026) | SCCM/ESICM | 3 | AI saw it only in search results |
| [Treatment of Drug-Resistant Tuberculosis. An Official ATS/CDC/ERS/IDSA Clinical Practice Guideline](https://doi.org/10.1164/rccm.201909-1874st) (2019) | ATS/CDC/ERS/IDSA | 3 | AI opened the full text |
| [Updates on the Treatment of Drug-Susceptible and Drug-Resistant Tuberculosis: An Official ATS/CDC/ERS/IDSA Clinical Practice Guideline](https://doi.org/10.1164/rccm.202410-2096st) (2025) | ATS/CDC/ERS/IDSA | 3 | AI opened the full text |
| [2018 Update on Diagnosis, Treatment, Chemoprophylaxis, and Institutional Outbreak Management of Seasonal Influenza](https://www.idsociety.org/globalassets/idsa/practice-guidelines/2018-seasonal-influenza.pdf) (2018) | IDSA | 2 | AI saw it only in search results |
| [2025 Clinical Practice Guideline Update by the Infectious Diseases Society of America on the Treatment and Management of COVID-19: Antiviral Treatment for Mild to Moderate COVID-19 in Adults](https://doi.org/10.1093/cid/ciaf680) (2026) | IDSA | 2 | AI read the summary |
| [2025 Update to WikiGuidelines for the management of pyogenic osteomyelitis in adults](https://doi.org/10.1016/j.amjmed.2025.10.040) (2026) | WikiGuidelines | 2 | AI saw it only in search results |
| [AGA Clinical Practice Guideline on Fecal Microbiota-Based Therapies for Select Gastrointestinal Diseases](https://doi.org/10.1053/j.gastro.2024.01.008) (2024) | AGA | 2 | AI read the summary |
| [Antimicrobial Prophylaxis for Adult Patients With Cancer-Related Immunosuppression: ASCO and IDSA Clinical Practice Guideline Update](https://doi.org/10.1200/jco.18.00374) (2018) | ASCO/IDSA | 2 | AI read the summary |
| [Clinical Practice Guideline by the Infectious Diseases Society of America (IDSA) and Society for Healthcare Epidemiology of America (SHEA): 2021 Focused Update Guidelines on Management of Clostridioides difficile Infection in Adults](https://doi.org/10.1093/cid/ciab549) (2021) | IDSA/SHEA | 2 | AI read the summary |
| [Clinical Practice Guideline for Systemic Antibacterial and Antifungal Prophylaxis in Pediatric Patients With Cancer and Hematopoietic Cell Transplant Recipients: 2026 Update](https://doi.org/10.1200/jco-26-00720) (2027) | POGO | 2 | AI read the summary |
| [Clinical Practice Guideline for the Management of Asymptomatic Bacteriuria: 2019 Update by the Infectious Diseases Society of America](https://doi.org/10.1093/cid/ciy1121) (2019) | IDSA | 2 | AI read the summary |
| [Clinical Practice Guidelines by Infectious Diseases Society of America (IDSA): 2025 Guidelines on Management and Treatment of Complicated Urinary Tract Infections--Duration of Antibiotics for Complicated UTI](https://doi.org/10.1093/cid/ciaf462) (2026) | IDSA | 2 | AI read the summary |
| [Clinical Practice Guidelines by the Infectious Diseases Society of America (IDSA): 2020 Guideline on Diagnosis and Management of Babesiosis](https://doi.org/10.1093/cid/ciaa1216) (2021) | IDSA | 2 | AI read the summary |
| [Delphi consensus recommendations for preventing and treating cardiac implantable electronic device infections beyond current guidelines](https://doi.org/10.1038/s41598-026-49515-x) (2026) | Delphi panel | 2 | AI read the summary |
| [Dengue Case Management (pocket guide)](https://www.cdc.gov/dengue/media/pdfs/342849-A_Dengue_PocketGuide_UPDATE_2024.pdf) (2024) | CDC | 2 | AI saw it only in search results |
| [Guideline for the Management of Fever and Neutropenia in Pediatric Patients With Cancer and Hematopoietic Cell Transplantation Recipients: 2023 Update](https://doi.org/10.1200/jco.22.02224) (2023) | International Pediatric Fever and Neutropenia Guideline Panel | 2 | AI read the summary |
| [Influenza Antiviral Medications: Summary for Clinicians](https://www.cdc.gov/flu/hcp/antivirals/summary-clinicians.html) (2026) | CDC | 2 | AI saw it only in search results |
| [Intestinal Parasites: refugee health domestic guidance](https://www.cdc.gov/immigrant-refugee-health/hcp/domestic-guidance/intestinal-parasites.html) (2025) | CDC | 2 | AI saw it only in search results |
| [NTCA Guidelines for Respiratory Isolation and Restrictions to Reduce Transmission of Pulmonary Tuberculosis in Community Settings](https://doi.org/10.1093/cid/ciae199) (2024) | NTCA | 2 | AI saw it only in search results |
| [Nocardia infections in solid organ transplantation: Guidelines from the Infectious Diseases Community of Practice of the American Society of Transplantation](https://doi.org/10.1111/ctr.13509) (2019) | AST | 2 | AI read the summary |
| [Table 2. Recommended Dosage and Duration of Influenza Antiviral Medications for Treatment or Chemoprophylaxis](https://www.cdc.gov/flu/pdf/professionals/antivirals/Antiviral-Medications-Table2.pdf) | CDC | 2 | AI saw it only in search results |
| [The Surgical Infection Society Guidelines on the Management of Intra-Abdominal Infection: 2024 Update](https://doi.org/10.1089/sur.2024.137) (2024) | Surgical Infection Society | 2 | AI read the summary |
| [Treatment of Invasive Pulmonary Aspergillosis and Preventive and Empirical Therapy for Invasive Candidiasis in Adult Pulmonary and Critical Care Patients: An Official American Thoracic Society Clinical Practice Guideline](https://doi.org/10.1164/rccm.202410-2045st) (2025) | ATS | 2 | AI read the summary |
| [Treatment of Severe Malaria](https://www.cdc.gov/malaria/hcp/clinical-guidance/treatment-of-severe-malaria-1.html) (2026) | CDC | 2 | AI saw it only in search results |
| [Treatment of Uncomplicated Malaria](https://www.cdc.gov/malaria/hcp/clinical-guidance/treatment-of-uncomplicated-malaria.html) (2026) | CDC | 2 | AI saw it only in search results |
| [Update on Cardiovascular Implantable Electronic Device Infections and Their Prevention, Diagnosis, and Management: A Scientific Statement From the American Heart Association: Endorsed by the International Society for Cardiovascular Infectious Diseases](https://doi.org/10.1161/cir.0000000000001187) (2024) | AHA | 2 | AI read the summary |
| [Update to the Guidelines for the Prevention and Treatment of Opportunistic Infections in Adults and Adolescents With HIV](https://www.hiv.gov/blog/update-to-the-guidelines-for-the-prevention-and-treatment-of-opportunistic-infections-in-adults-and-adolescents-with-hiv-071625) (2025) | HHS | 2 | AI saw it only in search results |
| [What's New in the Guidelines (adult and adolescent opportunistic infections, May 27, 2026)](https://clinicalinfo.hiv.gov/en/guidelines/hiv-clinical-guidelines-adult-and-adolescent-opportunistic-infections/whats-new) (2026) | HHS | 2 | AI read the summary |
| [2024 Clinical Practice Guideline Update by the Infectious Diseases Society of America on Complicated Intra-abdominal Infections: Diagnostic Imaging of Suspected Acute Intra-abdominal Abscess in Adults, Children, and Pregnant People](https://doi.org/10.1093/cid/ciae351) (2024) | IDSA | 1 | AI read the summary |
| [2024 Clinical Practice Guideline Update by the Infectious Diseases Society of America on Complicated Intra-abdominal Infections: Utility of Intra-abdominal Fluid Cultures in Adults, Children, and Pregnant People](https://doi.org/10.1093/cid/ciae353) (2024) | IDSA | 1 | AI read the summary |
| [2025 Clinical Practice Guideline Update by the Infectious Diseases Society of America on the Treatment and Management of COVID-19: Baricitinib vs. Tocilizumab](https://doi.org/10.1093/cid/ciaf681) (2026) | IDSA | 1 | AI read the summary |
| [A Clinical Decision Tree to Predict Whether a Bacteremic Patient Is Infected With an Extended-Spectrum Beta-Lactamase-Producing Organism](https://pubmed.ncbi.nlm.nih.gov/27358356/) (2016) | Clinical Infectious Diseases authors (Johns Hopkins cohort) | 1 | AI read the summary |
| [A Diagnostic Stewardship Intervention To Improve Blood Culture Use among Adult Nonneutropenic Inpatients: the DISTRIBUTE Study](https://doi.org/10.1128/JCM.01053-20) (2020) | DISTRIBUTE study | 1 | AI read the summary |
| [AGA Clinical Practice Guideline on the Prevention and Treatment of Hepatitis B Virus Reactivation in At-Risk Individuals](https://doi.org/10.1053/j.gastro.2024.11.008) (2025) | AGA | 1 | AI read the summary |
| [AST guideline on post-transplant lymphoproliferative disorders and Epstein-Barr virus (full title not shown in the search extract)](https://typeset.io/journals/clinical-transplantation-3k9686au/2019) (2019) | AST | 1 | AI saw it only in search results |
| [Adjunctive Dexamethasone for Tuberculous Meningitis in HIV-Positive Adults](https://doi.org/10.1056/nejmoa2216218) (2023) | NEJM trial (ACT HIV) | 1 | AI read the summary |
| [Autoimmune encephalitis: proposed best practice recommendations for diagnosis and acute management](https://doi.org/10.1136/jnnp-2020-325300) (2021) | Autoimmune Encephalitis Alliance Clinicians Network | 1 | AI opened the full text |
| [Benzylpenicillin versus flucloxacillin or cloxacillin for the treatment of penicillin-susceptible Staphylococcus aureus bacteraemia (SNAP): an international, multicentre, open-label, non-inferiority randomised controlled trial](https://doi.org/10.1016/s0140-6736%2826%2900761-0) (2026) | SNAP trial | 1 | AI read the summary |
| [CDC Clinical Guidelines on the Use of Doxycycline Postexposure Prophylaxis for Bacterial Sexually Transmitted Infection Prevention, United States, 2024](https://doi.org/10.15585/mmwr.rr7302a1) (2024) | CDC | 1 | AI opened the full text |
| [CDC Yellow Book: Malaria](https://www.cdc.gov/yellow-book/hcp/travel-associated-infections-diseases/malaria.html) (2026) | CDC | 1 | AI saw it only in search results |
| [CSF Testing for Neuroinvasive West Nile Virus and Measures to Improve Guideline Adherence](https://doi.org/10.1212/cpj.0000000000200634) (2026) | Boston cohort | 1 | AI read the summary |
| [Candida infections in solid organ transplantation: Guidelines from the American Society of Transplantation Infectious Diseases Community of Practice](https://doi.org/10.1111/ctr.13623) (2019) | AST | 1 | AI read the summary |
| [Characteristics, management, and outcomes of patients with infectious encephalitis requiring intensive care: A prospective multicentre observational study](https://doi.org/10.1016/j.jcrc.2023.154300) (2023) | ENCEIF cohort (France) | 1 | AI read the summary |
| [Clinical Care of Chagas Disease](https://www.cdc.gov/chagas/hcp/clinical-care/index.html) (2026) | CDC | 1 | AI saw it only in search results |
| [Clinical Care of Dengue](https://www.cdc.gov/dengue/hcp/clinical-care/index.html) (2026) | CDC | 1 | AI saw it only in search results |
| [Clinical Practice Guidelines by Infectious Diseases Society of America: 2025 Guideline on Management and Treatment of Complicated Urinary Tract Infections-Selection of Antibiotic Therapy for Complicated Urinary Tract Infections](https://doi.org/10.1093/cid/ciaf460) (2026) | IDSA | 1 | AI read the summary |
| [Clinical Practice Guidelines by Infectious Diseases Society of America: 2025 Guidelines on Management and Treatment of Complicated Urinary Tract Infections - Timing of Intravenous to Oral Antibiotics Transition for Complicated Urinary Tract Infections](https://doi.org/10.1093/cid/ciaf461) (2026) | IDSA | 1 | AI read the summary |
| [Clinical Recommendation for the Use of Injectable Lenacapavir as HIV Preexposure Prophylaxis - United States, 2025](https://doi.org/10.15585/mmwr.mm7435a1) (2025) | CDC | 1 | AI opened the full text |
| [Comparing different methods for analysing hierarchical composite endpoints: two illustrative case studies with post hoc analyses of the BALANCE (Bacteraemia Antibiotic Length Actually Needed for Clinical Effectiveness) and CAMERA2 (Combination Antibiotics for methicillin-resistant Staphylococcus aureus) randomized clinical trials](https://doi.org/10.1016/j.cmi.2025.11.027) (2026) | BALANCE and CAMERA2 reanalysis | 1 | AI read the summary |
| [Considerations for the Use of Phage Therapy in Clinical Practice](https://doi.org/10.1128/AAC.02071-21) (2022) | Antibacterial Resistance Leadership Group | 1 | AI read the summary |
| [DEN230036 Sepsis ImmunoScore](https://www.accessdata.fda.gov/cdrh_docs/pdf23/DEN230036.pdf) (2024) | FDA | 1 | AI saw it only in search results |
| [Dalbavancin for Treatment of Staphylococcus aureus Bacteremia: The DOTS Randomized Clinical Trial](https://doi.org/10.1001/jama.2025.12543) (2025) | DOTS trial | 1 | AI read the summary |
| [Dear Colleague letter: new gonorrhea treatment options, April 13, 2026](https://www.nyc.gov/assets/doh/downloads/pdf/std/new-gonorrhea-treatment-options.pdf) (2026) | New York City Health Department | 1 | AI saw it only in search results |
| [Diagnosis and Management of Tickborne Rickettsial Diseases: Rocky Mountain Spotted Fever and Other Spotted Fever Group Rickettsioses, Ehrlichioses, and Anaplasmosis - United States](https://doi.org/10.15585/mmwr.rr6502a1) (2016) | CDC | 1 | AI read the summary |
| [Diagnosis and Treatment of Leishmaniasis: Clinical Practice Guidelines by the Infectious Diseases Society of America (IDSA) and the American Society of Tropical Medicine and Hygiene (ASTMH)](https://doi.org/10.1093/cid/ciw670) (2016) | IDSA/ASTMH | 1 | AI read the summary |
| [Diagnosis and Treatment of Neurocysticercosis: 2017 Clinical Practice Guidelines by the Infectious Diseases Society of America (IDSA) and the American Society of Tropical Medicine and Hygiene (ASTMH)](https://doi.org/10.1093/cid/cix1084) (2018) | IDSA/ASTMH | 1 | AI saw it only in search results |
| [Diagnosis and management of Q fever--United States, 2013: recommendations from CDC and the Q Fever Working Group](https://pubmed.ncbi.nlm.nih.gov/23535757/) (2013) | CDC | 1 | AI read the summary |
| [Does This Patient Need Blood Cultures? A Scoping Review of Indications for Blood Cultures in Adult Nonneutropenic Inpatients](https://doi.org/10.1093/cid/ciaa039) (2020) | Scoping review (Clin Infect Dis) | 1 | AI read the summary |
| [Effectiveness and safety of cefazolin vs antistaphylococcal penicillins for methicillin-susceptible Staphylococcus aureus bacteremia: a multicenter real-world evaluation using the international TriNetX database](https://doi.org/10.1128/aac.01765-25) (2026) | TriNetX cohort | 1 | AI read the summary |
| [Emerging fungal infections in solid organ transplant recipients: Guidelines of the American Society of Transplantation Infectious Diseases Community of Practice](https://doi.org/10.1111/ctr.13525) (2019) | AST | 1 | AI read the summary |
| [Endemic fungal infections in solid organ transplant recipients-Guidelines from the American Society of Transplantation Infectious Diseases Community of Practice](https://doi.org/10.1111/ctr.13553) (2019) | AST | 1 | AI read the summary |
| [Evidentiary Standards for Newly Approved Antibiotics for Uncomplicated Urinary Tract Infections](https://www.mdpi.com/2079-6382/15/3/238) (2026) | Antibiotics (journal) | 1 | AI saw it only in search results |
| [Evolution from acute Q fever to endocarditis is associated with underlying valvulopathy and age and can be prevented by prolonged antibiotic treatment](https://doi.org/10.1093/cid/cit419) (2013) | French Q fever reference center cohort | 1 | AI read the summary |
| [Executive Summary: State-of-the-Art Review: Evaluation and Management of Pelvic Osteomyelitis in Stage IV Pressure Injuries: A Multidisciplinary Collaborative Approach](https://doi.org/10.1093/cid/ciae397) (2024) | Clinical Infectious Diseases authors | 1 | AI read the summary |
| [FDA Approves Two Oral Therapies to Treat Gonorrhea](https://www.fda.gov/news-events/press-announcements/fda-approves-two-oral-therapies-treat-gonorrhea) (2025) | FDA | 1 | AI saw it only in search results |
| [FDA Drug Safety Communication: Serious CNS reactions possible when linezolid (Zyvox) is given to patients taking certain psychiatric medications](https://www.fda.gov/Drugs/DrugSafety/ucm265305.htm) (2011) | FDA | 1 | AI saw it only in search results |
| [Follow-up blood cultures in Gram-negative bloodstream infections: predictors of collection and association with mortality-a two-centre cohort study](https://doi.org/10.1007/s15010-026-02953-1) (2026) | Cohort study | 1 | AI read the summary |
| [Gepotidacin (Blujepa) for the Treatment of Uncomplicated UTIs in Female Patients](https://www.aafp.org/afp/2026/1100/steps-gepotidacin-uncomplicated-utis-female-patients) (2026) | American Family Physician | 1 | AI saw it only in search results |
| [Guidance for Using Tafenoquine for Prevention and Antirelapse Therapy for Malaria - United States, 2019](https://doi.org/10.15585/mmwr.mm6846a4) (2019) | CDC | 1 | AI opened the full text |
| [Guidelines for the Prevention, Diagnosis, and Management of Urinary Tract Infections in Pediatrics and Adults: A WikiGuidelines Group Consensus Statement](https://doi.org/10.1001/jamanetworkopen.2024.44495) (2024) | WikiGuidelines | 1 | AI read the summary |
| [Guidelines on the Use of Therapeutic Apheresis in Clinical Practice-Evidence-Based Approach From the Writing Committee of the American Society for Apheresis: The Tenth Special Issue](https://doi.org/10.1002/jca.70141) (2026) | ASFA | 1 | AI read the summary |
| [Highly Pathogenic Avian Influenza A(H5N1) Virus: Interim Recommendations for Prevention, Monitoring, and Public Health Investigations](https://www.cdc.gov/bird-flu/prevention/hpai-interim-recommendations.html) | CDC | 1 | AI saw it only in search results |
| [Infectious Diseases Society of America (IDSA) Position Statement: Why IDSA Did Not Endorse the Community-Acquired Pneumonia Guidelines 2025 Update](https://doi.org/10.1093/cid/ciaf625) (2026) | IDSA | 1 | AI read the summary |
| [Interim Guidance for a Public Health Response to Contain Novel or Targeted Multidrug-resistant Organisms (MDROs)](https://www.cdc.gov/hai/containment/guidelines.html) (2022) | CDC | 1 | AI saw it only in search results |
| [Management of Infective Endocarditis in People Who Inject Drugs: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/cir.0000000000001090) (2022) | AHA | 1 | AI read the summary |
| [Management of infections due to nontuberculous mycobacteria in solid organ transplant recipients-Guidelines from the American Society of Transplantation Infectious Diseases Community of Practice](https://doi.org/10.1111/ctr.13588) (2019) | AST | 1 | AI read the summary |
| [Mixed methods evaluation of handshake antimicrobial stewardship on adult inpatient medicine floors](https://doi.org/10.1017/ash.2023.465) (2023) | Single-center study (stewardship rounds) | 1 | AI read the summary |
| [Official American Thoracic Society/Infectious Diseases Society of America/Centers for Disease Control and Prevention Clinical Practice Guidelines: Diagnosis of Tuberculosis in Adults and Children](https://doi.org/10.1093/cid/ciw694) (2017) | ATS/IDSA/CDC | 1 | AI read the summary |
| [Oral Stepdown Therapy for Gram-Negative Bloodstream Infections: A Systematic Review and Meta-Analysis](https://doi.org/10.1111/eci.70244) (2026) | Systematic review | 1 | AI read the summary |
| [Practice bulletin no. 151: Cytomegalovirus, parvovirus B19, varicella zoster, and toxoplasmosis in pregnancy](https://doi.org/10.1097/01.aog.0000466430.19823.53) (2015) | ACOG | 1 | AI saw it only in search results |
| [Prediction model for 30-day hospital readmissions among patients discharged receiving outpatient parenteral antibiotic therapy](https://doi.org/10.1093/cid/cit920) (2014) | Single-center cohort (Clin Infect Dis) | 1 | AI read the summary |
| [Prednisone for the Prevention of Paradoxical Tuberculosis-Associated IRIS](https://doi.org/10.1056/NEJMoa1800762) (2018) | PredART trial (NEJM) | 1 | AI read the summary |
| [Recommendations for Screening and Diagnosis of Chagas Disease in the United States](https://doi.org/10.1093/infdis/jiab513) (2022) | US Chagas working group | 1 | AI opened the full text |
| [Risk factors for carbapenem-resistant Klebsiella pneumoniae bloodstream infection among rectal carriers: a prospective observational multicentre study](https://doi.org/10.1111/1469-0691.12747) (2014) | Italian multicenter cohort | 1 | AI read the summary |
| [Society of Critical Care Medicine and the Infectious Diseases Society of America Guidelines for Evaluating New Fever in Adult Patients in the ICU](https://doi.org/10.1097/ccm.0000000000006022) (2023) | SCCM/IDSA | 1 | AI opened the full text |
| [Successful Use of Telemedicine Infectious Diseases Consultation With an Antimicrobial Stewardship-Led Staphylococcus aureus Bacteremia Care Bundle](https://doi.org/10.1093/ofid/ofab229) (2021) | Atrium Health cohort | 1 | AI read the summary |
| [The 2023 International Society for Heart and Lung Transplantation Guidelines for Mechanical Circulatory Support: A 10- Year Update](https://doi.org/10.1016/j.healun.2022.12.004) (2023) | ISHLT | 1 | AI saw it only in search results |
| [The Fourth International Consensus Guidelines on the Management of Cytomegalovirus in Solid Organ Transplantation](https://doi.org/10.1097/tp.0000000000005374) (2025) | Transplantation Society consensus group | 1 | AI saw it only in search results |
| [The Impact of MOUD Initiation in Patients With Injection Drug Use-Associated Infective Endocarditis](https://doi.org/10.1093/ofid/ofag288) (2026) | Cohort study | 1 | AI read the summary |
| [The impact of follow-up blood cultures on mortality and management in patients with gram-negative bloodstream infections: a validation cohort study](https://doi.org/10.1186/s12879-026-13579-x) (2026) | Cohort study | 1 | AI read the summary |
| [Therapeutic Monitoring of Vancomycin for Serious Methicillin-resistant Staphylococcus aureus Infections: A Revised Consensus Guideline and Review by the American Society of Health-system Pharmacists, the Infectious Diseases Society of America, the Pediatric Infectious Diseases Society, and the Society of Infectious Diseases Pharmacists](https://doi.org/10.1093/cid/ciaa303) (2020) | ASHP/IDSA/PIDS/SIDP | 1 | AI read the summary |
| [Treatment of Antimicrobial Resistant Gram-Negative Infections](https://www.guidelinecentral.com/insights/aug-2026-idsa-treatmentofamrgramnegativeinfections-guideline-video/) (2026) | IDSA | 1 | AI saw it only in search results |
| [Update to the Guidelines for the Use of Antiretroviral Agents in Pediatric HIV Infection](https://www.hiv.gov/blog/update-to-the-guidelines-for-the-use-of-antiretroviral-agents-in-pediatric-hiv-infection-062926) (2026) | HHS | 1 | AI saw it only in search results |
| [Updated recommendations for use of VariZIG--United States, 2013](https://pubmed.ncbi.nlm.nih.gov/23863705/) (2013) | CDC | 1 | AI read the summary |
| [Updates on management of pretransplant and peritransplant infections: Guidance from the American Society of Transplantation Infectious Diseases Community of Practice](https://doi.org/10.1016/j.ajt.2026.10.019) (2027) | AST | 1 | AI read the summary |
| [Utility of a risk assessment model in predicting 30 day unplanned hospital readmission in adult patients receiving outpatient parenteral antimicrobial therapy](https://doi.org/10.1093/jacamr/dlad019) (2023) | Duke cohort (JAC Antimicrob Resist) | 1 | AI read the summary |
| [Vaccination and safe living strategies for solid organ transplant candidates and recipients: Guidelines from the American Society of Transplantation Infectious Diseases Community of Practice](https://doi.org/10.1016/j.ajt.2026.07.033) (2027) | AST | 1 | AI read the summary |
| [(Antimicrobial therapy of periprosthetic joint infection : Summary of AE guidelines (2026))](https://doi.org/10.1007/s00132-026-04851-8) (2026) | German Society for Arthroplasty | 1 | AI read the summary |

</details>

## Shared with other specialties

These decisions come up here too. Each is kept once, on the page of the specialty that usually makes it.

- Give an oral penicillin challenge without skin testing first? ([Allergy and immunology](allergy-and-immunology.md))
- Refer for early valve surgery during antibiotic treatment of endocarditis? ([Cardiology](cardiology.md))
- Remove the whole device system when a patient with a pacemaker has a bloodstream infection? ([Cardiology](cardiology.md))
- Stop or keep anticoagulation when endocarditis causes a stroke in a mechanical valve patient? ([Cardiology](cardiology.md))
- Do a lumbar puncture in a well-looking infant aged 22 to 60 days with fever? ([Emergency medicine](emergency-medicine.md))
- Start rabies prevention now or wait for animal observation or testing? ([Emergency medicine](emergency-medicine.md))
- Give antiviral prophylaxis before immune-suppressing drugs in current or past hepatitis B? ([Gastroenterology and liver](gastroenterology-and-liver.md))
- Start antiviral treatment or monitor in chronic hepatitis B? ([Gastroenterology and liver](gastroenterology-and-liver.md))
- Start simplified hepatitis C treatment now, or refer to a specialist? ([Gastroenterology and liver](gastroenterology-and-liver.md))
- Explore in the operating room now or image first when necrotizing infection is suspected? ([General surgery and trauma](general-surgery-and-trauma.md))
- Change the vancomycin dose after the first levels? ([Medication safety and care transitions](medication-safety-and-care-transitions.md))
- Accept a kidney from a donor with hepatitis C virus for a recipient without it? ([Nephrology](nephrology.md))
- Add antibiotics into the ventricle when a drain or shunt infection is not clearing? ([Neurosurgery and spine](neurosurgery-and-spine.md))
- Do a cesarean for genital herpes near birth? ([Obstetrics and gynecology](obstetrics-and-gynecology.md))
- Plan cesarean and intravenous zidovudine for birth when the mother has HIV? ([Obstetrics and gynecology](obstetrics-and-gynecology.md))
- Can this patient with low neutrophils and fever go home on oral antibiotics? ([Oncology](oncology.md))
- Is belly pain with low neutrophils bowel wall inflammation, and does it need a surgeon? ([Oncology](oncology.md))
- Keep or remove the metal when a fracture is infected before it has healed? ([Orthopedics and sports medicine](orthopedics-and-sports-medicine.md))
- Give a full penicillin course, one injection or follow-up only to a baby exposed to syphilis? ([Pediatrics and newborn care](pediatrics-and-newborn-care.md))
- Which preventive HIV medicines for a newborn whose mother has HIV? ([Pediatrics and newborn care](pediatrics-and-newborn-care.md))
- Change the catheter before taking urine from a catheter user at home with a new fever? ([Primary care and prevention](primary-care-and-prevention.md))
- Treat bacteria in the urine of a patient without urinary symptoms? ([Primary care and prevention](primary-care-and-prevention.md))
- Withhold a live vaccine because of immune suppression or pregnancy? ([Primary care and prevention](primary-care-and-prevention.md))
- Delay rituximab so vaccines can be given first? ([Rheumatology](rheumatology.md))
