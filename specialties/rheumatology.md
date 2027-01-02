# Rheumatology

[← Hematology and transfusion](hematology-and-transfusion.md) · [All specialties](README.md) · [Allergy and immunology →](allergy-and-immunology.md)

[Studies, code and data for this specialty](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/library/landscape/specialties/rheumatology.md)

**311 decisions across 46 clinical problems.** Open a problem to see its decisions, in order of care.

■ AI acts, a clinician checks samples: 1 · ● AI recommends, the clinician decides: 204 · ▲ AI informs, the clinician decides: 106

AI might help with 305 of these. The other 6 rest on human judgment.

> **Research only. No clinician has reviewed it. Never use it for patient care.** AI wrote it. Each decision says how far it has been checked.

<details>
<summary><b>Acute hot joint</b> (10)</summary>

**Tap a hot swollen joint now in a person taking a blood thinner?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Aspirate now without stopping the drug / Correct a very high INR then aspirate / Image-guided aspiration
- *It depends on:* INR or time of last dose, clot risk if stopped, fever, joint replacement, trauma or bleeding history, platelet count
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SIR: bleeding risk in image-guided procedures
- *Documents:* [Society of Interventional Radiology Consensus Guidelines for the Periprocedural Management of…](https://doi.org/10.1016/j.jvir.2019.04.017) (2019)
- <sub>`rheuma-075`, checked by an AI acting as a specialist</sub>

**Which first step for one hot joint in rheumatoid arthritis before calling it a flare?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Aspirate, hold the biologic and start antibiotics / Aspirate and wait for Gram stain if well / Inject steroid as a flare only after negative fluid
- *It depends on:* other joints quiet, biologic or steroid use, fever, C-reactive protein, skin break or foot ulcer, joint replacement
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`rheuma-080`, checked by an AI acting as a specialist</sub>

**Which tests come first when only a few drops of joint fluid are obtained?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* culture first / crystals and Gram stain on one drop / put it all in blood culture bottles / repeat the tap with guidance
- *It depends on:* suspected infection, antibiotics already given, known gout, joint replacement, chance to tap again, laboratory minimum volumes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: bone and joint infection; College of American Pathologists: body fluid analysis
- <sub>`rheuma-299`, draft</sub>

**Biopsy the joint lining when a swollen joint fails antibiotics and cultures stay negative?**

- *When:* Diagnose · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Synovial biopsy with fungal and tuberculosis cultures / Repeat aspiration off antibiotics / Treat as inflammatory arthritis
- *It depends on:* weeks of symptoms, tuberculosis or fungal exposure, immune drugs, antibiotics before sampling, crystals, X-ray or MRI bone damage
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`rheuma-076`, checked by an AI acting as a specialist</sub>

**Is a joint that hurts the day after a steroid injection infected or having a flare?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Aspirate and culture now / Ice, pain relief and recheck next day / Aspirate and start antibiotics
- *It depends on:* hours since injection, fever, ability to move the joint, diabetes or immune drugs, joint replacement, product recall or shared vial
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`rheuma-077`, checked by an AI acting as a specialist</sub>

**Admit and treat as spread gonorrhea when joint pain comes with pustules and tendon pain?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Admit for ceftriaxone after samples and check for endocarditis and meningitis / First doses in hospital then daily outpatient ceftriaxone / Broader antibiotics until meningococcal and staph infection are excluded
- *It depends on:* genital, throat and rectal swabs, blood and joint fluid cultures, new sex partners, complement-blocking drug, heart murmur or stiff neck, pregnancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: sexually transmitted infection treatment
- *Documents:* [Sexually Transmitted Infections Treatment Guidelines, 2021](https://doi.org/10.15585/mmwr.rr7004a1) (2021)
- <sub>`rheuma-078`, checked by an AI acting as a specialist</sub>

**Drain an infected native joint by repeated needle aspiration or by surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Daily needle aspiration with antibiotics / Arthroscopic washout / Open surgical drainage
- *It depends on:* joint involved such as hip or shoulder, response after the first days, thick or pocketed fluid, bone infection on imaging, fitness for surgery, organism
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`rheuma-079`, checked by an AI acting as a specialist</sub>

**Give antibiotics when joint fluid shows crystals and a very high white cell count?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Antibiotics plus crystal treatment until cultures return / Antibiotics plus surgical washout / Treat crystals and observe in hospital
- *It depends on:* fever, fluid white cell count, Gram stain, immunosuppression, blood cultures, joint replacement
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`rheuma-001`, checked by an AI acting as a specialist</sub>

**Treat a child's swollen knee as Lyme arthritis without draining it first?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Aspirate before treating / Start Lyme antibiotics and recheck / Surgical washout
- *It depends on:* tick area exposure, fever, ability to bear weight, C-reactive protein, joint fluid white cell count, Lyme antibody result
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* IDSA/AAN/ACR-Rheum: Lyme disease
- *Documents:* [Clinical Practice Guidelines by the Infectious Diseases Society of America (IDSA), American…](https://doi.org/10.1093/cid/ciaa1215) (2021)
- <sub>`rheuma-002`, checked by an AI acting as a specialist</sub>

**Which antibiotic should start before culture results in a suspected infected adult joint?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Vancomycin alone / Vancomycin plus ceftriaxone or an antipseudomonal drug / Ceftriaxone / Wait for joint fluid if stable
- *It depends on:* Gram stain, shock or sepsis, resistant staph risk, injection drug use, sexual exposure, joint replacement
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`rheuma-081`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Adult Still and recurrent fever</b> (4)</summary>

**Order whole-body PET-CT for fever of unknown origin after first tests find nothing?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* PET-CT now / CT of chest, belly and pelvis first / Repeat history, exam and cultures / Watch when well with normal markers
- *It depends on:* weeks of fever, C-reactive protein, age over 50, heart murmur or implanted device, steroids already given, prior CT results
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SNMMI/EANM: PET in infection and inflammation
- <sub>`rheuma-082`, checked by an AI acting as a specialist</sub>

**Try steroids for lasting unexplained fever before a diagnosis is made?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Hold steroids and keep investigating / Steroids now for threatened sight or macrophage activation / Finish biopsy and cultures then a time-limited trial / Anti-inflammatory drug for comfort
- *It depends on:* sight loss or other artery signs, blood cultures and echocardiogram, lymphoma or tuberculosis risk, falling blood counts, how ill the patient is, biopsy still pending
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`rheuma-083`, checked by an AI acting as a specialist</sub>

**Which first drug for new adult Still disease once infection and lymphoma are excluded?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Steroids first / Interleukin-1 blocker with or without steroids / Interleukin-6 blocker with or without steroids / Anti-inflammatory drug for mild disease
- *It depends on:* falling blood counts or clotting change, heart or lung lining fluid, joint disease or fever dominant, ferritin, liver enzymes, steroid risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: canakinumab label
- <sub>`rheuma-084`, checked by an AI acting as a specialist</sub>

**Which next step when familial Mediterranean fever attacks continue on colchicine?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Fix missed doses and raise colchicine / Add canakinumab or anakinra / Look for another cause of fever
- *It depends on:* missed doses, attacks per month, serum amyloid A or C-reactive protein between attacks, urine protein, eGFR and interacting drugs, bowel side effects
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: canakinumab label; FDA: colchicine label
- *Documents:* [EULAR/PReS endorsed recommendations for the management of familial Mediterranean fever (FMF):…](https://doi.org/10.1016/j.ard.2025.01.028) (2025); [COLCRYS (colchicine) prescribing information](https://www.accessdata.fda.gov/drugsatfda_docs/label/2019/022352s022lbl.pdf) (2019)
- <sub>`rheuma-085`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>ANCA vasculitis</b> (12)</summary>

**Is a positive ANCA test true vasculitis, an infection or a drug effect?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Biopsy an affected organ / Blood cultures and echocardiogram first / Stop the suspect drug and recheck
- *It depends on:* antibody type and level, creatinine and urine blood, blood cultures, cocaine or hydralazine use, sinus or lung findings, heart murmur
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR-Rheum/Vasculitis Foundation: ANCA vasculitis
- <sub>`rheuma-003`, checked by an AI acting as a specialist</sub>

**Give full immune treatment when ANCA vasculitis has already badly scarred the kidneys?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Full treatment as a trial of kidney recovery / Shorter or gentler course with a set review date / Treat only disease outside the kidney and plan dialysis or transplant
- *It depends on:* share of normal filters on biopsy, tubule scarring, eGFR at diagnosis, dialysis need, lung or nerve disease, age and infection risk
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* KDIGO: ANCA vasculitis
- *Documents:* [ANCA Renal Risk Score: is prediction of end-stage renal disease at baseline possible?](https://doi.org/10.1016/j.kint.2018.10.001) (2018)
- <sub>`rheuma-253`, draft</sub>

**Add plasma exchange for ANCA vasculitis with lung bleeding or fast-failing kidneys?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Immunosuppression without plasma exchange / Add plasma exchange / Add plasma exchange only if basement membrane antibody is positive
- *It depends on:* creatinine level, need for dialysis, oxygen need from lung bleeding, basement membrane antibody, infection risk, age
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR-Rheum/Vasculitis Foundation: ANCA vasculitis; ASFA: therapeutic apheresis
- *Documents:* [2021 American College of Rheumatology/Vasculitis Foundation Guideline for the Management of…](https://doi.org/10.1002/art.41773) (2021); [KDIGO 2024 Clinical Practice Guideline for the Management of ANCA-Associated Vasculitis: Top…](https://kdigo.org/wp-content/uploads/2024/01/KDIGO-2024-AAV-Guideline-Top-10-Takeaways-for-Clinicians-1.pdf) (2024)
- <sub>`rheuma-064`, checked by an AI acting as a specialist</sub>

**Start or continue avacopan while the FDA proposes to withdraw its approval?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Steroid taper without avacopan / Continue with liver tests after shared decision / Refer to a vasculitis center
- *It depends on:* months on treatment, disease control, liver enzymes and bilirubin, steroid harm history, relapse risk, patient view of the evidence
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* FDA: avacopan withdrawal proposal
- *Documents:* [CDER proposes to withdraw approval of TAVNEOS](https://www.fda.gov/drugs/drug-alerts-and-statements/cder-proposes-withdraw-approval-tavneos) (2026)
- <sub>`rheuma-004`, checked by an AI acting as a specialist</sub>

**Which drug for granulomatosis with polyangiitis limited to nose, sinuses and joints?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Methotrexate plus short steroid course / Rituximab plus short steroid course / Azathioprine or mycophenolate plus steroids / Local nasal care with close watch
- *It depends on:* threat to eye or airway or hearing nerve, urine blood and creatinine, lung nodules, liver disease or alcohol, pregnancy plans, past relapse
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum/Vasculitis Foundation: ANCA vasculitis
- *Documents:* [2021 American College of Rheumatology/Vasculitis Foundation Guideline for the Management of…](https://doi.org/10.1002/art.41773) (2021)
- <sub>`rheuma-086`, checked by an AI acting as a specialist</sub>

**Which treatment for a severe ANCA vasculitis flare during pregnancy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Steroids plus rituximab / Steroids plus immune globulin / Steroids plus azathioprine / Steroids plus cyclophosphamide after the first third
- *It depends on:* week of pregnancy, kidney or lung threat, preeclampsia excluded, past drug response, infection, patient wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR-Rheum: reproductive health in rheumatic disease; ACR-Rheum/Vasculitis Foundation: ANCA vasculitis
- *Documents:* [2020 American College of Rheumatology Guideline for the Management of Reproductive Health in…](https://doi.org/10.1002/art.41191) (2020); [2021 American College of Rheumatology/Vasculitis Foundation Guideline for the Management of…](https://doi.org/10.1002/art.41773) (2021)
- <sub>`rheuma-087`, checked by an AI acting as a specialist</sub>

**Widen a narrowed windpipe or treat with immune drugs first in granulomatosis with polyangiitis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Secure the airway now / Immune drugs first with airway specialist review / Dilation with steroid injection plus immune drugs / Dilation alone for old scar
- *It depends on:* noisy breathing at rest, speed of narrowing, inflamed or scarred tissue on endoscopy, length of narrowing, disease elsewhere, infection
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR-Rheum/Vasculitis Foundation: ANCA vasculitis
- *Documents:* [2021 American College of Rheumatology/Vasculitis Foundation Guideline for the Management of…](https://doi.org/10.1002/art.41773) (2021)
- <sub>`rheuma-088`, checked by an AI acting as a specialist</sub>

**Lower steroids quickly or follow the slower schedule during ANCA vasculitis induction?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Reduced-dose schedule / Standard slower schedule / Short intravenous pulse then reduced-dose schedule
- *It depends on:* creatinine and dialysis need, lung bleeding, eye or nerve threat, diabetes, age and infection risk, response in the first weeks
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum/Vasculitis Foundation: ANCA vasculitis; KDIGO: ANCA vasculitis
- *Documents:* [2021 American College of Rheumatology/Vasculitis Foundation Guideline for the Management of…](https://doi.org/10.1002/art.41773) (2021); [KDIGO 2024 Clinical Practice Guideline for the Management of ANCA-Associated Vasculitis: Top…](https://kdigo.org/wp-content/uploads/2024/01/KDIGO-2024-AAV-Guideline-Top-10-Takeaways-for-Clinicians-1.pdf) (2024)
- <sub>`rheuma-089`, checked by an AI acting as a specialist</sub>

**Change treatment when the ANCA level rises but the patient feels well?**

- *When:* Monitor · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Keep treatment and check urine and symptoms sooner / Give the next rituximab dose early / Leave treatment and visits unchanged
- *It depends on:* proteinase 3 or myeloperoxidase type, new urine blood or protein, creatinine, B-cell return after rituximab, past relapse after a rise, time since last dose
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum/Vasculitis Foundation: ANCA vasculitis
- *Documents:* [2021 American College of Rheumatology/Vasculitis Foundation Guideline for the Management of…](https://doi.org/10.1002/art.41773) (2021)
- <sub>`rheuma-090`, checked by an AI acting as a specialist</sub>

**Stop maintenance rituximab after two years of quiet ANCA vasculitis?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop and monitor / Continue fixed doses / Extend dosing by blood markers
- *It depends on:* proteinase 3 antibody, past relapses, immunoglobulin level, infections, B-cell return, kidney function
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum/Vasculitis Foundation: ANCA vasculitis
- *Documents:* [2021 American College of Rheumatology/Vasculitis Foundation Guideline for the Management of…](https://doi.org/10.1002/art.41773) (2021)
- <sub>`rheuma-005`, checked by an AI acting as a specialist</sub>

**Which change when severe ANCA vasculitis fails to respond to the first induction drug?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Switch between rituximab and cyclophosphamide / Add immune globulin / Combine rituximab and cyclophosphamide / Search for infection or another diagnosis first
- *It depends on:* drug and dose received, weeks since start, infection excluded, new organ damage or old scar, neutrophil count, past cyclophosphamide total
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR-Rheum/Vasculitis Foundation: ANCA vasculitis
- *Documents:* [2021 American College of Rheumatology/Vasculitis Foundation Guideline for the Management of…](https://doi.org/10.1002/art.41773) (2021)
- <sub>`rheuma-091`, checked by an AI acting as a specialist</sub>

**Which drug should keep ANCA vasculitis quiet after induction?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Rituximab at fixed intervals / Azathioprine or methotrexate / Mycophenolate or leflunomide
- *It depends on:* induction drug used, proteinase 3 or myeloperoxidase antibody, past relapse, immunoglobulin level and infections, kidney function, pregnancy plans
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum/Vasculitis Foundation: ANCA vasculitis; KDIGO: ANCA vasculitis
- *Documents:* [2021 American College of Rheumatology/Vasculitis Foundation Guideline for the Management of…](https://doi.org/10.1002/art.41773) (2021); [KDIGO 2024 Clinical Practice Guideline for the Management of ANCA-Associated Vasculitis: Top…](https://kdigo.org/wp-content/uploads/2024/01/KDIGO-2024-AAV-Guideline-Top-10-Takeaways-for-Clinicians-1.pdf) (2024)
- <sub>`rheuma-092`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Antiphospholipid syndrome</b> (10)</summary>

**Start aspirin when antiphospholipid antibodies persist but there has never been a clot?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Low-dose aspirin / Aspirin plus hydroxychloroquine when lupus is present / No drug but control other clot risks / Heparin only at high-risk times such as surgery
- *It depends on:* number of antibodies positive twice, lupus, smoking and blood pressure, bleeding history, past pregnancy loss, estrogen use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA/ASA: primary stroke prevention
- <sub>`rheuma-093`, checked by an AI acting as a specialist</sub>

**Repeat a positive antiphospholipid antibody test now, or after the required gap?**

- *When:* Diagnose · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* repeat after the required gap / repeat now with a method safe on blood thinners / no repeat because it will not change care
- *It depends on:* weeks since the first test, clot or infection at that time, blood thinner now taken, which antibody and how high, pregnancy plans, decision waiting on it
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ISTH: lupus anticoagulant testing; ACR/EULAR: antiphospholipid syndrome classification
- <sub>`rheuma-305`, draft</sub>

**Anticoagulate for sterile heart valve growths when there has been no stroke?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Anticoagulate / Aspirin with repeat echocardiogram / Add immune-suppressing treatment when lupus is active / Refer for valve surgery
- *It depends on:* size and movement of growths, blood cultures, antiphospholipid antibodies, other lupus activity, silent strokes on MRI, bleeding risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR-Rheum: systemic lupus erythematosus
- *Documents:* [2025 American College of Rheumatology (ACR) Guideline for the Treatment of Systemic Lupus…](https://doi.org/10.1002/art.43452) (2026)
- <sub>`rheuma-094`, checked by an AI acting as a specialist</sub>

**Keep full-dose anticoagulation when platelets fall in antiphospholipid syndrome?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue full dose with daily counts / Lower the dose and treat platelets / Hold briefly and treat platelets / Treat as early catastrophic disease
- *It depends on:* platelet count and speed of fall, bleeding, time since last clot, blood smear fragments, heparin exposure, new organ failure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`rheuma-095`, checked by an AI acting as a specialist</sub>

**Start plasma exchange now for suspected catastrophic antiphospholipid syndrome?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Heparin and steroids plus plasma exchange / Heparin and steroids plus immune globulin / Heparin while confirming diagnosis
- *It depends on:* number of organs failing, speed of onset, platelet count and red cell fragments, infection trigger, stopped anticoagulant, active bleeding
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* McMaster RARE-Bestpractices: catastrophic antiphospholipid syndrome; ASFA: therapeutic apheresis
- *Documents:* [Guidelines on the Use of Therapeutic Apheresis in Clinical Practice-Evidence-Based Approach…](https://doi.org/10.1002/jca.70141) (2026)
- <sub>`rheuma-007`, checked by an AI acting as a specialist</sub>

**Switch or strengthen treatment when a new clot forms on warfarin in antiphospholipid syndrome?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Switch to low-molecular-weight heparin / Raise the INR target / Add aspirin / Fix INR control and continue
- *It depends on:* INR at the time of the clot, test interference with INR, missed doses, artery or vein clot, cancer or new estrogen, bleeding risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CHEST: venous thromboembolism treatment
- *Documents:* [Antithrombotic Therapy for VTE Disease: Second Update of the CHEST Guideline and Expert Panel…](https://doi.org/10.1016/j.chest.2021.07.055) (2021)
- <sub>`rheuma-096`, checked by an AI acting as a specialist</sub>

**Use warfarin instead of a direct oral anticoagulant after a clot with antiphospholipid antibodies?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Warfarin / Continue direct oral anticoagulant with close review / Low-molecular-weight heparin
- *It depends on:* triple antibody positivity, arterial clot, repeat antibody testing, INR monitoring access, bleeding risk, clot on current drug
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CHEST: venous thromboembolism treatment; FDA: direct oral anticoagulant labels
- *Documents:* [Antithrombotic Therapy for VTE Disease: Second Update of the CHEST Guideline and Expert Panel…](https://doi.org/10.1016/j.chest.2021.07.055) (2021)
- <sub>`rheuma-006`, checked by an AI acting as a specialist</sub>

**Which long-term blood thinner after a stroke with lasting antiphospholipid antibodies?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Warfarin alone / Warfarin plus aspirin / Antiplatelet drug alone
- *It depends on:* one or three antibodies positive, repeat test after twelve weeks, other stroke causes, brain bleeding on MRI, past vein clots, INR monitoring access
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA/ASA: secondary stroke prevention
- *Documents:* [Secondary Prevention of Ischemic Stroke: Updated Guidelines From AHA/ASA](https://www.aafp.org/pubs/afp/issues/2022/0100/p99.html) (2022)
- <sub>`rheuma-097`, checked by an AI acting as a specialist</sub>

**Which rescue drug when catastrophic antiphospholipid syndrome worsens on heparin, steroids and exchange?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Add rituximab / Add a complement blocker / Add cyclophosphamide when lupus is active / Continue exchange and immune globulin
- *It depends on:* organs failing, blood smear fragments and platelets, lupus activity, infection trigger, meningococcal vaccine status, bleeding
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* McMaster RARE-Bestpractices: catastrophic antiphospholipid syndrome
- <sub>`rheuma-098`, checked by an AI acting as a specialist</sub>

**Bridge with heparin when warfarin must stop for surgery in antiphospholipid syndrome?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Bridge with full-dose heparin / Preventive-dose heparin only / Operate without stopping warfarin / Delay elective surgery
- *It depends on:* time since last clot, artery or vein clot, three antibodies positive, past catastrophic episode, bleeding risk of the operation, eGFR
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CHEST: perioperative antithrombotic management
- *Documents:* [Perioperative Management of Antithrombotic Therapy: An American College of Chest Physicians…](https://doi.org/10.1016/j.chest.2022.07.025) (2022)
- <sub>`rheuma-099`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Autoimmune lung disease</b> (8)</summary>

**Screen for lung scarring in rheumatoid arthritis or Sjogren disease without lung symptoms?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Chest CT plus breathing tests / Breathing tests alone / No screening but ask and listen at visits
- *It depends on:* smoking, antibody level, male sex and older age, disease activity, crackles on exam, past CT
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum/CHEST: interstitial lung disease in rheumatic disease
- *Documents:* [2023 American College of Rheumatology (ACR)/American College of Chest Physicians (CHEST)…](https://doi.org/10.1002/art.42860) (2024)
- <sub>`rheuma-100`, checked by an AI acting as a specialist</sub>

**Start several immunosuppressants at once for rapidly worsening myositis lung disease?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Steroids plus two or more drugs now / Steroids plus one drug / Infection sampling first with early transplant referral
- *It depends on:* oxygen need, anti-MDA5 antibody, ferritin, CT change over days, infection tests, transplant eligibility
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR-Rheum/CHEST: interstitial lung disease in rheumatic disease
- *Documents:* [2023 American College of Rheumatology (ACR)/American College of Chest Physicians (CHEST)…](https://doi.org/10.1002/art.42861) (2024)
- <sub>`rheuma-009`, checked by an AI acting as a specialist</sub>

**Transfer to a lung transplant center before drugs have failed in fast-worsening autoimmune lung disease?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Transfer now while treating / Treat here and call the center daily / Palliative care when transplant is not possible or wanted
- *It depends on:* high-flow oxygen need, rate of decline, anti-MDA5 antibody, age and frailty, cancer or infection, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR-Rheum/CHEST: interstitial lung disease in rheumatic disease
- *Documents:* [2023 American College of Rheumatology (ACR)/American College of Chest Physicians (CHEST)…](https://doi.org/10.1002/art.42861) (2024)
- <sub>`rheuma-101`, checked by an AI acting as a specialist</sub>

**Treat mild lung scarring without symptoms in rheumatic disease, or watch it?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Watch with breathing tests every few months / Start mycophenolate or another immunosuppressant / Treat other active disease with a drug that also suits the lungs
- *It depends on:* extent on CT, lung capacity and gas transfer trend, underlying disease, early diffuse skin disease or high-risk antibody, C-reactive protein, infection risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum/CHEST: interstitial lung disease in rheumatic disease
- *Documents:* [2023 American College of Rheumatology (ACR)/American College of Chest Physicians (CHEST)…](https://doi.org/10.1002/art.42861) (2024)
- <sub>`rheuma-102`, checked by an AI acting as a specialist</sub>

**Which first treatment suits lung scarring from scleroderma, myositis or rheumatoid arthritis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Mycophenolate, plus short steroids unless it is scleroderma / Rituximab or cyclophosphamide / Tocilizumab for early inflammatory scleroderma / Nintedanib for scleroderma
- *It depends on:* underlying disease, lung capacity trend, CT pattern and extent, oxygen need, kidney crisis risk with steroids, infection risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum/CHEST: interstitial lung disease in rheumatic disease; ATS: systemic sclerosis lung disease
- *Documents:* [2023 American College of Rheumatology (ACR)/American College of Chest Physicians (CHEST)…](https://doi.org/10.1002/art.42861) (2024)
- <sub>`rheuma-008`, checked by an AI acting as a specialist</sub>

**Which next step when scleroderma lung disease worsens on mycophenolate?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Add nintedanib / Switch to or add rituximab / Tocilizumab or cyclophosphamide / Refer for stem cell or lung transplant
- *It depends on:* lung capacity fall, scarring or inflammation on CT, adherence and dose, infection or aspiration, lung artery pressure, skin activity
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum/CHEST: interstitial lung disease in rheumatic disease
- *Documents:* [2023 American College of Rheumatology (ACR)/American College of Chest Physicians (CHEST)…](https://doi.org/10.1002/art.42861) (2024)
- <sub>`rheuma-103`, checked by an AI acting as a specialist</sub>

**Add palliative care while still treating autoimmune lung disease that keeps worsening?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Add palliative care alongside current drugs / Refer for transplant and palliative care together / Stop immune drugs and move to hospice / Revisit at the next visit when stable
- *It depends on:* oxygen need, breathlessness and cough, lung capacity trend, transplant eligibility, drug side effects, patient goals
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ATS/AAHPM: palliative care in serious lung disease
- *Documents:* [Palliative Care Early in the Care Continuum among Patients with Serious Respiratory Illness:…](https://doi.org/10.1164/rccm.202207-1262st) (2022)
- <sub>`rheuma-270`, draft</sub>

**Keep methotrexate for joints after lung scarring is found in rheumatoid arthritis?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue and track breathing tests / Stop and look for drug lung injury / Switch to another arthritis drug
- *It depends on:* sudden or slow onset, fever or cough, months on methotrexate, lung reserve, joint control, alternatives such as rituximab or abatacept
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum/CHEST: interstitial lung disease in rheumatic disease
- *Documents:* [2023 American College of Rheumatology (ACR)/American College of Chest Physicians (CHEST)…](https://doi.org/10.1002/art.42861) (2024)
- <sub>`rheuma-104`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Autoinflammatory disease</b> (2)</summary>

**Order UBA1 gene testing in an older man with unexplained inflammation and anemia?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Blood UBA1 test / Bone marrow exam plus UBA1 test / Look for cancer or infection first
- *It depends on:* large red cells, ear or nose cartilage pain, steroid dependence, skin lesions, clots, low blood counts
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum: VEXAS syndrome
- *Documents:* [American College of Rheumatology Guidance Statement for Diagnosis and Management of VEXAS…](https://doi.org/10.1002/art.43287) (2026)
- <sub>`rheuma-010`, checked by an AI acting as a specialist</sub>

**Which treatment when UBA1-related disease (VEXAS) cannot come off steroids?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* JAK inhibitor / Interleukin-6 or interleukin-1 blocker / Azacitidine / Refer for stem cell transplant
- *It depends on:* transfusion need, marrow findings, past clots, infections, age and fitness, steroid dose needed
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR-Rheum: VEXAS syndrome
- *Documents:* [American College of Rheumatology Guidance Statement for Diagnosis and Management of VEXAS…](https://doi.org/10.1002/art.43287) (2026)
- <sub>`rheuma-105`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Axial spondyloarthritis</b> (10)</summary>

**Order whole-spine CT after a minor fall in someone with a fused spine?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Whole-spine CT now / CT of the painful region plus MRI / X-ray and immobilize until reviewed
- *It depends on:* new spine pain, neurologic deficit, extent of fusion, height of fall, blood thinner use, X-ray quality
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: suspected spine trauma imaging
- <sub>`rheuma-011`, checked by an AI acting as a specialist</sub>

**Is bone marrow swelling on sacroiliac MRI spondyloarthritis or mechanical strain?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Treat as spondyloarthritis / Physical therapy and repeat MRI / CT for erosions
- *It depends on:* age at onset, morning stiffness, depth and site of swelling, erosions, recent childbirth or heavy sport, HLA-B27
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum/SAA/SPARTAN: axial spondyloarthritis
- <sub>`rheuma-012`, checked by an AI acting as a specialist</sub>

**Refer a young adult with spondyloarthritis and a destroyed hip for replacement now?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Refer for hip replacement / Optimize drugs and physical therapy first / Image-guided steroid injection
- *It depends on:* walking distance and night pain, X-ray joint space loss, age, spine stiffness, disease control, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR-Rheum/SAA/SPARTAN: axial spondyloarthritis
- <sub>`rheuma-107`, checked by an AI acting as a specialist</sub>

**Which drug should follow failed anti-inflammatory drugs in axial spondyloarthritis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* TNF inhibitor / Interleukin-17 inhibitor / JAK inhibitor when TNF inhibitors have failed or are unsuitable / Trial of a second anti-inflammatory drug
- *It depends on:* bowel disease or raised fecal calprotectin, uveitis history, psoriasis, heart and clot risk, infection history, pregnancy plans
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum/SAA/SPARTAN: axial spondyloarthritis; FDA: JAK inhibitor labels
- *Documents:* [2026 ACR Guideline Treatment of Adults with Axial Spondyloarthritis (axSpA)](https://www.guidelinecentral.com/insights/jul-2026-acr-adultaxialspondyloarthritis-guideline-spotlight/) (2026); [2026 update of axial spondyloarthritis treatment recommendations, with new juvenile guideline](https://www.rheum-live.com/view/acr-updates-axspa-guidelines-adds-juvenile-recommendations) (2026)
- <sub>`rheuma-013`, checked by an AI acting as a specialist</sub>

**Which treatment helps when back pain persists but spondyloarthritis looks inactive?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Exercise and cognitive behavioral therapy / Duloxetine or gabapentin-type drug / Image for fracture first
- *It depends on:* MRI and C-reactive protein, widespread pain, sleep and mood, new fracture or fusion break, opioid use, past drug response
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum/SAA/SPARTAN: axial spondyloarthritis
- *Documents:* [2026 update of axial spondyloarthritis treatment recommendations, with new juvenile guideline](https://www.rheum-live.com/view/acr-updates-axspa-guidelines-adds-juvenile-recommendations) (2026)
- <sub>`rheuma-108`, checked by an AI acting as a specialist</sub>

**Take an anti-inflammatory drug every day or only when needed for axial spondyloarthritis?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Daily full dose while active / When needed only / Stop once a biologic controls disease
- *It depends on:* pain and stiffness, C-reactive protein, eGFR, ulcer or bowel disease, blood pressure and heart risk, biologic use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum/SAA/SPARTAN: axial spondyloarthritis
- *Documents:* [2026 ACR Guideline Treatment of Adults with Axial Spondyloarthritis (axSpA)](https://www.guidelinecentral.com/insights/jul-2026-acr-adultaxialspondyloarthritis-guideline-spotlight/) (2026)
- <sub>`rheuma-109`, checked by an AI acting as a specialist</sub>

**Change the biologic when uveitis keeps returning in spondyloarthritis?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Change to a TNF inhibitor antibody / Keep the drug and treat attacks with eye drops / Add methotrexate or sulfasalazine
- *It depends on:* attacks per year, current drug, spine control, bowel disease, vision loss, demyelinating disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum/SAA/SPARTAN: axial spondyloarthritis
- *Documents:* [2026 update of axial spondyloarthritis treatment recommendations, with new juvenile guideline](https://www.rheum-live.com/view/acr-updates-axspa-guidelines-adds-juvenile-recommendations) (2026)
- <sub>`rheuma-110`, checked by an AI acting as a specialist</sub>

**Order MRI when it is unclear whether a biologic is controlling spondyloarthritis?**

- *When:* Monitor · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* MRI of the spine or sacroiliac joints / Decide on symptoms and C-reactive protein / Treat non-inflammatory pain and review
- *It depends on:* pain pattern, C-reactive protein, spinal fusion on X-ray, widespread pain, months on the drug, what result would change
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum/SAA/SPARTAN: axial spondyloarthritis
- *Documents:* [2026 ACR Guideline Treatment of Adults with Axial Spondyloarthritis (axSpA)](https://www.guidelinecentral.com/insights/jul-2026-acr-adultaxialspondyloarthritis-guideline-spotlight/) (2026); [2026 update of axial spondyloarthritis treatment recommendations, with new juvenile guideline](https://www.rheum-live.com/view/acr-updates-axspa-guidelines-adds-juvenile-recommendations) (2026)
- <sub>`rheuma-111`, checked by an AI acting as a specialist</sub>

**Space out the biologic when axial spondyloarthritis has been quiet for a year?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue full dose / Lengthen the dosing interval stepwise / Stop the anti-inflammatory drug first
- *It depends on:* months inactive, C-reactive protein, past flare on taper, uveitis or bowel disease, drug cost or side effects, patient preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum/SAA/SPARTAN: axial spondyloarthritis
- *Documents:* [2026 ACR Guideline Treatment of Adults with Axial Spondyloarthritis (axSpA)](https://www.guidelinecentral.com/insights/jul-2026-acr-adultaxialspondyloarthritis-guideline-spotlight/) (2026)
- <sub>`rheuma-112`, checked by an AI acting as a specialist</sub>

**Which drug should follow a failed first biologic in axial spondyloarthritis?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Interleukin-17 inhibitor / Another TNF inhibitor / JAK inhibitor / Check for non-inflammatory pain before switching
- *It depends on:* never worked or stopped working, objective inflammation, uveitis or bowel disease, heart and clot risk, widespread pain, missed doses
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum/SAA/SPARTAN: axial spondyloarthritis
- *Documents:* [2026 ACR Guideline Treatment of Adults with Axial Spondyloarthritis (axSpA)](https://www.guidelinecentral.com/insights/jul-2026-acr-adultaxialspondyloarthritis-guideline-spotlight/) (2026); [2026 update of axial spondyloarthritis treatment recommendations, with new juvenile guideline](https://www.rheum-live.com/view/acr-updates-axspa-guidelines-adds-juvenile-recommendations) (2026)
- <sub>`rheuma-113`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Behcet disease</b> (4)</summary>

**Start a TNF inhibitor at once for sight-threatening eye inflammation in Behcet disease?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* High-dose steroids plus infliximab or adalimumab / High-dose steroids plus azathioprine or cyclosporine / High-dose steroids plus interferon alfa
- *It depends on:* vision and retinal vessel leak, one or both eyes, tuberculosis and hepatitis B tests, eye infection excluded, brain signs of demyelination, past azathioprine or cyclosporine
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* American Uveitis Society: TNF inhibitors in eye inflammation
- <sub>`rheuma-114`, checked by an AI acting as a specialist</sub>

**Start apremilast or colchicine for repeated mouth ulcers in Behcet disease?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Steroid paste or rinse only / Colchicine / Apremilast / Azathioprine or TNF inhibitor when other organs are active
- *It depends on:* ulcers per month and pain, genital ulcers or joint pain, weight loss or diarrhea, depression, eGFR, pregnancy plans
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: apremilast label
- <sub>`rheuma-115`, checked by an AI acting as a specialist</sub>

**Treat a leg vein clot in Behcet disease with immunosuppression alone or add a blood thinner?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Immunosuppression alone / Immunosuppression plus blood thinner after lung artery imaging
- *It depends on:* lung artery aneurysm on CT, coughing blood, clot site and extent, eye or brain disease, bleeding risk, inflammation markers
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`rheuma-065`, checked by an AI acting as a specialist</sub>

**Which first step for coughing blood from a lung artery aneurysm in Behcet disease?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stop blood thinner and give steroids plus cyclophosphamide / Steroids plus infliximab / Add urgent embolization for heavy bleeding / Surgery when embolization fails
- *It depends on:* bleeding volume and oxygen need, aneurysm size and number, clot in lung or heart, current blood thinner, infection, surgical and embolization access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`rheuma-116`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Eosinophilic granulomatosis with polyangiitis</b> (4)</summary>

**Order heart MRI in new eosinophilic granulomatosis with polyangiitis without heart symptoms?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Echocardiogram, ECG and troponin only / Add heart MRI now / Repeat heart tests if symptoms start
- *It depends on:* troponin and natriuretic peptide, ECG changes, echocardiogram result, eosinophil peak, ANCA negative, kidney function for contrast
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum/Vasculitis Foundation: ANCA vasculitis
- *Documents:* [2021 American College of Rheumatology/Vasculitis Foundation Guideline for the Management of…](https://doi.org/10.1002/art.41773) (2021)
- <sub>`rheuma-117`, checked by an AI acting as a specialist</sub>

**Are asthma and very high eosinophils from vasculitis, blood cancer, drugs or parasites?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Biopsy an affected organ and image the heart / Test blood and marrow genes for eosinophil cancer / Test and treat for strongyloides before steroids / Stop the suspect drug and recheck
- *It depends on:* foot or wrist drop, myeloperoxidase ANCA, travel or worm exposure, new drugs, enlarged spleen or high B12 or tryptase, nasal polyps and lung shadows
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR-Rheum/Vasculitis Foundation: ANCA vasculitis
- *Documents:* [2021 American College of Rheumatology/Vasculitis Foundation Guideline for the Management of…](https://doi.org/10.1002/art.41773) (2021)
- <sub>`rheuma-118`, checked by an AI acting as a specialist</sub>

**Use an interleukin-5 blocker or cyclophosphamide for eosinophilic granulomatosis with polyangiitis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Steroids plus mepolizumab or benralizumab / Steroids plus cyclophosphamide or rituximab / Steroids alone
- *It depends on:* heart involvement, nerve or kidney or gut involvement, five-factor score, asthma and sinus disease only, eosinophil count, steroid dose needed
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACR-Rheum/Vasculitis Foundation: ANCA vasculitis; FDA: mepolizumab and benralizumab labels
- *Documents:* [2021 American College of Rheumatology/Vasculitis Foundation Guideline for the Management of…](https://doi.org/10.1002/art.41773) (2021)
- <sub>`rheuma-066`, checked by an AI acting as a specialist</sub>

**Which maintenance drug after severe eosinophilic granulomatosis with polyangiitis is controlled?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Methotrexate, azathioprine or mycophenolate / Mepolizumab or benralizumab / Rituximab / Slow steroid taper alone
- *It depends on:* organ that was threatened, induction drug used, asthma and sinus activity, eosinophil count, pregnancy plans, infections or low IgG
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum/Vasculitis Foundation: ANCA vasculitis; FDA: mepolizumab and benralizumab labels
- *Documents:* [2021 American College of Rheumatology/Vasculitis Foundation Guideline for the Management of…](https://doi.org/10.1002/art.41773) (2021)
- <sub>`rheuma-119`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Fibromyalgia</b> (5)</summary>

**Stop testing and give the diagnosis of fibromyalgia, or look further?**

- *When:* Diagnose · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Give the diagnosis and start treatment / Add targeted tests for a red flag / Order a sleep study while treating
- *It depends on:* widespread pain and fatigue scores, joint swelling or weakness, blood count and thyroid and C-reactive protein, weight loss or fever, snoring, new drugs such as statins
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* VA/DoD: chronic multisymptom illness
- <sub>`rheuma-120`, checked by an AI acting as a specialist</sub>

**Which drug, if any, should join exercise for fibromyalgia?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No drug yet / Duloxetine or milnacipran / Pregabalin / Bedtime sublingual cyclobenzaprine or low-dose amitriptyline
- *It depends on:* sleep quality, depression, current serotonin drugs, opioid use, heart rhythm problems, patient goals
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: fibromyalgia drug labels; VA/DoD: chronic multisymptom illness
- <sub>`rheuma-014`, checked by an AI acting as a specialist</sub>

**Which program for a teenager with fibromyalgia who is missing school?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Graded exercise plus cognitive behavioral therapy as outpatient / Intensive day or inpatient pain program / School return plan with sleep treatment first
- *It depends on:* school days missed, sleep, anxiety or depression, activity level, family response to pain, inflammatory disease excluded
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`rheuma-121`, checked by an AI acting as a specialist</sub>

**Taper opioids in a person with fibromyalgia who has taken them for years?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Slow agreed taper with other treatment added / Switch to buprenorphine / Continue at the current dose with naloxone and review
- *It depends on:* daily dose and duration, function and pain benefit, sedatives or alcohol, sleep apnea, opioid use disorder signs, willingness and support
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: opioid prescribing for pain; VA/DoD: opioid therapy
- *Documents:* [CDC Clinical Practice Guideline for Prescribing Opioids for Pain - United States, 2022](https://doi.org/10.15585/mmwr.rr7103a1) (2022); [VA/DoD Clinical Practice Guideline for the Use of Opioids in the Management of Chronic Pain](https://www.healthquality.va.gov/guidelines/Pain/cot/VADoDOpioidsCPG.pdf) (2022)
- <sub>`rheuma-122`, checked by an AI acting as a specialist</sub>

**Keep fibromyalgia follow-up in rheumatology, or return it to primary care?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* return with a written plan / one more visit, then return / shared care with a pain or mental health program
- *It depends on:* diagnosis settled, inflammatory disease also present, exercise and sleep program under way, opioid use, primary care doctor's confidence, patient's view
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`rheuma-312`, draft</sub>

</details>

<details>
<summary><b>Flare calls and messages</b> (2)</summary>

**Which rheumatology nurse line messages should be answered first this morning?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* call now / call back today / reply by message within days / pass to the refill team
- *It depends on:* fever on immune drugs, sudden sight or weakness change, one hot joint, pregnancy, drug side effect, days since the message
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`rheuma-276`, draft</sub>

**See a patient who reports an arthritis flare this week, or manage it from home?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* visit within days / phone or video plan with a set check-back / nurse joint check first / urgent care today
- *It depends on:* number of swollen joints, fever or single hot joint, drug doses missed, home monitoring trend, past flares settled by phone, diabetes or bleeding risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: telemedicine
- <sub>`rheuma-277`, draft</sub>

</details>

<details>
<summary><b>Giant cell arteritis</b> (12)</summary>

**Order artery ultrasound or temporal artery biopsy first for suspected giant cell arteritis?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Artery ultrasound of head and armpit vessels first / Temporal artery biopsy first / MRI or PET scan of vessels first / Ultrasound then biopsy if unclear
- *It depends on:* local ultrasound skill and speed, days already on steroids, head or limb symptoms, pretest likelihood, blood thinner use, access to MRI or PET
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACR-Rheum/Vasculitis Foundation: giant cell arteritis
- *Documents:* [2021 American College of Rheumatology/Vasculitis Foundation Guideline for the Management of…](https://doi.org/10.1002/art.41774) (2021)
- *Also faced in:* [Ophthalmology](ophthalmology.md)
- <sub>`rheuma-123`, checked by an AI acting as a specialist</sub>

**Is a temporal artery biopsy still worth doing after this many days on steroids?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* biopsy at the next date / scan other arteries instead / treat on clinical grounds without biopsy
- *It depends on:* days on steroids, starting symptoms, ultrasound result and quality, surgeon date, steroid side effects, change in plan if negative
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR/Vasculitis Foundation: giant cell arteritis
- *Documents:* [2021 American College of Rheumatology/Vasculitis Foundation Guideline for the Management of…](https://doi.org/10.1002/art.41774) (2021)
- <sub>`rheuma-283`, draft</sub>

**Is giant cell arteritis likely enough to use a same-week fast-track scan slot?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* urgent scan slot and treatment / scan within the week / look for another cause first
- *It depends on:* age, new headache or scalp pain, jaw pain or sight change, C-reactive protein, artery exam, other likely cause
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACR/Vasculitis Foundation: giant cell arteritis
- *Documents:* [Validity of the EULAR recommendations on the use of ultrasound in the diagnosis of giant cell…](https://doi.org/10.1136/rmdopen-2021-002120) (2022)
- <sub>`rheuma-282`, draft</sub>

**Add tocilizumab or upadacitinib to steroids for new giant cell arteritis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Tocilizumab plus steroid taper / Upadacitinib plus steroid taper / Methotrexate plus steroid taper / Steroids alone
- *It depends on:* vision loss, large-artery disease on imaging, diabetes or fracture risk, bowel perforation risk, heart and clot risk, infection history
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum/Vasculitis Foundation: giant cell arteritis; FDA: upadacitinib label
- *Documents:* [2021 American College of Rheumatology/Vasculitis Foundation Guideline for the Management of…](https://doi.org/10.1002/art.41774) (2021); [EULAR 2026 Recommendations for the Management of PMR, GCA, and Takayasu Arteritis (RheumNow…](https://rheumnow.com/node/50132) (2026)
- <sub>`rheuma-017`, checked by an AI acting as a specialist</sub>

**Open a narrowed arm or leg artery now, or step up drugs first, in giant cell arteritis?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Step up immune drugs and recheck / Urgent stent or bypass with high-dose steroids / Planned repair once inflammation is quiet
- *It depends on:* rest pain or tissue loss, pulse and limb pressure, inflammation on vessel scan, aortic aneurysm at risk of rupture, current drugs, surgical risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR-Rheum/Vasculitis Foundation: giant cell arteritis
- *Documents:* [2021 American College of Rheumatology/Vasculitis Foundation Guideline for the Management of…](https://doi.org/10.1002/art.41774) (2021); [EULAR 2026 Recommendations for the Management of PMR, GCA, and Takayasu Arteritis (RheumNow…](https://rheumnow.com/node/50132) (2026)
- <sub>`rheuma-124`, checked by an AI acting as a specialist</sub>

**Start high-dose steroids before testing for suspected giant cell arteritis?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Oral high-dose steroids now / Intravenous pulse steroids now / Same-day ultrasound before treating
- *It depends on:* vision change, jaw pain on chewing, age over 50, C-reactive protein, scalp tenderness, uncontrolled diabetes
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACR-Rheum/Vasculitis Foundation: giant cell arteritis
- *Documents:* [2021 American College of Rheumatology/Vasculitis Foundation Guideline for the Management of…](https://doi.org/10.1002/art.41774) (2021); [EULAR 2026 Recommendations for the Management of PMR, GCA, and Takayasu Arteritis (RheumNow…](https://rheumnow.com/node/50132) (2026)
- *Also faced in:* [Neurology and stroke](neurology-and-stroke.md)
- <sub>`rheuma-015`, checked by an AI acting as a specialist</sub>

**Stop steroids when the temporal artery biopsy is negative?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue and image large vessels / Biopsy the other side / Taper off and look for another cause
- *It depends on:* pretest likelihood, biopsy length, days on steroids before biopsy, response to steroids, large-vessel imaging, another diagnosis
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR-Rheum/Vasculitis Foundation: giant cell arteritis
- *Documents:* [2021 American College of Rheumatology/Vasculitis Foundation Guideline for the Management of…](https://doi.org/10.1002/art.41774) (2021)
- <sub>`rheuma-016`, checked by an AI acting as a specialist</sub>

**Admit for intravenous steroids when giant cell arteritis takes sight in one eye?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Admit for intravenous pulse steroids / High-dose tablets at once while infusion is arranged / High-dose tablets and same-day eye review
- *It depends on:* hours since sight loss, passing sight loss in the other eye, time to first infusion, glucose control, heart failure, clinical likelihood
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR-Rheum/Vasculitis Foundation: giant cell arteritis
- *Documents:* [2021 American College of Rheumatology/Vasculitis Foundation Guideline for the Management of…](https://doi.org/10.1002/art.41774) (2021)
- <sub>`rheuma-125`, checked by an AI acting as a specialist</sub>

**Raise steroids when inflammation markers climb but giant cell arteritis causes no symptoms?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Keep dose and recheck soon / Image vessels / Raise steroids
- *It depends on:* new headache or vision change, size of marker rise, infection, tocilizumab use, vessel imaging, current steroid dose
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR-Rheum/Vasculitis Foundation: giant cell arteritis
- *Documents:* [2021 American College of Rheumatology/Vasculitis Foundation Guideline for the Management of…](https://doi.org/10.1002/art.41774) (2021)
- <sub>`rheuma-018`, checked by an AI acting as a specialist</sub>

**Stop tocilizumab after a year of quiet giant cell arteritis?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop and watch closely / Space out doses / Continue the same dose / Change to methotrexate
- *It depends on:* months in remission off steroids, past relapses, large artery disease, infections or low neutrophils, sight loss at onset, patient preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum/Vasculitis Foundation: giant cell arteritis
- *Documents:* [2021 American College of Rheumatology/Vasculitis Foundation Guideline for the Management of…](https://doi.org/10.1002/art.41774) (2021)
- <sub>`rheuma-126`, checked by an AI acting as a specialist</sub>

**Which treatment change when headache or jaw pain returns as steroids come down?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Raise steroids and add tocilizumab / Raise steroids and add upadacitinib or methotrexate / Raise to the last effective dose only / Image or repeat tests before changing
- *It depends on:* sight symptoms, current steroid dose, drug already added, C-reactive protein, artery scan findings, infection or another cause of headache
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR-Rheum/Vasculitis Foundation: giant cell arteritis
- *Documents:* [2021 American College of Rheumatology/Vasculitis Foundation Guideline for the Management of…](https://doi.org/10.1002/art.41774) (2021); [EULAR 2026 Recommendations for the Management of PMR, GCA, and Takayasu Arteritis (RheumNow…](https://rheumnow.com/node/50132) (2026)
- <sub>`rheuma-127`, checked by an AI acting as a specialist</sub>

**Order regular aorta imaging after giant cell arteritis treatment ends?**

- *When:* Hand over and follow up · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* No routine imaging / Periodic CT or MRI angiography / Yearly chest X-ray and echocardiogram
- *It depends on:* large-vessel involvement at diagnosis, aortic size on first imaging, aortic valve leak, blood pressure, age and frailty, kidney function for contrast
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum/Vasculitis Foundation: giant cell arteritis
- *Documents:* [2021 American College of Rheumatology/Vasculitis Foundation Guideline for the Management of…](https://doi.org/10.1002/art.41774) (2021)
- <sub>`rheuma-067`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Gout</b> (15)</summary>

**Treat a high urate level in a person with kidney disease who has never had gout?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No urate drug / Review diuretics, alcohol and weight / Start allopurinol
- *It depends on:* serum urate, eGFR trend, kidney stones, crystal deposits on imaging, diuretic use, chemotherapy planned
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum: gout
- *Documents:* [Management of Gout: Update from the American College of Rheumatology](https://www.aafp.org/pubs/afp/issues/2021/0800/p209.html) (2021)
- <sub>`rheuma-128`, checked by an AI acting as a specialist</sub>

**Admit an older adult who cannot walk because of a presumed gout or pseudogout attack?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Emergency joint sampling then decide on admission / Admit for treatment and mobility care / Treat at home with a next-day check when infection is excluded
- *It depends on:* fever or confusion, one joint or several, joint replacement or immune drugs, help at home, kidney function, falls
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`rheuma-267`, draft</sub>

**Order dual-energy CT when gout is suspected but no joint fluid can be obtained?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Ultrasound / Dual-energy CT / Treat by clinical score / Aspirate under image guidance
- *It depends on:* fever or infection risk, days since onset, serum urate, joint involved, ultrasound findings, past similar attacks
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACR: inflammatory arthritis imaging
- *Documents:* [ACR Appropriateness Criteria® Chronic Extremity Joint Pain-Suspected Inflammatory Arthritis,…](https://doi.org/10.1016/j.jacr.2023.02.020) (2023)
- <sub>`rheuma-129`, checked by an AI acting as a specialist</sub>

**Start pegloticase for gout with tophi that persists on urate-lowering tablets?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Pegloticase plus methotrexate / Pegloticase alone / Raise or change the tablet first
- *It depends on:* enzyme G6PD test, urate on highest tolerated tablet dose, tophi and flare rate, heart failure, able to take methotrexate, pregnancy plans
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum: gout; FDA: pegloticase label
- *Documents:* [Management of Gout: Update from the American College of Rheumatology](https://www.aafp.org/pubs/afp/issues/2021/0800/p209.html) (2021)
- <sub>`rheuma-130`, checked by an AI acting as a specialist</sub>

**Start urate-lowering treatment after a first gout flare?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Do not start yet / Start now with flare prevention / Start after the flare settles
- *It depends on:* tophi, erosions on X-ray, kidney disease stage, serum urate, kidney stones, patient preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum: gout; ACP: gout
- *Documents:* [2020 American College of Rheumatology Guideline for the Management of Gout](https://doi.org/10.1002/art.41247) (2020); [Management of Gout: Update from the American College of Rheumatology](https://www.aafp.org/pubs/afp/issues/2021/0800/p209.html) (2021); [Management of Acute and Recurrent Gout: A Clinical Practice Guideline From the American…](https://doi.org/10.7326/m16-0570) (2017)
- <sub>`rheuma-020`, checked by an AI acting as a specialist</sub>

**Which drug should treat a gout flare when kidney disease, diabetes or heart failure limit the choice?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Reduced-dose colchicine / Short steroid course by mouth / Steroid injection into the joint / Interleukin-1 inhibitor
- *It depends on:* eGFR, heart failure stability, glucose control, blood thinner use, interacting drugs such as clarithromycin, infection excluded
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum: gout; FDA: colchicine label
- *Documents:* [2020 American College of Rheumatology Guideline for the Management of Gout](https://doi.org/10.1002/art.41247) (2020)
- <sub>`rheuma-019`, checked by an AI acting as a specialist</sub>

**Give colchicine for a gout flare to a transplant recipient on cyclosporine or tacrolimus?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Raise prednisone briefly / Reduced single colchicine dose / Steroid joint injection / Interleukin-1 inhibitor
- *It depends on:* eGFR and liver function, which transplant drug, colchicine already taken this week, blood counts, muscle weakness, infection excluded
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: colchicine label; ACR-Rheum: gout
- *Documents:* [COLCRYS (colchicine) prescribing information](https://www.accessdata.fda.gov/drugsatfda_docs/label/2019/022352s022lbl.pdf) (2019); [2020 American College of Rheumatology Guideline for the Management of Gout](https://doi.org/10.1002/art.41247) (2020)
- <sub>`rheuma-131`, checked by an AI acting as a specialist</sub>

**Keep raising allopurinol in kidney disease when urate stays above target?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Raise allopurinol stepwise / Fix adherence and recheck / Switch to febuxostat / Move to pegloticase
- *It depends on:* serum urate, current dose, eGFR, adherence, rash or liver enzyme rise, heart disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum: gout; FDA: febuxostat label
- *Documents:* [2020 American College of Rheumatology Guideline for the Management of Gout](https://doi.org/10.1002/art.41247) (2020); [Management of Gout: Update from the American College of Rheumatology](https://www.aafp.org/pubs/afp/issues/2021/0800/p209.html) (2021)
- <sub>`rheuma-021`, checked by an AI acting as a specialist</sub>

**Stop or continue allopurinol when a flare starts or the patient is admitted?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* continue the same dose / hold for a stated reason with a restart date / stop for possible drug allergy
- *It depends on:* how long on it, new rash or fever, kidney function change, target urate reached, azathioprine or other interacting drug, able to swallow
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: gout
- *Documents:* [2020 American College of Rheumatology Guideline for the Management of Gout](https://doi.org/10.1002/art.41247) (2020)
- <sub>`rheuma-300`, draft</sub>

**Replace a thiazide water pill after gout is diagnosed?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Change to losartan / Keep it and start urate-lowering treatment / Change to another blood pressure drug
- *It depends on:* blood pressure control, heart failure or swelling, serum urate, potassium and eGFR, urate-lowering plan, drugs already tried
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum: gout
- *Documents:* [Management of Gout: Update from the American College of Rheumatology](https://www.aafp.org/pubs/afp/issues/2021/0800/p209.html) (2021)
- <sub>`rheuma-132`, checked by an AI acting as a specialist</sub>

**Stop febuxostat after a heart attack in a person with gout?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Change to allopurinol / Continue after shared decision / Change to probenecid
- *It depends on:* past allopurinol reaction, HLA-B\*5801 result, urate control, tophi, eGFR and kidney stones, patient view of risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum: gout; FDA: febuxostat label
- *Documents:* [Management of Gout: Update from the American College of Rheumatology](https://www.aafp.org/pubs/afp/issues/2021/0800/p209.html) (2021)
- <sub>`rheuma-133`, checked by an AI acting as a specialist</sub>

**Stop flare prevention after six months on urate-lowering treatment?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop / Continue until urate is at target and flares end / Change to low-dose prednisone or an anti-inflammatory drug
- *It depends on:* serum urate at target, recent flares, remaining tophi, eGFR, statin or other colchicine interactions, muscle symptoms
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum: gout
- *Documents:* [2020 American College of Rheumatology Guideline for the Management of Gout](https://doi.org/10.1002/art.41247) (2020); [Management of Gout: Update from the American College of Rheumatology](https://www.aafp.org/pubs/afp/issues/2021/0800/p209.html) (2021)
- <sub>`rheuma-134`, checked by an AI acting as a specialist</sub>

**Stop urate-lowering treatment after years without a gout flare?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue for life / Lower the dose while urate stays at target / Stop and watch for flares
- *It depends on:* serum urate on treatment, past tophi, kidney disease or stones, side effects, pill burden, life expectancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum: gout
- *Documents:* [Management of Gout: Update from the American College of Rheumatology](https://www.aafp.org/pubs/afp/issues/2021/0800/p209.html) (2021)
- <sub>`rheuma-135`, checked by an AI acting as a specialist</sub>

**Which urate-lowering plan suits a person who developed a rash on allopurinol?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stop and use febuxostat after full recovery / Supervised allopurinol desensitization if the rash was mild / Probenecid
- *It depends on:* fever or mucosal sores, eosinophils and liver enzymes, HLA-B\*5801 result, eGFR, heart disease, kidney stones
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR-Rheum: gout; FDA: allopurinol label
- *Documents:* [Management of Gout: Update from the American College of Rheumatology](https://www.aafp.org/pubs/afp/issues/2021/0800/p209.html) (2021)
- <sub>`rheuma-136`, checked by an AI acting as a specialist</sub>

**Recheck urate and change the gout drug dose now, or later?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* recheck in weeks and raise by protocol / hold dose and repeat / move to regular long-interval checks
- *It depends on:* weeks since the last change, last urate, flares since then, tablets missed, kidney function, rash or side effects
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: gout
- *Documents:* [2020 American College of Rheumatology Guideline for the Management of Gout](https://doi.org/10.1002/art.41247) (2020)
- <sub>`rheuma-301`, draft</sub>

</details>

<details>
<summary><b>Hand osteoarthritis</b> (1)</summary>

**Which drug for hand osteoarthritis that flares with swollen finger joints?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Anti-inflammatory gel with splints and hand exercise / Short oral anti-inflammatory course / Short low-dose prednisone course / Time-limited methotrexate trial
- *It depends on:* number of swollen joints, erosions on X-ray, psoriasis or rheumatoid antibodies, kidney and ulcer risk, diabetes, hand function
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum/Arthritis Foundation: osteoarthritis
- *Documents:* [2019 American College of Rheumatology/Arthritis Foundation Guideline for the Management of…](https://doi.org/10.1002/art.41142) (2020)
- <sub>`rheuma-274`, draft</sub>

</details>

<details>
<summary><b>IgA vasculitis</b> (2)</summary>

**Admit a child with IgA vasculitis who has belly pain and a purple leg rash?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Send home with urine and blood pressure checks / Admit and ultrasound the abdomen / Admit, start steroids and call surgery
- *It depends on:* severity of belly pain, blood in stool, vomiting or signs of bowel telescoping, urine protein and blood, blood pressure, scrotal pain
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`rheuma-068`, checked by an AI acting as a specialist</sub>

**Biopsy the kidney in an adult with IgA vasculitis and abnormal urine?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Biopsy now / Repeat urine and eGFR within weeks / Start kidney protection drugs and biopsy if protein persists
- *It depends on:* urine protein over a day, eGFR trend, blood pressure, urine blood lasting weeks, bleeding risk, age over 50 with possible cancer
- *AI:* ● recommends. Today: early research
- *Guidance to check:* KDIGO: IgA nephropathy and IgA vasculitis
- *Documents:* [KDIGO 2025 IgAV Guideline Key Takeaways](https://kdigo.org/wp-content/uploads/2025/09/KDIGO-2025-IgAV-Guideline-Key-Takeaways.pdf) (2025)
- <sub>`rheuma-137`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>IgG4-related disease</b> (4)</summary>

**Biopsy a mass that looks like IgG4 disease before starting steroids?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Core or surgical biopsy first / Biopsy a safer second site / Short steroid trial with early scan / Watch and rescan
- *It depends on:* site and biopsy risk, blood IgG4 level, other typical organs swollen, weight loss or cancer markers, eosinophils or ANCA, urgency of obstruction
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR-Rheum/EULAR: IgG4-related disease classification
- <sub>`rheuma-138`, checked by an AI acting as a specialist</sub>

**Add a B-cell drug at the start of treatment for IgG4-related disease?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Steroids alone / Steroid taper plus inebilizumab / Steroid taper plus rituximab
- *It depends on:* organs involved, bile duct or kidney threat, diabetes, past relapse, infection history, cancer excluded on biopsy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: inebilizumab label; IgG4ward! Foundation: IgG4-related disease
- *Documents:* [The IgG4ward! Foundation guidelines on the treatment of IgG4-related disease](https://doi.org/10.1016/s2665-9913%2826%2900312-7) (2027)
- <sub>`rheuma-022`, checked by an AI acting as a specialist</sub>

**Stent blocked ureters or rely on steroids for IgG4 scarring behind the belly lining?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Ureter stent or kidney drain now plus steroids / Steroids with close kidney checks / Drain and biopsy before steroids / Surgical release when stents fail
- *It depends on:* creatinine and speed of rise, one or both kidneys blocked, urine infection, potassium, active inflammation on scan, biopsy done
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IgG4ward! Foundation: IgG4-related disease
- *Documents:* [The IgG4ward! Foundation guidelines on the treatment of IgG4-related disease](https://doi.org/10.1016/s2665-9913%2826%2900312-7) (2027)
- <sub>`rheuma-139`, checked by an AI acting as a specialist</sub>

**Treat now or watch IgG4 disease that causes no symptoms?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start treatment now / Watch with set tests and scans / Remove the lump when it is single and accessible
- *It depends on:* organ at risk such as bile duct or kidney or aorta, liver and kidney tests, change on scans, diabetes, cancer excluded, patient preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IgG4ward! Foundation: IgG4-related disease
- *Documents:* [The IgG4ward! Foundation guidelines on the treatment of IgG4-related disease](https://doi.org/10.1016/s2665-9913%2826%2900312-7) (2027)
- <sub>`rheuma-140`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Immunosuppressant safety</b> (18)</summary>

**Finish shingles vaccination before starting a JAK inhibitor, or start now?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Start after the first dose / Finish both doses first / Start now and vaccinate alongside / Choose another drug class
- *It depends on:* age, past shingles, disease severity, prednisone dose, other drug options, time until second dose
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum: vaccination in rheumatic disease; CDC: shingles vaccine
- *Documents:* [2022 American College of Rheumatology Guideline for Vaccinations in Patients With Rheumatic…](https://doi.org/10.1002/art.42386) (2023)
- <sub>`rheuma-141`, checked by an AI acting as a specialist</sub>

**Send a patient on a biologic who calls with a fever to the emergency department tonight?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Emergency visit now / Same-day clinic visit with labs / Hold the drug and call back in hours
- *It depends on:* chills or confusion, steroid dose, drug type and last dose, neutrophil count, localizing symptoms, tocilizumab hiding fever or markers
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`rheuma-023`, checked by an AI acting as a specialist</sub>

**Send for urgent CT when a patient on an interleukin-6 blocker or JAK inhibitor has belly pain?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Emergency visit with CT and surgical review / Same-day exam and blood tests / Hold the drug and recheck next day if mild
- *It depends on:* past diverticulitis, steroid or anti-inflammatory use, bowel habit and vomiting, tenderness on exam, normal C-reactive protein hiding disease, last dose
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: tocilizumab label; FDA: JAK inhibitor labels
- <sub>`rheuma-142`, checked by an AI acting as a specialist</sub>

**Order TPMT and NUDT15 gene tests before azathioprine, or start low and watch counts?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Gene tests before the first dose / Start low with frequent blood counts while results are pending / Choose a different drug
- *It depends on:* ancestry, urgency, allopurinol or febuxostat use, baseline blood count, recent transfusion, access to weekly blood tests
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* CPIC: thiopurines and TPMT and NUDT15; FDA: azathioprine label
- *Documents:* [Clinical Pharmacogenetics Implementation Consortium (CPIC) Guideline for Thiopurine Dosing…](https://doi.org/10.1002/cpt.70209) (2026)
- <sub>`rheuma-143`, checked by an AI acting as a specialist</sub>

**Start the biologic after an unclear tuberculosis blood test in a patient on steroids?**

- *When:* Diagnose · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat the blood test or use another brand / Add a skin test / Start preventive treatment if risk is high / Go ahead with yearly symptom checks if risk is low
- *It depends on:* birth or travel in high-risk area, contact history, chest X-ray, steroid dose at testing, urgency of treatment, BCG vaccine
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATS/IDSA/CDC: tuberculosis diagnosis
- <sub>`rheuma-144`, checked by an AI acting as a specialist</sub>

**Give folinic acid for mouth sores and low blood counts on methotrexate?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Admit and give folinic acid now / Stop methotrexate and repeat counts tomorrow / Stop and raise folic acid
- *It depends on:* neutrophil and platelet count, creatinine rise, accidental daily dosing, trimethoprim use, fever, methotrexate level
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: methotrexate label
- <sub>`rheuma-024`, checked by an AI acting as a specialist</sub>

**Which arthritis drug after a recent cancer diagnosis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Conventional drugs such as hydroxychloroquine, sulfasalazine or methotrexate / Rituximab / TNF inhibitor after joint decision with oncology / Low-dose steroid as a bridge
- *It depends on:* cancer type and stage, years since treatment, melanoma or lymphoma, current checkpoint inhibitor, arthritis severity, oncologist view
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR-Rheum: rheumatoid arthritis treatment; FDA: JAK inhibitor labels
- *Documents:* [2021 American College of Rheumatology Guideline for the Treatment of Rheumatoid Arthritis](https://doi.org/10.1002/art.41752) (2021)
- <sub>`rheuma-145`, checked by an AI acting as a specialist</sub>

**Delay rituximab so vaccines can be given first?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Vaccinate then give rituximab about two weeks later / Give rituximab now and vaccinate before the next dose / Give flu vaccine now and time the others
- *It depends on:* disease urgency, months since last dose, flu season, vaccines due, prednisone dose, past poor vaccine response
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum: vaccination in rheumatic disease; CDC: adult immunization schedule
- *Documents:* [2022 American College of Rheumatology Guideline for Vaccinations in Patients With Rheumatic…](https://doi.org/10.1002/art.42386) (2023)
- *Also faced in:* [Infectious disease](infectious-disease.md)
- <sub>`rheuma-146`, checked by an AI acting as a specialist</sub>

**Hold methotrexate for two weeks after a flu vaccine?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Hold for two weeks after the vaccine / Continue without a break
- *It depends on:* disease activity, past flare when doses were missed, other immune drugs, age, steroid dose, patient preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum: vaccination in rheumatic disease
- *Documents:* [2022 American College of Rheumatology Guideline for Vaccinations in Patients With Rheumatic…](https://doi.org/10.1002/art.42386) (2023)
- <sub>`rheuma-147`, checked by an AI acting as a specialist</sub>

**Move biologic infusions out of the hospital, or change to self-injection?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Hospital infusion unit / Office or community infusion center / Home infusion with a nurse / Change to a self-injected form
- *It depends on:* past infusion reaction, disease control, heart failure or frailty, drug available as an injection, travel distance, insurance cover
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum: infusion site of service
- <sub>`rheuma-266`, draft</sub>

**Refill methotrexate or leflunomide when the safety blood tests are overdue?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* refill a short supply with tests this week / full refill with a dated order / hold until results are back
- *It depends on:* weeks overdue, last results and trend, kidney function, alcohol use, new antibiotic or illness, time on a stable dose
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: rheumatoid arthritis
- <sub>`rheuma-286`, draft</sub>

**Which vaccines to give at today's rheumatology visit, and who gives the rest?**

- *When:* Dose and deliver · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* give due nonlive vaccines now / send a dated request to pharmacy or family doctor / delay one vaccine until drug timing fits
- *It depends on:* vaccine record, current steroid dose, next B-cell drug date, live vaccine needed, stock in clinic, pharmacy or family doctor access
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: vaccinations in rheumatic disease
- *Documents:* [2022 American College of Rheumatology Guideline for Vaccinations in Patients With Rheumatic…](https://doi.org/10.1002/art.42386) (2023)
- <sub>`rheuma-311`, draft</sub>

**Hold, lower or continue methotrexate when liver enzymes rise?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat before the next dose / Lower the dose / Hold and look for a cause / Test for liver scarring by elastography
- *It depends on:* size and duration of rise, timing of blood draw after dose, alcohol and new drugs, body weight and diabetes, hepatitis B and C tests, albumin and platelets
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: methotrexate label
- <sub>`rheuma-148`, checked by an AI acting as a specialist</sub>

**Restart the same biologic after hospital treatment for a serious infection?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Restart the same drug after recovery / Switch to a lower-risk drug class / Use conventional drugs only / Lower steroids first and delay
- *It depends on:* organism and source control, antibiotics finished, steroid dose, other infection risks, arthritis or vasculitis threat, past infections
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR-Rheum: rheumatoid arthritis treatment
- *Documents:* [2021 American College of Rheumatology Guideline for the Treatment of Rheumatoid Arthritis](https://doi.org/10.1002/art.41752) (2021)
- <sub>`rheuma-149`, checked by an AI acting as a specialist</sub>

**Space out safety blood tests for a patient on stable long-term methotrexate?**

- *When:* Monitor · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Test every three months / Test every six months / Keep testing every one to two months
- *It depends on:* months on a stable dose, past abnormal counts or liver enzymes, eGFR, alcohol use, other drugs toxic to liver or marrow, age
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum: rheumatoid arthritis treatment
- <sub>`rheuma-025`, checked by an AI acting as a specialist</sub>

**Stop a TNF inhibitor when new numbness, weakness or vision loss appears?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop now with urgent MRI and neurology review / Hold the next dose until tests are back / Continue when a pinched nerve is proven
- *It depends on:* hours or days since onset, one or both sides, bladder or walking change, nerve entrapment signs, family history of multiple sclerosis, infection signs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: TNF inhibitor labels
- <sub>`rheuma-265`, draft</sub>

**Which abnormal safety blood results need a call today rather than at the next visit?**

- *When:* Monitor · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* call now and hold the drug / repeat within days / note for the next visit
- *It depends on:* size and speed of change, low white cells or platelets, fever or mouth sores, drug and dose, kidney function, new interacting drug
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: rheumatoid arthritis
- <sub>`rheuma-287`, draft</sub>

**Send in a patient who took weekly methotrexate on several days in a row?**

- *When:* Monitor · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* emergency department now / poison center call and same-day blood tests / hold the drug and repeat blood tests on poison center advice
- *It depends on:* number of extra doses, time since the last one, kidney function, mouth sores or fever, other drugs, ability to return for tests
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ISMP: oral methotrexate errors; America's Poison Centers: methotrexate
- <sub>`rheuma-288`, draft</sub>

</details>

<details>
<summary><b>Immunotherapy and drug-caused arthritis</b> (4)</summary>

**Reduce arthritis drugs before starting cancer immunotherapy in a person with rheumatoid arthritis?**

- *When:* Prevent and screen · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Keep conventional drugs and lowest steroid dose / Pause or change the biologic / Continue all drugs with joint oncology follow-up
- *It depends on:* arthritis activity, current drug class, steroid dose, cancer stage and urgency, past flare on taper, patient priorities
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CRA: immunotherapy with rheumatic disease
- *Documents:* [Canadian Rheumatology Association/Canadian Research Group of Rheumatology in Immuno-Oncology…](https://doi.org/10.3899/jrheum.2025-0481) (2025)
- <sub>`rheuma-150`, checked by an AI acting as a specialist</sub>

**Is shoulder and hip stiffness on a checkpoint inhibitor polymyalgia or something more dangerous?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Low-dose prednisone as polymyalgia / Urgent giant cell arteritis treatment and tests / Admit for muscle and heart inflammation tests
- *It depends on:* headache, jaw pain or vision change, creatine kinase, troponin, weakness or double vision, C-reactive protein, bone metastases
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SITC: immunotherapy side effects; ASCO: immunotherapy side effects
- *Documents:* [Society for Immunotherapy of Cancer (SITC) clinical practice guideline on immune checkpoint…](https://doi.org/10.1136/jitc-2021-002435) (2021)
- <sub>`rheuma-151`, checked by an AI acting as a specialist</sub>

**Which first treatment suits new joint swelling on a checkpoint inhibitor?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Anti-inflammatory drug / Low-dose prednisone / Steroid joint injection / Higher-dose prednisone and pause immunotherapy
- *It depends on:* number of swollen joints, loss of self-care, infection or crystals excluded, bone metastasis on imaging, kidney function, planned immunotherapy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO: immunotherapy side effects; SITC: immunotherapy side effects
- *Documents:* [Management of Immune-Related Adverse Events in Patients Treated With Immune Checkpoint…](https://doi.org/10.1200/jco.21.01440) (2021); [Society for Immunotherapy of Cancer (SITC) clinical practice guideline on immune checkpoint…](https://doi.org/10.1136/jitc-2021-002435) (2021)
- <sub>`rheuma-152`, checked by an AI acting as a specialist</sub>

**Which drug should replace steroids when checkpoint inhibitor arthritis lasts for weeks?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Methotrexate or hydroxychloroquine / TNF inhibitor / Interleukin-6 blocker
- *It depends on:* prednisone dose needed, colitis or bowel perforation history, liver enzymes, tuberculosis and hepatitis tests, cancer response, time to benefit
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SITC: immunotherapy side effects; ASCO: immunotherapy side effects
- *Documents:* [Society for Immunotherapy of Cancer (SITC) clinical practice guideline on immune checkpoint…](https://doi.org/10.1136/jitc-2021-002435) (2021)
- <sub>`rheuma-153`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Infusion visits</b> (5)</summary>

**Give today's cyclophosphamide pulse, or delay it?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* give as planned / give a lower dose / delay with a repeat count in days
- *It depends on:* white cell count, infection signs, urine blood, kidney function, pregnancy test, organ threat if delayed
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR/Vasculitis Foundation: ANCA vasculitis
- <sub>`rheuma-292`, draft</sub>

**Who gets the infusion chair when more patients are due than chairs today?**

- *When:* Dose and deliver · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* keep today's chair / move to another day this week / move to another site or injection
- *It depends on:* organ or sight threat, days overdue, infusion length, past reaction needing closer watch, other site or injection form, travel distance
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`rheuma-293`, draft</sub>

**Shorten the infusion time after several infusions without a reaction?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* standard rate / stepwise faster rate / slower rate with premedication
- *It depends on:* number of smooth infusions, drug and dose, past flushing or wheeze, time since last dose, heart disease, staff watching
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Infusion Nurses Society: infusion therapy standards
- <sub>`rheuma-294`, draft</sub>

**Give steroid pulses in hospital, in an infusion center or at home?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* hospital bed / daily infusion center visits / home infusion / high-dose tablets
- *It depends on:* organ at risk, heart disease or low potassium, diabetes, infection, past mood reaction, home support and nurse visits
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: systemic lupus
- <sub>`rheuma-295`, draft</sub>

**Which glucose and blood pressure schedule is needed during steroid pulses?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Once each visit / Several times over the day / Add home glucose checks through the evening with call limits / Continuous heart monitoring with regular glucose checks
- *It depends on:* diabetes and its drugs, first glucose reading, kidney disease, blood pressure today, steroid dose and timing, going home between doses, heart disease and potassium
- *AI:* ● recommends. Today: early research
- *Guidance to check:* American Diabetes Association: steroid-related high glucose
- <sub>`rheuma-296`, draft</sub>

</details>

<details>
<summary><b>Joint injection</b> (2)</summary>

**Use ultrasound or X-ray guidance for this joint injection, or feel for landmarks?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* landmarks / ultrasound / X-ray guidance
- *It depends on:* which joint, body size, failed past attempt, fluid amount, blood thinner, skilled operator and machine today
- *AI:* ● recommends. Today: early research
- *Guidance to check:* American College of Radiology: joint injection; ACR: musculoskeletal ultrasound
- <sub>`rheuma-298`, draft</sub>

**Inject the same joint again now, or wait longer?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* repeat now / wait a set number of weeks / stop injections and change the plan
- *It depends on:* weeks since the last injection, size and length of benefit, injections this year, cartilage damage, diabetes, surgery being planned
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR/Arthritis Foundation: osteoarthritis
- <sub>`rheuma-297`, draft</sub>

</details>

<details>
<summary><b>Juvenile arthritis</b> (15)</summary>

**Which eye exam schedule suits a child with juvenile arthritis and no eye symptoms?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Every three months / Every six to twelve months / Within weeks after a treatment change
- *It depends on:* age at onset, antinuclear antibody, arthritis type, disease duration, past uveitis, recent drug taper
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum: juvenile arthritis uveitis
- *Documents:* [2026 American College of Rheumatology (ACR) Juvenile Idiopathic Arthritis (JIA) Guidelines:…](https://assets.contentstack.io/v3/assets/bltee37abb6b278ab2c/blt4e307b8933591fa5/jia-guidelines-summary-2026.pdf) (2026)
- *Also faced in:* [Ophthalmology](ophthalmology.md)
- <sub>`rheuma-026`, checked by an AI acting as a specialist</sub>

**Order lung tests in a child with systemic juvenile arthritis and no breathing symptoms?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Exam and oxygen level at visits / Lung function with gas transfer / Low-dose chest CT
- *It depends on:* onset before age two, past macrophage activation, finger clubbing, high eosinophils or drug reaction, oxygen level on exertion, high ferritin or interleukin-18
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum: systemic juvenile idiopathic arthritis
- *Documents:* [2026 American College of Rheumatology (ACR) Juvenile Idiopathic Arthritis (JIA) Guidelines:…](https://assets.contentstack.io/v3/assets/bltee37abb6b278ab2c/blt4e307b8933591fa5/jia-guidelines-summary-2026.pdf) (2026)
- <sub>`rheuma-154`, checked by an AI acting as a specialist</sub>

**Is bone pain with a swollen joint in a child arthritis or leukemia?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Bone marrow test before any steroids / MRI of the painful area / Anti-inflammatory drug without steroids and early recheck
- *It depends on:* night pain, pain out of proportion, blood count and smear, lactate dehydrogenase, fever or weight loss, X-ray changes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`rheuma-027`, checked by an AI acting as a specialist</sub>

**Is widespread pain in a teen with quiet juvenile arthritis a flare or pain amplification?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Graded exercise and talking therapy / Ultrasound or MRI before deciding / Step up arthritis drugs / Short anti-inflammatory trial and recheck
- *It depends on:* joint swelling or limited movement, morning stiffness, C-reactive protein, ultrasound or MRI, sleep and mood, school absence
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`rheuma-155`, checked by an AI acting as a specialist</sub>

**Inject the joint or start tablets for a child with one swollen knee?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Steroid injection into the joint / Scheduled anti-inflammatory drug / Injection plus anti-inflammatory drug / Methotrexate after poor response
- *It depends on:* weeks of swelling, bent knee or leg length difference, child's age and need for sedation, eye inflammation, infection and Lyme excluded, past injection response
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum: juvenile idiopathic arthritis
- *Documents:* [2026 American College of Rheumatology (ACR) Juvenile Idiopathic Arthritis (JIA) Guidelines:…](https://assets.contentstack.io/v3/assets/bltee37abb6b278ab2c/blt4e307b8933591fa5/jia-guidelines-summary-2026.pdf) (2026)
- <sub>`rheuma-156`, checked by an AI acting as a specialist</sub>

**Start a biologic without waiting for methotrexate to fail in a child with many swollen joints?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Methotrexate first / Methotrexate plus TNF inhibitor / TNF inhibitor alone
- *It depends on:* hip or wrist or ankle involvement, joint damage, rheumatoid factor, uveitis, number of active joints, family preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum: juvenile idiopathic arthritis
- *Documents:* [2026 American College of Rheumatology (ACR) Juvenile Idiopathic Arthritis (JIA) Guidelines:…](https://assets.contentstack.io/v3/assets/bltee37abb6b278ab2c/blt4e307b8933591fa5/jia-guidelines-summary-2026.pdf) (2026)
- <sub>`rheuma-028`, checked by an AI acting as a specialist</sub>

**Start methotrexate and adalimumab together for sight-threatening eye inflammation in a child?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Methotrexate plus adalimumab from the start / Methotrexate plus steroid drops then review / Adalimumab alone when methotrexate is not tolerated / Short high-dose steroid as a bridge
- *It depends on:* visual acuity, pressure or cataract or macular swelling, drops needed per day, both eyes affected, joint activity, tuberculosis test
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR-Rheum: juvenile arthritis uveitis
- *Documents:* [2026 American College of Rheumatology (ACR) Juvenile Idiopathic Arthritis (JIA) Guidelines:…](https://assets.contentstack.io/v3/assets/bltee37abb6b278ab2c/blt4e307b8933591fa5/jia-guidelines-summary-2026.pdf) (2026)
- <sub>`rheuma-157`, checked by an AI acting as a specialist</sub>

**Use an interleukin blocker before steroids in a child with new systemic juvenile arthritis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Interleukin-1 blocker / Interleukin-6 blocker / Either blocker plus short steroid course / Short steroid course while the blocker is arranged
- *It depends on:* macrophage activation signs, heart lining fluid, anemia and ferritin, lung disease, infection excluded, drug access
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum: systemic juvenile idiopathic arthritis
- *Documents:* [2026 American College of Rheumatology (ACR) Juvenile Idiopathic Arthritis (JIA) Guidelines:…](https://assets.contentstack.io/v3/assets/bltee37abb6b278ab2c/blt4e307b8933591fa5/jia-guidelines-summary-2026.pdf) (2026)
- <sub>`rheuma-029`, checked by an AI acting as a specialist</sub>

**Which treatment for jaw joint arthritis in a child found on MRI?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Anti-inflammatory drug with splint and jaw exercises / Methotrexate / Methotrexate plus TNF inhibitor / Single steroid injection added to drugs
- *It depends on:* mouth opening and bite, jaw growth difference, active arthritis elsewhere, bone damage on MRI, age, past jaw injections
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum: juvenile idiopathic arthritis
- *Documents:* [2026 American College of Rheumatology (ACR) Juvenile Idiopathic Arthritis (JIA) Guidelines:…](https://assets.contentstack.io/v3/assets/bltee37abb6b278ab2c/blt4e307b8933591fa5/jia-guidelines-summary-2026.pdf) (2026)
- <sub>`rheuma-158`, checked by an AI acting as a specialist</sub>

**Inject a child's joints awake in clinic, with sedation or under general anesthesia?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* awake with numbing and a play specialist / sedation in a procedure unit / general anesthesia
- *It depends on:* age and temperament, number and depth of joints, past experience, fasting and airway risk, staff trained in sedation, wait for the operating room
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: sedation of children for procedures
- <sub>`rheuma-307`, draft</sub>

**Stop treatment in a child whose arthritis has been quiet for a year?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue / Stop methotrexate first and keep the biologic / Stretch biologic doses / Stop all and recheck early
- *It depends on:* months inactive, methotrexate or biologic or both, arthritis type and rheumatoid factor, uveitis, hidden inflammation on imaging, past flare after stopping
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum: juvenile idiopathic arthritis
- *Documents:* [2026 American College of Rheumatology (ACR) Juvenile Idiopathic Arthritis (JIA) Guidelines:…](https://assets.contentstack.io/v3/assets/bltee37abb6b278ab2c/blt4e307b8933591fa5/jia-guidelines-summary-2026.pdf) (2026)
- <sub>`rheuma-030`, checked by an AI acting as a specialist</sub>

**Which change when a TNF inhibitor no longer controls juvenile arthritis?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Raise dose or shorten interval / Switch to another TNF inhibitor / Switch to another drug class / Check drug level and antibodies first
- *It depends on:* never worked or lost effect, missed doses, methotrexate use, uveitis or bowel disease or psoriasis, weight gain since last dose review, heart or clot risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum: juvenile idiopathic arthritis
- *Documents:* [2026 American College of Rheumatology (ACR) Juvenile Idiopathic Arthritis (JIA) Guidelines:…](https://assets.contentstack.io/v3/assets/bltee37abb6b278ab2c/blt4e307b8933591fa5/jia-guidelines-summary-2026.pdf) (2026)
- <sub>`rheuma-159`, checked by an AI acting as a specialist</sub>

**Which fix when a child vomits or dreads weekly methotrexate?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Anti-nausea drug and more folic acid / Change between tablet and injection / Lower the dose / Switch to another drug
- *It depends on:* tablet or injection, folic acid use, nausea before the dose, arthritis control, liver enzymes, uveitis needing the drug
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum: juvenile idiopathic arthritis
- <sub>`rheuma-160`, checked by an AI acting as a specialist</sub>

**Transfer an 18-year-old with juvenile arthritis to adult rheumatology now?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Transfer with joint visit / Delay until disease is quiet / Start skills training and set a date
- *It depends on:* disease activity, uveitis, self-management readiness, insurance change, mental health, upcoming move or school change
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* AAP/AAFP/ACP: transition to adult care
- *Documents:* [2026 American College of Rheumatology (ACR) Juvenile Idiopathic Arthritis (JIA) Guidelines:…](https://assets.contentstack.io/v3/assets/bltee37abb6b278ab2c/blt4e307b8933591fa5/jia-guidelines-summary-2026.pdf) (2026)
- <sub>`rheuma-031`, checked by an AI acting as a specialist</sub>

**Which step when a child with arthritis misses an eye screening visit?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* rebook at the usual interval / call the family and book within days / social work or transport help / same-day eye visit
- *It depends on:* uveitis risk group, past eye inflammation, weeks overdue, recent drug stop, reason for missing, red or sore eye now
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR/Arthritis Foundation: juvenile arthritis uveitis
- <sub>`rheuma-306`, draft</sub>

</details>

<details>
<summary><b>Kawasaki disease</b> (1)</summary>

**Which clot prevention and follow-up plan suits a child with coronary aneurysms after Kawasaki disease?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Low-dose aspirin with periodic echocardiograms / Aspirin plus a second antiplatelet drug / Aspirin plus anticoagulant with stress testing
- *It depends on:* coronary size Z-score, number and site of aneurysms, months since illness, age, change on repeat echocardiogram, sport plans
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA: Kawasaki disease
- *Documents:* [Update on Diagnosis and Management of Kawasaki Disease: A Scientific Statement From the…](https://doi.org/10.1161/cir.0000000000001295) (2024)
- <sub>`rheuma-069`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Lupus</b> (20)</summary>

**Which tests should follow a positive antinuclear antibody in a person with few symptoms?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* No further tests and reassure / Urinalysis, blood count, complement and specific antibodies / Refer to rheumatology now
- *It depends on:* antibody level and pattern, rash or mouth ulcers, swollen joints, urine protein or blood, low blood counts, thyroid disease or culprit drugs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum: antinuclear antibody testing in Choosing Wisely
- <sub>`rheuma-161`, checked by an AI acting as a specialist</sub>

**Order gene testing when lupus begins in early childhood?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Gene panel or exome test now / Complement function tests first / Treat as usual and test if the course is unusual
- *It depends on:* age at onset, affected sibling or related parents, very low complement, repeated infections, chilblains or brain calcium, response to usual drugs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`rheuma-269`, draft</sub>

**Repeat an antinuclear antibody test that was already positive?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* do not repeat / order specific antibodies instead / repeat because the first result is doubtful
- *It depends on:* past titer and method, new symptoms or organ signs, specific antibodies already done, diagnosis made, outside result not seen, planned change
- *AI:* ■ acts. Today: early research
- *Guidance to check:* ACR: Choosing Wisely antinuclear antibody testing
- <sub>`rheuma-304`, draft</sub>

**Is fever in a patient with lupus a flare or an infection?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Cultures and antibiotics now / Raise steroids after infection excluded / Antibiotics plus stress-dose steroids
- *It depends on:* C-reactive protein or procalcitonin, white cell count, complement and DNA antibodies, steroid dose, recent immunosuppressants, localizing symptoms
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`rheuma-032`, checked by an AI acting as a specialist</sub>

**Is new confusion or psychosis in lupus due to lupus, steroids, infection or a clot?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Brain MRI, spinal tap and antimicrobials now / Lower steroids and add an antipsychotic / Steroid pulses plus an immunosuppressant / Anticoagulate for proven clots
- *It depends on:* recent steroid dose change, fever, spinal fluid and brain MRI, antiphospholipid antibodies, other lupus activity, seizures or new weakness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR-Rheum: systemic lupus erythematosus
- *Documents:* [2025 American College of Rheumatology (ACR) Guideline for the Treatment of Systemic Lupus…](https://doi.org/10.1002/art.43452) (2026)
- <sub>`rheuma-162`, checked by an AI acting as a specialist</sub>

**Add plasma exchange or immune globulin for lung bleeding in lupus?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Steroid pulses plus cyclophosphamide or rituximab / Add plasma exchange / Add immune globulin
- *It depends on:* oxygen need, falling hemoglobin, infection on lung washings, blood smear fragments, antiphospholipid or basement membrane antibodies, kidney involvement
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR-Rheum: systemic lupus erythematosus; ASFA: therapeutic apheresis
- *Documents:* [2025 American College of Rheumatology (ACR) Guideline for the Treatment of Systemic Lupus…](https://doi.org/10.1002/art.43452) (2026)
- <sub>`rheuma-163`, checked by an AI acting as a specialist</sub>

**Refer severe lupus that resists several drugs for a trial of engineered T-cell treatment?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Refer to a cell therapy trial / Add an approved drug not yet tried, such as anifrolumab, belimumab or voclosporin / Switch to rituximab or obinutuzumab / Cyclophosphamide
- *It depends on:* drugs already tried and adherence, organ at risk, permanent organ damage, active infection, fertility wishes, distance from the trial center
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR (rheumatology): systemic lupus erythematosus and lupus nephritis
- <sub>`rheuma-164`, checked by an AI acting as a specialist</sub>

**Start with anti-inflammatory drugs plus colchicine, or with steroids, for lupus pleurisy or pericarditis?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Anti-inflammatory drug with or without colchicine / Short steroid course / Add an immunosuppressant or interleukin-1 blocker for repeat attacks / Urgent echocardiogram and drainage when the heart is compressed
- *It depends on:* eGFR, size of fluid collection, heart compression signs, infection excluded, blood thinner use, past episodes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR-Rheum: systemic lupus erythematosus
- *Documents:* [2025 American College of Rheumatology (ACR) Guideline for the Treatment of Systemic Lupus…](https://doi.org/10.1002/art.43452) (2026)
- <sub>`rheuma-165`, checked by an AI acting as a specialist</sub>

**Stop the suspect drug and wait, or start lupus treatment, when lupus may be drug-induced?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop the drug and recheck in weeks / Stop it plus a short steroid or anti-inflammatory course / Treat as true lupus
- *It depends on:* suspect drug such as hydralazine or a TNF inhibitor, months on it, histone and DNA antibodies, kidney or brain involvement, pericardial fluid, need for the drug
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`rheuma-166`, checked by an AI acting as a specialist</sub>

**Treat very low platelets in lupus when there is no bleeding?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch with repeat counts / Steroids plus a steroid-sparing drug / Immune globulin or rituximab with steroids / Ask hematology about another cause first
- *It depends on:* platelet count and trend, blood smear fragments, antiphospholipid antibodies, recent new drugs or heparin, blood thinner use, planned surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR-Rheum: systemic lupus erythematosus
- *Documents:* [2025 American College of Rheumatology (ACR) Guideline for the Treatment of Systemic Lupus…](https://doi.org/10.1002/art.43452) (2026)
- <sub>`rheuma-167`, checked by an AI acting as a specialist</sub>

**Which drug should be added when lupus stays active on hydroxychloroquine?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Add methotrexate, azathioprine or mycophenolate / Add belimumab / Add anifrolumab / Add obinutuzumab
- *It depends on:* skin or joint activity, prednisone dose, DNA antibodies and complement, shingles history, depression history, pregnancy plans
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum: systemic lupus erythematosus; FDA: obinutuzumab label
- *Documents:* [2025 American College of Rheumatology (ACR) Guideline for the Treatment of Systemic Lupus…](https://doi.org/10.1002/art.43452) (2026); [Lupus Research Alliance Welcomes FDA Approval of Obinutuzumab](https://practicaldermatology.com/news/lupus-research-alliance-welcomes-fda-approval-of-obinutuzumab/2489274/) (2026)
- <sub>`rheuma-033`, checked by an AI acting as a specialist</sub>

**Is this patient eligible for an open lupus treatment trial?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* refer to the trial team now / order the missing test first / not eligible, recheck at the next flare
- *It depends on:* classification criteria met, organ activity score, recent biopsy, drugs and steroid dose, infection or pregnancy, distance to the site
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: systemic lupus; FDA: lupus drug trials
- <sub>`rheuma-313`, draft</sub>

**Lower the hydroxychloroquine dose when kidney function falls in quiet lupus?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Lower the dose now / Keep the dose with yearly retinal scans / Measure a blood level then adjust
- *It depends on:* eGFR trend, daily dose by actual weight, years of use, past flare on a lower dose, tamoxifen use, last retinal scan
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: hydroxychloroquine retinopathy screening; ACR-Rheum: systemic lupus erythematosus
- *Documents:* [Special AAO Report: Recommendations on Screening for Hydroxychloroquine Retinopathy (2025…](https://doi.org/10.1016/j.ophtha.2025.11.001) (2026); [2025 American College of Rheumatology (ACR) Guideline for the Treatment of Systemic Lupus…](https://doi.org/10.1002/art.43452) (2026)
- <sub>`rheuma-168`, checked by an AI acting as a specialist</sub>

**Measure a hydroxychloroquine blood level before adding another drug for active lupus?**

- *When:* Monitor · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Measure the level first / Add the drug now and measure alongside / Ask about missed doses and add support without a level
- *It depends on:* pharmacy refill record, reported missed doses, dose by weight, eGFR, organ under threat, side effects or cost
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum: systemic lupus erythematosus
- *Documents:* [2025 American College of Rheumatology (ACR) Guideline for the Treatment of Systemic Lupus…](https://doi.org/10.1002/art.43452) (2026)
- <sub>`rheuma-169`, checked by an AI acting as a specialist</sub>

**Raise lupus drugs for fatigue, pain or brain fog when blood tests and organs look quiet?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Keep drugs and treat sleep, mood, pain and fitness / Cognitive testing and training / Time-limited drug increase
- *It depends on:* joint swelling or rash on exam, complement and DNA antibodies, sleep and mood, thyroid function and anemia, widespread pain, memory test results
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum: systemic lupus erythematosus
- *Documents:* [2025 American College of Rheumatology (ACR) Guideline for the Treatment of Systemic Lupus…](https://doi.org/10.1002/art.43452) (2026)
- <sub>`rheuma-170`, checked by an AI acting as a specialist</sub>

**Stop hydroxychloroquine when retinal screening looks abnormal?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat both tests soon / Lower the dose and recheck / Stop and replace the drug
- *It depends on:* years of use, daily dose by weight, eGFR, tamoxifen use, retinal scan and visual field agreement, existing macular disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: hydroxychloroquine retinopathy screening; ACR-Rheum: systemic lupus erythematosus
- *Documents:* [Special AAO Report: Recommendations on Screening for Hydroxychloroquine Retinopathy (2025…](https://doi.org/10.1016/j.ophtha.2025.11.001) (2026); [2025 American College of Rheumatology (ACR) Guideline for the Treatment of Systemic Lupus…](https://doi.org/10.1002/art.43452) (2026)
- <sub>`rheuma-035`, checked by an AI acting as a specialist</sub>

**Stop low-dose prednisone in long-quiet lupus?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Taper slowly to zero / Stay on the lowest dose / Add another drug then taper
- *It depends on:* months without flare, past organ damage, complement and DNA antibodies, hydroxychloroquine adherence, years on steroids, bone density
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum: systemic lupus erythematosus
- *Documents:* [2025 American College of Rheumatology (ACR) Guideline for the Treatment of Systemic Lupus…](https://doi.org/10.1002/art.43452) (2026)
- <sub>`rheuma-034`, checked by an AI acting as a specialist</sub>

**Taper immune-suppressing drugs after several years of quiet lupus?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Taper slowly toward stopping / Continue the same dose / Lower to a maintenance dose only
- *It depends on:* years of remission, organ affected in the past, past flare on taper, complement and DNA antibodies, prednisone already stopped, pregnancy plans
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum: systemic lupus erythematosus
- *Documents:* [2025 American College of Rheumatology (ACR) Guideline for the Treatment of Systemic Lupus…](https://doi.org/10.1002/art.43452) (2026)
- <sub>`rheuma-171`, checked by an AI acting as a specialist</sub>

**Which step when yearly hydroxychloroquine eye screening is overdue?**

- *When:* Monitor · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* refill and book the scan / short refill tied to a date / call and arrange a ride or nearer clinic / urgent eye visit for symptoms
- *It depends on:* years on the drug, dose for body weight, kidney disease, last scan quality, sight symptoms, reason it was missed
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAO: hydroxychloroquine retinopathy screening
- *Documents:* [Special AAO Report: Recommendations on Screening for Hydroxychloroquine Retinopathy (2025…](https://doi.org/10.1016/j.ophtha.2025.11.001) (2026)
- <sub>`rheuma-302`, draft</sub>

**Which urine and blood test interval suits lupus that looks quiet?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* monthly / every three months / twice a year / now because of new signs
- *It depends on:* past kidney disease, antibody and complement trend, recent drug cut, pregnancy, blood pressure or ankle swelling, time since last flare
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: lupus nephritis; ACR: systemic lupus
- <sub>`rheuma-303`, draft</sub>

</details>

<details>
<summary><b>Lupus nephritis</b> (5)</summary>

**Biopsy the kidney in lupus when urine protein is only modestly raised?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Biopsy now / Repeat urine tests within weeks / Treat without biopsy
- *It depends on:* urine protein-creatinine ratio, blood or casts in urine, eGFR trend, complement and DNA antibodies, bleeding risk, antiphospholipid antibodies
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum: lupus nephritis
- *Documents:* [2024 American College of Rheumatology (ACR) Guideline for the Screening, Treatment, and…](https://doi.org/10.1002/art.43212) (2025)
- <sub>`rheuma-036`, checked by an AI acting as a specialist</sub>

**Repeat the kidney biopsy before treating a return of urine protein in past lupus nephritis?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat the biopsy first / Treat as a flare without biopsy / Improve blood pressure and adherence then retest
- *It depends on:* blood or casts in urine, rise from lowest urine protein, eGFR change, complement and DNA antibodies, scarring on first biopsy, bleeding risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum: lupus nephritis
- *Documents:* [2024 American College of Rheumatology (ACR) Guideline for the Screening, Treatment, and…](https://doi.org/10.1002/art.43212) (2025)
- <sub>`rheuma-172`, checked by an AI acting as a specialist</sub>

**Refer for a kidney transplant now, or wait for lupus to quiet, after lupus causes kidney failure?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Refer now, before dialysis when possible / Treat active lupus first and refer in parallel / Stay on dialysis when transplant is unsafe or unwanted
- *It depends on:* lupus activity outside the kidney, antiphospholipid antibodies and past clots, months on dialysis, living donor, heart disease, infection
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum: lupus nephritis
- *Documents:* [2024 American College of Rheumatology (ACR) Guideline for the Screening, Treatment, and…](https://doi.org/10.1002/art.43212) (2025)
- <sub>`rheuma-260`, draft</sub>

**Start lupus nephritis treatment with steroid pulses and a low oral dose, or a high oral dose?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Steroid pulses then a low oral dose with fast taper / High oral dose with slow taper / Low oral dose without pulses
- *It depends on:* kidney function loss, crescents on biopsy, infection, diabetes, past steroid harm, disease outside the kidney
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum: lupus nephritis
- *Documents:* [2024 American College of Rheumatology (ACR) Guideline for the Screening, Treatment, and…](https://doi.org/10.1002/art.43212) (2025)
- <sub>`rheuma-173`, checked by an AI acting as a specialist</sub>

**Change treatment when urine protein has barely fallen six months into lupus nephritis therapy?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Check adherence and optimize / Repeat biopsy / Switch or add a drug / Give more time
- *It depends on:* percent fall in urine protein, eGFR trend, drug adherence and levels, blood in urine, chronic scarring on first biopsy, blood pressure
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum: lupus nephritis
- *Documents:* [2024 American College of Rheumatology (ACR) Guideline for the Screening, Treatment, and…](https://doi.org/10.1002/art.43212) (2025)
- <sub>`rheuma-037`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Macrophage activation syndrome</b> (2)</summary>

**Are falling blood counts in a feverish patient with Still disease macrophage activation or sepsis?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Treat for both now / Treat macrophage activation / Antibiotics and repeat tests in hours
- *It depends on:* ferritin, platelet trend, fibrinogen, triglycerides, liver enzymes, falling sedimentation rate
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACR-Rheum/EULAR: macrophage activation syndrome
- <sub>`rheuma-038`, checked by an AI acting as a specialist</sub>

**Which drug should follow steroids that fail to control macrophage activation in Still disease?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Add anakinra or raise its dose / Emapalumab / JAK inhibitor / Cyclosporine
- *It depends on:* ferritin trend, organ failure, current interleukin blocker, kidney function, active viral infection, bleeding
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: emapalumab label; ACR-Rheum: systemic juvenile idiopathic arthritis
- *Documents:* [2026 American College of Rheumatology (ACR) Juvenile Idiopathic Arthritis (JIA) Guidelines:…](https://assets.contentstack.io/v3/assets/bltee37abb6b278ab2c/blt4e307b8933591fa5/jia-guidelines-summary-2026.pdf) (2026)
- <sub>`rheuma-039`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Myositis</b> (14)</summary>

**Investigate a high creatine kinase found by chance when strength is normal?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Repeat after a week of rest / Myositis antibodies and nerve and muscle tests / Gene testing for inherited muscle disease / No further tests
- *It depends on:* level on repeat after rest, recent exercise or injury, statin or other drugs, thyroid function, ancestry and sex, family history or cramps
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`rheuma-174`, checked by an AI acting as a specialist</sub>

**Order a wide cancer search in an adult with new dermatomyositis?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Routine age-based and sex-based screening / CT of chest, abdomen and pelvis plus tumor markers, with mammogram, pelvic ultrasound and CA-125 in women / PET-CT
- *It depends on:* age and overdue cancer screening, TIF1-gamma or NXP2 antibody, lower-risk antibody such as Mi-2 or Jo-1, trouble swallowing, skin ulcers, weight loss
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IMACS: cancer screening in myositis
- *Documents:* [International Guideline for Idiopathic Inflammatory Myopathy-Associated Cancer Screening: an…](https://doi.org/10.1038/s41584-023-01045-w) (2023)
- *Also faced in:* [Dermatology](dermatology.md)
- <sub>`rheuma-040`, checked by an AI acting as a specialist</sub>

**Scan the lungs now in a person with dermatomyositis rash but normal strength?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* CT with breathing tests this week / Admit when oxygen is low / Antibody test first then CT / Breathing tests only
- *It depends on:* palm ulcers or painful palm bumps, anti-MDA5 antibody, breathlessness or cough, oxygen on walking, ferritin, rapid onset
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR-Rheum/CHEST: interstitial lung disease in rheumatic disease
- *Documents:* [2023 American College of Rheumatology (ACR)/American College of Chest Physicians (CHEST)…](https://doi.org/10.1002/art.42860) (2024)
- <sub>`rheuma-175`, checked by an AI acting as a specialist</sub>

**Order heart MRI in myositis when troponin is raised but there are no heart symptoms?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Heart MRI now with rhythm monitoring / Repeat troponin I with ECG and echocardiogram / Same-day cardiology admission when the ECG is abnormal
- *It depends on:* troponin I or T type, ECG changes, echocardiogram, checkpoint inhibitor use, creatine kinase trend, coronary risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`rheuma-272`, draft</sub>

**Is muscle weakness with very high creatine kinase on a statin toxic injury or immune myopathy?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Stop statin and recheck in weeks / Test antibody and image muscle now / Start steroids with immune globulin
- *It depends on:* weeks since statin stopped, creatine kinase trend, anti-reductase antibody, swallowing or breathing weakness, thyroid function, muscle MRI findings
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: cholesterol management
- <sub>`rheuma-070`, checked by an AI acting as a specialist</sub>

**Is new weakness during myositis treatment a relapse or steroid muscle damage?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Lower steroids / Raise immune-suppressing treatment / Muscle MRI or biopsy first
- *It depends on:* creatine kinase trend, steroid dose and months of use, hip or neck weakness, muscle MRI swelling, potassium and thyroid tests, breathing strength
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`rheuma-176`, checked by an AI acting as a specialist</sub>

**Start combined immune drugs for anti-MDA5 dermatomyositis before the lungs worsen?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Steroids plus two or more drugs now / Steroids plus one drug with lung checks every week or two / Move to a transplant-capable center before choosing
- *It depends on:* CT lung changes, oxygen on walking, ferritin trend, antibody level, skin ulcers, infection risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR-Rheum/CHEST: interstitial lung disease in rheumatic disease
- *Documents:* [2023 American College of Rheumatology (ACR)/American College of Chest Physicians (CHEST)…](https://doi.org/10.1002/art.42861) (2024)
- <sub>`rheuma-259`, draft</sub>

**Place a feeding tube when myositis causes choking on food?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Changed food texture with swallow therapy / Temporary nose feeding tube plus immune globulin / Stomach feeding tube / Neck muscle injection or surgery
- *It depends on:* swallow test result, weight loss, pneumonia, breathing strength, cancer, response to treatment so far
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`rheuma-177`, checked by an AI acting as a specialist</sub>

**Start immune globulin alone, or with steroids, for statin-triggered immune myopathy?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Immune globulin alone / Steroids plus immune globulin / Steroids plus methotrexate or rituximab / All three from the start
- *It depends on:* weakness severity, swallowing or breathing trouble, diabetes, clot risk and kidney function, anti-reductase antibody, infusion access
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`rheuma-178`, checked by an AI acting as a specialist</sub>

**Stop immune-suppressing drugs when the diagnosis becomes inclusion body myositis?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Taper off and start exercise and swallow care / Time-limited immune globulin for swallowing / Continue when another autoimmune disease is active
- *It depends on:* finger flexor and thigh weakness pattern, biopsy findings, any clear gain in strength, overlapping autoimmune disease, swallowing trouble, side effects
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`rheuma-179`, checked by an AI acting as a specialist</sub>

**Which first treatment for new dermatomyositis or polymyositis in an adult?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Steroids plus methotrexate or azathioprine / Steroids plus mycophenolate when lungs are involved / Add immune globulin from the start for severe weakness / Steroids alone
- *It depends on:* weakness severity, swallowing or breathing weakness, lung involvement, myositis antibody type, skin severity, diabetes and fracture risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`rheuma-180`, checked by an AI acting as a specialist</sub>

**Which starting treatment suits a child with new juvenile dermatomyositis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Oral steroids plus methotrexate / Intravenous pulse steroids plus methotrexate / Add immune globulin from the start
- *It depends on:* muscle weakness severity, skin ulcers, swallowing or voice change, calcium deposits, lung involvement, myositis antibody type
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CARRA: juvenile dermatomyositis treatment plans
- <sub>`rheuma-041`, checked by an AI acting as a specialist</sub>

**Which treatment comes next when dermatomyositis stays active on steroids and methotrexate?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Intravenous immune globulin / Brepocitinib / Rituximab / Mycophenolate
- *It depends on:* muscle strength score, skin disease severity, lung involvement, swallowing weakness, heart and clot risk, cancer status
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: brepocitinib label; FDA: immune globulin label
- *Documents:* [FDA Approves First Oral Drug Indicated to Treat Dermatomyositis in Adults](https://www.fda.gov/news-events/press-announcements/fda-approves-first-oral-drug-indicated-treat-dermatomyositis-adults) (2026)
- <sub>`rheuma-071`, checked by an AI acting as a specialist</sub>

**Repeat the cancer search each year after a clear first scan in dermatomyositis?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Yearly basic tests for three years / Repeat CT as well / PET-CT or endoscopy once / Routine screening only
- *It depends on:* TIF1-gamma or NXP2 antibody, age over 40, years since onset, relapse despite treatment, swallowing trouble, new warning symptoms
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IMACS: cancer screening in myositis
- *Documents:* [International Guideline for Idiopathic Inflammatory Myopathy-Associated Cancer Screening: an…](https://doi.org/10.1038/s41584-023-01045-w) (2023)
- <sub>`rheuma-181`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Polyarteritis nodosa</b> (4)</summary>

**Image the belly arteries or biopsy skin, nerve or muscle for suspected polyarteritis nodosa?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Belly and kidney artery imaging / Deep skin biopsy / Combined nerve and muscle biopsy / Imaging plus biopsy of the affected site
- *It depends on:* belly pain or testicular pain, new high blood pressure, foot or wrist drop, deep skin nodules or ulcers, kidney function for contrast, bleeding risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR-Rheum/Vasculitis Foundation: polyarteritis nodosa
- *Documents:* [2021 American College of Rheumatology/Vasculitis Foundation Guideline for the Management of…](https://doi.org/10.1002/art.41776) (2021)
- <sub>`rheuma-182`, checked by an AI acting as a specialist</sub>

**Is polyarteritis nodosa here primary, driven by hepatitis B or caused by an inherited enzyme deficiency?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Immunosuppress as primary disease / Antiviral with short steroid course and plasma exchange / Test adenosine deaminase 2 and use a TNF inhibitor
- *It depends on:* hepatitis B surface antigen and DNA, onset in childhood or early strokes, nerve or gut or kidney artery involvement, aneurysms on angiogram, adenosine deaminase 2 level, family history
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum/Vasculitis Foundation: polyarteritis nodosa
- *Documents:* [2021 American College of Rheumatology/Vasculitis Foundation Guideline for the Management of…](https://doi.org/10.1002/art.41776) (2021)
- <sub>`rheuma-072`, checked by an AI acting as a specialist</sub>

**Add cyclophosphamide to steroids for new polyarteritis nodosa?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Steroids plus cyclophosphamide / Steroids plus azathioprine or methotrexate / Steroids alone / Colchicine or anti-inflammatory for skin-only disease
- *It depends on:* gut or kidney or heart or nerve threat, hepatitis B result, adenosine deaminase 2 result, wish for children, age and infection risk, skin-only disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR-Rheum/Vasculitis Foundation: polyarteritis nodosa
- *Documents:* [2021 American College of Rheumatology/Vasculitis Foundation Guideline for the Management of…](https://doi.org/10.1002/art.41776) (2021)
- <sub>`rheuma-183`, checked by an AI acting as a specialist</sub>

**Stop the immune drug after well over a year of quiet polyarteritis nodosa?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop and monitor / Continue longer / Image arteries again before deciding
- *It depends on:* months in remission, organ first affected, repeat artery imaging, past relapse, drug side effects, pregnancy plans
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum/Vasculitis Foundation: polyarteritis nodosa
- *Documents:* [2021 American College of Rheumatology/Vasculitis Foundation Guideline for the Management of…](https://doi.org/10.1002/art.41776) (2021)
- <sub>`rheuma-184`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Polymyalgia rheumatica</b> (6)</summary>

**Scan the arteries for hidden giant cell arteritis in newly diagnosed polymyalgia?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Examine and ask about symptoms only / Artery ultrasound of head and armpit vessels / PET or MRI of large vessels
- *It depends on:* headache or jaw or sight symptoms, arm or leg pain on use, blood pressure difference between arms, weight loss or fever, very high C-reactive protein, relapse or poor steroid response
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum/EULAR: polymyalgia rheumatica
- *Documents:* [EULAR 2026 Recommendations for the Management of PMR, GCA, and Takayasu Arteritis (RheumNow…](https://rheumnow.com/node/50132) (2026)
- <sub>`rheuma-185`, checked by an AI acting as a specialist</sub>

**Raise the steroid or look for another disease when polymyalgia barely improves?**

- *When:* Diagnose · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Search for arthritis, muscle disease, cancer and artery disease / Raise prednisone once and recheck / Refer urgently before more steroids
- *It depends on:* time and dose since starting, C-reactive protein, small joint swelling, weakness or raised creatine kinase, blood protein test for myeloma, weight loss or night pain
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum/EULAR: polymyalgia rheumatica
- *Documents:* [2015 recommendations for the management of polymyalgia rheumatica: a European League Against…](https://doi.org/10.1002/art.39333) (2015); [EULAR 2026 Recommendations for the Management of PMR, GCA, and Takayasu Arteritis (RheumNow…](https://rheumnow.com/node/50132) (2026)
- <sub>`rheuma-186`, checked by an AI acting as a specialist</sub>

**Which first plan for polymyalgia in a frail person with diabetes or fragile bones?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Prednisone at the low end of the range with bone protection / Steroid injections into muscle / Prednisone plus early interleukin-6 blocker / Prednisone plus methotrexate
- *It depends on:* A1c, past fracture, heart failure or glaucoma, severity and function, infection history, access to injections
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum/EULAR: polymyalgia rheumatica
- *Documents:* [2015 recommendations for the management of polymyalgia rheumatica: a European League Against…](https://doi.org/10.1002/art.39333) (2015); [EULAR 2026 Recommendations for the Management of PMR, GCA, and Takayasu Arteritis (RheumNow…](https://rheumnow.com/node/50132) (2026)
- <sub>`rheuma-187`, checked by an AI acting as a specialist</sub>

**Start steroids for suspected polymyalgia now, or hold until a specialist visit?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* hold and see within days / start now after blood tests / same-day care for possible artery disease
- *It depends on:* headache, jaw or sight symptoms, days to the visit, ability to cope at home, infection or cancer clues, blood tests drawn, diabetes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR/EULAR: polymyalgia rheumatica
- *Documents:* [Recommendations for early referral of individuals with suspected polymyalgia rheumatica: an…](https://doi.org/10.1136/ard-2023-225134) (2024)
- <sub>`rheuma-284`, draft</sub>

**Add a steroid-sparing drug when polymyalgia returns during the steroid taper?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Return to last effective dose and taper slower / Add sarilumab / Add secukinumab / Add methotrexate
- *It depends on:* number of relapses, prednisone dose at relapse, diabetes or osteoporosis, giant cell arteritis symptoms, neutrophil count, infection history
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum/EULAR: polymyalgia rheumatica; FDA: sarilumab and secukinumab labels
- *Documents:* [2015 recommendations for the management of polymyalgia rheumatica: a European League Against…](https://doi.org/10.1002/art.39333) (2015); [EULAR 2026 Recommendations for the Management of PMR, GCA, and Takayasu Arteritis (RheumNow…](https://rheumnow.com/node/50132) (2026); [FDA approves Cosentyx for adults with polymyalgia rheumatica](https://www.healio.com/news/rheumatology/20261117/fda-approves-cosentyx-for-adults-with-polymyalgia-rheumatica) (2026)
- <sub>`rheuma-042`, checked by an AI acting as a specialist</sub>

**Take the next planned steroid step down today, hold, or go back a step?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* step down / hold and recheck / go back to the last good dose / test for another cause
- *It depends on:* stiffness and function today, C-reactive protein trend, other cause of pain, weeks on this dose, steroid side effects, past relapse dose
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR/EULAR: polymyalgia rheumatica
- <sub>`rheuma-285`, draft</sub>

</details>

<details>
<summary><b>Pregnancy with rheumatic disease</b> (14)</summary>

**Agree to try for pregnancy now with a woman who has lupus?**

- *When:* Prevent and screen · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Go ahead with joint obstetric care / Change drugs then wait / Use contraception and treat disease first
- *It depends on:* months of quiet disease, kidney involvement, mycophenolate or other harmful drugs, blood pressure, antiphospholipid antibodies, anti-Ro antibodies
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR-Rheum: reproductive health in rheumatic disease
- *Documents:* [2020 American College of Rheumatology Guideline for the Management of Reproductive Health in…](https://doi.org/10.1002/art.41191) (2020)
- <sub>`rheuma-043`, checked by an AI acting as a specialist</sub>

**Order repeated fetal heart scans for a pregnant patient with anti-Ro antibodies?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Serial fetal echocardiograms / Less frequent scans plus hydroxychloroquine / Home heart-rate monitoring with fast scan access / Routine obstetric heartbeat checks only
- *It depends on:* earlier baby with heart block or neonatal lupus, antibody level, week of pregnancy, hydroxychloroquine use, scan access
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum: reproductive health in rheumatic disease; SMFM: lupus in pregnancy
- *Documents:* [2020 American College of Rheumatology Guideline for the Management of Reproductive Health in…](https://doi.org/10.1002/art.41191) (2020)
- <sub>`rheuma-044`, checked by an AI acting as a specialist</sub>

**Is rising blood pressure and urine protein in late lupus pregnancy preeclampsia or nephritis?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Admit and prepare delivery / Treat lupus nephritis flare / Admit and repeat tests
- *It depends on:* week of pregnancy, blood in urine, complement trend, DNA antibodies, uric acid, placental growth factor ratio
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: preeclampsia; ACR-Rheum: reproductive health in rheumatic disease
- *Documents:* [2020 American College of Rheumatology Guideline for the Management of Reproductive Health in…](https://doi.org/10.1002/art.41191) (2020)
- <sub>`rheuma-045`, checked by an AI acting as a specialist</sub>

**Add heparin to aspirin in pregnancy when antiphospholipid antibodies are positive?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Aspirin alone / Aspirin plus preventive heparin, with or without hydroxychloroquine / Aspirin plus full-dose heparin after a past clot / Close monitoring without heparin
- *It depends on:* past clot, past pregnancy losses, preterm preeclampsia history, antibody type and persistence, bleeding risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum: reproductive health in rheumatic disease; ACOG: antiphospholipid syndrome
- *Documents:* [2020 American College of Rheumatology Guideline for the Management of Reproductive Health in…](https://doi.org/10.1002/art.41191) (2020)
- <sub>`rheuma-046`, checked by an AI acting as a specialist</sub>

**Continue the pregnancy when severe lupus nephritis flares before the baby could survive outside?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Continue on steroid pulses plus tacrolimus or azathioprine / End the pregnancy and give full treatment / Continue and add cyclophosphamide or rituximab after counseling
- *It depends on:* week of pregnancy, eGFR and urine protein, blood pressure, response to steroid pulses, patient values, state or provincial abortion law
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ACR-Rheum: reproductive health in rheumatic disease
- *Documents:* [2020 American College of Rheumatology Guideline for the Management of Reproductive Health in…](https://doi.org/10.1002/art.41191) (2020)
- <sub>`rheuma-188`, checked by an AI acting as a specialist</sub>

**Give an ACE inhibitor for scleroderma renal crisis during pregnancy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Start the ACE inhibitor now / Other pregnancy blood pressure drugs while tests return / Deliver when far enough along
- *It depends on:* blood pressure rise, creatinine trend, preeclampsia tests, blood smear fragments, week of pregnancy, response to other blood pressure drugs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR-Rheum: reproductive health in rheumatic disease
- *Documents:* [2020 American College of Rheumatology Guideline for the Management of Reproductive Health in…](https://doi.org/10.1002/art.41191) (2020)
- <sub>`rheuma-189`, checked by an AI acting as a specialist</sub>

**Which contraception suits a woman with lupus or antiphospholipid antibodies?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Hormone or copper intrauterine device / Progestin implant or pill / Combined estrogen pill only when low risk / Two methods together
- *It depends on:* antiphospholipid antibodies, lupus activity and kidney disease, past clot, mycophenolate use, bone density, patient preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum: reproductive health in rheumatic disease; CDC: medical eligibility for contraceptive use
- *Documents:* [2020 American College of Rheumatology Guideline for the Management of Reproductive Health in…](https://doi.org/10.1002/art.41191) (2020)
- <sub>`rheuma-190`, checked by an AI acting as a specialist</sub>

**Which plan for coming off mycophenolate before trying for pregnancy after lupus nephritis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Switch to azathioprine and watch for several months / Add tacrolimus and watch / Stay on mycophenolate and postpone pregnancy
- *It depends on:* months of quiet kidney disease, urine protein, azathioprine tolerance and enzyme test, tacrolimus option, age and fertility, reliable contraception now
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum: reproductive health in rheumatic disease; FDA: mycophenolate label
- *Documents:* [2020 American College of Rheumatology Guideline for the Management of Reproductive Health in…](https://doi.org/10.1002/art.41191) (2020)
- <sub>`rheuma-191`, checked by an AI acting as a specialist</sub>

**Which treatment for an inflammatory arthritis flare during pregnancy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Steroid injection into the joint / Low-dose prednisone / Start or restart a TNF inhibitor / Hydroxychloroquine or sulfasalazine
- *It depends on:* week of pregnancy, number of swollen joints, past TNF inhibitor response, blood pressure and diabetes, eGFR, infection excluded
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum: reproductive health in rheumatic disease
- *Documents:* [2020 American College of Rheumatology Guideline for the Management of Reproductive Health in…](https://doi.org/10.1002/art.41191) (2020)
- <sub>`rheuma-192`, checked by an AI acting as a specialist</sub>

**Give rotavirus vaccine on time to a baby exposed to a biologic before birth?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Vaccinate on the usual schedule / Delay past six months / Skip rotavirus vaccine and give all others
- *It depends on:* drug type, last dose by week of pregnancy, baby's age and maximum starting age, premature birth, B-cell count after rituximab, local outbreak
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum: vaccination in rheumatic disease; AAP: immunization in immunocompromised children
- *Documents:* [2022 American College of Rheumatology Guideline for Vaccinations in Patients With Rheumatic…](https://doi.org/10.1002/art.42386) (2023); [Canadian Association of Gastroenterology Clinical Practice Guideline for Immunizations in…](https://doi.org/10.1053/j.gastro.2020.12.079) (2021); [Global Consensus Statement on the Management of Pregnancy in Inflammatory Bowel Disease](https://doi.org/10.14309/ajg.0000000000003651) (2026)
- *Also faced in:* [Gastroenterology and liver](gastroenterology-and-liver.md)
- <sub>`rheuma-193`, checked by an AI acting as a specialist</sub>

**Restart which arthritis or lupus drugs after birth in a mother who wants to breastfeed?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Restart breastfeeding-compatible drugs early / Low-dose prednisone until reviewed / Return to methotrexate or a JAK inhibitor and use formula
- *It depends on:* current disease activity, past flare after birth, drug passage into milk, premature infant, contraception plan, infection or wound healing
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum: reproductive health in rheumatic disease
- *Documents:* [2020 American College of Rheumatology Guideline for the Management of Reproductive Health in…](https://doi.org/10.1002/art.41191) (2020)
- <sub>`rheuma-194`, checked by an AI acting as a specialist</sub>

**Which fertility protection before cyclophosphamide for lupus or vasculitis?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Monthly leuprolide during treatment / Freeze eggs, embryos or sperm first / Choose mycophenolate or rituximab instead / Start now without protection
- *It depends on:* age and egg reserve, urgency of treatment, planned total dose, clot risk and antiphospholipid antibodies, wish for children, alternative drugs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR-Rheum: reproductive health in rheumatic disease
- *Documents:* [2020 American College of Rheumatology Guideline for the Management of Reproductive Health in…](https://doi.org/10.1002/art.41191) (2020)
- <sub>`rheuma-195`, checked by an AI acting as a specialist</sub>

**Stop a TNF inhibitor late in pregnancy or continue it to delivery?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue to delivery / Stop in the third trimester / Switch to certolizumab
- *It depends on:* disease activity, past flare off the drug, which TNF inhibitor, week of pregnancy, infant live vaccine plans, serious infection
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum: reproductive health in rheumatic disease
- *Documents:* [2020 American College of Rheumatology Guideline for the Management of Reproductive Health in…](https://doi.org/10.1002/art.41191) (2020)
- <sub>`rheuma-196`, checked by an AI acting as a specialist</sub>

**Stop a man's rheumatic disease drugs before he tries to father a child?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue compatible drugs / Stop cyclophosphamide or thalidomide and wait / Semen test and drug change if abnormal
- *It depends on:* which drug, disease activity, semen analysis, past cyclophosphamide, time already trying, partner's age
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum: reproductive health in rheumatic disease
- *Documents:* [2020 American College of Rheumatology Guideline for the Management of Reproductive Health in…](https://doi.org/10.1002/art.41191) (2020)
- <sub>`rheuma-197`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Pseudogout</b> (6)</summary>

**Test for a metabolic cause when pseudogout appears before age 60?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Iron, calcium, magnesium and phosphatase tests / Add parathyroid hormone and genetic tests / No extra tests after one injury-related attack
- *It depends on:* age at onset, number of joints, family history, diuretic or bowel disease, calcium level, liver disease or diabetes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`rheuma-198`, checked by an AI acting as a specialist</sub>

**Is fever with a stiff painful neck in an older adult crowned dens syndrome or meningitis?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Blood cultures and antibiotics now, then CT and lumbar puncture / Both CT and lumbar puncture before treating / Neck CT and anti-inflammatory treatment with close watch
- *It depends on:* mental state, pain on neck rotation, calcification around the dens on CT, C-reactive protein, headache or light sensitivity, known pseudogout elsewhere
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: bacterial meningitis; ACR-Rheum/EULAR: calcium pyrophosphate deposition disease classification
- *Documents:* [The 2023 ACR/EULAR Classification Criteria for Calcium Pyrophosphate Deposition Disease](https://doi.org/10.1002/art.42619) (2023)
- <sub>`rheuma-073`, checked by an AI acting as a specialist</sub>

**Is long-lasting arthritis of wrists and knuckles pseudogout disease or rheumatoid arthritis?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Aspirate a joint for crystals plus imaging / Treat as rheumatoid arthritis / Treat as pseudogout and test iron, calcium and magnesium
- *It depends on:* cartilage calcification on X-ray or ultrasound, crystals in joint fluid, age over 60, rheumatoid antibodies, joint pattern, iron or calcium disorder
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACR-Rheum: calcium pyrophosphate deposition disease classification
- *Documents:* [The 2023 ACR/EULAR Classification Criteria for Calcium Pyrophosphate Deposition Disease](https://doi.org/10.1002/art.42619) (2023)
- <sub>`rheuma-047`, checked by an AI acting as a specialist</sub>

**Tap a knee that swells days after unrelated surgery, or treat it as pseudogout?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Aspirate for culture and crystals now / Aspirate and start antibiotics until cultures return / Treat as pseudogout and recheck next day
- *It depends on:* fever, wound or bloodstream infection, calcified cartilage on X-ray, blood thinner, joint replacement in that knee, immune drugs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`rheuma-199`, checked by an AI acting as a specialist</sub>

**Which drug should treat an acute pseudogout attack in an older adult with kidney disease?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Steroid joint injection / Short oral steroid course / Reduced-dose colchicine / Anakinra
- *It depends on:* eGFR, diabetes, infection excluded by joint fluid, number of joints, colchicine interactions, confusion risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`rheuma-200`, checked by an AI acting as a specialist</sub>

**Which drug, if any, should prevent repeated pseudogout flares?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Treat each flare only / Daily low-dose colchicine / Low-dose prednisone / Hydroxychloroquine, methotrexate or an interleukin-1 blocker
- *It depends on:* flares per year, eGFR, interacting drugs, diabetes, joints involved, response to past colchicine
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`rheuma-074`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Psoriatic arthritis</b> (8)</summary>

**Is one hot, swollen finger in a person with psoriasis arthritis or a tendon infection?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Emergency hand surgery review and antibiotics / Ultrasound and joint or tendon fluid sampling / Treat as arthritis and recheck next day
- *It depends on:* finger held bent, pain on straightening it, tenderness along the tendon, skin wound, fever, immune drugs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`rheuma-201`, checked by an AI acting as a specialist</sub>

**Add a weight-loss drug to arthritis treatment in psoriatic arthritis with obesity?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Diet and exercise program / Incretin weight-loss drug plus current treatment / Refer for bariatric surgery
- *It depends on:* body mass index, diabetes or heart disease, response to current biologic, gallbladder or pancreas disease, eating disorder history, coverage
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: semaglutide and tirzepatide labels; ACR-Rheum/NPF: psoriatic arthritis
- <sub>`rheuma-202`, checked by an AI acting as a specialist</sub>

**Start a disease drug or only an anti-inflammatory for mild psoriatic arthritis in a few joints?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Anti-inflammatory drug and review / Steroid joint injection / Methotrexate or another conventional drug / Apremilast
- *It depends on:* number of swollen joints, erosions, swollen whole digits, C-reactive protein, skin severity, kidney or liver disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum/NPF: psoriatic arthritis
- *Documents:* [Special Article: 2018 American College of Rheumatology/National Psoriasis Foundation Guideline…](https://doi.org/10.1002/art.40726) (2019)
- <sub>`rheuma-203`, checked by an AI acting as a specialist</sub>

**Which drug should follow a failed TNF inhibitor in psoriatic arthritis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Another TNF inhibitor / Interleukin-17 inhibitor / Interleukin-23 or 12/23 inhibitor / JAK inhibitor / Abatacept or apremilast
- *It depends on:* never worked or stopped working, skin severity, spine involvement, bowel disease or uveitis, heart and clot risk, methotrexate use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum/NPF: psoriatic arthritis; GRAPPA: psoriatic arthritis
- *Documents:* [Special Article: 2018 American College of Rheumatology/National Psoriasis Foundation Guideline…](https://doi.org/10.1002/art.40726) (2019)
- <sub>`rheuma-204`, checked by an AI acting as a specialist</sub>

**Which drug suits psoriatic arthritis that mainly affects tendon attachments?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Anti-inflammatory drug plus physical therapy / TNF inhibitor / Interleukin-17 or interleukin-23 inhibitor / Apremilast, or a JAK inhibitor when TNF inhibitors have failed or are unsuitable
- *It depends on:* sites and pain score, ultrasound inflammation, widespread pain, skin severity, kidney and heart disease, preference for tablets
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum/NPF: psoriatic arthritis
- *Documents:* [Special Article: 2018 American College of Rheumatology/National Psoriasis Foundation Guideline…](https://doi.org/10.1002/art.40726) (2019)
- <sub>`rheuma-205`, checked by an AI acting as a specialist</sub>

**Which drug suits psoriatic arthritis when the spine is inflamed despite anti-inflammatory drugs?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* TNF inhibitor / Interleukin-17 inhibitor / JAK inhibitor when TNF inhibitors have failed or are unsuitable
- *It depends on:* MRI inflammation, skin severity, bowel disease, uveitis, heart and clot risk, past TNF inhibitor response
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum/SAA/SPARTAN: axial spondyloarthritis; FDA: JAK inhibitor labels
- *Documents:* [2026 update of axial spondyloarthritis treatment recommendations, with new juvenile guideline](https://www.rheum-live.com/view/acr-updates-axspa-guidelines-adds-juvenile-recommendations) (2026); [Special Article: 2018 American College of Rheumatology/National Psoriasis Foundation Guideline…](https://doi.org/10.1002/art.40726) (2019)
- <sub>`rheuma-206`, checked by an AI acting as a specialist</sub>

**Which drug suits psoriatic arthritis with active Crohn disease or ulcerative colitis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* TNF inhibitor antibody, not etanercept / Ustekinumab or an interleukin-23 inhibitor / JAK inhibitor after TNF inhibitor failure
- *It depends on:* bowel disease type and severity, skin severity, spine involvement, heart and clot risk, past TNF inhibitor failure, infection history
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum/NPF: psoriatic arthritis
- *Documents:* [Special Article: 2018 American College of Rheumatology/National Psoriasis Foundation Guideline…](https://doi.org/10.1002/art.40726) (2019)
- <sub>`rheuma-207`, checked by an AI acting as a specialist</sub>

**Which targeted drug should come first for active psoriatic arthritis?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* TNF inhibitor / Interleukin-17 inhibitor / Interleukin-23 inhibitor / Oral apremilast or deucravacitinib
- *It depends on:* skin severity, spine involvement, inflammatory bowel disease, uveitis, serious infection history, heart failure
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum/NPF: psoriatic arthritis; FDA: deucravacitinib label
- *Documents:* [Special Article: 2018 American College of Rheumatology/National Psoriasis Foundation Guideline…](https://doi.org/10.1002/art.40726) (2019); [5 FDA Firsts From March](https://www.ajmc.com/view/5-fda-firsts-from-march) (2026); [First Half 2026 Rheumatology Recap](https://www.rheum-live.com/view/first-half-2026-rheumatology-recap) (2026)
- <sub>`rheuma-048`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Raynaud and overlap disease</b> (3)</summary>

**Which tests for new Raynaud attacks: none, or nailfold exam with antibodies?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* No tests / Nailfold capillary exam plus antinuclear antibody / Artery studies for one-sided or fixed color change
- *It depends on:* age at onset, one-sided attacks, finger ulcers or pits, puffy fingers, culprit drugs or vibrating tools, reflux or joint symptoms
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`rheuma-208`, checked by an AI acting as a specialist</sub>

**Start a drug for Raynaud attacks, or stop triggers first?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Warmth and stop culprit drugs / Long-acting calcium channel blocker / Topical nitrate for a problem finger / Sildenafil or tadalafil
- *It depends on:* attack frequency and disability, finger ulcers, stimulant or migraine or beta blocker drugs, smoking, blood pressure, pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`rheuma-210`, checked by an AI acting as a specialist</sub>

**Start hydroxychloroquine when features suggest lupus or overlap disease without meeting any diagnosis?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start hydroxychloroquine / Watch with repeat tests / Treat symptoms with an anti-inflammatory drug
- *It depends on:* joint swelling or rash, blood counts, complement and DNA or RNP antibodies, urine protein, retinal disease, pregnancy plans
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`rheuma-211`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Reactive and bowel-related arthritis</b> (4)</summary>

**Test for Whipple disease when unexplained joint attacks worsen on immune drugs?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Small bowel biopsy with DNA test / Stool and saliva DNA tests first / Joint fluid DNA test / Keep treating as arthritis
- *It depends on:* weight loss or diarrhea, years of brief joint attacks, low albumin or anemia, memory or eye movement change, negative antibodies, failed biologics
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`rheuma-212`, checked by an AI acting as a specialist</sub>

**Give an anti-inflammatory drug for joint pain to a person with inflammatory bowel disease?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Acetaminophen and local treatment / Short course with bowel follow-up when bowel disease is quiet / Steroid joint injection / Change to a drug that treats both
- *It depends on:* bowel disease activity, past flare with these drugs, kidney function, joint swelling, current biologic, number of days needed
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACG: Crohn disease; ACG: ulcerative colitis
- <sub>`rheuma-213`, checked by an AI acting as a specialist</sub>

**Give months of antibiotics when arthritis persists after a chlamydia infection?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Standard infection course and partner treatment only / Long combined antibiotic course / Move to sulfasalazine
- *It depends on:* months of arthritis, repeat chlamydia test, partner treated, drug interactions, HLA-B27, past sulfasalazine response
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: sexually transmitted infection treatment
- <sub>`rheuma-215`, checked by an AI acting as a specialist</sub>

**Which drug suits reactive arthritis still active after six months?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Sulfasalazine / Methotrexate / TNF inhibitor / Steroid joint injection
- *It depends on:* number of swollen joints, spine involvement, HIV and hepatitis tests, infection cleared, uveitis, kidney or liver disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`rheuma-214`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Relapsing polychondritis</b> (2)</summary>

**Is a painful red ear that spares the lobe an infection or relapsing polychondritis?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Antibiotics and recheck in days / Ear cartilage biopsy with culture / Steroids plus airway, heart and eye checks / Urgent airway review for voice or breathing change
- *It depends on:* past attacks or other ear, piercing or skin break, fever, nose bridge or windpipe pain, eye redness or hearing loss, blood counts and age over 50
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`rheuma-261`, draft</sub>

**Place an airway stent or step up immune drugs when relapsing polychondritis narrows the windpipe?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Immune drugs plus pressure mask support / Tracheostomy to secure the airway / Airway stent after specialist center review
- *It depends on:* noisy breathing at rest, collapse on breathing-out CT, length and site of narrowing, active inflammation or old scar, infection, drugs already tried
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`rheuma-262`, draft</sub>

</details>

<details>
<summary><b>Rheumatoid arthritis</b> (17)</summary>

**Recheck the diagnosis or change drug class after two targeted drugs fail in rheumatoid arthritis?**

- *When:* Diagnose · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Ultrasound and search for a mimic first / Change to an untried drug class / Fix missed doses and treat pain / Refer to a specialist center
- *It depends on:* swollen joints and C-reactive protein, ultrasound inflammation, crystals or psoriasis, missed doses, antibody status, classes already tried
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum: rheumatoid arthritis treatment
- *Documents:* [EULAR points to consider for the management of difficult-to-treat rheumatoid arthritis](https://doi.org/10.1136/annrheumdis-2021-220973) (2022)
- <sub>`rheuma-216`, checked by an AI acting as a specialist</sub>

**Choose another plan over a TNF inhibitor when the risk of serious infection is high?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* TNF inhibitor with vaccines and early review / Combine conventional drugs first / Abatacept or another biologic class / Lower steroids first then decide
- *It depends on:* past serious infection, prednisone dose, chronic lung or kidney disease, age, number of failed drugs, arthritis activity
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACR-Rheum: rheumatoid arthritis treatment
- *Documents:* [2021 American College of Rheumatology Guideline for the Treatment of Rheumatoid Arthritis](https://doi.org/10.1002/art.41752) (2021); [Incidence, risk factors and validation of the RABBIT score for serious infections in a cohort…](https://doi.org/10.1093/rheumatology/keaa557) (2021)
- <sub>`rheuma-254`, draft</sub>

**Prescribe a daily anti-inflammatory in rheumatoid arthritis despite heart, kidney or ulcer risk?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Avoid it and adjust arthritis drugs / Short course with stomach protection and kidney check / Joint injection or gel instead / Brief low-dose prednisone
- *It depends on:* past heart attack or stroke, eGFR, past ulcer or bleeding, blood thinner or aspirin use, blood pressure and diabetes, age
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* FDA: anti-inflammatory drug labels
- *Documents:* [External Validation of a Risk Score for Major Toxicity Among Nonsteroidal Anti-Inflammatory…](https://doi.org/10.1002/acr2.11134) (2020)
- <sub>`rheuma-255`, draft</sub>

**Start combined or targeted drugs first when new rheumatoid arthritis looks likely to damage joints early?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Methotrexate alone with early review / Methotrexate plus sulfasalazine and hydroxychloroquine / Methotrexate plus a TNF inhibitor or other biologic
- *It depends on:* erosions at diagnosis, antibody level, swollen joint count, C-reactive protein, infection or liver risk, pregnancy plans
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum: rheumatoid arthritis treatment
- *Documents:* [2021 American College of Rheumatology Guideline for the Treatment of Rheumatoid Arthritis](https://doi.org/10.1002/art.41752) (2021)
- <sub>`rheuma-256`, draft</sub>

**Add a short steroid course when starting a disease drug for rheumatoid arthritis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No steroids / Short low-dose course with a stop date / Steroid injection into the worst joints
- *It depends on:* disease activity, loss of function, diabetes, bone density, infection risk, past trouble stopping steroids
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum: rheumatoid arthritis treatment
- *Documents:* [2021 American College of Rheumatology Guideline for the Treatment of Rheumatoid Arthritis](https://doi.org/10.1002/art.41752) (2021)
- <sub>`rheuma-217`, checked by an AI acting as a specialist</sub>

**Aim for remission or for comfort in a frail person over 80 with active rheumatoid arthritis?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Add a biologic / Conventional drug at a reduced dose / Lowest-dose prednisone with bone protection / Joint injections and pain relief
- *It depends on:* frailty, past infections, eGFR, memory and drug handling, disease activity, patient goals
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ACR-Rheum: rheumatoid arthritis treatment
- <sub>`rheuma-218`, checked by an AI acting as a specialist</sub>

**Use a JAK inhibitor after a first biologic fails in a patient with heart or clot risk?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Biologic of another class / Second TNF inhibitor / JAK inhibitor after shared decision / Implanted vagus nerve stimulator
- *It depends on:* age over 65, smoking, past heart attack or stroke, past clot, cancer history, biologics already tried
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: JAK inhibitor labels; ACR-Rheum: rheumatoid arthritis treatment
- *Documents:* [2021 American College of Rheumatology Guideline for the Treatment of Rheumatoid Arthritis](https://doi.org/10.1002/art.41752) (2021)
- <sub>`rheuma-050`, checked by an AI acting as a specialist</sub>

**Which arthritis drug suits rheumatoid arthritis with nontuberculous mycobacteria in the lung?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Conventional drugs and lowest steroid dose / Abatacept / Treat the lung infection first then add a drug
- *It depends on:* sputum cultures, CT cavities or bronchiectasis, steroid dose, arthritis activity, current biologic, mycobacteria treatment plan
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum: rheumatoid arthritis treatment
- *Documents:* [2021 American College of Rheumatology Guideline for the Treatment of Rheumatoid Arthritis](https://doi.org/10.1002/art.41752) (2021)
- <sub>`rheuma-219`, checked by an AI acting as a specialist</sub>

**Which disease drug should come first in new rheumatoid arthritis?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Methotrexate / Hydroxychloroquine / Sulfasalazine / Leflunomide
- *It depends on:* disease activity, liver disease or heavy alcohol use, eGFR, lung disease, pregnancy plans, past lymphoma or serious infection
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum: rheumatoid arthritis treatment
- *Documents:* [2021 American College of Rheumatology Guideline for the Treatment of Rheumatoid Arthritis](https://doi.org/10.1002/art.41752) (2021)
- <sub>`rheuma-220`, checked by an AI acting as a specialist</sub>

**Which treatment comes next when methotrexate alone leaves rheumatoid arthritis active?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Add a TNF inhibitor / Add another biologic class, or a JAK inhibitor if TNF inhibitors are unsuitable / Switch methotrexate to injection / Add sulfasalazine and hydroxychloroquine
- *It depends on:* disease activity score, methotrexate dose and route, heart failure, past serious infection, heart attack or clot risk, pregnancy plans
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum: rheumatoid arthritis treatment; FDA: JAK inhibitor labels
- *Documents:* [2021 American College of Rheumatology Guideline for the Treatment of Rheumatoid Arthritis](https://doi.org/10.1002/art.41752) (2021)
- <sub>`rheuma-049`, checked by an AI acting as a specialist</sub>

**Escalate treatment when the disease score stays high but no joint is swollen?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Keep drugs and treat pain and sleep / Ultrasound before deciding / Escalate treatment
- *It depends on:* swollen versus tender joint count, C-reactive protein, ultrasound findings, sleep and mood, widespread pain, joint damage
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum: rheumatoid arthritis treatment
- *Documents:* [EULAR points to consider for the management of difficult-to-treat rheumatoid arthritis](https://doi.org/10.1136/annrheumdis-2021-220973) (2022)
- <sub>`rheuma-051`, checked by an AI acting as a specialist</sub>

**Reduce or space out a biologic after lasting remission of rheumatoid arthritis?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue full dose / Lengthen the dosing interval / Reduce methotrexate first / Stop the biologic
- *It depends on:* months in remission, antibody status, ultrasound inflammation, erosions, past flare on taper, patient preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum: rheumatoid arthritis treatment
- *Documents:* [2021 American College of Rheumatology Guideline for the Treatment of Rheumatoid Arthritis](https://doi.org/10.1002/art.41752) (2021)
- <sub>`rheuma-052`, checked by an AI acting as a specialist</sub>

**Stop a TNF inhibitor when heart failure develops in rheumatoid arthritis?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop and change to another biologic class / Stop and use conventional drugs / Continue with close cardiology review if mild
- *It depends on:* ejection fraction, heart failure symptoms, arthritis control, other cause of heart failure, past drugs tried, infection risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum: rheumatoid arthritis treatment; FDA: TNF inhibitor labels
- *Documents:* [2021 American College of Rheumatology Guideline for the Treatment of Rheumatoid Arthritis](https://doi.org/10.1002/art.41752) (2021)
- <sub>`rheuma-221`, checked by an AI acting as a specialist</sub>

**Stop the JAK inhibitor for good after an episode of shingles?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Pause, give an antiviral, restart when healed and vaccinate / Stop and change drug class / Continue with an antiviral if mild
- *It depends on:* number of skin areas involved, eye involvement, vaccine history, arthritis control, age, other immune drugs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: JAK inhibitor labels
- <sub>`rheuma-222`, checked by an AI acting as a specialist</sub>

**Stop the daily anti-inflammatory when joints are quiet on disease drugs?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* stop and use only if needed / lower the dose / continue with a review date
- *It depends on:* morning stiffness when a dose is missed, kidney function, blood pressure, ulcer or heart risk, blood thinner or aspirin, other pain source
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: rheumatoid arthritis
- <sub>`rheuma-309`, draft</sub>

**Review joint activity at one month or three after starting or changing an arthritis drug?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* visit in about a month / visit in about three months / remote scores with a visit if off target
- *It depends on:* disease activity today, onset speed of the drug, steroid bridge ending, joint damage risk, home symptom scores, travel and work
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: rheumatoid arthritis
- *Documents:* [2021 American College of Rheumatology Guideline for the Treatment of Rheumatoid Arthritis](https://doi.org/10.1002/art.41752) (2021)
- <sub>`rheuma-310`, draft</sub>

**Move a patient with stable rheumatoid arthritis to visits only when symptoms flare?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Fixed visits every few months / Patient-requested visits with remote check-ins / Share care with primary care
- *It depends on:* months in low disease activity, recent drug change, safety blood test completion, erosions, ability to recognize a flare, access to urgent visits
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`rheuma-053`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Rheumatoid disease outside joints</b> (5)</summary>

**Arrange an eye exam tonight for deep eye pain and redness in rheumatoid arthritis?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Eye specialist tonight / Eye specialist tomorrow with an anti-inflammatory drug / Eye exam within a week if only mild surface redness
- *It depends on:* pain that wakes at night, vision change, light sensitivity, corneal thinning or bluish sclera, contact lens use, immune drugs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`rheuma-223`, checked by an AI acting as a specialist</sub>

**Send a person with rheumatoid arthritis and newly clumsy hands for a neck MRI tonight?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Neck collar, emergency MRI and surgical review / Urgent MRI within days / Nerve tests for wrist compression
- *It depends on:* walking change, bladder change, neck or skull-base pain, brisk reflexes, recent fall, known neck slippage
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: cervical myelopathy imaging
- *Documents:* [ACR Appropriateness Criteria® Myelopathy: 2026 Update](https://doi.org/10.1016/j.jacr.2026.06.003) (2026)
- <sub>`rheuma-224`, checked by an AI acting as a specialist</sub>

**X-ray the neck before anesthesia in long-standing rheumatoid arthritis?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Neck X-rays bent forward and back / MRI of the neck / Go ahead with neck protection and awake or video intubation
- *It depends on:* neck pain or arm tingling, disease duration, joint damage elsewhere, years on steroids, urgency of surgery, planned airway method
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`rheuma-225`, checked by an AI acting as a specialist</sub>

**Which treatment suits rheumatoid vasculitis with foot drop or deep leg ulcers?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Steroids plus rituximab / Steroids plus cyclophosphamide / Treat infection and check artery flow first
- *It depends on:* nerve loss, finger or toe gangrene, kidney or gut involvement, infection of the ulcer, cryoglobulins and hepatitis tests, fertility plans
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`rheuma-226`, checked by an AI acting as a specialist</sub>

**Which step when rheumatoid arthritis comes with a large spleen and low neutrophils?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Test for lymphocyte leukemia and drug causes first / Methotrexate with close counts / Rituximab / Growth factor during serious infection
- *It depends on:* neutrophil count, past serious infections, large granular lymphocytes on smear, current drugs, arthritis activity, liver disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`rheuma-273`, draft</sub>

</details>

<details>
<summary><b>Self-injection at home</b> (3)</summary>

**Repeat the dose when a self-injection pen misfires or leaks?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* count it as given / replace the dose now / wait for the next due date / ask the pharmacist today
- *It depends on:* liquid seen on skin or in the pen, window color and click, drug and interval, supply left, overdose risk, disease activity
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ISMP: pen injector safety
- <sub>`rheuma-289`, draft</sub>

**Use a biologic pen that was left out of the refrigerator or frozen?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* use it within its room-temperature limit / discard and replace / ask the manufacturer or pharmacist first
- *It depends on:* hours out and room temperature, product storage limits, frozen or overheated, liquid cloudy, date taken out, replacement available
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: biologic product labeling
- <sub>`rheuma-290`, draft</sub>

**Carry on with a self-injected biologic that causes skin reactions at the site?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* carry on with a better technique / add a cold pack or antihistamine / pause and see an allergist / switch drug
- *It depends on:* size and timing of the redness, hives elsewhere or breathlessness, infection signs, number of doses so far, injection method, disease control
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: biologic treatment safety
- <sub>`rheuma-291`, draft</sub>

</details>

<details>
<summary><b>Severe autoimmune crisis</b> (6)</summary>

**Which hospital rheumatology consult should be seen first today?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* see within the hour / see today / give phone advice and tests first
- *It depends on:* sight loss or headache in an older adult, hot joint without a tap, lung bleeding, kidney failure, steroids about to start, discharge waiting
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`rheuma-278`, draft</sub>

**Offer a time-limited intensive care trial when lupus or vasculitis causes several organs to fail?**

- *When:* Risk and prognosis · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Full intensive care with immune treatment / Time-limited trial with a set review day / Ward care without life support / Comfort-focused care
- *It depends on:* treatable flare or infection, number of failing organs, immune drugs not yet tried, permanent organ damage, function before illness, patient wishes
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* SCCM: end-of-life care in intensive care
- <sub>`rheuma-258`, draft</sub>

**Which team should lead care for new vasculitis in the kidneys and lungs?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* intensive care with shared specialist plan / kidney or rheumatology ward / transfer to a vasculitis center
- *It depends on:* oxygen need, creatinine trend, coughing blood, dialysis or plasma exchange on site, rheumatology cover here, travel risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR/Vasculitis Foundation: ANCA vasculitis
- <sub>`rheuma-279`, draft</sub>

**Draw blood and tissue samples before the first steroid dose, or treat at once?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* treat at once and sample after / draw blood now, treat, then biopsy soon / hold until biopsy when stable
- *It depends on:* organ at risk in the next hours, time to get each sample, infection possible, lymphoma possible, bleeding risk, tests that steroids would spoil
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR/Vasculitis Foundation: systemic vasculitis
- <sub>`rheuma-280`, draft</sub>

**Give rituximab or immune globulin before or after today's plasma exchange?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* exchange first, then drug / drug now and delay the next exchange / start the drug after the last exchange
- *It depends on:* time of the next exchange, drug given by vein today, urgency of each treatment, number of exchanges left, antibody or clotting levels, chair and staff times
- *AI:* ● recommends. Today: early research
- *Guidance to check:* American Society for Apheresis: therapeutic apheresis
- <sub>`rheuma-281`, draft</sub>

**Send home after first treatment for new severe vasculitis or lupus, or wait until follow-up is secured?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Discharge with a booked visit and blood tests within a week / Stay until drugs and next infusion are secured / Transfer to a specialist center
- *It depends on:* organ function trend, next infusion date, steroid taper plan, infection prevention drugs in hand, blood test access, help at home
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`rheuma-268`, draft</sub>

</details>

<details>
<summary><b>Sjogren disease</b> (6)</summary>

**Biopsy a parotid gland that stays swollen in Sjogren disease?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Ultrasound-guided core biopsy / Ultrasound or MRI and recheck in weeks / Treat gland infection first
- *It depends on:* persistent or one-sided swelling, purpura, low C4, cryoglobulins, enlarged lymph nodes, ultrasound appearance
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`rheuma-054`, checked by an AI acting as a specialist</sub>

**Take a lip gland biopsy when dryness suggests Sjogren disease but antibodies are negative?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Lip gland biopsy / Gland ultrasound first / Treat dryness and recheck / Stop drying medicines first
- *It depends on:* eye dryness tests, saliva flow, drying medicines, anticentromere antibody, hepatitis C or HIV or IgG4 disease, organ involvement
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum/EULAR: Sjogren disease classification
- <sub>`rheuma-227`, checked by an AI acting as a specialist</sub>

**Replace potassium before alkali in Sjogren disease with sudden weakness and acid blood?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Potassium first with heart monitoring then alkali / Potassium and alkali together / Transfer to intensive care for breathing support and potassium
- *It depends on:* potassium level, ECG changes, breathing strength, blood pH and bicarbonate, urine pH, kidney function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`rheuma-228`, checked by an AI acting as a specialist</sub>

**Start a targeted B-cell drug for severe Sjogren disease?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Ianalumab / Rituximab / Conventional immunosuppressant / Treat symptoms only
- *It depends on:* organ involvement, disease activity score, dryness as only symptom, white cell count, infection history, lymphoma signs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: ianalumab label; Sjogren's Foundation: systemic manifestations
- *Documents:* [FDA Approves Ianalumab-bdux for Adults With Severe Sjögren Disease](https://www.consultant360.com/fda-alerts/fda-approves-ianalumab-bdux-adults-severe-sjogren-disease) (2026)
- <sub>`rheuma-055`, checked by an AI acting as a specialist</sub>

**Which first treatment for rapidly worsening neuropathy in Sjogren disease?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Steroids plus rituximab / Steroids plus cyclophosphamide / Immune globulin / Nerve pain drugs only
- *It depends on:* loss of balance or position sense, uneven weakness, nerve conduction pattern, nerve biopsy, cryoglobulins and low C4, infection risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Sjogren's Foundation: peripheral nerve disease
- *Documents:* [Clinical Practice Guideline for Evaluation and Management of Peripheral Nervous System…](https://doi.org/10.1002/acr.70004) (2026)
- <sub>`rheuma-229`, checked by an AI acting as a specialist</sub>

**Which check-up schedule for lymphoma risk in Sjogren disease without a lump?**

- *When:* Monitor · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Exam and blood tests every six months / Yearly visit / Add regular gland ultrasound / PET scan only for new warning signs
- *It depends on:* past gland swelling, purpura, low C4, cryoglobulins, monoclonal protein, low lymphocyte count
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`rheuma-230`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Small vessel vasculitis and cryoglobulins</b> (4)</summary>

**Which cause search for cryoglobulin vasculitis when hepatitis C is negative?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Sjogren antibodies and blood protein tests / CT or PET plus marrow or node biopsy for lymphoma / Blood cultures and infection tests / Repeat a properly warmed cryoglobulin sample
- *It depends on:* cryoglobulin type, blood protein bands, dry eyes or mouth, enlarged nodes or spleen, low C4, hepatitis B and HIV results
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`rheuma-231`, checked by an AI acting as a specialist</sub>

**Which tests for painful ankle ulcers with net-like purple skin?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Deep skin biopsy plus clotting and vasculitis tests / Blood tests first / Artery and vein ultrasound first
- *It depends on:* antiphospholipid antibodies, hepatitis C and cryoglobulins, past stroke or clot, kidney disease or warfarin use, leg pulses, numbness or foot drop
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`rheuma-209`, checked by an AI acting as a specialist</sub>

**Add rituximab to antivirals for hepatitis C vasculitis with cryoglobulins?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Antivirals alone / Antivirals plus rituximab and short steroids / Add plasma exchange for life-threatening disease
- *It depends on:* kidney or nerve involvement, skin ulcers, thickened blood or lung bleeding, hepatitis B core antibody, liver scarring, lymphoma signs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AASLD/IDSA: hepatitis C; ASFA: therapeutic apheresis
- <sub>`rheuma-232`, checked by an AI acting as a specialist</sub>

**Which treatment for skin-only small vessel vasculitis that keeps returning for months?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Rest, leg raising and compression / Colchicine / Dapsone / Short steroid then azathioprine or methotrexate
- *It depends on:* ulcers or pain, trigger drug or infection, urine blood or protein, enzyme deficiency result before dapsone, eGFR before colchicine, leg swelling
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`rheuma-233`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Sterile bone inflammation</b> (2)</summary>

**Biopsy the bone in a child with suspected sterile bone inflammation?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Whole-body MRI without biopsy when the pattern is typical / Bone biopsy with culture first / Treat as bacterial infection and review early
- *It depends on:* fever and C-reactive protein, number and site of spots on whole-body MRI, psoriasis or bowel disease, blood count and smear, night pain or weight loss, past antibiotic response
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Diagnosis, treatment and monitoring of chronic nonbacterial osteomyelitis (CNO) and chronic…](https://doi.org/10.1016/j.autrev.2026.104075) (2026)
- <sub>`rheuma-263`, draft</sub>

**Which drug when sterile bone inflammation in a child persists on anti-inflammatory tablets?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Methotrexate or sulfasalazine / TNF inhibitor with or without methotrexate / Pamidronate or zoledronic acid
- *It depends on:* spine involvement or collapse, number of bone sites, arthritis, psoriasis or bowel disease, vitamin D and kidney function, dental health
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CARRA: chronic nonbacterial osteomyelitis treatment plans
- *Documents:* [Diagnosis, treatment and monitoring of chronic nonbacterial osteomyelitis (CNO) and chronic…](https://doi.org/10.1016/j.autrev.2026.104075) (2026)
- <sub>`rheuma-264`, draft</sub>

</details>

<details>
<summary><b>Steroid-induced osteoporosis</b> (4)</summary>

**Start a bone drug when a patient begins long-term prednisone?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Oral or intravenous bisphosphonate / Bone-building drug / Denosumab / Calcium and vitamin D with repeat risk check
- *It depends on:* past fragility fracture, prednisone dose and duration, fracture risk score and bone density, age, eGFR, pregnancy potential
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACR-Rheum: glucocorticoid-induced osteoporosis
- *Documents:* [2022 American College of Rheumatology Guideline for the Prevention and Treatment of…](https://doi.org/10.1002/art.42646) (2023)
- <sub>`rheuma-056`, checked by an AI acting as a specialist</sub>

**Give a bone drug to a young adult on prednisone who may become pregnant?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Calcium and vitamin D with repeat scan / Oral bisphosphonate with reliable contraception / Teriparatide with reliable contraception
- *It depends on:* past fragility fracture, bone density for age, prednisone dose and length, contraception and pregnancy timing, eGFR, vitamin D level
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum: glucocorticoid-induced osteoporosis
- *Documents:* [2022 American College of Rheumatology Guideline for the Prevention and Treatment of…](https://doi.org/10.1002/art.42646) (2023)
- <sub>`rheuma-234`, checked by an AI acting as a specialist</sub>

**Which bone drug first for a person on prednisone who already has a spine fracture?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Teriparatide or abaloparatide / Romosozumab when heart and stroke risk is low / Denosumab with a plan for what follows / Zoledronic acid or oral bisphosphonate
- *It depends on:* fracture number and timing, eGFR, prednisone dose, calcium and vitamin D and parathyroid hormone, past heart attack or stroke, swallowing trouble
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum: glucocorticoid-induced osteoporosis
- *Documents:* [2022 American College of Rheumatology Guideline for the Prevention and Treatment of…](https://doi.org/10.1002/art.42646) (2023)
- <sub>`rheuma-235`, checked by an AI acting as a specialist</sub>

**Stop, continue or switch the bone drug when prednisone ends?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop a bisphosphonate and recheck bone density / Continue the same drug / Switch from denosumab or bone builder to a bisphosphonate
- *It depends on:* drug in use, bone density now, fracture during treatment, years of treatment, chance of steroids again, age
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum: glucocorticoid-induced osteoporosis
- *Documents:* [2022 American College of Rheumatology Guideline for the Prevention and Treatment of…](https://doi.org/10.1002/art.42646) (2023)
- <sub>`rheuma-236`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Surgery with rheumatic disease</b> (1)</summary>

**Restart arthritis drugs now, or wait longer after an operation?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* restart now / wait for the wound check / restart the tablets first and the biologic later
- *It depends on:* wound closed and dry, infection signs, drug and its usual interval, joint flare, kidney function, stitches out
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR/AAHKS: perioperative drug management
- <sub>`rheuma-308`, draft</sub>

</details>

<details>
<summary><b>Suspected inflammatory arthritis</b> (8)</summary>

**Which slot suits a new rheumatology referral: same day, urgent, routine or advice only?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Same-day call or emergency visit / Urgent clinic slot / Routine slot with tests first / Written advice to the referring clinician
- *It depends on:* sight or jaw symptoms, kidney or lung signs, swollen joints on exam, weeks since onset, C-reactive protein and antibodies, missing referral details
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`rheuma-271`, draft</sub>

**Who gets the next early arthritis clinic place that opens up?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* offer this patient the place / keep in line with tests and a date / send to the routine clinic
- *It depends on:* swollen joints on referral, weeks since onset, antibodies and inflammation tests, work or self-care loss, weeks waited, steroids already started
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: rheumatoid arthritis
- <sub>`rheuma-275`, draft</sub>

**Biopsy before treating ankle arthritis with tender red shin lumps and swollen chest nodes?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Treat as sarcoidosis without biopsy and follow / Needle sampling of chest nodes / Tuberculosis and fungal tests then repeat imaging
- *It depends on:* fever or night sweats, one-sided or two-sided chest nodes, tuberculosis or fungal exposure, eye or heart symptoms, weight loss, ancestry
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ATS: sarcoidosis diagnosis and detection
- *Documents:* [Diagnosis and Detection of Sarcoidosis. An Official American Thoracic Society Clinical…](https://doi.org/10.1164/rccm.202002-0251st) (2020)
- <sub>`rheuma-237`, checked by an AI acting as a specialist</sub>

**Order antinuclear antibody testing for widespread joint pain and tiredness?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* No antibody testing / Test antinuclear antibody with urinalysis and blood count / Re-examine before testing
- *It depends on:* joint swelling on exam, rash or mouth ulcers, Raynaud symptoms, blood count, urinalysis, family history of autoimmune disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum: antinuclear antibody testing in Choosing Wisely
- <sub>`rheuma-057`, checked by an AI acting as a specialist</sub>

**Is arthritis of a few weeks a passing viral illness or early rheumatoid arthritis?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Virus tests, anti-inflammatory drug and recheck at six weeks / Start a disease drug now / Treat hepatitis first when found
- *It depends on:* contact with a child with parvovirus, travel to a chikungunya area, hepatitis B and C tests, rash or fever, weeks since onset, rheumatoid antibodies
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: chikungunya; CDC: parvovirus B19
- <sub>`rheuma-238`, checked by an AI acting as a specialist</sub>

**Is lasting hand arthritis with negative antibodies rheumatoid arthritis or a mimic?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Start methotrexate / Ultrasound or MRI first / Test for viral, crystal or psoriatic causes / Short steroid course and recheck
- *It depends on:* number and pattern of swollen joints, symptom duration, C-reactive protein, psoriasis or bowel symptoms, hepatitis C and parvovirus tests, erosions on X-ray
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACR-Rheum: rheumatoid arthritis classification
- <sub>`rheuma-058`, checked by an AI acting as a specialist</sub>

**Start hydroxychloroquine for attacks of joint swelling that clear completely within days?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Treat each attack only / Hydroxychloroquine / Methotrexate / Aspirate during an attack before choosing
- *It depends on:* attack frequency, anti-citrullinated peptide antibody, crystals in fluid taken during an attack, family history of periodic fever, joint damage on X-ray, patient preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`rheuma-240`, checked by an AI acting as a specialist</sub>

**Treat a person with rheumatoid antibodies and joint pain but no joint swelling?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch, advise on smoking and offer fast return / Time-limited off-label abatacept / Trial of methotrexate
- *It depends on:* antibody types and level, hand ultrasound or MRI findings, morning stiffness, smoking, family history, patient view of off-label treatment
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`rheuma-241`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Systemic sclerosis</b> (13)</summary>

**Admit a patient with scleroderma whose fingertip is turning black?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Admit for intravenous vessel-opening drugs / Add same-day vascular and hand surgery review / Add botulinum toxin or digital nerve surgery / Add oral drug and recheck in days if stable
- *It depends on:* rest pain, spread of color change, infection, pulses, smoking, current vessel-opening drugs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* World Scleroderma Foundation: digital ulcers
- *Documents:* [Recommendations for the local management of digital ulcers in systemic sclerosis: A report…](https://doi.org/10.1177/23971983251339821) (2025)
- <sub>`rheuma-059`, checked by an AI acting as a specialist</sub>

**Do right heart catheterization after abnormal scleroderma heart and lung screening?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Catheterize now / Repeat screening in months / CT of the chest first
- *It depends on:* lung diffusing capacity, echocardiogram pressure estimate, heart strain blood test, visible skin vessels, anticentromere antibody, breathlessness
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* Scleroderma Foundation/PHA: pulmonary hypertension screening in connective tissue disease
- <sub>`rheuma-060`, checked by an AI acting as a specialist</sub>

**Search widely for cancer at the start of scleroderma?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Routine screening for age and sex / Add chest, abdomen and pelvis CT with breast imaging / PET-CT when warning signs exist
- *It depends on:* RNA polymerase III antibody, age, months since onset, weight loss, smoking, overdue routine screening
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`rheuma-242`, checked by an AI acting as a specialist</sub>

**Which further heart tests for palpitations or a raised heart blood test in scleroderma?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Heart MRI / Extended rhythm monitor / Both tests plus cardiology review / Repeat the first tests in months
- *It depends on:* ECG and echocardiogram findings, troponin and natriuretic peptide, fainting, muscle inflammation, coronary risk, lung artery pressure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* World Scleroderma Foundation: scleroderma heart disease
- *Documents:* [Consensus on the assessment of systemic sclerosis-associated primary heart involvement: World…](https://doi.org/10.1177/23971983231163413) (2023)
- <sub>`rheuma-243`, checked by an AI acting as a specialist</sub>

**Set frequent home blood pressure checks for early scleroderma at risk of kidney crisis?**

- *When:* Risk and prognosis · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Home checks most days with a number that triggers a call / Weekly home checks / Checks at clinic visits only
- *It depends on:* RNA polymerase III antibody, months since onset, speed of skin spread, prednisone dose, tendon rubs, usual blood pressure
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`rheuma-257`, draft</sub>

**Give antibiotics without a breath test for bloating and weight loss in scleroderma?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Trial of antibiotics now / Breath test first / Bowel-moving drug and diet change / Rotating antibiotics for repeat episodes
- *It depends on:* weight loss, vitamin B12 and fat in stool, acid-blocking drugs, opioid use, past C. difficile infection, bowel dilation on imaging
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACG: small intestinal bacterial overgrowth
- *Documents:* [ACG Clinical Guideline: Small Intestinal Bacterial Overgrowth](https://doi.org/10.14309/ajg.0000000000000501) (2020)
- <sub>`rheuma-244`, checked by an AI acting as a specialist</sub>

**Offer a hand procedure for a finger ulcer that will not heal on drugs?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Botulinum toxin injection / Remove dead tissue or calcium with specialist dressings / Digital nerve surgery or fat grafting / Open or bypass a blocked hand artery
- *It depends on:* weeks unhealed, bone infection, large artery blockage, calcium under the ulcer, current vessel-opening drugs, hand surgery access
- *AI:* ● recommends. Today: early research
- *Guidance to check:* World Scleroderma Foundation: digital ulcers
- *Documents:* [Recommendations for the local management of digital ulcers in systemic sclerosis: A report…](https://doi.org/10.1177/23971983251339821) (2025)
- <sub>`rheuma-245`, checked by an AI acting as a specialist</sub>

**Refer rapidly worsening diffuse scleroderma for stem cell transplant?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Refer for transplant evaluation / Mycophenolate or rituximab first / Continue current treatment and reassess
- *It depends on:* lung capacity trend, skin score, disease duration, heart involvement, smoking, patient values
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASTCT: transplant for systemic sclerosis
- <sub>`rheuma-062`, checked by an AI acting as a specialist</sub>

**Start an ACE inhibitor tonight for new high blood pressure and rising creatinine in scleroderma?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Admit and start ACE inhibitor / Admit, start it and test for other small-vessel clotting disease / Recheck within a day if the rise is small
- *It depends on:* blood pressure change from baseline, creatinine trend, early diffuse skin disease, recent steroid use, RNA polymerase III antibody, platelet count
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`rheuma-061`, checked by an AI acting as a specialist</sub>

**Which drug for fast-spreading skin thickening in early diffuse scleroderma?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Mycophenolate / Methotrexate / Rituximab / Tocilizumab
- *It depends on:* months since onset, skin score trend, lung scarring, C-reactive protein, tendon rubs or arthritis, infection risk and pregnancy plans
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`rheuma-246`, checked by an AI acting as a specialist</sub>

**Which drug next when finger ulcers keep forming on a calcium channel blocker?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Sildenafil or tadalafil / Bosentan / Prostacyclin infusion / Combine two of these
- *It depends on:* number of new ulcers, infection or dead tissue, blood pressure, liver enzymes, pregnancy plans, lung artery pressure
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`rheuma-247`, checked by an AI acting as a specialist</sub>

**Use prednisone for painful joints or muscle inflammation in early diffuse scleroderma?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Avoid it and use a steroid-sparing drug / Lowest dose with home blood pressure checks / Higher dose briefly for severe muscle or heart disease
- *It depends on:* RNA polymerase III antibody, skin spread in recent months, baseline blood pressure, creatinine, muscle weakness, heart involvement
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`rheuma-248`, checked by an AI acting as a specialist</sub>

**Keep the ACE inhibitor when creatinine keeps rising in scleroderma renal crisis?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue and raise it to control blood pressure / Add a second blood pressure drug / Continue it through dialysis / Hold it only for dangerous potassium or low pressure
- *It depends on:* blood pressure control, potassium, need for dialysis, blood smear fragments, urine output, other kidney insults
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`rheuma-249`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Takayasu arteritis</b> (4)</summary>

**Go ahead with pregnancy now in a woman with Takayasu arteritis?**

- *When:* Prevent and screen · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Go ahead with high-risk obstetric and heart care / Change drugs and wait for quiet disease / Repair a dangerous artery first / Advise against pregnancy
- *It depends on:* months of quiet disease, aortic widening, kidney artery narrowing, blood pressure at a reliable limb, methotrexate or mycophenolate use, heart valve leak
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR-Rheum: reproductive health in rheumatic disease
- *Documents:* [2020 American College of Rheumatology Guideline for the Management of Reproductive Health in…](https://doi.org/10.1002/art.41191) (2020)
- <sub>`rheuma-250`, checked by an AI acting as a specialist</sub>

**Open a narrowed kidney artery or manage with drugs in Takayasu arteritis with high blood pressure?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Blood pressure drugs plus immune drugs / Balloon or stent once inflammation is quiet / Bypass surgery once quiet / Urgent repair for failing kidney or heart
- *It depends on:* pressure control on several drugs, eGFR trend, one or both kidneys, active inflammation, heart failure or lung fluid, age of child or adult
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR-Rheum/Vasculitis Foundation: Takayasu arteritis
- *Documents:* [2021 American College of Rheumatology/Vasculitis Foundation Guideline for the Management of…](https://doi.org/10.1002/art.41774) (2021)
- <sub>`rheuma-251`, checked by an AI acting as a specialist</sub>

**Which drug should join steroids for active Takayasu arteritis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Methotrexate or azathioprine / TNF inhibitor / Tocilizumab
- *It depends on:* extent of artery narrowing on imaging, limb or organ ischemia, relapse during steroid taper, C-reactive protein, pregnancy plans, infection history
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum/Vasculitis Foundation: Takayasu arteritis
- *Documents:* [2021 American College of Rheumatology/Vasculitis Foundation Guideline for the Management of…](https://doi.org/10.1002/art.41774) (2021)
- <sub>`rheuma-063`, checked by an AI acting as a specialist</sub>

**Step up drugs when a scan shows artery change but the patient with Takayasu arteritis feels well?**

- *When:* Monitor · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Step up immune drugs / Keep drugs and rescan sooner / Keep drugs and usual scan interval
- *It depends on:* new site or known lesion, wall thickening or contrast uptake, C-reactive protein, interval since last scan, current drugs, organ supplied by the artery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR-Rheum/Vasculitis Foundation: Takayasu arteritis
- *Documents:* [2021 American College of Rheumatology/Vasculitis Foundation Guideline for the Management of…](https://doi.org/10.1002/art.41774) (2021)
- <sub>`rheuma-252`, checked by an AI acting as a specialist</sub>

</details>

## Documents behind this page

181 of 311 decisions name a document. When one of these changes, the decisions that use it need another look.

<details>
<summary>See all 68 documents</summary>

| Document | From | Decisions | How far AI read it |
| :--- | :--- | ---: | :--- |
| [2020 American College of Rheumatology Guideline for the Management of Reproductive Health in Rheumatic and Musculoskeletal Diseases](https://doi.org/10.1002/art.41191) (2020) | ACR (rheumatology) | 15 | AI read the summary |
| [2021 American College of Rheumatology/Vasculitis Foundation Guideline for the Management of Giant Cell Arteritis and Takayasu Arteritis](https://doi.org/10.1002/art.41774) (2021) | ACR and Vasculitis Foundation | 14 | AI opened the full text |
| [2021 American College of Rheumatology/Vasculitis Foundation Guideline for the Management of Antineutrophil Cytoplasmic Antibody-Associated Vasculitis](https://doi.org/10.1002/art.41773) (2021) | ACR-Rheum/Vasculitis Foundation | 13 | AI opened the full text |
| [2021 American College of Rheumatology Guideline for the Treatment of Rheumatoid Arthritis](https://doi.org/10.1002/art.41752) (2021) | ACR-Rheum | 12 | AI read the summary |
| [2025 American College of Rheumatology (ACR) Guideline for the Treatment of Systemic Lupus Erythematosus](https://doi.org/10.1002/art.43452) (2026) | ACR (rheumatology) | 12 | AI opened the full text |
| [2026 American College of Rheumatology (ACR) Juvenile Idiopathic Arthritis (JIA) Guidelines: Summary](https://assets.contentstack.io/v3/assets/bltee37abb6b278ab2c/blt4e307b8933591fa5/jia-guidelines-summary-2026.pdf) (2026) | ACR-Rheum | 11 | AI opened the full text |
| [Management of Gout: Update from the American College of Rheumatology](https://www.aafp.org/pubs/afp/issues/2021/0800/p209.html) (2021) | AAFP | 9 | AI opened the full text |
| [EULAR 2026 Recommendations for the Management of PMR, GCA, and Takayasu Arteritis (RheumNow news summary)](https://rheumnow.com/node/50132) (2026) | EULAR | 8 | AI opened the full text |
| [2020 American College of Rheumatology Guideline for the Management of Gout](https://doi.org/10.1002/art.41247) (2020) | ACR-Rheum | 7 | AI read the summary |
| [2023 American College of Rheumatology (ACR)/American College of Chest Physicians (CHEST) Guideline for the Treatment of Interstitial Lung Disease in People with Systemic Autoimmune Rheumatic Diseases](https://doi.org/10.1002/art.42861) (2024) | American College of Rheumatology / American College of Chest Physicians | 7 | AI opened the full text |
| [2026 update of axial spondyloarthritis treatment recommendations, with new juvenile guideline](https://www.rheum-live.com/view/acr-updates-axspa-guidelines-adds-juvenile-recommendations) (2026) | ACR-Rheum/SAA/SPARTAN | 6 | AI read the summary |
| [Special Article: 2018 American College of Rheumatology/National Psoriasis Foundation Guideline for the Treatment of Psoriatic Arthritis](https://doi.org/10.1002/art.40726) (2019) | ACR-Rheum/NPF | 6 | AI opened the full text |
| [2022 American College of Rheumatology Guideline for Vaccinations in Patients With Rheumatic and Musculoskeletal Diseases](https://doi.org/10.1002/art.42386) (2023) | ACR (rheumatology) | 5 | AI opened the full text |
| [2024 American College of Rheumatology (ACR) Guideline for the Screening, Treatment, and Management of Lupus Nephritis](https://doi.org/10.1002/art.43212) (2025) | ACR (rheumatology) | 5 | AI read the summary |
| [2026 ACR Guideline Treatment of Adults with Axial Spondyloarthritis (axSpA)](https://www.guidelinecentral.com/insights/jul-2026-acr-adultaxialspondyloarthritis-guideline-spotlight/) (2026) | ACR-Rheum/SAA/SPARTAN | 5 | AI read the summary |
| [2021 American College of Rheumatology/Vasculitis Foundation Guideline for the Management of Polyarteritis Nodosa](https://doi.org/10.1002/art.41776) (2021) | ACR-Rheum/Vasculitis Foundation | 4 | AI opened the full text |
| [2022 American College of Rheumatology Guideline for the Prevention and Treatment of Glucocorticoid-Induced Osteoporosis](https://doi.org/10.1002/art.42646) (2023) | ACR | 4 | AI read the summary |
| [2015 recommendations for the management of polymyalgia rheumatica: a European League Against Rheumatism/American College of Rheumatology collaborative initiative](https://doi.org/10.1002/art.39333) (2015) | EULAR/ACR-Rheum | 3 | AI read the summary |
| [KDIGO 2024 Clinical Practice Guideline for the Management of ANCA-Associated Vasculitis: Top 10 Takeaways for Clinicians](https://kdigo.org/wp-content/uploads/2024/01/KDIGO-2024-AAV-Guideline-Top-10-Takeaways-for-Clinicians-1.pdf) (2024) | KDIGO | 3 | AI saw it only in search results |
| [Society for Immunotherapy of Cancer (SITC) clinical practice guideline on immune checkpoint inhibitor-related adverse events](https://doi.org/10.1136/jitc-2021-002435) (2021) | SITC | 3 | AI opened the full text |
| [Special AAO Report: Recommendations on Screening for Hydroxychloroquine Retinopathy (2025 Revision)](https://doi.org/10.1016/j.ophtha.2025.11.001) (2026) | AAO | 3 | AI saw it only in search results |
| [The IgG4ward! Foundation guidelines on the treatment of IgG4-related disease](https://doi.org/10.1016/s2665-9913%2826%2900312-7) (2027) | IgG4ward! Foundation | 3 | AI read the summary |
| [2023 American College of Rheumatology (ACR)/American College of Chest Physicians (CHEST) Guideline for the Screening and Monitoring of Interstitial Lung Disease in People with Systemic Autoimmune Rheumatic Diseases](https://doi.org/10.1002/art.42860) (2024) | American College of Rheumatology / American College of Chest Physicians | 2 | AI opened the full text |
| [American College of Rheumatology Guidance Statement for Diagnosis and Management of VEXAS Developed by the International VEXAS Working Group Expert Panel](https://doi.org/10.1002/art.43287) (2026) | ACR-Rheum | 2 | AI opened the full text |
| [Antithrombotic Therapy for VTE Disease: Second Update of the CHEST Guideline and Expert Panel Report](https://doi.org/10.1016/j.chest.2021.07.055) (2021) | CHEST | 2 | AI read the summary |
| [COLCRYS (colchicine) prescribing information](https://www.accessdata.fda.gov/drugsatfda_docs/label/2019/022352s022lbl.pdf) (2019) | FDA | 2 | AI saw it only in search results |
| [Diagnosis, treatment and monitoring of chronic nonbacterial osteomyelitis (CNO) and chronic recurrent multifocal osteomyelitis (CRMO) - Evidence, practice and consensus-based recommendations from the German pediatric rheumatology society (GKJR)](https://doi.org/10.1016/j.autrev.2026.104075) (2026) | German pediatric rheumatology society | 2 | AI read the summary |
| [EULAR points to consider for the management of difficult-to-treat rheumatoid arthritis](https://doi.org/10.1136/annrheumdis-2021-220973) (2022) | EULAR | 2 | AI opened the full text |
| [International Guideline for Idiopathic Inflammatory Myopathy-Associated Cancer Screening: an International Myositis Assessment and Clinical Studies Group (IMACS) initiative](https://doi.org/10.1038/s41584-023-01045-w) (2023) | International Myositis Assessment and Clinical Studies Group | 2 | AI opened the full text |
| [Recommendations for the local management of digital ulcers in systemic sclerosis: A report from the World Scleroderma Foundation (WSF) 'Ad hoc committee'](https://doi.org/10.1177/23971983251339821) (2025) | World Scleroderma Foundation | 2 | AI opened the full text |
| [The 2023 ACR/EULAR Classification Criteria for Calcium Pyrophosphate Deposition Disease](https://doi.org/10.1002/art.42619) (2023) | ACR-Rheum/EULAR | 2 | AI opened the full text |
| [2019 American College of Rheumatology/Arthritis Foundation Guideline for the Management of Osteoarthritis of the Hand, Hip, and Knee](https://doi.org/10.1002/art.41142) (2020) | ACR/Arthritis Foundation | 1 | AI read the summary |
| [5 FDA Firsts From March](https://www.ajmc.com/view/5-fda-firsts-from-march) (2026) | AJMC | 1 | AI read the summary |
| [ACG Clinical Guideline: Small Intestinal Bacterial Overgrowth](https://doi.org/10.14309/ajg.0000000000000501) (2020) | ACG | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Chronic Extremity Joint Pain-Suspected Inflammatory Arthritis, Crystalline Arthritis, or Erosive Osteoarthritis: 2022 Update](https://doi.org/10.1016/j.jacr.2023.02.020) (2023) | ACR | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Myelopathy: 2026 Update](https://doi.org/10.1016/j.jacr.2026.06.003) (2026) | ACR | 1 | AI read the summary |
| [ANCA Renal Risk Score: is prediction of end-stage renal disease at baseline possible?](https://doi.org/10.1016/j.kint.2018.10.001) (2018) | Kidney International commentary | 1 | AI read the summary |
| [CDC Clinical Practice Guideline for Prescribing Opioids for Pain - United States, 2022](https://doi.org/10.15585/mmwr.rr7103a1) (2022) | CDC | 1 | AI opened the full text |
| [CDER proposes to withdraw approval of TAVNEOS](https://www.fda.gov/drugs/drug-alerts-and-statements/cder-proposes-withdraw-approval-tavneos) (2026) | FDA | 1 | AI saw it only in search results |
| [Canadian Association of Gastroenterology Clinical Practice Guideline for Immunizations in Patients With Inflammatory Bowel Disease (IBD)-Part 1: Live Vaccines](https://doi.org/10.1053/j.gastro.2020.12.079) (2021) | CAG | 1 | AI read the summary |
| [Canadian Rheumatology Association/Canadian Research Group of Rheumatology in Immuno-Oncology Living Guidelines for Baseline Immunosuppression in Individuals With Preexisting Rheumatic Diseases Initiating Immune Checkpoint Inhibitors. Part 1: Preexisting Inflammatory Arthritides](https://doi.org/10.3899/jrheum.2025-0481) (2025) | CRA | 1 | AI read the summary |
| [Clinical Pharmacogenetics Implementation Consortium (CPIC) Guideline for Thiopurine Dosing Based on TPMT and NUDT15 Genotypes: 2025 Update](https://doi.org/10.1002/cpt.70209) (2026) | CPIC | 1 | AI opened the full text |
| [Clinical Practice Guideline for Evaluation and Management of Peripheral Nervous System Manifestations in Sjögren's Disease](https://doi.org/10.1002/acr.70004) (2026) | Sjogren's Foundation | 1 | AI opened the full text |
| [Clinical Practice Guidelines by the Infectious Diseases Society of America (IDSA), American Academy of Neurology (AAN), and American College of Rheumatology (ACR): 2020 Guidelines for the Prevention, Diagnosis and Treatment of Lyme Disease](https://doi.org/10.1093/cid/ciaa1215) (2021) | IDSA/AAN/ACR | 1 | AI read the summary |
| [Consensus on the assessment of systemic sclerosis-associated primary heart involvement: World Scleroderma Foundation/Heart Failure Association guidance on screening, diagnosis, and follow-up assessment](https://doi.org/10.1177/23971983231163413) (2023) | World Scleroderma Foundation / Heart Failure Association | 1 | AI read the summary |
| [Diagnosis and Detection of Sarcoidosis. An Official American Thoracic Society Clinical Practice Guideline](https://doi.org/10.1164/rccm.202002-0251st) (2020) | ATS | 1 | AI opened the full text |
| [EULAR/PReS endorsed recommendations for the management of familial Mediterranean fever (FMF): 2024 update](https://doi.org/10.1016/j.ard.2025.01.028) (2025) | EULAR/PReS | 1 | AI read the summary |
| [External Validation of a Risk Score for Major Toxicity Among Nonsteroidal Anti-Inflammatory Drug Users: Real-World Application.](https://doi.org/10.1002/acr2.11134) (2020) | Corrona registry authors | 1 | AI read the summary |
| [FDA Approves First Oral Drug Indicated to Treat Dermatomyositis in Adults](https://www.fda.gov/news-events/press-announcements/fda-approves-first-oral-drug-indicated-treat-dermatomyositis-adults) (2026) | FDA | 1 | AI saw it only in search results |
| [FDA Approves Ianalumab-bdux for Adults With Severe Sjögren Disease](https://www.consultant360.com/fda-alerts/fda-approves-ianalumab-bdux-adults-severe-sjogren-disease) (2026) | FDA alert, reported by Consultant360 | 1 | AI saw it only in search results |
| [FDA approves Cosentyx for adults with polymyalgia rheumatica](https://www.healio.com/news/rheumatology/20261117/fda-approves-cosentyx-for-adults-with-polymyalgia-rheumatica) (2026) | FDA (news report) | 1 | AI saw it only in search results |
| [First Half 2026 Rheumatology Recap](https://www.rheum-live.com/view/first-half-2026-rheumatology-recap) (2026) | RheumatologyLive | 1 | AI read the summary |
| [Global Consensus Statement on the Management of Pregnancy in Inflammatory Bowel Disease](https://doi.org/10.14309/ajg.0000000000003651) (2026) | Global Consensus Consortium | 1 | AI read the summary |
| [Guidelines on the Use of Therapeutic Apheresis in Clinical Practice-Evidence-Based Approach From the Writing Committee of the American Society for Apheresis: The Tenth Special Issue](https://doi.org/10.1002/jca.70141) (2026) | ASFA | 1 | AI read the summary |
| [Incidence, risk factors and validation of the RABBIT score for serious infections in a cohort of 1557 patients with rheumatoid arthritis.](https://doi.org/10.1093/rheumatology/keaa557) (2021) | Greek rheumatoid arthritis cohort authors | 1 | AI read the summary |
| [KDIGO 2025 IgAV Guideline Key Takeaways](https://kdigo.org/wp-content/uploads/2025/09/KDIGO-2025-IgAV-Guideline-Key-Takeaways.pdf) (2025) | KDIGO | 1 | AI saw it only in search results |
| [Lupus Research Alliance Welcomes FDA Approval of Obinutuzumab](https://practicaldermatology.com/news/lupus-research-alliance-welcomes-fda-approval-of-obinutuzumab/2489274/) (2026) | FDA approval, reported by Practical Dermatology | 1 | AI saw it only in search results |
| [Management of Acute and Recurrent Gout: A Clinical Practice Guideline From the American College of Physicians](https://doi.org/10.7326/m16-0570) (2017) | ACP | 1 | AI read the summary |
| [Management of Immune-Related Adverse Events in Patients Treated With Immune Checkpoint Inhibitor Therapy: ASCO Guideline Update](https://doi.org/10.1200/jco.21.01440) (2021) | ASCO | 1 | AI read the summary |
| [Palliative Care Early in the Care Continuum among Patients with Serious Respiratory Illness: An Official ATS/AAHPM/HPNA/SWHPN Policy Statement](https://doi.org/10.1164/rccm.202207-1262st) (2022) | ATS/AAHPM/HPNA/SWHPN | 1 | AI read the summary |
| [Perioperative Management of Antithrombotic Therapy: An American College of Chest Physicians Clinical Practice Guideline](https://doi.org/10.1016/j.chest.2022.07.025) (2022) | CHEST | 1 | AI read the summary |
| [Recommendations for early referral of individuals with suspected polymyalgia rheumatica: an initiative from the international giant cell arteritis and polymyalgia rheumatica study group](https://doi.org/10.1136/ard-2023-225134) (2024) | International GCA/PMR Study Group | 1 | AI read the summary |
| [Secondary Prevention of Ischemic Stroke: Updated Guidelines From AHA/ASA](https://www.aafp.org/pubs/afp/issues/2022/0100/p99.html) (2022) | AHA/ASA, summarized by American Family Physician | 1 | AI saw it only in search results |
| [Sexually Transmitted Infections Treatment Guidelines, 2021](https://doi.org/10.15585/mmwr.rr7004a1) (2021) | CDC | 1 | AI opened the full text |
| [Society of Interventional Radiology Consensus Guidelines for the Periprocedural Management of Thrombotic and Bleeding Risk in Patients Undergoing Percutaneous Image-Guided Interventions-Part II: Recommendations: Endorsed by the Canadian Association for Interventional Radiology and the Cardiovascular and Interventional Radiological Society of Europe](https://doi.org/10.1016/j.jvir.2019.04.017) (2019) | SIR | 1 | AI saw it only in search results |
| [Update on Diagnosis and Management of Kawasaki Disease: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/cir.0000000000001295) (2024) | AHA | 1 | AI read the summary |
| [VA/DoD Clinical Practice Guideline for the Use of Opioids in the Management of Chronic Pain](https://www.healthquality.va.gov/guidelines/Pain/cot/VADoDOpioidsCPG.pdf) (2022) | VA/DoD | 1 | AI saw it only in search results |
| [Validity of the EULAR recommendations on the use of ultrasound in the diagnosis of giant cell arteritis (tests the Southend pretest probability score)](https://doi.org/10.1136/rmdopen-2021-002120) (2022) | RMD Open | 1 | AI read the summary |

</details>

## Shared with other specialties

These decisions come up here too. Each is kept once, on the page of the specialty that usually makes it.

- Aspirate a hot swollen joint when gout seems the likely cause? ([Emergency medicine](emergency-medicine.md))
- Which next treatment when Lyme arthritis persists after one antibiotic course? ([Infectious disease](infectious-disease.md))
- Start immune drugs for class V lupus nephritis without nephrotic syndrome? ([Nephrology](nephrology.md))
- Stop maintenance immune drugs after years of remission in lupus nephritis? ([Nephrology](nephrology.md))
- Change treatment when joint pain on an aromatase inhibitor makes a woman want to stop? ([Oncology](oncology.md))
- Start yearly retinal tests now, or after five years of hydroxychloroquine? ([Ophthalmology](ophthalmology.md))
- Add a second medicine to immune globulin at the start for a child with Kawasaki disease? ([Pediatrics and newborn care](pediatrics-and-newborn-care.md))
- Which next treatment when fever returns after immune globulin for Kawasaki disease? ([Pediatrics and newborn care](pediatrics-and-newborn-care.md))
- Ask for an urgent rheumatology visit for new swollen joints, or recheck in a few weeks? ([Primary care and prevention](primary-care-and-prevention.md))
- Refer a young adult with back pain over three months and morning stiffness to rheumatology? ([Primary care and prevention](primary-care-and-prevention.md))
- Start a steroid for swollen joints before the rheumatology visit? ([Primary care and prevention](primary-care-and-prevention.md))
