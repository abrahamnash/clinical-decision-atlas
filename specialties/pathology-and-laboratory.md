# Pathology and laboratory

[← Radiology](radiology.md) · [All specialties](README.md) · [Genetics and rare disease →](genetics-and-rare-disease.md)

[Studies, code and data for this specialty](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/library/landscape/specialties/pathology-and-laboratory.md)

**318 decisions across 73 clinical problems.** Open a problem to see its decisions, in order of care.

■ AI acts, a clinician checks samples: 1 · ● AI recommends, the clinician decides: 199 · ▲ AI informs, the clinician decides: 118

AI might help with 300 of these. The other 18 rest on human judgment.

> **Research only. No clinician has reviewed it. Never use it for patient care.** AI wrote it. Each decision says how far it has been checked.

<details>
<summary><b>Ambiguous pigmented skin lesion</b> (3)</summary>

**Order gene testing on a child's atypical Spitz tumor before calling it benign or malignant?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* stains plus gene sequencing / expert skin pathologist first / sign out as uncertain with margin advice
- *It depends on:* age, size and ulcer, mitoses, spread in the skin, p16 and fusion stains, whole lesion removed
- *AI:* ● recommends. Today: early research
- *Guidance to check:* COG: pediatric melanoma and Spitz tumors
- *Documents:* [Evaluation and Surgical Management of Pediatric Cutaneous Melanoma and Atypical Spitz and…](https://doi.org/10.1200/jco.24.01154) (2025)
- <sub>`pathol-071`, checked by an AI acting as a specialist</sub>

**Are these pigmented cells in a sentinel node a harmless nevus or spread melanoma?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* report as nevus / report as metastasis / add stains and compare with the skin tumor / expert skin pathologist
- *It depends on:* site in capsule or node tissue, cell match with the skin tumor, PRAME and p16 stains, mitoses, melanoma depth, deposit size
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAD: melanoma; CAP: skin melanoma protocol
- <sub>`pathol-072`, checked by an AI acting as a specialist</sub>

**Sign out this ambiguous mole-like lesion, or add gene tests or expert review first?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* sign out with a clear action / expert dermatopathologist / chromosome or gene test / complete excision and re-examine
- *It depends on:* age, body site, mitoses in the dermis, depth, stain pattern, whole lesion sampled
- *AI:* ● recommends. Today: early research
- *Guidance to check:* American Society of Dermatopathology: ancillary testing appropriate use; AAD: melanoma
- <sub>`pathol-001`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Amyloid detection and typing</b> (1)</summary>

**Send amyloid tissue for mass spectrometry, or accept stain-based typing?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* mass spectrometry / antibody stains or immune electron microscopy at an expert center / biopsy another site / treat typing as settled by heart scan
- *It depends on:* organ involved, blood light chains, abnormal blood protein, bone scan result, tissue amount, transthyretin gene result
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC: cardiac amyloidosis; ASH: light chain amyloidosis diagnosis
- *Documents:* [2023 ACC Expert Consensus Decision Pathway on Comprehensive Multidisciplinary Care for the…](https://doi.org/10.1016/j.jacc.2022.11.022) (2023); [American Society of Hematology 2026 guidelines on diagnosis of light chain amyloidosis](https://doi.org/10.1182/bloodadvances.2025017073) (2026)
- <sub>`pathol-002`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Automated line and quality control</b> (4)</summary>

**Which waiting tubes run first when the analyzer line backs up?**

- *When:* Diagnose · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Run now / Run in order of arrival / Move to the second analyzer / Spin and store for a later batch
- *It depends on:* emergency, ICU or clinic source, test ordered, time since the draw, sample stability, past critical result, second analyzer free
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CAP: laboratory accreditation
- <sub>`pathol-291`, draft</sub>

**Let this chemistry result go out by itself, or hold it for a technologist?**

- *When:* Diagnose · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Release automatically / Hold and review the sample / Rerun before release
- *It depends on:* change from the last result, analyzer flags, hemolysis or fat in the sample, quality control status, patient unit, result range
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CLSI: autoverification of laboratory results
- <sub>`pathol-292`, draft</sub>

**Run extra quality control now, or wait for the scheduled check?**

- *When:* Diagnose · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Run it now and hold results / Run it now and keep reporting / Wait for the scheduled check
- *It depends on:* drift in control results, shift in patient averages, recent repair or calibration, tests since the last check, harm from a wrong result
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CLSI: statistical quality control; CMS: clinical laboratory quality rules
- <sub>`pathol-293`, draft</sub>

**Put the new reagent lot into use when patient samples shift slightly?**

- *When:* Diagnose · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Use the new lot / Compare more patient samples / Keep the old lot and call the maker
- *It depends on:* size and direction of shift, closeness to a treatment cutoff, number of samples compared, old stock left, maker's notice
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CLSI: reagent lot evaluation
- <sub>`pathol-294`, draft</sub>

</details>

<details>
<summary><b>Autopsy</b> (7)</summary>

**Open the head when Creutzfeldt-Jakob disease is possible, or send the case elsewhere?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* brain removal here with prion precautions / transfer to a specialist prion program / body autopsy without the brain / no autopsy
- *It depends on:* speed of dementia, prion test result, room and tool precautions, family consent, trained staff, public health need
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: Creutzfeldt-Jakob disease infection control; National Association of Medical Examiners: forensic autopsy standards
- *Documents:* [Infection Control for CJD](https://www.cdc.gov/creutzfeldt-jakob/hcp/infection-control/index.html)
- <sub>`pathol-073`, checked by an AI acting as a specialist</sub>

**Report this hospital death to the medical examiner before any autopsy or release of the body?**

- *When:* Triage · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* report to medical examiner / report, then hospital autopsy with consent if the examiner declines / hospital autopsy with family consent / release without autopsy
- *It depends on:* cause and manner of death, injury or fall, recent procedure, drug involvement, death in custody, local law
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* National Association of Medical Examiners: forensic autopsy standards
- <sub>`pathol-003`, checked by an AI acting as a specialist</sub>

**Which tests to add when a baby has died suddenly and the autopsy looks normal?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* infection, metabolic and drug tests / those plus heart and seizure gene panel / genome test with parents' samples / store DNA and close the case
- *It depends on:* age and sleep scene, relatives who died young, newborn screen result, fever or infection signs, bone survey, saved blood and frozen tissue
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* National Association of Medical Examiners: postmortem genetic testing; CDC: sudden unexpected infant death investigation
- *Documents:* [The National Association of Medical Examiners (NAME) Position Paper: Postmortem genetic…](https://name.memberclicks.net/assets/docs/Postmortem%20Genetic%20Testing%20in%20Forensic%20Pathology%20Cases%2010-17-2025.pdf) (2025)
- <sub>`pathol-272`, draft</sub>

**Do a full autopsy for a likely overdose death, or an external exam with drug tests?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* full autopsy with broad drug testing / external exam with broad drug testing / external exam plus CT scan and drug testing
- *It depends on:* scene findings and drugs present, age and known illness, injuries, death in custody or possible crime, time since death, staff and storage capacity
- *AI:* ● recommends. Today: early research
- *Guidance to check:* National Association of Medical Examiners: deaths related to opioids and other drugs
- *Documents:* [Position Paper: Recommendations for the Investigation, Diagnosis, and Certification of Deaths…](https://doi.org/10.1097/PAF.0000000000000550) (2020)
- <sub>`pathol-273`, draft</sub>

**Agree a full, limited or imaging-only autopsy with the family?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* full autopsy / limited to one organ or cavity / imaging with needle samples / no autopsy
- *It depends on:* question the family and doctors have, faith or cultural wishes, legal next of kin, burial timing, infection risk, organ retention
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* CAP: autopsy consent and performance
- <sub>`pathol-074`, checked by an AI acting as a specialist</sub>

**Tell the family that the autopsy suggests an inherited heart or artery disease?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* phone the family and advise heart checks / tell the family doctor or medical examiner to do it / wait for gene results, then tell them
- *It depends on:* strength of the finding, saved blood for gene testing, age at death, close relatives, legal next of kin, privacy law
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* National Association of Medical Examiners: postmortem genetic testing; HRS: sudden unexplained death
- *Documents:* [The National Association of Medical Examiners (NAME) Position Paper: Postmortem genetic…](https://name.memberclicks.net/assets/docs/Postmortem%20Genetic%20Testing%20in%20Forensic%20Pathology%20Cases%2010-17-2025.pdf) (2025); [2020 APHRS/HRS expert consensus statement on the investigation of decedents with sudden…](https://doi.org/10.1002/joa3.12449) (2021)
- <sub>`pathol-075`, checked by an AI acting as a specialist</sub>

**Release this body to the funeral home now, or hold it?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Release now / Hold until papers or identity are fixed / Call the medical examiner first
- *It depends on:* identity check matches, medical examiner case, autopsy consent signed, next of kin disputes, organ or tissue donation, infection risk
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* CAP: autopsy and morgue accreditation; NAME: forensic autopsy standards
- <sub>`pathol-312`, draft</sub>

</details>

<details>
<summary><b>Bedside testing</b> (3)</summary>

**Run this test at the bedside or send it to the main lab?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Bedside test / Main lab / Bedside now with main lab confirmation
- *It depends on:* minutes until a decision, accuracy needed, result near the cutoff, red cell count or oxygen level, trained user, main lab turnaround
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADLM: point-of-care testing; CLSI: point-of-care testing
- <sub>`pathol-295`, draft</sub>

**Keep using a ward's glucose meter after a failed control check?**

- *When:* Monitor · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Repeat with fresh strips and control before use / Swap the meter / Lock it and send samples to the lab
- *It depends on:* size of the failure, strips open or expired, repeat with new strips, spare meter, patients due for insulin, recent odd readings
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CMS: clinical laboratory quality rules; CAP: laboratory accreditation
- <sub>`pathol-296`, draft</sub>

**May this staff member run bedside tests when the yearly skills check is overdue?**

- *When:* Monitor · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Do the skills check now / Give testing to a trained colleague / Send samples to the main lab until done
- *It depends on:* test complexity, days overdue, past errors, other trained staff on shift, supervisor on site, state rules
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CMS: clinical laboratory personnel rules
- <sub>`pathol-297`, draft</sub>

</details>

<details>
<summary><b>Blood culture ordering</b> (1)</summary>

**Take blood cultures from a stable inpatient with a new fever, or hold off?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* two sets from separate veins now / sample the likely source instead / no cultures, with a recheck within hours
- *It depends on:* shaking chills or low blood pressure, neutrophil count, central line, heart valve or other implant, likely source of infection, cultures in the past two days
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA/ASM: use of the microbiology laboratory; CDC: blood culture contamination prevention
- *Documents:* [Guide to Utilization of the Microbiology Laboratory for Diagnosis of Infectious Diseases: 2024…](https://doi.org/10.1093/cid/ciae104) (2024); [A Diagnostic Stewardship Intervention To Improve Blood Culture Use among Adult Nonneutropenic…](https://doi.org/10.1128/JCM.01053-20) (2020)
- <sub>`pathol-261`, draft</sub>

</details>

<details>
<summary><b>Blood donor safety</b> (11)</summary>

**Accept, or turn away for a time, a donor who takes HIV prevention drugs?**

- *When:* Prevent and screen · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* accept when the drug-free interval has passed / defer until the oral-drug interval ends / defer until the longer injection interval ends / defer for good if treating HIV
- *It depends on:* oral or long-acting injected drug, date of last dose, prevention or treatment, recent partners, HIV antibody and RNA results, transfusion or source plasma donation
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: HIV risk-based donor questions; AABB: standards for blood banks
- *Documents:* [Recommendations for Evaluating Donor Eligibility Using Individual Risk-Based Questions to…](https://www.fda.gov/media/164829/download) (2023); [PROPOSED Standards for Blood Banks and Transfusion Services, 35th Edition](https://www.aabb.org/docs/default-source/default-document-library/standards/proposed-35th-edition-of-standards-for-blood-banks-and-transfusion-services.pdf?sfvrsn=d63e17a_5) (2025)
- <sub>`pathol-076`, checked by an AI acting as a specialist</sub>

**Advise iron, longer gaps or a different donation for a frequent or teenage blood donor?**

- *When:* Prevent and screen · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* longer gap between donations / low-dose iron after each donation / change to platelets or plasma / no change when ferritin is healthy
- *It depends on:* ferritin, hemoglobin, age, menstrual periods, donations in the past two years, willingness to take iron
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AABB: donor iron deficiency
- <sub>`pathol-077`, checked by an AI acting as a specialist</sub>

**Cover this donation's malaria risk by a donor gene test, pathogen reduction or deferral?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* gene test on every donation / pathogen reduction of platelets or plasma / defer a donor with recent malaria / quarantine until a test result is back
- *It depends on:* blood component, donor malaria in the past year, licensed donor gene test in use, device's labeled organisms, shelf life, rare blood type
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: transfusion-transmitted malaria
- *Documents:* [Recommendations to Reduce the Risk of Transfusion-Transmitted Malaria; Guidance for Industry](https://www.federalregister.gov/documents/2026/12/28/2026-26324/recommendations-to-reduce-the-risk-of-transfusion-transmitted-malaria-guidance-for-industry) (2026)
- <sub>`pathol-004`, checked by an AI acting as a specialist</sub>

**Let a donor deferred for a reactive hepatitis B test give blood again?**

- *When:* Prevent and screen · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* keep deferred for good / retest after the waiting period and re-enter if clear / re-enter a source plasma donor after a vaccine-related result clears
- *It depends on:* which tests were reactive and how often, hepatitis B DNA result, repeat core antibody result, recent hepatitis B vaccination, time since deferral, blood or source plasma donor
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: transfusion-transmitted hepatitis B
- *Documents:* [Recommendations for Reducing the Risk of Transfusion-Transmitted Hepatitis B Virus](https://www.fda.gov/media/187587/download) (2026)
- <sub>`pathol-057`, checked by an AI acting as a specialist</sub>

**Test every donation for the leukemia virus HTLV, or each donor once?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* test each donation / test once, then rely on filtered or pathogen-reduced products / test again after new risk or a lost record
- *It depends on:* earlier negative result on record, white cell filtering before storage, pathogen reduction, component made, whether FDA draft advice is final
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: HTLV testing of blood donations
- *Documents:* [Recommendations for Testing Blood Donations for Human T-lymphotropic Viruses I and II; Draft…](https://www.federalregister.gov/documents/2026/12/02/2026-24392/recommendations-for-testing-blood-donations-for-human-t-lymphotropic-viruses-i-and-ii-draft-guidance) (2026)
- <sub>`pathol-078`, checked by an AI acting as a specialist</sub>

**Use blood drawn to treat hemochromatosis for transfusion, or throw it away?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* accept as a regular donor / label for transfusion under the center's order / draw as treatment and discard
- *It depends on:* written order for bloodletting, whether treatment is free, hemoglobin, other deferral reasons, infection tests, interval since last draw
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* AABB: standards for blood banks; FDA: blood donor eligibility
- *Documents:* [PROPOSED Standards for Blood Banks and Transfusion Services, 35th Edition](https://www.aabb.org/docs/default-source/default-document-library/standards/proposed-35th-edition-of-standards-for-blood-banks-and-transfusion-services.pdf?sfvrsn=d63e17a_5) (2025)
- <sub>`pathol-079`, checked by an AI acting as a specialist</sub>

**Let this donor give blood today with an out-of-range pulse or blood pressure?**

- *When:* Prevent and screen · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Rest and repeat the reading / Accept after physician review / Turn away today and advise a check-up
- *It depends on:* reading and repeat, symptoms, athlete or not, heart drugs, doctor's note, past donation reactions
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: donor eligibility rules; AABB: blood donation standards
- <sub>`pathol-318`, draft</sub>

**Treat a well blood donor whose Babesia gene test is positive, or recheck and watch?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* refer for smear and gene test, then watch / treat when smear is positive / treat now because spleen or immunity is weak
- *It depends on:* blood smear, repeat gene test, fever or fatigue, spleen removed, weak immunity, hemoglobin
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: babesiosis; CDC: babesiosis
- *Documents:* [Guidance on the Management of Asymptomatic Blood Donors Who Test Positive for Babesia](https://doi.org/10.1093/cid/ciaf721) (2026)
- <sub>`pathol-080`, checked by an AI acting as a specialist</sub>

**Stop this donation early when the donor feels light-headed?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop and lay the donor flat / Pause, raise the legs and tense muscles, then decide / Go on with close watching when it was brief and has passed
- *It depends on:* symptoms and color, pulse and blood pressure, volume collected, donor age and size, first donation, past faint
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AABB: donor reaction prevention
- <sub>`pathol-319`, draft</sub>

**Pull back blood already shipped when the donor calls later to report illness or a missed risk?**

- *When:* Monitor · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* quarantine and retrieve all units now / also phone the recipient's doctor / take more history before acting
- *It depends on:* illness or risk reported, days since donation, component type, units in stock or already given, donor test results, recipient's condition
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AABB: standards for blood banks; FDA: biological product deviation reporting
- *Documents:* [PROPOSED Standards for Blood Banks and Transfusion Services, 35th Edition](https://www.aabb.org/docs/default-source/default-document-library/standards/proposed-35th-edition-of-standards-for-blood-banks-and-transfusion-services.pdf?sfvrsn=d63e17a_5) (2025)
- <sub>`pathol-081`, checked by an AI acting as a specialist</sub>

**Trace past recipients when a repeat donor newly tests positive for an infection?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* quarantine units and notify recipients' doctors / wait for confirmatory test with units quarantined / quarantine only
- *It depends on:* which infection, confirmatory result, last negative donation, components made, recipients alive, treatment available
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* FDA: blood donor lookback; AABB: standards for blood banks
- *Documents:* [Recommendations for Reducing the Risk of Transfusion-Transmitted Hepatitis B Virus](https://www.fda.gov/media/187587/download) (2026)
- <sub>`pathol-005`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Blood drawing</b> (5)</summary>

**Who gets drawn first on the morning blood round?**

- *When:* Choose tests · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Draw first / Draw in the usual route order / Move to a later round / Ask the nurse to draw with other care
- *It depends on:* timed drug level due, urgent orders, discharge planned today, fasting or dialysis time, last result critical, floor and walking route
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`pathol-276`, draft</sub>

**Try again or get help after two failed blood draws?**

- *When:* Choose tests · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Call a more skilled colleague / Ultrasound-guided draw / Fingerstick sample if the test allows / Rest, warm the arm and retry later
- *It depends on:* visible veins, urgency of the test, patient's distress, blood thinner use, ultrasound or vein team available, fingerstick possible
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CLSI: venous blood collection standard; INS: Infusion Therapy Standards
- <sub>`pathol-277`, draft</sub>

**Where to draw blood when one arm has a drip, fistula or past node surgery?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Use the other arm / Draw below the drip after pausing it / Use a hand or foot vein under local rules / Draw from a central line
- *It depends on:* side and site of the drip, fluid running, fistula, lymph swelling, other arm's veins, tests ordered
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CLSI: venous blood collection standard
- <sub>`pathol-278`, draft</sub>

**Draw this sample from the central line or by a new needle stick?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Needle stick / Central line after stopping and clearing it / Add the test to blood already in the lab
- *It depends on:* line type, test ordered, infection risk of opening the line, heparin or nutrition running, vein quality, low platelets
- *AI:* ● recommends. Today: early research
- *Guidance to check:* INS: Infusion Therapy Standards; CLSI: venous blood collection standard
- <sub>`pathol-279`, draft</sub>

**Who to call when a patient faints during a blood draw?**

- *When:* Choose tests · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Lay flat and watch until well / Call the clinic nurse or doctor / Call the emergency team
- *It depends on:* time to wake, breathing and pulse, jerking, head injury, chest pain, age and heart disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CLSI: venous blood collection standard
- <sub>`pathol-282`, draft</sub>

</details>

<details>
<summary><b>Blood loss from testing</b> (1)</summary>

**Switch this patient to small-volume tubes to save blood?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Use small tubes / Cut the number of draws / Use small tubes and return the line waste in a closed set / Keep standard tubes
- *It depends on:* hemoglobin trend, tests each day, body size, length of stay, refusal of transfusion, analyzer accepts small tubes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AABB: patient blood management standards
- <sub>`pathol-281`, draft</sub>

</details>

<details>
<summary><b>Blood smear review</b> (7)</summary>

**Let the analyzer count go out, or have a person look at the smear?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* release the analyzer result / technologist smear review / pathologist review the same day
- *It depends on:* analyzer flags, change from last count, known blood disease, very high or low white cells, first abnormal result, newborn
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* CAP: hematology accreditation; CLSI: white cell differential count
- *Documents:* [The Impact of Pathologist Review on Peripheral Blood Smears: A College of American…](https://doi.org/10.5858/arpa.2024-0117-cp) (2025)
- <sub>`pathol-082`, checked by an AI acting as a specialist</sub>

**Are these odd red cell results caused by cold antibodies clumping the cells?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* warm the sample and rerun / report hemoglobin only with a comment / replace the plasma and rerun / release as measured
- *It depends on:* red cell count against hemoglobin, cell hemoglobin concentration, clumps on smear, sample temperature, fat or free hemoglobin in plasma, prior counts
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CAP: hematology accreditation
- <sub>`pathol-083`, checked by an AI acting as a specialist</sub>

**Are these rings in red cells malaria, Babesia, or platelets and stain?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* phone as malaria until disproved / send gene test for Babesia and malaria / second expert reader tonight / report as artifact
- *It depends on:* travel and dates, tick exposure or transfusion, ring shapes and clusters, platelets lying on cells, rapid malaria test, spleen removed
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: malaria diagnosis; CDC: babesiosis
- <sub>`pathol-084`, checked by an AI acting as a specialist</sub>

**Do the pre-sorted white cells on this smear need reclassifying before the differential is reported?**

- *When:* Diagnose · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* accept and report / reclassify cells and report / send to pathologist the same day
- *It depends on:* cell images, analyzer flags, white cell count, immature cells, prior differential, known blood disease
- *AI:* ● recommends. Today: authorized product, such as CellaVision DC-1
- *Guidance to check:* CLSI: white cell differential count
- *Also faced in:* [Hematology and transfusion](hematology-and-transfusion.md)
- <sub>`pathol-006`, checked by an AI acting as a specialist</sub>

**Is this very low platelet count real, or caused by clumping in the tube?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* report with smear comment / recollect in citrate tube / phone as a true critical value / estimate from the smear while recollecting
- *It depends on:* clumps on smear, prior counts, bleeding, anticoagulant in tube, analyzer flag, platelet size
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* CAP: critical results; CLSI: platelet counting
- *Documents:* [510(k) K243144: X100 with Full Field Peripheral Blood Smear (PBS) Application](https://www.accessdata.fda.gov/cdrh_docs/pdf24/K243144.pdf) (2025)
- <sub>`pathol-007`, checked by an AI acting as a specialist</sub>

**Phone broken red cells on a smear as a possible clotting emergency?**

- *When:* Diagnose · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* phone now as possible thrombotic microangiopathy / add hemolysis and clotting tests, then phone / report without a call when a known valve explains it
- *It depends on:* fragment percent, platelet count, lactate dehydrogenase, creatinine, heart valve, pregnancy or recent transplant, new confusion
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ISTH: thrombotic thrombocytopenic purpura; CAP: critical results
- <sub>`pathol-085`, checked by an AI acting as a specialist</sub>

**Phone new blasts on a smear tonight, or leave them for the morning pathologist?**

- *When:* Diagnose · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* phone the doctor now / remote pathologist review within the hour, then phone / morning review when leukemia is known and counts are steady
- *It depends on:* blast percent and look, fibrinogen and clotting times, white cell count, platelets, known leukemia, growth factor use, patient's location
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* CAP: critical results; CAP: initial workup of acute leukemia
- <sub>`pathol-086`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Blood supply and inventory</b> (8)</summary>

**Limit red cells for some patients when blood stocks reach a critical level?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* postpone elective surgery and use single units / lower the hemoglobin trigger for stable patients / triage team decides on massive bleeding / bring stock from other hospitals
- *It depends on:* days of stock by group, bleeding or stable, hemoglobin and symptoms, chance of survival, surgery that can wait, date of next delivery
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AABB: standards for blood banks; Canadian NAC on Blood: shortage plan
- *Documents:* [PROPOSED Standards for Blood Banks and Transfusion Services, 35th Edition](https://www.aabb.org/docs/default-source/default-document-library/standards/proposed-35th-edition-of-standards-for-blood-banks-and-transfusion-services.pdf?sfvrsn=d63e17a_5) (2025)
- <sub>`pathol-087`, checked by an AI acting as a specialist</sub>

**Give a baby red cells irradiated days ago, or prepare a fresher or washed unit?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* freshly irradiated unit / wash or remove fluid from the older unit / give older unit as a slow small volume
- *It depends on:* weight, volume and speed of transfusion, days since irradiation, unit age, central line, potassium and kidney function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AABB: circular of information for blood components
- *Documents:* [Circular of Information for the Use of Human Blood and Blood Components](https://www.aabb.org/docs/default-source/default-document-library/resources/circular-of-information-watermark.pdf?sfvrsn=7f5d28ab_5)
- <sub>`pathol-088`, checked by an AI acting as a specialist</sub>

**Give the last platelets to prevent bleeding, or hold them for a patient who may bleed?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* give now as planned / lower the trigger and hold / split the unit / keep cold-stored platelets for active bleeding
- *It depends on:* platelet count and cause, bleeding now, procedure time, other patients at risk, expiry, next delivery, cold-stored units
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AABB: platelet transfusion; FDA: cold-stored platelets
- *Documents:* [Platelet Transfusion: 2025 AABB and ICTMG International Clinical Practice Guidelines](https://doi.org/10.1001/jama.2025.7529) (2025); [Alternative Procedures for the Manufacture of Cold-Stored Platelets Intended for the Treatment…](https://www.fda.gov/media/169714/download) (2023)
- <sub>`pathol-089`, checked by an AI acting as a specialist</sub>

**Issue the last group O Rh-negative red cells to this patient, or keep them?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Rh-negative group O for a girl or woman of childbearing age or anti-D / Rh-positive group O for others / group-specific cells once typed
- *It depends on:* patient's blood group, chance of pregnancy, anti-D antibody, bleeding rate, units and expiry dates, time to finish typing
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AABB: group O red cell use; CAP: transfusion medicine accreditation
- *Documents:* [New protections in checklist for patients, donors, and blood](https://www.captodayonline.com/new-protections-in-checklist-for-patients-donors-and-blood/) (2026); [Association Bulletins (active list)](https://www.aabb.org/news-resources/resources/association-bulletins) (2026); [Choosing Wisely: Five Things Physicians and Patients Should Question](https://www.aabb.org/pbm/Documents/Choosing-Wisely-Five-Things-Physicians-and-Patients-Should-Question.PDF)
- <sub>`pathol-090`, checked by an AI acting as a specialist</sub>

**Return a red cell unit sent back from the ward to stock, or discard it?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* return to stock after inspection / discard / quarantine for medical director review
- *It depends on:* temperature record, time out of the refrigerator, closure intact, sealed tubing segment, look of the unit, rarity of the group
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AABB: standards for blood banks
- *Documents:* [PROPOSED Standards for Blood Banks and Transfusion Services, 35th Edition](https://www.aabb.org/docs/default-source/default-document-library/standards/proposed-35th-edition-of-standards-for-blood-banks-and-transfusion-services.pdf?sfvrsn=d63e17a_5) (2025)
- <sub>`pathol-091`, checked by an AI acting as a specialist</sub>

**Thaw plasma now before it is asked for, or wait for the order?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Thaw now / Wait for the order / Send liquid or already thawed plasma first
- *It depends on:* trauma or surgery alert, distance of the patient, thawed stock, blood group known, waste so far, thaw time
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AABB: transfusion service standards
- <sub>`pathol-313`, draft</sub>

**Order an urgent blood delivery tonight, or wait for the routine truck?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Order an emergency delivery / Borrow from a nearby hospital / Wait for the routine delivery
- *It depends on:* stock by blood group, active bleeding cases, surgery list tomorrow, weather or road problems, supplier stock, units near expiry
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AABB: blood inventory management
- <sub>`pathol-315`, draft</sub>

**How long to keep crossmatched red cells reserved after surgery?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Return to stock now / Keep until tomorrow / Keep while the patient has hard-to-match blood
- *It depends on:* hours since surgery, bleeding or drain output, hemoglobin trend, antibodies, stock level, sample expiry time
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AABB: transfusion service standards
- <sub>`pathol-314`, draft</sub>

</details>

<details>
<summary><b>Blood tests in children</b> (1)</summary>

**Use a fingerstick, heel stick or vein for a young child's blood test?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Heel stick / Fingerstick / Vein draw / Combine with another planned draw
- *It depends on:* age and weight, test and volume needed, number of tests, need for an accurate potassium or clotting test, past hard draws, skilled staff present
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CLSI: capillary blood collection standard; CLSI: venous blood collection standard
- <sub>`pathol-280`, draft</sub>

</details>

<details>
<summary><b>Body fluid and needle cytology</b> (4)</summary>

**Send a cytologist to the needle biopsy, check by video, or take extra passes without a check?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* cytologist at the bedside / remote video check / extra passes or cores without a check
- *It depends on:* organ and lesion size, past failed samples, gene tests needed, needle type, staff available, validated video link
- *AI:* ● recommends. Today: early research
- *Guidance to check:* American Society of Cytopathology: rapid on-site evaluation; CAP: small thoracic specimens for ancillary studies
- *Documents:* [Collection and Handling of Thoracic Small Biopsy and Cytology Specimens for Ancillary Studies:…](https://doi.org/10.5858/arpa.2020-0119-cp) (2020); [American Society of Cytopathology Telecytology validation recommendations for rapid on-site…](https://doi.org/10.1016/j.jasc.2023.12.001) (2024)
- <sub>`pathol-092`, checked by an AI acting as a specialist</sub>

**Which tests come first when pancreatic cyst fluid is scarce?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* cell review first / glucose and CEA first / gene panel first / needle biopsy of the cyst wall
- *It depends on:* fluid volume, scan features, wall nodule or wide duct, pancreatitis history, age, surgery being considered
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACG: pancreatic cysts
- *Documents:* [ACG Clinical Guideline: Diagnosis and Management of Pancreatic Cysts](https://doi.org/10.1038/ajg.2018.14) (2018)
- <sub>`pathol-093`, checked by an AI acting as a specialist</sub>

**Call these urine cells suspicious for high-grade cancer, or only atypical?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* report as suspicious for high-grade cancer / report as atypical / report as negative / second cytopathologist
- *It depends on:* nuclear size and darkness, number of abnormal cells, stones or infection, catheter or washing sample, BCG treatment, past bladder cancer
- *AI:* ● recommends. Today: early research
- *Guidance to check:* American Society of Cytopathology: urine cytology
- <sub>`pathol-094`, checked by an AI acting as a specialist</sub>

**Report cancer in this chest or belly fluid, or call the cells reactive or uncertain?**

- *When:* Diagnose · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* report cancer after matching stains / report as atypical and ask for more fluid / report as reactive / advise tissue biopsy
- *It depends on:* cell clusters and nuclei, two sets of matching stains, cancer or asbestos history, fluid volume, cirrhosis or infection, BAP1 and MTAP stains
- *AI:* ● recommends. Today: early research
- *Guidance to check:* American Society of Cytopathology: serous fluid cytology; ASCO: pleural mesothelioma
- *Documents:* [Treatment of Pleural Mesothelioma: ASCO Guideline Update](https://doi.org/10.1200/jco-24-02425) (2025)
- <sub>`pathol-095`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Brain tumor biopsy</b> (2)</summary>

**Test CDKN2A and related genes before grading an IDH-mutant astrocytoma?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* gene copy test before final grade / grade on the slide now and amend later / methylation profile / full gene panel
- *It depends on:* mitotic count, dead tissue or vessel growth, contrast enhancement, tissue left, age, treatment waiting on grade
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CAP: molecular testing in diffuse gliomas; NCCN: central nervous system cancers
- *Documents:* [cIMPACT-NOW Update 12: Refining pathology-based risk stratification and grading for IDH-mutant…](https://doi.org/10.1093/neuonc/noag108) (2026)
- <sub>`pathol-096`, checked by an AI acting as a specialist</sub>

**Call a steroid-treated brain biopsy lymphoma or demyelination, or defer for more tissue?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* lymphoma stains and MYD88 test / report uncertain and advise repeat biopsy off steroids / report demyelination / neuropathologist now
- *It depends on:* steroid timing, large B cells left, macrophages and myelin loss, spinal fluid gene test, eye exam, immune status
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: central nervous system cancers
- <sub>`pathol-097`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Breast biopsy and biomarkers</b> (8)</summary>

**Accept negative receptor results from an acid-treated bone biopsy of relapsed breast cancer, or retest?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* report with a warning comment / rebiopsy bone without strong acid / biopsy a soft tissue site / retest the original tumor
- *It depends on:* original tumor results, acid type and time, fixation time, control stains, other metastases reachable, treatment planned
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO/CAP: estrogen and progesterone receptor testing; ASCO/CAP: HER2 testing in breast cancer
- *Documents:* [Human Epidermal Growth Factor Receptor 2 Testing in Breast Cancer: ASCO-College of American…](https://doi.org/10.1200/jco.22.02864) (2023); [Estrogen and Progesterone Receptor Testing in Breast Cancer: American Society of Clinical…](https://doi.org/10.5858/arpa.2019-0904-sa) (2020)
- <sub>`pathol-098`, checked by an AI acting as a specialist</sub>

**Cut deeper levels or add a keratin stain when a breast sentinel node looks clear?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* sign out on routine slides / cut deeper levels / add keratin stain
- *It depends on:* lobular type, suspicious single cells, drug treatment before surgery, frozen section result, node slice thickness, effect on further surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CAP: breast cancer protocols; ASCO: sentinel node biopsy in breast cancer
- <sub>`pathol-099`, checked by an AI acting as a specialist</sub>

**Call this spindle cell breast tumor phyllodes, metaplastic cancer or sarcoma, or work it up further?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* add a broad keratin panel / sample the whole tumor for epithelial parts / expert breast pathologist / advise excision for final typing
- *It depends on:* patient age, epithelial areas found, keratin and p63 stains, mitoses, past radiation or phyllodes tumor, tissue sampled
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CAP: phyllodes tumor of the breast protocol; CAP: breast cancer protocols
- <sub>`pathol-100`, checked by an AI acting as a specialist</sub>

**How to report breast HER2 when the gene test gives an unusual count or ratio?**

- *When:* Diagnose · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* recount with a second reader next to the stain, then report / repeat gene test on another block / test the surgical specimen or a metastasis
- *It depends on:* stain score, gene copies per cell, ratio to chromosome 17, second reader's count, heterogeneous areas, tumor grade
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO/CAP: HER2 testing in breast cancer
- *Documents:* [Human Epidermal Growth Factor Receptor 2 Testing in Breast Cancer: ASCO-College of American…](https://doi.org/10.1200/jco.22.02864) (2023); [Reporting Template for Reporting Results of Biomarker Testing of Specimens from Patients with…](https://documents.cap.org/documents/Breast.Bmk_1.6.0.0.REL.CAPCP_R.pdf) (2025)
- <sub>`pathol-101`, checked by an AI acting as a specialist</sub>

**Is this faint HER2 staining truly zero, or enough to open a HER2-targeted drug?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* report as zero / report faint staining with a comment / second reader / repeat on another specimen
- *It depends on:* percent of cells stained, membrane pattern, control slides, specimen age and fixation time, metastatic disease and hormone receptor status, prior HER2 results
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ASCO/CAP: HER2 testing in breast cancer; FDA: trastuzumab deruxtecan label
- *Documents:* [Human Epidermal Growth Factor Receptor 2 Testing in Breast Cancer: ASCO-College of American…](https://doi.org/10.1200/jco.22.02864) (2023); [International Expert Consensus Recommendations for HER2 Reporting in Breast Cancer: Focus on…](https://doi.org/10.1016/j.modpat.2025.100925) (2026)
- <sub>`pathol-009`, checked by an AI acting as a specialist</sub>

**Report a breast cancer with very few estrogen receptor-positive cells as low positive, or recheck first?**

- *When:* Diagnose · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* report as low positive with a comment / repeat the stain with a second reader / test another specimen first
- *It depends on:* percent of cells stained, control results, tumor type and grade, fixation time, HER2 result, other tissue available
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO/CAP: estrogen and progesterone receptor testing
- *Documents:* [Estrogen and Progesterone Receptor Testing in Breast Cancer: American Society of Clinical…](https://doi.org/10.5858/arpa.2019-0904-sa) (2020)
- <sub>`pathol-102`, checked by an AI acting as a specialist</sub>

**Report this borderline duct lesion on needle biopsy as atypia, or as in-situ cancer?**

- *When:* Diagnose · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* report atypia and advise surgical opinion / report in-situ cancer and refer / second breast pathologist first
- *It depends on:* lesion size, nuclear grade, number of ducts, dead cells, imaging extent, second pathologist's view
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CAP: breast cancer protocols; American Society of Breast Surgeons: high-risk breast lesions
- *Documents:* [American Society of Breast Surgeons, Society of Breast Imaging, and College of American…](https://doi.org/10.1001/jamasurg.2026.3552) (2026)
- <sub>`pathol-010`, checked by an AI acting as a specialist</sub>

**Advise removal or imaging follow-up for a papilloma or radial scar without atypia on needle biopsy?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* advise imaging follow-up / advise vacuum-assisted removal / advise surgical removal / discuss with breast radiologist first
- *It depends on:* lesion size, amount removed by the needle, match with imaging, symptoms, atypia nearby, family or gene risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* American Society of Breast Surgeons: high-risk breast lesions
- *Documents:* [Resource Guide: Surgical Management of Benign or High-Risk Lesions](https://www.breastsurgeons.org/docs/statements/asbrs-high-risk-lesions.pdf) (2024)
- <sub>`pathol-103`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Cancer of unknown primary</b> (3)</summary>

**Add an HPV-specific test to p16 for squamous cancer in a neck node with no known primary?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* p16 alone / p16 plus HPV-specific test / Epstein-Barr stain as well / wait for a tonsil or tongue base sample
- *It depends on:* node level in the neck, p16 pattern, keratin production, smoking, cell block tissue, Epstein-Barr stain
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CAP: HPV testing in head and neck cancer; ASCO: unknown primary of the neck
- *Documents:* [High-Risk HPV Testing in Head and Neck Carcinoma: Key Updates from the 2025 College of…](https://doi.org/10.1007/s12105-025-01847-2) (2025); [Diagnosis and Management of Squamous Cell Carcinoma of Unknown Primary in the Head and Neck:…](https://doi.org/10.1200/jco.20.00275) (2020)
- <sub>`pathol-104`, checked by an AI acting as a specialist</sub>

**Which stains come first on a metastasis with no known primary and little tissue?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* short panel by cell type / broad panel in one round / gene panel for drug targets before more stains
- *It depends on:* cell type on routine stain, biopsy site, sex and age, imaging findings, blood tumor markers, tissue left
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: occult primary
- <sub>`pathol-058`, checked by an AI acting as a specialist</sub>

**Stop the stain workup and sign out as unknown primary, saving tissue for gene testing?**

- *When:* Diagnose · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* sign out and send gene panel / one more targeted stain round / tissue-of-origin gene test / ask for another biopsy
- *It depends on:* stains already done, tissue left, treatable primaries not yet excluded, imaging findings, fitness for treatment, oncologist's question
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: occult primary
- <sub>`pathol-059`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Cancer resection specimens</b> (2)</summary>

**Search again for lymph nodes when a colon cancer resection yields fewer than twelve?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* sign out with the count found / search the fat again by hand / clear the fat and search again / submit all remaining fat
- *It depends on:* nodes found, radiation or drug treatment before surgery, tumor depth, length of bowel removed, fat-clearing method available, effect on chemotherapy choice
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CAP: colon and rectum cancer protocol
- <sub>`pathol-105`, checked by an AI acting as a specialist</sub>

**Submit more tissue when no tumor is found in a breast or rectum removed after drug treatment?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* report complete response on the sections taken / submit the whole tumor bed / map with specimen X-ray and sample more / cut deeper levels
- *It depends on:* clip or scar site found, specimen X-ray, sections taken so far, tumor size before treatment, node findings, trial rules
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CAP: breast cancer protocols; FDA: pathological complete response in breast cancer
- <sub>`pathol-106`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Cervical cytology and HPV</b> (4)</summary>

**Add a p16 stain when a cervical biopsy falls between low and high grade?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* report on routine slides alone / add p16 stain / cut deeper levels / second pathologist
- *It depends on:* routine slide appearance, Pap and HPV results, immature or thinning lining, age, pregnancy plans, colposcopy impression
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CAP/ASCCP: lower anogenital squamous terminology
- <sub>`pathol-107`, checked by an AI acting as a specialist</sub>

**Which follow-up test should a positive HPV screen trigger?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* cytology or dual stain on the same sample / recall for a clinician-collected sample / straight to colposcopy / repeat HPV test in one year
- *It depends on:* HPV type, self-collected or clinician-collected sample, prior screening results, age, pregnancy, immune suppression
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ASCCP: cervical cancer screening and management; American Cancer Society: cervical cancer screening
- *Documents:* [2019 ASCCP Risk-Based Management Consensus Guidelines for Abnormal Cervical Cancer Screening…](https://doi.org/10.1097/lgt.0000000000000525) (2020); [Self-collected vaginal specimens for human papillomavirus testing and guidance on screening…](https://doi.org/10.3322/caac.70041) (2026)
- <sub>`pathol-011`, checked by an AI acting as a specialist</sub>

**Does this Pap slide hold abnormal cells that need a pathologist's review?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* report negative / send to pathologist / examine the glass slide / report unsatisfactory and repeat
- *It depends on:* flagged cell images, HPV result, age, prior abnormal results, cell count and blood, pregnancy
- *AI:* ● recommends. Today: authorized product, such as Genius Digital Diagnostics System with Genius Cervical AI
- *Guidance to check:* ASCCP: cervical cancer screening and management; CMS: CLIA cytology requirements
- *Documents:* [2019 ASCCP Risk-Based Management Consensus Guidelines for Abnormal Cervical Cancer Screening…](https://doi.org/10.1097/lgt.0000000000000525) (2020)
- *Also faced in:* [Obstetrics and gynecology](obstetrics-and-gynecology.md)
- <sub>`pathol-012`, checked by an AI acting as a specialist</sub>

**Which follow-up should the lab advise after an unsatisfactory Pap sample?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* repeat the Pap in months / colposcopy / follow the HPV result alone
- *It depends on:* HPV result and type, age, blood or inflammation on slide, earlier unsatisfactory sample, pregnancy, past abnormal results
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCCP: cervical cancer screening and management
- *Documents:* [2019 ASCCP Risk-Based Management Consensus Guidelines: Updates Through 2023](https://doi.org/10.1097/lgt.0000000000000788) (2024)
- <sub>`pathol-108`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Coagulation testing</b> (11)</summary>

**Cancel an inherited clotting-risk panel ordered during a new clot?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* cancel and advise when to test / run gene tests only / run antiphospholipid antibodies only / run all with a warning comment
- *It depends on:* days since clot, clear trigger or none, family history or unusual clot site, blood thinner taken now, pregnancy or estrogen, liver disease, whether treatment would change
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASH: thrombophilia testing; ASH: Choosing Wisely
- *Documents:* [ASH Choosing Wisely list](https://www.hematology.org/choosingwisely); [American Society of Hematology 2023 guidelines for management of venous thromboembolism:…](https://doi.org/10.1182/bloodadvances.2023010177) (2023)
- <sub>`pathol-109`, checked by an AI acting as a specialist</sub>

**Run a mixing study or go straight to factor levels for an unexplained long clotting time?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* mixing study first / factor levels plus inhibitor test now / lupus anticoagulant tests / repeat on a new sample
- *It depends on:* which clotting time is long, bleeding now, blood thinner use, liver disease, personal or family bleeding history, surgery planned
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CLSI: clotting time testing; ICSH: clotting time mixing tests
- *Documents:* [International Council for Standardization in Haematology (ICSH) recommendations for the…](https://doi.org/10.1111/ijlh.14344) (2024)
- <sub>`pathol-060`, checked by an AI acting as a specialist</sub>

**Send the antibody test for heparin-induced low platelets, or is the clinical score low enough to skip?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* no test when score is low / immunoassay now / immunoassay plus functional test
- *It depends on:* percent fall in platelets, days since heparin started, new clot, other causes of low platelets, recent heart surgery, immunoassay strength
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ASH: heparin-induced thrombocytopenia
- *Documents:* [American Society of Hematology 2018 guidelines for management of venous thromboembolism:…](https://doi.org/10.1182/bloodadvances.2018024489) (2018)
- <sub>`pathol-061`, checked by an AI acting as a specialist</sub>

**Send von Willebrand tests, an inhibitor test or both for a newly low factor VIII?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* von Willebrand panel / Urgent inhibitor test / Both on the same sample / Add factor VIII gene or binding tests when lifelong / Repeat on a fresh sample when well
- *It depends on:* new or lifelong bleeding, age, recent birth, cancer or autoimmune disease, family history, mixing test result, lupus anticoagulant screen, sample handling
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASH: von Willebrand disease diagnosis; International expert panel: acquired hemophilia A
- *Documents:* [ASH ISTH NHF WFH 2021 guidelines on the diagnosis of von Willebrand disease](https://doi.org/10.1182/bloodadvances.2020003265) (2021)
- <sub>`pathol-110`, checked by an AI acting as a specialist</sub>

**Test for lupus anticoagulant now, or wait until the blood thinner is stopped?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* wait until off treatment / test now after drug removal step / antibody blood tests only for now
- *It depends on:* which blood thinner, last dose, days since clot, pregnancy losses, C-reactive protein, safety of a pause
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ISTH: lupus anticoagulant detection; CLSI: lupus anticoagulant testing
- *Documents:* [Guidance from the Scientific and Standardization Committee for lupus…](https://doi.org/10.1111/jth.15047) (2020); [Lupus anticoagulant detection in anticoagulated patients. Guidance from the Scientific and…](https://doi.org/10.1111/jth.14846) (2020)
- <sub>`pathol-013`, checked by an AI acting as a specialist</sub>

**Which platelet function test, if any, for lifelong easy bruising?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* no platelet test when the bleeding score is low / platelet aggregation in a specialist lab / flow cytometry or gene panel / stop interfering drugs, then test
- *It depends on:* bleeding score, platelet count and size, von Willebrand results, aspirin-type drugs, family history, sample travel time
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CLSI: platelet function testing by aggregometry
- <sub>`pathol-111`, checked by an AI acting as a specialist</sub>

**Is this prolonged clotting time real, or heparin from the line or an underfilled tube?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* recollect by clean vein draw / neutralize heparin and rerun / report and phone as real
- *It depends on:* heparin flush or infusion, draw site, tube fill and hematocrit, prior clotting times, bleeding, heparin activity level
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CLSI: coagulation specimen collection and handling
- <sub>`pathol-062`, checked by an AI acting as a specialist</sub>

**Report D-dimer with an age-adjusted cutoff in this laboratory?**

- *When:* Diagnose · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* fixed cutoff / age-adjusted cutoff / cutoff set by clinical probability / convert units and recheck before any adjustment
- *It depends on:* assay sensitivity, reporting units, cutoff cleared for the assay, patient's age, clinical probability score, setting
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* CLSI: D-dimer testing; ASH: diagnosis of venous thromboembolism
- *Documents:* [D-dimer Levels for the exclusion of pulmonary embolism: making sense of international…](https://doi.org/10.1016/j.jtha.2023.12.015) (2024); [D-Dimer Reporting and Harmonization: Analysis of College of American Pathologists D-Dimer…](https://doi.org/10.1055/a-2803-3165) (2026)
- <sub>`pathol-112`, checked by an AI acting as a specialist</sub>

**Report special clotting tests when the sample contains a direct oral anticoagulant?**

- *When:* Diagnose · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* remove the drug and retest / report with an interference warning / cancel and resample off the drug / run a test the drug does not affect
- *It depends on:* drug and last dose, test ordered, drug level, kidney function, reason for testing, drug-removal agent in the lab
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADLM: clotting tests on oral anticoagulants
- *Documents:* [ADLM Guidance Document on Coagulation Testing in Patients Using Direct Oral Anticoagulants](https://doi.org/10.1093/jalm/jfaf155) (2025)
- <sub>`pathol-113`, checked by an AI acting as a specialist</sub>

**Which inhibitor test for a patient with hemophilia who takes emicizumab?**

- *When:* Diagnose · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* bovine-based chromogenic inhibitor test / heat-treated sample and modified inhibitor test / send to a hemophilia reference lab
- *It depends on:* emicizumab use, recent factor dose, earlier inhibitor level, poor factor response, bleeding or surgery, bovine-based assay available
- *AI:* ● recommends. Today: early research
- *Guidance to check:* National Bleeding Disorders Foundation: emicizumab; ICSH: factor inhibitor measurement
- *Documents:* [International Council for Standardization in Haematology recommendations for laboratory…](https://doi.org/10.1111/ijlh.14109) (2023)
- <sub>`pathol-114`, checked by an AI acting as a specialist</sub>

**Follow the anti-Xa level or the clotting time when the two disagree on heparin?**

- *When:* Monitor · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* follow anti-Xa / follow clotting time while an oral drug clears / remove the oral drug in the lab and retest / change anticoagulant
- *It depends on:* recent apixaban or rivaroxaban, clotting time before heparin, lupus anticoagulant, factor VIII and inflammation, bilirubin or free hemoglobin, bleeding or new clot
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ISTH: heparin anti-Xa interference
- *Documents:* [How to deal with interference on heparin anti-Xa activity caused by oral factor FXa…](https://doi.org/10.1016/j.jtha.2025.02.026) (2025)
- <sub>`pathol-115`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Colon and gullet biopsies</b> (9)</summary>

**After mismatch repair protein loss, test the tumor for gene silencing or refer for inherited testing?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* BRAF or methylation test / refer for inherited testing now / repeat the stain / paired tumor and blood testing
- *It depends on:* which proteins are lost, tumor site, age, family history, BRAF result, MLH1 methylation
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CAP: mismatch repair and microsatellite instability testing; NCCN: genetic risk in colorectal cancer
- *Documents:* [Mismatch Repair and Microsatellite Instability Testing for Immune Checkpoint Inhibitor…](https://doi.org/10.1200/jco.22.02462) (2023)
- <sub>`pathol-014`, checked by an AI acting as a specialist</sub>

**Order a Helicobacter stain on every stomach biopsy, or only when inflammation suggests it?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* routine slide alone / stain when gastritis is present and no organisms seen / stain every biopsy
- *It depends on:* chronic or active gastritis, organisms on routine slide, acid-blocking drug use, past eradication treatment, ulcer or lymphoma, atrophy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Rodger C. Haggitt Gastrointestinal Pathology Society: Helicobacter stains
- <sub>`pathol-116`, checked by an AI acting as a specialist</sub>

**Rush a cytomegalovirus stain tonight on biopsies from severe steroid-resistant colitis?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* rush the stain and phone the result / routine stain next day / add tissue virus gene test
- *It depends on:* days on steroids, immune drugs, ulcer depth, inclusions on routine slides, transplant or HIV, surgery or rescue drug planned
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACG: ulcerative colitis
- *Documents:* [ACG Clinical Guideline Update: Ulcerative Colitis in Adults](https://doi.org/10.14309/ajg.0000000000003463) (2025)
- <sub>`pathol-117`, checked by an AI acting as a specialist</sub>

**Which specimen should get HER2 testing in advanced stomach or gullet cancer?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* best primary biopsy / metastasis sample / both when results may differ / new biopsy after drug failure
- *It depends on:* tumor amount in each sample, primary or metastasis, uneven staining, past HER2-targeted drug, sample type, new biopsy feasible
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CAP/ASCP: HER2 testing in gastroesophageal cancer
- *Documents:* [Human Epidermal Growth Factor Receptor 2 Testing and Clinical Decision-Making in…](https://doi.org/10.5858/arpa.2026-0019-cp) (2026)
- <sub>`pathol-118`, checked by an AI acting as a specialist</sub>

**Which drug-target tests come first for advanced stomach cancer when the biopsy is small?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* HER2, mismatch repair, PD-L1 and claudin 18.2 stains in one round / HER2 and mismatch repair first, others if tissue remains / new biopsy before testing
- *It depends on:* tumor tissue left, targets already tested, cell type, treatment start date, another biopsy possible, blood gene test available
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: gastric cancer; CAP/ASCP: HER2 testing in gastroesophageal cancer
- <sub>`pathol-274`, draft</sub>

**Call a small serrated colon polyp hyperplastic, or cut deeper for a sessile serrated lesion?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* report as hyperplastic / report as sessile serrated lesion / cut deeper levels first / second pathologist for possible dysplasia
- *It depends on:* polyp size, right or left colon, crypt base shape, orientation of the tissue, dysplasia, number of serrated polyps
- *AI:* ● recommends. Today: early research
- *Guidance to check:* US Multi-Society Task Force: polyp surveillance
- <sub>`pathol-119`, checked by an AI acting as a specialist</sub>

**Get a second pathologist's opinion before reporting dysplasia in Barrett's esophagus?**

- *When:* Diagnose · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* report now / p53 stain / expert gastrointestinal pathologist first / repeat biopsy after acid control
- *It depends on:* grade suspected, active inflammation, surface involvement, visible lesion, p53 stain, planned ablation
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACG: Barrett's esophagus; AGA: Barrett's esophagus
- *Documents:* [AGA Clinical Practice Guideline on Surveillance of Barrett's Esophagus](https://doi.org/10.1053/j.gastro.2025.09.012) (2025)
- <sub>`pathol-015`, checked by an AI acting as a specialist</sub>

**Report dysplasia in a colitis patient's biopsy now, or get a second pathologist first?**

- *When:* Diagnose · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* second gastrointestinal pathologist first / report as indefinite and advise repeat after healing / p53 stain, then decide / report now
- *It depends on:* suspected grade, active inflammation, visible lesion or random sample, p53 stain, bile duct disease, colectomy being considered
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACG: ulcerative colitis; AGA: dysplasia in inflammatory bowel disease
- *Documents:* [ACG Clinical Guideline Update: Ulcerative Colitis in Adults](https://doi.org/10.14309/ajg.0000000000003463) (2025)
- <sub>`pathol-120`, checked by an AI acting as a specialist</sub>

**Report this colon polyp cancer as high risk for spread, or confirm true invasion first?**

- *When:* Diagnose · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* report with every risk feature / cut deeper levels and vessel stains / second gastrointestinal pathologist before sign-out
- *It depends on:* distance to the margin, tumor grade, vessel invasion, tumor budding, invasion depth, removed whole or in pieces
- *AI:* ● recommends. Today: early research
- *Guidance to check:* US Multi-Society Task Force: malignant colorectal polyps; CAP: colon and rectum polypectomy protocol
- *Documents:* [Endoscopic Recognition and Management Strategies for Malignant Colorectal Polyps:…](https://doi.org/10.1053/j.gastro.2020.08.050) (2020)
- <sub>`pathol-121`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Compatibility testing</b> (18)</summary>

**Which blood request should a lone night technologist do first?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Do it now / Release emergency blood and test next / Put it after the urgent ones / Call in a second technologist
- *It depends on:* active bleeding, uncrossmatched blood already sent, antibody known, surgery start time, newborn, sample in date
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AABB: transfusion service standards
- <sub>`pathol-316`, draft</sub>

**Draw a new blood bank sample just before surgery, or accept the one from the clinic visit?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* accept the earlier sample / draw again within three days of surgery / draw on the morning of surgery and hold the start for results
- *It depends on:* transfused or pregnant in the last three months, how sure that history is, antibody screen, sample age, surgery date, expected blood loss
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AABB: standards for blood banks
- *Documents:* [PROPOSED Standards for Blood Banks and Transfusion Services, 35th Edition](https://www.aabb.org/docs/default-source/default-document-library/standards/proposed-35th-edition-of-standards-for-blood-banks-and-transfusion-services.pdf?sfvrsn=d63e17a_5) (2025)
- <sub>`pathol-122`, checked by an AI acting as a specialist</sub>

**Release red cells by computer crossmatch, or mix the bloods in a tube first?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* computer crossmatch / rapid tube crossmatch / full antiglobulin crossmatch
- *It depends on:* current antibody screen, any past antibody, two agreeing blood group results, how the patient was identified at the draw, validated computer system, urgency
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AABB: standards for blood banks; CAP: transfusion medicine accreditation
- *Documents:* [PROPOSED Standards for Blood Banks and Transfusion Services, 35th Edition](https://www.aabb.org/docs/default-source/default-document-library/standards/proposed-35th-edition-of-standards-for-blood-banks-and-transfusion-services.pdf?sfvrsn=d63e17a_5) (2025); [New protections in checklist for patients, donors, and blood](https://www.captodayonline.com/new-protections-in-checklist-for-patients-donors-and-blood/) (2026)
- <sub>`pathol-123`, checked by an AI acting as a specialist</sub>

**Remove test interference, or match by extended typing, for a patient on a CD38 antibody drug?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* treat test cells to remove interference / use extended blood group typing / issue emergency units with director approval
- *It depends on:* drug and last dose, tests done before the drug, blood group genotype, recent transfusion, urgency, hemoglobin
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AABB: anti-CD38 interference in compatibility testing
- <sub>`pathol-016`, checked by an AI acting as a specialist</sub>

**Test more before a newborn gets red cells that are not group O?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* give group O red cells without more tests / check for mother's anti-A and anti-B, then give baby's group / crossmatch antigen-negative blood against mother's plasma
- *It depends on:* baby's and mother's blood groups, mother's red cell antibodies, baby's direct antiglobulin test, birth weight, small or exchange transfusion
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AABB: standards for blood banks
- *Documents:* [PROPOSED Standards for Blood Banks and Transfusion Services, 35th Edition](https://www.aabb.org/docs/default-source/default-document-library/standards/proposed-35th-edition-of-standards-for-blood-banks-and-transfusion-services.pdf?sfvrsn=d63e17a_5) (2025)
- <sub>`pathol-124`, checked by an AI acting as a specialist</sub>

**Is transfusion likely enough during surgery to order blood group testing and a crossmatch beforehand?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* no blood bank sample / blood group and antibody screen only / screen plus crossmatched units ready
- *It depends on:* planned operation and its usual transfusion rate, hemoglobin before surgery, platelet count and clotting tests, blood thinner use, known red cell antibody, sickle cell disease or recent transfusion
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ASA: perioperative blood management; AABB: standards for blood banks
- *Documents:* [Multicenter Validation of a Machine Learning Model for Surgical Transfusion Risk at 45 US…](https://doi.org/10.1001/jamanetworkopen.2025.17760) (2025)
- <sub>`pathol-253`, draft</sub>

**Delay surgery when a new antibody is found and matched blood is not ready?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* delay until matched units arrive / proceed with matched units en route / proceed with cell salvage and medical director release
- *It depends on:* surgery urgency, expected blood loss, antibody identity, chance of matching donors, hemoglobin, cell salvage option
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AABB: standards for blood banks
- *Documents:* [PROPOSED Standards for Blood Banks and Transfusion Services, 35th Edition](https://www.aabb.org/docs/default-source/default-document-library/standards/proposed-35th-edition-of-standards-for-blood-banks-and-transfusion-services.pdf?sfvrsn=d63e17a_5) (2025)
- <sub>`pathol-017`, checked by an AI acting as a specialist</sub>

**Use frozen rare units, relatives or poorly matched blood when an antibody excludes almost every donor?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* units from a rare donor program / test and collect from siblings / least incompatible units with close watch / delay transfusion with iron and erythropoietin
- *It depends on:* antibody and how much harm it does, hemoglobin and symptoms, surgery date, siblings' types, rare donor search result, iron stores
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AABB: standards for blood banks
- <sub>`pathol-125`, checked by an AI acting as a specialist</sub>

**Call the transfusion doctor tonight about this request, or follow standing policy?**

- *When:* Choose treatment · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Issue under the standing policy / Call the transfusion doctor now / Call the ward to clarify first
- *It depends on:* request outside policy, urgency, antibody or mismatch, stock level, past reaction, ward doctor insists
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AABB: transfusion service standards
- <sub>`pathol-317`, draft</sub>

**Give Rh-positive red cells to a bleeding Rh-negative girl or woman who could become pregnant?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Rh-negative red cells / Rh-positive red cells / switch to Rh-positive after set number of units
- *It depends on:* age and pregnancy, prior anti-D, bleeding rate, Rh-negative stock, expected units, Rh immune globulin option
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AABB: group O Rh-negative red cell use; AABB: standards for blood banks
- *Documents:* [Association Bulletins (active list)](https://www.aabb.org/news-resources/resources/association-bulletins) (2026); [Choosing Wisely: Five Things Physicians and Patients Should Question](https://www.aabb.org/pbm/Documents/Choosing-Wisely-Five-Things-Physicians-and-Patients-Should-Question.PDF); [Use of Low-Titer O-Positive Whole Blood in Female Trauma Patients: A Literature Review,…](https://doi.org/10.1097/xcs.0000000000000906) (2024)
- <sub>`pathol-019`, checked by an AI acting as a specialist</sub>

**Give Rh-positive red cells to a patient whose D type is weak or partial?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Rh-positive red cells / Rh-negative red cells until the gene result / Rh-negative red cells for good
- *It depends on:* RHD gene result, chance of future pregnancy, earlier anti-D, urgency, Rh-negative stock, units expected
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AABB: RHD genotyping
- *Documents:* [Obstetric and Newborn Weak D-Phenotype RBC Testing and Rh Immune Globulin Management…](https://doi.org/10.5858/arpa.2021-0250-cp) (2023)
- <sub>`pathol-126`, checked by an AI acting as a specialist</sub>

**How far to match red cells beyond ABO and D in sickle cell disease?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* match C, E and K / extend to Duffy, Kidd and S / Rh gene-matched donors / ABO and D only when life is at risk
- *It depends on:* antibodies now and in the past, red cell gene typing, Rh gene variants, urgency, donor supply, number of transfusions planned
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASH: transfusion support in sickle cell disease
- *Documents:* [American Society of Hematology 2020 guidelines for sickle cell disease: transfusion support](https://doi.org/10.1182/bloodadvances.2019001143) (2020)
- <sub>`pathol-127`, checked by an AI acting as a specialist</sub>

**Issue only group O red cells while an unexplained blood group mismatch is sorted out?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* group O red cells now while testing goes on / recollect and repeat typing before issue / wait for extra tests or gene typing
- *It depends on:* bleeding and hemoglobin, cell and serum typing reactions, recent transfusion or stem cell transplant, second sample result, abnormal protein or cold antibody, age
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AABB: standards for blood banks
- *Documents:* [PROPOSED Standards for Blood Banks and Transfusion Services, 35th Edition](https://www.aabb.org/docs/default-source/default-document-library/standards/proposed-35th-edition-of-standards-for-blood-banks-and-transfusion-services.pdf?sfvrsn=d63e17a_5) (2025)
- <sub>`pathol-128`, checked by an AI acting as a specialist</sub>

**Release best-matched red cells for a patient with a warm autoantibody, or wait for the reference lab?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* release type-matched units now with director approval / wait for reference lab workup / hold transfusion, treat hemolysis and recheck hemoglobin in hours
- *It depends on:* hemoglobin and symptoms, heart strain or confusion, recent transfusion or pregnancy, underlying antibodies excluded, red cell genotype, reference lab turnaround
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AABB: standards for blood banks
- *Documents:* [PROPOSED Standards for Blood Banks and Transfusion Services, 35th Edition](https://www.aabb.org/docs/default-source/default-document-library/standards/proposed-35th-edition-of-standards-for-blood-banks-and-transfusion-services.pdf?sfvrsn=d63e17a_5) (2025)
- <sub>`pathol-020`, checked by an AI acting as a specialist</sub>

**Release uncrossmatched red cells now, or wait for crossmatched blood?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* uncrossmatched group O red cells / low-titer group O whole blood / uncrossmatched group-specific / wait for crossmatched
- *It depends on:* blood pressure and bleeding rate, blood group on file, prior antibodies, sex and age, time to crossmatch, group O stock
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AABB: standards for blood banks; ACS: massive transfusion in trauma
- *Documents:* [PROPOSED Standards for Blood Banks and Transfusion Services, 35th Edition](https://www.aabb.org/docs/default-source/default-document-library/standards/proposed-35th-edition-of-standards-for-blood-banks-and-transfusion-services.pdf?sfvrsn=d63e17a_5) (2025)
- <sub>`pathol-018`, checked by an AI acting as a specialist</sub>

**Release untested blood in massive bleeding when the patient has a known red cell antibody?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* unmatched units now, antigen-negative units once ready / quickly screened antigen-negative units first / hold for fully matched units while bleeding is controlled
- *It depends on:* bleeding rate, which antibody, past hemolytic reaction, matched units on the shelf, time to test more units, total units expected
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AABB: standards for blood banks
- *Documents:* [PROPOSED Standards for Blood Banks and Transfusion Services, 35th Edition](https://www.aabb.org/docs/default-source/default-document-library/standards/proposed-35th-edition-of-standards-for-blood-banks-and-transfusion-services.pdf?sfvrsn=d63e17a_5) (2025)
- <sub>`pathol-129`, checked by an AI acting as a specialist</sub>

**Which blood group to issue after a stem cell transplant from a donor of another group?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* group O red cells with plasma and platelets that suit both groups / change to donor's group once typing settles / keep recipient's group before the graft arrives
- *It depends on:* donor and recipient groups, days since transplant, current cell and serum typing, direct antiglobulin test, transfusion need, component ordered
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AABB: standards for blood banks
- <sub>`pathol-130`, checked by an AI acting as a specialist</sub>

**Keep repeating antibody strength tests in this pregnancy, or refer for fetal monitoring now?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* repeat titer on schedule / refer for fetal artery Doppler now / type the father or fetus first
- *It depends on:* which antibody, especially anti-Kell, titer and lab's critical level, gestational age, earlier affected baby, father's antigen type, fetal gene test
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: alloimmunization in pregnancy; SOGC: prevention of RhD alloimmunization
- *Documents:* [Guideline No. 448: Prevention of Rh D Alloimmunization](https://doi.org/10.1016/j.jogc.2024.102449) (2024); [National Consensus Statements for the Prevention of Maternal Rhesus D Alloimmunization and…](https://doi.org/10.1016/j.jogc.2025.103113) (2025); [ACOG Clinical Practice Update: Paternal and Fetal Genotyping in the Management of…](https://doi.org/10.1097/aog.0000000000005630) (2024)
- <sub>`pathol-131`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Crescents on kidney biopsy</b> (3)</summary>

**Which added test when kidney immunofluorescence shows only C3 or does not match the slides?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* repeat stain on enzyme-treated fixed tissue / electron microscopy / both / complement blood and gene tests
- *It depends on:* C3 with little antibody, blood monoclonal protein, recent infection, complement levels, age, frozen tissue left
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Renal Pathology Society: monoclonal protein kidney lesions; KDIGO: glomerular diseases
- *Documents:* [Mayo Clinic/Renal Pathology Society Consensus Report on Pathologic Classification, Diagnosis,…](https://doi.org/10.1681/asn.2015060612) (2016); [Renal Pathology Society/International Kidney and Monoclonal Gammopathy Research Group…](https://doi.org/10.1016/j.kint.2025.04.007) (2025)
- <sub>`pathol-132`, checked by an AI acting as a specialist</sub>

**Accept a kidney biopsy with few glomeruli, or ask for another?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* report with a sampling warning / cut deeper and use all leftover tissue / advise repeat biopsy
- *It depends on:* number of glomeruli, suspected disease, crescents or scars seen, tissue left for other tests, bleeding risk, creatinine trend
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Renal Pathology Society: kidney biopsy reporting
- *Documents:* [Mayo Clinic/Renal Pathology Society Consensus Report on Pathologic Classification, Diagnosis,…](https://doi.org/10.1681/asn.2015060612) (2016)
- <sub>`pathol-133`, checked by an AI acting as a specialist</sub>

**Phone crescents on a kidney biopsy tonight, before special stains are finished?**

- *When:* Diagnose · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* phone the kidney doctor now and ask for urgent antibody tests / rush immunofluorescence within hours, then phone / phone now and discuss treating before results
- *It depends on:* percent of glomeruli with crescents, creatinine rise, dead tissue, antibody blood tests, lung bleeding, immunofluorescence pattern
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* KDIGO: ANCA-associated vasculitis; ASFA: therapeutic apheresis
- <sub>`pathol-021`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Culture samples</b> (4)</summary>

**Accept blood culture bottles that hold too little blood?**

- *When:* Choose tests · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Process it and report the low volume / Process it and ask for another set / Call the ward to redraw before antibiotics
- *It depends on:* volume in each bottle, number of sets, child or adult, antibiotics already given, hard draw, patient very sick
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CLSI: blood culture standard; IDSA/ASM: microbiology laboratory guide
- *Documents:* [Guide to Utilization of the Microbiology Laboratory for Diagnosis of Infectious Diseases: 2024…](https://doi.org/10.1093/cid/ciae104) (2024)
- <sub>`pathol-298`, draft</sub>

**Culture a wound swab when tissue or fluid would be better?**

- *When:* Choose tests · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Ask for tissue or fluid first / Process the swab with a comment / Hold the swab and call the surgeon
- *It depends on:* wound depth, surgery done or planned, antibiotics started, swab type, repeat sample possible, bone or joint involved
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA/ASM: microbiology laboratory guide
- *Documents:* [Guide to Utilization of the Microbiology Laboratory for Diagnosis of Infectious Diseases: 2024…](https://doi.org/10.1093/cid/ciae104) (2024)
- <sub>`pathol-299`, draft</sub>

**How fully to name and test bacteria in a mixed wound culture?**

- *When:* Diagnose · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Report as mixed growth / Name and test the main species only / Work up every species
- *It depends on:* body site, number of organism types, white cells on the stain, known dangerous species, immune state, surgical or surface sample
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA/ASM: microbiology laboratory guide
- <sub>`pathol-300`, draft</sub>

**Hold this culture longer than usual before calling it negative?**

- *When:* Diagnose · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Finish at the usual time / Hold for an extended time / Add special media or a gene test
- *It depends on:* body site, implant present, slow-growing germ suspected, antibiotics before sampling, travel or animal contact, doctor's request
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA/ASM: microbiology laboratory guide
- <sub>`pathol-301`, draft</sub>

</details>

<details>
<summary><b>Dangerous organisms in the lab</b> (5)</summary>

**Which lab staff need preventive antibiotics after Brucella was handled on the open bench?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* antibiotics plus symptom and blood test monitoring / monitoring only / no action after risk review
- *It depends on:* who handled the culture, distance from the bench, splash or aerosol, days since exposure, pregnancy or weak immunity, vaccine strain or not
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: laboratory exposure to Brucella
- *Documents:* [Laboratory Risks for Brucellosis](https://www.cdc.gov/brucellosis/hcp/laboratory-risks)
- <sub>`pathol-134`, checked by an AI acting as a specialist</sub>

**Stop bench work and send this slow-growing culture to the public health lab?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* stop and call the public health lab / move to safety cabinet and rule out / expert review of plates before any more handling
- *It depends on:* Gram stain, growth on each plate, travel or animal contact, failed machine identification, staff exposure, sample source
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: Laboratory Response Network; ASM: sentinel laboratory guidelines
- <sub>`pathol-022`, checked by an AI acting as a specialist</sub>

**Where to run routine blood tests for a patient with suspected Ebola or similar fever?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* main lab with added protection after a risk review / bedside analyzers in the isolation area / transfer to a special center with only urgent tests first
- *It depends on:* travel and exposure risk, how ill, malaria test needed, bedside analyzers available, staff trained in protective gear, transfer time
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: viral hemorrhagic fever laboratory testing; APHL: biosafety
- *Documents:* [Guidance on Performing Routine Diagnostic Testing for Patients with Suspected VHFs or Other…](https://cdc.gov/viral-hemorrhagic-fevers/php/laboratories/guidance-on-performing-routine-diagnostic-testing-for-patients-with-suspected-vhfs-or-other.html)
- <sub>`pathol-135`, checked by an AI acting as a specialist</sub>

**Repeat malaria testing after a first negative smear in a feverish traveler?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* repeat smears every 12 to 24 hours / rapid antigen test now plus repeat smears / gene test plus repeat smears / treat now while repeat smears run
- *It depends on:* travel area and dates, preventive drugs taken, platelet count, who read the smear, confusion or organ failure, pregnancy or child
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: malaria diagnosis; IDSA/ASM: use of the microbiology laboratory
- *Documents:* [Guide to Utilization of the Microbiology Laboratory for Diagnosis of Infectious Diseases: 2024…](https://doi.org/10.1093/cid/ciae104) (2024)
- <sub>`pathol-023`, checked by an AI acting as a specialist</sub>

**Which test confirms Candida auris when the analyzer names a look-alike yeast?**

- *When:* Diagnose · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* mass spectrometry identification / public health lab confirmation / warn infection control now and confirm meanwhile
- *It depends on:* name the analyzer gave, blood or skin sample, stay in a high-risk facility, fluconazole or echinocandin resistance, mass spectrometry library, other cases on the ward
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: Candida auris laboratory guidance
- *Documents:* [Laboratory Information for C. auris](https://www.cdc.gov/candida-auris/hcp/laboratories/)
- <sub>`pathol-136`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Drug levels and toxicology testing</b> (3)</summary>

**Run a drug test when results may go to court but no chain of custody was kept?**

- *When:* Triage · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* run as a clinical test marked not for legal use / recollect with full chain of custody / decline and refer to a forensic lab
- *It depends on:* who asked and why, medical need tonight, consent, state law, sample already discarded or not, custody or employment at stake
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* CAP: forensic drug testing accreditation; SAMHSA: workplace drug testing
- <sub>`pathol-137`, checked by an AI acting as a specialist</sub>

**Phone possible antifreeze poisoning when bedside lactate is far higher than the main lab lactate?**

- *When:* Diagnose · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* phone the doctor and poison center now and send an ethylene glycol level / rerun both lactates first / work out the osmolal gap on the same sample, then phone
- *It depends on:* size of the lactate gap, anion gap acidosis, osmolal gap, time since ingestion, kidney injury or urine crystals, ethanol level
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AACT: ethylene glycol poisoning
- <sub>`pathol-138`, checked by an AI acting as a specialist</sub>

**Which check for a tacrolimus or cyclosporine level that does not fit the patient?**

- *When:* Monitor · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* recollect from a different vein at trough / rerun by mass spectrometry / report and phone as real / compare with the previous lab's method
- *It depends on:* time since last dose, drawn from the infusion line, low hematocrit, new interacting drug, tremor or kidney injury, method used before
- *AI:* ● recommends. Today: early research
- *Guidance to check:* KDIGO: care of kidney transplant recipients
- *Documents:* [Therapeutic Drug Monitoring of Tacrolimus-Personalized Therapy: Second Consensus Report](https://doi.org/10.1097/ftd.0000000000000640) (2019)
- <sub>`pathol-139`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>False or misleading results</b> (11)</summary>

**Test for large inactive prolactin before reporting a raised prolactin?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* test every raised sample automatically / test only when symptoms do not fit / report without testing
- *It depends on:* menstrual, breast milk or sexual symptoms, prolactin level, dopamine-blocking drugs, pregnancy, pituitary scan done, assay's sensitivity to large prolactin
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Endocrine Society: hyperprolactinemia; Pituitary Society: prolactin-secreting adenomas
- *Documents:* [Diagnosis and management of prolactin-secreting pituitary adenomas: a Pituitary Society…](https://doi.org/10.1038/s41574-023-00886-5) (2023)
- <sub>`pathol-140`, checked by an AI acting as a specialist</sub>

**Act on a high potassium from a hemolyzed sample, or recollect first?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* phone result with warning and recollect / whole blood sample now with a hemolysis check / treat while recollecting
- *It depends on:* hemolysis index, potassium level, ECG, kidney function, true red cell breakdown suspected, very high platelet or white cell count
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CLSI: hemolysis, icterus and lipemia interference
- <sub>`pathol-024`, checked by an AI acting as a specialist</sub>

**Cancel these blood results because intravenous fluid diluted the sample?**

- *When:* Diagnose · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* release results / hold and recollect from the other arm / release with a warning
- *It depends on:* sodium, chloride and glucose shift, calcium and protein fall, prior values, draw site, fluid running
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* CLSI: blood collection; CLSI: delta checks
- <sub>`pathol-026`, checked by an AI acting as a specialist</sub>

**Dilute and rerun a surprisingly normal prolactin or tumor marker when the tumor is large?**

- *When:* Diagnose · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* dilute and rerun before reporting / report as measured with a comment / send to a lab using a different assay
- *It depends on:* tumor size on scan, assay's upper limit, one-step assay design, symptoms, earlier results, surgery planned on the result
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Endocrine Society: hyperprolactinemia; CLSI: immunoassay interference
- *Documents:* [Diagnosis and management of prolactin-secreting pituitary adenomas: a Pituitary Society…](https://doi.org/10.1038/s41574-023-00886-5) (2023)
- <sub>`pathol-141`, checked by an AI acting as a specialist</sub>

**Is a raised troponin that does not fit the patient a false result?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* treat as real and repeat in hours / run on a different assay / test for interference by dilution or blocking
- *It depends on:* symptoms and ECG, change over hours, result on a second assay, kidney function, muscle disease, high-dose biotin or antibody interference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: chest pain; CLSI: immunoassay interference
- <sub>`pathol-025`, checked by an AI acting as a specialist</sub>

**Is this low sodium real, or caused by very high fat or protein in the sample?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* phone now and rerun undiluted on a blood gas analyzer / rerun undiluted before reporting / report with measured osmolality and a warning
- *It depends on:* cloudy sample or triglyceride level, total protein or myeloma, measured osmolality, glucose, confusion or seizure, direct or diluted test method
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CLSI: hemolysis, icterus and lipemia interference
- <sub>`pathol-142`, checked by an AI acting as a specialist</sub>

**Is this very low glucose real, or used up by blood cells before the sample was spun?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* phone as critical and ask for a bedside glucose now / cancel and recollect in a fast-acting preservative tube / report with a delay warning
- *It depends on:* time from draw to spinning, tube additive, white cell count, symptoms, insulin or sulfonylurea use, bedside glucose
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ADLM: laboratory testing in diabetes; CLSI: blood specimen handling
- <sub>`pathol-143`, checked by an AI acting as a specialist</sub>

**Look for antibody interference before surgery is planned on an unexpectedly high hormone result?**

- *When:* Diagnose · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* rerun on a different platform or by mass spectrometry / add blocking agent and dilution series / report as real and proceed
- *It depends on:* symptoms and scans that do not fit, result on another assay, antibody or animal protein exposure, rheumatoid factor, biotin use, planned operation
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CLSI: immunoassay interference
- <sub>`pathol-144`, checked by an AI acting as a specialist</sub>

**Trust a bedside glucose meter result in a patient in shock?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* central lab or blood gas glucose / arterial sample on meter / treat low reading while confirming
- *It depends on:* blood pressure and vasopressors, hematocrit, high-dose vitamin C, swelling, insulin drip, sample site
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: blood glucose meters in hospitals
- <sub>`pathol-027`, checked by an AI acting as a specialist</sub>

**Which hemoglobin should guide transfusion when bedside and main lab results disagree?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* recollect and rerun both from one well-mixed sample / act on the bedside value while rechecking / wait for the main lab result
- *It depends on:* active bleeding, low protein or heavy fluids, sample mixing and clots, line draw, time between samples, prior hemoglobin
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CLSI: point-of-care testing; ADLM: management of point-of-care testing
- <sub>`pathol-145`, checked by an AI acting as a specialist</sub>

**Which next test for a low positive pregnancy hormone that neither rises nor falls?**

- *When:* Diagnose · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* urine test plus a second blood assay / pituitary hormone test for a menopausal source / ultrasound and same-day gynecology review / repeat in two days with return advice
- *It depends on:* chance of pregnancy, pain or bleeding, change over two days, age and menopause, kidney failure, chemotherapy or surgery waiting
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: tubal ectopic pregnancy; CLSI: immunoassay interference
- <sub>`pathol-146`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Frozen section</b> (7)</summary>

**Do the requested frozen section, or advise against it because it may ruin the sample?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* do the frozen section / call the surgeon and advise permanent sections / touch slides instead / ask for a second sample
- *It depends on:* will the answer change surgery, lesion size, pigmented or fatty tissue, infection risk, other tissue available, anesthesia time
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`pathol-147`, checked by an AI acting as a specialist</sub>

**Freeze this lymph node for an answer now, or save it fresh for lymphoma tests?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* touch slides only, then divide fresh and fixed tissue / freeze a small part / fix it all / send part for culture
- *It depends on:* node size, lymphoma or metastasis suspected, surgeon's decision tonight, infection suspected, tissue for culture, fixative ready
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCP/CAP: lymphoma workup; CAP: interpretive diagnostic error reduction
- *Documents:* [Laboratory Workup of Lymphoma in Adults (guideline announcement)](https://www.businesswire.com/news/home/20201111005041/en/CAP-and-ASCP-Announce-Laboratory-Workup-of-Lymphoma-in-Adults-Guideline) (2020); [Interpretive Diagnostic Error Reduction: Guideline Update from the College of American…](https://doi.org/10.5858/arpa.2026-0016-cp) (2026)
- <sub>`pathol-148`, checked by an AI acting as a specialist</sub>

**Are ganglion cells present at this level of an infant's bowel during Hirschsprung surgery?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* report normal level / ask for a higher biopsy / defer and advise a stoma
- *It depends on:* biopsy level and depth, ganglion cells, nerve thickness, infant age, earlier rectal biopsy, full-circumference sample
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* APSA: Hirschsprung disease
- <sub>`pathol-029`, checked by an AI acting as a specialist</sub>

**Ask for more margin when the frozen edge of a pancreas or throat cancer is uncertain?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* report clear / ask for more tissue / report as uncertain and wait for permanent slides / second pathologist now
- *It depends on:* severity of the change, drying or burn artifact, past radiation, tissue still removable, harm of wider surgery, second reader
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CAP: interpretive diagnostic error reduction; CAP: pancreas cancer protocol
- *Documents:* [Interpretive Diagnostic Error Reduction: Guideline Update from the College of American…](https://doi.org/10.5858/arpa.2026-0016-cp) (2026)
- <sub>`pathol-149`, checked by an AI acting as a specialist</sub>

**Call cancer on frozen section when removing the organ depends on it, or defer to permanent sections?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* report cancer now / ask for more tissue / defer to permanent sections / get a second pathologist now
- *It depends on:* confidence of diagnosis, freezing artifact, tissue amount, imaging and prior biopsy, harm of a second operation, second pathologist available
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CAP: cancer protocols; CAP: interpretive diagnostic error reduction
- *Documents:* [Interpretive Diagnostic Error Reduction: Guideline Update from the College of American…](https://doi.org/10.5858/arpa.2026-0016-cp) (2026)
- <sub>`pathol-028`, checked by an AI acting as a specialist</sub>

**Report invasive mold on frozen section from the sinuses before culture confirms it?**

- *When:* Diagnose · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* phone the surgeon now as invasive mold and send rapid stain and culture / phone as suspicious while a rapid fungal stain runs / ask for deeper tissue during the operation
- *It depends on:* neutrophil count, diabetes or ketoacidosis, transplant, vessel invasion, hyphae width and branching, dead tissue
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: aspergillosis
- <sub>`pathol-030`, checked by an AI acting as a specialist</sub>

**Phone the surgeon today when permanent slides disagree with the frozen section?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* phone today, then report / second pathologist within the day, then phone / report with a comment for minor differences
- *It depends on:* size of the change, cancer missed or overcalled, further surgery planned, patient still in hospital, second reader's view, sampling or reading cause
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CAP: interpretive diagnostic error reduction
- *Documents:* [Interpretive Diagnostic Error Reduction: Guideline Update from the College of American…](https://doi.org/10.5858/arpa.2026-0016-cp) (2026)
- <sub>`pathol-150`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Gene test operation in the lab</b> (4)</summary>

**Report this tumor gene change as a drug target, as uncertain, or leave it out?**

- *When:* Diagnose · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* report as actionable with evidence level / report as uncertain / leave out as harmless / refer to a molecular tumor board
- *It depends on:* cancer type, approved drug for this change, evidence in other cancers, frequency in healthy people, share of DNA carrying it, blood cell mutation possible
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AMP/ASCO/CAP: tumor sequence variant reporting
- *Documents:* [Standards and Guidelines for the Interpretation and Reporting of Sequence Variants in Cancer:…](https://doi.org/10.1016/j.jmoldx.2016.10.002) (2017)
- <sub>`pathol-151`, checked by an AI acting as a specialist</sub>

**Which step when tumor content is too low to trust a negative gene test?**

- *When:* Diagnose · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* select tumor-rich areas and rerun / blood gene test / repeat biopsy / report with a limited-sensitivity warning
- *It depends on:* tumor cell percent, assay's detection limit, more tissue in the block, treatment urgency, cancer stage, blood sample available
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AMP/CAP: validation of cancer sequencing panels; CAP: tissue for molecular testing
- <sub>`pathol-152`, checked by an AI acting as a specialist</sub>

**Contact past patients when the meaning of their gene variant changes?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* amend the report and call the ordering doctor / contact the patient through genetics / note the change and wait for the next request
- *It depends on:* direction of the change, surgery or screening already done, time since report, relatives tested, ordering doctor reachable, consent to recontact
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* ACMG: recontacting patients after revised results; CCMG: recontact after reinterpretation
- *Documents:* [Canadian College of Medical Geneticists: clinical practice advisory document - responsibility…](https://doi.org/10.1136/jmg-2024-110330) (2024)
- <sub>`pathol-153`, checked by an AI acting as a specialist</sub>

**Refer for inherited testing when a tumor gene test shows a possibly inherited change?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* add a comment and refer for confirmation / confirm on blood or saliva first / ask the oncologist about consent before reporting
- *It depends on:* gene involved, share of DNA carrying it, matched normal sample tested, age and cancer type, family history, patient's consent
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACMG: germline findings in tumor testing; ASCO: germline testing in cancer
- *Documents:* [Points to consider for reporting of germline variation in patients undergoing tumor testing: a…](https://doi.org/10.1038/s41436-020-0783-8) (2020)
- <sub>`pathol-154`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Granulocyte transfusion</b> (1)</summary>

**Arrange donor white cell transfusions for a life-threatening infection with no neutrophils?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* antimicrobials and growth factor alone / daily donor white cells with a stop date / transfer to a center that can collect them
- *It depends on:* days until marrow recovery, infection proven and failing drugs, HLA antibodies, lung function, donor and collection center available, transplant planned
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AABB: circular of information for blood components
- *Documents:* [Circular of Information for the Use of Human Blood and Blood Components](https://www.aabb.org/docs/default-source/default-document-library/resources/circular-of-information-watermark.pdf?sfvrsn=7f5d28ab_5)
- <sub>`pathol-267`, draft</sub>

</details>

<details>
<summary><b>Gynecologic surgical specimens</b> (8)</summary>

**Add a p57 stain or genotyping when miscarriage tissue might be a molar pregnancy?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* p57 stain alone / p57 plus genotyping / genotyping or chromosome test directly / report uncertain and advise hormone follow-up
- *It depends on:* swollen villi, fetal parts, ultrasound and hormone level, gestational age, donor egg, past molar pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SOGC: gestational trophoblastic disease; SGO: gestational trophoblastic disease
- *Documents:* [Guideline No. 408: Management of Gestational Trophoblastic Diseases](https://doi.org/10.1016/j.jogc.2020.03.001) (2021); [Epidemiology, diagnosis, and treatment of gestational trophoblastic disease: A Society of…](https://www.sgo.org/news/gynecologic-oncology-publishes-acog-endorsed-evidence-based-review-on-gtd/) (2021)
- <sub>`pathol-155`, checked by an AI acting as a specialist</sub>

**Examine this placenta fully, or store it for a few days and discard?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* full examination / store and examine if the baby becomes ill / discard after a recorded look
- *It depends on:* stillbirth or sick newborn, preterm birth, growth restriction, infection signs, severe preeclampsia, visible abnormality
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CAP: placenta examination
- <sub>`pathol-156`, checked by an AI acting as a specialist</sub>

**Which tumor tests, and in what order, for a new endometrial cancer biopsy?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* mismatch repair, p53 and POLE together / the two stains first, POLE when it changes treatment / wait for the hysterectomy specimen
- *It depends on:* cell type and grade, tissue amount, POLE sequencing access, stage on imaging, fertility-sparing plan, family cancers
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SGO: endometrial cancer; ASCO/CAP: mismatch repair testing
- *Documents:* [Mismatch Repair and Microsatellite Instability Testing for Immune Checkpoint Inhibitor…](https://doi.org/10.1200/jco.22.02462) (2023); [FIGO staging of endometrial cancer: 2023](https://doi.org/10.1002/ijgo.14923) (2023); [Endometrial cancer: A Society of Gynecologic Oncology evidence-based review and…](https://doi.org/10.1016/j.ygyno.2026.04.004) (2026)
- <sub>`pathol-157`, checked by an AI acting as a specialist</sub>

**Call a mucinous ovarian tumor a primary, or look for spread from bowel or stomach first?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* report as ovarian primary / add origin stains / advise bowel, stomach and pancreas workup / ask for the appendix to be removed or examined
- *It depends on:* one or both ovaries, tumor size, surface deposits, appendix appearance, stain pattern, past bowel or stomach cancer
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CAP: ovary and fallopian tube protocol; NCCN: ovarian cancer
- <sub>`pathol-158`, checked by an AI acting as a specialist</sub>

**Call this unusual uterine muscle tumor benign, uncertain or cancer, or do more tests first?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* sample more and add FH stain / gene fusion or panel test / expert gynecologic pathologist / report as uncertain and advise follow-up
- *It depends on:* mitoses, dead tissue type, cell atypia, FH stain, age, removed whole or cut up
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CAP: uterine sarcoma protocol; NCCN: uterine sarcoma
- <sub>`pathol-159`, checked by an AI acting as a specialist</sub>

**Call this uterine sampling precancer or low-grade cancer, or ask for more tissue?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* report precancer and refer / report low-grade cancer / second gynecologic pathologist / ask for hysteroscopy with more tissue
- *It depends on:* gland crowding, tissue amount, progestin use, mismatch repair and PTEN stains, age and fertility wish, bleeding
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: endometrial intraepithelial neoplasia; SGO: endometrial cancer
- <sub>`pathol-160`, checked by an AI acting as a specialist</sub>

**What next when a tiny suspicious lesion is found in a removed fallopian tube?**

- *When:* Diagnose · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* expert gynecologic pathologist first / submit all remaining tissue / report and refer for gene counseling and gynecologic oncology
- *It depends on:* p53 and growth stains, BRCA status, tubes and ovaries fully sliced, invasion, washings, age and menopause
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SGO: inherited gynecologic cancer risk; CAP: ovary and fallopian tube protocol
- <sub>`pathol-161`, checked by an AI acting as a specialist</sub>

**Phone the obstetrician about a placenta finding that is likely to recur in the next pregnancy?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* phone and advise specialist review before another pregnancy / state the recurrence risk in the report only / placental pathologist review first
- *It depends on:* lesion type such as histiocytic intervillositis or massive fibrin deposition, lesion severity, stillbirth or growth restriction, earlier losses, autoimmune or clotting disease, plans for another pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CAP: placenta examination; ACOG: management of stillbirth
- *Documents:* [Chronic histiocytic intervillositis (CHI): current treatments and perinatal outcomes, a…](https://doi.org/10.3389/fendo.2022.945543) (2022)
- <sub>`pathol-259`, draft</sub>

</details>

<details>
<summary><b>Heart, kidney and liver tests</b> (5)</summary>

**Which kidney test to trust when jaundice, drugs or unusual muscle mass distort creatinine?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* creatinine by enzymatic method / cystatin C plus creatinine estimate / directly measured kidney filtration / report with a warning only
- *It depends on:* bilirubin and ketones, creatinine method, muscle loss or amputation, steroids or thyroid disease, liver transplant listing, drug near a dosing cutoff
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADLM/NKF: kidney disease equity; ADLM: acute kidney injury testing
- *Documents:* [AACC/NKF Guidance Document on Improving Equity in Chronic Kidney Disease Care](https://doi.org/10.1093/jalm/jfad022) (2023); [AACC Guidance Document on Laboratory Investigation of Acute Kidney Injury](https://doi.org/10.1093/jalm/jfab020) (2021)
- <sub>`pathol-162`, checked by an AI acting as a specialist</sub>

**Act on a high ammonia from a sample that sat warm, was late or was hemolyzed?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* phone now and recollect on ice at once / treat as real while the repeat runs / cancel and recollect
- *It depends on:* minutes from draw to spinning, kept on ice, hemolysis, newborn or adult, confusion or coma, known liver or metabolic disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CLSI: blood specimen handling
- <sub>`pathol-163`, checked by an AI acting as a specialist</sub>

**Which LDL cholesterol result to report when triglycerides are high?**

- *When:* Diagnose · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* calculate with a modern equation / measure LDL directly / rely on non-HDL cholesterol or apolipoprotein B / recollect fasting
- *It depends on:* triglyceride level, fasting state, LDL near a treatment cutoff, rare lipid disorder, direct test available, statin or PCSK9 drug use
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ADLM: lipid measurement and reporting; ACC/AHA: dyslipidemia
- *Documents:* [ADLM Guidance Document on the Measurement and Reporting of Lipids and Lipoproteins](https://doi.org/10.1093/jalm/jfae057) (2024)
- <sub>`pathol-164`, checked by an AI acting as a specialist</sub>

**Which sex's ranges and kidney equation to report for a transgender patient on hormones?**

- *When:* Diagnose · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* report both ranges or both kidney estimates / use the range matching current hormones / add cystatin C and a comment
- *It depends on:* hormone type and months of use, which test, muscle mass, result near a treatment limit, surgery or drug dosing planned, sex on the record
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADLM: gender diversity in laboratory medicine; ADLM/NKF: kidney disease equity
- *Documents:* [AACC/NKF Guidance Document on Improving Equity in Chronic Kidney Disease Care](https://doi.org/10.1093/jalm/jfad022) (2023); [ADLM Guidance Document on Incorporating Gender Diversity in Pathology and Laboratory Medicine](https://doi.org/10.1093/jalm/jfag071) (2026)
- <sub>`pathol-165`, checked by an AI acting as a specialist</sub>

**Add a liver scarring score and automatic second blood test to routine liver results?**

- *When:* Risk and prognosis · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* report routine results only / add the score with a comment / add the score and run a second scarring test when it is raised
- *It depends on:* age, platelet count and liver enzymes, diabetes or obesity, alcohol intake, acute illness at the draw, earlier score or liver scan
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AASLD: metabolic liver disease; AGA: fatty liver noninvasive tests
- *Documents:* [AASLD Practice Guidance on the clinical assessment and management of nonalcoholic fatty liver…](https://doi.org/10.1097/hep.0000000000000323) (2023); [AGA Clinical Practice Update on the Role of Noninvasive Biomarkers in the Evaluation and…](https://doi.org/10.1053/j.gastro.2023.06.013) (2023)
- <sub>`pathol-257`, draft</sub>

</details>

<details>
<summary><b>Hemoglobin and red cell enzyme testing</b> (4)</summary>

**Order an alpha globin gene test when hemoglobin analysis is normal but cells are small?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* alpha gene deletion test / test the partner's blood count first / wider globin sequencing / no more tests with an explanation
- *It depends on:* ferritin, red cell size, ancestry, pregnancy or plans, partner's red cell size, earlier fetal swelling or stillbirth
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: hemoglobinopathy carrier screening
- <sub>`pathol-166`, checked by an AI acting as a specialist</sub>

**Confirm a newborn's abnormal hemoglobin screen by repeat analysis or a gene test?**

- *When:* Diagnose · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* repeat hemoglobin analysis now / globin gene test now / test both parents / refer and start penicillin while results are pending
- *It depends on:* screen pattern, born early or transfused, parents' results, age, family history, access to specialist lab
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: health supervision in sickle cell disease; CDC: newborn hemoglobin screening
- *Documents:* [Health Supervision for Children and Adolescents With Sickle Cell Disease: Clinical Report](https://www.hscsnhealthplan.org/sites/default/files/SCD%20-%20Health%20Supervision%20for%20Children%20%26%20Adolescents%20with%20SCD.pdf) (2024)
- <sub>`pathol-167`, checked by an AI acting as a specialist</sub>

**Release an A1c result that a hemoglobin variant, transfusion or hemolysis may distort?**

- *When:* Diagnose · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* release with a warning comment / run a method the variant does not affect / hold and advise glucose or fructosamine
- *It depends on:* variant peak, assay method, recent transfusion, hemolysis or iron treatment, kidney failure or pregnancy, glucose readings
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADA: laboratory analysis in diabetes
- <sub>`pathol-168`, checked by an AI acting as a specialist</sub>

**Rule out beta thalassemia trait on a normal A2 level when iron is low?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* treat iron lack and repeat / beta globin gene test now / report as no trait found with a caution
- *It depends on:* A2 percent, red cell size and count, ferritin, pregnancy, partner's carrier status, ancestry
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: hemoglobinopathy carrier screening
- <sub>`pathol-169`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>HIV and syphilis serology</b> (8)</summary>

**Add an HIV RNA test to the screen for a person on long-acting injectable prevention drugs?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* antigen and antibody screen alone / screen plus HIV RNA / repeat both in weeks
- *It depends on:* which prevention drug, last injection date, missed or late doses, symptoms of early infection, screen result, prior false-positive RNA
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: HIV preexposure prophylaxis
- <sub>`pathol-063`, checked by an AI acting as a specialist</sub>

**Go straight to hepatitis C RNA, or start with the antibody test?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* antibody with automatic RNA when positive / RNA first / antibody now and RNA again in weeks
- *It depends on:* age in months if exposed at birth, prior cure or past antibody, recent needle exposure, weak immunity or dialysis, raised liver enzymes, enough sample
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: hepatitis C testing; AASLD/IDSA: hepatitis C
- *Documents:* [CDC Recommendations for Hepatitis C Testing Among Perinatally Exposed Infants and Children -…](https://www.cdc.gov/mmwr/volumes/72/rr/rr7204a1.htm) (2023); [Clinical Screening and Diagnosis for Hepatitis C](https://www.cdc.gov/hepatitis/hcv/labtesting.htm)
- <sub>`pathol-170`, checked by an AI acting as a specialist</sub>

**Which second test after a positive Lyme disease screen?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* second immunoassay / immunoblot / no test and treat the rash / repeat blood in weeks
- *It depends on:* weeks since bite or rash, typical rash present, nerve, heart or joint signs, past Lyme disease, travel to Europe, test cleared as a second step
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: Lyme disease laboratory testing; IDSA/AAN/ACR (rheumatology): Lyme disease
- *Documents:* [Updated CDC Recommendation for Serologic Diagnosis of Lyme Disease](https://doi.org/10.15585/mmwr.mm6832a4) (2019)
- <sub>`pathol-171`, checked by an AI acting as a specialist</sub>

**Dilute and rerun a negative cardiolipin syphilis test when signs suggest syphilis?**

- *When:* Diagnose · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* dilute and rerun by hand / report negative and advise repeat in weeks / add a treponemal test on the same sample
- *It depends on:* rash or genital sore, treponemal test result, pregnancy or stillbirth, HIV, vision or hearing symptoms, assay's dilution range
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: syphilis laboratory testing
- *Documents:* [CDC Laboratory Recommendations for Syphilis Testing, United States, 2024](https://doi.org/10.15585/mmwr.rr7301a1) (2024)
- <sub>`pathol-172`, checked by an AI acting as a specialist</sub>

**Is a reactive HIV screen with a negative antibody confirmation early infection or a false positive?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* run HIV RNA on the same sample and phone / report as inconclusive and ask for a new sample / report as false positive after negative RNA
- *It depends on:* screen signal strength, recent exposure or symptoms, prevention drug use, pregnancy, HIV RNA result, prior HIV tests
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: HIV laboratory testing; APHL: HIV diagnostic testing
- <sub>`pathol-064`, checked by an AI acting as a specialist</sub>

**Is a reactive treponemal screen with a nonreactive cardiolipin test old, early or false syphilis?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* second treponemal test by another method / report as past or early infection with advice / repeat tests in weeks
- *It depends on:* second treponemal test result, past syphilis treatment, recent exposure or sores, pregnancy, HIV status, screen signal strength
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: syphilis laboratory testing
- *Documents:* [CDC Laboratory Recommendations for Syphilis Testing, United States, 2024](https://doi.org/10.15585/mmwr.rr7301a1) (2024)
- <sub>`pathol-065`, checked by an AI acting as a specialist</sub>

**Which next step when hepatitis B core antibody is the only positive result?**

- *When:* Diagnose · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* repeat the same test / hepatitis B DNA / vaccinate and retest / report as past infection with a reactivation warning
- *It depends on:* HIV or hepatitis C, immune-suppressing drugs planned, birthplace and exposure risk, pregnancy, infant with mother's antibody, liver enzymes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: hepatitis B screening and testing; AGA: hepatitis B reactivation
- *Documents:* [Screening and Testing for Hepatitis B Virus Infection: CDC Recommendations - United States,…](https://doi.org/10.15585/mmwr.rr7201a1) (2023)
- <sub>`pathol-173`, checked by an AI acting as a specialist</sub>

**Which next test when an HIV confirmation shows HIV-2 or cannot tell the types apart?**

- *When:* Diagnose · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* HIV-2 RNA or DNA at a reference lab / HIV-1 RNA on the same sample / different confirmation test or repeat in weeks
- *It depends on:* birthplace or partner from West Africa, HIV-1 RNA result, band pattern, pregnancy, HIV drugs or prevention drugs taken, prior tests
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: HIV laboratory testing; APHL: HIV diagnostic testing
- <sub>`pathol-174`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Hormone and tumor marker testing</b> (2)</summary>

**Run a CA-125 blood test ordered for a woman with no symptoms and no pelvic mass?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* call to discuss cancelling / run it with an interpretive comment / suggest genetic counseling when family risk is high
- *It depends on:* inherited cancer risk, menopause, symptoms on review, prior ovarian cancer, pelvic imaging, patient request
- *AI:* ● recommends. Today: early research
- *Guidance to check:* USPSTF: ovarian cancer screening; ACOG: ovarian cancer in average-risk women
- <sub>`pathol-175`, checked by an AI acting as a specialist</sub>

**Which testosterone test for a woman, a child or a man near the lower limit?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* total testosterone by mass spectrometry / immunoassay total / total by mass spectrometry plus calculated free testosterone
- *It depends on:* sex and age, expected level, obesity or altered binding protein, time of day, hair growth or early puberty, testosterone or steroid use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Endocrine Society: hirsutism; Endocrine Society: testosterone therapy in men
- *Documents:* [Testosterone Therapy in Men With Hypogonadism: An Endocrine Society Clinical Practice Guideline](https://www.endocrine.org/clinical-practice-guidelines/testosterone-therapy) (2018)
- <sub>`pathol-176`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Inflammatory skin biopsy</b> (3)</summary>

**Add T-cell gene testing when a rash biopsy might be early mycosis fungoides?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* stains alone / stains plus T-cell gene test / compare gene tests from two sites / ask for new biopsies off treatment
- *It depends on:* cell line-up in the skin surface, cell marker loss, rash sites and years, past biopsies, dupilumab use, steroid cream stopped
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: primary cutaneous lymphomas; American Society of Dermatopathology: appropriate use of clonality testing
- <sub>`pathol-177`, checked by an AI acting as a specialist</sub>

**Do a frozen section tonight to tell drug-caused skin peeling from staph scalded skin?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* frozen section of peeled skin now / rush fixed biopsy overnight / frozen section plus immunofluorescence sample
- *It depends on:* age, mouth or eye sores, new drugs, percent skin peeling, kidney failure, frozen section reader available
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Society of Dermatology Hospitalists: Stevens-Johnson syndrome
- <sub>`pathol-178`, checked by an AI acting as a specialist</sub>

**Where should the immunofluorescence skin sample come from?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* normal-looking skin beside a blister / edge of a fresh vasculitis spot / inside a lupus lesion / send blood antibody tests as well
- *It depends on:* blisters or ulcers, mouth involvement, vasculitis suspected, age of the lesion, lupus suspected, steroid cream use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* American Society of Dermatopathology: direct immunofluorescence appropriate use
- <sub>`pathol-179`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Kidney, bladder and testis specimens</b> (3)</summary>

**Stain a kidney tumor for an inherited enzyme loss, or sign it out by appearance?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* sign out by appearance / add FH and SDHB stains / tumor gene panel / stains plus advice for gene counseling
- *It depends on:* age at diagnosis, papillary or pink cell pattern, several tumors, family or skin lump history, SDHB and FH stains, uterine fibroids
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CAP: kidney cancer protocol; AUA: renal mass and localized kidney cancer
- <sub>`pathol-180`, checked by an AI acting as a specialist</sub>

**Get a second pathologist to confirm a special cell type in an early bladder cancer?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* report the subtype and percent now / urologic pathologist first / add stains, then report
- *It depends on:* percent of special pattern, suspected subtype, muscle and vessel invasion, bladder removal at stake, bladder drugs planned, sample size
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA/SUO: non-muscle invasive bladder cancer; CAP: urinary bladder protocol
- *Documents:* [2026 Updates to the Diagnosis and Treatment of Non-muscle Invasive Bladder Cancer: AUA/SUO…](https://doi.org/10.1097/ju.0000000000005280) (2027)
- <sub>`pathol-181`, checked by an AI acting as a specialist</sub>

**Report a testis tumor as pure seminoma when the blood alpha-fetoprotein is raised?**

- *When:* Diagnose · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* sample more and stain for other tumor parts first / report as mixed germ cell tumor when they are found / report the slides and warn the team to treat as nonseminoma / urologic pathologist first
- *It depends on:* alpha-fetoprotein level and trend, how fully the tumor was sampled, other germ cell parts seen, stain panel, liver disease, pregnancy hormone level
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AUA: early-stage testicular cancer; CAP: testis cancer protocol
- <sub>`pathol-271`, draft</sub>

</details>

<details>
<summary><b>Lab orders and requests</b> (5)</summary>

**Draw a fasting test today when the patient has already eaten?**

- *When:* Choose tests · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Draw and record it as not fasting / Offer a test that needs no fasting / Rebook after an overnight fast
- *It depends on:* test ordered, hours since food, reason for the test, past triglycerides, distance to travel, prescriber reachable
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADLM: lipid measurement and reporting; ADA: diagnosis of diabetes
- <sub>`pathol-283`, draft</sub>

**Draw blood when the outpatient's standing order has expired or is incomplete?**

- *When:* Choose tests · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Call the office for a new order now / Draw and hold the tube until the order comes / Rebook the visit
- *It depends on:* what is missing, test urgency, drug being monitored, prescriber office open, patient's distance, payer rules
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CMS: laboratory order requirements
- <sub>`pathol-284`, draft</sub>

**Add this test to blood already in the lab, or ask for a new sample?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Run it on the stored sample / Ask for a fresh draw / Run it now and confirm on the next draw
- *It depends on:* test stability, hours since the draw, tube type, volume left, storage temperature, change in the patient since
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CLSI: specimen handling standards
- <sub>`pathol-285`, draft</sub>

**Run a drug level when the draw time does not fit the last dose?**

- *When:* Choose tests · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Run it with the true times reported / Hold the tube and call the ward / Ask for a redraw at the right time
- *It depends on:* drug, hours since the dose, steady state or not, suspected poisoning, next dose due, redraw possible today
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CLSI: specimen handling standards
- <sub>`pathol-286`, draft</sub>

**Drop an outdated test from the lab menu, or keep it with limits?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Remove it / Convert orders to the better test / Keep it with approval by a pathologist
- *It depends on:* orders each month, better test available, who still uses it, cost and failed quality checks, rare valid use, notice given to clinicians
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCP: Choosing Wisely; CAP: laboratory accreditation
- <sub>`pathol-287`, draft</sub>

</details>

<details>
<summary><b>Leukemia and lymphoma workup</b> (8)</summary>

**Rush single-gene tests, or wait for the full panel, in new acute myeloid leukemia?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* rapid FLT3, IDH and NPM1 tests plus full panel / full panel alone while the patient is stable / start treatment before gene results
- *It depends on:* white cell count and symptoms, age and fitness, promyelocytic leukemia excluded, targeted drug choices, chromosome result time, panel turnaround
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CAP: initial workup of acute leukemia; NCCN: acute myeloid leukemia
- <sub>`pathol-182`, checked by an AI acting as a specialist</sub>

**Test every large B-cell lymphoma for MYC and BCL2 gene breaks, or only some?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* test MYC, BCL2 and BCL6 together / MYC first, others if positive / test only when stains or shape suggest it
- *It depends on:* cell shape, MYC and BCL2 stains, growth rate, cell of origin, tissue left, treatment planned
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CAP: laboratory workup of lymphoma; NCCN: B-cell lymphomas
- *Documents:* [Laboratory Workup of Lymphoma in Adults (guideline announcement)](https://www.businesswire.com/news/home/20201111005041/en/CAP-and-ASCP-Announce-Laboratory-Workup-of-Lymphoma-in-Adults-Guideline) (2020)
- <sub>`pathol-183`, checked by an AI acting as a specialist</sub>

**What to collect first when the marrow will not draw?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* touch slides plus an extra core for flow and gene tests / use blood when it holds blasts / try another site
- *It depends on:* likely disease, blasts in the blood, platelet count, core length, touch slides made, tests that need live cells
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CAP: initial workup of acute leukemia; ICSH: bone marrow examination
- *Documents:* [ICSH Guidance on Bone Marrow Examination and Reporting](https://doi.org/10.1111/ijlh.70214) (2026)
- <sub>`pathol-184`, checked by an AI acting as a specialist</sub>

**Accept the software's blast and plasma cell counts on this marrow slide, or count by hand?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* accept after viewing the cell images / recount by hand / add core biopsy stains when the slide is poor
- *It depends on:* slide quality and fat spicules, count near a diagnostic cutoff, flow cytometry result, core biopsy, known disease, odd cell shapes
- *AI:* ● recommends. Today: authorized product, such as Scopio Full-Field Bone Marrow Aspirate (FF-BMA) Application
- *Guidance to check:* CAP: initial workup of acute leukemia; ICSH: bone marrow examination
- *Documents:* [ICSH Guidance on Bone Marrow Examination and Reporting](https://doi.org/10.1111/ijlh.70214) (2026); [Scopio Labs Gets FDA Clearance for Digital Bone Marrow Aspirate Application](https://clpmag.com/diagnostic-technologies/hematology-serology/hematology-instrumentation/scopio-labs-gets-fda-clearance-for-digital-bone-marrow-aspirate-application/)
- <sub>`pathol-185`, checked by an AI acting as a specialist</sub>

**Is a trace of blasts in a child's spinal fluid leukemia, or blood from the needle?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* report as spinal fluid leukemia / report as possible blood carryover and add flow / repeat the tap with chemotherapy given
- *It depends on:* spinal fluid white and red cell counts, blasts in blood that day, flow cytometry, nerve signs, needle difficulty, age
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: pediatric acute lymphoblastic leukemia
- *Documents:* [Pediatric Acute Lymphoblastic Leukemia, Version 2.2025, NCCN Clinical Practice Guidelines In…](https://doi.org/10.6004/jnccn.2025.0006) (2025)
- <sub>`pathol-186`, checked by an AI acting as a specialist</sub>

**Phone suspected promyelocytic leukemia tonight, before gene tests confirm it?**

- *When:* Diagnose · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* phone the treating doctor now and advise early tretinoin / urgent flow and rapid gene test / hematopathologist review within the hour
- *It depends on:* abnormal promyelocytes on smear, fibrinogen, clotting times, platelet count, bleeding, flow result
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CAP: initial workup of acute leukemia; NCCN: acute myeloid leukemia
- <sub>`pathol-031`, checked by an AI acting as a specialist</sub>

**Add a gene panel to the standard risk score in new myelodysplastic syndrome?**

- *When:* Risk and prognosis · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* standard score without genes / gene panel and molecular score now / gene panel only when transplant or drug choice depends on it
- *It depends on:* blast percent, chromosome result, hemoglobin and platelet count, age and fitness for transplant, past chemotherapy or radiation, DNA sample quality
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* NCCN: myelodysplastic syndromes
- *Documents:* [Molecular International Prognostic Scoring System for Myelodysplastic Syndromes](https://doi.org/10.1056/EVIDoa2200008) (2022)
- <sub>`pathol-260`, draft</sub>

**Which residual disease test for lymphoblastic leukemia at this time point?**

- *When:* Monitor · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* marrow flow cytometry / sequencing of the leukemia clone / BCR-ABL1 gene level / two methods when treatment hangs on it
- *It depends on:* cell markers at diagnosis, fusion gene, clone sequence on file, marrow or blood, lab sensitivity, earlier antibody or CAR-T treatment
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: acute lymphoblastic leukemia
- *Documents:* [International Cross-Age Consensus Guideline on Measurable Residual Disease Assessment in Acute…](https://doi.org/10.1182/blood.2026035088) (2026)
- <sub>`pathol-187`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Liver biopsy</b> (3)</summary>

**Call this hepatitis biopsy autoimmune or drug-caused, or report both as possible?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* report as favoring autoimmune / report as favoring drug injury / report both and phone for the drug history / liver pathologist first
- *It depends on:* plasma cells, scarring, zones of cell death, autoantibodies and IgG, drug and herbal list, viral tests
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AASLD: autoimmune hepatitis; AASLD: drug-induced liver injury
- *Documents:* [AASLD practice guidance on drug, herbal, and dietary supplement-induced liver injury](https://doi.org/10.1002/hep.32689) (2023)
- <sub>`pathol-188`, checked by an AI acting as a specialist</sub>

**Call this well-formed liver cell tumor benign or cancer, or add tests first?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* reticulin plus stain panel / gene test for beta-catenin or TERT / liver pathologist first / advise removal or more tissue
- *It depends on:* cirrhosis, age and sex, hormone or steroid use, reticulin pattern, glutamine synthetase and glypican-3 stains, imaging pattern
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AASLD: hepatocellular carcinoma; ACG: focal liver lesions
- *Documents:* [AASLD Practice Guidance on prevention, diagnosis, and treatment of hepatocellular carcinoma](https://doi.org/10.1097/hep.0000000000000466) (2023); [ACG Clinical Guideline: Focal Liver Lesions](https://doi.org/10.14309/ajg.0000000000002857) (2024)
- <sub>`pathol-189`, checked by an AI acting as a specialist</sub>

**Phone tonight when a liver biopsy shows cell death that could be herpes?**

- *When:* Diagnose · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* phone now and advise acyclovir while stains run / rush the herpes stain within hours, then phone / phone now and suggest blood virus test
- *It depends on:* clotting tests and confusion, virus-type nuclei, pregnancy, immune drugs, fever, acyclovir already started
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AASLD: acute liver failure
- <sub>`pathol-190`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Lung cancer biopsy</b> (3)</summary>

**Use smears or cell block for lung cancer gene tests when the core biopsy is used up?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* test smears or cell block / send a blood gene test at the same time / ask for a new biopsy
- *It depends on:* tumor cells on each slide, stain and fixative used, lab validation, treatment start date, blood sample available, rebiopsy risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CAP: small thoracic specimens for ancillary studies; American Society of Cytopathology: small specimens
- *Documents:* [Collection and Handling of Thoracic Small Biopsy and Cytology Specimens for Ancillary Studies:…](https://doi.org/10.5858/arpa.2020-0119-cp) (2020); [Optimizing cytology and small biopsy specimen processing for ancillary studies:…](https://doi.org/10.1016/j.jasc.2025.06.002) (2025)
- <sub>`pathol-191`, checked by an AI acting as a specialist</sub>

**Which tests get priority when a lung cancer biopsy has little tissue left?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* minimal stains then full gene panel / PD-L1 stain first / blood gene test alongside tissue / repeat biopsy
- *It depends on:* tissue left, tumor cell percent, cell type on routine stain, cancer stage, smoking history, blood sample available
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CAP: small thoracic specimens for ancillary studies; CAP: PD-L1 testing in lung cancer
- *Documents:* [Collection and Handling of Thoracic Small Biopsy and Cytology Specimens for Ancillary Studies:…](https://doi.org/10.5858/arpa.2020-0119-cp) (2020)
- <sub>`pathol-032`, checked by an AI acting as a specialist</sub>

**Stage two lung tumors as separate cancers, or as one cancer that has spread?**

- *When:* Risk and prognosis · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* report as separate primaries / report as spread in the lung / compare gene panels before staging
- *It depends on:* cell type and growth pattern of each, in-situ part, gene changes in each, same or other lobe, nodes, past lung cancer
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CAP: lung cancer protocols
- <sub>`pathol-192`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Massive bleeding</b> (1)</summary>

**Keep sending blood in massive bleeding when survival now looks very unlikely?**

- *When:* Risk and prognosis · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* keep issuing while bleeding can still be controlled / set a time or unit limit with bedside review / stop blood and move to comfort care once the senior team agrees
- *It depends on:* cause of bleeding and whether it can be controlled, cardiac arrest or no response to resuscitation, lactate and clotting tests, units given so far, stock left for others, known wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACS: massive transfusion in trauma; Local policy
- <sub>`pathol-256`, draft</sub>

</details>

<details>
<summary><b>Meningitis panel</b> (3)</summary>

**Add a cryptococcal antigen test when the spinal fluid gene panel is negative?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* spinal fluid antigen now / blood antigen now / both antigen tests plus fungal culture / rely on the panel
- *It depends on:* HIV and CD4 count, transplant or steroids, weeks of headache, opening pressure, low glucose in the fluid, prior cryptococcal treatment
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* HHS: opportunistic infections in HIV; IDSA: cryptococcal disease
- <sub>`pathol-193`, checked by an AI acting as a specialist</sub>

**Run the spinal fluid gene panel when the fluid's cell count is normal?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* run the panel / run herpes and enterovirus tests only / hold and release if cells or culture change / cancel
- *It depends on:* age under one, weak immunity or HIV, fever with confusion or seizure, hours since symptoms began, antibiotics already given, fluid volume left
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA/ASM: use of the microbiology laboratory
- *Documents:* [Guide to Utilization of the Microbiology Laboratory for Diagnosis of Infectious Diseases: 2024…](https://doi.org/10.1093/cid/ciae104) (2024)
- <sub>`pathol-194`, checked by an AI acting as a specialist</sub>

**Is this positive spinal fluid gene panel false when the cell count is normal?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* report and advise treating while confirming / confirm with a second test / report with a comment that it may be latent or contaminant / repeat spinal tap
- *It depends on:* cell count with glucose and protein, organism detected including latent herpesvirus 6, Gram stain and culture, cryptococcal antigen, age or immune suppression, antibiotics before sampling
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA/ASM: use of the microbiology laboratory; FDA: meningitis and encephalitis panel labeling
- *Documents:* [Guide to Utilization of the Microbiology Laboratory for Diagnosis of Infectious Diseases: 2024…](https://doi.org/10.1093/cid/ciae104) (2024)
- <sub>`pathol-033`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Modified blood components</b> (3)</summary>

**Irradiate red cells and platelets for this patient, or issue standard units?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* issue irradiated units / issue pathogen-reduced platelets in place of irradiated ones / issue standard units / release standard units in an emergency and irradiate later ones
- *It depends on:* stem cell transplant or CAR-T cell treatment, purine drugs or alemtuzumab, Hodgkin lymphoma, donor is a blood relative or HLA-matched, fetus or small preterm baby, pathogen-reduced product in stock
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AABB: standards for blood banks; AABB: circular of information for blood components
- *Documents:* [PROPOSED Standards for Blood Banks and Transfusion Services, 35th Edition](https://www.aabb.org/docs/default-source/default-document-library/standards/proposed-35th-edition-of-standards-for-blood-banks-and-transfusion-services.pdf?sfvrsn=d63e17a_5) (2025); [Circular of Information for the Use of Human Blood and Blood Components](https://www.aabb.org/docs/default-source/default-document-library/resources/circular-of-information-watermark.pdf?sfvrsn=7f5d28ab_5)
- <sub>`pathol-195`, checked by an AI acting as a specialist</sub>

**Order washed or IgA-deficient blood after a severe allergic transfusion reaction?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* standard units with close watch / washed red cells and platelets / units from IgA-deficient donors / plasma-reduced platelets
- *It depends on:* reaction severity, IgA level and anti-IgA, haptoglobin level, number of past reactions, component needed, urgency
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AABB: circular of information for blood components
- *Documents:* [Circular of Information for the Use of Human Blood and Blood Components](https://www.aabb.org/docs/default-source/default-document-library/resources/circular-of-information-watermark.pdf?sfvrsn=7f5d28ab_5)
- <sub>`pathol-196`, checked by an AI acting as a specialist</sub>

**Lift an irradiated-blood requirement years after a transplant or purine drug?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* keep irradiated units / lift the requirement after transplant or blood doctor review / keep it until old records are confirmed
- *It depends on:* reason for the flag, time since treatment, graft-versus-host disease or immune drugs, lymphocyte count, more cell therapy planned, records confirmed
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AABB: standards for blood banks; Local policy
- <sub>`pathol-265`, draft</sub>

</details>

<details>
<summary><b>Neuroendocrine tumor</b> (1)</summary>

**Call a fast-growing pancreas neuroendocrine tumor well differentiated, or a carcinoma?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* report as well-differentiated grade 3 tumor / report as neuroendocrine carcinoma / add stains before deciding / expert pathologist first
- *It depends on:* cell shape and dead tissue, Ki-67 percent, p53 and RB1 stains, DAXX or ATRX loss, low-grade areas or earlier biopsy, receptor scan
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CAP: pancreas neuroendocrine tumor protocol; NCCN: neuroendocrine and adrenal tumors
- <sub>`pathol-270`, draft</sub>

</details>

<details>
<summary><b>Newborn metabolic emergency</b> (2)</summary>

**Call a family back tonight for a newborn screen suggesting a metabolic crisis risk?**

- *When:* Triage · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* emergency visit tonight / metabolic specialist call tonight to set visit time / urgent repeat sample with feeding advice
- *It depends on:* condition flagged, marker level, baby's age and feeding, birth weight, transfusion or tube feeding, family reachable
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACMG: newborn screening action sheets
- <sub>`pathol-034`, checked by an AI acting as a specialist</sub>

**Which samples to save before giving glucose to a baby with unexplained very low sugar?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* draw insulin, ketones, cortisol and metabolic samples, then treat at once / treat first and use leftover blood and first urine / dried blood spot only, then treat
- *It depends on:* seizure or coma, ease of blood draw, age and feeding time, liver size, ketones, sample volume needed
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Pediatric Endocrine Society: hypoglycemia in newborns and children
- <sub>`pathol-197`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>No villi in uterine tissue</b> (1)</summary>

**Phone possible ectopic pregnancy when no placental tissue is found in uterine contents?**

- *When:* Diagnose · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* phone the treating doctor now, then submit all tissue / submit all tissue the same day, then phone if still none / phone now and advise repeat hormone level and ultrasound
- *It depends on:* pregnancy hormone level, ultrasound finding, all tissue examined, pain or bleeding, procedure date, contact details
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: tubal ectopic pregnancy
- <sub>`pathol-035`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Outside pathology review</b> (1)</summary>

**Review outside slides here before major cancer treatment starts?**

- *When:* Diagnose · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* review here before treatment / start treatment while slides are reviewed / accept the outside report
- *It depends on:* harm of the planned treatment, rarity of the tumor, second reader already used, treatment start date, slides and blocks available, mismatch with scans
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CAP: interpretive diagnostic error reduction
- *Documents:* [Interpretive Diagnostic Error Reduction: Guideline Update from the College of American…](https://doi.org/10.5858/arpa.2026-0016-cp) (2026)
- <sub>`pathol-275`, draft</sub>

</details>

<details>
<summary><b>Pathologist worklist</b> (3)</summary>

**Which biopsy slides should the pathologist open first today?**

- *When:* Diagnose · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Read now / Read today / Keep the usual order
- *It depends on:* cancer suspected, transplant or very sick patient, clinic visit date, software flag, days waiting, extra stains likely
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CAP: surgical pathology turnaround time
- <sub>`pathol-306`, draft</sub>

**Should a general or a specialist pathologist read this case?**

- *When:* Diagnose · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* General pathologist signs out / Specialist reads first / General report with specialist second look
- *It depends on:* organ and tumor type, general pathologist's experience, treatment riding on it, specialist's queue, slides scanned, days allowed
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CAP/ADASP: interpretive diagnostic error reduction
- <sub>`pathol-307`, draft</sub>

**Read tonight's frozen section on site or by remote slide scanner?**

- *When:* Diagnose · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* On site / Remotely / Remote first with on-site back-up called in
- *It depends on:* pathologist's travel time, scanner validated and working, tissue type, technician skill, surgery waiting, clarity of first images
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CAP: whole slide imaging validation; American Telemedicine Association: telepathology
- <sub>`pathol-308`, draft</sub>

</details>

<details>
<summary><b>Plasma, cryoprecipitate and factor products</b> (1)</summary>

**Which plasma to send first in massive bleeding when the blood group is unknown?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* thawed low-titer group A plasma / group AB plasma / never-frozen liquid plasma / low-titer group O whole blood
- *It depends on:* bleeding rate, group AB stock, antibody titer of group A plasma, thaw time, thawed or liquid plasma ready, time to typing
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AABB: standards for blood banks; ACS: massive transfusion in trauma
- *Documents:* [PROPOSED Standards for Blood Banks and Transfusion Services, 35th Edition](https://www.aabb.org/docs/default-source/default-document-library/standards/proposed-35th-edition-of-standards-for-blood-banks-and-transfusion-services.pdf?sfvrsn=d63e17a_5) (2025); [Circular of Information for the Use of Human Blood and Blood Components](https://www.aabb.org/docs/default-source/default-document-library/resources/circular-of-information-watermark.pdf?sfvrsn=7f5d28ab_5)
- <sub>`pathol-198`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Platelet transfusion</b> (4)</summary>

**Give pathogen-reduced platelets to a newborn under blue light treatment?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* pathogen-reduced platelets when the light device is allowed / bacteria-tested conventional platelets / change the light device first
- *It depends on:* wavelength of the light device, bleeding and count, tested conventional platelets in stock, reaction to psoralens, infection risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AABB: circular of information for blood components; FDA: pathogen-reduced platelets label
- *Documents:* [Circular of Information for the Use of Human Blood and Blood Components](https://www.aabb.org/docs/default-source/default-document-library/resources/circular-of-information-watermark.pdf?sfvrsn=7f5d28ab_5)
- <sub>`pathol-199`, checked by an AI acting as a specialist</sub>

**Give platelets whose plasma does not match the patient's blood group?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* give mismatched platelets now / choose low-titer or additive-solution platelets / remove plasma first / wait for matched platelets
- *It depends on:* patient and donor groups, donor antibody titer, infant or small adult, plasma volume, bleeding and count, matched stock
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AABB: standards for blood banks; AABB: circular of information for blood components
- *Documents:* [PROPOSED Standards for Blood Banks and Transfusion Services, 35th Edition](https://www.aabb.org/docs/default-source/default-document-library/standards/proposed-35th-edition-of-standards-for-blood-banks-and-transfusion-services.pdf?sfvrsn=d63e17a_5) (2025); [Circular of Information for the Use of Human Blood and Blood Components](https://www.aabb.org/docs/default-source/default-document-library/resources/circular-of-information-watermark.pdf?sfvrsn=7f5d28ab_5)
- <sub>`pathol-200`, checked by an AI acting as a specialist</sub>

**Issue platelets for this non-bleeding patient, or call the doctor to discuss the request?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* issue as ordered / call to discuss holding / issue a smaller amount
- *It depends on:* platelet count, cause of low count, planned procedure, bleeding or clotting history, blood thinner use, platelet stock
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AABB: platelet transfusion
- *Documents:* [Platelet Transfusion: 2025 AABB and ICTMG International Clinical Practice Guidelines](https://doi.org/10.1001/jama.2025.7529) (2025)
- <sub>`pathol-036`, checked by an AI acting as a specialist</sub>

**Which platelets for a newborn whose low count may come from the mother's antibodies?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* random donor platelets now / platelets lacking the target antigen / washed irradiated platelets from the mother / selected or random platelets plus immune globulin
- *It depends on:* platelet count, bleeding or brain scan, mother's platelet type and antibodies, earlier affected child, selected platelets in stock, delivery time
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ICTMG: fetal and neonatal alloimmune thrombocytopenia
- <sub>`pathol-201`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Positive blood culture</b> (7)</summary>

**Run a rapid test on this positive blood culture tonight, or wait for routine identification?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* rapid gene panel / rapid gene panel plus rapid susceptibility test / rapid direct identification only / routine culture only
- *It depends on:* Gram stain, septic shock, current antibiotics, stewardship cover overnight, prior resistant organisms, neutrophil count
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA/ASM: use of the microbiology laboratory; CLSI: blood culture principles
- *Documents:* [Guide to Utilization of the Microbiology Laboratory for Diagnosis of Infectious Diseases: 2024…](https://doi.org/10.1093/cid/ciae104) (2024)
- <sub>`pathol-038`, checked by an AI acting as a specialist</sub>

**Which carbapenemase test when gut bacteria in blood resist a carbapenem?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* rapid gene panel / lateral flow test that names the enzyme / growth-based test only / public health lab confirmation as well
- *It depends on:* organism, which carbapenems fail, travel or hospital abroad, current antibiotic, local enzyme types, hours to each result
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CLSI: antimicrobial susceptibility testing; IDSA: resistant gram-negative infections
- *Documents:* [Infectious Diseases Society of America 2026 Guidance on the Treatment of…](https://doi.org/10.1093/cid/ciag481) (2026)
- <sub>`pathol-202`, checked by an AI acting as a specialist</sub>

**Correct the phoned Gram stain result when the organism that grows does not match it?**

- *When:* Diagnose · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* review the slide and phone a correction now / phone a warning now and correct once confirmed / rerun a rapid gene panel and phone
- *It depends on:* stain and growth difference, current antibiotic cover, second organism possible, prior antibiotics, patient's condition, slide still available
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CLSI: blood culture principles; CAP: critical results
- <sub>`pathol-203`, checked by an AI acting as a specialist</sub>

**Is one positive bottle of skin bacteria contamination or real bloodstream infection?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* report as likely contaminant / full susceptibility testing / ask for repeat cultures before deciding
- *It depends on:* number of positive sets, organism, hours to growth, central line or heart valve, fever, immune suppression
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA/ASM: use of the microbiology laboratory; CDC: blood culture contamination prevention
- *Documents:* [Guide to Utilization of the Microbiology Laboratory for Diagnosis of Infectious Diseases: 2024…](https://doi.org/10.1093/cid/ciae104) (2024)
- <sub>`pathol-039`, checked by an AI acting as a specialist</sub>

**Which result to report when a resistance gene test and routine susceptibility disagree?**

- *When:* Diagnose · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* report as resistant and warn clinician / hold drug result and repeat both tests / send to reference laboratory
- *It depends on:* gene found, organism purity, drug concentrations near cutoff, second organism, current antibiotic, patient course
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CLSI: antimicrobial susceptibility testing; IDSA: resistant gram-negative infections
- *Documents:* [Infectious Diseases Society of America 2026 Guidance on the Treatment of…](https://doi.org/10.1093/cid/ciag481) (2026)
- <sub>`pathol-040`, checked by an AI acting as a specialist</sub>

**Which steps tonight when yeast is seen in a positive blood culture bottle?**

- *When:* Diagnose · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* phone now and run a rapid species test / phone now and use routine identification / confirm the stain with a second reader, then phone
- *It depends on:* neutrophil count, central line or intravenous nutrition, prior antifungal drug, number of bottles, Candida auris in the area, second reader available
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: candidiasis; CAP: critical results
- <sub>`pathol-204`, checked by an AI acting as a specialist</sub>

**Work up skin-type staph from one bottle in a newborn as real infection?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* identify fully and test antibiotics / hold work-up and ask for a repeat culture / report as likely contaminant
- *It depends on:* birth weight and age, breathing pauses or unstable temperature, central line, hours to growth, number and volume of bottles, C-reactive protein trend
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CLSI: blood culture principles; CDC: blood culture contamination prevention
- <sub>`pathol-205`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Prostate biopsy</b> (4)</summary>

**Re-examine a prostate biopsy first read as benign before signing it out?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* sign out as benign / re-examine flagged area / order basal cell stains / second pathologist review
- *It depends on:* flagged area on image, PSA level, MRI lesion score, small atypical glands, tissue length, prior biopsies
- *AI:* ● recommends. Today: authorized product, such as Ibex Prostate Detect
- *Guidance to check:* CAP: prostate cancer protocols; NCCN: prostate cancer early detection
- <sub>`pathol-041`, checked by an AI acting as a specialist</sub>

**Include intraductal cancer in the prostate grade, or report it separately?**

- *When:* Risk and prognosis · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* include it in the grade / report it without a grade and explain the risk / basal cell stains or expert before deciding
- *It depends on:* invasive cancer present and its pattern, basal cell stains, gland size and cell features, number of cores, BRCA history, PSA level
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Genitourinary Pathology Society: intraductal prostate cancer; CAP: prostate cancer protocols
- *Documents:* [The Genitourinary Pathology Society and International Society of Urological Pathology Joint…](https://doi.org/10.1111/his.70046) (2026); [The 2019 Genitourinary Pathology Society (GUPS) White Paper on Contemporary Grading of…](https://doi.org/10.5858/arpa.2020-0015-ra) (2021); [The 2019 International Society of Urological Pathology (ISUP) Consensus Conference on Grading…](https://doi.org/10.1097/pas.0000000000001497) (2020)
- <sub>`pathol-206`, checked by an AI acting as a specialist</sub>

**Is the 10-year risk of spread high enough to intensify treatment of this localized prostate cancer?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* active surveillance / surgery or radiation alone / radiation plus hormone therapy / radiation plus hormone therapy and abiraterone
- *It depends on:* grade group, PSA level, clinical stage, percent positive cores, biopsy slide image, life expectancy
- *AI:* ▲ informs. Today: authorized product, such as ArteraAI Prostate
- *Guidance to check:* NCCN: prostate cancer; ASCO: molecular biomarkers in localized prostate cancer
- *Documents:* [Clinically Localized Prostate Cancer: AUA/ASTRO Guideline Amendment (2026)](https://doi.org/10.1097/ju.0000000000005060) (2026)
- <sub>`pathol-043`, checked by an AI acting as a specialist</sub>

**Is this scant higher-grade pattern real enough to move the patient out of low-risk prostate cancer?**

- *When:* Risk and prognosis · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* sign out with the higher grade / cut deeper sections / second pathologist review before sign-out
- *It depends on:* percent of pattern 4, cribriform growth, tangential cutting, number of positive cores, tumor length, PSA level
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CAP: prostate cancer protocols; NCCN: prostate cancer
- *Documents:* [The 2019 Genitourinary Pathology Society (GUPS) White Paper on Contemporary Grading of…](https://doi.org/10.5858/arpa.2020-0015-ra) (2021); [The 2019 International Society of Urological Pathology (ISUP) Consensus Conference on Grading…](https://doi.org/10.1097/pas.0000000000001497) (2020)
- <sub>`pathol-042`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Protein and myeloma testing</b> (3)</summary>

**Which follow-up tests should the lab add when a first monoclonal band is found?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* immunofixation plus serum light chains / those plus 24-hour urine studies / report band alone with advice to refer
- *It depends on:* band size and type, calcium, creatinine, hemoglobin, serum light chain ratio, urine protein
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CAP: laboratory detection of monoclonal gammopathies
- <sub>`pathol-044`, checked by an AI acting as a specialist</sub>

**Is this new small band on protein electrophoresis the patient's own protein or an antibody drug?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* report as monoclonal protein / run drug-shift or mass spectrometry test / report as likely drug with a comment
- *It depends on:* antibody drug and last dose, band position and type, prior electrophoresis, light chain ratio, myeloma treatment response, fibrinogen in sample
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CAP: laboratory detection of monoclonal gammopathies; FDA: daratumumab label
- <sub>`pathol-066`, checked by an AI acting as a specialist</sub>

**Phone a very high light chain result with new kidney failure tonight as possible myeloma kidney?**

- *When:* Diagnose · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* phone the ordering doctor now / phone and add urgent electrophoresis / release as routine
- *It depends on:* light chain level and ratio, creatinine rise, calcium, known myeloma, urine protein, inpatient or at home
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CAP: critical results; CAP: laboratory detection of monoclonal gammopathies
- <sub>`pathol-067`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Quality control and test stewardship</b> (6)</summary>

**Which tests keep running when lab computers or main analyzers go down?**

- *When:* Triage · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* short critical test list with results phoned by hand / send samples to another lab / ask the hospital to divert ambulances
- *It depends on:* expected length, trauma or ICU load, blood bank affected, backup analyzers, staff to phone results, nearby lab capacity
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CAP: laboratory accreditation checklists; CLSI: laboratory operations during a disaster
- <sub>`pathol-207`, checked by an AI acting as a specialist</sub>

**Approve, change or decline a costly send-out gene test order?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* approve as ordered / call the clinician and suggest a better test / send to a genetic counselor first / decline a repeat of an earlier test
- *It depends on:* reason for the order, earlier gene results, family history, smaller or better matched test available, effect on treatment, consent and insurance cover
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [The current landscape of genetic test stewardship: A multi-center prospective study](https://doi.org/10.1002/jgc4.1403) (2021)
- <sub>`pathol-263`, draft</sub>

**Block a repeat blood test ordered too soon after the last one?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* run it / hold it and show the last result with an override / cancel it automatically
- *It depends on:* how fast this result can change, time since the last result, last value normal or not, new symptoms or treatment, blood loss from sampling, monitoring protocol
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Society of Hospital Medicine: Choosing Wisely; Local policy
- <sub>`pathol-264`, draft</sub>

**Release urgent results when the quality control check has just failed?**

- *When:* Diagnose · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* hold results, fix the fault and recheck recent patient results / run urgent samples on a backup analyzer / send to a sister lab or use bedside testing / treat on clinical signs while results are held
- *It depends on:* size and direction of the failure, test and how critical, patient waiting for treatment, backup analyzer, repeat control result, results released since the last good control
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CMS: CLIA quality control; CLSI: statistical quality control
- <sub>`pathol-208`, checked by an AI acting as a specialist</sub>

**Pause an AI slide or image reader when its agreement with experts starts to fall?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* pause and read by hand / keep using it with full second review / revalidate on local cases, then restart
- *It depends on:* drop in agreement, new scanner, stain or software version, missed cancers, patient mix, staff to read by hand, vendor notice
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CAP: laboratory accreditation checklists; FDA: AI-enabled device software
- <sub>`pathol-209`, checked by an AI acting as a specialist</sub>

**Which past patients to recall after a faulty reagent or calibration is found?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* retest stored samples and amend changed results / notify doctors of all affected patients / recall only patients whose care would change
- *It depends on:* dates affected, size of error, results near a treatment cutoff, treatment given, stored samples, manufacturer notice
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* CMS: CLIA requirements; FDA: medical device recalls
- <sub>`pathol-210`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Respiratory, wound and tuberculosis testing</b> (6)</summary>

**Reject a sputum sample with too many mouth cells, or culture it anyway?**

- *When:* Triage · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* reject and ask for a new sample / culture with a quality warning / run only tuberculosis, Legionella or fungal tests
- *It depends on:* mouth and white cell counts, low neutrophils, breathing tube sample, tuberculosis or Legionella request, cystic fibrosis, chance of a better sample
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATS/IDSA: community-acquired pneumonia; IDSA/ASM: use of the microbiology laboratory
- *Documents:* [Guide to Utilization of the Microbiology Laboratory for Diagnosis of Infectious Diseases: 2024…](https://doi.org/10.1093/cid/ciae104) (2024)
- <sub>`pathol-211`, checked by an AI acting as a specialist</sub>

**Add a rapid tuberculosis gene test to this sputum, or wait for smear and culture?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* gene test with rifampin resistance on the first sample / gene test only when the smear is positive / smear and culture only
- *It depends on:* smear result, risk of tuberculosis, isolation room in use, HIV or weak immunity, prior tuberculosis treatment, number of samples sent
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATS/IDSA/CDC: tuberculosis diagnosis; CDC: nucleic acid amplification tests for tuberculosis
- *Documents:* [Official American Thoracic Society/Infectious Diseases Society of America/Centers for Disease…](https://doi.org/10.1093/cid/ciw694) (2017)
- <sub>`pathol-212`, checked by an AI acting as a specialist</sub>

**Run a large respiratory virus panel, or only tests for the common treatable viruses?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* flu, COVID and RSV test only / large panel / no test
- *It depends on:* weak immunity, admission or ICU, season and outbreak, days of illness, whether a result changes drugs or isolation, age
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADLM: respiratory virus testing; IDSA: influenza
- *Documents:* [ADLM Guidance Document on Laboratory Diagnosis of Respiratory Viruses](https://doi.org/10.1093/jalm/jfae010) (2024)
- <sub>`pathol-213`, checked by an AI acting as a specialist</sub>

**Send a broad bacterial gene test when deep tissue cultures stay negative?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* hold cultures longer on special media / broad bacterial gene test / targeted gene test for the likely organism / no more tests when infection is unlikely
- *It depends on:* sterile site or not, antibiotics before sampling, white cells or organisms seen, days of culture so far, tissue left, effect on antibiotic choice
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA/ASM: use of the microbiology laboratory
- *Documents:* [Guide to Utilization of the Microbiology Laboratory for Diagnosis of Infectious Diseases: 2024…](https://doi.org/10.1093/cid/ciae104) (2024); [Diagnostic Yield and Impact on Antimicrobial Management of 16S rRNA Testing of Clinical…](https://doi.org/10.1128/spectrum.02094-22) (2022)
- <sub>`pathol-262`, draft</sub>

**Identify and test a mold grown from this sample, or report it as a likely contaminant?**

- *When:* Diagnose · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* full identification and drug testing / identify and phone the doctor / report as likely contaminant
- *It depends on:* low neutrophils or transplant, sterile or airway sample, number of positive plates, mold seen in tissue, chest CT, mold type
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: aspergillosis; ATS: fungal laboratory testing
- <sub>`pathol-214`, checked by an AI acting as a specialist</sub>

**Report or repeat a tuberculosis blood test that falls close to the cutoff?**

- *When:* Diagnose · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* repeat the blood test on a new sample / report the value with a borderline comment / add a skin test / advise treating as positive when risk is high
- *It depends on:* recent contact, birthplace and travel, weak immunity, job screening or illness, control tube result, BCG vaccine and skin test
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATS/IDSA/CDC: tuberculosis diagnosis
- *Documents:* [Official American Thoracic Society/Infectious Diseases Society of America/Centers for Disease…](https://doi.org/10.1093/cid/ciw694) (2017)
- <sub>`pathol-215`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Result communication</b> (7)</summary>

**Phone this critical lab result now, repeat the test first, or release it without a call?**

- *When:* Diagnose · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* phone now / repeat at once while phoning / release without a call as expected value
- *It depends on:* value and speed of change, sample quality, prior values, diagnosis, inpatient or home, clinician reachable
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CAP: critical results; Joint Commission: critical result reporting
- <sub>`pathol-045`, checked by an AI acting as a specialist</sub>

**How to alert the team when a wrong result was released and may have been acted on?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* phone the treating doctor now and correct the report / phone a warning before the correct result is ready / corrected report with electronic alert only
- *It depends on:* size of the error, treatment given since, time since release, patient's location, other patients in the same run, correct result ready
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* CAP: laboratory accreditation checklists; Joint Commission: critical result reporting
- <sub>`pathol-216`, checked by an AI acting as a specialist</sub>

**Recall the patient when a later review changes a signed-out diagnosis?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* phone treating doctor and amend report / outside expert first with a warning call / amend report without a call
- *It depends on:* size of the change, treatment already given, time since report, treating doctor reached, original slides, agreement of reviewers
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* CAP: interpretive diagnostic error reduction; Joint Commission: critical result reporting
- *Documents:* [Interpretive Diagnostic Error Reduction: Guideline Update from the College of American…](https://doi.org/10.5858/arpa.2026-0016-cp) (2026)
- <sub>`pathol-046`, checked by an AI acting as a specialist</sub>

**Release a life-changing result online at once, or let the doctor speak to the patient first?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* release at once / phone the doctor, then release the same day / delay only at the patient's request or a documented harm exception
- *It depends on:* patient's stated wish, risk of serious harm, type of result, teenager or proxy access, state law, doctor reachable today
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* HHS: information blocking rule
- <sub>`pathol-217`, checked by an AI acting as a specialist</sub>

**Who to call when a critical outpatient result comes back and the doctor cannot be reached?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* covering or on-call doctor / lab doctor calls the patient directly / ambulance or police welfare check
- *It depends on:* result and speed of danger, covering doctor listed, patient's phone number, known illness, lives alone, hour of day
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* Joint Commission: critical result reporting; CAP: critical results
- <sub>`pathol-218`, checked by an AI acting as a specialist</sub>

**Phone the health department about this result tonight, or file it the usual way?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Phone now / Send by electronic report within the legal time / Confirm first, with an early call about the suspicion
- *It depends on:* organism or condition, state list and deadline, cluster suspected, food or healthcare job, confirmed or first result, sample must be forwarded
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: notifiable disease surveillance; CSTE: reportable conditions
- <sub>`pathol-302`, draft</sub>

**Who makes sure an unexpected cancer on a biopsy reaches the patient?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Pathologist phones and records the call / Tracking list with a weekly check / Hand to the cancer navigator
- *It depends on:* ordering doctor still involved, cancer expected or not, report opened, next visit date, patient portal use, patient contact details
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CAP/ADASP: significant and unexpected findings; Joint Commission: critical results
- <sub>`pathol-309`, draft</sub>

</details>

<details>
<summary><b>Rh disease prevention</b> (4)</summary>

**Order an RHD gene test for a pregnant patient whose Rh typing is weak or conflicting?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* RHD gene test / treat as Rh-negative without gene test / repeat typing by another method
- *It depends on:* gestational age, strength of reaction, prior typing results, ancestry, prior anti-D, delivery or bleeding soon
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AABB: RHD genotyping; ACOG: prevention of RhD alloimmunization
- *Documents:* [Guideline No. 448: Prevention of Rh D Alloimmunization](https://doi.org/10.1016/j.jogc.2024.102449) (2024); [Obstetric and Newborn Weak D-Phenotype RBC Testing and Rh Immune Globulin Management…](https://doi.org/10.5858/arpa.2021-0250-cp) (2023)
- <sub>`pathol-047`, checked by an AI acting as a specialist</sub>

**Which fetal bleed test when the mother's or baby's D type is weak?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* acid stain for fetal cells / flow cytometry count / rosette screen only when both D types are clear
- *It depends on:* mother's D reactions, baby's D type, inherited fetal hemoglobin in the mother, trauma or bleeding, time since birth, flow cytometry access
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AABB: standards for blood banks
- *Documents:* [Obstetric and Newborn Weak D-Phenotype RBC Testing and Rh Immune Globulin Management…](https://doi.org/10.5858/arpa.2021-0250-cp) (2023)
- <sub>`pathol-219`, checked by an AI acting as a specialist</sub>

**Is this anti-D in late pregnancy left over from an injection, or new sensitization?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* treat as leftover and give the next dose / repeat strength in weeks / treat as sensitized and refer for fetal monitoring
- *It depends on:* date of last Rh immune globulin, antibody strength and trend, earlier antibody screens, missed doses, bleeding events, fetal D type
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACOG: prevention of RhD alloimmunization; SOGC: prevention of RhD alloimmunization
- *Documents:* [Guideline No. 448: Prevention of Rh D Alloimmunization](https://doi.org/10.1016/j.jogc.2024.102449) (2024)
- <sub>`pathol-220`, checked by an AI acting as a specialist</sub>

**Add to the standard Rh immune globulin dose after a possible bleed from baby to mother?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* standard dose only / extra dose by calculation / repeat fetal cell test by flow cytometry
- *It depends on:* percent fetal cells, maternal size, baby's Rh type, time since delivery or trauma, test method, dose already given
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACOG: prevention of RhD alloimmunization; AABB: standards for blood banks
- <sub>`pathol-048`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Sample transport and storage</b> (2)</summary>

**Move stored blood at once when a blood bank refrigerator alarm sounds at night?**

- *When:* Triage · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Move all units to back-up storage / Recheck with a second thermometer and stay / Quarantine units and call the supervisor
- *It depends on:* temperature shown, minutes above range, second thermometer reading, door left open, units inside, back-up refrigerator
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AABB: transfusion service standards
- <sub>`pathol-289`, draft</sub>

**Send this sample by tube system, courier or by hand?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Tube system / Hand carry now / Scheduled courier / Courier on ice or warm
- *It depends on:* sample type, can it be redrawn, gas or pressure sensitive test, distance, tube system working, time limit
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CLSI: specimen handling standards; CAP: laboratory accreditation
- <sub>`pathol-288`, draft</sub>

</details>

<details>
<summary><b>Send-out tests</b> (1)</summary>

**Who chases a send-out result that is overdue?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Lab calls the reference lab today / Ask for a new sample now / Tell the clinician and set a new date
- *It depends on:* days overdue, test purpose, treatment waiting on it, tracking shows arrival, sample left, prescriber on duty
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CAP: laboratory accreditation
- <sub>`pathol-290`, draft</sub>

</details>

<details>
<summary><b>Small round cell tumor in children</b> (2)</summary>

**Save a child's scarce fresh tumor tissue for gene tests, or fix it all for stains?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* keep fresh and frozen tissue for gene tests first / fix it all for stains / ask for more tissue before closing
- *It depends on:* child's age, tumor site, tissue amount, frozen section look, urine tumor markers, trial enrollment
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CAP: pediatric cancer protocols; NCCN: neuroblastoma
- <sub>`pathol-049`, checked by an AI acting as a specialist</sub>

**Give a provisional name for a child's small round cell tumor tonight?**

- *When:* Diagnose · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* phone a short list tonight / name leukemia or lymphoma from rapid flow / wait for the stain panel by morning / pediatric pathologist now
- *It depends on:* airway or spinal cord pressure, blast-like cells on smear, flow result, urine tumor markers, first stains, chemotherapy start time
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`pathol-221`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Soft tissue and bone tumor diagnosis</b> (4)</summary>

**Test a fatty tumor for MDM2 before calling it a harmless lipoma?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* sign out as lipoma / MDM2 gene test / MDM2 stain first / sample more tissue and send to a sarcoma pathologist
- *It depends on:* size, depth under the muscle layer, belly or pelvis site, recurrence, atypical cells, age
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CAP: soft tissue tumor protocol; NCCN: soft tissue sarcoma
- <sub>`pathol-222`, checked by an AI acting as a specialist</sub>

**Which gene test for a sarcoma that routine stains cannot name?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* single-gene break test / RNA fusion panel / stain for the fusion protein / broad DNA and RNA panel
- *It depends on:* cell shape, leading diagnosis, tissue amount and decalcification, age, urgency, targeted drug or trial depends on it
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CAP: soft tissue tumor protocol; NCCN: soft tissue sarcoma
- <sub>`pathol-223`, checked by an AI acting as a specialist</sub>

**Grade this sarcoma from the needle core, or ask for more tissue before treatment?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* report a grade / report at least low grade with a sampling warning / ask for more cores / sarcoma pathologist first
- *It depends on:* core size and dead tissue, tumor size and depth, mismatch with imaging, tumor type, mitoses, treatment before surgery planned
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CAP: soft tissue tumor protocol; NCCN: soft tissue sarcoma
- <sub>`pathol-224`, checked by an AI acting as a specialist</sub>

**Hold a bone tumor biopsy report until the X-ray or MRI has been reviewed?**

- *When:* Diagnose · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* review images with the radiologist, then report / issue a descriptive preliminary report / send to a sarcoma center
- *It depends on:* age, bone and site, growth pattern on imaging, fracture healing, infection signs, working diagnosis
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: bone cancer; CAP: bone tumor biopsy protocol
- <sub>`pathol-225`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Specimen identity and quality</b> (6)</summary>

**Reject this mislabeled or unlabeled specimen, or accept it after the collector confirms identity?**

- *When:* Triage · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* reject and recollect / accept irreplaceable sample with documented confirmation / prove identity by DNA test
- *It depends on:* whether it can be collected again, which identifiers conflict, collector available to confirm, test urgency, blood bank or other use
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CLSI: specimen labels; CAP: laboratory accreditation checklists
- <sub>`pathol-050`, checked by an AI acting as a specialist</sub>

**Test a hard-to-repeat sample that came late, warm or in the wrong container?**

- *When:* Triage · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* run everything still valid with a warning / reject and recollect / ask the doctor, then run chosen tests only
- *It depends on:* sample type, hours in transit, fixative or additive, tests requested, risk of repeating the procedure, antibiotics since
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA/ASM: use of the microbiology laboratory; CLSI: specimen collection and transport
- *Documents:* [Guide to Utilization of the Microbiology Laboratory for Diagnosis of Infectious Diseases: 2024…](https://doi.org/10.1093/cid/ciae104) (2024)
- <sub>`pathol-226`, checked by an AI acting as a specialist</sub>

**Which test runs first when a small sample cannot cover every order?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* ask the doctor to rank and run in that order / run by the lab's set priority list / recollect for the rest
- *It depends on:* most urgent diagnosis, volume needed per test, child or hard draw, spinal fluid or blood, chance of a second sample, small-volume methods available
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CLSI: blood collection; IDSA/ASM: use of the microbiology laboratory
- *Documents:* [Guide to Utilization of the Microbiology Laboratory for Diagnosis of Infectious Diseases: 2024…](https://doi.org/10.1093/cid/ciae104) (2024)
- <sub>`pathol-227`, checked by an AI acting as a specialist</sub>

**Could this blood result belong to another patient because the tube was switched?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* release result / hold and recollect now / hold every test from that draw and check the other patient drawn at that time
- *It depends on:* change from prior results, red cell size, creatinine trend, blood group on file, collection time and place, transfusion since last test
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* CLSI: delta checks; CAP: laboratory accreditation checklists
- <sub>`pathol-051`, checked by an AI acting as a specialist</sub>

**Does a stray cancer fragment on this slide belong to the patient or to another case?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* recut and re-examine the block / DNA identity test / second pathologist review / report as contaminant with a comment
- *It depends on:* fragment's position and plane, other blocks cut that day, match with the patient's tissue, imaging and scope findings, tissue left, surgery planned
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CAP: laboratory accreditation checklists; CAP: interpretive diagnostic error reduction
- *Documents:* [Interpretive Diagnostic Error Reduction: Guideline Update from the College of American…](https://doi.org/10.5858/arpa.2026-0016-cp) (2026)
- <sub>`pathol-228`, checked by an AI acting as a specialist</sub>

**Does this scanned slide need rescanning or recutting before the pathologist reads it?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* accept image / rescan slide / recut or recoverslip slide / read the glass slide instead
- *It depends on:* blurred areas, missing or clipped tissue, striping, air bubbles, pen marks, stain quality
- *AI:* ■ acts. Today: authorized product, such as Aperio iQC DX Software
- *Guidance to check:* CAP: whole slide imaging validation
- <sub>`pathol-052`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Stem cell collection</b> (1)</summary>

**Start stem cell collection today, add a mobilizing drug or wait when the count is low?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* start collecting today / add plerixafor or motixafortide and collect next day / wait another day on growth factor / stop and try again later
- *It depends on:* stem cell count in blood, cells needed for the planned transplants, white cell count, past lenalidomide or radiation, platelet count, machine and freezer slots
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASTCT: stem cell mobilization; FDA: plerixafor label
- <sub>`pathol-266`, draft</sub>

</details>

<details>
<summary><b>Stored tissue</b> (2)</summary>

**Send the last tissue block away for a trial or outside test, or keep it here?**

- *When:* Hand over and follow up · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Send the block with a return date / Send cut slides / Keep it and offer scanned images
- *It depends on:* tissue left, future treatment tests, patient consent, legal hold, cut slides accepted instead, return date promised
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* CAP: retention of laboratory records and materials
- <sub>`pathol-310`, draft</sub>

**Give a removed body part, implant or placenta back to the patient who asks?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Release it with safety advice and a signed form / Release to a funeral home / Keep it and explain why
- *It depends on:* type of tissue, infection or chemical risk, tests finished, legal case or device recall, faith or culture, state law
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* CAP: release of specimens to patients; FDA: explanted device return
- <sub>`pathol-311`, draft</sub>

</details>

<details>
<summary><b>Susceptibility testing</b> (3)</summary>

**Which test for aztreonam combinations when bacteria make a metallo-enzyme?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* test aztreonam-avibactam directly / test aztreonam with ceftazidime-avibactam by disk elution / send to a reference lab and start treatment meanwhile
- *It depends on:* enzyme found, organism, aztreonam-avibactam stocked, test cleared for this product, cefiderocol result, infection site and severity
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CLSI: antimicrobial susceptibility testing; IDSA: resistant gram-negative infections
- *Documents:* [Infectious Diseases Society of America 2026 Guidance on the Treatment of…](https://doi.org/10.1093/cid/ciag481) (2026)
- <sub>`pathol-229`, checked by an AI acting as a specialist</sub>

**Release a very rare or impossible-looking resistance result, or repeat it first?**

- *When:* Diagnose · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* phone as provisional and repeat by a second method / hold this drug only and release the rest / send to a public health lab
- *It depends on:* organism and drug pair, pure growth, prior isolates, current antibiotic, patient's condition, second test method available
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CLSI: antimicrobial susceptibility testing; CDC: antimicrobial resistance laboratory network
- <sub>`pathol-230`, checked by an AI acting as a specialist</sub>

**Show or hide results for broad antibiotics when narrower drugs work?**

- *When:* Diagnose · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* hide them with a note to call / release all results / release after stewardship team review
- *It depends on:* infection site, sepsis, drug allergy, pregnancy or child, kidney function, organism likely to turn resistant
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CLSI: antimicrobial susceptibility testing; IDSA/SHEA: antibiotic stewardship
- <sub>`pathol-231`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Therapeutic apheresis</b> (11)</summary>

**Approve plasma exchange when the diagnosis falls outside the well-supported indications?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* approve a fixed trial with a stopping point / decline and advise another treatment / second opinion from an apheresis center
- *It depends on:* diagnosis and guideline category, organ at risk, treatments tried, antibody or toxin to remove, line and bleeding risk, stopping point
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASFA: therapeutic apheresis
- *Documents:* [Guidelines on the Use of Therapeutic Apheresis in Clinical Practice-Evidence-Based Approach…](https://doi.org/10.1002/jca.70141) (2026)
- <sub>`pathol-232`, checked by an AI acting as a specialist</sub>

**Remove white cells by machine for a very high leukemia count with symptoms, or rely on drugs alone?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* drugs alone to lower the count / white cell removal plus drugs / transfer to a center that can do it
- *It depends on:* white cell count and blast type, breathing or brain symptoms, promyelocytic leukemia suspected, clotting tests, line access, time to chemotherapy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASFA: therapeutic apheresis; NCCN: acute myeloid leukemia
- *Documents:* [Guidelines on the Use of Therapeutic Apheresis in Clinical Practice-Evidence-Based Approach…](https://doi.org/10.1002/jca.70141) (2026)
- <sub>`pathol-068`, checked by an AI acting as a specialist</sub>

**Do this plasma exchange in the ICU, on a ward or in the outpatient unit?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* ICU bed / ward or apheresis unit with monitoring / outpatient sessions
- *It depends on:* blood pressure and breathing, diagnosis and speed of decline, line type, plasma or albumin replacement, travel distance, trained nurse cover
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASFA: therapeutic apheresis
- <sub>`pathol-268`, draft</sub>

**Transfer first or start plasma for suspected thrombotic purpura when this hospital has no exchange machine?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* transfer at once with steroids started / plasma infusion plus steroids while transfer is arranged / add caplacizumab before transfer on specialist advice
- *It depends on:* PLASMIC score, platelet count and red cell fragments, confusion or heart signs, transfer time and crew, fluid overload risk, steroids and caplacizumab on site
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ISTH: thrombotic thrombocytopenic purpura; ASFA: therapeutic apheresis
- <sub>`pathol-269`, draft</sub>

**Delay plasma exchange because the patient took an ACE inhibitor today?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* wait until the drug has cleared / go ahead with plasma and close watch / switch blood pressure drug before the next session
- *It depends on:* time and half-life of last dose, danger of waiting, albumin or plasma replacement, kidney function, blood pressure, past flushing reaction
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASFA: therapeutic apheresis; FDA: ACE inhibitor labels
- *Documents:* [Guidelines on the Use of Therapeutic Apheresis in Clinical Practice-Evidence-Based Approach…](https://doi.org/10.1002/jca.70141) (2026)
- <sub>`pathol-233`, checked by an AI acting as a specialist</sub>

**Fill the apheresis circuit with donor red cells before treating a small child?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* red cell prime / albumin or saline prime / defer to a children's apheresis center
- *It depends on:* weight and blood volume, share of blood outside the body, hemoglobin, heart or lung illness, red cell antibodies, urgency
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASFA: therapeutic apheresis
- *Documents:* [Guidelines on the Use of Therapeutic Apheresis in Clinical Practice-Evidence-Based Approach…](https://doi.org/10.1002/jca.70141) (2026)
- <sub>`pathol-234`, checked by an AI acting as a specialist</sub>

**Replace with albumin or plasma during this plasma exchange?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* albumin / plasma for the whole exchange / albumin with plasma at the end / albumin plus cryoprecipitate when fibrinogen is low
- *It depends on:* diagnosis, especially thrombotic thrombocytopenic purpura, fibrinogen, bleeding or recent biopsy, sessions close together, liver failure, plasma allergy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASFA: therapeutic apheresis
- *Documents:* [Guidelines on the Use of Therapeutic Apheresis in Clinical Practice-Evidence-Based Approach…](https://doi.org/10.1002/jca.70141) (2026)
- <sub>`pathol-235`, checked by an AI acting as a specialist</sub>

**Which end point to set for regular red cell exchange in sickle cell disease?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* lower sickle percent before next session / fixed final hematocrit / remove cells first to save units / longer gaps when stable
- *It depends on:* stroke or other reason, sickle percent before each session, hematocrit, iron load, antibodies, units used, gaps between sessions
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASH: transfusion support in sickle cell disease; ASFA: therapeutic apheresis
- *Documents:* [Guidelines on the Use of Therapeutic Apheresis in Clinical Practice-Evidence-Based Approach…](https://doi.org/10.1002/jca.70141) (2026); [Variation in Chronic Automated Red Cell Exchange Practices for Sickle Cell Disease: Insights…](https://doi.org/10.1002/jca.70146) (2026)
- <sub>`pathol-236`, checked by an AI acting as a specialist</sub>

**Which vein access for plasma exchange: arm veins, temporary neck line or implanted port?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Arm veins with ultrasound help / Temporary central line / Long-term tunneled line or port
- *It depends on:* arm vein size, number of sessions planned, urgency, bleeding risk, infection risk, outpatient or inpatient
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASFA: vascular access for apheresis
- <sub>`pathol-320`, draft</sub>

**Slow the machine, give calcium or stop when tingling starts during apheresis?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* slow the citrate rate and give calcium by mouth / give calcium by vein and go on / stop the procedure
- *It depends on:* ionized calcium, spasm or ECG change, citrate rate, plasma as replacement, liver failure, blood pressure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASFA: therapeutic apheresis
- *Documents:* [Guidelines on the Use of Therapeutic Apheresis in Clinical Practice-Evidence-Based Approach…](https://doi.org/10.1002/jca.70141) (2026)
- <sub>`pathol-237`, checked by an AI acting as a specialist</sub>

**Stop plasma exchange after the planned course, space it out or carry on?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* stop and watch / space out sessions / continue the same schedule / change to drug treatment
- *It depends on:* disease marker trend, strength or organ function, sessions done, relapse after earlier stop, infection or line problems, other drugs now working
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASFA: therapeutic apheresis
- *Documents:* [Guidelines on the Use of Therapeutic Apheresis in Clinical Practice-Evidence-Based Approach…](https://doi.org/10.1002/jca.70141) (2026)
- <sub>`pathol-238`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Thyroid needle samples</b> (3)</summary>

**Add calcitonin testing when thyroid needle cells hint at medullary cancer?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* calcitonin stain on cell block / calcitonin in the needle wash / blood calcitonin / gene panel including RET
- *It depends on:* cell pattern, amyloid, blood calcitonin and CEA, family history or RET change, leftover cells, neck nodes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATA: medullary thyroid cancer
- *Documents:* [Revised American Thyroid Association guidelines for the management of medullary thyroid…](https://doi.org/10.1089/thy.2014.0335) (2015)
- <sub>`pathol-239`, checked by an AI acting as a specialist</sub>

**Rush a BRAF test tonight when a thyroid sample looks like anaplastic cancer?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* rush BRAF stain while the full panel runs / blood gene test now / full gene panel alone / core biopsy for more tissue
- *It depends on:* airway narrowing, growth over weeks, tumor cells left, stains excluding lymphoma, fitness for treatment, lab turnaround
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ATA: anaplastic thyroid cancer
- *Documents:* [2021 American Thyroid Association Guidelines for Management of Patients with Anaplastic…](https://doi.org/10.1089/thy.2020.0944) (2021)
- <sub>`pathol-240`, checked by an AI acting as a specialist</sub>

**Call this thyroid needle sample atypia of undetermined significance, or raise or lower the category?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* report as atypia / report as follicular neoplasm / report as benign with a note / second cytopathologist before sign-out
- *It depends on:* nuclear changes, small follicle pattern, cell number, blood and drying artifact, ultrasound risk, earlier samples
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATA: thyroid nodules; American Society of Cytopathology: thyroid cytology
- *Documents:* [The 2023 Bethesda System for Reporting Thyroid Cytopathology](https://doi.org/10.1089/thy.2023.0141) (2023)
- <sub>`pathol-241`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Tissue processing</b> (3)</summary>

**Does this routine surgical specimen need a microscope, or only a look by eye?**

- *When:* Choose tests · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Look by eye and describe / Take sample sections / Process it all
- *It depends on:* specimen type, surgeon's concern, unusual look or texture, patient age, past cancer, hospital's exempt list
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CAP: gross-only specimen policy
- <sub>`pathol-305`, draft</sub>

**Cut extra slides from a tiny biopsy at the start, or after the first look?**

- *When:* Diagnose · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Cut extra levels up front / Cut levels only if needed / Save unstained slides at the first cut
- *It depends on:* amount of tissue, target lesion size, gene or stain tests likely, organ sampled, block already trimmed, turnaround needed
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CAP: small biopsy handling; American Society of Cytopathology: small specimen processing
- *Documents:* [Optimizing cytology and small biopsy specimen processing for ancillary studies:…](https://doi.org/10.1016/j.jasc.2025.06.002) (2025)
- <sub>`pathol-303`, draft</sub>

**Process this large specimen tonight, or let it fix until tomorrow?**

- *When:* Diagnose · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Process tonight / Slice it and fix until tomorrow / Process small key pieces tonight and the rest later
- *It depends on:* specimen size and fat, hours in fixative, receptor or gene tests planned, surgery date, treatment waiting, weekend ahead
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO/CAP: receptor testing fixation; CAP: laboratory accreditation
- <sub>`pathol-304`, draft</sub>

</details>

<details>
<summary><b>Transfusion reaction</b> (6)</summary>

**Which tests when a transfusion may have destroyed red cells?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* label check, plasma color and direct antiglobulin test / add repeat typing, antibody screen and crossmatch / add hemolysis, kidney and clotting tests
- *It depends on:* label and wristband check, plasma color before and after, direct antiglobulin test, dark urine, blood pressure and fever, volume given
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AABB: standards for blood banks; AABB: circular of information for blood components
- *Documents:* [Circular of Information for the Use of Human Blood and Blood Components](https://www.aabb.org/docs/default-source/default-document-library/resources/circular-of-information-watermark.pdf?sfvrsn=7f5d28ab_5)
- <sub>`pathol-242`, checked by an AI acting as a specialist</sub>

**Transfuse in sickle cell disease after a past delayed hemolytic reaction, and with preventive immune drugs?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* avoid transfusion and support with other treatment / transfuse extended-matched blood with close watch / give preventive immune drugs, then transfuse matched blood
- *It depends on:* severity of the earlier reaction, how dangerous the anemia is now, red cell antibodies now and in the past, matched units available, heart or lung strain, infection risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASH: transfusion support in sickle cell disease
- *Documents:* [American Society of Hematology 2020 guidelines for sickle cell disease: transfusion support](https://doi.org/10.1182/bloodadvances.2019001143) (2020)
- <sub>`pathol-258`, draft</sub>

**Avoid group B plasma and platelets for a patient with alpha-gal meat allergy?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* no change to blood selection / choose group O or A plasma-rich products when possible / washed or plasma-reduced units after a severe reaction
- *It depends on:* past reaction and its severity, patient's blood group, component needed, urgency, group O or A stock, alpha-gal antibody level
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AABB: alpha-gal syndrome and transfusion
- *Documents:* [Association Bulletins (active list)](https://www.aabb.org/news-resources/resources/association-bulletins) (2026)
- <sub>`pathol-243`, checked by an AI acting as a specialist</sub>

**Quarantine sister units from the same donor after a suspected septic or lung injury reaction?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* call supplier and quarantine now / quarantine own stock while cultures run / close as unrelated after director review
- *It depends on:* time from transfusion to symptoms, Gram stain of bag, chest imaging, oxygen level, sister units issued, blood pressure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AABB: standards for blood banks; FDA: blood establishment requirements
- *Documents:* [Circular of Information for the Use of Human Blood and Blood Components](https://www.aabb.org/docs/default-source/default-document-library/resources/circular-of-information-watermark.pdf?sfvrsn=7f5d28ab_5)
- <sub>`pathol-054`, checked by an AI acting as a specialist</sub>

**Stop the unit for good after a new fever, or restart it once tests are done?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* stop and send full workup / stop and culture unit and patient / restart only after hemolysis is excluded
- *It depends on:* temperature rise, chills, blood pressure, back pain or dark urine, starting fever, product type
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AABB: standards for blood banks; CDC: hemovigilance
- *Documents:* [Circular of Information for the Use of Human Blood and Blood Components](https://www.aabb.org/docs/default-source/default-document-library/resources/circular-of-information-watermark.pdf?sfvrsn=7f5d28ab_5)
- <sub>`pathol-053`, checked by an AI acting as a specialist</sub>

**Report this death to FDA as possibly caused by transfusion?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* report now while investigating / urgent director review, then report if a link is possible / record as unrelated with reasons
- *It depends on:* time from transfusion, breathing or blood pressure change, label check and lab results, bag culture, other cause of death, autopsy
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* FDA: transfusion and donation fatality reporting; AABB: circular of information for blood components
- *Documents:* [Circular of Information for the Use of Human Blood and Blood Components](https://www.aabb.org/docs/default-source/default-document-library/resources/circular-of-information-watermark.pdf?sfvrsn=7f5d28ab_5)
- <sub>`pathol-244`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Transplant biopsy</b> (5)</summary>

**Stain a kidney transplant biopsy for BK virus before calling it cell rejection?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* stain before the report / phone a preliminary result and stain at once / report rejection on routine slides
- *It depends on:* virus level in blood, tubule nuclei, inflammation pattern, immune drug levels, time since transplant, past BK disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* The Transplantation Society: BK polyomavirus in kidney transplantation; Banff Foundation: kidney transplant pathology
- *Documents:* [The Second International Consensus Guidelines on the Management of BK Polyomavirus in Kidney…](https://doi.org/10.1097/tp.0000000000004976) (2024)
- <sub>`pathol-245`, checked by an AI acting as a specialist</sub>

**Biopsy a deceased donor kidney before offering it, or judge it without a biopsy?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* offer on donor facts and pump readings without a biopsy / biopsy read by a kidney pathologist / remote expert reading or repeat biopsy when the first looks poor
- *It depends on:* donor profile index, creatinine trend with urine output or dialysis, donor age with diabetes or high blood pressure, cold storage time, kidney pathologist on call, pump readings
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* OPTN: deceased donor organ procurement
- *Documents:* [Reproducibility of Deceased Donor Kidney Procurement Biopsies](https://doi.org/10.2215/CJN.09170819) (2020); [Rethinking procurement biopsy in donors with normal renal function: A barrier to kidney…](https://doi.org/10.5500/wjt.v16.i2.118088) (2026)
- <sub>`pathol-255`, draft</sub>

**Is this kidney transplant biopsy antibody-mediated rejection when the C4d stain is negative?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* report as antibody-mediated rejection / report as probable and ask for antibody test / report vessel inflammation of unclear cause / add gene expression test on the tissue
- *It depends on:* capillary and glomerular inflammation, donor-specific antibody, C4d stain, time since transplant, BK virus stain, creatinine trend
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* Banff Foundation: kidney transplant pathology
- *Documents:* [The Banff 2022 Kidney Meeting Report: Reappraisal of microvascular inflammation and the role…](https://doi.org/10.1016/j.ajt.2023.10.016) (2024); [The Banff 2024 Kidney Meeting Report: Rejection as a spectrum of phenotypes and focus on…](https://doi.org/10.1016/j.ajt.2026.01.018) (2026)
- <sub>`pathol-069`, checked by an AI acting as a specialist</sub>

**Report antibody rejection in a lung transplant biopsy, or describe injury and ask for more tests?**

- *When:* Diagnose · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* report as antibody rejection / report injury pattern and ask for antibody tests / rule out infection first / joint case review
- *It depends on:* lung function fall, capillary inflammation, C4d stain, donor-specific antibody, cultures, time since transplant
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ISHLT: lung antibody-mediated rejection
- *Documents:* [International Society for Heart and Lung Transplantation Scientific Statement on pulmonary…](https://doi.org/10.1016/j.healun.2026.04.019) (2026)
- <sub>`pathol-246`, checked by an AI acting as a specialist</sub>

**Report this donor liver frozen section alone tonight, or get remote review by a liver pathologist first?**

- *When:* Diagnose · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* report findings to the surgeon now / remote expert review first / ask for a biopsy from another lobe
- *It depends on:* large-droplet fat percent, scarring, cell death, donor age and cold time, freezing artifact, reader experience
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Banff Foundation: fat in donor livers
- <sub>`pathol-070`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Transplant compatibility testing</b> (2)</summary>

**Accept a donor kidney or heart on a virtual crossmatch, or wait for a physical one?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* proceed on the virtual crossmatch / wait for a flow crossmatch / proceed and run the flow crossmatch alongside / decline the offer
- *It depends on:* recipient HLA antibodies and their strength, date of last antibody test, recent transfusion or pregnancy, donor HLA typing detail, cold storage time, past transplants
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* OPTN: histocompatibility policy; ASHI: histocompatibility testing standards
- <sub>`pathol-247`, checked by an AI acting as a specialist</sub>

**List a weak HLA antibody as a reason to refuse donors, or keep the donor pool wider?**

- *When:* Risk and prognosis · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* list it as unacceptable / leave it off and crossmatch each offer / retest diluted or treated serum before deciding
- *It depends on:* antibody strength and trend, complement binding, same mismatch in an earlier transplant, past pregnancy or transfusion, share of donors excluded, medical urgency and months waiting
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* OPTN: histocompatibility policy; ASHI: histocompatibility testing standards
- <sub>`pathol-254`, draft</sub>

</details>

<details>
<summary><b>Urine and stool testing</b> (3)</summary>

**Refuse a stool sample for C. difficile testing when it is formed or laxatives were given?**

- *When:* Triage · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* reject with a comment / call the ward, then test if illness is severe / test every sample
- *It depends on:* stool form, number of loose stools, laxative or tube feeding, age under two, bowel blockage or severe illness, test in the past week
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA/SHEA: C. difficile infection; ACG: C. difficile infection
- *Documents:* [Clinical Practice Guidelines for Clostridium difficile Infection in Adults and Children: 2017…](https://doi.org/10.1093/cid/cix1085) (2018)
- <sub>`pathol-248`, checked by an AI acting as a specialist</sub>

**Culture a urine sample when few or no white cells are seen in it?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* cancel the culture / culture anyway / keep the sample and ask about symptoms
- *It depends on:* urinary symptoms or fever, pregnancy, urology procedure planned, low white blood cells, catheter, infant or toddler
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA/ASM: use of the microbiology laboratory; IDSA: asymptomatic bacteriuria
- *Documents:* [Guide to Utilization of the Microbiology Laboratory for Diagnosis of Infectious Diseases: 2024…](https://doi.org/10.1093/cid/ciae104) (2024); [Clinical Practice Guideline for the Management of Asymptomatic Bacteriuria: 2019 Update by the…](https://doi.org/10.1093/cid/ciy1121) (2019)
- <sub>`pathol-249`, checked by an AI acting as a specialist</sub>

**Does this urine culture plate show growth that needs identification?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* report no significant growth / identify and test the organism / ask for a new sample
- *It depends on:* colony count, number of colony types, collection method, pregnancy, symptoms, urologic procedure planned
- *AI:* ● recommends. Today: authorized product, such as APAS Independence with Urine Analysis Module
- *Guidance to check:* IDSA/ASM: use of the microbiology laboratory; IDSA: asymptomatic bacteriuria
- *Documents:* [Guide to Utilization of the Microbiology Laboratory for Diagnosis of Infectious Diseases: 2024…](https://doi.org/10.1093/cid/ciae104) (2024); [Clinical Practice Guideline for the Management of Asymptomatic Bacteriuria: 2019 Update by the…](https://doi.org/10.1093/cid/ciy1121) (2019)
- <sub>`pathol-055`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Urine drug testing</b> (4)</summary>

**Add a fentanyl test when the emergency urine drug screen is negative or lacks one?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* add a fentanyl immunoassay / send a broad mass spectrometry panel / treat on signs without more testing
- *It depends on:* overdose signs and naloxone response, child or trauma patient, hospital-given fentanyl, local drug supply, send-out time, effect on care tonight
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADLM: drugs of misuse testing in the emergency department
- *Documents:* [ADLM Guidance Document on Laboratory Testing for Drugs of Misuse to Support the Emergency…](https://doi.org/10.1093/jalm/jfaf172) (2026)
- <sub>`pathol-250`, checked by an AI acting as a specialist</sub>

**Which newborn sample to test for drug exposure before birth, or none at all?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* talk with the parent and do no test / newborn urine / meconium / umbilical cord tissue
- *It depends on:* baby's withdrawal signs, parent's consent, hospital drugs given in labor, hours since birth, state reporting law, parent's own history or test
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AAP: neonatal opioid withdrawal syndrome; ACOG: opioid use in pregnancy
- *Documents:* [Neonatal Opioid Withdrawal Syndrome (Clinical Report)](https://oregonperinatalcollaborative.org/wp-content/uploads/2025/10/AA-of-Peds_Neonatal_Opioid_Withdrawal_Syndrome.pdf)
- <sub>`pathol-251`, checked by an AI acting as a specialist</sub>

**Report or recollect a urine drug sample that looks watered down or tampered with?**

- *When:* Diagnose · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* report as dilute with a neutral comment / report as invalid or substituted when checks fail / recollect the same day / switch to an oral fluid sample
- *It depends on:* urine creatinine and specific gravity, temperature, acidity or oxidant test, diuretics or pregnancy, purpose of testing, earlier results
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SAMHSA: workplace drug testing; ASAM: drug testing in addiction medicine
- <sub>`pathol-252`, checked by an AI acting as a specialist</sub>

**Send an unexpected urine drug screen for confirmation before anyone acts on it?**

- *When:* Diagnose · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* confirm by mass spectrometry / accept screen after patient explains / recollect observed sample
- *It depends on:* drug found or missing, prescribed medicines, cross-reacting drugs, urine creatinine, stakes such as custody or discharge, last dose
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ADLM: laboratory testing in pain management; ASAM: drug testing in addiction medicine
- *Documents:* [ADLM Guidance Document on Laboratory Testing for Drugs of Misuse to Support the Emergency…](https://doi.org/10.1093/jalm/jfaf172) (2026)
- <sub>`pathol-056`, checked by an AI acting as a specialist</sub>

</details>

## Documents behind this page

166 of 318 decisions name a document. When one of these changes, the decisions that use it need another look.

<details>
<summary>See all 127 documents</summary>

| Document | From | Decisions | How far AI read it |
| :--- | :--- | ---: | :--- |
| [PROPOSED Standards for Blood Banks and Transfusion Services, 35th Edition](https://www.aabb.org/docs/default-source/default-document-library/standards/proposed-35th-edition-of-standards-for-blood-banks-and-transfusion-services.pdf?sfvrsn=d63e17a_5) (2025) | AABB | 16 | AI opened the full text |
| [Guide to Utilization of the Microbiology Laboratory for Diagnosis of Infectious Diseases: 2024 Update by the Infectious Diseases Society of America (IDSA) and the American Society for Microbiology (ASM)](https://doi.org/10.1093/cid/ciae104) (2024) | IDSA/ASM | 14 | AI read the summary |
| [Circular of Information for the Use of Human Blood and Blood Components](https://www.aabb.org/docs/default-source/default-document-library/resources/circular-of-information-watermark.pdf?sfvrsn=7f5d28ab_5) | AABB and others | 11 | AI opened the full text |
| [Guidelines on the Use of Therapeutic Apheresis in Clinical Practice-Evidence-Based Approach From the Writing Committee of the American Society for Apheresis: The Tenth Special Issue](https://doi.org/10.1002/jca.70141) (2026) | ASFA | 8 | AI read the summary |
| [Interpretive Diagnostic Error Reduction: Guideline Update from the College of American Pathologists in Collaboration With the Association of Directors of Anatomic and Subspecialty Pathology](https://doi.org/10.5858/arpa.2026-0016-cp) (2026) | CAP/ADASP | 7 | AI read the summary |
| [Association Bulletins (active list)](https://www.aabb.org/news-resources/resources/association-bulletins) (2026) | AABB | 3 | AI opened the full text |
| [Collection and Handling of Thoracic Small Biopsy and Cytology Specimens for Ancillary Studies: Guideline From the College of American Pathologists in Collaboration With the American College of Chest Physicians, Association for Molecular Pathology, American Society of Cytopathology, American Thoracic Society, Pulmonary Pathology Society, Papanicolaou Society of Cytopathology, Society of Interventional Radiology, and Society of Thoracic Radiology](https://doi.org/10.5858/arpa.2020-0119-cp) (2020) | CAP with CHEST, AMP, ASC, ATS and others | 3 | AI read the summary |
| [Guideline No. 448: Prevention of Rh D Alloimmunization](https://doi.org/10.1016/j.jogc.2024.102449) (2024) | SOGC | 3 | AI read the summary |
| [Human Epidermal Growth Factor Receptor 2 Testing in Breast Cancer: ASCO-College of American Pathologists Guideline Update](https://doi.org/10.1200/jco.22.02864) (2023) | ASCO/CAP | 3 | AI read the summary |
| [Infectious Diseases Society of America 2026 Guidance on the Treatment of Antimicrobial-Resistant Gram-Negative Infections](https://doi.org/10.1093/cid/ciag481) (2026) | IDSA | 3 | AI read the summary |
| [Obstetric and Newborn Weak D-Phenotype RBC Testing and Rh Immune Globulin Management Recommendations: Lessons From a Blinded Specimen-Testing Survey of 81 Transfusion Services](https://doi.org/10.5858/arpa.2021-0250-cp) (2023) | US survey authors (Arch Pathol Lab Med) | 3 | AI read the summary |
| [2019 ASCCP Risk-Based Management Consensus Guidelines for Abnormal Cervical Cancer Screening Tests and Cancer Precursors](https://doi.org/10.1097/lgt.0000000000000525) (2020) | ASCCP | 2 | AI opened the full text |
| [AACC/NKF Guidance Document on Improving Equity in Chronic Kidney Disease Care](https://doi.org/10.1093/jalm/jfad022) (2023) | AACC/NKF | 2 | AI read the summary |
| [ACG Clinical Guideline Update: Ulcerative Colitis in Adults](https://doi.org/10.14309/ajg.0000000000003463) (2025) | ACG | 2 | AI read the summary |
| [ADLM Guidance Document on Laboratory Testing for Drugs of Misuse to Support the Emergency Department](https://doi.org/10.1093/jalm/jfaf172) (2026) | ADLM | 2 | AI read the summary |
| [American Society of Hematology 2020 guidelines for sickle cell disease: transfusion support](https://doi.org/10.1182/bloodadvances.2019001143) (2020) | ASH | 2 | AI opened the full text |
| [CDC Laboratory Recommendations for Syphilis Testing, United States, 2024](https://doi.org/10.15585/mmwr.rr7301a1) (2024) | CDC | 2 | AI opened the full text |
| [Choosing Wisely: Five Things Physicians and Patients Should Question](https://www.aabb.org/pbm/Documents/Choosing-Wisely-Five-Things-Physicians-and-Patients-Should-Question.PDF) | AABB | 2 | AI saw it only in search results |
| [Clinical Practice Guideline for the Management of Asymptomatic Bacteriuria: 2019 Update by the Infectious Diseases Society of America](https://doi.org/10.1093/cid/ciy1121) (2019) | IDSA | 2 | AI read the summary |
| [Diagnosis and management of prolactin-secreting pituitary adenomas: a Pituitary Society international Consensus Statement](https://doi.org/10.1038/s41574-023-00886-5) (2023) | Pituitary Society | 2 | AI read the summary |
| [Estrogen and Progesterone Receptor Testing in Breast Cancer: American Society of Clinical Oncology/College of American Pathologists Guideline Update](https://doi.org/10.5858/arpa.2019-0904-sa) (2020) | ASCO/CAP | 2 | AI read the summary |
| [ICSH Guidance on Bone Marrow Examination and Reporting](https://doi.org/10.1111/ijlh.70214) (2026) | ICSH | 2 | AI read the summary |
| [Laboratory Workup of Lymphoma in Adults (guideline announcement)](https://www.businesswire.com/news/home/20201111005041/en/CAP-and-ASCP-Announce-Laboratory-Workup-of-Lymphoma-in-Adults-Guideline) (2020) | CAP/ASCP | 2 | AI saw it only in search results |
| [Mayo Clinic/Renal Pathology Society Consensus Report on Pathologic Classification, Diagnosis, and Reporting of GN](https://doi.org/10.1681/asn.2015060612) (2016) | Mayo Clinic/Renal Pathology Society | 2 | AI read the summary |
| [Mismatch Repair and Microsatellite Instability Testing for Immune Checkpoint Inhibitor Therapy: ASCO Endorsement of College of American Pathologists Guideline](https://doi.org/10.1200/jco.22.02462) (2023) | ASCO/CAP | 2 | AI read the summary |
| [New protections in checklist for patients, donors, and blood](https://www.captodayonline.com/new-protections-in-checklist-for-patients-donors-and-blood/) (2026) | CAP TODAY | 2 | AI opened the full text |
| [Official American Thoracic Society/Infectious Diseases Society of America/Centers for Disease Control and Prevention Clinical Practice Guidelines: Diagnosis of Tuberculosis in Adults and Children](https://doi.org/10.1093/cid/ciw694) (2017) | ATS/IDSA/CDC | 2 | AI read the summary |
| [Optimizing cytology and small biopsy specimen processing for ancillary studies: recommendations from the American Society of Cytopathology taskforce](https://doi.org/10.1016/j.jasc.2025.06.002) (2025) | ASC | 2 | AI read the summary |
| [Platelet Transfusion: 2025 AABB and ICTMG International Clinical Practice Guidelines](https://doi.org/10.1001/jama.2025.7529) (2025) | AABB/ICTMG | 2 | AI read the summary |
| [Recommendations for Reducing the Risk of Transfusion-Transmitted Hepatitis B Virus](https://www.fda.gov/media/187587/download) (2026) | FDA | 2 | AI opened the full text |
| [The 2019 Genitourinary Pathology Society (GUPS) White Paper on Contemporary Grading of Prostate Cancer](https://doi.org/10.5858/arpa.2020-0015-ra) (2021) | GUPS | 2 | AI read the summary |
| [The 2019 International Society of Urological Pathology (ISUP) Consensus Conference on Grading of Prostatic Carcinoma](https://doi.org/10.1097/pas.0000000000001497) (2020) | ISUP | 2 | AI read the summary |
| [The National Association of Medical Examiners (NAME) Position Paper: Postmortem genetic testing in forensic pathology cases](https://name.memberclicks.net/assets/docs/Postmortem%20Genetic%20Testing%20in%20Forensic%20Pathology%20Cases%2010-17-2025.pdf) (2025) | NAME | 2 | AI saw it only in search results |
| [2019 ASCCP Risk-Based Management Consensus Guidelines: Updates Through 2023](https://doi.org/10.1097/lgt.0000000000000788) (2024) | ASCCP | 1 | AI read the summary |
| [2020 APHRS/HRS expert consensus statement on the investigation of decedents with sudden unexplained death and patients with sudden cardiac arrest, and of their families](https://doi.org/10.1002/joa3.12449) (2021) | APHRS/HRS | 1 | AI saw it only in search results |
| [2021 American Thyroid Association Guidelines for Management of Patients with Anaplastic Thyroid Cancer](https://doi.org/10.1089/thy.2020.0944) (2021) | ATA | 1 | AI read the summary |
| [2023 ACC Expert Consensus Decision Pathway on Comprehensive Multidisciplinary Care for the Patient With Cardiac Amyloidosis: A Report of the American College of Cardiology Solution Set Oversight Committee](https://doi.org/10.1016/j.jacc.2022.11.022) (2023) | ACC | 1 | AI saw it only in search results |
| [2026 Updates to the Diagnosis and Treatment of Non-muscle Invasive Bladder Cancer: AUA/SUO Guideline](https://doi.org/10.1097/ju.0000000000005280) (2027) | AUA/SUO | 1 | AI read the summary |
| [510(k) K243144: X100 with Full Field Peripheral Blood Smear (PBS) Application](https://www.accessdata.fda.gov/cdrh_docs/pdf24/K243144.pdf) (2025) | FDA | 1 | AI saw it only in search results |
| [A Diagnostic Stewardship Intervention To Improve Blood Culture Use among Adult Nonneutropenic Inpatients: the DISTRIBUTE Study](https://doi.org/10.1128/JCM.01053-20) (2020) | DISTRIBUTE study | 1 | AI read the summary |
| [AACC Guidance Document on Laboratory Investigation of Acute Kidney Injury](https://doi.org/10.1093/jalm/jfab020) (2021) | AACC | 1 | AI read the summary |
| [AASLD Practice Guidance on prevention, diagnosis, and treatment of hepatocellular carcinoma](https://doi.org/10.1097/hep.0000000000000466) (2023) | AASLD | 1 | AI opened the full text |
| [AASLD Practice Guidance on the clinical assessment and management of nonalcoholic fatty liver disease](https://doi.org/10.1097/hep.0000000000000323) (2023) | AASLD | 1 | AI opened the full text |
| [AASLD practice guidance on drug, herbal, and dietary supplement-induced liver injury](https://doi.org/10.1002/hep.32689) (2023) | AASLD | 1 | AI opened the full text |
| [ACG Clinical Guideline: Diagnosis and Management of Pancreatic Cysts](https://doi.org/10.1038/ajg.2018.14) (2018) | ACG | 1 | AI read the summary |
| [ACG Clinical Guideline: Focal Liver Lesions](https://doi.org/10.14309/ajg.0000000000002857) (2024) | ACG | 1 | AI read the summary |
| [ACOG Clinical Practice Update: Paternal and Fetal Genotyping in the Management of Alloimmunization in Pregnancy](https://doi.org/10.1097/aog.0000000000005630) (2024) | ACOG | 1 | AI read the summary |
| [ADLM Guidance Document on Coagulation Testing in Patients Using Direct Oral Anticoagulants](https://doi.org/10.1093/jalm/jfaf155) (2025) | ADLM | 1 | AI read the summary |
| [ADLM Guidance Document on Incorporating Gender Diversity in Pathology and Laboratory Medicine](https://doi.org/10.1093/jalm/jfag071) (2026) | ADLM | 1 | AI read the summary |
| [ADLM Guidance Document on Laboratory Diagnosis of Respiratory Viruses](https://doi.org/10.1093/jalm/jfae010) (2024) | ADLM | 1 | AI read the summary |
| [ADLM Guidance Document on the Measurement and Reporting of Lipids and Lipoproteins](https://doi.org/10.1093/jalm/jfae057) (2024) | ADLM | 1 | AI read the summary |
| [AGA Clinical Practice Guideline on Surveillance of Barrett's Esophagus](https://doi.org/10.1053/j.gastro.2025.09.012) (2025) | AGA | 1 | AI read the summary |
| [AGA Clinical Practice Update on the Role of Noninvasive Biomarkers in the Evaluation and Management of Nonalcoholic Fatty Liver Disease: Expert Review](https://doi.org/10.1053/j.gastro.2023.06.013) (2023) | AGA | 1 | AI read the summary |
| [ASH Choosing Wisely list](https://www.hematology.org/choosingwisely) | ASH | 1 | AI saw it only in search results |
| [ASH ISTH NHF WFH 2021 guidelines on the diagnosis of von Willebrand disease](https://doi.org/10.1182/bloodadvances.2020003265) (2021) | ASH/ISTH/NHF/WFH | 1 | AI read the summary |
| [Alternative Procedures for the Manufacture of Cold-Stored Platelets Intended for the Treatment of Active Bleeding When Conventional Platelets Are Not Available or Their Use Is Not Practical](https://www.fda.gov/media/169714/download) (2023) | FDA | 1 | AI saw it only in search results |
| [American Society of Breast Surgeons, Society of Breast Imaging, and College of American Pathology 2026 Guidelines for the Management of Proliferative Lesions With Atypia and Lobular Carcinoma In Situ](https://doi.org/10.1001/jamasurg.2026.3552) (2026) | American Society of Breast Surgeons; SBI; CAP | 1 | AI read the summary |
| [American Society of Cytopathology Telecytology validation recommendations for rapid on-site evaluation (ROSE)](https://doi.org/10.1016/j.jasc.2023.12.001) (2024) | ASC | 1 | AI read the summary |
| [American Society of Hematology 2018 guidelines for management of venous thromboembolism: heparin-induced thrombocytopenia](https://doi.org/10.1182/bloodadvances.2018024489) (2018) | ASH | 1 | AI read the summary |
| [American Society of Hematology 2023 guidelines for management of venous thromboembolism: thrombophilia testing](https://doi.org/10.1182/bloodadvances.2023010177) (2023) | ASH | 1 | AI opened the full text |
| [American Society of Hematology 2026 guidelines on diagnosis of light chain amyloidosis](https://doi.org/10.1182/bloodadvances.2025017073) (2026) | ASH | 1 | AI opened the full text |
| [CDC Recommendations for Hepatitis C Testing Among Perinatally Exposed Infants and Children - United States, 2023](https://www.cdc.gov/mmwr/volumes/72/rr/rr7204a1.htm) (2023) | CDC | 1 | AI saw it only in search results |
| [Canadian College of Medical Geneticists: clinical practice advisory document - responsibility to recontact for reinterpretation of clinical genetic testing](https://doi.org/10.1136/jmg-2024-110330) (2024) | CCMG | 1 | AI read the summary |
| [Chronic histiocytic intervillositis (CHI): current treatments and perinatal outcomes, a systematic review and a meta-analysis](https://doi.org/10.3389/fendo.2022.945543) (2022) | Front Endocrinol (Lausanne) | 1 | AI read the summary |
| [Clinical Practice Guidelines for Clostridium difficile Infection in Adults and Children: 2017 Update by the Infectious Diseases Society of America (IDSA) and Society for Healthcare Epidemiology of America (SHEA)](https://doi.org/10.1093/cid/cix1085) (2018) | IDSA/SHEA | 1 | AI read the summary |
| [Clinical Screening and Diagnosis for Hepatitis C](https://www.cdc.gov/hepatitis/hcv/labtesting.htm) | CDC | 1 | AI saw it only in search results |
| [Clinically Localized Prostate Cancer: AUA/ASTRO Guideline Amendment (2026)](https://doi.org/10.1097/ju.0000000000005060) (2026) | AUA/ASTRO | 1 | AI read the summary |
| [D-Dimer Reporting and Harmonization: Analysis of College of American Pathologists D-Dimer Proficiency Testing Program](https://doi.org/10.1055/a-2803-3165) (2026) | CAP committee | 1 | AI read the summary |
| [D-dimer Levels for the exclusion of pulmonary embolism: making sense of international guideline recommendations](https://doi.org/10.1016/j.jtha.2023.12.015) (2024) | J Thromb Haemost review | 1 | AI read the summary |
| [Diagnosis and Management of Squamous Cell Carcinoma of Unknown Primary in the Head and Neck: ASCO Guideline](https://doi.org/10.1200/jco.20.00275) (2020) | ASCO | 1 | AI read the summary |
| [Diagnostic Yield and Impact on Antimicrobial Management of 16S rRNA Testing of Clinical Specimens](https://doi.org/10.1128/spectrum.02094-22) (2022) | Microbiol Spectr | 1 | AI read the summary |
| [Endometrial cancer: A Society of Gynecologic Oncology evidence-based review and recommendations: Part I](https://doi.org/10.1016/j.ygyno.2026.04.004) (2026) | SGO | 1 | AI read the summary |
| [Endoscopic Recognition and Management Strategies for Malignant Colorectal Polyps: Recommendations of the US Multi-Society Task Force on Colorectal Cancer](https://doi.org/10.1053/j.gastro.2020.08.050) (2020) | US Multi-Society Task Force | 1 | AI saw it only in search results |
| [Epidemiology, diagnosis, and treatment of gestational trophoblastic disease: A Society of Gynecologic Oncology evidenced-based review and recommendation](https://www.sgo.org/news/gynecologic-oncology-publishes-acog-endorsed-evidence-based-review-on-gtd/) (2021) | SGO | 1 | AI saw it only in search results |
| [Evaluation and Surgical Management of Pediatric Cutaneous Melanoma and Atypical Spitz and Non-Spitz Melanocytic Tumors (Melanocytomas): A Report From Children's Oncology Group](https://doi.org/10.1200/jco.24.01154) (2025) | COG | 1 | AI read the summary |
| [FIGO staging of endometrial cancer: 2023](https://doi.org/10.1002/ijgo.14923) (2023) | FIGO | 1 | AI read the summary |
| [Guidance from the Scientific and Standardization Committee for lupus anticoagulant/antiphospholipid antibodies of the International Society on Thrombosis and Haemostasis: Update of the guidelines for lupus anticoagulant detection and interpretation](https://doi.org/10.1111/jth.15047) (2020) | ISTH | 1 | AI read the summary |
| [Guidance on Performing Routine Diagnostic Testing for Patients with Suspected VHFs or Other High-Consequence Disease](https://cdc.gov/viral-hemorrhagic-fevers/php/laboratories/guidance-on-performing-routine-diagnostic-testing-for-patients-with-suspected-vhfs-or-other.html) | CDC | 1 | AI saw it only in search results |
| [Guidance on the Management of Asymptomatic Blood Donors Who Test Positive for Babesia](https://doi.org/10.1093/cid/ciaf721) (2026) | US expert panel with IDSA survey | 1 | AI read the summary |
| [Guideline No. 408: Management of Gestational Trophoblastic Diseases](https://doi.org/10.1016/j.jogc.2020.03.001) (2021) | SOGC | 1 | AI read the summary |
| [Health Supervision for Children and Adolescents With Sickle Cell Disease: Clinical Report](https://www.hscsnhealthplan.org/sites/default/files/SCD%20-%20Health%20Supervision%20for%20Children%20%26%20Adolescents%20with%20SCD.pdf) (2024) | AAP | 1 | AI opened the full text |
| [High-Risk HPV Testing in Head and Neck Carcinoma: Key Updates from the 2025 College of American Pathologists Guideline](https://doi.org/10.1007/s12105-025-01847-2) (2025) | CAP | 1 | AI read the summary |
| [How to deal with interference on heparin anti-Xa activity caused by oral factor FXa inhibitors: communication from the ISTH SSC Subcommittee on Control of Anticoagulation](https://doi.org/10.1016/j.jtha.2025.02.026) (2025) | ISTH | 1 | AI read the summary |
| [Human Epidermal Growth Factor Receptor 2 Testing and Clinical Decision-Making in Gastroesophageal Adenocarcinoma: Guideline Update From the College of American Pathologists in Collaboration With the American Society for Clinical Pathology](https://doi.org/10.5858/arpa.2026-0019-cp) (2026) | CAP/ASCP | 1 | AI read the summary |
| [Infection Control for CJD](https://www.cdc.gov/creutzfeldt-jakob/hcp/infection-control/index.html) | CDC | 1 | AI saw it only in search results |
| [International Council for Standardization in Haematology (ICSH) recommendations for the performance and interpretation of activated partial thromboplastin time and prothrombin time mixing tests](https://doi.org/10.1111/ijlh.14344) (2024) | ICSH | 1 | AI read the summary |
| [International Council for Standardization in Haematology recommendations for laboratory measurement of factor VIII and FIX type I inhibitors](https://doi.org/10.1111/ijlh.14109) (2023) | ICSH | 1 | AI read the summary |
| [International Cross-Age Consensus Guideline on Measurable Residual Disease Assessment in Acute Lymphoblastic Leukemia](https://doi.org/10.1182/blood.2026035088) (2026) | International expert panel | 1 | AI read the summary |
| [International Expert Consensus Recommendations for HER2 Reporting in Breast Cancer: Focus on HER2-Low and Ultralow Categories](https://doi.org/10.1016/j.modpat.2025.100925) (2026) | International Society of Breast Pathology expert group | 1 | AI saw it only in search results |
| [International Society for Heart and Lung Transplantation Scientific Statement on pulmonary antibody-mediated rejection and proposed graft, antibody, and pathology (GAP) definition](https://doi.org/10.1016/j.healun.2026.04.019) (2026) | ISHLT | 1 | AI read the summary |
| [Laboratory Information for C. auris](https://www.cdc.gov/candida-auris/hcp/laboratories/) | CDC | 1 | AI saw it only in search results |
| [Laboratory Risks for Brucellosis](https://www.cdc.gov/brucellosis/hcp/laboratory-risks) | CDC | 1 | AI saw it only in search results |
| [Lupus anticoagulant detection in anticoagulated patients. Guidance from the Scientific and Standardization Committee for lupus anticoagulant/antiphospholipid antibodies of the International Society on Thrombosis and Haemostasis](https://doi.org/10.1111/jth.14846) (2020) | ISTH | 1 | AI read the summary |
| [Molecular International Prognostic Scoring System for Myelodysplastic Syndromes](https://doi.org/10.1056/EVIDoa2200008) (2022) | NEJM Evidence | 1 | AI read the summary |
| [Multicenter Validation of a Machine Learning Model for Surgical Transfusion Risk at 45 US Hospitals](https://doi.org/10.1001/jamanetworkopen.2025.17760) (2025) | Multicenter Perioperative Outcomes Group | 1 | AI read the summary |
| [National Consensus Statements for the Prevention of Maternal Rhesus D Alloimmunization and Management of Alloimmunized Pregnancies: A Modified Delphi Process](https://doi.org/10.1016/j.jogc.2025.103113) (2025) | Canadian expert panel | 1 | AI read the summary |
| [Neonatal Opioid Withdrawal Syndrome (Clinical Report)](https://oregonperinatalcollaborative.org/wp-content/uploads/2025/10/AA-of-Peds_Neonatal_Opioid_Withdrawal_Syndrome.pdf) | AAP | 1 | AI opened the full text |
| [Pediatric Acute Lymphoblastic Leukemia, Version 2.2025, NCCN Clinical Practice Guidelines In Oncology](https://doi.org/10.6004/jnccn.2025.0006) (2025) | NCCN | 1 | AI read the summary |
| [Points to consider for reporting of germline variation in patients undergoing tumor testing: a statement of the American College of Medical Genetics and Genomics (ACMG)](https://doi.org/10.1038/s41436-020-0783-8) (2020) | ACMG | 1 | AI saw it only in search results |
| [Position Paper: Recommendations for the Investigation, Diagnosis, and Certification of Deaths Related to Opioid and Other Drugs](https://doi.org/10.1097/PAF.0000000000000550) (2020) | National Association of Medical Examiners | 1 | AI read the summary |
| [Recommendations for Evaluating Donor Eligibility Using Individual Risk-Based Questions to Reduce the Risk of Human Immunodeficiency Virus Transmission by Blood and Blood Products](https://www.fda.gov/media/164829/download) (2023) | FDA | 1 | AI saw it only in search results |
| [Recommendations for Testing Blood Donations for Human T-lymphotropic Viruses I and II; Draft Guidance for Industry](https://www.federalregister.gov/documents/2026/12/02/2026-24392/recommendations-for-testing-blood-donations-for-human-t-lymphotropic-viruses-i-and-ii-draft-guidance) (2026) | FDA | 1 | AI saw it only in search results |
| [Recommendations to Reduce the Risk of Transfusion-Transmitted Malaria; Guidance for Industry](https://www.federalregister.gov/documents/2026/12/28/2026-26324/recommendations-to-reduce-the-risk-of-transfusion-transmitted-malaria-guidance-for-industry) (2026) | FDA | 1 | AI saw it only in search results |
| [Renal Pathology Society/International Kidney and Monoclonal Gammopathy Research Group consensus on pathologic definitions and terminology of monoclonal gammopathy-associated kidney lesions](https://doi.org/10.1016/j.kint.2025.04.007) (2025) | Renal Pathology Society/IKMG | 1 | AI read the summary |
| [Reporting Template for Reporting Results of Biomarker Testing of Specimens from Patients with Carcinoma of the Breast, version 1.6.0.0](https://documents.cap.org/documents/Breast.Bmk_1.6.0.0.REL.CAPCP_R.pdf) (2025) | CAP | 1 | AI saw it only in search results |
| [Reproducibility of Deceased Donor Kidney Procurement Biopsies](https://doi.org/10.2215/CJN.09170819) (2020) | Clin J Am Soc Nephrol | 1 | AI read the summary |
| [Resource Guide: Surgical Management of Benign or High-Risk Lesions](https://www.breastsurgeons.org/docs/statements/asbrs-high-risk-lesions.pdf) (2024) | American Society of Breast Surgeons | 1 | AI saw it only in search results |
| [Rethinking procurement biopsy in donors with normal renal function: A barrier to kidney utilization without survival benefit](https://doi.org/10.5500/wjt.v16.i2.118088) (2026) | World J Transplant | 1 | AI read the summary |
| [Revised American Thyroid Association guidelines for the management of medullary thyroid carcinoma](https://doi.org/10.1089/thy.2014.0335) (2015) | ATA | 1 | AI read the summary |
| [Scopio Labs Gets FDA Clearance for Digital Bone Marrow Aspirate Application](https://clpmag.com/diagnostic-technologies/hematology-serology/hematology-instrumentation/scopio-labs-gets-fda-clearance-for-digital-bone-marrow-aspirate-application/) | Trade press on FDA De Novo | 1 | AI saw it only in search results |
| [Screening and Testing for Hepatitis B Virus Infection: CDC Recommendations - United States, 2023](https://doi.org/10.15585/mmwr.rr7201a1) (2023) | CDC | 1 | AI opened the full text |
| [Self-collected vaginal specimens for human papillomavirus testing and guidance on screening exit: An update to the American Cancer Society cervical cancer screening guideline](https://doi.org/10.3322/caac.70041) (2026) | ACS | 1 | AI read the summary |
| [Standards and Guidelines for the Interpretation and Reporting of Sequence Variants in Cancer: A Joint Consensus Recommendation of the Association for Molecular Pathology, American Society of Clinical Oncology, and College of American Pathologists](https://doi.org/10.1016/j.jmoldx.2016.10.002) (2017) | AMP/ASCO/CAP | 1 | AI read the summary |
| [Testosterone Therapy in Men With Hypogonadism: An Endocrine Society Clinical Practice Guideline](https://www.endocrine.org/clinical-practice-guidelines/testosterone-therapy) (2018) | Endocrine Society | 1 | AI saw it only in search results |
| [The 2023 Bethesda System for Reporting Thyroid Cytopathology](https://doi.org/10.1089/thy.2023.0141) (2023) | Bethesda System authors | 1 | AI read the summary |
| [The Banff 2022 Kidney Meeting Report: Reappraisal of microvascular inflammation and the role of biopsy-based transcript diagnostics](https://doi.org/10.1016/j.ajt.2023.10.016) (2024) | Banff | 1 | AI read the summary |
| [The Banff 2024 Kidney Meeting Report: Rejection as a spectrum of phenotypes and focus on differential diagnostic reasoning](https://doi.org/10.1016/j.ajt.2026.01.018) (2026) | Banff | 1 | AI read the summary |
| [The Genitourinary Pathology Society and International Society of Urological Pathology Joint Expert Consultation Recommendations on intraductal carcinoma of the prostate](https://doi.org/10.1111/his.70046) (2026) | GUPS/ISUP | 1 | AI read the summary |
| [The Impact of Pathologist Review on Peripheral Blood Smears: A College of American Pathologists Q-Probes Study of 22 Laboratories](https://doi.org/10.5858/arpa.2024-0117-cp) (2025) | CAP Q-Probes | 1 | AI read the summary |
| [The Second International Consensus Guidelines on the Management of BK Polyomavirus in Kidney Transplantation](https://doi.org/10.1097/tp.0000000000004976) (2024) | The Transplantation Society | 1 | AI opened the full text |
| [The current landscape of genetic test stewardship: A multi-center prospective study](https://doi.org/10.1002/jgc4.1403) (2021) | J Genet Couns | 1 | AI read the summary |
| [Therapeutic Drug Monitoring of Tacrolimus-Personalized Therapy: Second Consensus Report](https://doi.org/10.1097/ftd.0000000000000640) (2019) | IATDMCT | 1 | AI read the summary |
| [Treatment of Pleural Mesothelioma: ASCO Guideline Update](https://doi.org/10.1200/jco-24-02425) (2025) | ASCO | 1 | AI read the summary |
| [Updated CDC Recommendation for Serologic Diagnosis of Lyme Disease](https://doi.org/10.15585/mmwr.mm6832a4) (2019) | CDC | 1 | AI opened the full text |
| [Use of Low-Titer O-Positive Whole Blood in Female Trauma Patients: A Literature Review, Qualitative Multidisciplinary Analysis of Risk/Benefit, and Guidelines for Its Use as a Universal Product in Hemorrhagic Shock](https://doi.org/10.1097/xcs.0000000000000906) (2024) | Trauma expert group (J Am Coll Surg) | 1 | AI read the summary |
| [Variation in Chronic Automated Red Cell Exchange Practices for Sickle Cell Disease: Insights Into Isovolemic Hemodilution Use](https://doi.org/10.1002/jca.70146) (2026) | ASFA research subcommittee | 1 | AI read the summary |
| [cIMPACT-NOW Update 12: Refining pathology-based risk stratification and grading for IDH-mutant gliomas](https://doi.org/10.1093/neuonc/noag108) (2026) | cIMPACT-NOW | 1 | AI read the summary |

</details>

## Shared with other specialties

These decisions come up here too. Each is kept once, on the page of the specialty that usually makes it.

- Send stool tests or treat without testing in acute diarrhea? ([Gastroenterology and liver](gastroenterology-and-liver.md))
- Send a blood test for an inherited variant when tumor sequencing finds a cancer gene change? ([Genetics and rare disease](genetics-and-rare-disease.md))
- Give Rh immune globulin after RhD-positive platelets or red cells go to an RhD-negative girl or woman? ([Hematology and transfusion](hematology-and-transfusion.md))
- Is a needle biopsy enough for a suspicious lymph node, or remove the whole node? ([Hematology and transfusion](hematology-and-transfusion.md))
- Is a poor platelet rise after transfusion immune, and are matched platelets needed? ([Hematology and transfusion](hematology-and-transfusion.md))
- Replace fibrinogen in major bleeding, and with cryoprecipitate or concentrate? ([Hematology and transfusion](hematology-and-transfusion.md))
- Start plasma exchange before the ADAMTS13 enzyme result is back? ([Hematology and transfusion](hematology-and-transfusion.md))
- Trust a normal G6PD level taken during or soon after hemolysis? ([Hematology and transfusion](hematology-and-transfusion.md))
- Use exchange rather than simple transfusion for acute chest syndrome? ([Hematology and transfusion](hematology-and-transfusion.md))
- Is the risk of distant spread low enough to leave out chemotherapy in hormone-positive early breast cancer? ([Oncology](oncology.md))
- Repeat a newborn screen taken too early, after a transfusion or in a very preterm baby? ([Pediatrics and newborn care](pediatrics-and-newborn-care.md))
- Send a throat culture after a negative rapid strep test? ([Primary care and prevention](primary-care-and-prevention.md))
