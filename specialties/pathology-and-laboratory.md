# Pathology and laboratory

[← Radiology](radiology.md) · [All specialties](../README.md#explore-the-37-specialties) · [Genetics and rare disease →](genetics-and-rare-disease.md)

[Who is working on this: hospitals, code and data](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/landscape/specialties/pathology-and-laboratory.md)

**70 decisions across 35 clinical problems.** Open a problem to see its decisions, in order of care.

🟦 AI acts, clinician audits: 1 · 🟡 AI suggests, clinician confirms: 38 · 🔺 Clinician decides: 31

> Drafted and checked by AI agents. No clinician has reviewed this page. Don't use it for patient care.

<details>
<summary><b>Ambiguous pigmented skin lesion</b> (1)</summary>

**🟡 Sign out this ambiguous mole-like lesion, or add gene tests or expert review first?**

- *When:* Diagnose
- *Options:* sign out with a clear action / expert dermatopathologist / chromosome or gene test / complete excision and re-examine
- *It depends on:* age, body site, mitoses in the dermis, depth, stain pattern, whole lesion sampled
- *AI today:* Early research
- *Guidance to check:* American Society of Dermatopathology: ancillary testing appropriate use; AAD: melanoma
- <sub>`pathol-001`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Amyloid detection and typing</b> (1)</summary>

**🟡 Send amyloid tissue for mass spectrometry, or accept stain-based typing?**

- *When:* Choose tests
- *Options:* mass spectrometry / antibody stains only / biopsy another site / treat typing as settled by heart scan
- *It depends on:* organ involved, blood light chains, abnormal blood protein, bone scan result, tissue amount, transthyretin gene result
- *AI today:* Early research
- *Guidance to check:* ACC: cardiac amyloidosis; Local policy
- <sub>`pathol-002`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Autopsy</b> (1)</summary>

**🔺 Report this hospital death to the medical examiner before any autopsy or release of the body?**

- *When:* Triage
- *Options:* report to medical examiner / hospital autopsy with family consent / release without autopsy
- *It depends on:* cause and manner of death, injury or fall, recent procedure, drug involvement, death in custody, local law
- *AI today:* Human judgment
- *Guidance to check:* National Association of Medical Examiners: forensic autopsy standards; Local policy
- <sub>`pathol-003`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Blood donor safety</b> (3)</summary>

**🟡 Cover this donation's malaria risk by a donor gene test or by pathogen reduction?**

- *When:* Prevent and screen
- *Options:* donor gene test on the donation / pathogen reduction of platelets or plasma / quarantine until a test result is back
- *It depends on:* blood component, device's labeled organisms, licensed donor test in use, donor malaria history or travel, shelf life, rare blood type
- *AI today:* Early research
- *Guidance to check:* FDA: transfusion-transmitted malaria
- <sub>`pathol-004`, reviewed by an AI specialist</sub>

**🟡 Let a donor deferred for a reactive hepatitis B test give blood again?**

- *When:* Prevent and screen
- *Options:* keep deferred / retest on a follow-up sample for re-entry / reinstate after vaccine-related surface antigen result
- *It depends on:* which tests were reactive, hepatitis B DNA result, repeat core antibody result, recent hepatitis B vaccination, time since deferral, surface antigen still tested or dropped
- *AI today:* Early research
- *Guidance to check:* FDA: transfusion-transmitted hepatitis B
- <sub>`pathol-057`, draft</sub>

**🟡 Trace past recipients when a repeat donor newly tests positive for an infection?**

- *When:* Hand over and follow up
- *Options:* quarantine units and notify recipients' doctors / wait for confirmatory test with units quarantined / quarantine only
- *It depends on:* which infection, confirmatory result, last negative donation, components made, recipients alive, treatment available
- *AI today:* Human judgment
- *Guidance to check:* FDA: blood donor lookback; AABB: standards for blood banks
- <sub>`pathol-005`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Blood smear review</b> (2)</summary>

**🟡 Do the pre-sorted white cells on this smear need reclassifying before the differential is reported?**

- *When:* Diagnose
- *Options:* accept and report / reclassify cells and report / send to pathologist the same day
- *It depends on:* cell images, analyzer flags, white cell count, immature cells, prior differential, known blood disease
- *AI today:* Authorized product, such as CellaVision DC-1
- *Guidance to check:* CLSI: white cell differential count
- <sub>`pathol-006`, reviewed by an AI specialist</sub>

**🔺 Is this very low platelet count real, or caused by clumping in the tube?**

- *When:* Diagnose
- *Options:* report with smear comment / recollect in citrate tube / phone as a true critical value
- *It depends on:* clumps on smear, prior counts, bleeding, anticoagulant in tube, analyzer flag, platelet size
- *AI today:* Early research
- *Guidance to check:* CAP: critical results; CLSI: platelet counting
- <sub>`pathol-007`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Brain tumor biopsy</b> (1)</summary>

**🟡 Wait for gene results before issuing a final grade for a diffuse brain tumor?**

- *When:* Judge risk and stage
- *Options:* preliminary report now and final later / hold report until gene results / urgent targeted gene test
- *It depends on:* age, tumor location, IDH stain, dead tissue or vessel growth, tissue left, treatment start date
- *AI today:* Early research
- *Guidance to check:* CAP: molecular testing in diffuse gliomas; NCCN: central nervous system cancers
- <sub>`pathol-008`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Breast biopsy and biomarkers</b> (2)</summary>

**🟡 Is this faint HER2 staining truly zero, or enough to open a HER2-targeted drug?**

- *When:* Diagnose
- *Options:* report as zero / report faint staining with a comment / second reader / repeat on another specimen
- *It depends on:* percent of cells stained, membrane pattern, control slides, specimen age and fixation time, metastatic or early disease, prior HER2 results
- *AI today:* Validated tools
- *Guidance to check:* ASCO/CAP: HER2 testing in breast cancer; FDA: trastuzumab deruxtecan label
- <sub>`pathol-009`, reviewed by an AI specialist</sub>

**🟡 Report this borderline duct lesion on needle biopsy as atypia, or as in-situ cancer?**

- *When:* Diagnose
- *Options:* report atypia and advise surgical opinion / report in-situ cancer and refer / second breast pathologist first
- *It depends on:* lesion size, nuclear grade, number of ducts, dead cells, imaging extent, second pathologist's view
- *AI today:* Early research
- *Guidance to check:* CAP: breast cancer protocols; American Society of Breast Surgeons: high-risk breast lesions
- <sub>`pathol-010`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Cancer of unknown primary</b> (2)</summary>

**🟡 Which stains come first on a metastasis with no known primary and little tissue?**

- *When:* Choose tests
- *Options:* short panel by cell type / broad panel in one round / gene panel for drug targets before more stains
- *It depends on:* cell type on routine stain, biopsy site, sex and age, imaging findings, blood tumor markers, tissue left
- *AI today:* Early research
- *Guidance to check:* NCCN: occult primary
- <sub>`pathol-058`, draft</sub>

**🟡 Stop the stain workup and sign out as unknown primary, saving tissue for gene testing?**

- *When:* Diagnose
- *Options:* sign out and send gene panel / one more targeted stain round / tissue-of-origin gene test / ask for another biopsy
- *It depends on:* stains already done, tissue left, treatable primaries not yet excluded, imaging findings, fitness for treatment, oncologist's question
- *AI today:* Early research
- *Guidance to check:* NCCN: occult primary
- <sub>`pathol-059`, draft</sub>

</details>

<details>
<summary><b>Cervical cytology and HPV</b> (2)</summary>

**🟡 Which follow-up test should a positive HPV screen trigger?**

- *When:* Choose tests
- *Options:* cytology on the same sample / dual stain / recall for a clinician-collected sample / straight to colposcopy
- *It depends on:* HPV type, self-collected or clinician-collected sample, prior screening results, age, pregnancy, immune suppression
- *AI today:* Validated tools
- *Guidance to check:* ASCCP: cervical cancer screening and management; American Cancer Society: cervical cancer screening
- <sub>`pathol-011`, reviewed by an AI specialist</sub>

**🟡 Does this Pap slide hold abnormal cells that need a pathologist's review?**

- *When:* Diagnose
- *Options:* report negative / send to pathologist / examine the glass slide / report unsatisfactory and repeat
- *It depends on:* flagged cell images, HPV result, age, prior abnormal results, cell count and blood, pregnancy
- *AI today:* Authorized product, such as Genius Digital Diagnostics System with Genius Cervical AI
- *Guidance to check:* ASCCP: cervical cancer screening and management; CMS: CLIA cytology requirements
- *Also faced in:* [Obstetrics and gynecology](obstetrics-and-gynecology.md)
- <sub>`pathol-012`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Coagulation testing</b> (4)</summary>

**🟡 Test for lupus anticoagulant now, or wait until the blood thinner is stopped?**

- *When:* Choose tests
- *Options:* wait until off treatment / test now after drug removal step / antibody blood tests only for now
- *It depends on:* which blood thinner, last dose, days since clot, pregnancy losses, C-reactive protein, safety of a pause
- *AI today:* Early research
- *Guidance to check:* CLSI: lupus anticoagulant testing
- <sub>`pathol-013`, reviewed by an AI specialist</sub>

**🟡 Run a mixing study or go straight to factor levels for an unexplained long clotting time?**

- *When:* Choose tests
- *Options:* mixing study first / factor levels plus inhibitor test now / lupus anticoagulant tests / repeat on a new sample
- *It depends on:* which clotting time is long, bleeding now, blood thinner use, liver disease, personal or family bleeding history, surgery planned
- *AI today:* Early research
- *Guidance to check:* CLSI: clotting time testing; Local policy
- <sub>`pathol-060`, draft</sub>

**🟡 Send the antibody test for heparin-induced low platelets, or is the clinical score low enough to skip?**

- *When:* Choose tests
- *Options:* no test when score is low / immunoassay now / immunoassay plus functional test
- *It depends on:* percent fall in platelets, days since heparin started, new clot, other causes of low platelets, recent heart surgery, immunoassay strength
- *AI today:* Validated tools
- *Guidance to check:* ASH: heparin-induced thrombocytopenia
- <sub>`pathol-061`, draft</sub>

**🔺 Is this prolonged clotting time real, or heparin from the line or an underfilled tube?**

- *When:* Diagnose
- *Options:* recollect by clean vein draw / neutralize heparin and rerun / report and phone as real
- *It depends on:* heparin flush or infusion, draw site, tube fill and hematocrit, prior clotting times, bleeding, heparin activity level
- *AI today:* Early research
- *Guidance to check:* CLSI: coagulation specimen collection and handling; Local policy
- <sub>`pathol-062`, draft</sub>

</details>

<details>
<summary><b>Colon and gullet biopsies</b> (2)</summary>

**🟡 After mismatch repair protein loss, test the tumor for gene silencing or refer for inherited testing?**

- *When:* Choose tests
- *Options:* BRAF or methylation test / refer for inherited testing now / repeat the stain / paired tumor and blood testing
- *It depends on:* which proteins are lost, tumor site, age, family history, BRAF result, MLH1 methylation
- *AI today:* Early research
- *Guidance to check:* CAP: mismatch repair and microsatellite instability testing; NCCN: genetic risk in colorectal cancer
- <sub>`pathol-014`, reviewed by an AI specialist</sub>

**🟡 Get a second pathologist's opinion before reporting dysplasia in Barrett's esophagus?**

- *When:* Diagnose
- *Options:* report now / p53 stain / expert gastrointestinal pathologist first / repeat biopsy after acid control
- *It depends on:* grade suspected, active inflammation, surface involvement, visible lesion, p53 stain, planned ablation
- *AI today:* Early research
- *Guidance to check:* ACG: Barrett's esophagus; AGA: Barrett's esophagus
- <sub>`pathol-015`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Compatibility testing</b> (5)</summary>

**🟡 Remove test interference, or match by extended typing, for a patient on a CD38 antibody drug?**

- *When:* Choose tests
- *Options:* treat test cells to remove interference / use extended blood group typing / issue emergency units with director approval
- *It depends on:* drug and last dose, tests done before the drug, blood group genotype, recent transfusion, urgency, hemoglobin
- *AI today:* Early research
- *Guidance to check:* AABB: anti-CD38 interference in compatibility testing
- <sub>`pathol-016`, reviewed by an AI specialist</sub>

**🔺 Delay surgery when a new antibody is found and matched blood is not ready?**

- *When:* Choose treatment
- *Options:* delay until matched units arrive / proceed with matched units en route / proceed with cell salvage and medical director release
- *It depends on:* surgery urgency, expected blood loss, antibody identity, chance of matching donors, hemoglobin, cell salvage option
- *AI today:* Early research
- *Guidance to check:* AABB: standards for blood banks
- <sub>`pathol-017`, reviewed by an AI specialist</sub>

**🔺 Release uncrossmatched red cells now, or wait for crossmatched blood?**

- *When:* Dose and deliver
- *Options:* uncrossmatched group O / uncrossmatched group-specific / wait for crossmatched
- *It depends on:* blood pressure and bleeding rate, blood group on file, prior antibodies, sex and age, time to crossmatch, group O stock
- *AI today:* Early research
- *Guidance to check:* AABB: standards for blood banks; ACS: massive transfusion in trauma
- <sub>`pathol-018`, reviewed by an AI specialist</sub>

**🔺 Give Rh-positive red cells to a bleeding Rh-negative girl or woman who could become pregnant?**

- *When:* Dose and deliver
- *Options:* Rh-negative red cells / Rh-positive red cells / switch to Rh-positive after set number of units
- *It depends on:* age and pregnancy, prior anti-D, bleeding rate, Rh-negative stock, expected units, Rh immune globulin option
- *AI today:* Early research
- *Guidance to check:* AABB: group O Rh-negative red cell use; AABB: standards for blood banks
- <sub>`pathol-019`, reviewed by an AI specialist</sub>

**🔺 Release best-matched red cells for a patient with a warm autoantibody, or wait for the reference lab?**

- *When:* Dose and deliver
- *Options:* release type-matched units now with director approval / wait for reference lab workup / hold transfusion and recheck hemoglobin in hours
- *It depends on:* hemoglobin and symptoms, heart strain or confusion, recent transfusion or pregnancy, underlying antibodies excluded, red cell genotype, reference lab turnaround
- *AI today:* Early research
- *Guidance to check:* AABB: standards for blood banks; Local policy
- <sub>`pathol-020`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Crescents on kidney biopsy</b> (1)</summary>

**🔺 Phone crescents on a kidney biopsy tonight, before special stains are finished?**

- *When:* Diagnose
- *Options:* phone the kidney doctor now / rush immunofluorescence then phone / urgent anti-basement membrane test
- *It depends on:* percent of glomeruli with crescents, creatinine rise, dead tissue, antibody blood tests, lung bleeding, immunofluorescence pattern
- *AI today:* Early research
- *Guidance to check:* ACR (rheumatology): ANCA-associated vasculitis; ASFA: therapeutic apheresis
- <sub>`pathol-021`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Dangerous organisms in the lab</b> (2)</summary>

**🔺 Stop bench work and send this slow-growing culture to the public health lab?**

- *When:* Triage
- *Options:* stop and call the public health lab / move to safety cabinet and rule out / expert review of plates before any more handling
- *It depends on:* Gram stain, growth on each plate, travel or animal contact, failed machine identification, staff exposure, sample source
- *AI today:* Early research
- *Guidance to check:* CDC: Laboratory Response Network; ASM: sentinel laboratory guidelines
- <sub>`pathol-022`, reviewed by an AI specialist</sub>

**🔺 Repeat malaria testing after a first negative smear in a feverish traveler?**

- *When:* Choose tests
- *Options:* repeat smears within a day / rapid antigen test now / gene test / expert review of images tonight
- *It depends on:* travel area and dates, preventive drugs taken, platelet count, who read the smear, rapid test result, pregnancy or child
- *AI today:* Early research
- *Guidance to check:* CDC: malaria diagnosis; IDSA: microbiology laboratory use
- <sub>`pathol-023`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>False or misleading results</b> (4)</summary>

**🔺 Act on a high potassium from a hemolyzed sample, or recollect first?**

- *When:* Diagnose
- *Options:* phone result with warning and recollect / whole blood potassium now / treat while recollecting
- *It depends on:* hemolysis index, potassium level, ECG, kidney function, prior potassium, platelet or white cell count
- *AI today:* Early research
- *Guidance to check:* CLSI: hemolysis and other interference; Local policy
- <sub>`pathol-024`, reviewed by an AI specialist</sub>

**🔺 Is a raised troponin that does not fit the patient a false result?**

- *When:* Diagnose
- *Options:* treat as real and repeat / run on a different assay / test for interference
- *It depends on:* symptoms and ECG, change over hours, result on a second assay, kidney function, muscle disease, antibody interference history
- *AI today:* Early research
- *Guidance to check:* ACC: chest pain; Local policy
- <sub>`pathol-025`, reviewed by an AI specialist</sub>

**🟡 Cancel these blood results because intravenous fluid diluted the sample?**

- *When:* Diagnose
- *Options:* release results / hold and recollect from the other arm / release with a warning
- *It depends on:* sodium, chloride and glucose shift, calcium and protein fall, prior values, draw site, fluid running
- *AI today:* Validated tools
- *Guidance to check:* CLSI: blood collection; CLSI: delta checks
- <sub>`pathol-026`, reviewed by an AI specialist</sub>

**🔺 Trust a bedside glucose meter result in a patient in shock?**

- *When:* Diagnose
- *Options:* central lab or blood gas glucose / arterial sample on meter / treat low reading while confirming
- *It depends on:* blood pressure and vasopressors, hematocrit, high-dose vitamin C, swelling, insulin drip, sample site
- *AI today:* Early research
- *Guidance to check:* FDA: blood glucose meters in hospitals
- <sub>`pathol-027`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Frozen section</b> (3)</summary>

**🔺 Call cancer on frozen section when removing the organ depends on it, or defer to permanent sections?**

- *When:* Diagnose
- *Options:* report cancer now / ask for more tissue / defer to permanent sections / get a second pathologist now
- *It depends on:* confidence of diagnosis, freezing artifact, tissue amount, imaging and prior biopsy, harm of a second operation, second pathologist available
- *AI today:* Early research
- *Guidance to check:* CAP: cancer protocols; CAP: interpretive diagnostic error reduction
- <sub>`pathol-028`, reviewed by an AI specialist</sub>

**🔺 Are ganglion cells present at this level of an infant's bowel during Hirschsprung surgery?**

- *When:* Diagnose
- *Options:* report normal level / ask for a higher biopsy / defer and advise a stoma
- *It depends on:* biopsy level and depth, ganglion cells, nerve thickness, infant age, earlier rectal biopsy, full-circumference sample
- *AI today:* Early research
- *Guidance to check:* APSA: Hirschsprung disease
- <sub>`pathol-029`, reviewed by an AI specialist</sub>

**🔺 Report invasive mold on frozen section from the sinuses before culture confirms it?**

- *When:* Diagnose
- *Options:* phone the surgeon as invasive mold / ask for deeper tissue / add rapid fungal stain and molecular test
- *It depends on:* neutrophil count, diabetes or ketoacidosis, transplant, vessel invasion, hyphae width and branching, dead tissue
- *AI today:* Early research
- *Guidance to check:* IDSA: aspergillosis
- <sub>`pathol-030`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>HIV and syphilis serology</b> (3)</summary>

**🟡 Add an HIV RNA test to the screen for a person on long-acting injectable prevention drugs?**

- *When:* Choose tests
- *Options:* antigen and antibody screen alone / screen plus HIV RNA / repeat both in weeks
- *It depends on:* which prevention drug, last injection date, missed or late doses, symptoms of early infection, screen result, prior false-positive RNA
- *AI today:* Early research
- *Guidance to check:* CDC: HIV preexposure prophylaxis
- <sub>`pathol-063`, draft</sub>

**🟡 Is a reactive HIV screen with a negative antibody confirmation early infection or a false positive?**

- *When:* Diagnose
- *Options:* run HIV RNA on the same sample and phone / report as inconclusive and ask for a new sample / report as false positive after negative RNA
- *It depends on:* screen signal strength, recent exposure or symptoms, prevention drug use, pregnancy, HIV RNA result, prior HIV tests
- *AI today:* Early research
- *Guidance to check:* CDC: HIV laboratory testing; APHL: HIV diagnostic testing
- <sub>`pathol-064`, draft</sub>

**🟡 Is a reactive treponemal screen with a nonreactive cardiolipin test old, early or false syphilis?**

- *When:* Diagnose
- *Options:* second treponemal test by another method / report as past or early infection with advice / repeat tests in weeks
- *It depends on:* second treponemal test result, past syphilis treatment, recent exposure or sores, pregnancy, HIV status, screen signal strength
- *AI today:* Early research
- *Guidance to check:* CDC: syphilis laboratory testing
- <sub>`pathol-065`, draft</sub>

</details>

<details>
<summary><b>Leukemia and lymphoma workup</b> (1)</summary>

**🔺 Phone suspected promyelocytic leukemia tonight, before gene tests confirm it?**

- *When:* Triage
- *Options:* phone the treating doctor now / urgent flow and rapid gene test / hematopathologist review within the hour
- *It depends on:* abnormal promyelocytes on smear, fibrinogen, clotting times, platelet count, bleeding, flow result
- *AI today:* Early research
- *Guidance to check:* CAP: initial workup of acute leukemia; NCCN: acute myeloid leukemia
- <sub>`pathol-031`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Lung cancer biopsy</b> (1)</summary>

**🟡 Which tests get priority when a lung cancer biopsy has little tissue left?**

- *When:* Choose tests
- *Options:* minimal stains then full gene panel / PD-L1 stain first / blood gene test alongside tissue / repeat biopsy
- *It depends on:* tissue left, tumor cell percent, cell type on routine stain, cancer stage, smoking history, blood sample available
- *AI today:* Early research
- *Guidance to check:* CAP: small thoracic specimens for ancillary studies; CAP: PD-L1 testing in lung cancer
- <sub>`pathol-032`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Meningitis panel</b> (1)</summary>

**🔺 Is this positive spinal fluid gene panel false when the cell count is normal?**

- *When:* Diagnose
- *Options:* report and advise treating while confirming / confirm with a second test / repeat spinal tap
- *It depends on:* cell count with glucose and protein, organism detected including latent herpesvirus 6, Gram stain and culture, cryptococcal antigen, age or immune suppression, antibiotics before sampling
- *AI today:* Early research
- *Guidance to check:* IDSA/ASM: use of the microbiology laboratory; FDA: meningitis and encephalitis panel labeling
- <sub>`pathol-033`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Newborn metabolic emergency</b> (1)</summary>

**🔺 Call a family back tonight for a newborn screen suggesting a metabolic crisis risk?**

- *When:* Triage
- *Options:* emergency visit tonight / metabolic specialist call tonight to set visit time / urgent repeat sample with feeding advice
- *It depends on:* condition flagged, marker level, baby's age and feeding, birth weight, transfusion or tube feeding, family reachable
- *AI today:* Early research
- *Guidance to check:* ACMG: newborn screening action sheets
- <sub>`pathol-034`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>No villi in uterine tissue</b> (1)</summary>

**🔺 Phone possible ectopic pregnancy when no placental tissue is found in uterine contents?**

- *When:* Diagnose
- *Options:* phone the treating doctor now / submit all tissue the same day / repeat pregnancy hormone level
- *It depends on:* pregnancy hormone level, ultrasound finding, all tissue examined, pain or bleeding, procedure date, contact details
- *AI today:* Early research
- *Guidance to check:* ACOG: tubal ectopic pregnancy
- <sub>`pathol-035`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Platelet transfusion</b> (2)</summary>

**🟡 Issue platelets for this non-bleeding patient, or call the doctor to discuss the request?**

- *When:* Dose and deliver
- *Options:* issue as ordered / call to discuss holding / issue a smaller amount
- *It depends on:* platelet count, cause of low count, planned procedure, bleeding or clotting history, blood thinner use, platelet stock
- *AI today:* Early research
- *Guidance to check:* AABB: platelet transfusion
- <sub>`pathol-036`, reviewed by an AI specialist</sub>

**🟡 Which platelets should be given when counts keep failing to rise after transfusion?**

- *When:* Monitor
- *Options:* fresh group-matched platelets / HLA-selected platelets / crossmatched platelets / treat other causes first
- *It depends on:* count within an hour of transfusion, HLA antibodies, prior pregnancy or transfusions, fever or infection, large spleen, bleeding
- *AI today:* Early research
- *Guidance to check:* AABB: platelet transfusion; ASCO: platelet transfusion in cancer
- <sub>`pathol-037`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Positive blood culture</b> (3)</summary>

**🔺 Run a rapid gene panel on this positive bottle tonight, or wait for routine identification?**

- *When:* Choose tests
- *Options:* rapid gene panel now / rapid direct identification only / wait for routine culture
- *It depends on:* Gram stain, septic shock, current antibiotics, stewardship cover overnight, prior resistant organisms, neutrophil count
- *AI today:* Early research
- *Guidance to check:* IDSA: microbiology laboratory use; CLSI: blood culture principles
- <sub>`pathol-038`, reviewed by an AI specialist</sub>

**🟡 Is one positive bottle of skin bacteria contamination or real bloodstream infection?**

- *When:* Diagnose
- *Options:* report as likely contaminant / full susceptibility testing / ask for repeat cultures before deciding
- *It depends on:* number of positive sets, organism, hours to growth, central line or heart valve, fever, immune suppression
- *AI today:* Early research
- *Guidance to check:* IDSA: microbiology laboratory use; CDC: blood culture contamination prevention
- <sub>`pathol-039`, reviewed by an AI specialist</sub>

**🔺 Which result to report when a resistance gene test and routine susceptibility disagree?**

- *When:* Diagnose
- *Options:* report as resistant and warn clinician / hold drug result and repeat both tests / send to reference laboratory
- *It depends on:* gene found, organism purity, drug concentrations near cutoff, second organism, current antibiotic, patient course
- *AI today:* Early research
- *Guidance to check:* CLSI: antimicrobial susceptibility testing; IDSA: resistant gram-negative infections
- <sub>`pathol-040`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Prostate biopsy</b> (3)</summary>

**🟡 Re-examine a prostate biopsy first read as benign before signing it out?**

- *When:* Diagnose
- *Options:* sign out as benign / re-examine flagged area / order basal cell stains / second pathologist review
- *It depends on:* flagged area on image, PSA level, MRI lesion score, small atypical glands, tissue length, prior biopsies
- *AI today:* Authorized product, such as Ibex Prostate Detect
- *Guidance to check:* CAP: prostate cancer protocols; NCCN: prostate cancer early detection
- <sub>`pathol-041`, reviewed by an AI specialist</sub>

**🟡 Is this scant higher-grade pattern real enough to move the patient out of low-risk prostate cancer?**

- *When:* Judge risk and stage
- *Options:* sign out with the higher grade / cut deeper sections / second pathologist review before sign-out
- *It depends on:* percent of pattern 4, cribriform growth, tangential cutting, number of positive cores, tumor length, PSA level
- *AI today:* Early research
- *Guidance to check:* CAP: prostate cancer protocols; NCCN: prostate cancer
- <sub>`pathol-042`, reviewed by an AI specialist</sub>

**🔺 Is the 10-year risk of spread high enough to intensify treatment of this localized prostate cancer?**

- *When:* Judge risk and stage
- *Options:* active surveillance / surgery or radiation alone / radiation plus hormone therapy
- *It depends on:* grade group, PSA level, clinical stage, percent positive cores, biopsy slide image, life expectancy
- *AI today:* Authorized product, such as ArteraAI Prostate
- *Guidance to check:* NCCN: prostate cancer; ASCO: molecular biomarkers in localized prostate cancer
- <sub>`pathol-043`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Protein and myeloma testing</b> (3)</summary>

**🟡 Which follow-up tests should the lab add when a first monoclonal band is found?**

- *When:* Choose tests
- *Options:* immunofixation plus serum light chains / those plus 24-hour urine studies / report band alone with advice to refer
- *It depends on:* band size and type, calcium, creatinine, hemoglobin, serum light chain ratio, urine protein
- *AI today:* Early research
- *Guidance to check:* CAP: laboratory detection of monoclonal gammopathies
- <sub>`pathol-044`, reviewed by an AI specialist</sub>

**🟡 Is this new small band on protein electrophoresis the patient's own protein or an antibody drug?**

- *When:* Diagnose
- *Options:* report as monoclonal protein / run drug-shift or mass spectrometry test / report as likely drug with a comment
- *It depends on:* antibody drug and last dose, band position and type, prior electrophoresis, light chain ratio, myeloma treatment response, fibrinogen in sample
- *AI today:* Early research
- *Guidance to check:* CAP: laboratory detection of monoclonal gammopathies; FDA: daratumumab label
- <sub>`pathol-066`, draft</sub>

**🔺 Phone a very high light chain result with new kidney failure tonight as possible myeloma kidney?**

- *When:* Diagnose
- *Options:* phone the ordering doctor now / phone and add urgent electrophoresis / release as routine
- *It depends on:* light chain level and ratio, creatinine rise, calcium, known myeloma, urine protein, inpatient or at home
- *AI today:* Early research
- *Guidance to check:* CAP: critical results; CAP: laboratory detection of monoclonal gammopathies
- <sub>`pathol-067`, draft</sub>

</details>

<details>
<summary><b>Result communication</b> (2)</summary>

**🔺 Phone this critical lab result now, repeat the test first, or release it without a call?**

- *When:* Diagnose
- *Options:* phone now / repeat at once while phoning / release without a call as expected value
- *It depends on:* value and speed of change, sample quality, prior values, diagnosis, inpatient or home, clinician reachable
- *AI today:* Early research
- *Guidance to check:* CAP: critical results; Joint Commission: critical result reporting
- <sub>`pathol-045`, reviewed by an AI specialist</sub>

**🔺 Recall the patient when a later review changes a signed-out diagnosis?**

- *When:* Hand over and follow up
- *Options:* phone treating doctor and amend report / outside expert first with a warning call / amend report without a call
- *It depends on:* size of the change, treatment already given, time since report, treating doctor reached, original slides, agreement of reviewers
- *AI today:* Human judgment
- *Guidance to check:* CAP: interpretive diagnostic error reduction; Joint Commission: critical result reporting
- <sub>`pathol-046`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Rh disease prevention</b> (2)</summary>

**🟡 Order an RHD gene test for a pregnant patient whose Rh typing is weak or conflicting?**

- *When:* Choose tests
- *Options:* RHD gene test / treat as Rh-negative without gene test / repeat typing by another method
- *It depends on:* gestational age, strength of reaction, prior typing results, ancestry, prior anti-D, delivery or bleeding soon
- *AI today:* Early research
- *Guidance to check:* AABB: RHD genotyping; ACOG: prevention of RhD alloimmunization
- <sub>`pathol-047`, reviewed by an AI specialist</sub>

**🟡 Add to the standard Rh immune globulin dose after a possible bleed from baby to mother?**

- *When:* Dose and deliver
- *Options:* standard dose only / extra dose by calculation / repeat fetal cell test by flow cytometry
- *It depends on:* percent fetal cells, maternal size, baby's Rh type, time since delivery or trauma, test method, dose already given
- *AI today:* Validated tools
- *Guidance to check:* ACOG: prevention of RhD alloimmunization; AABB: standards for blood banks
- <sub>`pathol-048`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Small round cell tumor in children</b> (1)</summary>

**🟡 Save a child's scarce fresh tumor tissue for gene tests, or fix it all for stains?**

- *When:* Choose tests
- *Options:* keep fresh and frozen tissue for gene tests first / fix it all for stains / ask for more tissue before closing
- *It depends on:* child's age, tumor site, tissue amount, frozen section look, urine tumor markers, trial enrollment
- *AI today:* Early research
- *Guidance to check:* CAP: pediatric cancer protocols; NCCN: neuroblastoma
- <sub>`pathol-049`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Specimen identity and quality</b> (3)</summary>

**🔺 Reject this mislabeled or unlabeled specimen, or accept it after the collector confirms identity?**

- *When:* Triage
- *Options:* reject and recollect / accept irreplaceable sample with documented confirmation / prove identity by DNA test
- *It depends on:* whether it can be collected again, which identifiers conflict, collector available to confirm, test urgency, blood bank or other use
- *AI today:* Early research
- *Guidance to check:* CLSI: specimen labels; CAP: laboratory accreditation checklists
- <sub>`pathol-050`, reviewed by an AI specialist</sub>

**🟡 Could this blood result belong to another patient because the tube was switched?**

- *When:* Diagnose
- *Options:* release result / hold and recollect / recheck every test from that draw
- *It depends on:* change from prior results, red cell size, creatinine trend, blood group on file, collection time and place, transfusion since last test
- *AI today:* Validated tools
- *Guidance to check:* CLSI: delta checks; CAP: laboratory accreditation checklists
- <sub>`pathol-051`, reviewed by an AI specialist</sub>

**🟦 Does this scanned slide need rescanning or recutting before the pathologist reads it?**

- *When:* Diagnose
- *Options:* accept image / rescan slide / recut or recoverslip slide / read the glass slide instead
- *It depends on:* blurred areas, missing or clipped tissue, striping, air bubbles, pen marks, stain quality
- *AI today:* Authorized product, such as Aperio iQC DX Software
- *Guidance to check:* CAP: whole slide imaging validation
- <sub>`pathol-052`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Therapeutic apheresis</b> (1)</summary>

**🔺 Remove white cells by machine for a very high leukemia count with symptoms, or rely on drugs alone?**

- *When:* Choose treatment
- *Options:* drugs alone to lower the count / white cell removal plus drugs / transfer to a center that can do it
- *It depends on:* white cell count and blast type, breathing or brain symptoms, promyelocytic leukemia suspected, clotting tests, line access, time to chemotherapy
- *AI today:* Early research
- *Guidance to check:* ASFA: therapeutic apheresis; NCCN: acute myeloid leukemia
- <sub>`pathol-068`, draft</sub>

</details>

<details>
<summary><b>Transfusion reaction</b> (2)</summary>

**🔺 Stop the unit for good after a new fever, or restart it once tests are done?**

- *When:* Monitor
- *Options:* stop and send full workup / stop and culture unit and patient / restart only after hemolysis is excluded
- *It depends on:* temperature rise, chills, blood pressure, back pain or dark urine, starting fever, product type
- *AI today:* Early research
- *Guidance to check:* AABB: standards for blood banks; CDC: hemovigilance
- <sub>`pathol-053`, reviewed by an AI specialist</sub>

**🔺 Quarantine sister units from the same donor after a suspected septic or lung injury reaction?**

- *When:* Monitor
- *Options:* call supplier and quarantine now / quarantine own stock while cultures run / close as unrelated after director review
- *It depends on:* time from transfusion to symptoms, Gram stain of bag, chest imaging, oxygen level, sister units issued, blood pressure
- *AI today:* Early research
- *Guidance to check:* AABB: standards for blood banks; FDA: blood establishment requirements
- <sub>`pathol-054`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Transplant biopsy</b> (2)</summary>

**🟡 Is this kidney transplant biopsy antibody-mediated rejection when the C4d stain is negative?**

- *When:* Diagnose
- *Options:* report as antibody-mediated rejection / report as probable and ask for antibody test / add gene expression test on the tissue
- *It depends on:* capillary and glomerular inflammation, donor-specific antibody, C4d stain, time since transplant, BK virus stain, creatinine trend
- *AI today:* Validated tools
- *Guidance to check:* Local policy
- <sub>`pathol-069`, draft</sub>

**🔺 Report this donor liver frozen section alone tonight, or get remote review by a liver pathologist first?**

- *When:* Diagnose
- *Options:* report findings to the surgeon now / remote expert review first / ask for a biopsy from another lobe
- *It depends on:* large-droplet fat percent, scarring, cell death, donor age and cold time, freezing artifact, reader experience
- *AI today:* Early research
- *Guidance to check:* Local policy
- <sub>`pathol-070`, draft</sub>

</details>

<details>
<summary><b>Urine and stool testing</b> (1)</summary>

**🟡 Does this urine culture plate show growth that needs identification?**

- *When:* Diagnose
- *Options:* report no significant growth / identify and test the organism / ask for a new sample
- *It depends on:* colony count, number of colony types, collection method, pregnancy, symptoms, urologic procedure planned
- *AI today:* Authorized product, such as APAS Independence with Urine Analysis Module
- *Guidance to check:* IDSA: microbiology laboratory use; IDSA: asymptomatic bacteriuria
- <sub>`pathol-055`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Urine drug testing</b> (1)</summary>

**🟡 Send an unexpected urine drug screen for confirmation before anyone acts on it?**

- *When:* Diagnose
- *Options:* confirm by mass spectrometry / accept screen after patient explains / recollect observed sample
- *It depends on:* drug found or missing, prescribed medicines, cross-reacting drugs, urine creatinine, stakes such as custody or discharge, last dose
- *AI today:* Early research
- *Guidance to check:* ADLM: laboratory testing in pain management; ASAM: drug testing in addiction medicine
- <sub>`pathol-056`, reviewed by an AI specialist</sub>

</details>

## Shared with other specialties

These decisions come up here too. Each is kept once, on the page of the specialty that usually makes it.

- Send a blood test for an inherited variant when tumor sequencing finds a cancer gene change? ([Genetics and rare disease](genetics-and-rare-disease.md))
- Is a needle biopsy enough for a suspicious lymph node, or remove the whole node? ([Hematology and transfusion](hematology-and-transfusion.md))
- Start plasma exchange before the ADAMTS13 enzyme result is back? ([Hematology and transfusion](hematology-and-transfusion.md))
- Use exchange rather than simple transfusion for acute chest syndrome? ([Hematology and transfusion](hematology-and-transfusion.md))
- Is the risk of distant spread low enough to leave out chemotherapy in hormone-positive early breast cancer? ([Oncology](oncology.md))
