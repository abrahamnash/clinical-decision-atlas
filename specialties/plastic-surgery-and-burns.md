# Plastic surgery and burns

[← Neurosurgery and spine](neurosurgery-and-spine.md) · [All specialties](README.md) · [Urology →](urology.md)

[Studies, code and data for this specialty](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/library/landscape/specialties/plastic-surgery-and-burns.md)

**310 decisions across 48 clinical problems.** Open a problem to see its decisions, in order of care.

■ AI acts, a clinician checks samples: 4 · ● AI recommends, the clinician decides: 142 · ▲ AI informs, the clinician decides: 164

AI might help with 292 of these. The other 18 rest on human judgment.

> **Research only. No clinician has reviewed it. Never use it for patient care.** AI wrote it. Each decision says how far it has been checked.

<details>
<summary><b>Birthmarks and genetic skin disease</b> (1)</summary>

**Remove a child's very large birth mole in stages, or watch it?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* watch with skin checks and photos / staged removal / tissue expansion then removal / biopsy a new lump first
- *It depends on:* expected adult size, body site, new lump or color change, brain and spine MRI result, family and child distress, scar and joint effects
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [(Current recommendations for congenital melanocytic nevi)](https://doi.org/10.1007/s00105-023-05134-5) (2023)
- <sub>`plasti-259`, draft</sub>

</details>

<details>
<summary><b>Breast expander filling</b> (2)</summary>

**Go ahead with an MRI in a patient whose breast expander has a magnet port?**

- *When:* Choose tests · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Use CT or ultrasound instead / Scan under the maker's conditions / Exchange the expander first
- *It depends on:* expander make and model, scan strength, urgency, other scan that could answer, date of planned exchange
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: MRI safety; FDA: MRI safety of implants
- <sub>`plasti-301`, draft</sub>

**How much to fill the breast expander today, if at all?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Full planned fill / Smaller fill / No fill, review in a week / Take some fluid out
- *It depends on:* skin color and tightness, wound healing, pain at the last fill, date of radiation or chemotherapy, size wanted
- *AI:* ● recommends. Today: early research
- *Guidance to check:* American Society of Plastic Surgeons: breast reconstruction with expanders
- <sub>`plasti-300`, draft</sub>

</details>

<details>
<summary><b>Breast implant problem</b> (12)</summary>

**Sample new fluid around a breast implant years after surgery?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* aspirate and send lymphoma and squamous cancer markers / aspirate plus biopsy of any mass / drain and culture as infection with cancer markers added / repeat ultrasound soon if trace fluid
- *It depends on:* years since placement, implant surface, swelling or mass, trauma, fever, ultrasound
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASPS: breast implant-associated lymphoma; FDA: breast implants
- *Documents:* [UPDATE: Reports of Squamous Cell Carcinoma (SCC) in the Capsule Around Breast Implants - FDA…](https://www.fda.gov/medical-devices/safety-communications/update-reports-squamous-cell-carcinoma-scc-capsule-around-breast-implants-fda-safety-communication) (2023); [Breast Implant-Associated Malignancies: Current Recommendations for Workup and Management](https://doi.org/10.1097/prs.0000000000012796) (2026)
- <sub>`plasti-001`, checked by an AI acting as a specialist</sub>

**Sample again or remove the implant when fluid tests for lymphoma are unclear?**

- *When:* Diagnose · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* repeat sampling with full markers / expert pathology review / biopsy any mass / remove implant and capsule for diagnosis
- *It depends on:* cell and CD30 results, amount and freshness of sample, fluid returning, mass or thick capsule on imaging, textured implant history, fitness for surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: T-cell lymphomas
- *Documents:* [Best Practices Guideline for the Pathologic Diagnosis of Breast Implant-Associated Anaplastic…](https://doi.org/10.1200/JCO.19.02778) (2020)
- <sub>`plasti-260`, draft</sub>

**Go ahead with first breast implants after the boxed warning and checklist talk?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* go ahead after time to think / lift or fat grafting instead / postpone / decline
- *It depends on:* age and approved age for implant type, autoimmune disease, family breast cancer, accepts repeat surgery and imaging, mental health, pregnancy plans
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* FDA: breast implants
- *Documents:* [What to Know About Breast Implants](https://www.fda.gov/consumers/consumer-updates/5-things-know-about-breast-implants) (2023)
- <sub>`plasti-067`, checked by an AI acting as a specialist</sub>

**Operate on a hard, tight breast implant, or leave it alone?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* watch / remove capsule and change implant / change implant position with or without mesh / remove implant without replacing it
- *It depends on:* pain, shape change, years since placement, past radiation, new fluid or mass, implant above or under muscle
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: breast implants
- <sub>`plasti-068`, checked by an AI acting as a specialist</sub>

**Remove a ruptured silicone implant that causes no symptoms?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* remove or replace electively / keep and repeat imaging after counselling / remove with affected scar tissue and lump
- *It depends on:* MRI or ultrasound finding, gel outside the capsule, implant age and brand, surgical risk, wish for new implants, planned breast cancer imaging
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: breast implants
- <sub>`plasti-069`, checked by an AI acting as a specialist</sub>

**Remove implants and capsule for whole-body symptoms blamed on breast implants?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* look for other causes first / remove implant and leave thin normal capsule / remove implant and capsule / keep implants
- *It depends on:* symptoms and start date, other causes tested, capsule look and thickness, implant surface and position, rupture, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: breast implants
- *Documents:* [What to Know About Breast Implants](https://www.fda.gov/consumers/consumer-updates/5-things-know-about-breast-implants) (2023)
- <sub>`plasti-070`, checked by an AI acting as a specialist</sub>

**Remove textured implants that cause no symptoms?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* keep and report changes / remove or exchange after counselling / image first if exam is uncertain
- *It depends on:* implant brand and surface, years in place, surgical risk, anxiety, personal cancer history, recall status of the device
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: breast implants
- *Documents:* [CDRH Statement: CDRH's Continued Commitment to Breast Implant Safety](https://www.fda.gov/medical-devices/medical-devices-news-and-events/cdrh-statement-cdrhs-continued-commitment-breast-implant-safety) (2024)
- <sub>`plasti-002`, checked by an AI acting as a specialist</sub>

**Treat squamous cancer in an implant capsule with capsule removal alone, or wider treatment?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* whole capsule removal with clear edges / wider chest wall surgery / surgery plus radiation or chemotherapy / drug treatment when it cannot be removed
- *It depends on:* chest wall or muscle invasion, capsule edges, nodes and distant spread, past radiation, fitness, tumor board view
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: breast implants
- *Documents:* [UPDATE: Reports of Squamous Cell Carcinoma (SCC) in the Capsule Around Breast Implants - FDA…](https://www.fda.gov/medical-devices/safety-communications/update-reports-squamous-cell-carcinoma-scc-capsule-around-breast-implants-fda-safety-communication) (2023); [Breast Implant-Associated Malignancies: Current Recommendations for Workup and Management](https://doi.org/10.1097/prs.0000000000012796) (2026)
- <sub>`plasti-071`, checked by an AI acting as a specialist</sub>

**Which treatment for confirmed lymphoma around a breast implant?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* remove implant and whole capsule / surgery plus brentuximab or chemotherapy for spread / surgery plus radiation for leftover disease
- *It depends on:* PET scan extent, mass or fluid only, capsule edge clear or not, lymph nodes, other implant, fitness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: T-cell lymphomas; ASPS: breast implant-associated lymphoma
- *Documents:* [Breast Implant-Associated Malignancies: Current Recommendations for Workup and Management](https://doi.org/10.1097/prs.0000000000012796) (2026)
- <sub>`plasti-072`, checked by an AI acting as a specialist</sub>

**Order an ultrasound or MRI to look for silent rupture of silicone implants?**

- *When:* Monitor · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* ultrasound / MRI / no imaging until the next due date
- *It depends on:* years since placement, implant type, last imaging, shape change or pain, MRI safety, cost
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: breast implants; ACR: breast implant evaluation
- *Documents:* [What to Know About Breast Implants](https://www.fda.gov/consumers/consumer-updates/5-things-know-about-breast-implants) (2023); [ACR Appropriateness Criteria® Breast Implant Evaluation: Update 2025](https://doi.org/10.1016/j.jacr.2026.01.013) (2026)
- <sub>`plasti-003`, checked by an AI acting as a specialist</sub>

**Take a patient back tonight for a swollen, painful breast after implant surgery?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* return to surgery now / urgent ultrasound if stable and unclear / watch a small stable bruise with repeat checks
- *It depends on:* hours since surgery, size difference, tight or bruised skin, blood pressure and hemoglobin, blood thinner, fever
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-073`, checked by an AI acting as a specialist</sub>

**Who must be contacted first after a breast implant recall or safety notice?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Call those with symptoms this week / Letter to all with the model / Trace missing records first
- *It depends on:* implant model and date, still in place, new swelling or lump, last contact, records complete, pregnancy or moved address
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: breast implant safety
- <sub>`plasti-302`, draft</sub>

</details>

<details>
<summary><b>Breast reconstruction</b> (20)</summary>

**Test for nasal staph and clear it before implant breast reconstruction?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* test and treat carriers / treat everyone without testing / skin wash and standard antibiotic alone
- *It depends on:* past staph infection, recent hospital stay, implant or mesh planned, past radiation, days until surgery, local infection rate
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SHEA/IDSA/APIC: surgical site infection prevention
- <sub>`plasti-262`, draft</sub>

**Order a CT angiogram before belly tissue breast reconstruction?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* CT angiogram / MR angiogram / handheld Doppler alone
- *It depends on:* past belly surgery or liposuction, one or both breasts, kidney function, contrast allergy, body size, surgeon's use of handheld Doppler
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: imaging before belly flap breast reconstruction
- <sub>`plasti-074`, checked by an AI acting as a specialist</sub>

**Offer breast reconstruction now to a patient who smokes, is heavy or has diabetes?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* mastectomy now and reconstruct after risks improve / reconstruct now with clear consent / lower-risk staged plan / aesthetic flat closure
- *It depends on:* nicotine use, body mass index, blood sugar control, cancer urgency, combined number of risks, implant or flap plan
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* Ontario Health: postmastectomy breast reconstruction; ACS: surgical risk calculator
- *Documents:* [Postmastectomy Breast Reconstruction in Patients with Non-Metastatic Breast Cancer: An Ontario…](https://doi.org/10.3390/curroncol32060357) (2025)
- <sub>`plasti-075`, checked by an AI acting as a specialist</sub>

**Avoid an implant when the predicted chance of losing it is high?**

- *When:* Risk and prognosis · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* lower the risks first, then implant / own tissue flap / implant with clear consent / aesthetic flat closure
- *It depends on:* body mass index, smoking, past or planned radiation, planned implant position, diabetes, own tissue available, patient wish
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* Ontario Health: postmastectomy breast reconstruction
- *Documents:* [Risk Prediction of Implant Loss following Implant-Based Breast Reconstruction: A…](https://doi.org/10.1097/PRS.0000000000011929) (2025); [Artificial Intelligence Risk Prediction Tools for Alloplastic Breast Reconstruction](https://doi.org/10.1097/PRS.0000000000012124) (2025)
- <sub>`plasti-254`, draft</sub>

**Is clot risk high enough to continue preventive shots at home after belly flap breast surgery?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* stop at discharge / short course at home / extended course at home
- *It depends on:* Caprini clot risk score, past clot or clotting disorder, tamoxifen use, body mass index, bleeding since surgery, walking ability
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ASPS: preventing venous thromboembolism
- *Documents:* [Applying the 2005 Caprini Score to Plastic Surgery Patients: A Quality Improvement Project](https://doi.org/10.1097/SAP.0000000000003484) (2023)
- <sub>`plasti-255`, draft</sub>

**Keep the nipple or remove it when a mastectomy with reconstruction is planned?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* keep nipple and sample tissue beneath it / reduce or lift the breast first, then keep nipple / remove nipple and rebuild or tattoo later
- *It depends on:* nipple discharge or retraction, tumor to nipple distance on imaging, inflammatory cancer, breast size and droop, smoking or past radiation, patient wish
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Ontario Health: postmastectomy breast reconstruction; NCCN: breast cancer
- *Documents:* [Postmastectomy Breast Reconstruction in Patients with Non-Metastatic Breast Cancer: An Ontario…](https://doi.org/10.3390/curroncol32060357) (2025)
- <sub>`plasti-076`, checked by an AI acting as a specialist</sub>

**Pause tamoxifen before a free flap breast reconstruction?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* keep taking it / short pause agreed with oncology / change to another hormone drug / delay elective surgery
- *It depends on:* cancer recurrence risk, past clot, clotting disorder, free flap or implant, planned time off the drug, menopause status
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: tamoxifen label; US expert consensus: anticancer drugs and breast reconstruction
- *Documents:* [Anticancer Agents and Their Impact on Breast Reconstruction: A Guide for Plastic Surgeons…](https://doi.org/10.1097/prs.0000000000012325) (2026)
- <sub>`plasti-077`, checked by an AI acting as a specialist</sub>

**Place the final implant at mastectomy, or an expander first?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* expander then implant / final implant in the same operation / delay until the skin has healed / own tissue flap instead
- *It depends on:* skin flap thickness and blood flow, wanted size compared with current size, smoking or diabetes, planned radiation, breast droop, wish for fewer operations
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASPS: implant breast reconstruction
- <sub>`plasti-078`, checked by an AI acting as a specialist</sub>

**Put the breast implant above or under the chest muscle?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* above the muscle / under the muscle / delay above-muscle placement until skin recovers / own tissue flap if skin is poor
- *It depends on:* skin flap thickness and blood flow, smoking, planned or past radiation, athletic or manual work, chest muscle pain, mesh use
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Ontario Health: postmastectomy breast reconstruction
- *Documents:* [Postmastectomy Breast Reconstruction in Patients with Non-Metastatic Breast Cancer: An Ontario…](https://doi.org/10.3390/curroncol32060357) (2025)
- <sub>`plasti-079`, checked by an AI acting as a specialist</sub>

**Reconstruct at the time of mastectomy, later, or stay flat?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* immediate / delayed / expander now and final surgery later / aesthetic flat closure
- *It depends on:* planned radiation, smoking, diabetes and body weight, tumor stage, wish for flat closure, recovery time
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: breast cancer; ASTRO/ASCO/SSO: postmastectomy radiation
- *Documents:* [Postmastectomy Breast Reconstruction in Patients with Non-Metastatic Breast Cancer: An Ontario…](https://doi.org/10.3390/curroncol32060357) (2025); [Postmastectomy Radiation Therapy: An ASTRO/ASCO/SSO Clinical Practice Guideline](https://doi.org/10.1016/j.prro.2025.05.001) (2025)
- <sub>`plasti-004`, checked by an AI acting as a specialist</sub>

**Support a breast implant with skin-derived or synthetic mesh, or use none?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* human skin-derived mesh / absorbable synthetic mesh / no mesh
- *It depends on:* skin flap blood flow, implant above or under muscle, infection risk from smoking or diabetes, planned radiation, product history, consent to unapproved use
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: mesh in breast reconstruction; Ontario Health: postmastectomy breast reconstruction
- *Documents:* [Postmastectomy Breast Reconstruction in Patients with Non-Metastatic Breast Cancer: An Ontario…](https://doi.org/10.3390/curroncol32060357) (2025); [Acellular Dermal Matrix (ADM) Products Used in Implant-Based Breast Reconstruction Differ in…](https://cacmap.fda.gov/medical-devices/safety-communications/acellular-dermal-matrix-adm-products-used-implant-based-breast-reconstruction-differ-complication) (2021)
- <sub>`plasti-080`, checked by an AI acting as a specialist</sub>

**Use an implant or the patient's own tissue after chest radiation?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* own tissue flap / implant with counselling / implant plus back muscle flap / stay flat or use an external prosthesis
- *It depends on:* radiated skin quality, donor tissue, prior abdominal surgery, clotting risk, smoking, willingness for long surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASPS: autologous breast reconstruction; Ontario Health: postmastectomy breast reconstruction
- *Documents:* [Postmastectomy Breast Reconstruction in Patients with Non-Metastatic Breast Cancer: An Ontario…](https://doi.org/10.3390/curroncol32060357) (2025)
- <sub>`plasti-005`, checked by an AI acting as a specialist</sub>

**Continue antibiotics while drains stay in after breast reconstruction?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* stop within a day of surgery / short course after discharge for high risk / continue until drains are out
- *It depends on:* implant or expander used, mesh used, past radiation, body size and diabetes, resistant germ carriage, allergy or gut infection history
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASPS: implant breast reconstruction; CDC: surgical site infection prevention
- <sub>`plasti-081`, checked by an AI acting as a specialist</sub>

**Do the next reconstruction operation within months of chest radiation, or wait longer?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* wait until skin has softened / operate at the planned minimum interval / fat graft the skin first / operate early only for a threatened expander
- *It depends on:* months since radiation ended, skin tightness and redness, flap or implant exchange, expander pain or thinning skin, cancer treatment still running, smoking
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Ontario Health: postmastectomy breast reconstruction
- *Documents:* [Postmastectomy Breast Reconstruction in Patients with Non-Metastatic Breast Cancer: An Ontario…](https://doi.org/10.3390/curroncol32060357) (2025)
- <sub>`plasti-082`, checked by an AI acting as a specialist</sub>

**Finish the reconstruction today when mastectomy skin looks short of blood in the operating room?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* stop, close and return later / trim poor skin and use an underfilled expander / bring in own tissue / go ahead if perfusion is good
- *It depends on:* skin color and bleeding edges, dye perfusion scan, flap thickness, smoking, past radiation, implant or own tissue
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Ontario Health: postmastectomy breast reconstruction
- *Documents:* [Postmastectomy Breast Reconstruction in Patients with Non-Metastatic Breast Cancer: An Ontario…](https://doi.org/10.3390/curroncol32060357) (2025)
- <sub>`plasti-083`, checked by an AI acting as a specialist</sub>

**Radiate the breast expander, or swap in the final implant before radiation?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* radiate expander and swap months later / swap before radiation if treatment is not delayed / remove expander and plan a later flap
- *It depends on:* need for radiation confirmed, time left before radiation must start, chemotherapy plan, skin healing, expander metal port, own tissue available
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASPS: implant breast reconstruction; ASTRO/ASCO/SSO: postmastectomy radiation
- *Documents:* [Postmastectomy Breast Reconstruction in Patients with Non-Metastatic Breast Cancer: An Ontario…](https://doi.org/10.3390/curroncol32060357) (2025); [Postmastectomy Radiation Therapy: An ASTRO/ASCO/SSO Clinical Practice Guideline](https://doi.org/10.1016/j.prro.2025.05.001) (2025)
- <sub>`plasti-084`, checked by an AI acting as a specialist</sub>

**Operate on dark mastectomy skin over an implant, or watch it?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* dressings or nitroglycerin ointment with close checks / take fluid out of the expander / cut out and close early / remove the implant
- *It depends on:* days since surgery, full or partial depth, size of dark area, implant or flap beneath, redness or drainage, chemotherapy or radiation date
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-085`, checked by an AI acting as a specialist</sub>

**Save or remove a breast expander with spreading redness?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* oral antibiotics with next-day review if mild / IV antibiotics and drain / wash out and exchange device / remove device
- *It depends on:* fever and white cell count, fluid on ultrasound, wound opening, organism, radiation, response to antibiotics
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-006`, checked by an AI acting as a specialist</sub>

**Which step for a tight, painful implant after chest radiation?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* watch with therapy / release or remove capsule and change implant with fat grafting / change to own tissue flap / remove and stay flat
- *It depends on:* tightness grade, pain, skin quality, own tissue available, cancer recurrence excluded, smoking and fitness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASPS: implant breast reconstruction
- <sub>`plasti-086`, checked by an AI acting as a specialist</sub>

**Send a patient home the same day after mastectomy with implant or expander reconstruction?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* overnight stay / same-day discharge / same-day discharge with next-day nurse call
- *It depends on:* pain and nausea control, drain care teaching, home support, sleep apnea, bleeding concern, travel distance
- *AI:* ● recommends. Today: early research
- *Guidance to check:* American Society of Breast Surgeons: home recovery after mastectomy
- <sub>`plasti-054`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Breast reduction</b> (7)</summary>

**Order a mammogram before breast reduction when no screening is due?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* no extra imaging / screening mammogram if due by age or risk / diagnostic imaging for a finding
- *It depends on:* age, last mammogram, new lump or discharge, family history or gene variant, past chest radiation, breast density
- *AI:* ● recommends. Today: early research
- *Guidance to check:* USPSTF: breast cancer screening; ACR: breast cancer screening
- *Documents:* [Screening for Breast Cancer: US Preventive Services Task Force Recommendation Statement](https://doi.org/10.1001/jama.2024.5534) (2024); [ACR Appropriateness Criteria® Female Breast Cancer Screening: 2025 Update](https://doi.org/10.1016/j.jacr.2025.08.044) (2025)
- <sub>`plasti-087`, checked by an AI acting as a specialist</sub>

**Move the nipple as a free graft in a very large breast reduction?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* keep nipple on its blood supply / free nipple graft / smaller reduction or two stages
- *It depends on:* nipple to fold distance, planned tissue removed, smoking or diabetes, past breast surgery or radiation, wish for feeding and feeling, bleeding seen at nipple
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASPS: reduction mammaplasty
- *Documents:* [American Society of Plastic Surgeons Evidence-Based Clinical Practice Guideline Revision:…](https://doi.org/10.1097/prs.0000000000008860) (2022)
- <sub>`plasti-088`, checked by an AI acting as a specialist</sub>

**Offer breast reduction to a teenager now, or wait?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* surgery now with patient and parent consent / wait and recheck growth / support bra and weight care / counselling first
- *It depends on:* breast size stable for months, age at first period, pain and skin rash, weight change, distress and sport limits, future breastfeeding wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASPS: reduction mammaplasty
- <sub>`plasti-089`, checked by an AI acting as a specialist</sub>

**Offer breast reduction without a set tissue weight or prior physical therapy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* book surgery / optimize risks first / supportive bra and therapy if preferred
- *It depends on:* neck back or shoulder pain, skin rash, body size, smoking and diabetes, age or future breastfeeding, insurer rule
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASPS: reduction mammaplasty
- *Documents:* [American Society of Plastic Surgeons Evidence-Based Clinical Practice Guideline Revision:…](https://doi.org/10.1097/prs.0000000000008860) (2022)
- <sub>`plasti-007`, checked by an AI acting as a specialist</sub>

**Operate on male breast growth, or look for a cause and wait?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* stop the cause and watch / image or biopsy a suspicious lump / short drug trial for early pain / surgery for long-standing tissue
- *It depends on:* age and duration, hard or one-sided lump, drugs steroids or cannabis, testis exam and hormone tests, pain or distress, body weight
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASPS: gynecomastia; ACR: male breast symptoms
- *Documents:* [Management of gynecomastia in adolescence and adults: the clinical practice guidelines from…](https://doi.org/10.1007/s40618-026-02915-2) (2026)
- <sub>`plasti-090`, checked by an AI acting as a specialist</sub>

**Which next step when breast reduction tissue shows unexpected cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* breast imaging and tumor board first / remove more tissue plus radiation / mastectomy / node testing with either surgery
- *It depends on:* invasive or in-place cancer, tissue marked by side and site, edge status, receptor results, MRI and mammogram findings, gene risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: breast cancer
- <sub>`plasti-091`, checked by an AI acting as a specialist</sub>

**Which rescue when the nipple turns blue during or soon after breast reduction?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* release stitches and recheck in minutes / return to surgery for blood or twisted stalk / convert to free nipple graft / ointment and hourly checks if only partly affected
- *It depends on:* minutes to hours since change, color and refill, blood collecting, stitches too tight, tissue stalk length, smoking
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-092`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Burn dressing change</b> (3)</summary>

**Do today's burn dressing change in bed, in the wash room or under anesthesia?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* At the bedside / In the wash room with strong pain relief / Under anesthesia in the operating room
- *It depends on:* burn size and site, pain at the last change, age, oxygen and blood pressure support, staff and room free, close look needed
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* American Burn Association: pain care in burns
- <sub>`plasti-283`, draft</sub>

**Whose dressing change goes first on the burn ward this morning?**

- *When:* Dose and deliver · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Before rounds or surgery first / Going home today first / Patients with resistant germs last
- *It depends on:* surgery or doctor's wound look today, soaked or smelly dressing, resistant germs, going home today, pain drug timing, staff needed
- *AI:* ■ acts. Today: human judgment
- *Guidance to check:* Local policy
- <sub>`plasti-285`, draft</sub>

**Pause this dressing change because pain or distress is too high?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Pause, give more pain relief, then go on / Cover quickly and finish later under anesthesia / Carry on with distraction
- *It depends on:* pain score and movement, sedation level and breathing, part already uncovered, drugs given and timing, child or adult
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* American Burn Association: pain care in burns
- <sub>`plasti-284`, draft</sub>

</details>

<details>
<summary><b>Burn infection</b> (12)</summary>

**Give preventive antibiotics when dead burn tissue is removed in surgery?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* no antibiotic / single dose around surgery / short course aimed at known germs
- *It depends on:* burn size, days since burn, known germs on the wound, graft or donor skin used, implant or central line, drug allergy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-093`, checked by an AI acting as a specialist</sub>

**Treat new punched-out sores in a healing burn or donor site as herpes?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* start antiviral and send swab / swab and await result if well / antiviral plus antibiotic when both are likely
- *It depends on:* clustered small sores, fever, face burn, swab result, liver or lung involvement, bacterial infection signs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-094`, checked by an AI acting as a specialist</sub>

**Treat a burn wound swab that grows bacteria when the wound looks clean?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* no antibiotic and keep watching / change the topical dressing / tissue biopsy for culture / antibiotic for a germ that threatens the graft
- *It depends on:* germ found, redness pain or graft loss, fever or organ trouble, graft surgery date, burn size, weak immunity
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ABA: burn sepsis and infection definitions
- <sub>`plasti-261`, draft</sub>

**Is redness around a fresh burn normal healing, or a spreading skin infection?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Mark the edge and recheck tomorrow / Treat as infection today / Change the dressing product
- *It depends on:* days since burn, width and speed of spread, warmth and pain, fever, dressing allergy, marked edge yesterday
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-288`, draft</sub>

**What to do when a burn wound biopsy shows invasive mold?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* urgent wide removal plus body-wide antifungal / limited removal, antifungal and early second look / amputation plus antifungal / comfort-focused care
- *It depends on:* depth of invasion, black or spreading edge, burn size, mold type, liver and kidney function, sepsis
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: aspergillosis; DoD Joint Trauma System: invasive fungal infection in war wounds
- <sub>`plasti-095`, checked by an AI acting as a specialist</sub>

**Which first antibiotics for a septic burn patient colonized with resistant bacteria?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* broad drug aimed at known germs / add a second drug until results return / newer resistant-germ drug with specialist advice
- *It depends on:* recent culture results, unit resistance pattern, kidney function, shock, source in blood lung or wound, past antibiotics
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: antimicrobial-resistant gram-negative infections
- *Documents:* [Infectious Diseases Society of America 2026 Guidance on the Treatment of…](https://doi.org/10.1093/cid/ciag481) (2026)
- <sub>`plasti-096`, checked by an AI acting as a specialist</sub>

**Adjust antibiotic doses by blood level in a patient with a large burn?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* standard dose / higher or longer infusion with level checks / level-guided dose change with a pharmacist
- *It depends on:* kidney clearance trend, burn size, drug type, days since burn, resistant germ, kidney replacement
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-097`, checked by an AI acting as a specialist</sub>

**Change central lines on a schedule, or only when needed, in a large burn?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* change only for suspected infection or malfunction / scheduled change to a new site / remove and use arm vein access
- *It depends on:* days in place, line through or near burned skin, fever or positive culture, sites left, need for the line
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: catheter-related infection prevention
- <sub>`plasti-098`, checked by an AI acting as a specialist</sub>

**Start antibiotics for fever and a fast heart rate in a patient with a large burn?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* culture and start / culture and watch closely / culture, excise suspect wound and start
- *It depends on:* temperature trend, new organ failure or confusion, platelet count, new feeding intolerance or insulin need, wound change, culture results
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ABA: burn sepsis and infection definitions
- <sub>`plasti-008`, checked by an AI acting as a specialist</sub>

**Take a burn wound back for excision when it changes color or smells?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* change topical drug and recheck next day / biopsy then decide / urgent excision plus body-wide antibiotic or antifungal
- *It depends on:* dark or green patches, graft loss, tissue biopsy result, sepsis signs, fungal risk, days since burn
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ABA: burn sepsis and infection definitions
- <sub>`plasti-009`, checked by an AI acting as a specialist</sub>

**Stop antibiotics for an improving burn infection after a set course, or continue?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* stop and watch / narrow the drug and set a stop date / continue and search for a hidden source
- *It depends on:* days treated, source removed or grafted, fever and organ function trend, culture and blood results, resistant germ, open wound left
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-263`, draft</sub>

**Which burn patients get the single rooms when there are too few?**

- *When:* Monitor · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Resistant germ carriers first / Largest open burns first / Group patients with the same germ
- *It depends on:* resistant germs carried, size of open wound, loose stool, diaper age, days to next surgery, end-of-life care
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: isolation precautions
- <sub>`plasti-289`, draft</sub>

</details>

<details>
<summary><b>Burn operating list</b> (2)</summary>

**Which burned patient gets today's operating slot first?**

- *When:* Choose treatment · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Infected or unstable wound first / Largest open burn first / Small hand or face graft that fits the time
- *It depends on:* days since burn, burn size still open, infection signs, fitness today, skin or blood supply ready, hand or face involved
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-277`, draft</sub>

**Stop this burn operation early, or finish the planned area?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop, cover and return in days / Warm and transfuse, then continue / Finish only the area already cut
- *It depends on:* body temperature trend, blood lost and given, drug support for blood pressure, acid level, hours in surgery, area left
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-280`, draft</sub>

</details>

<details>
<summary><b>Burn recovery</b> (8)</summary>

**Biopsy a sore that will not heal in an old burn scar?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* biopsy several sites now / treat pressure or infection and recheck in weeks / remove the whole ulcer for diagnosis
- *It depends on:* years since burn, weeks open, raised or rolled edge, repeated injury, smell or bleeding, swollen nodes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-099`, checked by an AI acting as a specialist</sub>

**Which next treatment when healed-burn itch still disturbs sleep despite moisturizer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* antihistamine / gabapentin or pregabalin / laser or massage for thick scar / combined treatment
- *It depends on:* sleep loss, kidney function, age, drowsiness or opioid use, skin breakdown, scar thickness
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-100`, checked by an AI acting as a specialist</sub>

**Clear a burn survivor to return to hot or heavy work?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* full return / graded return with cooling and breaks / heat or work testing first / different job
- *It depends on:* grafted body area, heat symptoms with exercise, hand strength, open wounds, protective clothing needs, sleep and stress symptoms
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-101`, checked by an AI acting as a specialist</sub>

**Discharge a burn inpatient home, or to inpatient rehabilitation?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* home with clinic and outpatient therapy / inpatient rehabilitation / skilled nursing facility / stay in burn unit
- *It depends on:* open wound area, dressing ability at home, pain controlled on oral drugs, walking and hand function, nutrition intake, housing and support
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CMS: inpatient rehabilitation coverage
- <sub>`plasti-055`, checked by an AI acting as a specialist</sub>

**Refer a burn survivor for trauma-focused therapy at the first clinic visit?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* refer now / repeat the screen within weeks / same-day psychiatric review
- *It depends on:* nightmares and avoidance, screening score, suicidal thoughts, past mental illness, return to work or school, pain and itch
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* VA/DoD: posttraumatic stress disorder
- *Documents:* [The Management of Posttraumatic Stress Disorder and Acute Stress Disorder: Synopsis of the…](https://doi.org/10.7326/m23-2757) (2024)
- <sub>`plasti-010`, checked by an AI acting as a specialist</sub>

**Taper opioids at discharge after a large burn, or continue them?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* taper before discharge / taper after discharge with weekly review / change to buprenorphine / continue until the next surgery
- *It depends on:* days on opioids and current dose, next surgery or dressing pain, past opioid use disorder, nerve pain, sleep apnea or sedatives, clinic access
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: opioid prescribing for pain
- *Documents:* [CDC Clinical Practice Guideline for Prescribing Opioids for Pain - United States, 2022](https://doi.org/10.15585/mmwr.rr7103a1) (2022)
- <sub>`plasti-102`, checked by an AI acting as a specialist</sub>

**Restart home oxygen after a person is burned while smoking on it?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* retest need before restarting / restart with fire-stop device and smoking treatment / supervised place to live with oxygen / stop home oxygen
- *It depends on:* current oxygen level at rest, still smoking, dementia or alcohol use, others living in the home, fire-stop device, patient wishes
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ATS: home oxygen for chronic lung disease
- <sub>`plasti-271`, draft</sub>

**Send a burned child back to school now, or prepare the class and staff first?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Return now with a care plan / Staff or class visit first / Start with half days
- *It depends on:* visible scars or garments, child's own wish, dressing needs in school hours, sun and heat limits, sleep and mood
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* Local policy
- <sub>`plasti-295`, draft</sub>

</details>

<details>
<summary><b>Burn referrals by photo</b> (1)</summary>

**Which burn photo referral should the burn center answer first?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Phone back within minutes / Answer today with a plan / Ask for better photos or a video look
- *It depends on:* burn size and site, child or older adult, smoke exposure, time since injury, fluids started, photo quality
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* American Burn Association: burn referral
- <sub>`plasti-276`, draft</sub>

</details>

<details>
<summary><b>Burn scar and keloid</b> (8)</summary>

**Start pressure garments and silicone before a scar thickens when a burn healed slowly?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* pressure garment plus silicone now / silicone and massage alone / watch and start at the first thickening
- *It depends on:* weeks taken to heal, grafted or not, burn depth and site, age, past thick scars or skin tone, ability to wear garments
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-257`, draft</sub>

**Go ahead with optional surgery or a piercing in a person who forms keloids?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* avoid the procedure / go ahead with steroid injections planned / go ahead with early radiation planned in adults / go ahead and watch closely
- *It depends on:* past keloid sites and number, planned body site, family history, age, reason for the procedure, access to follow-up treatment
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-258`, draft</sub>

**Add laser treatment to a thick burn scar early, or wait a year?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* silicone, pressure and massage alone / vascular laser for red scar / fractional laser with steroid / surgical release
- *It depends on:* months since healing, redness or thickness, itch and pain, joint tightness, skin tone, open areas
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-103`, checked by an AI acting as a specialist</sub>

**Cut out a keloid that came back, or keep injecting it?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* repeat steroid injection plus silicone / steroid plus fluorouracil injection / excision plus injections or short-course radiation / leave alone
- *It depends on:* prior treatments, site, size, skin tone, radiation suitability, pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: triamcinolone injection label
- <sub>`plasti-012`, checked by an AI acting as a specialist</sub>

**Release a tight burn scar now or wait for it to soften?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* keep splinting and therapy / laser treatment first / surgical release now
- *It depends on:* joint or eyelid movement lost, eye exposure, scar age, child growth, therapy progress, skin available
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- *Also faced in:* [Rehabilitation medicine](rehabilitation-medicine.md)
- <sub>`plasti-011`, checked by an AI acting as a specialist</sub>

**Which keloid treatment during pregnancy or in a young child?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* silicone and pressure only / limited steroid injections / no treatment now and review after birth or in months
- *It depends on:* weeks of pregnancy or age, growth rate, pain or itch, body site, past treatments, needle tolerance
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-104`, checked by an AI acting as a specialist</sub>

**Which plan for an ear keloid that has never been treated?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* steroid injections plus pressure earring / removal plus injections / removal plus radiation in adults / no treatment
- *It depends on:* size and stalk, earlobe or upper ear, itch or pain, age and pregnancy, ability to attend repeat visits, piercing plans
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: triamcinolone injection label
- <sub>`plasti-105`, checked by an AI acting as a specialist</sub>

**Which skin cover after releasing a tight neck or armpit burn scar?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* local skin flap / thick or full skin graft / dermal template then graft / expanded or free flap
- *It depends on:* size of gap, healthy skin nearby, prior surgery, child growth, ability to splint, smoking and fitness for long surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-106`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Burn wound</b> (18)</summary>

**Send a patient with a small burn home, or admit for pain control and dressings?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* home with clinic review / short admission / home nursing with photo checks
- *It depends on:* pain during dressing change, hand or face burn, burn depth, home help, travel distance, safety at home
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ABA: burn center referral
- *Documents:* [Guidelines for Burn Patient Referral](https://ameriburn.org/burnreferral) (2025)
- <sub>`plasti-013`, checked by an AI acting as a specialist</sub>

**Treat this burn as deep and unlikely to heal within three weeks on its own?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* plan early excision / dress and re-examine in 48 to 72 hours / treat with dressings alone
- *It depends on:* imaging result, body site, thermal or other cause, hours since burn, color and blanching, pain
- *AI:* ● recommends. Today: authorized product, such as DeepView AI System
- *Guidance to check:* ABA: advanced burn life support
- *Documents:* [Q2 2026 AI/ML FDA Clearances and De Novos](https://innolitics.com/articles/q-ai-ml-fda-clearances-and-de-novos/) (2026)
- *Also faced in:* [Dermatology](dermatology.md), [General surgery and trauma](general-surgery-and-trauma.md)
- <sub>`plasti-014`, checked by an AI acting as a specialist</sub>

**Scan the burn's blood flow for depth, or look again in two days?**

- *When:* Diagnose · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Scan today / Look again in two days / Decide on surgery by eye now
- *It depends on:* days since burn, mixed or patchy depth, body site, scanner on hand, age, would surgery be moved earlier
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* Local policy
- <sub>`plasti-287`, draft</sub>

**Send a person with diabetes and a small foot burn to a burn center?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* burn center or foot team this week with blood flow tests / admit now / home dressings with offloading and early recheck
- *It depends on:* numbness and foot pulses, burn depth, infection or bone exposure, A1c, ability to stay off the foot, prior ulcer
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ABA: burn center referral
- *Documents:* [Guidelines for Burn Patient Referral](https://ameriburn.org/burnreferral) (2025)
- <sub>`plasti-107`, checked by an AI acting as a specialist</sub>

**Avoid a skin graft on a deep partial burn by using a skin cell product?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* donated-cell sheet in adults / sprayed own skin cells in adults / thin skin graft / dressings and recheck
- *It depends on:* true depth after debridement, wound size, adult or child, infection, allergy to product materials, access and cost
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: StrataGraft label; FDA: RECELL System
- *Documents:* [RECELL approval summary, PMA BP170122/575](https://fda.gov/media/175574/download) (2023); [Mallinckrodt Receives FDA Label Update for StrataGraft Xenotransplantation Requirements](https://dermatologytimes.com/view/mallinckrodt-receives-fda-label-update-for-stratagraft-xenotransplantation-requirements)
- <sub>`plasti-108`, checked by an AI acting as a specialist</sub>

**Cut away a large deep burn in the first days, or stage it later?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* near-total removal within days / staged removal every few days / wait until stable
- *It depends on:* burn size and depth, shock resolved, smoke injury, age and frailty, blood supply and donor skin, days since burn
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ABA: surgical management of the burn wound
- <sub>`plasti-109`, checked by an AI acting as a specialist</sub>

**Graft a deep face burn early, or wait for it to declare itself?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* dress and re-examine for up to two or three weeks / early removal by facial area and thick sheet graft / protect eyes and release lids first
- *It depends on:* depth on repeated exams, eyelid or lip exposure, days since burn, age, donor skin color match, infection
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-110`, checked by an AI acting as a specialist</sub>

**Graft a hand burn of uncertain depth this week, or splint, exercise and wait?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* splint, therapy and recheck within days / enzyme or surgical removal then reassess depth / early sheet graft
- *It depends on:* depth on exam or blood flow scan, back of hand or palm, finger movement, days since burn, work needs, ability to do therapy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-111`, checked by an AI acting as a specialist</sub>

**Operate on a deep genital burn, or manage it with dressings?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* dressings and watch for separation / urinary catheter plus dressings / early removal and graft / divert stool for deep anal burns
- *It depends on:* depth, trapped or swollen foreskin, urine flow, stool soiling, infection, days since burn
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-112`, checked by an AI acting as a specialist</sub>

**Remove a burn blister, or leave it whole?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* leave whole and cover / drain and leave the roof / remove the roof and dress
- *It depends on:* blister size and tension, palm or sole, already torn, cloudy fluid, need to judge depth, ability to protect it
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-113`, checked by an AI acting as a specialist</sub>

**Remove dead burn tissue with an enzyme or with surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* surgical excision and graft / enzyme debridement then graft what will not heal / dressings and later review
- *It depends on:* burn depth, cause of burn, face genital or diabetic foot site, burn size, age, bleeding risk or pineapple or papaya allergy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: NexoBrid label
- *Documents:* [FDA approves pediatric indication for NexoBrid for treatment of thermal burns](https://www.healio.com/news/dermatology/20240820/fda-approves-pediatric-indication-for-nexobrid-for-treatment-of-thermal-burns) (2024)
- <sub>`plasti-015`, checked by an AI acting as a specialist</sub>

**Use a whole sheet or a meshed skin graft after removing a burn?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* sheet graft / narrowly meshed graft / widely meshed graft with an overlay or cell spray / temporary donor skin or dermal template, own skin graft later
- *It depends on:* body site, area to cover, donor skin left, bleeding in the bed, infection, wound over a joint
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ABA: surgical management of the burn wound
- <sub>`plasti-114`, checked by an AI acting as a specialist</sub>

**Which cover for a large excised burn when healthy donor skin is scarce?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* widely meshed graft plus donor skin overlay / sprayed skin cells plus meshed graft / dermal template then thin graft or lab-grown skin / temporary donor skin
- *It depends on:* donor skin left, burn size and depth, body site, infection, patient fitness, product access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: RECELL System; FDA: Epicel
- *Documents:* [RECELL approval summary, PMA BP170122/575](https://fda.gov/media/175574/download) (2023); [Annual Safety Update for the Pediatric Advisory Committee (PAC), Epicel (cultured epidermal…](https://fda.gov/media/178539/download)
- <sub>`plasti-016`, checked by an AI acting as a specialist</sub>

**Which blood-saving plan for a large burn removal operation?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* tourniquet and diluted epinephrine alone / add tranexamic acid / add clotting tests to guide products / split into smaller operations
- *It depends on:* burn area to remove, hours since burn, hemoglobin and clotting tests, clot history, kidney function or seizures, body site
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ABA: blood transfusion in burn care
- *Documents:* [American Burn Association Clinical Practice Guideline on Blood Product Transfusion in Burn Care](https://doi.org/10.1093/jbcr/iraf021) (2025)
- <sub>`plasti-115`, checked by an AI acting as a specialist</sub>

**Which dressing for a clean partial-thickness burn: long-wearing silver or daily cream?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* long-wearing silver or foam dressing / daily antimicrobial cream / antibiotic ointment with nonstick gauze / temporary skin substitute
- *It depends on:* burn depth and drainage, days since burn, infection signs, pain with changes, home help and travel, silver or sulfa allergy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-116`, checked by an AI acting as a specialist</sub>

**Graft again, or dress and wait, when part of a skin graft fails?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* dressings and let it close / treat infection then regraft / regraft now / temporary donor skin or vacuum dressing first
- *It depends on:* percent lost, cause such as blood, infection or movement, exposed tendon or bone, nutrition, donor skin left, joint or face site
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-117`, checked by an AI acting as a specialist</sub>

**Open this long-wearing burn dressing today, or leave it sealed to the planned day?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Open and inspect today / Lift one edge to look / Leave it sealed
- *It depends on:* days in place, leakage or smell, fever, new pain or redness, burn depth, product used
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-286`, draft</sub>

**Follow a small burn by photo visits, or in clinic?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* photo or video visits / clinic within days / photo visits with one clinic check at two weeks
- *It depends on:* burn depth and site, age, photo quality and internet access, home dressing help, travel distance, infection or pain signs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* American Telemedicine Association: teleburn
- *Documents:* [A Comparison of Teleburn to In-Person Consultation of Pediatric Patients in a Children's…](https://doi.org/10.1093/jbcr/irae011) (2024)
- <sub>`plasti-269`, draft</sub>

</details>

<details>
<summary><b>Burned child</b> (7)</summary>

**Report this toddler's scald as possible abuse?**

- *When:* Triage · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* report and admit for safety / full child protection team review first today / document as accident and follow up
- *It depends on:* burn pattern and edges, story that fits or not, developmental stage, delay seeking care, other injuries, prior concerns
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AAP: child physical abuse evaluation
- *Documents:* [The evaluation of suspected child physical abuse](https://doi.org/10.1542/peds.2015-0356) (2015)
- <sub>`plasti-017`, checked by an AI acting as a specialist</sub>

**Send an infant with a small scald home, or admit?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* home with recheck in two to three days / admit for fluids and pain control / admit for a safety review / transfer to a burn center
- *It depends on:* burn size and depth, feeding and wet diapers, pain control, face hand or genital site, story that fits, clinic visit within days
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ABA: burn center referral; AAP: child physical abuse evaluation
- *Documents:* [Guidelines for Burn Patient Referral](https://ameriburn.org/burnreferral) (2025)
- <sub>`plasti-118`, checked by an AI acting as a specialist</sub>

**Treat a feverish child with a small burn as toxic shock?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* treat now with fluids and antibiotics / admit and repeat checks within hours / swab, change dressing and observe in hospital
- *It depends on:* days since burn, rash, diarrhea or vomiting, blood pressure, sodium and platelet count, wound look
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: toxic shock syndrome
- <sub>`plasti-018`, checked by an AI acting as a specialist</sub>

**Graft a toddler's deep palm burn early, or splint and wait?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* dressings, splint and review for two to three weeks / early graft / later release if the palm tightens
- *It depends on:* depth on repeated exams, days since burn, finger curling, therapy and splint tolerance, family travel, whether the injury story fits
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-119`, checked by an AI acting as a specialist</sub>

**Add sugar-containing maintenance fluid to burn resuscitation in a small child?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* add sugar-containing maintenance fluid / resuscitation fluid alone with glucose checks / start tube feeding and reduce fluid
- *It depends on:* weight and age, blood glucose, burn size, feeding tolerance, sodium level, urine output
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ABA: advanced burn life support
- <sub>`plasti-120`, checked by an AI acting as a specialist</sub>

**Which pain and sedation plan for a child's burn dressing change?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* oral or nasal pain drug plus distraction / procedural sedation / general anesthesia / long-wearing dressing to avoid changes
- *It depends on:* age and weight, dressing size, fear and past experience, airway or lung problem, food in the last hours, trained staff present
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: pediatric procedural sedation
- *Documents:* [Guidelines for Monitoring and Management of Pediatric Patients Before, During, and After…](https://doi.org/10.1542/peds.2019-1000) (2019)
- <sub>`plasti-121`, checked by an AI acting as a specialist</sub>

**Review a burned child regularly until growth ends, or discharge once healed?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* regular review through growth / discharge with open return / local therapist review with photo checks
- *It depends on:* burn over a joint hand breast or face, grafted area, growth left, scar tightness, school and mood problems, travel distance
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-270`, draft</sub>

</details>

<details>
<summary><b>Burned eyelids and eyes</b> (1)</summary>

**Call the eye doctor now for a burned face, or after the swelling goes down?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Eye doctor within hours / Eye stain test by the burn team now, then decide / Eye doctor visit tomorrow
- *It depends on:* eyelids still open, vision, chemical or flash injury, singed lashes, contact lenses in, breathing tube in place
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* American Academy of Ophthalmology: chemical and heat injury of the eye
- <sub>`plasti-291`, draft</sub>

</details>

<details>
<summary><b>Carpal tunnel syndrome</b> (5)</summary>

**Order nerve tests before carpal tunnel surgery, or rely on the exam?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* no test / nerve conduction tests / ultrasound
- *It depends on:* symptom score, thumb muscle wasting, night symptoms, neck disease or neuropathy, prior surgery
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AAOS: carpal tunnel syndrome
- *Documents:* [American Academy of Orthopaedic Surgeons/ASSH Clinical Practice Guideline Summary Management…](https://doi.org/10.5435/jaaos-d-24-01179) (2025); [AAOS Clinical Practice Guidelines for Carpal Tunnel Syndrome: Synopsis and Practice…](https://doi.org/10.1007/s11606-026-10968-5) (2026)
- <sub>`plasti-019`, checked by an AI acting as a specialist</sub>

**Release the median nerve tonight when numbness worsens after a wrist fracture?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* reduce and recheck within hours / release tonight / release with fracture fixation
- *It depends on:* numbness trend, pain level, response to reduction, swelling, bleeding risk, compartment signs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-020`, checked by an AI acting as a specialist</sub>

**Which technique for a first carpal tunnel release: open, endoscopic or ultrasound-guided?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* open release / endoscopic release / ultrasound-guided release where trained
- *It depends on:* prior wrist surgery or injury, wrist stiffness, need for fast return to work, anesthesia choice, mass in the tunnel, surgeon experience
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAOS: carpal tunnel syndrome
- *Documents:* [AAOS Clinical Practice Guidelines for Carpal Tunnel Syndrome: Synopsis and Practice…](https://doi.org/10.1007/s11606-026-10968-5) (2026)
- <sub>`plasti-122`, checked by an AI acting as a specialist</sub>

**Reopen a carpal tunnel release when pain or numbness is worse the next day?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* loosen dressing and examine today / reopen today for bleeding or suspected nerve injury / ultrasound today, then decide
- *It depends on:* new thumb weakness or numb area, dressing tightness, swelling or bleeding, blood thinner, anesthetic worn off, endoscopic or open
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-123`, checked by an AI acting as a specialist</sub>

**Repeat a steroid injection when carpal tunnel numbness returns, or move to surgery?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* surgical release / one repeat injection / night splint and review
- *It depends on:* months of relief, constant numbness, thumb muscle wasting, diabetes, pregnancy, wish to avoid surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAOS: carpal tunnel syndrome
- *Documents:* [AAOS Clinical Practice Guidelines for Carpal Tunnel Syndrome: Synopsis and Practice…](https://doi.org/10.1007/s11606-026-10968-5) (2026)
- <sub>`plasti-124`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Child hand differences</b> (5)</summary>

**Which tests before surgery for a baby born with a short forearm bone or missing thumb?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* blood count with heart and kidney ultrasound / the same plus chromosome breakage test / genetics review first, then targeted tests
- *It depends on:* heart murmur, blood counts, spine or gut problems, skin spots and growth, family history, one or both sides
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-125`, checked by an AI acting as a specialist</sub>

**Rebuild a child's small or missing thumb, or turn the index finger into a thumb?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* tendon and ligament surgery on the thumb / index finger moved to the thumb position / no surgery with therapy
- *It depends on:* base joint stable, thumb muscles, index finger motion, grip the child already uses, heart or blood disease, family view
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-126`, checked by an AI acting as a specialist</sub>

**Release a tight band around a newborn's limb tonight, or plan it later?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* release now / recheck every few hours beside a hand surgeon / planned staged release when flow is good
- *It depends on:* color and refill beyond the band, swelling trend, skin breakdown, nerve function, limb viability, prematurity
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-127`, checked by an AI acting as a specialist</sub>

**Separate a child's joined fingers before the first birthday, or wait?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* early surgery for border or bone-joined fingers / surgery around one to two years / no surgery for mild webbing
- *It depends on:* which fingers, bone or skin only, finger bending or tethering with growth, syndrome or band injury, anesthesia risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-128`, checked by an AI acting as a specialist</sub>

**Tie off or surgically remove a newborn's extra finger?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* remove at the base under local numbing / tie or clip a very thin stalk / planned surgery later in the first year / leave it
- *It depends on:* stalk width, bone or nail in the digit, thumb or little finger side, family history, other birth differences, infant health
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-129`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Chronic leg wound</b> (6)</summary>

**Test limb blood flow before debriding or compressing this leg wound?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* ankle and toe pressures first / urgent vascular referral / treat now and test within days if pulses strong
- *It depends on:* pulses, diabetes, toe pressure history, wound site, infection, rest pain
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SVS/APMA/SVM: diabetic foot; SVS/AVF: venous leg ulcers
- <sub>`plasti-021`, checked by an AI acting as a specialist</sub>

**Add a skin substitute to a diabetic or venous ulcer that has stalled?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* perfect basic care longer / add skin substitute / negative pressure or surgical closure
- *It depends on:* percent area change at four weeks, offloading or compression use, blood flow, infection, product evidence, coverage
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SVS/APMA/SVM: diabetic foot; CMS: skin substitutes
- *Documents:* [Final Local Coverage Determinations (LCDs) for Certain Skin Substitutes Withdrawn](https://cms.gov/newsroom/fact-sheets/upcoming-update-final-local-coverage-determinations-lcds-certain-skin-substitutes) (2025); [Guidelines on interventions to enhance healing of foot ulcers in people with diabetes (IWGDF…](https://doi.org/10.1002/dmrr.3644) (2024)
- <sub>`plasti-022`, checked by an AI acting as a specialist</sub>

**Choose leg amputation over more attempts to heal a long-standing leg wound?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* keep treating with a set review date / flap or bone surgery to save limb / amputation / comfort-focused wound care
- *It depends on:* months and operations so far, bone infection, blood flow options left, pain, walking now and likely with prosthesis, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SVS: limb-threatening ischemia
- *Documents:* [Global vascular guidelines on the management of chronic limb-threatening ischemia](https://doi.org/10.1016/j.jvs.2019.02.016) (2019)
- <sub>`plasti-130`, checked by an AI acting as a specialist</sub>

**Skin graft a clean venous leg ulcer, or keep to compression?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* continue compression / treat leaking vein first / thin or pinch skin graft plus compression / cell-based product plus compression
- *It depends on:* size and months open, compression use, surface vein leak treated, artery flow, infection, heart failure or leg swelling
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SVS/AVF: venous leg ulcers
- <sub>`plasti-131`, checked by an AI acting as a specialist</sub>

**Does this leg ulcer meet the payer's rules for a skin substitute?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Apply now / Finish the missing weeks of standard care / Choose another treatment
- *It depends on:* weeks of standard care recorded, size change, blood flow test, infection cleared, smoking, product covered or not
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CMS: coverage of skin substitutes
- <sub>`plasti-313`, draft</sub>

**Continue a skin product after several applications, or change course?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* stop and re-check the cause / finish the planned course / change to skin graft or flap / standard care alone
- *It depends on:* wound area change, number of applications, offloading or compression use, bone infection or cancer checked, blood flow, coverage limits
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SVS/AVF: venous leg ulcers
- <sub>`plasti-132`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Cleft and craniofacial</b> (15)</summary>

**Order a sleep study before surgery for nasal speech in a child with a cleft?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* sleep study first / sleep questions and overnight oxygen check / go ahead and check sleep after surgery
- *It depends on:* snoring or pauses, small jaw or syndrome, tonsil size, planned operation type, body weight, earlier palate surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACPA: cleft and craniofacial team care
- *Documents:* [Parameters of Care For Evaluation and Treatment of Individuals with Cleft Lip/Palate and/or…](https://acpacares.org/wp-content/uploads/2025/02/2024-ACPA_ParametersOfCare_Final.pdf) (2024); [The Impact of Velopharyngeal Surgery on the Polysomnographic Parameters After Cleft Palate…](https://doi.org/10.1097/scs.0000000000004295) (2018)
- <sub>`plasti-133`, checked by an AI acting as a specialist</sub>

**Order gene tests for a baby whose cleft looks isolated?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* genetics referral first / chromosome microarray / gene panel or exome / no test now with recheck as the child grows
- *It depends on:* palate only or lip and palate, small jaw, heart or calcium problem, growth and development, family history, family wishes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACPA: cleft and craniofacial team care
- *Documents:* [Parameters of Care For Evaluation and Treatment of Individuals with Cleft Lip/Palate and/or…](https://acpacares.org/wp-content/uploads/2025/02/2024-ACPA_ParametersOfCare_Final.pdf) (2024)
- <sub>`plasti-134`, checked by an AI acting as a specialist</sub>

**Scan a lump or pit on the midline of a child's nose or brow before cutting it?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* MRI first / MRI plus CT of the skull base / ultrasound first / no scan for a typical outer brow cyst
- *It depends on:* midline or side, pit with hair, swelling with crying, past meningitis or infection, age, skin openings
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-135`, checked by an AI acting as a specialist</sub>

**Close, cover or leave a hole in the palate after cleft repair?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* leave it if no symptoms / dental plate over the hole / surgical re-repair with local tissue / tongue flap or other tissue for a large or repeat hole
- *It depends on:* food or fluid through the nose, speech effect, hole size and site, age, planned bone graft, earlier repairs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACPA: cleft and craniofacial team care
- *Documents:* [Parameters of Care For Evaluation and Treatment of Individuals with Cleft Lip/Palate and/or…](https://acpacares.org/wp-content/uploads/2025/02/2024-ACPA_ParametersOfCare_Final.pdf) (2024)
- <sub>`plasti-136`, checked by an AI acting as a specialist</sub>

**Escalate from positioning to surgery for a small-jawed newborn's blocked airway?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* side or prone position with monitoring / nasal airway, palate plate or breathing support / jaw lengthening or tongue surgery / tracheostomy
- *It depends on:* oxygen dips, carbon dioxide level, weight gain, sleep study, other airway narrowing on camera exam, syndrome
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACPA: cleft and craniofacial team care
- *Documents:* [Parameters of Care For Evaluation and Treatment of Individuals with Cleft Lip/Palate and/or…](https://acpacares.org/wp-content/uploads/2025/02/2024-ACPA_ParametersOfCare_Final.pdf) (2024); [The effect of mandibular distraction osteogenesis on airway obstruction and polysomnographic…](https://doi.org/10.1016/j.jcms.2018.05.030) (2018)
- <sub>`plasti-023`, checked by an AI acting as a specialist</sub>

**Fit a bone-conduction hearing band in infancy when one or both ear canals are closed?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* headband device now / hearing and speech checks without a device / implant when older, placed clear of ear rebuilding / canal surgery later if anatomy allows
- *It depends on:* one or both ears, hearing test by bone, inner ear function, speech progress, later ear rebuilding, family preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACPA: cleft and craniofacial team care
- *Documents:* [Parameters of Care For Evaluation and Treatment of Individuals with Cleft Lip/Palate and/or…](https://acpacares.org/wp-content/uploads/2025/02/2024-ACPA_ParametersOfCare_Final.pdf) (2024)
- <sub>`plasti-137`, checked by an AI acting as a specialist</sub>

**Mold a baby's wide cleft lip and nose before repair, or go straight to lip surgery?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* lip repair in the first months without molding / nose and gum molding or taping first / lip adhesion first for a very wide cleft
- *It depends on:* cleft width, one or both sides, age in weeks, family ability to attend weekly visits, skin irritation, team experience
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACPA: cleft and craniofacial team care
- *Documents:* [Parameters of Care For Evaluation and Treatment of Individuals with Cleft Lip/Palate and/or…](https://acpacares.org/wp-content/uploads/2025/02/2024-ACPA_ParametersOfCare_Final.pdf) (2024)
- <sub>`plasti-138`, checked by an AI acting as a specialist</sub>

**Mold a newborn's misshapen ear now, or wait?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* start molding in the first weeks / recheck within a week for self-correction / ear surgery around school age if it bothers the child
- *It depends on:* age in days or weeks, shape fold or missing tissue, change since birth, skin health, family ability to manage tape
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-139`, checked by an AI acting as a specialist</sub>

**Operate for nasal-sounding speech in a child after cleft palate repair, or continue therapy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* speech therapy and recheck / palate re-repair or lengthening / pharyngeal flap or sphincter surgery / speech appliance
- *It depends on:* air escape on speech exam, palate movement on scope or video X-ray, gap size, age, sleep apnea, 22q11 deletion
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACPA: cleft and craniofacial team care
- *Documents:* [Parameters of Care For Evaluation and Treatment of Individuals with Cleft Lip/Palate and/or…](https://acpacares.org/wp-content/uploads/2025/02/2024-ACPA_ParametersOfCare_Final.pdf) (2024); [The Impact of Velopharyngeal Surgery on the Polysomnographic Parameters After Cleft Palate…](https://doi.org/10.1097/scs.0000000000004295) (2018)
- <sub>`plasti-057`, checked by an AI acting as a specialist</sub>

**Rebuild a child's missing outer ear with rib, a porous implant or a prosthesis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* rib cartilage in stages / porous implant with skin cover / removable prosthesis / no rebuilding
- *It depends on:* age and chest size, hairline and skin quality, one or both ears, hearing plan, jaw surgery planned, child's own wish
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACPA: cleft and craniofacial team care
- *Documents:* [Parameters of Care For Evaluation and Treatment of Individuals with Cleft Lip/Palate and/or…](https://acpacares.org/wp-content/uploads/2025/02/2024-ACPA_ParametersOfCare_Final.pdf) (2024)
- <sub>`plasti-140`, checked by an AI acting as a specialist</sub>

**Remove the adenoids in a child with a repaired or hidden cleft palate?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* try nasal steroid or breathing mask first / partial upper adenoid removal / full removal after speech review / tonsils alone
- *It depends on:* sleep apnea severity, nasal speech, split uvula or palate notch, ear fluid, 22q11 deletion, nasal steroid trial
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACPA: cleft and craniofacial team care
- *Documents:* [Parameters of Care For Evaluation and Treatment of Individuals with Cleft Lip/Palate and/or…](https://acpacares.org/wp-content/uploads/2025/02/2024-ACPA_ParametersOfCare_Final.pdf) (2024)
- <sub>`plasti-141`, checked by an AI acting as a specialist</sub>

**Repair a baby's cleft palate at about 6 months, or wait until about 12 months?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* repair near 12 months / repair near 6 months / delay past 12 months until airway is safe
- *It depends on:* airway obstruction or small jaw, weight gain, cleft width, syndrome, middle ear fluid, anesthesia risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACPA: cleft and craniofacial team care
- *Documents:* [Parameters of Care For Evaluation and Treatment of Individuals with Cleft Lip/Palate and/or…](https://acpacares.org/wp-content/uploads/2025/02/2024-ACPA_ParametersOfCare_Final.pdf) (2024)
- <sub>`plasti-056`, checked by an AI acting as a specialist</sub>

**Go ahead with a baby's cleft lip repair this week after a cold or poor weight gain?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Go ahead / Delay a few weeks / Admit for feeding help, then rebook
- *It depends on:* weight trend, days since the cold, breathing noise or cough, blood count, other heart or airway problem, travel distance
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* American Cleft Palate-Craniofacial Association: cleft team care
- <sub>`plasti-306`, draft</sub>

**Return a child to the operating room for bleeding or noisy breathing after palate repair?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* return now / nose airway, positioning and ICU / gentle pressure and close watch if bleeding is minor
- *It depends on:* bleeding rate, oxygen level, small jaw or syndrome, tongue swelling, hours since surgery, blood count
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-142`, checked by an AI acting as a specialist</sub>

**Who calls back a child who missed the yearly cleft team visit?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Coordinator phones and rebooks with transport help / Local clinic sees the child and reports / Ask the family doctor to reach the family
- *It depends on:* age and next care step due, hearing or speech worry, surgery pending, transport or cost problem, new address, language
- *AI:* ■ acts. Today: human judgment
- *Guidance to check:* American Cleft Palate-Craniofacial Association: cleft team care
- <sub>`plasti-307`, draft</sub>

</details>

<details>
<summary><b>Cosmetic and body contouring</b> (19)</summary>

**Give blood-thinning shots after a tummy tuck or combined body surgery?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* leg compression and early walking / short course after surgery / extended course
- *It depends on:* clot risk score, past clot or clotting disorder, estrogen use, operation length, bleeding risk
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ASPS: preventing venous thromboembolism
- <sub>`plasti-024`, checked by an AI acting as a specialist</sub>

**Who takes over a wound problem after cosmetic surgery done abroad?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Hospital admission today / Plastic surgery clinic within days / Primary care dressing visits with surgical advice
- *It depends on:* fever or unstable signs, implant or filler used, records on hand, original surgeon reachable, insurance, culture results
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* CDC: medical tourism; American Society of Plastic Surgeons: surgery abroad
- <sub>`plasti-311`, draft</sub>

**Send special mycobacteria cultures for a wound that will not heal after cosmetic surgery abroad?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* tissue for mycobacteria and routine culture / drain and image deeper pockets with cultures / standard antibiotics and recheck in days if mild
- *It depends on:* weeks since surgery, country and clinic, lumps along scars, failed standard antibiotics, implant or mesh left, immune status
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: medical tourism; ATS/IDSA: nontuberculous mycobacteria
- <sub>`plasti-143`, checked by an AI acting as a specialist</sub>

**Treat sudden low oxygen during liposuction or buttock fat grafting as fat embolism?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* stop surgery, resuscitate and call emergency transfer / add lipid emulsion for suspected local anesthetic toxicity / CT for lung clot once stable
- *It depends on:* oxygen and carbon dioxide trace, blood pressure, fat injected into buttock, local anesthetic total, minutes since injection, heart rhythm
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASPS: gluteal fat grafting; ASRA: local anesthetic toxicity
- *Documents:* [Statement on Patient Safety During Gluteal Fat Grafting Endorsed by the International Society…](https://doi.org/10.1007/s00266-023-03282-6) (2023); [The Third American Society of Regional Anesthesia and Pain Medicine Practice Advisory on Local…](https://doi.org/10.1097/aap.0000000000000720) (2018)
- <sub>`plasti-058`, checked by an AI acting as a specialist</sub>

**Do body contouring now after major weight loss, or wait?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* wait for stable weight / correct nutrition then book / operate now for disabling skin fold / decline
- *It depends on:* months of stable weight, body mass index, still losing on a GLP-1 drug, protein iron and vitamin levels, smoking or diabetes, rash or movement limits
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASPS: skin excess after massive weight loss
- <sub>`plasti-144`, checked by an AI acting as a specialist</sub>

**Do this combined cosmetic operation in an office suite, or in hospital with an overnight stay?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* accredited outpatient facility same day / hospital with overnight monitoring / split into two operations
- *It depends on:* planned operating time, liposuction volume, body mass index, sleep apnea, anesthesia risk class, clot risk score
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASPS: ambulatory surgery patient safety; ASA: office-based anesthesia
- <sub>`plasti-059`, checked by an AI acting as a specialist</sub>

**Go ahead with a tummy tuck or facelift when the nicotine test is positive?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* postpone and retest / smaller operation with less skin lifted / decline / go ahead only after specific consent
- *It depends on:* cigarettes, vape or patch use, test type and timing, skin flap size, past wound trouble, urgency, diabetes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SPAQI: smoking cessation before surgery
- *Documents:* [Society for Perioperative Assessment and Quality Improvement (SPAQI) Consensus Statement on…](https://doi.org/10.1213/ane.0000000000004508) (2020)
- <sub>`plasti-145`, checked by an AI acting as a specialist</sub>

**Operate on a cosmetic surgery patient who screens positive for body dysmorphic disorder?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* defer and refer to mental health / proceed after mental health review / decline surgery
- *It depends on:* screening questionnaire result, distress out of proportion to defect, prior cosmetic procedures, mood and suicide risk, expectations
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AAO-HNS: rhinoplasty
- *Documents:* [Clinical Practice Guideline: Improving Nasal Form and Function after Rhinoplasty](https://doi.org/10.1177/0194599816683153) (2017)
- *Also faced in:* [Psychiatry and addiction](psychiatry-and-addiction.md)
- <sub>`plasti-060`, checked by an AI acting as a specialist</sub>

**Agree to buttock enlargement with fat transfer, or steer to something else?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* fat above the muscle only with live ultrasound / smaller volume or two stages / buttock implant or lift / decline
- *It depends on:* body mass index, fat available, ultrasound to keep fat above muscle, surgeon's daily case number, clot risk, state rules
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASPS: gluteal fat grafting
- *Documents:* [Statement on Patient Safety During Gluteal Fat Grafting Endorsed by the International Society…](https://doi.org/10.1007/s00266-023-03282-6) (2023)
- <sub>`plasti-146`, checked by an AI acting as a specialist</sub>

**Agree to cosmetic surgery requested by a healthy teenager?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* operate with teen assent and parent consent / wait until growth ends / mental health review first / decline
- *It depends on:* growth of the body part finished, own wish or pressure from others, body image screen, real function problem, parent view, approved age for device
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ASPS: plastic surgery for teenagers
- <sub>`plasti-147`, checked by an AI acting as a specialist</sub>

**Give cosmetic botulinum toxin in pregnancy, breastfeeding or nerve-muscle disease?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* postpone / decline and offer non-drug options / treat only after specialist advice
- *It depends on:* pregnancy or feeding, myasthenia or motor nerve disease, other toxin doses in recent months, swallowing trouble, interacting drugs, reason for treatment
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: botulinum toxin labels
- <sub>`plasti-148`, checked by an AI acting as a specialist</sub>

**Repair separated belly muscles after pregnancy, or keep to core therapy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* core muscle therapy / muscle repair with tummy tuck / hernia repair with muscle repair / wait until family is complete
- *It depends on:* gap width, hernia present, months since birth, future pregnancy plans, back pain or weakness, loose skin
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASPS: abdominoplasty
- <sub>`plasti-149`, checked by an AI acting as a specialist</sub>

**Which emergency step when skin blanches or sight changes after filler injection?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* flood area with dissolving enzyme now / enzyme plus emergency eye and stroke transfer / urgent specialist transfer if filler cannot be dissolved
- *It depends on:* vision, stroke signs, filler type, pain, skin color and refill, minutes since injection
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASDS: injectable filler complications
- <sub>`plasti-025`, checked by an AI acting as a specialist</sub>

**Redo a disappointing nose shape within months of rhinoplasty, or wait about a year?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* wait and recheck / steroid injection for a swollen tip / early repair for infection or exposed graft / decline more surgery
- *It depends on:* months since surgery, blocked breathing, swelling still settling, infection or graft showing, number of past operations, body image screen
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAO-HNS: rhinoplasty
- <sub>`plasti-272`, draft</sub>

**Book cosmetic surgery at the first visit, or ask for a second visit first?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Book today / Second visit after time to think / Mental health review first / Decline surgery
- *It depends on:* clear and stable goals, pressure from others, recent life crisis, risks understood, past repeat surgery, mood screen result
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* American Society of Plastic Surgeons: ethics and patient consent
- <sub>`plasti-308`, draft</sub>

**Add more dilute lidocaine during liposuction, or stop at the running total?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* stop at the limit / split into two sessions / finish under general anesthesia with less lidocaine / stop and treat if toxicity signs appear
- *It depends on:* total given by body weight, liver disease, interacting drugs, body areas left, sedation level, early ringing ears or numb mouth
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASPS: liposuction; ASRA: local anesthetic toxicity
- *Documents:* [The Third American Society of Regional Anesthesia and Pain Medicine Practice Advisory on Local…](https://doi.org/10.1097/aap.0000000000000720) (2018)
- <sub>`plasti-150`, checked by an AI acting as a specialist</sub>

**Reopen a facelift wound at once for new one-sided swelling and pain?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* open at bedside then operating room / operating room now / drain a small late collection by needle / control blood pressure and recheck in minutes
- *It depends on:* rate of swelling, breathing or voice change, skin color, blood pressure, hours since surgery, blood thinner
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-151`, checked by an AI acting as a specialist</sub>

**Treat a drooping lid after cosmetic botulinum toxin, or look for another cause?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* wait for it to wear off / pressor eye drops / same-day nerve or muscle workup / emergency brain vessel scan for a large pupil or double vision
- *It depends on:* days since injection, one or both sides, pupil size, double vision, swallowing or arm weakness, eye pressure or heart disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: botulinum toxin labels; FDA: oxymetazoline eye drop label
- <sub>`plasti-152`, checked by an AI acting as a specialist</sub>

**Which first treatment for a red lump at a filler site weeks or months later?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* culture and antibiotics, then enzyme / dissolve hyaluronic filler / steroid tablet or injection once infection is excluded / biopsy
- *It depends on:* time since injection, filler type, warmth or pus, recent illness vaccine or dental work, many sites or one, immune suppression
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASDS: injectable filler complications
- <sub>`plasti-153`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Deep burn around a limb</b> (1)</summary>

**How often to recheck blood flow in a limb with a deep burn all the way around?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Every hour / Every few hours / All the time by sensor plus hourly checks
- *It depends on:* hours since burn, fluid rate, pulse by Doppler, hand or foot color, numbness or pain, oxygen sensor reading on the limb
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* American Burn Association: early burn care
- <sub>`plasti-290`, draft</sub>

</details>

<details>
<summary><b>Donor skin supply</b> (1)</summary>

**Who gets the limited donor skin when stock is short today?**

- *When:* Choose treatment · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Largest open burn with no own skin first / Split stock between patients / Use a skin substitute for the smaller burn
- *It depends on:* burn size still uncovered, own skin left to use, infection risk, substitute covers on hand, chance of survival, next delivery
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* American Burn Association: burn disaster and crisis care
- <sub>`plasti-278`, draft</sub>

</details>

<details>
<summary><b>Drains after plastic surgery</b> (2)</summary>

**Draw off fluid under a breast or tummy scar, or let it settle?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch with a snug garment / Draw it off in clinic / Draw it off under ultrasound / Place a new drain
- *It depends on:* size and tightness, redness or fever, implant underneath, weeks since surgery, refilling after past taps
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-299`, draft</sub>

**Pull this breast or tummy tuck drain today, or leave it?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Pull it today / Leave it and recheck in days / Pull one and leave one
- *It depends on:* volume over two days, fluid color, days in place, redness at the site, dead space size, patient able to manage it
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-298`, draft</sub>

</details>

<details>
<summary><b>Dupuytren contracture</b> (4)</summary>

**Treat a bent finger with collagenase, needle release or open surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* watch / collagenase injection / needle release / open surgery
- *It depends on:* joint and angle, palpable cord, blood thinner, prior recurrence, tolerance of recovery time, hand function
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: Xiaflex label
- *Documents:* [Surgery, Needle Fasciotomy, or Collagenase Injection for Dupuytren Contracture : A Randomized…](https://doi.org/10.7326/m23-1485) (2024); [Xiaflex prescribing information](https://www.accessdata.fda.gov/drugsatfda_docs/label/2021/125338s117lbl.pdf) (2021)
- <sub>`plasti-026`, checked by an AI acting as a specialist</sub>

**Treat an early palm cord now, or wait until the finger bends further?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* watch and recheck / needle release or injection now / steroid injection for a painful lump / radiation for early advancing disease
- *It depends on:* joint and angle, palm flat on table, speed of change, age at onset and family history, painful lumps, hand function
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-154`, checked by an AI acting as a specialist</sub>

**Which treatment when a finger bends again after earlier Dupuytren treatment?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* watch / repeat needle release or collagenase / repeat surgery with skin graft / joint fusion or amputation
- *It depends on:* earlier treatment type, new cord or scar, joint stiffness, finger blood flow and feeling, skin shortage, hand function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-155`, checked by an AI acting as a specialist</sub>

**Treat loss of finger bending after collagenase as a torn tendon?**

- *When:* Monitor · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* urgent ultrasound or MRI and hand surgeon review / explore and repair now / splint and re-examine within days as swelling settles
- *It depends on:* active bending at each joint, sudden pop, swelling and pain, days since straightening, skin tear, ultrasound or MRI
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: Xiaflex label
- *Documents:* [Xiaflex prescribing information](https://www.accessdata.fda.gov/drugsatfda_docs/label/2021/125338s117lbl.pdf) (2021)
- <sub>`plasti-156`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Electrical and chemical burn</b> (9)</summary>

**Admit for heart monitoring after an electric shock with a normal first ECG?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* discharge with advice / observe for several hours / admit to monitored bed
- *It depends on:* voltage, loss of consciousness, ECG, chest symptoms, burn depth, pregnancy or heart disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ABA: electrical injury
- <sub>`plasti-027`, checked by an AI acting as a specialist</sub>

**How to keep white phosphorus from reigniting in a burn before surgery?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* cover with soaked dressings and transfer / irrigate and pick out particles now / urgent surgical removal
- *It depends on:* visible smoking particles, burn area, eye involvement, water supply, calcium and heart rhythm, time to surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* DoD Joint Trauma System: burn care
- *Documents:* [Burn Care, 10 June 2025](https://jts.health.mil/assets/docs/cpgs/Burn_Care_CPG_10_June_2025_ID12_v1.3.pdf) (2025)
- <sub>`plasti-157`, checked by an AI acting as a specialist</sub>

**Which first cleaning for a chemical burn: water at once, brushing first or a special agent?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* copious water at once / brush off powder then water / phenol: special wipe agent plus water / poison center advice before metals get wet
- *It depends on:* dry powder or liquid, chemical name, reacts with water, eye involvement, area covered, staff protection
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC/ATSDR: chemical exposure medical management
- <sub>`plasti-158`, checked by an AI acting as a specialist</sub>

**Amputate early, or look again in a day, after a high-voltage limb burn?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* remove dead muscle and look again / amputate now / vessel repair with early flap cover
- *It depends on:* dead muscle at first release, pulses and blood flow scan, kidney injury and potassium, nerve function, sepsis, patient wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-159`, checked by an AI acting as a specialist</sub>

**Give calcium by gel, injection or artery for a hydrofluoric acid burn?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* calcium gel / gel then injection into the skin / infusion into an artery for fingers / intravenous calcium with heart monitoring
- *It depends on:* acid strength, body site and area, pain after rinsing, minutes since contact, blood calcium and ECG, inhaled or swallowed
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC/ATSDR: hydrogen fluoride exposure
- *Documents:* [Medical Management Guidelines for Hydrogen Fluoride](https://wwwn.cdc.gov/TSp/MMG/MMGDetails.aspx?mmgid=1142&toxid=250)
- <sub>`plasti-160`, checked by an AI acting as a specialist</sub>

**Open the arm compartments early after a high-voltage injury?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* surgical release now / hourly checks and pressure readings / release arm and carpal tunnel together
- *It depends on:* compartment tightness, pain on stretch, pulse and sensation, urine color, creatine kinase, contact sites
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ABA: electrical injury; AAOS: acute compartment syndrome
- *Documents:* [(Interpretation of 2025 American Academy of Orthopaedic Surgeons (AAOS) on Management of Acute…](https://doi.org/10.7507/1002-1892.202603087) (2026)
- <sub>`plasti-028`, checked by an AI acting as a specialist</sub>

**Splint, operate early or wait after a child burns the corner of the mouth on a cord?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* mouth splint for months / early removal and repair / wait for scar to mature then repair
- *It depends on:* depth and lip corner involved, days since burn, bleeding, tooth and jaw growth, splint tolerance, feeding
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-161`, checked by an AI acting as a specialist</sub>

**What to add when urine turns dark after a high-voltage burn?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* more fluid to a higher urine target / urgent release and removal of dead muscle plus fluid / add bicarbonate or mannitol / kidney replacement
- *It depends on:* urine color and output, creatine kinase, potassium, kidney function, limb tightness, acid level
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* DoD Joint Trauma System: burn care
- <sub>`plasti-162`, checked by an AI acting as a specialist</sub>

**Book later checks after a low-voltage shock with only a small burn?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* burn clinic follow-up / eye and nerve checks as well / no visit but written warning signs
- *It depends on:* current path through head or chest, numbness, vision change, memory or mood change, pregnancy, burn depth
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ABA: burn center referral
- *Documents:* [Guidelines for Burn Patient Referral: Advice on Transfer and Consultation](https://burncenters.com/wp-content/uploads/2026/02/EmergTrtmtBurns_LgPoster_BRCA_DIG.pdf) (2026)
- <sub>`plasti-163`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Eyelid surgery</b> (1)</summary>

**Offer upper eyelid surgery for skin that blocks the upper field of vision?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* upper lid skin removal / repair of the lid-lifting muscle / brow lift / no surgery
- *It depends on:* visual field test with and without taping, lid edge height, brow position, dry eye, blood thinner, patient goals
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASPS: eyelid surgery for upper visual field improvement
- *Documents:* [Health-Related Quality-of-Life Outcomes for Upper Blepharoplasty and Blepharoptosis Surgery: A…](https://doi.org/10.1016/j.ophtha.2025.07.014) (2025)
- <sub>`plasti-164`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Face wound repair</b> (2)</summary>

**Should the emergency team close this face cut, or call plastic surgery?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Close it now in the emergency department / Call plastic surgery tonight / Clean, cover and book surgery tomorrow
- *It depends on:* lip border or eyelid edge crossed, tissue lost, nerve or duct signs, child able to stay still, hours since injury, wait for the surgeon
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACEP: wound repair; Local policy
- <sub>`plasti-304`, draft</sub>

**Take out face stitches today, or leave them a few more days?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Take all out and tape / Take out every other stitch / Leave and recheck in days
- *It depends on:* days since repair, face site, skin tension, edges holding, stitch marks, redness
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* Local policy
- <sub>`plasti-303`, draft</sub>

</details>

<details>
<summary><b>Facial injury</b> (9)</summary>

**Give preventive antibiotics to an adult with a face fracture outside the lower jaw?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* no antibiotic / antibiotic only around surgery / short course for a dirty open wound
- *It depends on:* operation planned, open or contaminated wound, sinus back wall or spinal fluid leak, bite wound, weak immunity, hours since surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SIS: antibiotics for traumatic facial fractures
- *Documents:* [Surgical Infection Society Guidelines for Antibiotic Use in Patients with Traumatic Facial…](https://doi.org/10.1089/sur.2020.107) (2021)
- <sub>`plasti-165`, checked by an AI acting as a specialist</sub>

**Explore a deep cheek cut tonight for a cut face nerve or saliva duct?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* clean now and repair in the operating room within days / explore tonight / close the skin when movement and duct are intact
- *It depends on:* movement of each face area before numbing, cut site relative to eye corner, saliva in the wound, contamination, hours since injury
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-166`, checked by an AI acting as a specialist</sub>

**Close a child's dog bite to the face at the bedside or in the operating room?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* wash, close under sedation or local numbing, and give antibiotic / wash and repair in the operating room with antibiotic / leave open or delay when infected
- *It depends on:* depth and tissue loss, eyelid, lip or nose edge, duct or nerve damage, age and cooperation, hours since bite, skull bone injury in an infant
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: skin and soft tissue infections
- *Documents:* [Antibiotic prophylaxis in injury: an American Association for the Surgery of Trauma Critical…](https://doi.org/10.1136/tsaco-2023-001304) (2024)
- <sub>`plasti-167`, checked by an AI acting as a specialist</sub>

**Fix a broken cheekbone or arch, or leave it to heal?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* no surgery with a soft diet and recheck / lift the arch through a small cut / open repair with plates
- *It depends on:* face flattening after swelling, mouth opening, double vision, eye exam result, displacement on CT, days since injury
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-168`, checked by an AI acting as a specialist</sub>

**Reattach a torn-off ear, lip, nose or scalp with vessel repair, or cover it another way?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* vessel repair and reattachment / put a small piece back as a graft / close now and rebuild later / skin graft or flap cover
- *It depends on:* part and size, usable vessels, clean cut or crush, cold and warm time, bite contamination, other injuries
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-169`, checked by an AI acting as a specialist</sub>

**Repair a child's orbital floor fracture today when the eye looks normal?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* surgery today / image and recheck same day / observe if eye moves fully
- *It depends on:* upward gaze, nausea or slow heart rate, muscle caught on CT, double vision, hours since injury
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-029`, checked by an AI acting as a specialist</sub>

**Repair an adult's broken eye socket floor, and how soon?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* watch and re-examine after swelling settles / repair within about two weeks / urgent repair for a trapped muscle / delay repair until the injured eye is safe
- *It depends on:* double vision near straight ahead, sunken eye, muscle trapped, slow heart rate or vomiting, break size on CT, eye injury
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-170`, checked by an AI acting as a specialist</sub>

**Watch, plate, fill or remove the frontal sinus after a forehead fracture?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* watch with repeat CT / plate the front wall / block or fill the sinus / open the sinus into the skull space with neurosurgery
- *It depends on:* front or back wall broken, displacement, drainage path damaged, spinal fluid leak, brain injury, reliable follow-up
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-171`, checked by an AI acting as a specialist</sub>

**Which breathing tube route when many face fractures need the teeth wired together?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* tube through the nose / tube brought out under the chin / tube by mouth behind the teeth / tracheostomy
- *It depends on:* skull base fracture, nose fractures, missing teeth gap, expected days on a ventilator, neck injury, planned operations
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-172`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Feeding around burn surgery</b> (2)</summary>

**Run tube feeds up to and through burn surgery, or stop them first?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Keep feeding through surgery / Stop a set time before / Stop now and make up the feed later
- *It depends on:* breathing tube in place, feeding tube tip position, face-down or airway work planned, vomiting, blood pressure support, feeds missed so far
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASPEN: critical care nutrition; ASA: fasting before anesthesia
- <sub>`plasti-281`, draft</sub>

**Raise, hold or lower the feeding target for this burn patient this week?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Raise the target / Keep it and fix missed feeds / Lower the target / Measure energy use first
- *It depends on:* weight trend, measured energy use, burn still open, blood sugar, feeds truly delivered, stool output
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASPEN: critical care nutrition; SCCM: critical care nutrition
- <sub>`plasti-282`, draft</sub>

</details>

<details>
<summary><b>First aid for a burn</b> (2)</summary>

**Keep cooling this burn with running water, or stop now?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Keep cooling with running water / Stop, dry and wrap warm / Cool only the burn and warm the rest
- *It depends on:* minutes cooled so far, time since the burn, burn size, body temperature, age, other injuries
- *AI:* ● recommends. Today: early research
- *Guidance to check:* American Burn Association: burn first aid and early care
- <sub>`plasti-274`, draft</sub>

**Cover this burn with a dry sheet, clear film or a dressing before transfer?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Clean dry sheet / Clear plastic film laid on / Long-wearing dressing the burn center agrees to
- *It depends on:* burn size and depth, travel time, accepting burn center's wish, chemical on the skin, body temperature, face or hands burned
- *AI:* ● recommends. Today: early research
- *Guidance to check:* American Burn Association: burn first aid and early care
- <sub>`plasti-275`, draft</sub>

</details>

<details>
<summary><b>Gender-related surgery</b> (5)</summary>

**Book gender-related surgery for an adult now, or ask for more assessment first?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* book surgery / fix health risks first / ask for further mental health or team review / defer
- *It depends on:* assessment letters, capacity and consent, time on hormones for this operation, uncontrolled mental illness, smoking and weight, insurer and state rules
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* WPATH: transgender and gender diverse health; Endocrine Society: gender incongruence
- <sub>`plasti-173`, checked by an AI acting as a specialist</sub>

**Delay chest surgery for gender dysphoria in a person under 19?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* delay until at least 19 with mental health support / full team review without booking surgery / surgery case by case only where law, team and family agree
- *It depends on:* age, state law, mental health review, patient and parent views, past treatment, functional distress
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ASPS: gender surgery in children and adolescents; WPATH: transgender and gender diverse health
- *Documents:* [Position Statement on Gender Surgery for Children and Adolescents](https://www.plasticsurgery.org/documents/health-policy/positions/2026-gender-surgery-children-adolescents.pdf) (2026)
- <sub>`plasti-030`, checked by an AI acting as a specialist</sub>

**Which chest operation for an adult who wants a flat male chest?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* two long cuts with free nipple grafts / cut around the nipple / keep nipple on a tissue stalk / flat closure without nipples
- *It depends on:* breast size and skin stretch, nipple position, wish for nipple feeling, scar history and keloid, smoking, wish for no nipples
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* WPATH: transgender and gender diverse health
- <sub>`plasti-174`, checked by an AI acting as a specialist</sub>

**Which genital operation for a transgender woman seeking surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* full-depth vagina with genital skin / belly lining or bowel for depth / vulva without a canal / testis removal alone
- *It depends on:* wish for vaginal sex, genital skin available after puberty blockers, hair removal done, past pelvic surgery or radiation, able to dilate for life, fertility wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* WPATH: transgender and gender diverse health
- <sub>`plasti-175`, checked by an AI acting as a specialist</sub>

**Repair a urine leak or narrowing after penis construction now, or divert and wait?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* bladder tube and wait for healing / stretch or cut the narrowing / staged open repair / permanent opening behind the scrotum
- *It depends on:* unable to pass urine or infection, weeks since surgery, leak site and size, narrowing on dye study, flap blood supply, wish to stand to urinate
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-176`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Hand infection</b> (5)</summary>

**Explore the knuckle joint after a cut from punching someone's mouth?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* formal washout / bedside exploration, antibiotics and next-day check / antibiotics and splint with next-day check if joint is sealed
- *It depends on:* joint capsule view in fist position, hours since injury, swelling, X-ray, tendon function, immune status
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: skin and soft tissue infections
- *Documents:* [Antibiotic prophylaxis in injury: an American Association for the Surgery of Trauma Critical…](https://doi.org/10.1136/tsaco-2023-001304) (2024)
- <sub>`plasti-031`, checked by an AI acting as a specialist</sub>

**Take tissue for special cultures from a slow, lumpy hand infection after a fish tank or garden injury?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* biopsy for mycobacteria and fungus before new drugs / start a likely drug after sampling / surgical clearing of the tendon lining with cultures
- *It depends on:* weeks of symptoms, water, fish or plant exposure, failed antibiotics, tendon or joint swelling, steroid shots or weak immunity
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-177`, checked by an AI acting as a specialist</sub>

**Treat a painful, blistered fingertip as herpes instead of an abscess?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* swab, cover and start an antiviral without cutting / drain because pus is confirmed deep in the pad / swab and recheck next day
- *It depends on:* grouped clear blisters, soft or tense finger pad, mouth or genital sores, thumb sucking or health work, earlier episodes, weak immunity
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-178`, checked by an AI acting as a specialist</sub>

**Drain a red, swollen nail fold or finger pad, or start with soaks and antibiotics?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* warm soaks with or without antibiotic / lift the nail fold and drain / open the finger pad and culture
- *It depends on:* pus or fluctuation, tense throbbing finger pad, hours to days of symptoms, diabetes or weak immunity, blisters suggesting herpes, tendon sheath signs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-179`, checked by an AI acting as a specialist</sub>

**Take a hand with deep palm or web space swelling to surgery tonight, or scan first?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* drain in the operating room tonight / urgent ultrasound, CT or MRI, then decide tonight / antibiotics with repeat exam within hours if no pus
- *It depends on:* lost palm hollow or fingers held apart, pain on finger motion, fever or shock, hours of symptoms, diabetes, drug injection
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-180`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Hand trauma</b> (17)</summary>

**Take a paint or grease injection injury of the finger straight to surgery?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* urgent wide opening and washout / immediate hand surgeon review with imaging / observe in hospital if only air or clean water
- *It depends on:* material injected, pressure, hours since injury, spread on X-ray, blood flow, pain
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-032`, checked by an AI acting as a specialist</sub>

**Treat this injured hand or wrist X-ray as a fracture or dislocation?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* splint and refer / splint and repeat or add views / treat as soft tissue injury
- *It depends on:* image quality and views, site of tenderness, deformity, age and growth plates, injury force
- *AI:* ● recommends. Today: authorized product, such as Rayvolve
- *Guidance to check:* ACR: acute hand and wrist trauma
- *Documents:* [ACR Appropriateness Criteria® Acute Hand and Wrist Trauma](https://doi.org/10.1016/j.jacr.2019.02.029) (2019); [Rayvolve 510(k) K260378](https://fda.innolitics.com/device/K260378) (2026)
- <sub>`plasti-033`, checked by an AI acting as a specialist</sub>

**Explore a child's crushed fingertip when the nail is lifted off its fold?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* formal washout, fracture reduction, nail bed repair and antibiotic / bedside washout and repair with splint and antibiotic / splint and close review if skin intact
- *It depends on:* growth plate fracture, nail position, bleeding at the fold, age, hours since injury, contamination
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-035`, checked by an AI acting as a specialist</sub>

**Fix this broken finger or hand bone with surgery, or splint it?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* splint or buddy tape / wires through the skin / plate or screws
- *It depends on:* finger rotation, shortening and angle, joint surface step, open wound, stability after reduction, job needs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-034`, checked by an AI acting as a specialist</sub>

**Rebuild a lost thumb with a toe, or by another method?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* toe-to-thumb transfer / deepen the web or lengthen the bone / move the index finger to the thumb position / prosthesis or no surgery
- *It depends on:* level of loss, base joint present, other fingers, blood vessels and smoking, job and hobbies, view on losing a toe
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-181`, checked by an AI acting as a specialist</sub>

**Repair a cut finger flexor tendon now, or rebuild it later?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* repair within the first one to two weeks / rebuild with a graft, often in stages / leave alone or fuse the end joint when only the deep tendon is cut
- *It depends on:* days since injury, how far the tendon end has pulled back, contamination, nerve or artery cut, finger motion, ability to attend therapy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-182`, checked by an AI acting as a specialist</sub>

**Replant this amputated finger, or close the stump?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* replant / close the stump / local flap or graft cover
- *It depends on:* which finger and level, cut or crush, cold and warm time, smoking, age, job and wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Patient-Reported and Functional Outcomes After Revision Amputation and Replantation of Digit…](https://doi.org/10.1001/jamasurg.2019.0418) (2019)
- <sub>`plasti-036`, checked by an AI acting as a specialist</sub>

**Splint or explore a middle knuckle that cannot straighten fully after a cut or jam?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* splint the middle joint straight for weeks / open repair of the tendon slip / splint and re-examine within a week if unclear
- *It depends on:* open or closed injury, active straightening against resistance, bone fragment, days since injury, stiffness, ultrasound result
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-183`, checked by an AI acting as a specialist</sub>

**Splint or operate on a fingertip that droops after a mallet injury?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* full-time splint for weeks / pin or fix the joint / repair an open tendon cut / accept the droop when late and painless
- *It depends on:* joint alignment on side X-ray, bone fragment size, open or closed injury, days since injury, ability to wear a splint, open growth plate
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-184`, checked by an AI acting as a specialist</sub>

**Splint or repair a torn ligament at the inner base of the thumb?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* splint or cast for weeks / surgical repair / ultrasound or MRI first when unclear / ligament rebuild or joint fusion when late
- *It depends on:* side-to-side looseness compared with other thumb, firm end point, bone fragment, ligament trapped on ultrasound or MRI, weeks since injury, job
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: acute hand and wrist trauma
- *Documents:* [ACR Appropriateness Criteria® Acute Hand and Wrist Trauma](https://doi.org/10.1016/j.jacr.2019.02.029) (2019)
- <sub>`plasti-185`, checked by an AI acting as a specialist</sub>

**Which operation for a scaphoid fracture that has not healed?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* screw alone if stable / bone graft plus screw / graft with its own blood supply / partial wrist fusion or bone removal for arthritis
- *It depends on:* months since injury, fracture site, blood supply on MRI, bone collapse on CT, wrist arthritis, smoking
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-186`, checked by an AI acting as a specialist</sub>

**Which treatment for a fracture-dislocation of the finger's middle joint?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* splint that blocks full straightening with early motion / dynamic traction or pins / screws or plate / joint surface graft from the wrist
- *It depends on:* share of joint surface broken, joint stable when bent, days since injury, X-ray alignment, hand demands
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-187`, checked by an AI acting as a specialist</sub>

**Which parts to rebuild first when a saw has cut several fingers?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* thumb first, then the best remaining parts / move a usable part to the thumb position / replant some and close other stumps / close all stumps
- *It depends on:* thumb involved, number and level of cuts, cut or crush, condition of each part, cold time, other injuries
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Patient-Reported and Functional Outcomes After Revision Amputation and Replantation of Digit…](https://doi.org/10.1001/jamasurg.2019.0418) (2019)
- <sub>`plasti-188`, checked by an AI acting as a specialist</sub>

**Explore a repaired flexor tendon that has stopped moving the finger, or continue therapy?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* urgent scan and repeat repair if ruptured / continue therapy and review scar release after months / staged graft or joint fusion
- *It depends on:* days since repair, sudden pop or slow loss, passive motion, ultrasound or MRI result, infection signs, therapy attendance
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-189`, checked by an AI acting as a specialist</sub>

**Return to surgery tonight for a replanted finger that turns pale or purple?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* loosen dressings and stitches, then recheck within the hour / return now to redo the artery or vein / leeches with antibiotic cover for a blocked vein / amputate if beyond rescue
- *It depends on:* color and refill, skin temperature trend, hours since surgery, bleeding on pinprick, blood pressure and spasm, vessel quality
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-190`, checked by an AI acting as a specialist</sub>

**Start active finger motion in the first days after flexor tendon repair, or keep it passive?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* early active motion with a therapist / early passive motion / full splinting for several weeks
- *It depends on:* repair strength, days since surgery, bone or nerve repair, age and ability to follow a program, swelling, therapist access
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Maximizing hand function following zone II flexor tendon repair: A systematic review and…](https://doi.org/10.1016/j.jham.2024.100152) (2024); [A systematic review of patient outcomes for primary pediatric flexor tendon repairs](https://doi.org/10.1016/j.jham.2024.100062) (2024)
- <sub>`plasti-191`, checked by an AI acting as a specialist</sub>

**Stop the hand splint now after finger tendon repair, or keep it on?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop day and night / Night and risky tasks only / Keep it on full time and review in a week
- *It depends on:* weeks since repair, which tendon and where, repair strength, stiffness, missed therapy, job demands
- *AI:* ● recommends. Today: early research
- *Guidance to check:* American Society of Hand Therapists: care after tendon repair
- <sub>`plasti-305`, draft</sub>

</details>

<details>
<summary><b>Hand tumors and poor circulation</b> (6)</summary>

**Which first treatment when a drug is injected into a hand or arm artery by mistake?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* blood thinner, pain relief and limb raised, with vascular call / clot-dissolving or vessel-opening drug by catheter / open compartments now if tight
- *It depends on:* minutes to hours since injection, substance, finger color and feeling, compartment tightness, bleeding risk, catheter still in place
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-192`, checked by an AI acting as a specialist</sub>

**Scan a firm finger lump before removing it, or go straight to surgery?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* X-ray plus ultrasound / MRI before surgery / remove without a scan when small and typical / needle or open biopsy first if worrying
- *It depends on:* growth speed, pain and cold sensitivity, joint or tendon attachment, shines through with light, X-ray change, skin change
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: soft tissue masses
- *Documents:* [ACR Appropriateness Criteria® Soft Tissue Masses: 2022 Update](https://doi.org/10.1016/j.jacr.2023.02.009) (2023)
- <sub>`plasti-193`, checked by an AI acting as a specialist</sub>

**Which blood flow test for a cold, white finger with a sore that will not heal?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* finger pressures and ultrasound / CT angiography / catheter angiography with treatment ready / emergency vascular surgeon first when threatened
- *It depends on:* one or many fingers, pulses and hand refill test, vibrating tools or palm trauma, smoking, autoimmune disease or dialysis fistula, hours since onset
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-194`, checked by an AI acting as a specialist</sub>

**Add botulinum toxin or hand artery surgery when finger sores persist despite drugs?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* botulinum toxin injections / cut the nerves around the arteries / bypass a blocked segment / limited removal of dead tissue
- *It depends on:* cause of poor flow, blocked artery on angiogram, drugs tried, infection or dead tissue, pain, smoking
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-195`, checked by an AI acting as a specialist</sub>

**Operate on a clotted palm artery from repeated hand blows, or treat with drugs?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* stop the trauma and start artery drugs / clot-dissolving drug through a catheter / remove the segment with or without a vein graft
- *It depends on:* finger color and sores, other hand arteries open, bulge in the artery, days since onset, bleeding risk, job and smoking
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-196`, checked by an AI acting as a specialist</sub>

**Scrape out a benign finger bone tumor now, or let the fracture through it heal first?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* splint, let it heal, then scrape out / scrape out and fix now / watch with X-rays if small and painless / biopsy first if features worry
- *It depends on:* fracture present and aligned, tumor size, cortex thinning, pain, many tumors, worrying X-ray features
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-197`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Infant head shape</b> (5)</summary>

**Refer an infant's misshapen head as possible fused skull sutures, or treat as positional?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* repositioning and physical therapy / helmet referral / craniofacial referral within weeks
- *It depends on:* head shape from above, ear and forehead position, ridge over a suture, age in months, neck tightness, head growth curve
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: craniosynostosis; CNS: positional plagiocephaly
- <sub>`plasti-061`, checked by an AI acting as a specialist</sub>

**Order a scan for suspected fused skull sutures, or refer on the exam alone?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* refer without a scan / ultrasound of the sutures / low-dose CT requested by the craniofacial team
- *It depends on:* typical head shape and ridge, age, more than one suture, pressure signs, surgeon preference, radiation and sedation
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: craniosynostosis
- *Documents:* [Parameters of care for craniosynostosis](https://scholars.mssm.edu/en/publications/parameters-of-care-for-craniosynostosis-4/)
- <sub>`plasti-198`, checked by an AI acting as a specialist</sub>

**Fit a helmet, or keep repositioning, for a baby's positional flat head?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* repositioning and physical therapy / helmet in the window of fast growth / recheck measurements in one to two months
- *It depends on:* age in months, measured asymmetry, change after repositioning and therapy, neck tightness, prematurity, family view on daily wear
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* CNS: positional plagiocephaly
- *Documents:* [Plagiocephaly Severity Scale to Aid in Clinical Treatment Recommendations](https://doi.org/10.1097/scs.0000000000003520) (2017)
- <sub>`plasti-199`, checked by an AI acting as a specialist</sub>

**Which blood-saving plan for a baby's skull suture surgery?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* tranexamic acid during surgery / tranexamic acid plus iron or erythropoietin before surgery / cross-matched donor blood alone / blood recovery device added
- *It depends on:* weight and age, starting blood count, open or endoscopic operation, clotting or seizure history, syndrome, family views on transfusion
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-200`, checked by an AI acting as a specialist</sub>

**How to check for raised brain pressure in a child with fused sutures before or after surgery?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* eye nerve exam on a set schedule / eye scan or visual electrical test when exam is hard / pressure monitor overnight / urgent scan and neurosurgeon when symptoms appear
- *It depends on:* headache or behavior change, optic nerve swelling, head growth curve, syndrome or many sutures, age, earlier skull surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: craniosynostosis
- *Documents:* [Parameters of care for craniosynostosis](https://scholars.mssm.edu/en/publications/parameters-of-care-for-craniosynostosis-4/)
- <sub>`plasti-201`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Leg injury reconstruction</b> (1)</summary>

**Cover an open shin fracture with a flap within days, or keep cleaning and wait?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* flap cover within about a week / more washouts with a vacuum dressing first / local flap or graft if small / discuss amputation
- *It depends on:* exposed bone or metal, wound size, days since injury, contamination, artery injury on CT angiogram, patient stability
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACS: orthopaedic trauma best practices
- *Also faced in:* [Orthopedics and sports medicine](orthopedics-and-sports-medicine.md)
- <sub>`plasti-202`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Lymphedema</b> (6)</summary>

**Join lymph channels to veins during lymph node removal to prevent swelling?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* no preventive surgery and measure limb regularly / preventive joining in same operation / spare mapped arm channels only
- *It depends on:* armpit or groin nodes, planned node radiation, body mass index, breast cancer melanoma or squamous cancer, dye mapping, microsurgeon available
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* American Venous Forum/AVLS: lymphedema
- *Documents:* [Microsurgical treatment of lower extremity lymphedema: An umbrella systematic review…](https://doi.org/10.1016/j.jvsv.2026.102520) (2026); [Barcelona Consensus Paper on Reconstructive Lymphedema Surgery: A Delphi Study](https://doi.org/10.1097/prs.0000000000012201) (2026)
- <sub>`plasti-203`, checked by an AI acting as a specialist</sub>

**Offer debulking surgery for leg swelling in severe obesity, or treat weight first?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* weight-loss drug or surgery first plus compression / remove the mass now for disabling size / compression alone
- *It depends on:* body mass index, lymph scan, giant thigh fold or walking limits, repeated skin infection, sleep apnea and heart disease, weight treatment tried
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-204`, checked by an AI acting as a specialist</sub>

**Offer liposuction for painful, uneven leg fat thought to be lipedema?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* compression and exercise / treat weight and vein disease first / staged liposuction / combine liposuction with ongoing compression
- *It depends on:* pain and easy bruising, feet spared, body mass index, vein or lymph disease, compression and exercise tried, insurer rule
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* US lipedema standard of care committee: lipedema
- *Documents:* [Lipedema World Alliance Delphi Consensus-Based Position Paper on the Definition and Management…](https://doi.org/10.1038/s41467-025-68232-z) (2026)
- <sub>`plasti-205`, checked by an AI acting as a specialist</sub>

**Offer lymphedema surgery when compression therapy no longer improves the limb?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* continue compression therapy / lymph-to-vein bypass / lymph node transfer / liposuction with lifelong compression
- *It depends on:* pitting or firm fat-heavy swelling, dye mapping of lymph channels, cellulitis episodes, compression use, body mass index, cancer status
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* American Association of Plastic Surgeons: lymphedema surgery
- *Documents:* [Microsurgical treatment of lower extremity lymphedema: An umbrella systematic review…](https://doi.org/10.1016/j.jvsv.2026.102520) (2026); [Barcelona Consensus Paper on Reconstructive Lymphedema Surgery: A Delphi Study](https://doi.org/10.1097/prs.0000000000012201) (2026)
- <sub>`plasti-063`, checked by an AI acting as a specialist</sub>

**Start compression when arm measures rise after lymph node surgery but no swelling shows?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* compression sleeve now with recheck / repeat measurement in weeks / refer to lymphedema therapist
- *It depends on:* bioimpedance change from baseline, arm volume change, nodes removed, radiation to nodes, body mass index, heaviness or tightness
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* NCCN: survivorship; APTA: breast cancer lymphedema
- <sub>`plasti-064`, checked by an AI acting as a specialist</sub>

**Does this patient qualify for new compression garments under Medicare now?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Order now / Measure again and fix the records first / Wait until the next due date
- *It depends on:* diagnosis on record, date of last set, size change, garments worn out, day and night type, prescription signed
- *AI:* ■ acts. Today: early research
- *Guidance to check:* CMS: lymphedema compression treatment items
- <sub>`plasti-314`, draft</sub>

</details>

<details>
<summary><b>Major burn</b> (24)</summary>

**Send a burned patient with other injuries to a trauma center or a burn center first?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* trauma center first then burn center / burn center first / one center that does both / nearest hospital to stabilize
- *It depends on:* bleeding or low blood pressure, head or chest injury, burn size, smoke injury, distance to each center, combined center nearby
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACS: advanced trauma life support; ABA: burn center referral
- *Documents:* [Guidelines for Burn Patient Referral](https://ameriburn.org/burnreferral) (2025)
- <sub>`plasti-206`, checked by an AI acting as a specialist</sub>

**Transfer this burn to a burn center now, or treat locally with remote burn advice?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* transfer now / treat locally with same-day photo review / book burn clinic within days
- *It depends on:* burn size and depth, face hands feet or genital burns, smoke, electrical or chemical injury, other trauma, age and other illness, distance
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ABA: burn center referral
- *Documents:* [Guidelines for Burn Patient Referral](https://ameriburn.org/burnreferral) (2025)
- *Also faced in:* [Emergency medicine](emergency-medicine.md), [General surgery and trauma](general-surgery-and-trauma.md)
- <sub>`plasti-037`, checked by an AI acting as a specialist</sub>

**Which burned patients get burn beds first when a disaster fills every burn center?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* burn center now / delayed burn center transfer with local care / outpatient care / comfort-focused care
- *It depends on:* burn size, age, smoke injury, other injuries, beds and staff, chance of survival
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ABA: burn mass casualty triage
- *Documents:* [Actionable, Revised (v.3), and Amplified American Burn Association Triage Tables for Mass…](https://doi.org/10.1093/jbcr/iraa050) (2020)
- <sub>`plasti-207`, checked by an AI acting as a specialist</sub>

**Offer comfort-focused care instead of full treatment for a burn that few survive?**

- *When:* Risk and prognosis · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* full treatment / time-limited trial with set review / comfort-focused care
- *It depends on:* age, burn size, smoke injury, frailty and organ disease, other injuries, known wishes, family views
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACS: trauma palliative care
- *Documents:* [Predicting burn mortality: score accuracies and Revised Baux Score recalibration](https://doi.org/10.1093/jbcr/irag189) (2026); [Development and external validation of a mortality prediction model for polytrauma burn…](https://doi.org/10.1016/j.burns.2026.108268) (2027)
- <sub>`plasti-039`, checked by an AI acting as a specialist</sub>

**Trust the referring team's burn size estimate, or re-map it before setting fluids?**

- *When:* Risk and prognosis · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* re-map on a body chart now / start on the estimate and re-map on arrival / use image-based mapping plus exam
- *It depends on:* areas of simple redness, body shape, child body proportions, wound photos, gap between estimates
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ABA: advanced burn life support; DoD Joint Trauma System: burn care
- <sub>`plasti-038`, checked by an AI acting as a specialist</sub>

**Admit a mid-size burn to intensive care, or to the burn ward?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* intensive care / step-down bed with hourly checks / burn ward with set triggers to move up
- *It depends on:* burn size and depth, age and frailty, smoke injury, hourly fluid needs, heart or lung disease, ward nurse staffing
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-252`, draft</sub>

**Operate early on a frail older adult's deep burn, or choose smaller surgery or dressings?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* early full removal and graft / smaller staged operations / dressings and let it heal slowly / comfort-focused care
- *It depends on:* frailty score before injury, age, burn size and depth, smoke injury, heart lung or kidney disease, patient goals
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* Local policy
- *Documents:* [Higher Admission Frailty Scores Predict Increased Mortality, Morbidity, and Healthcare…](https://doi.org/10.1093/jbcr/irab221) (2022)
- <sub>`plasti-253`, draft</sub>

**Add albumin to salt solution during the first day of burn resuscitation?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* add albumin early / add only if fluid needs climb / stay with salt solution alone
- *It depends on:* burn size, projected total fluid, urine output, hours since burn, smoke injury, swelling
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ABA: burn shock resuscitation
- *Documents:* [American Burn Association Clinical Practice Guidelines on Burn Shock Resuscitation](https://doi.org/10.1093/jbcr/irad125) (2024)
- <sub>`plasti-040`, checked by an AI acting as a specialist</sub>

**Deliver the baby now, or continue the pregnancy, after a large burn in late pregnancy?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* continue with fetal monitoring / steroids and planned early delivery / deliver now
- *It depends on:* weeks of pregnancy, burn size, smoke injury and oxygen, fetal heart tracing, shock or sepsis, labor
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: critical care in pregnancy
- *Documents:* [Critical Care in Pregnancy](https://www.guidelinecentral.com/guideline/41860/) (2019)
- <sub>`plasti-208`, checked by an AI acting as a specialist</sub>

**Do an escharotomy now for a deep burn that wraps around a limb or the chest?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* escharotomy now / elevate and recheck hourly / discuss by video then cut before transfer
- *It depends on:* fingertip Doppler signal, tightness, ventilator pressures, burn depth, hours since burn, time to burn center
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ABA: escharotomy and decompressive therapies in burns; DoD Joint Trauma System: burn care
- *Documents:* [Burn Care, 10 June 2025](https://jts.health.mil/assets/docs/cpgs/Burn_Care_CPG_10_June_2025_ID12_v1.3.pdf) (2025)
- <sub>`plasti-041`, checked by an AI acting as a specialist</sub>

**Give propranolol to calm the racing heart and muscle loss after a large burn?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* start and adjust to heart rate / wait until resuscitation is over / do not give
- *It depends on:* burn size, age, days since burn, blood pressure and vasopressor use, asthma or heart block, sepsis
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-209`, checked by an AI acting as a specialist</sub>

**Replace oxandrolone with another muscle-building drug in a wasting burn patient?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* feeding, exercise and beta blocker without a hormone / testosterone if the level is low / no new drug and recheck weight
- *It depends on:* burn size, weeks since burn, sex and testosterone level, liver tests, prostate or breast cancer, nutrition and exercise progress
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: oxandrolone approval withdrawal
- *Documents:* [Determination That Oxandrin (Oxandrolone) Tablets, 2.5 Milligrams and 10 Milligrams, Were…](https://regulations.justia.com/regulations/fedreg/2023/09/13/2023-19796.html) (2023)
- <sub>`plasti-210`, checked by an AI acting as a specialist</sub>

**Start tube feeding within hours of a large burn, or let the patient try to eat?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* small-bowel or stomach tube feeding within hours / eat with supplements and count calories / wait until shock settles
- *It depends on:* burn size, ventilator, vasopressor dose, bowel function, usual nutrition, ability to meet needs by mouth
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SCCM/ASPEN: nutrition support in critical illness; DoD Joint Trauma System: burn care
- <sub>`plasti-211`, checked by an AI acting as a specialist</sub>

**Which rescue when a burned patient stays in shock despite far more fluid than planned?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Albumin or plasma / Vasopressor after heart ultrasound / Treat the cause, such as high belly pressure, tight burns, cyanide or bleeding / Kidney replacement or blood filtering
- *It depends on:* total fluid so far, albumin already given, blood pressure, heart function on ultrasound, bladder pressure, missed bleeding or cyanide poisoning
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ABA: burn shock resuscitation
- *Documents:* [American Burn Association Clinical Practice Guidelines on Burn Shock Resuscitation](https://doi.org/10.1093/jbcr/irad125) (2024)
- <sub>`plasti-219`, checked by an AI acting as a specialist</sub>

**Which body area should be cut and grafted first in a very large burn?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Largest flat areas first to shrink the wound / Hands, face or joints first / Infected area first
- *It depends on:* burn depth by area, infected areas, hands and eyelids involved, line and breathing tube sites, skin available, patient's stability
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-279`, draft</sub>

**Change the hourly fluid rate when urine output is off target in the first day?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* lower the rate / raise the rate / hold the rate and recheck in an hour / add albumin instead of more fluid
- *It depends on:* hourly urine output, burn size, hours since burn, total fluid so far, lactate trend, heart or kidney disease
- *AI:* ● recommends. Today: authorized product, such as Burn Navigator
- *Guidance to check:* ABA: burn shock resuscitation
- *Documents:* [American Burn Association Clinical Practice Guidelines on Burn Shock Resuscitation](https://doi.org/10.1093/jbcr/irad125) (2024)
- *Also faced in:* [General surgery and trauma](general-surgery-and-trauma.md)
- <sub>`plasti-042`, checked by an AI acting as a specialist</sub>

**Give early burn fluids by vein, or by mouth or feeding tube, for a moderate-size burn?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* intravenous fluid / drinks or tube fluid with hourly urine checks / both together
- *It depends on:* burn size, alertness and vomiting, blood pressure, intravenous access and supplies, age, time to burn center
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ABA: burn mass casualty care; DoD Joint Trauma System: burn care
- <sub>`plasti-212`, checked by an AI acting as a specialist</sub>

**Raise the dose of clot-preventing shots in a patient with a large burn?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* standard dose / higher or weight-based dose with blood level checks / compression devices alone while bleeding risk is high
- *It depends on:* burn size, weight, kidney function, anti-Xa blood level, planned surgery or bleeding, central lines
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ABA: deep venous thrombosis prophylaxis in burns; WTA: venous thromboembolism prevention
- *Documents:* [Increased Prophylactic Enoxaparin Dosing Is Associated With Improved Achievement of Target…](https://doi.org/10.1016/j.jss.2025.12.032) (2026)
- <sub>`plasti-213`, checked by an AI acting as a specialist</sub>

**Start burn fluids with a lower-volume or a higher-volume formula?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* lower-volume formula then hourly adjustment / higher-volume formula then hourly adjustment / military quick-rate rule then hourly adjustment
- *It depends on:* burn size, measured or pre-burn weight, obesity, hours since burn, high-voltage or smoke injury, heart or kidney disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ABA: burn shock resuscitation; DoD Joint Trauma System: burn care
- *Documents:* [American Burn Association Clinical Practice Guidelines on Burn Shock Resuscitation](https://doi.org/10.1093/jbcr/irad125) (2024)
- <sub>`plasti-214`, checked by an AI acting as a specialist</sub>

**Which pain plan for an adult's daily burn dressing changes?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* opioid plus acetaminophen before care / add ketamine or a nerve block / add anxiety drug or distraction methods / change to a long-wearing dressing
- *It depends on:* pain at rest and with care, opioid tolerance or use disorder, kidney function and age, airway status, dressing size, anxiety
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ABA: acute burn pain
- *Documents:* [American Burn Association Guidelines on the Management of Acute Pain in the Adult Burn…](https://doi.org/10.1093/jbcr/iraa119) (2020)
- <sub>`plasti-215`, checked by an AI acting as a specialist</sub>

**Check eye pressure during fluid resuscitation of a patient with a burned, swollen face?**

- *When:* Monitor · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* check now and repeat over the first day / urgent eye team review / release tight lids at once if pressure is high or vision is threatened
- *It depends on:* burn size, deep face burn, total fluid and albumin, bulging or tight lids, pupil response, hours since burn
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ABA: burn shock resuscitation
- *Documents:* [American Burn Association Clinical Practice Guidelines on Burn Shock Resuscitation](https://doi.org/10.1093/jbcr/irad125) (2024); [Evaluation of novel guidelines for management of burn patients at risk of orbital compartment…](https://doi.org/10.1080/01676830.2026.2730251) (2026)
- <sub>`plasti-216`, checked by an AI acting as a specialist</sub>

**Open the abdomen when bladder pressure climbs during burn resuscitation?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* cut fluids and deepen sedation / release trunk burns / drain fluid by catheter / open the abdomen
- *It depends on:* bladder pressure trend, urine output, ventilator pressures, total fluid given, trunk burns, response to sedation
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ABA: burn shock resuscitation; DoD Joint Trauma System: burn care
- *Documents:* [American Burn Association Clinical Practice Guidelines on Burn Shock Resuscitation](https://doi.org/10.1093/jbcr/irad125) (2024); [Burn Care, 10 June 2025](https://jts.health.mil/assets/docs/cpgs/Burn_Care_CPG_10_June_2025_ID12_v1.3.pdf) (2025)
- <sub>`plasti-043`, checked by an AI acting as a specialist</sub>

**Transfuse red cells at a low or a higher hemoglobin level in a burned adult?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* wait for the low threshold / transfuse earlier for heart disease or active bleeding / limit blood draws and add iron before transfusing
- *It depends on:* hemoglobin trend, burn size, active or expected surgical bleeding, heart disease, shock or low oxygen, patient beliefs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ABA: blood transfusion in burn care
- *Documents:* [American Burn Association Clinical Practice Guideline on Blood Product Transfusion in Burn Care](https://doi.org/10.1093/jbcr/iraf021) (2025)
- <sub>`plasti-218`, checked by an AI acting as a specialist</sub>

**Move to comfort care when a large burn stays open after weeks of full treatment?**

- *When:* Monitor · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* continue full treatment / continue with a set review date / no new organ support / comfort-focused care
- *It depends on:* open area left, organs failing, repeated infections, donor skin left, known wishes, family view
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ACS: trauma palliative care
- <sub>`plasti-266`, draft</sub>

</details>

<details>
<summary><b>Microsurgical flap</b> (14)</summary>

**Offer a long free flap operation to a frail older adult, or choose simpler cover?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* free flap after fitness is improved / local or regional flap / skin graft or dermal template / dressings or prosthesis
- *It depends on:* frailty score, heart and lung disease, nutrition and muscle mass, walking and self-care, what the flap would restore, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-256`, draft</sub>

**Offer a hand transplant, or prostheses, after loss of both hands?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* prostheses and therapy / transplant center assessment / nerve and muscle surgery for better prosthesis control
- *It depends on:* both hands or one, prosthesis trial, infection or cancer history, kidney function, drug-taking reliability, support and goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* OPTN: vascularized composite transplant
- <sub>`plasti-220`, checked by an AI acting as a specialist</sub>

**Which flap to rebuild a jaw after cancer or radiation bone death?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* leg bone flap / shoulder blade or hip bone flap / plate with soft tissue flap / no bone rebuild
- *It depends on:* length and site of bone loss, leg artery scan, skin and lining lost, wish for dental implants, frailty and outlook, past neck surgery or radiation
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: head and neck cancers
- <sub>`plasti-221`, checked by an AI acting as a specialist</sub>

**Offer a face transplant, or more standard operations, after severe facial loss?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* more standard flaps / prosthesis / transplant center assessment / no further surgery
- *It depends on:* eyelid lip and nose function lost, earlier repairs, cancer or infection history, kidney function, mental health and support, reliability with lifelong drugs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* OPTN: vascularized composite transplant
- <sub>`plasti-268`, draft</sub>

**Add aspirin or a heparin drip to keep a free flap open?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* preventive heparin alone / add aspirin / heparin infusion after a revised clot
- *It depends on:* clot found during surgery, vessel quality, preventive heparin already given, drain output and hemoglobin, head and neck or breast site, kidney function
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ERAS: head and neck free flap surgery
- <sub>`plasti-222`, checked by an AI acting as a specialist</sub>

**Which clot plan for a free flap in a patient with past clots or a clotting disorder?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* standard preventive heparin / full-dose or infusion heparin with hematology / choose a flap without vessel joining / delay surgery
- *It depends on:* clot type and date, clotting disorder found, current blood thinner, bleeding risk, estrogen or tamoxifen use, non-free-flap choice
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-223`, checked by an AI acting as a specialist</sub>

**Give a vasopressor or more fluid for low blood pressure after free flap surgery?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* fluid bolus / low-dose vasopressor / check for bleeding and transfuse / reduce epidural or sedation
- *It depends on:* blood pressure trend, urine output, fluid balance, hemoglobin and drain output, flap signal, epidural or sedation
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-066`, checked by an AI acting as a specialist</sub>

**Take a free flap back to surgery when its color or signal changes?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* return to surgery now / release stitches and recheck in minutes / fix position and pressure then recheck in minutes
- *It depends on:* color and refill, Doppler or oxygen trend, hours since surgery, swelling, blood pressure, dressing or position
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- *Also faced in:* [Ear, nose and throat](ear-nose-and-throat.md)
- <sub>`plasti-044`, checked by an AI acting as a specialist</sub>

**Use leeches for a blue congested flap or replanted finger when no vein can be repaired?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* return to surgery for vein revision / medicinal leeches with antibiotic and blood counts / release stitches and elevate
- *It depends on:* refill speed and color, findings at re-exploration, hemoglobin, transfusion consent, antibiotic cover, days since surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: medicinal leeches
- <sub>`plasti-065`, checked by an AI acting as a specialist</sub>

**Which cover after a free flap has died?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* clean up and second free flap / local or regional flap / skin graft, vacuum dressing or slow healing / amputation or implant removal
- *It depends on:* reason for failure, exposed bone vessel or implant, infection, vessels left, fitness and nutrition, cancer treatment date
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-224`, checked by an AI acting as a specialist</sub>

**Keep a free flap patient in intensive care overnight, or send to a trained ward?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* intensive care / step-down unit / ward with trained flap nurses
- *It depends on:* flap site, airway swelling or tracheostomy, heart and lung disease, bleeding or low pressure, nurse skill in flap checks, operation length
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ERAS: head and neck free flap surgery
- *Also faced in:* [Ear, nose and throat](ear-nose-and-throat.md)
- <sub>`plasti-264`, draft</sub>

**Space out hourly flap checks after the first days, or keep them hourly?**

- *When:* Monitor · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* space out checks / keep hourly checks / rely on a continuous monitor with fewer bedside checks
- *It depends on:* days since surgery, earlier flap trouble, flap visible or buried, vessel quality, clotting disorder, monitor signal stable
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ERAS: head and neck free flap surgery
- <sub>`plasti-265`, draft</sub>

**Call the surgeon now when the flap's Doppler sound is faint, or recheck first?**

- *When:* Monitor · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Call the surgeon now / A second nurse checks at once, then call / Recheck in minutes after fixing the probe
- *It depends on:* color and warmth, refill speed, swelling or firmness, hours since surgery, probe position and battery, neck or limb position
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-296`, draft</sub>

**Let a patient lower the leg for the first time after a leg flap today?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start short timed sessions today / Wait another day or two / Stop and raise the leg, then retry tomorrow
- *It depends on:* days since surgery, flap color when lowered, swelling, vein join used, bone fixation, wrap available
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-297`, draft</sub>

</details>

<details>
<summary><b>Missed burn clinic visits</b> (1)</summary>

**Is this patient likely enough to miss burn follow-up to set up extra help now?**

- *When:* Hand over and follow up · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Book a ride or local nurse / Video visits with photos / Usual booking with reminders
- *It depends on:* distance and transport, housing, past missed visits, phone and language, drug or alcohol use, helper at home
- *AI:* ■ acts. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-294`, draft</sub>

</details>

<details>
<summary><b>Nerve injury</b> (11)</summary>

**Which test first for an adult's limp arm after a high-energy crash?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* MRI of the neck and arm nerves / CT myelogram when root tearing is likely or MRI is unclear / nerve tests at three to four weeks plus MRI
- *It depends on:* days since injury, which muscles work, eyelid droop, neck injury, metal implants, pulse
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: plexopathy
- <sub>`plasti-225`, checked by an AI acting as a specialist</sub>

**Bridge this nerve gap with the patient's own nerve, donor nerve or a tube?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* own nerve graft / processed donor nerve / tube for a short sensory gap / nerve transfer instead when the gap is long or late
- *It depends on:* gap length, sensory or motor nerve, wound bed, donor site cost, age, time since injury and distance to muscle
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: Avance label
- *Documents:* [AVANCE (acellular nerve allograft-arwx) prescribing information](https://www.fda.gov/media/189971/download) (2025); [Clinical Practice Guideline: The Treatment of Peripheral Nerve Injuries](https://doi.org/10.3238/arztebl.m2024.0071) (2024)
- <sub>`plasti-046`, checked by an AI acting as a specialist</sub>

**Explore a numb or weak hand after a clean cut now, or wait for recovery?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* explore within days / nerve ultrasound first when loss is partial or unclear / hand clinic recheck within a week when feeling is only dulled
- *It depends on:* depth and site of cut, exact feeling and movement lost, tendon or artery injury, days since injury, glass or knife, reliable exam
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-045`, checked by an AI acting as a specialist</sub>

**Nerve graft, nerve transfer or tendon transfer for a high arm nerve injury months later?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* graft at the injury site / nerve transfer close to the muscle / tendon transfer / therapy and splints alone
- *It depends on:* months since injury, distance from injury to muscle, healthy donor nerves, muscle signals on needle test, joint stiffness, age
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Clinical Practice Guideline: The Treatment of Peripheral Nerve Injuries](https://doi.org/10.3238/arztebl.m2024.0071) (2024)
- <sub>`plasti-226`, checked by an AI acting as a specialist</sub>

**Operate early on an adult's arm nerves torn near the neck, or wait for recovery?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* surgery within weeks when roots are torn / repeat exams for about three months, then surgery / explore now for a sharp open wound / tendon or muscle transfer when late
- *It depends on:* root tearing on scan, open or stretch injury, weeks since injury, recovery on repeat exams, needle test, other injuries
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-227`, checked by an AI acting as a specialist</sub>

**Operate on a baby's birth-related arm weakness, or keep watching?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* therapy and monthly exam / image and refer to a nerve surgeon now / nerve graft or transfer surgery
- *It depends on:* age in months, elbow and wrist movement, hand function, eyelid droop, recovery trend
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* Canadian OBPI Working Group: obstetrical brachial plexus injury
- <sub>`plasti-047`, checked by an AI acting as a specialist</sub>

**Release or move shoulder muscles in a child whose arm stays stiff after a birth nerve injury?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* stretching and splints / botulinum toxin with a cast / tendon release or transfer / bone rotation surgery in an older child
- *It depends on:* age, outward rotation, joint shape on MRI or ultrasound, hand-to-mouth function, therapy so far, muscle strength
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-228`, checked by an AI acting as a specialist</sub>

**Release the ulnar nerve at the elbow in place, or move it forward?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* night splint and activity change / release in place / release and move the nerve forward / trim the bony bump
- *It depends on:* nerve slipping over the bone on bending, hand muscle wasting, nerve test result, earlier surgery, elbow deformity or arthritis, months of symptoms
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- *Also faced in:* [Orthopedics and sports medicine](orthopedics-and-sports-medicine.md)
- <sub>`plasti-229`, checked by an AI acting as a specialist</sub>

**Which treatment for a painful nerve lump in an amputation stump?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* nerve block with drug and socket changes / move the nerve end into a muscle nerve / wrap or bury the nerve end in muscle / nerve stimulator
- *It depends on:* pain at one tender point, relief from a nerve block, socket fit, phantom pain, drugs tried, fitness for surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* VA/DoD: lower limb amputation rehabilitation; ASIPP: peripheral nerve stimulation for chronic pain
- *Documents:* [Targeted Muscle Reinnervation Treats Neuroma and Phantom Pain in Major Limb Amputees: A…](https://doi.org/10.1097/sla.0000000000003088) (2019); [Clinical Practice Guideline: The Treatment of Peripheral Nerve Injuries](https://doi.org/10.3238/arztebl.m2024.0071) (2024); [Comprehensive Evidence-Based Guidelines for Implantable Peripheral Nerve Stimulation (PNS) in…](https://pubmed.ncbi.nlm.nih.gov/39565237/) (2024)
- <sub>`plasti-230`, checked by an AI acting as a specialist</sub>

**Offer nerve release surgery for chronic migraine that persists despite preventive drugs?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* more drug treatment with neurology / test nerve block first / nerve release surgery / no surgery
- *It depends on:* neurologist-confirmed diagnosis, headache days per month, one fixed trigger site, relief from nerve block or toxin, drugs tried, medication overuse
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASPS: migraine headache surgery
- <sub>`plasti-273`, draft</sub>

**Re-explore tonight for numbness or weakness found just after hand or arm surgery?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* loosen dressings and recheck once the block wears off / return to surgery tonight / urgent ultrasound, then explore within days
- *It depends on:* nerve block still active, tight dressing or swelling, exact nerve lost, nerve seen intact at surgery, severe pain, pulse
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-231`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Office surgery emergency</b> (1)</summary>

**Call an ambulance from the office surgery suite, or keep watching the patient?**

- *When:* Monitor · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Call the ambulance now / Treat and recheck in minutes with set limits / Arrange direct hospital admission today
- *It depends on:* oxygen and blood pressure, alertness, bleeding or swelling, numbing drug dose given, staff and kit on site, hospital distance
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* American Society of Plastic Surgeons: office surgery safety; ASA: office-based anesthesia
- <sub>`plasti-310`, draft</sub>

</details>

<details>
<summary><b>Patient photos</b> (1)</summary>

**Is this patient's permission good enough to post or teach with the photos?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Use as agreed / Ask again with a clear form / Keep only in the medical record
- *It depends on:* signed form wording, face or tattoo visible, child or adult, sedated when asked, place of use, permission withdrawn
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* HHS: HIPAA and patient photos; American Society of Plastic Surgeons: ethics
- <sub>`plasti-309`, draft</sub>

</details>

<details>
<summary><b>Pressure injury</b> (4)</summary>

**Divert stool with a colostomy before a flap near the anus?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* better bowel program first / colostomy then flap / flap without diversion / colostomy for care and comfort without flap
- *It depends on:* wound soiling, bowel program results, distance from anus, spinal cord injury level, past flap failure, patient wishes and life expectancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Paralyzed Veterans of America: pressure ulcers in spinal cord injury
- <sub>`plasti-232`, checked by an AI acting as a specialist</sub>

**Offer flap surgery for a deep pelvic pressure wound, or keep to dressings?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* dressings and pressure relief / fix risks then flap / debride and stage flap
- *It depends on:* bone infection, nutrition, spasm control, smoking, turning support, prior recurrence
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NPIAP: pressure injuries; WHS: pressure ulcers
- *Documents:* [Prevention and Treatment of Pressure Ulcers/Injuries: The International Guideline, Fourth…](https://www.guidelinecentral.com/insights/june-2025-npiap-pressureulcersinjuries-guideline-timeline/) (2025)
- *Also faced in:* [Rehabilitation medicine](rehabilitation-medicine.md)
- <sub>`plasti-048`, checked by an AI acting as a specialist</sub>

**Which step when a pressure wound flap opens or breaks down?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* off-load and dress / return to surgery to clean and move flap again / treat bone infection then new flap / stop at long-term dressings
- *It depends on:* days since surgery, blood or infection, bone infection on sample, sitting or shear, spasm and nutrition, tissue left for another flap
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Paralyzed Veterans of America: pressure ulcers in spinal cord injury
- <sub>`plasti-234`, checked by an AI acting as a specialist</sub>

**When may a patient start sitting again after a pressure wound flap?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start short timed sitting today / Wait another week flat / Go back to bed rest and call the surgeon
- *It depends on:* weeks since surgery, wound edges dry and closed, skin color after a short sit, muscle spasm, cushion and bed on hand
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Paralyzed Veterans of America: pressure injury after spinal cord injury
- <sub>`plasti-312`, draft</sub>

</details>

<details>
<summary><b>Severe frostbite</b> (6)</summary>

**Amputate frostbitten toes early or wait for a clear line?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* wait weeks to months / early limited removal guided by scan / urgent removal for infection
- *It depends on:* wet infection or sepsis, bone scan or MR angiography, weeks since injury, pain, housing, diabetes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ABA: severe frostbite; Wilderness Medical Society: frostbite
- *Documents:* [American Burn Association Clinical Practice Guidelines on the Treatment of Severe Frostbite](https://doi.org/10.1093/jbcr/irad022) (2024); [Wilderness Medical Society Clinical Practice Guidelines for the Prevention and Treatment of…](https://doi.org/10.1177/10806032231222359) (2024)
- <sub>`plasti-050`, checked by an AI acting as a specialist</sub>

**Drain frostbite blisters, or leave them?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* leave whole and protect / drain clear blisters and dress / remove torn blisters and dress
- *It depends on:* clear or bloody fluid, tension or already torn, joint movement, infection signs, still in the field, tetanus status
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Wilderness Medical Society: frostbite
- *Documents:* [Wilderness Medical Society Clinical Practice Guidelines for the Prevention and Treatment of…](https://doi.org/10.1177/10806032231222359) (2024)
- <sub>`plasti-235`, checked by an AI acting as a specialist</sub>

**Give a clot-dissolving drug for frostbite with no blood flow after rewarming?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* clot-dissolving drug / iloprost / clot-dissolving drug followed by iloprost / rewarming and wound care alone
- *It depends on:* hours since rewarming, blood flow scan, bleeding risk or recent injury, refreezing, joints affected, adult or child
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ABA: severe frostbite; FDA: Aurlumyn label
- *Documents:* [American Burn Association Clinical Practice Guidelines on the Treatment of Severe Frostbite](https://doi.org/10.1093/jbcr/irad022) (2024); [FDA Approves First Medication to Treat Severe Frostbite](https://www.fda.gov/news-events/press-announcements/fda-approves-first-medication-treat-severe-frostbite) (2024)
- *Also faced in:* [Emergency medicine](emergency-medicine.md)
- <sub>`plasti-049`, checked by an AI acting as a specialist</sub>

**Give iloprost for severe frostbite when care starts more than a day after thawing?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* iloprost / iloprost plus hyperbaric oxygen / wound care alone and wait for a line
- *It depends on:* hours since thawing, blood flow scan, blister level, bleeding risk, hyperbaric chamber access, infection
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Wilderness Medical Society: frostbite; FDA: Aurlumyn label
- *Documents:* [Wilderness Medical Society Clinical Practice Guidelines for the Prevention and Treatment of…](https://doi.org/10.1177/10806032231222359) (2024); [FDA Approves First Medication to Treat Severe Frostbite](https://www.fda.gov/news-events/press-announcements/fda-approves-first-medication-treat-severe-frostbite) (2024)
- <sub>`plasti-236`, checked by an AI acting as a specialist</sub>

**Which clot or vessel drug for a child with severe frostbite after rewarming?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* iloprost outside its adult label / clot-dissolving drug / both in sequence / wound care alone
- *It depends on:* age and weight, hours since rewarming, blood flow scan, depth and joints affected, head injury or bleeding, access to monitoring
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [A Frostbite Treatment Guideline for Pediatric Patients](https://doi.org/10.1093/jbcr/iraf166) (2025); [Frostbite in Children: A Case Series and Development of a New Iloprost-Driven Protocol: Les…](https://doi.org/10.1177/22925503261424890) (2026)
- <sub>`plasti-237`, checked by an AI acting as a specialist</sub>

**Discharge a patient without housing whose frostbite is still healing?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* medical respite bed / stay in hospital / shelter with outreach nurse visits
- *It depends on:* wound depth, shelter tonight, risk of refreezing, ability to walk and dress wounds, substance use, follow-up access
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* Local policy
- <sub>`plasti-238`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Skin cancer reconstruction</b> (7)</summary>

**Cover bare skull after scalp cancer removal with a template, local flap or free flap?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* drill bone or place dermal template then graft / local scalp flap with graft / free flap / dressings alone for comfort
- *It depends on:* bone covering left, defect size, clear edges, radiation past or planned, frailty and anesthesia risk, smoking
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASPS: reconstruction after skin cancer removal; NCCN: squamous cell skin cancer
- <sub>`plasti-239`, checked by an AI acting as a specialist</sub>

**Cover this nose defect with a forehead flap, local flap or skin graft?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* heal by itself or skin graft / local nasal flap / staged forehead flap with cartilage / prosthetic nose
- *It depends on:* size and subunit, cartilage or lining missing, clear edges, smoking or past radiation, able to have staged surgery, wish for simplest care
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASPS: reconstruction after skin cancer removal
- <sub>`plasti-240`, checked by an AI acting as a specialist</sub>

**Rebuild the face right after skin cancer removal, or wait for clear margins?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* close now if margins clear / temporary cover and wait / skin graft now and flap later / let it heal by itself
- *It depends on:* margin status, tumor type and recurrence, site, defect size, patient fitness, exposed bone or cartilage
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASPS: reconstruction after skin cancer removal; NCCN: squamous cell skin cancer
- <sub>`plasti-051`, checked by an AI acting as a specialist</sub>

**Repair a facial nerve branch cut or removed with cancer the same day?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* join or graft nerve in same operation / nerve transfer / eye protection and static lift / later muscle transfer
- *It depends on:* branch and gap length, weakness before surgery, clear nerve edge, eye closure, planned radiation, age and outlook
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: head and neck cancers
- <sub>`plasti-241`, checked by an AI acting as a specialist</sub>

**Which repair for a full-thickness lip defect after cancer removal?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* direct closure / lip-switch flap / sliding local flaps / free flap
- *It depends on:* share of lip lost, mouth corner involved, denture or mouth opening needs, past radiation, neck surgery planned, frailty
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: head and neck cancers
- <sub>`plasti-242`, checked by an AI acting as a specialist</sub>

**Operate for comfort on a bleeding or smelly tumor wound that cannot be cured?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* wound care and odor control / palliative radiation or drug treatment / remove and cover with the simplest flap or graft / stop bleeding through the artery
- *It depends on:* bleeding pain and smell, expected months of life, tumor near a large vessel, drug or radiation options, fitness, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-267`, draft</sub>

**Act tonight on a dark or swollen tip of a facial flap?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* release stitches or drain blood now / return to operating room / leeches for blue congestion / dressings and wait for a clear line once stable
- *It depends on:* hours since surgery, blue or white color, refill, blood under flap, tight stitches or kinked stalk, smoking
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-243`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Skin graft care</b> (2)</summary>

**Take down the first skin graft dressing today, or wait?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Take it down today / Open a window to look / Wait for the planned day
- *It depends on:* days since surgery, smell or soaking, fever, graft site and movement, sheet or mesh graft, vacuum dressing used
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-292`, draft</sub>

**Leave, trim or replace a stuck or soaked dressing on a skin donor site?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Leave it and trim loose edges / Drain the fluid and reseal / Remove it and change the dressing type
- *It depends on:* days since surgery, fluid under the dressing, smell or green color, pain, edges lifting, age and skin quality
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-293`, draft</sub>

</details>

<details>
<summary><b>Smoke inhalation</b> (7)</summary>

**Intubate a patient with face burns or smoke exposure before transfer?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* intubate now / look with a scope and recheck often / transfer awake with an airway-skilled escort
- *It depends on:* hoarse voice or noisy breathing, burns inside the mouth, burn size and expected fluid, alertness, transfer time, scope view of the throat
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ABA: advanced burn life support
- <sub>`plasti-244`, checked by an AI acting as a specialist</sub>

**Look down the airway with a scope to confirm smoke injury?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* bronchoscopy within the first day / treat on history and exam / chest CT plus bronchoscopy if unsure
- *It depends on:* enclosed-space fire, soot or voice change, oxygen need, already intubated, carbon monoxide level, stability
- *AI:* ● recommends. Today: early research
- *Guidance to check:* DoD Joint Trauma System: burn care
- <sub>`plasti-245`, checked by an AI acting as a specialist</sub>

**Add inhaled heparin for a ventilated patient with confirmed smoke injury?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* no inhaled heparin, repeat airway clearance / inhaled heparin with a bronchodilator / add inhaled acetylcysteine as well
- *It depends on:* grade of injury on scope, bleeding risk or low platelets, wheeze, ventilator filter blockage, casts or plugs, local protocol
- *AI:* ● recommends. Today: early research
- *Guidance to check:* DoD Joint Trauma System: burn care
- *Documents:* [Burn Care, 10 June 2025](https://jts.health.mil/assets/docs/cpgs/Burn_Care_CPG_10_June_2025_ID12_v1.3.pdf) (2025); [Nebulized Heparin in Burn Patients with Inhalation Trauma-Safety and Feasibility](https://doi.org/10.3390/jcm9040894) (2020)
- <sub>`plasti-246`, checked by an AI acting as a specialist</sub>

**Do a tracheostomy early in a ventilated patient with smoke injury and neck or face burns?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* keep the mouth tube and try to extubate / tracheostomy through unburned skin / graft the neck first then tracheostomy
- *It depends on:* neck burn depth, expected weeks on ventilator, planned face surgery, tube problems, airway swelling, survival outlook
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-247`, checked by an AI acting as a specialist</sub>

**Give a cyanide antidote or hyperbaric oxygen after smoke exposure in a closed space?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* high-flow oxygen alone / hydroxocobalamin plus oxygen / hyperbaric oxygen once stable
- *It depends on:* carbon monoxide level, lactate, coma or seizure, low blood pressure, pregnancy, hours since exposure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACEP: carbon monoxide poisoning; FDA: Cyanokit label
- *Documents:* [New Clinical Policy for Adult Patients with Acute Carbon Monoxide Poisoning (ACEP Now article)](https://www.acepnow.com/article/new-clinical-policy-for-adult-patients-with-acute-carbon-monoxide-poisoning/) (2025)
- <sub>`plasti-248`, checked by an AI acting as a specialist</sub>

**Refer for an artificial lung (veno-venous ECMO) when smoke injury makes oxygen dangerously low?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* face-down positioning and optimal ventilation / refer for ECMO now / time-limited trial of ECMO with set review / comfort-focused care
- *It depends on:* oxygen level on best ventilator settings, days ventilated, burn size and survival chance, bleeding and planned surgery, other organ failure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ELSO: adult respiratory failure
- <sub>`plasti-249`, checked by an AI acting as a specialist</sub>

**Remove a breathing tube placed before transfer once the burned patient reaches the burn center?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* remove the tube today / look with a scope then decide / keep the tube until swelling peaks and falls
- *It depends on:* reason for intubation, lip and airway swelling on scope, burn size and expected fluid, alertness, air leak around the tube, surgery due
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`plasti-250`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Toxic epidermal necrolysis</b> (2)</summary>

**Move a patient with drug-related skin peeling to a burn unit or ICU tonight?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* burn unit / ICU here with skin and eye teams / dermatology ward with twice-daily checks
- *It depends on:* skin area detached, rate of spread, age, blood urea and glucose, eye and airway involvement, stability
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* Society of Dermatology Hospitalists: Stevens-Johnson syndrome and toxic epidermal necrolysis
- *Documents:* [Society of Dermatology Hospitalists supportive care guidelines for the management of…](https://doi.org/10.1016/j.jaad.2020.02.066) (2020)
- <sub>`plasti-053`, checked by an AI acting as a specialist</sub>

**Leave loose skin in place, or remove it and cover the wounds, in toxic epidermal necrolysis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* leave skin and use nonstick dressings / remove loose or infected skin and use synthetic or donor cover / long-wearing silver dressings
- *It depends on:* percent detached, skin still attached as a cover, infection signs, pain and dressing tolerance, clotting, days since onset
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ABA: toxic epidermal necrolysis; Society of Dermatology Hospitalists: Stevens-Johnson syndrome supportive care
- *Documents:* [Society of Dermatology Hospitalists supportive care guidelines for the management of…](https://doi.org/10.1016/j.jaad.2020.02.066) (2020)
- <sub>`plasti-251`, checked by an AI acting as a specialist</sub>

</details>

## Documents behind this page

112 of 310 decisions name a document. When one of these changes, the decisions that use it need another look.

<details>
<summary>See all 87 documents</summary>

| Document | From | Decisions | How far AI read it |
| :--- | :--- | ---: | :--- |
| [Parameters of Care For Evaluation and Treatment of Individuals with Cleft Lip/Palate and/or Other Craniofacial Conditions](https://acpacares.org/wp-content/uploads/2025/02/2024-ACPA_ParametersOfCare_Final.pdf) (2024) | ACPA | 10 | AI opened the full text |
| [Postmastectomy Breast Reconstruction in Patients with Non-Metastatic Breast Cancer: An Ontario Health (Cancer Care Ontario) Clinical Practice Guideline](https://doi.org/10.3390/curroncol32060357) (2025) | Ontario Health (Cancer Care Ontario) | 9 | AI opened the full text |
| [American Burn Association Clinical Practice Guidelines on Burn Shock Resuscitation](https://doi.org/10.1093/jbcr/irad125) (2024) | ABA | 6 | AI read the summary |
| [Guidelines for Burn Patient Referral](https://ameriburn.org/burnreferral) (2025) | ABA | 5 | AI saw it only in search results |
| [Burn Care, 10 June 2025](https://jts.health.mil/assets/docs/cpgs/Burn_Care_CPG_10_June_2025_ID12_v1.3.pdf) (2025) | DoD Joint Trauma System | 4 | AI saw it only in search results |
| [AAOS Clinical Practice Guidelines for Carpal Tunnel Syndrome: Synopsis and Practice Implications](https://doi.org/10.1007/s11606-026-10968-5) (2026) | AAOS (synopsis) | 3 | AI read the summary |
| [Breast Implant-Associated Malignancies: Current Recommendations for Workup and Management](https://doi.org/10.1097/prs.0000000000012796) (2026) | Plastic and Reconstructive Surgery (review) | 3 | AI read the summary |
| [Clinical Practice Guideline: The Treatment of Peripheral Nerve Injuries](https://doi.org/10.3238/arztebl.m2024.0071) (2024) | German guideline group | 3 | AI read the summary |
| [What to Know About Breast Implants](https://www.fda.gov/consumers/consumer-updates/5-things-know-about-breast-implants) (2023) | FDA | 3 | AI saw it only in search results |
| [Wilderness Medical Society Clinical Practice Guidelines for the Prevention and Treatment of Frostbite: 2024 Update](https://doi.org/10.1177/10806032231222359) (2024) | Wilderness Medical Society | 3 | AI read the summary |
| [ACR Appropriateness Criteria® Acute Hand and Wrist Trauma](https://doi.org/10.1016/j.jacr.2019.02.029) (2019) | ACR | 2 | AI read the summary |
| [American Burn Association Clinical Practice Guideline on Blood Product Transfusion in Burn Care](https://doi.org/10.1093/jbcr/iraf021) (2025) | ABA | 2 | AI read the summary |
| [American Burn Association Clinical Practice Guidelines on the Treatment of Severe Frostbite](https://doi.org/10.1093/jbcr/irad022) (2024) | ABA | 2 | AI read the summary |
| [American Society of Plastic Surgeons Evidence-Based Clinical Practice Guideline Revision: Reduction Mammaplasty](https://doi.org/10.1097/prs.0000000000008860) (2022) | ASPS | 2 | AI read the summary |
| [Antibiotic prophylaxis in injury: an American Association for the Surgery of Trauma Critical Care Committee clinical consensus document](https://doi.org/10.1136/tsaco-2023-001304) (2024) | AAST | 2 | AI saw it only in search results |
| [Barcelona Consensus Paper on Reconstructive Lymphedema Surgery: A Delphi Study](https://doi.org/10.1097/prs.0000000000012201) (2026) | International Delphi panel | 2 | AI read the summary |
| [FDA Approves First Medication to Treat Severe Frostbite](https://www.fda.gov/news-events/press-announcements/fda-approves-first-medication-treat-severe-frostbite) (2024) | FDA | 2 | AI saw it only in search results |
| [Microsurgical treatment of lower extremity lymphedema: An umbrella systematic review supporting the American Venous Forum and the American Vein and Lymphatic Society clinical practice guidelines on management of lymphedema](https://doi.org/10.1016/j.jvsv.2026.102520) (2026) | AVF/AVLS | 2 | AI opened the full text |
| [Parameters of care for craniosynostosis](https://scholars.mssm.edu/en/publications/parameters-of-care-for-craniosynostosis-4/) | Multidisciplinary US meeting | 2 | AI saw it only in search results |
| [Patient-Reported and Functional Outcomes After Revision Amputation and Replantation of Digit Amputations: The FRANCHISE Multicenter International Retrospective Cohort Study](https://doi.org/10.1001/jamasurg.2019.0418) (2019) | Trial group (JAMA Surgery) | 2 | AI read the summary |
| [Postmastectomy Radiation Therapy: An ASTRO/ASCO/SSO Clinical Practice Guideline](https://doi.org/10.1016/j.prro.2025.05.001) (2025) | ASTRO/ASCO/SSO | 2 | AI read the summary |
| [RECELL approval summary, PMA BP170122/575](https://fda.gov/media/175574/download) (2023) | FDA | 2 | AI saw it only in search results |
| [Society of Dermatology Hospitalists supportive care guidelines for the management of Stevens-Johnson syndrome/toxic epidermal necrolysis in adults](https://doi.org/10.1016/j.jaad.2020.02.066) (2020) | Society of Dermatology Hospitalists | 2 | AI read the summary |
| [Statement on Patient Safety During Gluteal Fat Grafting Endorsed by the International Society for Aesthetic Plastic Surgery (ISAPS), American Society of Plastic Surgeons (ASPS), the Aesthetic Society, the Plastic Surgery Foundation (PSF), the Aesthetic Surgery Education and Research Foundation (ASERF), the International Society of Plastic Regenerative Surgeons (ISPRES), the International Federation for Adipose Therapeutics and Science (IFATS) and](https://doi.org/10.1007/s00266-023-03282-6) (2023) | ISAPS/ASPS/The Aesthetic Society and others | 2 | AI saw it only in search results |
| [The Impact of Velopharyngeal Surgery on the Polysomnographic Parameters After Cleft Palate Repair](https://doi.org/10.1097/scs.0000000000004295) (2018) | Cohort (J Craniofac Surg) | 2 | AI read the summary |
| [The Third American Society of Regional Anesthesia and Pain Medicine Practice Advisory on Local Anesthetic Systemic Toxicity: Executive Summary 2017](https://doi.org/10.1097/aap.0000000000000720) (2018) | ASRA | 2 | AI read the summary |
| [UPDATE: Reports of Squamous Cell Carcinoma (SCC) in the Capsule Around Breast Implants - FDA Safety Communication](https://www.fda.gov/medical-devices/safety-communications/update-reports-squamous-cell-carcinoma-scc-capsule-around-breast-implants-fda-safety-communication) (2023) | FDA | 2 | AI saw it only in search results |
| [Xiaflex prescribing information](https://www.accessdata.fda.gov/drugsatfda_docs/label/2021/125338s117lbl.pdf) (2021) | FDA | 2 | AI saw it only in search results |
| [A Comparison of Teleburn to In-Person Consultation of Pediatric Patients in a Children's Emergency Department](https://doi.org/10.1093/jbcr/irae011) (2024) | Children's hospital cohort | 1 | AI read the summary |
| [A Frostbite Treatment Guideline for Pediatric Patients](https://doi.org/10.1093/jbcr/iraf166) (2025) | Single children's hospital | 1 | AI read the summary |
| [A systematic review of patient outcomes for primary pediatric flexor tendon repairs](https://doi.org/10.1016/j.jham.2024.100062) (2024) | Review (J Hand Microsurg) | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Breast Implant Evaluation: Update 2025](https://doi.org/10.1016/j.jacr.2026.01.013) (2026) | ACR | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Female Breast Cancer Screening: 2025 Update](https://doi.org/10.1016/j.jacr.2025.08.044) (2025) | ACR | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Soft Tissue Masses: 2022 Update](https://doi.org/10.1016/j.jacr.2023.02.009) (2023) | ACR (radiology) | 1 | AI read the summary |
| [AVANCE (acellular nerve allograft-arwx) prescribing information](https://www.fda.gov/media/189971/download) (2025) | FDA | 1 | AI saw it only in search results |
| [Acellular Dermal Matrix (ADM) Products Used in Implant-Based Breast Reconstruction Differ in Complication Rates: FDA Safety Communication](https://cacmap.fda.gov/medical-devices/safety-communications/acellular-dermal-matrix-adm-products-used-implant-based-breast-reconstruction-differ-complication) (2021) | FDA | 1 | AI saw it only in search results |
| [Actionable, Revised (v.3), and Amplified American Burn Association Triage Tables for Mass Casualties: A Civilian Defense Guideline](https://doi.org/10.1093/jbcr/iraa050) (2020) | ABA | 1 | AI read the summary |
| [American Academy of Orthopaedic Surgeons/ASSH Clinical Practice Guideline Summary Management of Carpal Tunnel Syndrome](https://doi.org/10.5435/jaaos-d-24-01179) (2025) | AAOS/ASSH | 1 | AI opened the full text |
| [American Burn Association Guidelines on the Management of Acute Pain in the Adult Burn Patient: A Review of the Literature, a Compilation of Expert Opinion, and Next Steps](https://doi.org/10.1093/jbcr/iraa119) (2020) | ABA | 1 | AI read the summary |
| [Annual Safety Update for the Pediatric Advisory Committee (PAC), Epicel (cultured epidermal autografts), HDE BH 990200/94](https://fda.gov/media/178539/download) | FDA | 1 | AI saw it only in search results |
| [Anticancer Agents and Their Impact on Breast Reconstruction: A Guide for Plastic Surgeons Based on Systematic Review and Expert Consensus](https://doi.org/10.1097/prs.0000000000012325) (2026) | US multidisciplinary expert panel | 1 | AI read the summary |
| [Applying the 2005 Caprini Score to Plastic Surgery Patients: A Quality Improvement Project](https://doi.org/10.1097/SAP.0000000000003484) (2023) | Plastic surgery quality project | 1 | AI read the summary |
| [Artificial Intelligence Risk Prediction Tools for Alloplastic Breast Reconstruction](https://doi.org/10.1097/PRS.0000000000012124) (2025) | Memorial Sloan Kettering cohort | 1 | AI read the summary |
| [Best Practices Guideline for the Pathologic Diagnosis of Breast Implant-Associated Anaplastic Large-Cell Lymphoma](https://doi.org/10.1200/JCO.19.02778) (2020) | Expert pathology panel (J Clin Oncol) | 1 | AI read the summary |
| [CDC Clinical Practice Guideline for Prescribing Opioids for Pain - United States, 2022](https://doi.org/10.15585/mmwr.rr7103a1) (2022) | CDC | 1 | AI opened the full text |
| [CDRH Statement: CDRH's Continued Commitment to Breast Implant Safety](https://www.fda.gov/medical-devices/medical-devices-news-and-events/cdrh-statement-cdrhs-continued-commitment-breast-implant-safety) (2024) | FDA | 1 | AI saw it only in search results |
| [Clinical Practice Guideline: Improving Nasal Form and Function after Rhinoplasty](https://doi.org/10.1177/0194599816683153) (2017) | AAO-HNS | 1 | AI read the summary |
| [Comprehensive Evidence-Based Guidelines for Implantable Peripheral Nerve Stimulation (PNS) in the Management of Chronic Pain: From the American Society Of Interventional Pain Physicians (ASIPP)](https://pubmed.ncbi.nlm.nih.gov/39565237/) (2024) | ASIPP | 1 | AI read the summary |
| [Critical Care in Pregnancy](https://www.guidelinecentral.com/guideline/41860/) (2019) | ACOG | 1 | AI saw it only in search results |
| [Determination That Oxandrin (Oxandrolone) Tablets, 2.5 Milligrams and 10 Milligrams, Were Withdrawn From Sale for Reasons of Safety or Effectiveness](https://regulations.justia.com/regulations/fedreg/2023/09/13/2023-19796.html) (2023) | FDA (Federal Register) | 1 | AI saw it only in search results |
| [Development and external validation of a mortality prediction model for polytrauma burn patients](https://doi.org/10.1016/j.burns.2026.108268) (2027) | ABA registry model study | 1 | AI read the summary |
| [Evaluation of novel guidelines for management of burn patients at risk of orbital compartment syndrome](https://doi.org/10.1080/01676830.2026.2730251) (2026) | Single-institution study | 1 | AI read the summary |
| [FDA approves pediatric indication for NexoBrid for treatment of thermal burns](https://www.healio.com/news/dermatology/20240820/fda-approves-pediatric-indication-for-nexobrid-for-treatment-of-thermal-burns) (2024) | Healio (FDA approval news) | 1 | AI saw it only in search results |
| [Final Local Coverage Determinations (LCDs) for Certain Skin Substitutes Withdrawn](https://cms.gov/newsroom/fact-sheets/upcoming-update-final-local-coverage-determinations-lcds-certain-skin-substitutes) (2025) | CMS | 1 | AI saw it only in search results |
| [Frostbite in Children: A Case Series and Development of a New Iloprost-Driven Protocol: Les engelures chez les enfants : une série de cas et l'élaboration d'un nouveau protocole faisant appel à l'iloprost](https://doi.org/10.1177/22925503261424890) (2026) | Canadian hospital group | 1 | AI read the summary |
| [Global vascular guidelines on the management of chronic limb-threatening ischemia](https://doi.org/10.1016/j.jvs.2019.02.016) (2019) | Global Vascular Guidelines (SVS and partners) | 1 | AI read the summary |
| [Guidelines for Burn Patient Referral: Advice on Transfer and Consultation](https://burncenters.com/wp-content/uploads/2026/02/EmergTrtmtBurns_LgPoster_BRCA_DIG.pdf) (2026) | American Burn Association text on Burn and Reconstructive Centers of America poster | 1 | AI saw it only in search results |
| [Guidelines for Monitoring and Management of Pediatric Patients Before, During, and After Sedation for Diagnostic and Therapeutic Procedures](https://doi.org/10.1542/peds.2019-1000) (2019) | AAP | 1 | AI read the summary |
| [Guidelines on interventions to enhance healing of foot ulcers in people with diabetes (IWGDF 2023 update)](https://doi.org/10.1002/dmrr.3644) (2024) | IWGDF | 1 | AI read the summary |
| [Health-Related Quality-of-Life Outcomes for Upper Blepharoplasty and Blepharoptosis Surgery: A Report by the American Academy of Ophthalmology](https://doi.org/10.1016/j.ophtha.2025.07.014) (2025) | AAO | 1 | AI read the summary |
| [Higher Admission Frailty Scores Predict Increased Mortality, Morbidity, and Healthcare Utilization in the Elderly Burn Population](https://doi.org/10.1093/jbcr/irab221) (2022) | US burn center cohort | 1 | AI read the summary |
| [Increased Prophylactic Enoxaparin Dosing Is Associated With Improved Achievement of Target anti-Xa Levels; Implementation of the Western Trauma Association Venous-Thromboembolism Guidelines](https://doi.org/10.1016/j.jss.2025.12.032) (2026) | Burn and trauma center using Western Trauma Association guidelines | 1 | AI read the summary |
| [Infectious Diseases Society of America 2026 Guidance on the Treatment of Antimicrobial-Resistant Gram-Negative Infections](https://doi.org/10.1093/cid/ciag481) (2026) | IDSA | 1 | AI read the summary |
| [Lipedema World Alliance Delphi Consensus-Based Position Paper on the Definition and Management of Lipedema: Results from the 2023 Lipedema World Congress in Potsdam](https://doi.org/10.1038/s41467-025-68232-z) (2026) | Lipedema World Alliance | 1 | AI read the summary |
| [Mallinckrodt Receives FDA Label Update for StrataGraft Xenotransplantation Requirements](https://dermatologytimes.com/view/mallinckrodt-receives-fda-label-update-for-stratagraft-xenotransplantation-requirements) | Dermatology Times (FDA label news) | 1 | AI saw it only in search results |
| [Management of gynecomastia in adolescence and adults: the clinical practice guidelines from the Italian Society of Andrology and Sexual Medicine (SIAMS)](https://doi.org/10.1007/s40618-026-02915-2) (2026) | SIAMS (Italy) | 1 | AI read the summary |
| [Maximizing hand function following zone II flexor tendon repair: A systematic review and meta-analysis of rehabilitation strategies](https://doi.org/10.1016/j.jham.2024.100152) (2024) | Review (J Hand Microsurg) | 1 | AI read the summary |
| [Medical Management Guidelines for Hydrogen Fluoride](https://wwwn.cdc.gov/TSp/MMG/MMGDetails.aspx?mmgid=1142&toxid=250) | ATSDR | 1 | AI saw it only in search results |
| [Nebulized Heparin in Burn Patients with Inhalation Trauma-Safety and Feasibility](https://doi.org/10.3390/jcm9040894) (2020) | Randomized trial group | 1 | AI saw it only in search results |
| [New Clinical Policy for Adult Patients with Acute Carbon Monoxide Poisoning (ACEP Now article)](https://www.acepnow.com/article/new-clinical-policy-for-adult-patients-with-acute-carbon-monoxide-poisoning/) (2025) | ACEP | 1 | AI saw it only in search results |
| [Plagiocephaly Severity Scale to Aid in Clinical Treatment Recommendations](https://doi.org/10.1097/scs.0000000000003520) (2017) | Cohort (J Craniofac Surg) | 1 | AI read the summary |
| [Position Statement on Gender Surgery for Children and Adolescents](https://www.plasticsurgery.org/documents/health-policy/positions/2026-gender-surgery-children-adolescents.pdf) (2026) | ASPS | 1 | AI saw it only in search results |
| [Predicting burn mortality: score accuracies and Revised Baux Score recalibration](https://doi.org/10.1093/jbcr/irag189) (2026) | Quebec burn cohort | 1 | AI read the summary |
| [Prevention and Treatment of Pressure Ulcers/Injuries: The International Guideline, Fourth Edition](https://www.guidelinecentral.com/insights/june-2025-npiap-pressureulcersinjuries-guideline-timeline/) (2025) | NPIAP/EPUAP/PPPIA | 1 | AI saw it only in search results |
| [Q2 2026 AI/ML FDA Clearances and De Novos](https://innolitics.com/articles/q-ai-ml-fda-clearances-and-de-novos/) (2026) | Innolitics (FDA device news) | 1 | AI saw it only in search results |
| [Rayvolve 510(k) K260378](https://fda.innolitics.com/device/K260378) (2026) | FDA record (Innolitics) | 1 | AI saw it only in search results |
| [Risk Prediction of Implant Loss following Implant-Based Breast Reconstruction: A Population-Based Study](https://doi.org/10.1097/PRS.0000000000011929) (2025) | Dutch Breast Implant Registry study | 1 | AI read the summary |
| [Screening for Breast Cancer: US Preventive Services Task Force Recommendation Statement](https://doi.org/10.1001/jama.2024.5534) (2024) | USPSTF | 1 | AI read the summary |
| [Society for Perioperative Assessment and Quality Improvement (SPAQI) Consensus Statement on Perioperative Smoking Cessation](https://doi.org/10.1213/ane.0000000000004508) (2020) | SPAQI | 1 | AI read the summary |
| [Surgery, Needle Fasciotomy, or Collagenase Injection for Dupuytren Contracture : A Randomized Controlled Trial](https://doi.org/10.7326/m23-1485) (2024) | Trial (Annals of Internal Medicine) | 1 | AI read the summary |
| [Surgical Infection Society Guidelines for Antibiotic Use in Patients with Traumatic Facial Fractures](https://doi.org/10.1089/sur.2020.107) (2021) | Surgical Infection Society | 1 | AI read the summary |
| [Targeted Muscle Reinnervation Treats Neuroma and Phantom Pain in Major Limb Amputees: A Randomized Clinical Trial](https://doi.org/10.1097/sla.0000000000003088) (2019) | Trial (Annals of Surgery) | 1 | AI read the summary |
| [The Management of Posttraumatic Stress Disorder and Acute Stress Disorder: Synopsis of the 2023 U.S. Department of Veterans Affairs and U.S. Department of Defense Clinical Practice Guideline](https://doi.org/10.7326/m23-2757) (2024) | VA/DoD | 1 | AI read the summary |
| [The effect of mandibular distraction osteogenesis on airway obstruction and polysomnographic parameters in children with Robin sequence](https://doi.org/10.1016/j.jcms.2018.05.030) (2018) | Cohort (J Craniomaxillofac Surg) | 1 | AI read the summary |
| [The evaluation of suspected child physical abuse](https://doi.org/10.1542/peds.2015-0356) (2015) | AAP | 1 | AI read the summary |
| [(Current recommendations for congenital melanocytic nevi)](https://doi.org/10.1007/s00105-023-05134-5) (2023) | German dermatology review | 1 | AI read the summary |
| [(Interpretation of 2025 American Academy of Orthopaedic Surgeons (AAOS) on Management of Acute Compartment Syndrome Evidence-Based Clinical Practice Guideline)](https://doi.org/10.7507/1002-1892.202603087) (2026) | AAOS (summary by others) | 1 | AI read the summary |

</details>

## Shared with other specialties

These decisions come up here too. Each is kept once, on the page of the specialty that usually makes it.

- Plate a broken lower jaw or use wiring or a soft diet? ([Dental and oral health](dental-and-oral-health.md))
- Add an immune drug to supportive care for toxic epidermal necrolysis? ([Dermatology](dermatology.md))
- Is a fast-growing painful ulcer pyoderma gangrenosum rather than infection? ([Dermatology](dermatology.md))
- Intubate early after a facial burn or smoke exposure when breathing is still comfortable? ([Emergency medicine](emergency-medicine.md))
- Explore in the operating room now or image first when necrotizing infection is suspected? ([General surgery and trauma](general-surgery-and-trauma.md))
- Which operation for a baby with one fused skull suture: endoscopic strip or open remodeling? ([Neurosurgery and spine](neurosurgery-and-spine.md))
- Cast or screw a scaphoid fracture through the waist or upper end? ([Orthopedics and sports medicine](orthopedics-and-sports-medicine.md))
- Explore the radial nerve now, or wait, when the wrist drops after a humerus fracture? ([Orthopedics and sports medicine](orthopedics-and-sports-medicine.md))
- Inject steroid again, or release the pulley, for a trigger finger that has come back? ([Orthopedics and sports medicine](orthopedics-and-sports-medicine.md))
- Offer surgery now, or a splint or steroid injection first, for carpal tunnel syndrome? ([Orthopedics and sports medicine](orthopedics-and-sports-medicine.md))
- Operate on thumb base arthritis, and by bone removal, fusion or implant? ([Orthopedics and sports medicine](orthopedics-and-sports-medicine.md))
- Try to save this badly injured leg, or amputate early? ([Orthopedics and sports medicine](orthopedics-and-sports-medicine.md))
- Wash out a swollen, bent finger tonight, or start antibiotics and watch? ([Orthopedics and sports medicine](orthopedics-and-sports-medicine.md))
- Start propranolol for a baby's hemangioma, or watch it? ([Pediatrics and newborn care](pediatrics-and-newborn-care.md))
- When to let a patient sit again after a sitting-bone wound has healed without surgery? ([Rehabilitation medicine](rehabilitation-medicine.md))
