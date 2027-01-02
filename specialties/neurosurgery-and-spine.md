# Neurosurgery and spine

[← Heart, chest and vascular surgery](heart-chest-and-vascular-surgery.md) · [All specialties](README.md) · [Plastic surgery and burns →](plastic-surgery-and-burns.md)

[Studies, code and data for this specialty](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/library/landscape/specialties/neurosurgery-and-spine.md)

**321 decisions across 58 clinical problems.** Open a problem to see its decisions, in order of care.

■ AI acts, a clinician checks samples: 1 · ● AI recommends, the clinician decides: 60 · ▲ AI informs, the clinician decides: 260

AI might help with 314 of these. The other 7 rest on human judgment.

> **Research only. No clinician has reviewed it. Never use it for patient care.** AI wrote it. Each decision says how far it has been checked.

<details>
<summary><b>Adult spinal deformity</b> (4)</summary>

**Offer major corrective surgery for adult spinal deformity, or a smaller option?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Nonoperative program / Decompression alone / Short fusion / Long corrective fusion
- *It depends on:* leg against back pain, forward lean on standing X-ray, frailty, bone density, smoking and nutrition, patient goals and home support
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AO Spine: alignment planning in adult spinal deformity; AO Spine: osteoporosis in adult spinal deformity
- *Documents:* [AO Spine Clinical Practice Recommendations: Sagittal Alignment Assessment and Planning in…](https://doi.org/10.1177/21925682261452195) (2026); [AO Spine Clinical Practice Recommendations: Evaluation, Implications and Management of…](https://doi.org/10.1177/21925682251357200) (2026)
- <sub>`neuros-072`, checked by an AI acting as a specialist</sub>

**Add protection at the top of a long spine fusion to prevent collapse above it?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Standard screws only / Ligament straps or tethers / Hooks or cement at the top levels
- *It depends on:* bone density at the top level, planned correction, top level chosen, age, muscle quality, earlier fusion
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AO Spine: proximal junctional failure prevention
- *Documents:* [AO Spine Clinical Practice Recommendations: Proximal Junctional Kyphosis and Failure Prevention](https://doi.org/10.1177/21925682261482063) (2026)
- <sub>`neuros-073`, checked by an AI acting as a specialist</sub>

**Which correction target for forward lean in an older adult having deformity surgery?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Partial correction set for age / Correction matched to pelvic shape / Full correction to young adult values
- *It depends on:* age and hip motion, pelvic shape, current lean, bone density, levels to fuse, earlier fusion
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AO Spine: alignment planning in adult spinal deformity; AO Spine: proximal junctional failure prevention
- *Documents:* [AO Spine Clinical Practice Recommendations: Proximal Junctional Kyphosis and Failure Prevention](https://doi.org/10.1177/21925682261482063) (2026); [AO Spine Clinical Practice Recommendations: Sagittal Alignment Assessment and Planning in…](https://doi.org/10.1177/21925682261452195) (2026)
- <sub>`neuros-074`, checked by an AI acting as a specialist</sub>

**Reoperate when the spine bends or breaks just above a long fusion?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch with standing X-rays / Bone treatment and brace / Urgent extension of the fusion with decompression
- *It depends on:* leg weakness or gait change, angle trend, screw pull-out or fracture, skin over the implant, pain, bone density and frailty
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`neuros-075`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Arachnoid cyst</b> (1)</summary>

**Operate on a brain arachnoid cyst found in a child, or leave it alone?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch with exams and MRI if change / Endoscopic opening / Open surgical opening / Shunt when openings fail
- *It depends on:* head growth, headache with swollen optic nerves, blocked fluid flow, cyst size and site, bleeding in or beside the cyst, contact sport
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`neuros-272`, draft</sub>

</details>

<details>
<summary><b>Benign brain tumors</b> (8)</summary>

**Block a meningioma's blood supply by embolization the day or days before removal?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Surgery without embolization / Embolization then surgery / Catheter angiogram first, then decide
- *It depends on:* tumor size and site, feeding arteries the surgeon can't reach early, shared supply to eye or facial nerve, swelling, kidney function, bleeding risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SNIS: head, neck and brain tumor embolization
- *Documents:* [Meningioma: International Consortium on Meningiomas consensus review on scientific advances…](https://doi.org/10.1093/neuonc/noae082) (2024)
- <sub>`neuros-076`, checked by an AI acting as a specialist</sub>

**Remove a colloid cyst found by chance, or watch it?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch with MRI and a warning plan / Endoscopic removal / Open removal / Shunt both ventricles when removal is unsafe
- *It depends on:* cyst size, ventricle size, headaches, age, bright or dark on MRI, position in the third ventricle
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* Local policy
- <sub>`neuros-077`, checked by an AI acting as a specialist</sub>

**Remove a craniopharyngioma fully, or remove part and add radiation?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Partial removal plus radiation / Complete removal / Cyst drainage or catheter first / BRAF and MEK drugs first for the papillary type
- *It depends on:* contact with the hypothalamus, age, vision, pituitary function, blocked spinal fluid flow, BRAF mutation in the papillary type
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`neuros-078`, checked by an AI acting as a specialist</sub>

**Remove a meningioma that grows into a venous sinus completely, or leave a remnant?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Leave the sinus part and watch / Leave the sinus part and add radiosurgery / Complete removal with sinus repair
- *It depends on:* sinus open or fully blocked, side veins on venogram, patient age, tumor grade signs, remnant size safe for radiosurgery, symptoms
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: central nervous system cancers
- *Documents:* [Meningioma: International Consortium on Meningiomas consensus review on scientific advances…](https://doi.org/10.1093/neuonc/noae082) (2024)
- <sub>`neuros-079`, checked by an AI acting as a specialist</sub>

**Remove, radiate or watch a meningioma found by chance?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch with MRI / Surgical removal / Radiosurgery
- *It depends on:* size and growth, swelling around it, symptoms or seizures, location near vessels or optic nerve, age, life expectancy
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* NCCN: central nervous system cancers
- *Documents:* [Meningioma: International Consortium on Meningiomas consensus review on scientific advances…](https://doi.org/10.1093/neuonc/noae082) (2024); [EANO guideline on the diagnosis and management of meningiomas](https://doi.org/10.1093/neuonc/noab150) (2021)
- <sub>`neuros-001`, checked by an AI acting as a specialist</sub>

**Which treatment for a meningioma that grows back after surgery or radiation?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch with MRI / Second operation / Radiosurgery or divided-dose radiation / Trial or drug treatment
- *It depends on:* grade and gene markers, growth speed, earlier radiation dose, nearness to optic nerve or brainstem, symptoms, age and fitness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: central nervous system cancers
- *Documents:* [Meningioma: International Consortium on Meningiomas consensus review on scientific advances…](https://doi.org/10.1093/neuonc/noae082) (2024)
- <sub>`neuros-080`, checked by an AI acting as a specialist</sub>

**Stop a progestin or other hormone in a patient found to have a meningioma?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop it and repeat MRI before surgery / Switch to a nonhormonal or low-exposure option / Continue with MRI checks / Stop and operate when sight is at risk
- *It depends on:* which hormone, years of use, tumor size and growth, threat to sight, reason for the hormone, other birth control or menopause options
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: medroxyprogesterone label
- *Documents:* [Recommendations on the management of meningioma and sex hormone therapy: the results of a…](https://orbi.uliege.be/bitstream/2268/327688/1/brain%20and%20spine%202025.pdf) (2025)
- <sub>`neuros-081`, checked by an AI acting as a specialist</sub>

**Stop, space out or continue MRI checks of an untreated meningioma that has stayed the same size?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Yearly MRI / Longer gaps between scans / Stop scans and return if symptoms appear
- *It depends on:* age and life expectancy, years of stability, calcium in the tumor, swelling, nearness to a venous sinus or optic nerve, hormone use
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* NCCN: central nervous system cancers
- *Documents:* [Meningioma: International Consortium on Meningiomas consensus review on scientific advances…](https://doi.org/10.1093/neuonc/noae082) (2024)
- <sub>`neuros-082`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Brain abscess and empyema</b> (5)</summary>

**Drain a brain abscess by needle, remove it whole, or give antibiotics alone?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Needle drainage plus antibiotics / Open removal plus antibiotics / Antibiotics alone with early repeat MRI
- *It depends on:* size and number, depth and near a ventricle, alertness, germ already known, fragments or fungus, bleeding risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [European society of Clinical Microbiology and Infectious Diseases guidelines on diagnosis and…](https://doi.org/10.1016/j.cmi.2023.08.016) (2024)
- <sub>`neuros-083`, checked by an AI acting as a specialist</sub>

**Open the skull or use burr holes for pus in the subdural space?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Emergency craniotomy / Burr holes / Drainage plus sinus or ear surgery in one session
- *It depends on:* alertness trend, spread along the midline, swelling, sinus or ear source, child or adult, repeat after failed drainage
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`neuros-084`, checked by an AI acting as a specialist</sub>

**Give dexamethasone for swelling around a brain abscess?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No steroid / Short course for dangerous swelling / Urgent drainage first
- *It depends on:* drowsiness or herniation signs, swelling and shift on scan, sample already taken, fungal or immune risk, surgery timing, diabetes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [European society of Clinical Microbiology and Infectious Diseases guidelines on diagnosis and…](https://doi.org/10.1016/j.cmi.2023.08.016) (2024)
- <sub>`neuros-085`, checked by an AI acting as a specialist</sub>

**Hold antibiotics until a brain abscess has been sampled?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Hold and sample soon / Start now and sample soon / Start now when sampling will be delayed
- *It depends on:* sepsis, falling alertness, hours to surgery, abscess near rupture, immune problem, blood culture results
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [European society of Clinical Microbiology and Infectious Diseases guidelines on diagnosis and…](https://doi.org/10.1016/j.cmi.2023.08.016) (2024)
- <sub>`neuros-086`, checked by an AI acting as a specialist</sub>

**Remove an infected skull bone flap, or clean the wound and keep it?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Remove the flap and replace later / Wash out and keep the flap / Antibiotics alone for skin infection only
- *It depends on:* pus under the bone, bone changes on CT, weeks since surgery, past radiation, germ, fever or meningitis
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`neuros-087`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Brain aneurysm</b> (11)</summary>

**Screen close relatives of a patient with a ruptured brain aneurysm using a vessel scan?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* No screening / One noninvasive vessel scan / Repeat scans every few years
- *It depends on:* number of affected first-degree relatives, polycystic kidney or connective tissue disease, smoking, blood pressure, age, willingness to have repair
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SNIS: unruptured cerebral aneurysms; AHA/ASA: unruptured intracranial aneurysms
- *Documents:* [Management of unruptured cerebral aneurysms: a report of the SNIS standards and guidelines…](https://doi.org/10.1136/jnis-2026-026362) (2026)
- <sub>`neuros-002`, checked by an AI acting as a specialist</sub>

**Does this unruptured aneurysm carry enough rupture risk to repair it?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Watch with scheduled scans plus blood pressure and smoking control / Repair at a high-volume center / Vessel wall MRI or team review before deciding
- *It depends on:* size and location, irregular shape or growth, wall enhancement on MRI, age and life expectancy, blood pressure and smoking, earlier bleed from another aneurysm
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* SNIS: unruptured cerebral aneurysms; AHA/ASA: unruptured intracranial aneurysms
- *Documents:* [Management of unruptured cerebral aneurysms: a report of the SNIS standards and guidelines…](https://doi.org/10.1136/jnis-2026-026362) (2026)
- <sub>`neuros-003`, checked by an AI acting as a specialist</sub>

**Choose a flow diverter, coils or a clip for an unruptured wide-neck or giant aneurysm?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Flow diverter stent / Coils with stent or balloon / Device inside the sac / Surgical clip or bypass
- *It depends on:* size, neck and site, branch artery from the sac, safety of two antiplatelet drugs, pressure on nerves, age, center volume
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SNIS: unruptured cerebral aneurysms; AHA/ASA: unruptured intracranial aneurysms
- *Documents:* [Management of unruptured cerebral aneurysms: a report of the SNIS standards and guidelines…](https://doi.org/10.1136/jnis-2026-026362) (2026)
- <sub>`neuros-088`, checked by an AI acting as a specialist</sub>

**Close an infected brain aneurysm now, or give antibiotics and rescan?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Antibiotics with repeat vessel scans in days / Coil or glue the artery / Surgical removal or trapping
- *It depends on:* ruptured or not, size change on antibiotics, planned heart valve surgery, site on a far branch, anticoagulant need, clot with mass effect
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: infective endocarditis
- *Documents:* [Vascular Graft Infections, Mycotic Aneurysms, and Endovascular Infections: A Scientific…](https://doi.org/10.1161/cir.0000000000000457) (2016)
- <sub>`neuros-089`, checked by an AI acting as a specialist</sub>

**Give an anticoagulant to a patient with an untreated brain aneurysm?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Give it and control blood pressure / Repair the aneurysm first, then give it / Use an alternative such as appendage closure
- *It depends on:* strength of the reason for it, aneurysm size and growth, earlier bleed, blood pressure, falls, chance of repairing first
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: unruptured intracranial aneurysms
- <sub>`neuros-090`, checked by an AI acting as a specialist</sub>

**Repair an unruptured aneurysm urgently when it causes a new droopy eye or severe headache?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Admit and repair within a day or so / Finish the search for bleeding, then repair on this admission / Transfer tonight to an aneurysm center
- *It depends on:* time since onset, pupil size, aneurysm site and growth, CT and spinal fluid for blood, blood thinner use, age and fitness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: unruptured intracranial aneurysms
- <sub>`neuros-091`, checked by an AI acting as a specialist</sub>

**Treat an unruptured aneurysm found during pregnancy, or wait until after delivery?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Wait and repair after birth / Repair now for growth or symptoms / Plan the birth jointly and image without contrast
- *It depends on:* size and growth, new symptoms, weeks of pregnancy, radiation and antiplatelet effects on the baby, blood pressure, planned birth
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: unruptured intracranial aneurysms
- <sub>`neuros-092`, checked by an AI acting as a specialist</sub>

**Treat every aneurysm in one session when one of several has bled?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Treat only the one that bled, others later / Treat all in one session if safe / Watch the small ones with yearly scans
- *It depends on:* which one bled on CT and 3D angiogram, clinical grade, sites reachable by one approach, brain swelling, age, size of the others
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: aneurysmal subarachnoid hemorrhage
- *Documents:* [Multiple intracranial aneurysms: An international consensus statement](https://doi.org/10.1016/j.bas.2026.106091) (2026)
- <sub>`neuros-093`, checked by an AI acting as a specialist</sub>

**Which scan, and how often, for a small brain aneurysm that is being watched?**

- *When:* Monitor · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* MR angiogram without contrast on a set schedule / CT angiogram instead / Catheter angiogram for change or doubt / Stop scans when repair would never be offered
- *It depends on:* size and shape, site, growth on earlier scans, smoking and blood pressure, kidney function and metal implants, age and life expectancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SNIS: unruptured cerebral aneurysms
- *Documents:* [Management of unruptured cerebral aneurysms: a report of the SNIS standards and guidelines…](https://doi.org/10.1136/jnis-2026-026362) (2026)
- <sub>`neuros-094`, checked by an AI acting as a specialist</sub>

**Retreat a coiled aneurysm that has partly reopened on follow-up imaging?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch with repeat scans / Add coils or a stent / Flow diverter / Surgical clip
- *It depends on:* remnant size and growth, earlier rupture, aneurysm site and neck, age, antiplatelet tolerance, time since coiling
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: aneurysmal subarachnoid hemorrhage; SNIS: unruptured cerebral aneurysms
- *Documents:* [Management of unruptured cerebral aneurysms: a report of the SNIS standards and guidelines…](https://doi.org/10.1136/jnis-2026-026362) (2026); [2023 Guideline for the Management of Patients With Aneurysmal Subarachnoid Hemorrhage: A…](https://doi.org/10.1161/str.0000000000000436) (2023)
- <sub>`neuros-062`, checked by an AI acting as a specialist</sub>

**Who tells the patient about an aneurysm seen by chance, and arranges the clinic visit?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Ordering doctor tells the patient and refers / Radiology sends it straight to an aneurysm clinic / A tracking nurse calls until a visit is booked
- *It depends on:* who ordered the scan, patient told or not, aneurysm size and site, new headache, family doctor on record, days since the report
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: communication of imaging findings; Joint Commission: critical results
- <sub>`neuros-310`, draft</sub>

</details>

<details>
<summary><b>Brain angiogram and coiling</b> (1)</summary>

**Send home the same day after a planned brain angiogram or aneurysm coiling?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Send home today after observation / Keep overnight on a ward / Keep overnight in a monitored bed
- *It depends on:* wrist or groin site, device placed, new symptoms or headache, antiplatelet tablets in hand, adult at home, travel time to help
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SNIS: aneurysm treatment care
- <sub>`neuros-309`, draft</sub>

</details>

<details>
<summary><b>Brain metastases</b> (9)</summary>

**Is expected survival long enough to offer open surgery for a brain metastasis?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Surgical removal then radiosurgery / Radiosurgery alone / Brain-active drug with close MRI / Steroids and comfort-focused care
- *It depends on:* cancer type and gene markers, performance status, number of brain tumors, cancer outside the brain, age, symptoms from swelling
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ASCO/SNO/ASTRO: treatment of brain metastases
- *Documents:* [Treatment for Brain Metastases: ASCO-SNO-ASTRO Guideline](https://doi.org/10.1200/jco.21.02314) (2022); [Survival in Patients With Brain Metastases: Summary Report on the Updated Diagnosis-Specific…](https://doi.org/10.1200/JCO.20.01255) (2020)
- <sub>`neuros-262`, draft</sub>

**Remove a cerebellar metastasis first, or drain fluid first, when it blocks fluid flow?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Early tumor removal with steroids / Ventricular drain then removal / Endoscopic opening or shunt plus radiosurgery / Comfort-focused care
- *It depends on:* drowsiness and its trend, ventricle size, tumor size, response to steroids, number of metastases, blood thinner use
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CNS: metastatic brain tumors
- <sub>`neuros-095`, checked by an AI acting as a specialist</sub>

**Remove a large brain metastasis, or use radiosurgery alone?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Surgery then cavity radiosurgery / Radiosurgery before surgery / Radiosurgery alone, single or divided / Brain-active drug with close MRI
- *It depends on:* size, swelling and symptoms, location, tissue diagnosis needed, number of lesions, body disease control and driver gene
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO/SNO/ASTRO: treatment of brain metastases; CNS: metastatic brain tumors
- *Documents:* [Treatment for Brain Metastases: ASCO-SNO-ASTRO Guideline](https://doi.org/10.1200/jco.21.02314) (2022); [Radiation Therapy for Brain Metastases: An ASTRO Clinical Practice Guideline](https://doi.org/10.1016/j.prro.2022.02.003) (2022)
- <sub>`neuros-004`, checked by an AI acting as a specialist</sub>

**Remove the largest of several brain metastases and radiate the rest?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Remove one and give radiosurgery to all / Radiosurgery to all without surgery / Brain-active drug with close MRI / Whole-brain radiation
- *It depends on:* size and swelling of the largest, symptoms, number and total volume, cancer control elsewhere, brain-active drug available, function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO/SNO/ASTRO: treatment of brain metastases; CNS: metastatic brain tumors
- *Documents:* [Treatment for Brain Metastases: ASCO-SNO-ASTRO Guideline](https://doi.org/10.1200/jco.21.02314) (2022); [Radiation Therapy for Brain Metastases: An ASTRO Clinical Practice Guideline](https://doi.org/10.1016/j.prro.2022.02.003) (2022)
- <sub>`neuros-096`, checked by an AI acting as a specialist</sub>

**Start a full-dose anticoagulant for a new clot when a brain metastasis has bled?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Full dose after a stable repeat CT / Reduced dose at first / Temporary vena cava filter and rescan / No anticoagulant, with comfort-focused care
- *It depends on:* bleed size and age, tumor type prone to bleeding, clot site and danger, platelets, planned surgery or radiosurgery, kidney function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: blood clots in cancer; ASH: cancer-associated blood clots
- *Documents:* [Venous Thromboembolism Prophylaxis and Treatment in Patients With Cancer: ASCO Guideline Update](https://doi.org/10.1200/jco.23.00294) (2023)
- <sub>`neuros-097`, checked by an AI acting as a specialist</sub>

**Which local treatment when a brain metastasis is growing again after radiosurgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Surgery with or without implanted radiation / Repeat radiosurgery / Laser heat treatment / Steroid or bevacizumab when it is radiation damage / Change the cancer drug and rescan
- *It depends on:* biopsy or perfusion scan result, size and swelling, months since radiation, site depth, cancer control elsewhere, function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CNS: metastatic brain tumors; ASTRO: brain metastases
- <sub>`neuros-098`, checked by an AI acting as a specialist</sub>

**Which patients go on this week's brain tumor meeting list, and which can't wait for it?**

- *When:* Choose treatment · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Add to this week's list / Hold until results are ready / Decide today by phone without the meeting
- *It depends on:* new or changed scan, tissue result ready, pressure symptoms, treatment start date, question for the team, missing images
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACS Commission on Cancer: tumor conferences; NCCN: central nervous system cancers
- <sub>`neuros-319`, draft</sub>

**Who gets the next radiosurgery slot?**

- *When:* Choose treatment · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Treat this week / Keep in date order / Move to another center or machine / Start steroids and rebook
- *It depends on:* tumor size and swelling, growth between scans, days since surgery, new symptoms, next chemotherapy date, number of tumors
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASTRO: brain metastases
- <sub>`neuros-320`, draft</sub>

**Place a scalp reservoir or a shunt when cancer has spread to the brain lining?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Reservoir for drugs / Shunt for pressure relief / Reservoir with a valve that can switch off / Neither, with comfort-focused care
- *It depends on:* raised pressure symptoms, planned drugs into spinal fluid, blocked fluid flow, expected survival, platelets and clotting, belly cancer
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: central nervous system cancers
- <sub>`neuros-099`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Brain vessel malformation</b> (10)</summary>

**Is surgery safe enough to remove a ruptured arteriovenous malformation, or is radiosurgery better?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Surgical removal / Embolization then surgical removal / Radiosurgery / No treatment when every option is too risky
- *It depends on:* size, deep vein drainage, speech or movement area, age, compact or spread-out edges, weakness already left by the bleed
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AHA/ASA: brain arteriovenous malformations
- *Documents:* [Validation of the supplemented Spetzler-Martin grading system for brain arteriovenous…](https://doi.org/10.1227/NEU.0000000000000556) (2015)
- <sub>`neuros-260`, draft</sub>

**Close a dural fistula that drains into brain surface veins within days?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Urgent embolization / Surgical disconnection / Embolization then surgery / Radiosurgery when neither is possible
- *It depends on:* recent bleed, new deficit or confusion, drainage pattern on angiogram, route for a catheter, sinus clot, age
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* SNIS: intracranial dural arteriovenous shunts
- <sub>`neuros-100`, checked by an AI acting as a specialist</sub>

**Embolize a newborn's vein of Galen malformation now, or treat heart failure first?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Heart failure drugs and wait months / Urgent staged embolization / Transfer to an expert center now / Comfort-focused care
- *It depends on:* heart, lung, liver and kidney function, brain injury on MRI, seizures, weight, response to heart failure drugs, travel to an expert center
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AHA: stroke in infants and children
- <sub>`neuros-101`, checked by an AI acting as a specialist</sub>

**Give aspirin or an anticoagulant to a patient with a cavernous malformation who needs it?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Give the indicated drug / Delay until a recent bleed settles and MRI is stable / Choose a non-drug alternative / Remove the lesion first
- *It depends on:* reason for the drug, recent bleed, number and site of lesions, inherited type, kidney function, other bleeding risks
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Alliance to Cure Cavernous Malformation: cavernous malformations
- *Documents:* [Guidelines for the Diagnosis and Clinical Management of Cavernous Malformations of the Brain…](https://doi.org/10.1227/neu.0000000000003459) (2026)
- <sub>`neuros-102`, checked by an AI acting as a specialist</sub>

**Remove a brainstem cavernous malformation after its first bleed, or wait?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Watch and repeat MRI / Surgical removal after a disabling or repeat bleed / Radiosurgery when surgery is too risky
- *It depends on:* number of bleeds, disability and recovery trend, lesion reaches the surface, age, inherited type, surgeon experience
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Alliance to Cure Cavernous Malformation: cavernous malformations
- *Documents:* [Guidelines for the Diagnosis and Clinical Management of Cavernous Malformations of the Brain…](https://doi.org/10.1227/neu.0000000000003459) (2026)
- <sub>`neuros-103`, checked by an AI acting as a specialist</sub>

**Remove a ruptured arteriovenous malformation now, or wait weeks after the bleed?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Remove clot only and return later / Remove clot and lesion together / Wait weeks, repeat angiogram, then treat / Close a weak point by embolization first
- *It depends on:* clot pressure and alertness, aneurysm in or near the lesion, size and depth, speech or movement area, brain swelling, age
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: brain arteriovenous malformations
- <sub>`neuros-104`, checked by an AI acting as a specialist</sub>

**Treat a low-risk dural fistula that only causes a pulsing noise in the ear?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch with repeat vessel scans / Embolization for relief / Self-compression after angiogram check / Radiosurgery
- *It depends on:* no backflow into brain veins on catheter angiogram, effect on sleep and mood, change in the noise, sinus needed for normal drainage, eye pressure
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* SNIS: intracranial dural arteriovenous shunts
- <sub>`neuros-105`, checked by an AI acting as a specialist</sub>

**Treat an arteriovenous malformation that has never bled, or leave it alone?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Observe and treat symptoms / Surgical removal with or without embolization first / Radiosurgery
- *It depends on:* age and life expectancy, size and location, deep vein drainage, linked aneurysm, seizures, pregnancy plans
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AHA/ASA: brain arteriovenous malformations
- *Documents:* [Update on the Statement on Brain AVMs: Despite New Data, Questions Still Unanswered](https://professional.heart.org/en/science-news/management-of-brain-arteriovenous-malformations/commentary) (2017)
- <sub>`neuros-005`, checked by an AI acting as a specialist</sub>

**Try seizure drugs first, or remove a cavernous malformation after a first seizure?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Seizure drug and follow-up / Surgical removal / Laser ablation / Epilepsy center evaluation first
- *It depends on:* proof that seizures start there, recent bleed, site and depth, one or many lesions, drug tolerance, wish to stop drugs or drive
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Alliance to Cure Cavernous Malformation: cavernous malformations
- *Documents:* [Guidelines for the Diagnosis and Clinical Management of Cavernous Malformations of the Brain…](https://doi.org/10.1227/neu.0000000000003459) (2026)
- <sub>`neuros-106`, checked by an AI acting as a specialist</sub>

**Treat again when an arteriovenous malformation is still open three years after radiosurgery?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Wait and repeat imaging / Repeat radiosurgery / Surgical removal of the remnant
- *It depends on:* size left on catheter angiogram, bleed since treatment, radiation change on MRI, first dose, speech or movement area, age
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: brain arteriovenous malformations
- <sub>`neuros-276`, draft</sub>

</details>

<details>
<summary><b>Care after planned brain surgery</b> (5)</summary>

**Is the risk of early bleeding or swelling low enough to skip ICU after a planned craniotomy?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* ICU overnight / Step-down unit with frequent nerve checks / Recovery unit for several hours, then ward
- *It depends on:* breathing tube out and awake on time, new deficit, surgery length and blood loss, age and diabetes, tumor site, blood pressure control
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Postoperative intensive care unit requirements after elective craniotomy](https://doi.org/10.1016/j.wneu.2012.11.068) (2014); [The necessity for routine intensive care unit admission following elective craniotomy for…](https://doi.org/10.3171/2021.12.JNS211799) (2022)
- <sub>`neuros-265`, draft</sub>

**Is a leg clot likely enough after brain surgery to scan without symptoms?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Scan the legs now / Scan only for symptoms / Repeat scans on a schedule while heparin is held
- *It depends on:* leg weakness, tumor type, length of surgery, days in bed, past clot, heparin started or delayed
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCS: clot prevention in neurocritical care; ASH: surgical clot prevention
- <sub>`neuros-322`, draft</sub>

**Scan every patient after a planned craniotomy, or only if the exam changes?**

- *When:* Monitor · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Scan only for a change / Scan the same evening / Scan the next morning before leaving ICU
- *It depends on:* slow waking, new deficit, bleeding during surgery, blood thinner use, exam hard to follow, depth and site of surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`neuros-299`, draft</sub>

**When to space out hourly night checks after an uneventful craniotomy?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Keep hourly checks until morning / Space checks after the first hours / Move to usual ward checks
- *It depends on:* hours since surgery, steady exam, blood pressure control, seizure, confusion or poor sleep, blood thinner timing
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`neuros-300`, draft</sub>

**Send home, to a rehab hospital or to a nursing facility after brain tumor surgery?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home with visits / Rehab hospital / Skilled nursing facility / Home with hospice
- *It depends on:* walking and self-care, thinking and safety, help at home, tumor outlook, radiation start date, able to take part in therapy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAPM&amp;R: cancer rehabilitation; CMS: inpatient rehabilitation coverage
- <sub>`neuros-321`, draft</sub>

</details>

<details>
<summary><b>Cauda equina syndrome</b> (5)</summary>

**Get an emergency spine MRI tonight for back pain with new bladder or saddle symptoms?**

- *When:* Triage · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* MRI now / Transfer now for MRI / Bladder scan and repeat examination before deciding
- *It depends on:* bladder residual volume, saddle numbness, weakness in both legs, anal tone, speed of onset, cancer or infection history
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: low back pain imaging
- *Documents:* [ACR Appropriateness Criteria® Low Back Pain: 2021 Update](https://doi.org/10.1016/j.jacr.2021.08.002) (2021); [Developing Consensus on the Diagnosis and Management of Cauda Equina Syndrome: A Modified…](https://doi.org/10.1016/j.wneu.2026.125446) (2026)
- *Also faced in:* [Orthopedics and sports medicine](orthopedics-and-sports-medicine.md)
- <sub>`neuros-006`, checked by an AI acting as a specialist</sub>

**Which test when cauda equina syndrome is suspected and MRI is unsafe or not available?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Transfer now for MRI / CT myelogram / CT without spinal contrast plus surgeon review
- *It depends on:* bladder residual, saddle feeling, implant type, transfer time, contrast allergy or kidney disease, clotting status
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: low back pain imaging
- *Documents:* [ACR Appropriateness Criteria® Low Back Pain: 2021 Update](https://doi.org/10.1016/j.jacr.2021.08.002) (2021)
- <sub>`neuros-107`, checked by an AI acting as a specialist</sub>

**Operate tonight for confirmed cauda equina compression, or first thing in the morning?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Surgery tonight / First case in the morning with hourly checks / Transfer tonight to a spine center
- *It depends on:* bladder control or retention, hours since onset, weakness trend, saddle sensation, team and imaging readiness, anticoagulant use
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Developing Consensus on the Diagnosis and Management of Cauda Equina Syndrome: A Modified…](https://doi.org/10.1016/j.wneu.2026.125446) (2026)
- *Also faced in:* [Orthopedics and sports medicine](orthopedics-and-sports-medicine.md)
- <sub>`neuros-007`, checked by an AI acting as a specialist</sub>

**Operate urgently for cauda equina compression found after days of established bladder retention?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Urgent decompression at once / Next daytime list with a spine team / No surgery when loss is long fixed and risk is high
- *It depends on:* hours or days since retention began, any remaining saddle or anal feeling, leg strength trend, pain, clotting and fitness, patient wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Developing Consensus on the Diagnosis and Management of Cauda Equina Syndrome: A Modified…](https://doi.org/10.1016/j.wneu.2026.125446) (2026)
- <sub>`neuros-108`, checked by an AI acting as a specialist</sub>

**Get an emergency MRI for urinary retention after lumbar surgery, or place a catheter and wait?**

- *When:* Monitor · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Emergency MRI / Catheter with repeat nerve checks within hours / Reopen without waiting for MRI
- *It depends on:* saddle and anal feeling, leg strength against before surgery, pain out of proportion, drain output, spinal anesthetic and opioid use, prostate disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`neuros-109`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Cervical myelopathy</b> (8)</summary>

**Offer preventive surgery for neck cord compression on MRI without symptoms?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Teach warning signs and recheck / Repeat examination plus electrical tests / Surgery when nerve root signs are present
- *It depends on:* arm nerve root signs, brisk reflexes or subtle gait change, cord signal change, nerve conduction signs, canal size, fall or sport risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CSRS: degenerative cervical myelopathy
- *Documents:* [A Clinical Practice Guideline for the Management of Patients With Degenerative Cervical…](https://journals.sagepub.com/doi/10.1177/2192568217701914) (2017)
- <sub>`neuros-111`, checked by an AI acting as a specialist</sub>

**Is neck cord compression on MRI the cause of this patient's walking and hand problems?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Refer to spine surgery / Nerve studies and blood tests first / Brain and whole-spine MRI
- *It depends on:* hand clumsiness, reflexes, cord signal change, vitamin deficiency risk, nerve study results, tremor or muscle wasting
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CSRS: degenerative cervical myelopathy; ACR: myelopathy imaging
- *Documents:* [AO Spine Clinical Practice Recommendations for Diagnosis and Management of Degenerative…](https://doi.org/10.1177/21925682251331050) (2025); [ACR Appropriateness Criteria® Myelopathy: 2026 Update](https://doi.org/10.1016/j.jacr.2026.06.003) (2026)
- <sub>`neuros-008`, checked by an AI acting as a specialist</sub>

**Decompress a narrowed neck spinal canal from the front or from the back?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* From the front with fusion or disc replacement / From the back with fusion / Laminoplasty that keeps motion / Front and back together
- *It depends on:* number of levels, neck curve and whether it is fixed, main site of compression, neck pain, ossified ligament on CT, bone density and swallowing risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CSRS: degenerative cervical myelopathy; AO Spine: degenerative cervical myelopathy
- *Documents:* [AO Spine Clinical Practice Recommendations for Diagnosis and Management of Degenerative…](https://doi.org/10.1177/21925682251331050) (2025)
- <sub>`neuros-112`, checked by an AI acting as a specialist</sub>

**Decompress the neck before hip, knee or other planned surgery in cervical myelopathy?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Neck surgery first / Planned surgery first with neck protection and pressure control / Delay both for specialist review
- *It depends on:* severity and pace of myelopathy, falls, urgency of the other operation, surgical position, airway plan, pain limiting walking
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CSRS: degenerative cervical myelopathy
- <sub>`neuros-110`, checked by an AI acting as a specialist</sub>

**Offer decompression to a very frail older adult with severe cervical myelopathy?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Decompression with planned rehabilitation / Shorter or less invasive decompression / Supportive care, therapy and fall prevention
- *It depends on:* walking and hand use, pace of decline, frailty score, dementia, lung and heart disease, patient goals
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* CSRS: degenerative cervical myelopathy; AO Spine: degenerative cervical myelopathy
- *Documents:* [AO Spine Clinical Practice Recommendations for Diagnosis and Management of Degenerative…](https://doi.org/10.1177/21925682251331050) (2025)
- <sub>`neuros-113`, checked by an AI acting as a specialist</sub>

**Operate for mild cervical myelopathy, or follow without surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Decompression surgery / Supervised therapy with set recheck / Repeat MRI and examination
- *It depends on:* function score, change over months, neck pain and disability score, cord signal on MRI, gait and falls, age
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CSRS: degenerative cervical myelopathy; AO Spine: mild cervical myelopathy
- *Documents:* [AO Spine Clinical Practice Recommendations for Mild Degenerative Cervical Myelopathy:…](https://doi.org/10.1177/21925682261492222) (2026); [A Clinical Practice Guideline for the Management of Patients With Degenerative Cervical…](https://journals.sagepub.com/doi/10.1177/2192568217701914) (2017)
- *Also faced in:* [Orthopedics and sports medicine](orthopedics-and-sports-medicine.md)
- <sub>`neuros-009`, checked by an AI acting as a specialist</sub>

**Scan again for new shoulder weakness in the days after neck decompression?**

- *When:* Monitor · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Emergency MRI or CT now / Therapy with close strength checks / Return to surgery for a clot or tight nerve opening
- *It depends on:* hours or days since surgery, leg strength and hand function, wound pain or swelling, drain output, implant position, starting strength
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`neuros-114`, checked by an AI acting as a specialist</sub>

**Look for another cause when walking does not improve after neck decompression?**

- *When:* Hand over and follow up · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Repeat neck MRI and X-rays / Nerve studies, blood tests and brain or lower spine MRI / Rehabilitation with a dated recheck
- *It depends on:* months since surgery, early gain then loss, leftover compression on MRI, muscle wasting or twitching, vitamin B12 and copper, lumbar stenosis
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CSRS: degenerative cervical myelopathy; ACR: myelopathy imaging
- *Documents:* [AO Spine Clinical Practice Recommendations for Diagnosis and Management of Degenerative…](https://doi.org/10.1177/21925682251331050) (2025); [ACR Appropriateness Criteria® Myelopathy: 2026 Update](https://doi.org/10.1016/j.jacr.2026.06.003) (2026)
- <sub>`neuros-115`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Cervical spine injury</b> (12)</summary>

**Which first scan should a young child with a possible neck injury have?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Plain X-rays / CT / MRI / No imaging
- *It depends on:* age, alertness, nerve deficit, neck pain, crash or diving mechanism, breathing or circulation problems
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACR: suspected spine trauma in children; CNS: pediatric cervical spine injuries
- *Documents:* [ACR Appropriateness Criteria® Suspected Spine Trauma-Child](https://doi.org/10.1016/j.jacr.2019.02.003) (2019)
- <sub>`neuros-010`, checked by an AI acting as a specialist</sub>

**Is a neck fracture flagged by software on CT likely enough to call a spine surgeon now?**

- *When:* Diagnose · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Keep collar and get urgent read / Keep collar and call spine surgery now / Keep collar and add MRI
- *It depends on:* flag location, midline tenderness, nerve deficit, old fractures or arthritis, stiff fused spine, image quality
- *AI:* ▲ informs. Today: authorized product, such as CINA-CSpine
- *Guidance to check:* ACR: suspected spine trauma; ACS: spine injury best practices
- *Documents:* [ACS TQIP Best Practices Guidelines: Spine Injury](https://ww2.facs.org/media/k45gikqv/spine_injury_guidelines.pdf) (2022)
- <sub>`neuros-011`, checked by an AI acting as a specialist</sub>

**Fix a lower neck fracture-dislocation from the front, back or both?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Front fusion alone / Back fixation alone / Front and back fixation
- *It depends on:* one or both facets dislocated, back ligament injury, disc fragment, age over 60, bone density, cord deficit
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AO Spine: subaxial cervical fractures
- *Documents:* [AO Spine Clinical Practice Recommendations for the Management of Subaxial Spine Fractures](https://doi.org/10.1177/21925682261421911) (2026)
- <sub>`neuros-116`, checked by an AI acting as a specialist</sub>

**Fix a one-sided neck facet fracture without nerve damage, or use a collar?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Collar with upright X-rays / Front fusion / Back fixation
- *It depends on:* fragment size, floating lateral mass, slip on upright X-ray, ligament injury on MRI, arm pain or numbness, ability to attend rechecks
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AO Spine: subaxial cervical fractures
- *Documents:* [AO Spine Clinical Practice Recommendations for the Management of Subaxial Spine Fractures](https://doi.org/10.1177/21925682261421911) (2026)
- <sub>`neuros-117`, checked by an AI acting as a specialist</sub>

**Fix an odontoid fracture in an older adult, or treat in a collar?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Hard collar / Screw fixation from the front / Fusion from the back / Symptom care without a collar in the very frail
- *It depends on:* age and frailty, fracture type and displacement, nerve deficit, bone density, swallowing risk, ability to tolerate a collar
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CNS: acute cervical spine and spinal cord injuries
- <sub>`neuros-063`, checked by an AI acting as a specialist</sub>

**Keep a child in a collar after brief limb weakness when CT and MRI are normal?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Collar and no sport for weeks / Bending X-rays when pain settles then release / Release now with activity advice
- *It depends on:* duration of weakness, neck pain, full motion, MRI timing and quality, sport, repeat symptoms
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CNS: pediatric cervical spine injuries
- <sub>`neuros-118`, checked by an AI acting as a specialist</sub>

**Operate on a neck fracture through a stiff, fused spine when nerves are intact?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Long fixation from the back / Fixation from front and back / Collar or halo in former posture / Comfort-focused care
- *It depends on:* fracture through all columns, displacement, epidural clot on MRI, former neck posture, frailty and lung disease, swallowing
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACS: spine injury best practices
- *Documents:* [ACS TQIP Best Practices Guidelines: Spine Injury](https://ww2.facs.org/media/k45gikqv/spine_injury_guidelines.pdf) (2022)
- <sub>`neuros-119`, checked by an AI acting as a specialist</sub>

**Realign a dislocated neck joint by awake traction before MRI?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Awake traction with X-ray and repeat exams / MRI first then realign / Direct open realignment in surgery
- *It depends on:* alertness and cooperation, cord deficit and trend, skull or second-level fracture, disc fragment risk, minutes to MRI, traction skill on site
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CNS: acute cervical spine and spinal cord injuries; ACS: spine injury best practices
- *Documents:* [ACS TQIP Best Practices Guidelines: Spine Injury](https://ww2.facs.org/media/k45gikqv/spine_injury_guidelines.pdf) (2022)
- <sub>`neuros-120`, checked by an AI acting as a specialist</sub>

**Which treatment for a broken ring of the first or second neck vertebra?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Hard collar / Halo vest / Fusion surgery
- *It depends on:* fracture pattern and spread, crossing ligament injury, slip or angle, second neck fracture, age and lung disease, ability to tolerate a halo
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CNS: acute cervical spine and spinal cord injuries
- <sub>`neuros-121`, checked by an AI acting as a specialist</sub>

**What to do when the skin reddens or breaks under a neck collar?**

- *When:* Monitor · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Refit or change the collar type / Change pads and check skin every shift / Ask the spine team to clear or replace the collar
- *It depends on:* depth of the skin change, collar size and padding, fracture stability, hours of wear left, sweat or wet pads, confused patient pulling at it
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NPIAP: device-related pressure injury; ACS: spine injury best practices
- <sub>`neuros-304`, draft</sub>

**Which step for a loose, painful or weeping halo pin?**

- *When:* Monitor · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Clean and review in clinic within days / Tighten once in clinic / Move the pin / Admit for antibiotics and a scan
- *It depends on:* number of pins affected, days since placement, pus or spreading redness, new neck pain or movement, bone thickness or age, headache or fever
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AANS and CNS: cervical spine injury; Local policy
- <sub>`neuros-305`, draft</sub>

**Take off the collar when an older adult's odontoid fracture has not healed after three months?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stop the collar and recheck with X-rays / Continue the collar for a set time / Fusion from the back
- *It depends on:* movement on bending X-rays, gap or fibrous healing on CT, neck pain, arm or leg signs, frailty, skin or swallowing harm from the collar
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CNS: acute cervical spine and spinal cord injuries
- <sub>`neuros-277`, draft</sub>

</details>

<details>
<summary><b>Chiari malformation</b> (5)</summary>

**Look for a spinal fluid leak before operating when low brain tonsils come with upright headache?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Contrast brain MRI and spine MRI / Treat the leak, then repeat MRI / Decompression when signs of a leak are absent
- *It depends on:* headache better lying down, brain sagging on MRI, spine fluid collection, recent lumbar puncture, joint laxity, shunt in the lower back
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`neuros-122`, checked by an AI acting as a specialist</sub>

**Is this adult's headache caused by the Chiari malformation seen on MRI?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Treat migraine first and recheck / MRI of the spine and fluid flow / Refer for decompression
- *It depends on:* cough or strain trigger, back-of-head pain, migraine features, cord cavity, crowding of fluid spaces, swallowing or balance signs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CNS: Chiari I malformation
- *Documents:* [Congress of Neurological Surgeons Systematic Review and Evidence-Based Guidelines for Patients…](https://doi.org/10.1227/neu.0000000000002634) (2023)
- <sub>`neuros-123`, checked by an AI acting as a specialist</sub>

**Operate on a Chiari malformation found in a child with few or no symptoms?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch with MRI / Decompression of bone only / Decompression with dural patch
- *It depends on:* fluid cavity in the cord, cough headache, sleep apnea, swallowing, scoliosis, tissue descent
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CNS: Chiari I malformation
- *Documents:* [Chiari Malformation: Diagnosis, Classifications, Natural History, and Conservative Management.…](https://doi.org/10.1097/brs.0000000000005289) (2025)
- <sub>`neuros-012`, checked by an AI acting as a specialist</sub>

**Open and patch the brain cover when decompressing a child with a Chiari and cord cavity?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Bone removal only / Bone removal with a patch / Patch plus tonsil reduction
- *It depends on:* cavity width, scoliosis, tonsil descent, repeat surgery risk, fluid leak risk, family view of complication against reoperation
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CNS: Chiari I malformation
- *Documents:* [Congress of Neurological Surgeons Systematic Review and Evidence-Based Guidelines for Patients…](https://doi.org/10.1227/neu.0000000000002635) (2023); [Decompression with or without Duraplasty for Chiari I and Syringomyelia](https://doi.org/10.1056/nejmoa2402821) (2026)
- <sub>`neuros-124`, checked by an AI acting as a specialist</sub>

**Operate again when the cord cavity persists after Chiari decompression, or wait?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Wait and repeat MRI / Redo decompression / Treat hydrocephalus first / Drain the cavity by shunt
- *It depends on:* months since surgery, new weakness or pain, cavity size trend, flow at the skull base, scoliosis progress, blocked ventricles
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CNS: Chiari I malformation
- *Documents:* [Congress of Neurological Surgeons Systematic Review and Evidence-Based Guidelines for Patients…](https://doi.org/10.1227/neu.0000000000002635) (2023)
- <sub>`neuros-125`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Childhood brain tumor</b> (6)</summary>

**Biopsy a child's brainstem tumor when the MRI looks typical?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Needle biopsy at an expert center / Treat without biopsy / Test spinal fluid for tumor DNA first when safe
- *It depends on:* typical or unusual MRI pattern, trial or drug needing H3 K27M result, bleeding risk, center experience, symptoms worsening, family wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: pediatric central nervous system cancers
- <sub>`neuros-126`, checked by an AI acting as a specialist</sub>

**Test blood and spinal fluid markers before biopsy of a pineal tumor in a child or teenager?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Blood and spinal fluid markers first, then decide on biopsy / Endoscopic fluid opening with markers and biopsy together / Drain fluid first when drowsy, then test
- *It depends on:* age and sex, drowsiness and ventricle size, lumbar puncture safe or not, second tumor near the pituitary, eye movement change, MRI pattern
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`neuros-270`, draft</sub>

**Is a child's silence days after surgery at the back of the brain mutism syndrome or something urgent?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Urgent MRI or CT / Brain wave test (EEG) / Infection tests / Start rehabilitation and family teaching once urgent causes are excluded
- *It depends on:* day speech stopped, alertness, limb tone and irritability, ventricle size, fever, tumor site in the midline
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`neuros-127`, checked by an AI acting as a specialist</sub>

**Drain spinal fluid before removing a posterior fossa tumor in a child?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Steroids and early tumor removal / Temporary ventricular drain / Endoscopic third ventriculostomy
- *It depends on:* alertness, ventricle size, papilledema, age, tumor type, time to surgery
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* Local policy
- <sub>`neuros-014`, checked by an AI acting as a specialist</sub>

**Give dordaviprone to a child whose diffuse midline glioma has grown after radiation?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Dordaviprone / Repeat radiation / Clinical trial / Comfort-focused care
- *It depends on:* H3 K27M mutation, time since radiation, heart rhythm interval, interacting drugs, performance status, trial access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: dordaviprone label
- <sub>`neuros-013`, checked by an AI acting as a specialist</sub>

**Operate again for tumor left after medulloblastoma or ependymoma surgery in a child?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Second operation soon / Radiation and drugs without more surgery / Short drug treatment, then second operation
- *It depends on:* size of leftover on early MRI, tumor type and molecular group, brainstem or nerve involvement, spread, deficits after first surgery, age
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: pediatric central nervous system cancers
- <sub>`neuros-128`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Craniosynostosis</b> (1)</summary>

**Which operation for a baby with one fused skull suture: endoscopic strip or open remodeling?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Endoscopic strip removal with a helmet / Open skull remodeling later in the first year / Watch a mild ridge without surgery
- *It depends on:* age in months, suture involved, head shape severity, signs of raised pressure, family ability to attend helmet visits, blood loss risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Parameters of care for craniosynostosis](https://scholars.mssm.edu/en/publications/parameters-of-care-for-craniosynostosis-4/)
- *Also faced in:* [Plastic surgery and burns](plastic-surgery-and-burns.md)
- <sub>`neuros-129`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Decline after brain surgery</b> (4)</summary>

**Is fever with a stiff neck after brain surgery bacterial meningitis or irritation from blood?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Start antibiotics now and stop if cultures stay clear / Continue a full course / Stop antibiotics and give or taper steroids
- *It depends on:* days since surgery, spinal fluid white cells, glucose and lactate, culture and stain, wound leak, foreign material used
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: healthcare-associated ventriculitis and meningitis
- *Documents:* [2017 Infectious Diseases Society of America's Clinical Practice Guidelines for…](https://doi.org/10.1093/cid/ciw861) (2017)
- <sub>`neuros-130`, checked by an AI acting as a specialist</sub>

**Scan, treat for seizures or reopen when a patient doesn't wake after a craniotomy?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Emergency CT now / Reopen at once for a blown pupil / Reverse drugs and scan if no change within minutes / Urgent EEG after a clear CT
- *It depends on:* pupils, one-sided weakness, sedatives and time given, drain output, blood pressure, sodium and glucose
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`neuros-132`, checked by an AI acting as a specialist</sub>

**Start heparin to prevent clots the day after craniotomy, or stay with leg pumps?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Leg pumps alone / Leg pumps plus heparin from the next day / Delay heparin until a stable repeat CT
- *It depends on:* clean CT after surgery, tumor or bleed surgery, leg weakness, earlier clot, platelets and kidney function, drain still in place
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASH: clot prevention in surgical patients; NCS: clot prevention in neurocritical care
- *Documents:* [American Society of Hematology 2019 guidelines for management of venous thromboembolism:…](https://doi.org/10.1182/bloodadvances.2019000975) (2019)
- <sub>`neuros-133`, checked by an AI acting as a specialist</sub>

**Drain, resuture or reopen a craniotomy wound that leaks clear fluid?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Extra stitches and pressure dressing / Lumbar drain once CT shows it is safe / Surgical repair / Shunt or ventricular drain for hydrocephalus
- *It depends on:* swelling or mass effect on CT, ventricle size, fever or stiff neck, days since surgery, earlier radiation or steroids, front or back of skull
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`neuros-131`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Epidural hematoma</b> (4)</summary>

**Drain an expanding epidural hematoma locally before transfer when neurosurgery is hours away?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Transfer at once with medical pressure control / Local burr hole or craniotomy with remote guidance / Fly in a surgical team
- *It depends on:* transfer time, pupil change, speed of decline, CT location, local surgeon skill, video support
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`neuros-016`, checked by an AI acting as a specialist</sub>

**Operate on an epidural hematoma at the back of the skull before symptoms appear?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Urgent removal / ICU watch with early repeat CT / Removal plus ventricular drain
- *It depends on:* clot volume, fourth ventricle squeezed or shifted, blocked fluid flow, alertness, fracture across a venous sinus, hours since injury
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACS: traumatic brain injury best practices; BTF: surgical management of traumatic brain injury
- *Documents:* [Best Practices Guidelines: The Management of Traumatic Brain Injury](https://ww2.facs.org/media/vgfgjpfk/best-practices-guidelines-traumatic-brain-injury.pdf) (2024)
- <sub>`neuros-134`, checked by an AI acting as a specialist</sub>

**Operate on an epidural hematoma in an awake patient, or watch with repeat scans?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Urgent craniotomy / Close ICU watch with early repeat CT / Transfer now to neurosurgery
- *It depends on:* clot volume and thickness, midline shift, location, headache or drowsiness, hours since injury, anticoagulant use
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* BTF: surgical management of traumatic brain injury
- *Documents:* [Best Practices Guidelines: The Management of Traumatic Brain Injury](https://ww2.facs.org/media/vgfgjpfk/best-practices-guidelines-traumatic-brain-injury.pdf) (2024)
- <sub>`neuros-015`, checked by an AI acting as a specialist</sub>

**Leave the bone out after removing a large epidural hematoma with herniation?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Put the bone back / Leave the bone out / Put it back and monitor brain pressure
- *It depends on:* brain swelling at the end of surgery, pupils and hours since change, other brain injury, midline shift, clotting tests
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* BTF: surgical management of traumatic brain injury
- *Documents:* [Safety and efficacy of decompressive craniectomy versus standard craniotomy for large acute…](https://doi.org/10.1016/s1474-4422%2826%2900143-2) (2026)
- <sub>`neuros-135`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Epilepsy surgery</b> (4)</summary>

**Implant recording electrodes in the brain before epilepsy surgery when scalp tests disagree?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Resection without implanted electrodes / Stereo-EEG depth electrodes / Subdural grid electrodes / More noninvasive tests
- *It depends on:* MRI lesion, agreement of video-EEG with seizure pattern, PET or other functional imaging, nearness to speech or movement areas, memory testing, age
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* National Association of Epilepsy Centers: epilepsy center care
- <sub>`neuros-064`, checked by an AI acting as a specialist</sub>

**Is seizure freedom likely enough to offer resection when the MRI shows no cause?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Resection or ablation of the likely source / Implanted electrodes first / Stimulation device / Continue drugs without surgery
- *It depends on:* scalp EEG agreement, seizures that spread to convulsions, seizure frequency, PET or other functional imaging, speech or movement area, memory at risk
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* National Association of Epilepsy Centers: epilepsy center care
- *Documents:* [Prediction tools and risk stratification in epilepsy surgery.](https://doi.org/10.1111/epi.17851) (2024)
- <sub>`neuros-261`, draft</sub>

**Which operation for drug-resistant temporal lobe epilepsy with scarring on MRI?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Open temporal lobe resection, full or selective / Laser ablation / Radiosurgery / Responsive neurostimulation when both sides are involved
- *It depends on:* side and language dominance, memory test scores, MRI scarring, video-EEG agreement, one or both sides, patient priorities
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AES/CNS: epilepsy surgery
- *Documents:* [American Epilepsy Society/Congress of Neurological Surgeons Epilepsy Surgery Clinical Practice…](https://doi.org/10.1177/15357597261465347) (2026)
- <sub>`neuros-065`, checked by an AI acting as a specialist</sub>

**Which stimulation device for drug-resistant epilepsy that resection cannot cure?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Vagus nerve stimulator / Responsive neurostimulation / Deep brain stimulation of the thalamus / No device, with drug or diet changes
- *It depends on:* number of seizure sources, focal or generalized onset, age, depression or sleep apnea, need for future MRI, access to programming visits
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAN: vagus nerve stimulation for epilepsy; National Association of Epilepsy Centers: epilepsy center care
- <sub>`neuros-066`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>External brain drain</b> (4)</summary>

**Which fix first when an external brain drain stops draining?**

- *When:* Monitor · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Check clamps and tubing, and lower the chamber briefly / Have trained staff flush away from the patient / Scan to check the tip / Call neurosurgery to flush or replace it
- *It depends on:* brain pressure reading, waveform on the monitor, clamp or kink in the tubing, blood in the tubing, drowsiness, last scan
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCS: external ventricular drain care; AANN: external ventricular drain nursing
- <sub>`neuros-285`, draft</sub>

**Clamp an external brain drain for a trip to the scanner, or keep it open?**

- *When:* Monitor · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Clamp for the trip and watch the pressure / Keep it open with the chamber held level / Delay the trip or scan at the bedside
- *It depends on:* brain pressure over the last hours, pressure rise when last clamped, unsecured aneurysm, length of the trip, trained nurse going along, need for the scan
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCS: external ventricular drain care; AANN: external ventricular drain nursing
- <sub>`neuros-286`, draft</sub>

**Sample fluid from a brain drain on a schedule, or only when infection is suspected?**

- *When:* Monitor · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Sample only for signs of infection / Sample on set days / Look for another fever source first
- *It depends on:* fever with no other source, change in alertness, cloudy fluid, days since placement, number of times the line was opened, blood in the fluid
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCS: external ventricular drain care; IDSA: ventriculitis and meningitis
- <sub>`neuros-287`, draft</sub>

**Raise, hold or lower the drain chamber when hourly fluid output jumps?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Re-level and recheck within the hour / Raise the chamber in a small step / Keep the height and call neurosurgery / Scan now
- *It depends on:* brain pressure, headache or drowsiness, chamber height checked, patient position or coughing, unsecured aneurysm, ventricle size on last scan
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCS: external ventricular drain care; AANN: external ventricular drain nursing
- <sub>`neuros-288`, draft</sub>

</details>

<details>
<summary><b>Glioma</b> (16)</summary>

**Withhold steroids before biopsy when a brain mass might be lymphoma?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Withhold steroids and biopsy soon / Give steroids now for dangerous swelling / Emergency biopsy on steroids
- *It depends on:* MRI pattern, swelling and shift, drowsiness, immune status, time to biopsy, spinal fluid safety
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: central nervous system cancers
- <sub>`neuros-017`, checked by an AI acting as a specialist</sub>

**Repeat the navigation MRI before brain surgery, or use the scan already done?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Use the existing scan / Repeat the scan the day before / Add only the missing sequence / Use scanning during surgery
- *It depends on:* days since the scan, steroid started since, new symptoms, tumor growth speed, scan type suited to navigation, slot before surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CNS: glioma imaging and surgery; ACR: brain tumor imaging
- <sub>`neuros-297`, draft</sub>

**Attempt maximal removal of a likely glioblastoma near speech or movement areas?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Maximal removal with awake or asleep mapping / Partial removal / Needle biopsy only / Laser ablation with biopsy
- *It depends on:* age, performance status, tumor site, deficits, ability to cooperate awake, patient priorities
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CNS: newly diagnosed glioblastoma; NCCN: central nervous system cancers
- <sub>`neuros-018`, checked by an AI acting as a specialist</sub>

**Delay brain surgery or a wound repair in a patient who recently had bevacizumab?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Operate now because delay is unsafe / Stop the drug and wait some weeks / Wound care or antibiotics without surgery first / Operate with a plastic surgery flap
- *It depends on:* days since last dose, urgency of the operation, wound leak or infection, earlier radiation to the scalp, steroid dose, platelet count
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: bevacizumab label
- <sub>`neuros-136`, checked by an AI acting as a specialist</sub>

**Operate again when a glioblastoma returns, or change to another treatment?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Second removal then further treatment / Drug or repeat radiation without surgery / Clinical trial / Comfort-focused care
- *It depends on:* months since first surgery, performance status, tumor site and removable volume, swelling that causes symptoms, DNA repair gene methylation, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CNS: progressive glioblastoma; NCCN: central nervous system cancers
- <sub>`neuros-137`, checked by an AI acting as a specialist</sub>

**Operate on a brain tumor found during pregnancy now, or wait until after the birth?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Operate now with obstetric team present / Steroids and close MRI until the baby is mature / Deliver first then operate
- *It depends on:* weeks of pregnancy, drowsiness or vision loss, seizures, likely tumor grade, blocked spinal fluid flow, mother's wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`neuros-138`, checked by an AI acting as a specialist</sub>

**Remove a likely glioblastoma in a very old or frail adult, or only take a biopsy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Maximal safe removal / Needle biopsy then short treatment / Comfort-focused care without tissue
- *It depends on:* function before the illness, frailty, tumor site and size, swelling that causes symptoms, response to steroids, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CNS: newly diagnosed glioblastoma; NCCN: central nervous system cancers
- <sub>`neuros-139`, checked by an AI acting as a specialist</sub>

**Remove, biopsy or watch a new brain mass that looks like a low-grade glioma?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Early maximal safe removal / Needle biopsy for tissue and gene markers / Short-interval MRI before any surgery
- *It depends on:* MRI pattern and enhancement, seizures, age, nearness to speech or movement areas, growth on repeat scan, patient priorities
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CNS: low-grade glioma in adults; NCCN: central nervous system cancers
- <sub>`neuros-140`, checked by an AI acting as a specialist</sub>

**Start vorasidenib after surgery for a low-grade glioma instead of radiation and chemotherapy?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Watch with MRI / Vorasidenib / Radiation plus chemotherapy
- *It depends on:* isocitrate dehydrogenase mutation, tumor grade, residual and enhancing tumor, age, liver tests, pregnancy plans
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: vorasidenib label; NCCN: central nervous system cancers
- <sub>`neuros-019`, checked by an AI acting as a specialist</sub>

**How much risk to speech or movement would this patient accept to remove more tumor?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Aim for the fullest safe removal / Stop early to protect function / Biopsy and use other treatment / Take more time and a second opinion
- *It depends on:* patient's work and roles, tumor type expected, distance to speech or movement areas, present deficits, expected survival, patient able to decide
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* CNS: glioblastoma guidelines; ASCO: patient-clinician communication
- <sub>`neuros-298`, draft</sub>

**Give a preventive seizure drug around tumor surgery to a person who has never had a seizure?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No seizure drug / Levetiracetam for a short set course / Start only after a seizure or an abnormal EEG
- *It depends on:* tumor near the brain surface, site above or below the tentorium, planned awake mapping, mood or psychiatric illness, kidney function, pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCS: seizure prevention in supratentorial neurosurgery
- *Documents:* [Guidelines for Seizure Prophylaxis in Patients Undergoing Supratentorial Neurosurgery: A…](https://doi.org/10.1007/s12028-026-02522-2) (2026)
- <sub>`neuros-141`, checked by an AI acting as a specialist</sub>

**Line the cavity with chemotherapy wafers or radiation seeds while removing a malignant glioma?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Neither, and give standard treatment later / Carmustine wafers / Implanted radiation seeds or tiles
- *It depends on:* frozen section result, new or returning tumor, opening into a ventricle, swelling, earlier radiation or wound trouble, trial eligibility
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: carmustine implant label; CNS: progressive glioblastoma
- <sub>`neuros-142`, checked by an AI acting as a specialist</sub>

**Is new enhancement on MRI after chemoradiation true tumor growth or treatment effect?**

- *When:* Monitor · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Continue treatment and rescan soon / Add perfusion or PET imaging / Biopsy or remove / Change treatment
- *It depends on:* weeks since radiation ended, DNA repair gene methylation, inside or outside the radiation field, new symptoms, steroid dose, perfusion imaging
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: central nervous system cancers
- *Documents:* [ACR Appropriateness Criteria® Brain Tumors](https://doi.org/10.1016/j.jacr.2025.02.036) (2025)
- *Also faced in:* [Radiology](radiology.md)
- <sub>`neuros-067`, checked by an AI acting as a specialist</sub>

**Return to surgery for leftover tumor on the scan just after glioblastoma removal?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Start radiation and drugs on time / Early second removal, then radiation / Clinical trial
- *It depends on:* size of enhancing remnant, nearness to speech or movement areas, new deficits, wound and recovery, performance status, delay to radiation
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: central nervous system cancers
- <sub>`neuros-278`, draft</sub>

**Shift to comfort-focused care when glioblastoma returns?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Another treatment with set goals / Clinical trial / Hospice care
- *It depends on:* performance status, time since last treatment, tumor site, steroid need, patient priorities, capacity
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* NCCN: central nervous system cancers; ASCO: palliative care
- *Documents:* [Palliative Care for Patients With Cancer: ASCO Guideline Update](https://doi.org/10.1200/jco.24.00542) (2024)
- <sub>`neuros-020`, checked by an AI acting as a specialist</sub>

**Advise when it is safe to drive again after brain tumor surgery?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* No driving for the legal period, then review / Formal driving test first / Drive again once cleared at follow-up
- *It depends on:* seizure before or after surgery, visual field loss, weakness or slowed thinking, drowsy drugs, state or provincial law, commercial license
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* Local policy
- <sub>`neuros-279`, draft</sub>

</details>

<details>
<summary><b>Hydrocephalus</b> (8)</summary>

**Is a head CT flagged for blocked spinal fluid flow a true emergency?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Call neurosurgery for urgent drainage / Compare old scans and repeat CT / Urgent MRI to find the cause
- *It depends on:* drowsiness, ventricle size against old scans, mass or bleed near fourth ventricle, eye movement change, vomiting
- *AI:* ▲ informs. Today: authorized product, such as Annalise Enterprise CTB Triage-OH
- *Guidance to check:* Local policy
- <sub>`neuros-021`, checked by an AI acting as a specialist</sub>

**Choose an endoscopic opening over a shunt for a child with hydrocephalus?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Shunt / Endoscopic third ventriculostomy / Endoscopic opening plus choroid plexus cautery
- *It depends on:* age, cause, earlier shunt, ventricle anatomy, prior bleed or infection, distance from care
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* CNS: pediatric hydrocephalus
- *Documents:* [4. Cerebrospinal fluid shunt or endoscopic third ventriculostomy for the treatment of…](https://www.cns.org/guidelines/pediatric-hydrocephalus/4-cerebrospinal-fluid-shunt-endoscopic-third-ventr) (2020)
- <sub>`neuros-022`, checked by an AI acting as a specialist</sub>

**Drain enlarging ventricles in a preterm baby after a brain bleed?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch with repeat ultrasound / Reservoir or lumbar taps / Temporary shunt under the scalp or outside drain / Endoscopic washout of the clot in an expert center
- *It depends on:* ventricle width trend, head growth, fontanelle, breathing pauses, weight, bleed grade
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CNS: pediatric hydrocephalus
- *Documents:* [Pediatric Hydrocephalus: Systematic Literature Review and Evidence-based Guidelines](https://www.cns.org/guideline/pediatric-hydrocephalus-guideline/) (2020); [CNS Publishes Update to Guidelines for Pediatric Hydrocephalus](https://www.cns.org/about/press-room-detail/cns-publishes-update-to-guidelines-pediatric-hydro) (2020)
- <sub>`neuros-023`, checked by an AI acting as a specialist</sub>

**Choose an adjustable or a fixed-pressure valve for a child's first shunt?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Fixed-pressure valve / Adjustable valve / Flow-limiting or anti-siphon valve
- *It depends on:* age and weight, cause and ventricle size, past overdrainage, likely MRI scans, skin thickness, distance from a clinic that can adjust it
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CNS: pediatric hydrocephalus
- *Documents:* [5. Effect of valve type on cerebrospinal fluid shunt efficacy](https://2021meeting.cns.org/guidelines/browse-guidelines-detail/5-effect-of-valve-type-on-cerebrospinal-fluid-shun) (2020)
- <sub>`neuros-143`, checked by an AI acting as a specialist</sub>

**Replace the skull bone or place a shunt first when fluid builds up after skull decompression?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Replace the bone first, then reassess / Shunt first / Both in one operation / Temporary spinal fluid drainage, then bone
- *It depends on:* alertness trend, sunken or bulging scalp, ventricle growth, lumbar tap pressure and response, infection, months since injury
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Consensus-based recommendations for diagnosis and surgical management of cranioplasty and…](https://doi.org/10.1016/j.bas.2024.102761) (2024)
- <sub>`neuros-144`, checked by an AI acting as a specialist</sub>

**Repeat the endoscopic opening or place a shunt when a child's first opening fails?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Shunt / Repeat endoscopic opening / Look again by endoscope, then decide in the same operation
- *It depends on:* months since the opening, flow through it on MRI, age and cause, head growth, scarring seen at surgery, family preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`neuros-145`, checked by an AI acting as a specialist</sub>

**Which step for overdrainage headaches in a person with a shunt and slit ventricles?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Raise the valve setting / Add or change an anti-siphon device / Treat as migraine and recheck / Measure pressure before any surgery
- *It depends on:* headache worse upright or lying, pressure reading, valve type and setting, subdural fluid, past revisions, migraine history
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`neuros-146`, checked by an AI acting as a specialist</sub>

**Scan a well child with a shunt at routine visits, or only when symptoms appear?**

- *When:* Hand over and follow up · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Scan only for symptoms / New baseline by rapid MRI after surgery, then none / Regular rapid MRI for past silent failure
- *It depends on:* age and ability to describe symptoms, past silent failure, ventricle change in past failures, papilledema, radiation total, rapid MRI access
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`neuros-147`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Idiopathic intracranial hypertension</b> (1)</summary>

**Which procedure for idiopathic intracranial hypertension with failing sight despite drugs?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Shunt / Venous sinus stent / Optic nerve sheath opening / Temporary lumbar drain as a bridge
- *It depends on:* speed of sight loss, sinus narrowing and pressure gradient on venogram, sight or headache as the main problem, body weight, earlier shunt failures, safety of two antiplatelet drugs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: River venous sinus stent approval; Local policy
- <sub>`neuros-148`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Intracerebral hemorrhage</b> (4)</summary>

**Evacuate a brain bleed above the tentorium by minimally invasive surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Medical care in a stroke or ICU unit / Minimally invasive evacuation for a lobar bleed / Open craniotomy to save life / Skull bone removal without clot removal
- *It depends on:* lobar or deep site, bleed volume, hours from onset, Glasgow Coma Scale, age and prior disability, clotting status and hidden vessel lesion
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: spontaneous intracerebral hemorrhage
- *Documents:* [2026 Guideline for the Management of Spontaneous Intracerebral Hemorrhage: Top Messages](https://professional.heart.org/en/science-news/-/media/8F84B030E42A48F5A56370793520727F.ashx) (2026)
- *Also faced in:* [Neurology and stroke](neurology-and-stroke.md)
- <sub>`neuros-024`, checked by an AI acting as a specialist</sub>

**Operate now on a cerebellar bleed?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Urgent clot removal / Ventricular drain plus clot removal / ICU watch with repeat CT
- *It depends on:* bleed size, brainstem compression, blocked spinal fluid flow, alertness trend, anticoagulant use, prior wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: spontaneous intracerebral hemorrhage
- *Documents:* [2026 Guideline for the Management of Spontaneous Intracerebral Hemorrhage: A Guideline From…](https://doi.org/10.1161/str.0000000000000541) (2026)
- <sub>`neuros-025`, checked by an AI acting as a specialist</sub>

**Transfer a patient with a lobar brain bleed early for possible minimally invasive removal?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Transfer now after blood pressure control and reversal / Remote neurosurgery review first / Stay in local ICU with repeat CT
- *It depends on:* hours since onset, bleed size, lobar or deep site, alertness, age and prior function, anticoagulant reversed
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: spontaneous intracerebral hemorrhage
- *Documents:* [2026 Guideline for the Management of Spontaneous Intracerebral Hemorrhage: Top Messages](https://professional.heart.org/en/science-news/-/media/8F84B030E42A48F5A56370793520727F.ashx) (2026); [Guidelines in Action: Early Transfer for Hematoma Evacuation in Lobar Intracerebral Hemorrhage](https://doi.org/10.1161/strokeaha.126.057417) (2026)
- <sub>`neuros-149`, checked by an AI acting as a specialist</sub>

**Add a clot-dissolving drug through the drain when blood fills the ventricles?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Ventricular drain alone / Drain plus clot-dissolving drug / Endoscopic or minimally invasive clot removal
- *It depends on:* bleed size outside the ventricles, blood in the third and fourth ventricles, hidden vessel lesion excluded, stable repeat CT, clotting tests, prior function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: spontaneous intracerebral hemorrhage
- *Documents:* [2026 Guideline for the Management of Spontaneous Intracerebral Hemorrhage: Top Messages](https://professional.heart.org/en/science-news/-/media/8F84B030E42A48F5A56370793520727F.ashx) (2026)
- <sub>`neuros-150`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Large stroke swelling</b> (3)</summary>

**Offer skull decompression to a patient over 60 with a swelling hemisphere stroke?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Medical swelling treatment / Decompressive craniectomy / Comfort-focused care
- *It depends on:* age, hours from onset, drowsiness, stroke volume, prior function, views on living with disability
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: cerebral and cerebellar infarction with swelling
- <sub>`neuros-026`, checked by an AI acting as a specialist</sub>

**Remove skull bone over a swelling cerebellar stroke before the patient turns drowsy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* ICU watch with repeat CT / Bone removal with dead tissue removal / Ventricular drain plus bone removal / Comfort-focused care
- *It depends on:* stroke size, pressure on the fourth ventricle or brainstem, alertness trend, days since onset, brainstem stroke on MRI, prior wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: cerebral and cerebellar infarction with swelling
- <sub>`neuros-151`, checked by an AI acting as a specialist</sub>

**Put the skull bone back early after decompressive craniectomy, or wait?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Replace early / Wait several months / Drain spinal fluid first then replace
- *It depends on:* brain swelling, wound healing, infection, fluid build-up under the scalp, blood thinner, slow recovery with sunken scalp
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Consensus-based recommendations for diagnosis and surgical management of cranioplasty and…](https://doi.org/10.1016/j.bas.2024.102761) (2024)
- <sub>`neuros-027`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Lumbar disc and stenosis</b> (10)</summary>

**Is relief likely enough to offer another operation when pain persists after lumbar surgery?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Rehabilitation and pain program / Nerve root injection to test the source / Repeat surgery for a matching cause / Refer for a spinal cord stimulator trial
- *It depends on:* leg against back pain, pain-free months after the first surgery, matching nerve compression or unhealed fusion on scans, number of past operations, mood and opioid use, infection tests
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`neuros-264`, draft</sub>

**Add fusion to decompression for lumbar stenosis with a slipped vertebra?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Decompression alone / Decompression plus fusion / Decompression plus facet joint replacement / Continue without surgery
- *It depends on:* slip size and motion, back against leg pain, age, bone density, facet joint angle, frailty
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NASS: degenerative lumbar spondylolisthesis; AO Spine: degenerative lumbar spondylolisthesis
- *Documents:* [AO Spine Clinical Practice Recommendations for the Surgical Management of Degenerative…](https://doi.org/10.1177/21925682251336755) (2025); [Evidence-Based Guidelines for the Surgical Management of Degenerative Lumbar Spondylolisthesis](https://doi.org/10.1016/j.nec.2025.09.001) (2026); [Premia Spine receives FDA approval of posterior spine replacement system](https://cm.healio.com/news/orthopedics/20230623/premia-spine-receives-fda-approval-of-posterior-spine-replacement-system) (2023)
- *Also faced in:* [Orthopedics and sports medicine](orthopedics-and-sports-medicine.md)
- <sub>`neuros-029`, checked by an AI acting as a specialist</sub>

**Offer surgery for chronic back pain from a worn disc without nerve pain or a slip?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Intensive rehabilitation with behavioral therapy / Nerve ablation inside the vertebra / Lumbar fusion / Lumbar disc replacement
- *It depends on:* months of pain, structured rehabilitation done, number of worn levels, endplate changes on MRI, mood and work factors, smoking and opioid use
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NASS: low back pain; CNS: lumbar fusion
- <sub>`neuros-152`, checked by an AI acting as a specialist</sub>

**Operate during pregnancy for a disc herniation causing worsening leg weakness?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Disc removal now with a fetal plan / Deliver first then operate / Daily strength checks with nonoperative care
- *It depends on:* strength trend, bladder and saddle signs, gestational age, MRI findings, fetal wellbeing, obstetric and anesthesia support
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: nonobstetric surgery during pregnancy
- *Documents:* [ACOG Committee Opinion No. 775: Nonobstetric Surgery During Pregnancy](https://doi.org/10.1097/aog.0000000000003174) (2019)
- <sub>`neuros-153`, checked by an AI acting as a specialist</sub>

**Operate for leg pain from a herniated lumbar disc after failed early treatment?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* More therapy and time / Epidural steroid injection / Disc removal
- *It depends on:* weeks of symptoms, leg weakness trend, MRI match, pain severity, work needs, opioid use
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NASS: lumbar disc herniation with radiculopathy
- *Documents:* [AO Spine Clinical Practice Recommendations: When to Operate in Lumbar Disc Herniation](https://doi.org/10.1177/21925682261492223) (2026)
- *Also faced in:* [Orthopedics and sports medicine](orthopedics-and-sports-medicine.md)
- <sub>`neuros-028`, checked by an AI acting as a specialist</sub>

**Operate for lumbar stenosis without a slip that limits walking, or keep to exercise therapy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Supervised exercise and time / Epidural steroid injection / Decompression without fusion / Spacer or needle-based ligament trimming when surgery is too risky
- *It depends on:* walking distance, months of symptoms, leg weakness, number of narrowed levels, hip or artery disease as another cause, frailty and patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NASS: degenerative lumbar spinal stenosis
- *Also faced in:* [Rehabilitation medicine](rehabilitation-medicine.md)
- <sub>`neuros-154`, checked by an AI acting as a specialist</sub>

**Operate within days for new foot weakness from a herniated lumbar disc?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Disc removal within days / Nonoperative care with repeat strength checks / Nerve studies first when MRI does not match
- *It depends on:* muscle strength grade and trend, days since weakness began, bladder or saddle symptoms, MRI match with the weak muscle, pain, diabetes or knee-level nerve palsy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AO Spine: lumbar disc herniation; NASS: lumbar disc herniation with radiculopathy
- *Documents:* [AO Spine Clinical Practice Recommendations: When to Operate in Lumbar Disc Herniation](https://doi.org/10.1177/21925682261492223) (2026)
- <sub>`neuros-155`, checked by an AI acting as a specialist</sub>

**Repeat disc removal or add fusion when the same lumbar disc herniates again?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Nonoperative care / Repeat disc removal / Disc removal plus fusion
- *It depends on:* number of earlier herniations, leg against back pain, weakness, motion on standing X-rays, bone removed at first surgery, smoking
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NASS: lumbar disc herniation with radiculopathy
- <sub>`neuros-156`, checked by an AI acting as a specialist</sub>

**Which treatment for a lumbar facet joint cyst pressing on a nerve?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch with pain relief and therapy / Needle rupture with injection / Cyst removal without fusion, open or endoscopic / Cyst removal plus fusion
- *It depends on:* slip or motion on standing X-rays, leg against back pain, weakness, cyst size and calcification, age and fitness, surgeon experience with endoscopy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AO Spine: lumbar synovial cysts
- *Documents:* [AO Spine Clinical Practice Recommendations: Evidence-Based Surgical Strategies for Lumbar…](https://doi.org/10.1177/21925682261470785) (2026)
- <sub>`neuros-157`, checked by an AI acting as a specialist</sub>

**Add bone morphogenetic protein to a lumbar fusion, or use bone graft alone?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Patient's own bone / Donor or synthetic bone graft / Bone morphogenetic protein within its label
- *It depends on:* past or active cancer, pregnancy plans, smoking and earlier failed fusion, age and bone still growing, route and level of surgery, own bone available
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: Infuse bone graft label
- <sub>`neuros-273`, draft</sub>

</details>

<details>
<summary><b>Minor head injury</b> (4)</summary>

**Transfer a small traumatic brain bleed to a neurosurgical center, or watch it locally?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Transfer now / Observe locally with neurosurgery phone advice / Repeat CT locally then decide
- *It depends on:* Glasgow Coma Scale, bleed size and type, anticoagulant or antiplatelet use, skull fracture, intoxication, local CT access
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACS: traumatic brain injury best practices
- *Documents:* [Best Practices Guidelines: The Management of Traumatic Brain Injury](https://ww2.facs.org/media/vgfgjpfk/best-practices-guidelines-traumatic-brain-injury.pdf) (2024)
- <sub>`neuros-030`, checked by an AI acting as a specialist</sub>

**Is the risk of worsening low enough to keep a small traumatic brain bleed out of ICU?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* ICU bed with hourly checks / Ward or step-down bed with set nerve checks / Short observation, then home with return advice
- *It depends on:* exam and alertness, bleed size and type, blood thinner or antiplatelet use, skull fracture, intoxication, reliable adult at home
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACS: traumatic brain injury best practices
- *Documents:* [Validating the Brain Injury Guidelines: Results of an American Association for the Surgery of…](https://doi.org/10.1097/TA.0000000000003554) (2022); [A multicenter validation of the modified brain injury guidelines: Are they safe and effective?](https://doi.org/10.1097/TA.0000000000003633) (2022)
- <sub>`neuros-258`, draft</sub>

**Repeat the head CT on a schedule for a small brain bleed when the exam is unchanged?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat only if the exam changes / One repeat within a day / Repeat before starting clot prevention
- *It depends on:* blood thinner or antiplatelet use, bleed type and size, exam reliable or clouded, age, first scan timing, plan to start heparin
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACS: traumatic brain injury best practices
- *Documents:* [Best Practices Guidelines: The Management of Traumatic Brain Injury](https://ww2.facs.org/media/vgfgjpfk/best-practices-guidelines-traumatic-brain-injury.pdf) (2024)
- <sub>`neuros-158`, checked by an AI acting as a specialist</sub>

**Restart a blood thinner after a traumatic brain bleed, and when?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Restart after a stable repeat CT / Delay until the bleed has cleared / Stop for good / Left atrial appendage closure
- *It depends on:* reason for the drug, stroke risk or mechanical valve, bleed type and stable CT, days since injury, fall risk, brain surgery done or planned
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACS: traumatic brain injury best practices
- <sub>`neuros-280`, draft</sub>

</details>

<details>
<summary><b>Movement disorder surgery</b> (8)</summary>

**Is benefit likely enough to offer brain stimulation after a full Parkinson surgery workup?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Offer the implant / Treat mood or thinking problems, then retest / Offer a drug infusion or focused ultrasound / Decline surgery and adjust drugs
- *It depends on:* best response to levodopa, daily off time and troublesome dyskinesia despite adjusted drugs, drug-resistant tremor, memory tests and depression or psychosis, falls while drugs are working, signs of another parkinsonian disease, surgical risk on brain MRI with blood thinners and frailty
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CNS: deep brain stimulation for Parkinson disease; FDA: deep brain stimulator device labels
- <sub>`neuros-266`, draft</sub>

**Remove all of an infected brain stimulator, or only the infected part?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Remove battery and wire, keep brain leads / Remove everything / Wash out and keep with antibiotics
- *It depends on:* site of infection, pus or bacteria type, brain abscess or fever, days since implant, danger of sudden loss of stimulation, skin cover
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`neuros-159`, checked by an AI acting as a specialist</sub>

**Replace a stimulator battery that has run out urgently, or on the next planned list?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Replace within a day or two / Bridge with drugs and replace this week / Planned replacement when symptoms are mild
- *It depends on:* dystonia or Parkinson disease, years of stimulation, stiffness, fever or swallowing trouble, drug response, skin infection
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: deep brain stimulator device labels
- <sub>`neuros-160`, checked by an AI acting as a specialist</sub>

**Treat the second side with focused ultrasound in a patient with Parkinson disease?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Leave the second side untreated / Staged second-side ultrasound / Deep brain stimulation / Continuous drug infusion
- *It depends on:* months since the first side, speech, swallowing or balance change, symptoms on the untreated side, memory and thinking, skull density, wish to avoid implants
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: focused ultrasound for Parkinson disease
- *Documents:* [FDA Approves Bilateral Focused Ultrasound to Treat Symptoms of Advanced Parkinson's Disease](https://www.nyp.org/advances/article/neurology-neurosurgery/fda-approves-bilateral-focused-ultrasound-to-treat-symptoms-of-advanced-parkinsons-disease); [Premarket approval P150038/S037 (focused ultrasound)](https://www.accessdata.fda.gov/cdrh_docs/pdf15/P150038S037B.pdf) (2025)
- <sub>`neuros-161`, checked by an AI acting as a specialist</sub>

**Which brain target for stimulation in Parkinson disease?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Subthalamic nucleus / Globus pallidus / Thalamus when tremor dominates
- *It depends on:* wish to cut drug doses, troublesome dyskinesia, memory and thinking, depression, tremor, walking and speech
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CNS: deep brain stimulation for Parkinson disease
- *Documents:* [Congress of Neurological Surgeons Systematic Review and Evidence-Based Guideline on…](https://doi.org/10.1093/neuros/nyy037) (2018)
- <sub>`neuros-162`, checked by an AI acting as a specialist</sub>

**Which procedure for disabling essential tremor that drugs no longer control?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Deep brain stimulation of the thalamus / Focused ultrasound on one side / Staged second-side focused ultrasound / Radiosurgery when neither is possible
- *It depends on:* one or both hands affected, age and fitness, skull density on CT, speech and balance problems, blood thinner use, wish to avoid implants
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAN: essential tremor; FDA: focused ultrasound for essential tremor
- *Documents:* [Premarket approval P150038/S037 (focused ultrasound)](https://www.accessdata.fda.gov/cdrh_docs/pdf15/P150038S037B.pdf) (2025)
- *Also faced in:* [Neurology and stroke](neurology-and-stroke.md)
- <sub>`neuros-163`, checked by an AI acting as a specialist</sub>

**Clear a patient with a brain stimulator for this MRI today?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Scan today in MRI mode / Get the device card or maker's advice first / Use CT or another scanner instead
- *It depends on:* device model and leads, scanner strength, body part, battery charge, settings changed to MRI mode, broken or disconnected lead
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: MR safety; FDA: brain stimulator MRI labels
- <sub>`neuros-312`, draft</sub>

**Is a poorly placed lead the reason that brain stimulation isn't helping?**

- *When:* Monitor · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Reprogram in an expert clinic / Move or replace the lead / Repair a broken wire or battery / Accept and return to drug treatment
- *It depends on:* benefit in test programming, side effects at low settings, lead position on CT merged with MRI, wire resistance checks, diagnosis, drug changes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`neuros-164`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Moyamoya</b> (5)</summary>

**Is new weakness or speech trouble after bypass surgery from too little or too much blood flow?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Raise blood pressure and fluids / Lower blood pressure / Return to surgery for a blocked graft or clot / EEG and seizure treatment
- *It depends on:* blood pressure, hours since surgery, CT for bleeding, perfusion scan, graft pulse on ultrasound, seizures
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: moyamoya disease and syndrome
- *Documents:* [Enhanced Recovery After Surgery Consensus Protocol for Cerebral Bypass in Moyamoya Disease](https://doi.org/10.1227/neuprac.0000000000000286) (2026)
- <sub>`neuros-165`, checked by an AI acting as a specialist</sub>

**Add bypass surgery to regular transfusion for moyamoya in a child with sickle cell disease?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Transfusion alone with repeat MRI / Indirect bypass plus transfusion / Refer for transplant or gene therapy first
- *It depends on:* strokes or silent injury despite transfusion, vessel narrowing on MR angiogram, blood flow reserve, sickle percentage, transplant plan, anesthesia risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASH: sickle cell cerebrovascular disease
- *Documents:* [American Society of Hematology 2020 guidelines for sickle cell disease: prevention, diagnosis,…](https://doi.org/10.1182/bloodadvances.2019001142) (2020)
- <sub>`neuros-166`, checked by an AI acting as a specialist</sub>

**Offer bypass surgery to a child or adult with moyamoya, or treat with drugs alone?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Antiplatelet drug and watch / Direct artery bypass / Indirect bypass / Combined bypass
- *It depends on:* stroke or warning spells, prior brain bleed, blood flow reserve on perfusion scan, age, sickle cell disease or other cause, one or both sides
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: moyamoya disease and syndrome
- *Documents:* [Enhanced Recovery After Surgery Consensus Protocol for Cerebral Bypass in Moyamoya Disease](https://doi.org/10.1227/neuprac.0000000000000286) (2026)
- <sub>`neuros-068`, checked by an AI acting as a specialist</sub>

**Offer bypass to an adult whose moyamoya first showed as a brain bleed?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Bypass after recovery / Blood pressure control and watch / Close a small aneurysm first, then bypass
- *It depends on:* bleed site and fragile back vessels, weeks since the bleed, blood flow reserve, disability, aneurysm on a small vessel, blood pressure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: moyamoya disease and syndrome
- <sub>`neuros-167`, checked by an AI acting as a specialist</sub>

**Keep aspirin going through bypass surgery for moyamoya, or stop it beforehand?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue aspirin throughout / Hold only on the morning of surgery / Stop days before and restart early
- *It depends on:* recent warning spells, earlier brain bleed, direct or indirect bypass, platelet test, other antiplatelet drugs, surgeon preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA/ASA: moyamoya disease and syndrome
- *Documents:* [Enhanced Recovery After Surgery Consensus Protocol for Cerebral Bypass in Moyamoya Disease](https://doi.org/10.1227/neuprac.0000000000000286) (2026)
- <sub>`neuros-168`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Neck disc and nerve root</b> (6)</summary>

**Operate for arm pain from a pinched neck nerve, or give more time?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Exercise therapy and time / Neck epidural injection by a specialist / Decompression surgery
- *It depends on:* weeks of symptoms, arm strength trend, signs of cord compression, MRI match, pain and sleep loss, work demands
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NASS: cervical radiculopathy
- <sub>`neuros-169`, checked by an AI acting as a specialist</sub>

**Operate within days for new arm or hand weakness from a neck disc?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Decompression within days / Repeat strength check in a few days / Nerve studies first when MRI does not match
- *It depends on:* strength grade and trend, days since onset, hand clumsiness or brisk reflexes, MRI match, severe shoulder pain before weakness, diabetes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NASS: cervical radiculopathy
- <sub>`neuros-170`, checked by an AI acting as a specialist</sub>

**Which operation for one or two pinched neck nerves: disc replacement, fusion or a back opening?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Front disc removal and fusion / Front disc replacement / Opening from the back without fusion
- *It depends on:* side and soft or bony cause, neck motion and facet arthritis, number of levels, bone density, neck pain, voice or swallowing demands
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NASS: cervical radiculopathy; FDA: cervical disc prosthesis approvals
- *Documents:* [Premarket Approval P250042: BAGUERA C Cervical Disc Prosthesis](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpma/pma.cfm?id=P250042) (2026)
- <sub>`neuros-171`, checked by an AI acting as a specialist</sub>

**Open the neck wound at the bedside for swelling and noisy breathing after front neck surgery?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Open the wound at the bedside now / Intubate first with a surgical airway ready / Return to the operating room with the airway team
- *It depends on:* breathing distress and oxygen, neck swelling and tightness, hours since surgery, voice change, blood thinner given, airway team arrival time
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`neuros-172`, checked by an AI acting as a specialist</sub>

**Scan for a hidden gullet tear when swallowing trouble follows front neck surgery?**

- *When:* Monitor · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* CT with swallowed contrast now / Bedside swallow assessment and soft diet / Endoscopy with a throat or chest surgeon
- *It depends on:* days since surgery, fever or neck crackling, pain on swallowing, wound drainage, implant position on X-ray, breathing or voice change
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`neuros-173`, checked by an AI acting as a specialist</sub>

**Clear an athlete for contact sport after neck fusion surgery?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Return to full contact / Return to low-impact sport only / Advise retirement from contact sport
- *It depends on:* number and level of fused segments, healed fusion on CT, remaining cord narrowing, weakness or numbness, sport impact, neck motion
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Return-to-Sport Recommendations in Athletes Requiring Cervical Spine Surgery: A Modified…](https://doi.org/10.1097/brs.0000000000005464) (2026)
- <sub>`neuros-174`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Neurosurgery emergencies</b> (4)</summary>

**Which case goes first when one surgical team faces two brain or spine emergencies?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Operate first on the patient closest to irreversible harm / Call in a second team and run both / Transfer one patient now
- *It depends on:* pupils and alertness in each, speed of decline, hours since paralysis began, blood thinner still active, second surgeon or nearby center, expected length of each operation
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACS: trauma center standards; Local policy
- <sub>`neuros-281`, draft</sub>

**Wake the senior neurosurgeon now, or wait for the morning round, after a night consult?**

- *When:* Triage · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Call the senior now with the images open / Call after one repeat exam within the hour / Present at the morning round
- *It depends on:* alertness and pupils, new weakness, scan change, planned operation or drain, junior doctor's experience, blood thinner use
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACGME: resident supervision; Local policy
- <sub>`neuros-283`, draft</sub>

**Accept an emergency brain or spine transfer before seeing the scan images?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Accept now and view images on the way / View the images first within minutes / Advise local care with a repeat scan and a named contact
- *It depends on:* exam described by the caller, scan report wording, image sharing working, travel time, ICU bed free, limits on treatment already agreed
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CMS: emergency transfer law (EMTALA); ACS: trauma transfer
- <sub>`neuros-284`, draft</sub>

**Bump a planned brain tumor case for an urgent shunt or drain, or find another room?**

- *When:* Choose treatment · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Do the urgent case first and delay the tumor / Place a temporary drain and keep the list / Open another room with the on-call team
- *It depends on:* how fast the urgent patient is worsening, temporary drain possible, tumor swelling and symptoms, past cancellations, free rooms and staff after hours
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`neuros-282`, draft</sub>

</details>

<details>
<summary><b>New brain mass</b> (1)</summary>

**Transfer tonight, admit locally or book an urgent clinic for a brain mass on a first scan?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Transfer to neurosurgery tonight / Admit locally for MRI with neurosurgery advice / Urgent clinic within days with return advice
- *It depends on:* alertness, vomiting or swollen optic nerves, blocked fluid flow or shift on scan, tumor at the back of the brain, seizure, known cancer
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`neuros-269`, draft</sub>

</details>

<details>
<summary><b>Normal pressure hydrocephalus</b> (4)</summary>

**Which drainage test before a shunt: one lumbar tap or several days of drainage?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* One large-volume tap with timed walking / Several days of lumbar drainage / Resistance test by fluid infusion / Shunt without a test when the picture is typical
- *It depends on:* gait severity, scan pattern, unclear first tap, anticoagulant use, confusion and fall risk, lumbar spine disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAN: idiopathic normal pressure hydrocephalus
- *Documents:* [Practice guideline: Idiopathic normal pressure hydrocephalus: Response to shunting and…](https://doi.org/10.1212/wnl.0000000000002193) (2015)
- <sub>`neuros-175`, checked by an AI acting as a specialist</sub>

**Offer a shunt to an older adult with suspected normal pressure hydrocephalus?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Adjustable shunt / No shunt with gait therapy / Repeat drainage test later
- *It depends on:* walking gain after drainage, symptom duration, dementia type, frailty, anticoagulant need, fall risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAN: idiopathic normal pressure hydrocephalus
- *Documents:* [Practice guideline: Idiopathic normal pressure hydrocephalus: Response to shunting and…](https://doi.org/10.1212/wnl.0000000000002193) (2015); [A Randomized Trial of Shunting for Idiopathic Normal-Pressure Hydrocephalus](https://doi.org/10.1056/nejmoa2503109) (2025)
- <sub>`neuros-031`, checked by an AI acting as a specialist</sub>

**Offer a shunt when tests also suggest Alzheimer disease?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Shunt with goals limited to walking / Longer drainage test first / No shunt, treat dementia and gait
- *It depends on:* walking gain after drainage, main problem gait or memory, Alzheimer markers, dementia stage, interest in amyloid-lowering drugs, frailty and life goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`neuros-176`, checked by an AI acting as a specialist</sub>

**Which step when subdural fluid or blood appears after a shunt for normal pressure hydrocephalus?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Raise the valve setting and rescan / Drain the collection and raise the setting / Tie off the shunt / Watch without change
- *It depends on:* headache or new deficit, thickness and fresh blood, valve setting and type, anticoagulant, fall, gait gain so far
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`neuros-177`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Open spina bifida</b> (3)</summary>

**Shunt a newborn with spina bifida and large ventricles, or wait?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Watch with ultrasound and head measures / Shunt / Endoscopic opening with choroid plexus cautery
- *It depends on:* head growth, soft spot, breathing pauses or weak cry, wound leak, ventricle trend, repaired before birth
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CNS: myelomeningocele; Spina Bifida Association: care of people with spina bifida
- *Documents:* [Congress of Neurological Surgeons Systematic Review and Evidence-Based Guidelines for…](https://doi.org/10.1093/neuros/nyz261) (2019)
- <sub>`neuros-178`, checked by an AI acting as a specialist</sub>

**Which first when a baby with spina bifida has noisy breathing or breathing pauses?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Secure the airway and check or revise the shunt / Hindbrain decompression / Tracheostomy with airway support
- *It depends on:* shunt present and working, ventricle size, vocal cord movement, swallowing, speed of decline, hindbrain crowding
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Spina Bifida Association: care of people with spina bifida
- <sub>`neuros-179`, checked by an AI acting as a specialist</sub>

**Close an open spinal defect in the first two days, or delay?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Close within two days / Delay with antibiotics until stable / Close and place a shunt together
- *It depends on:* breathing and heart stability, leaking sac, meningitis signs, large ventricles, other fatal anomaly, travel to surgeon
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CNS: myelomeningocele; Spina Bifida Association: care of people with spina bifida
- *Documents:* [Congress of Neurological Surgeons Systematic Review and Evidence-Based Guideline on Closure of…](https://doi.org/10.1093/neuros/nyz264) (2019)
- <sub>`neuros-180`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Penetrating brain injury</b> (4)</summary>

**Order catheter angiography when CT angiography looks normal after a penetrating brain injury?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* No further vessel imaging / Catheter angiography now / Repeat vessel imaging in one to two weeks
- *It depends on:* bullet path near large vessels, metal blur on CT, delayed or unexplained bleeding, clot in the fluid spaces, days since injury, kidney function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* BTF: penetrating traumatic brain injury
- *Documents:* [Brain Trauma Foundation Guidelines for the Management of Penetrating Traumatic Brain Injury,…](https://doi.org/10.1227/neu.0000000000003738) (2026)
- <sub>`neuros-181`, checked by an AI acting as a specialist</sub>

**Which vessel imaging before removing an object still stuck in the skull?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* CT angiography, then removal in surgery / Catheter angiography first / Straight to surgery when the patient is worsening
- *It depends on:* object path near an artery or venous sinus, pupils and alertness, metal blur, hours to surgery, bleeding around it, blood pressure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* BTF: penetrating traumatic brain injury
- *Documents:* [Brain Trauma Foundation Guidelines for the Management of Penetrating Traumatic Brain Injury,…](https://doi.org/10.1227/neu.0000000000003738) (2026)
- <sub>`neuros-182`, checked by an AI acting as a specialist</sub>

**Operate on a gunshot wound to the brain, or close the wound and support?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Clot removal and wound repair with the bone replaced / Clot removal with the bone left out / Simple wound closure and ICU care / Comfort-focused care
- *It depends on:* Glasgow Coma Scale after resuscitation, pupils, bullet path across both sides, clot size, clotting tests, known wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* BTF: penetrating traumatic brain injury
- *Documents:* [Brain Trauma Foundation Guidelines for the Management of Penetrating Traumatic Brain Injury,…](https://doi.org/10.1227/neu.0000000000003738) (2026)
- <sub>`neuros-033`, checked by an AI acting as a specialist</sub>

**Remove deep bullet or bone fragments, or leave them in place?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Leave deep fragments and watch / Remove only what is easy to reach / Return to remove when infection or movement appears
- *It depends on:* depth and speech or movement areas, fragment moving on repeat scan, clot or fluid leak, infection signs, metal type, early or late after injury
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* BTF: penetrating traumatic brain injury
- *Documents:* [Brain Trauma Foundation Guidelines for the Management of Penetrating Traumatic Brain Injury,…](https://doi.org/10.1227/neu.0000000000003738) (2026)
- <sub>`neuros-183`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Perioperative spine care</b> (16)</summary>

**Postpone elective spinal fusion to treat weak bone first?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Operate as planned / Treat bone first then operate / Change to a smaller operation without fusion
- *It depends on:* bone density, prior fragility fracture, age, steroid use, nerve deficit progression, number of levels to fuse
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CNS: perioperative spine guidelines, osteoporosis
- *Documents:* [AO Spine Clinical Practice Recommendations: Evaluation, Implications and Management of…](https://doi.org/10.1177/21925682251357200) (2026); [Congress of Neurological Surgeons Systematic Review and Evidence-Based Guidelines for…](https://doi.org/10.1093/neuros/nyab317) (2021)
- <sub>`neuros-034`, checked by an AI acting as a specialist</sub>

**Postpone elective spine surgery to improve diabetes, smoking or nutrition first?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Operate as planned / Delay for diabetes, smoking and nutrition treatment / Choose surgery without fusion
- *It depends on:* A1c, nicotine use, albumin and weight loss, weakness or cord signs, fusion planned, earlier wound infection
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CNS: perioperative spine guidelines, surgical risk
- *Documents:* [Congress of Neurological Surgeons Systematic Review and Evidence-Based Guidelines for…](https://doi.org/10.1093/neuros/nyab316) (2021)
- <sub>`neuros-184`, checked by an AI acting as a specialist</sub>

**Who should have nose and skin treatment for staph before spine implant surgery?**

- *When:* Prevent and screen · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Swab and treat only carriers / Treat everyone having an implant / Give skin wash alone
- *It depends on:* nose swab result, implant planned, past staph infection, days before surgery, mupirocin resistance or allergy, recent hospital stay
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SHEA/IDSA/APIC: surgical site infection prevention; CDC: surgical site infection prevention
- <sub>`neuros-293`, draft</sub>

**How long before planned spine surgery to stop a blood thinner, and when to restart?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop on the drug's standard schedule and restart once bleeding risk settles / Stop earlier because of kidney function / Bridge with a short-acting drug / Delay surgery until the drug can stop
- *It depends on:* drug and last dose, kidney function, reason for the drug and clot risk, recent stent, size of the operation, drain output after surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NASS: antithrombotic therapy in spine surgery
- *Documents:* [Antithrombotic Therapies for Adults Undergoing Spine Surgery, 2nd Edition, with Appropriate…](https://www.spine.org/Research/Clinical-Guidelines) (2025)
- <sub>`neuros-291`, draft</sub>

**Give heparin to prevent clots after spine surgery, or use leg compression alone?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Leg compression and early walking / Heparin started days after surgery / Early heparin with nerve checks
- *It depends on:* cancer or past clot, cord injury or poor walking, size and route of surgery, wound drainage, spinal canal opened, kidney function
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NASS: antithrombotic therapies in spine surgery
- *Documents:* [Antithrombotic Therapies for Adults Undergoing Spine Surgery, 2nd Edition, with Appropriate…](https://www.spine.org/Research/Clinical-Guidelines) (2025); [Management of Anticoagulation/Antiplatelet Medication and Venous Thromboembolism Prophylaxis…](https://vivo.weill.cornell.edu/display/pubid36730667)
- <sub>`neuros-185`, checked by an AI acting as a specialist</sub>

**Which action first when nerve monitoring signals drop during spine surgery?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Raise pressure and check anesthesia and leads / Reverse the last correction or remove a screw / Wake-up test / Stop and finish at a later stage
- *It depends on:* step just performed, blood pressure, anesthetic change, blood count, temperature, electrode fault
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Praxis Spinal Cord Institute: intraoperative spinal cord injury; Scoliosis Research Society: neuromonitoring in spinal deformity surgery
- *Documents:* [A Clinical Practice Guideline for Prevention, Diagnosis and Management of Intraoperative…](https://doi.org/10.1177/21925682231202343) (2024); [Neuroanesthetic Emergencies: Critical Event Treatment Guides](https://neuroanesthesia.stanford.edu/sites/g/files/sbiybj26536/files/media/file/neuroanesthetic_emergencies.pdf) (2018)
- *Also faced in:* [Anesthesia and pain](anesthesia-and-pain.md)
- <sub>`neuros-035`, checked by an AI acting as a specialist</sub>

**Put antibiotic powder into the wound at the end of this spine operation?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Use powder with standard IV antibiotics / Use standard IV antibiotics only / Broaden IV cover instead
- *It depends on:* implant used, diabetes or obesity, past wound infection, staph carrier status, antibiotic allergy, spinal fluid leak during surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NASS: antibiotic prophylaxis in spine surgery
- <sub>`neuros-294`, draft</sub>

**Repair a spinal fluid leak that shows days after lumbar surgery?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Bed rest and wound oversewing / Lumbar drain or blood patch / Return to surgery for dural repair
- *It depends on:* clear wound drainage, headache on standing, fever or meningism, fluid collection on MRI, size of tear at surgery, wound healing
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`neuros-186`, checked by an AI acting as a specialist</sub>

**Return to the operating room for new leg weakness hours after spine surgery?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Reopen at once / Emergency MRI first / Repeat examination within the hour
- *It depends on:* weakness trend, pain, bladder function, drain output, anticoagulant given, time to MRI
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`neuros-036`, checked by an AI acting as a specialist</sub>

**Revise a misplaced spine screw seen on a scan after surgery?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch with repeat examination / Remove or replace the screw now / Vessel imaging with vascular surgeon before removal
- *It depends on:* new weakness or nerve pain, breach side and distance, contact with aorta or gullet, monitoring signals, fixation strength, hours since surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`neuros-187`, checked by an AI acting as a specialist</sub>

**Which emergency step for vision loss on waking from face-down spine surgery?**

- *When:* Monitor · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Bedside eye specialist exam while correcting blood pressure and blood count / Brain and eye MRI / Lower eye pressure at once when tight
- *It depends on:* one or both eyes, pupils, eye pain or pressure, blood count, blood pressure, surgery length
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASA: perioperative visual loss in spine surgery
- *Documents:* [Practice Advisory for Perioperative Visual Loss Associated with Spine Surgery 2019: An Updated…](https://doi.org/10.1097/aln.0000000000002503) (2019)
- <sub>`neuros-188`, checked by an AI acting as a specialist</sub>

**Stop preventive antibiotics within a day of spine surgery, or continue while the drain stays in?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop at or within a day of wound closure / Continue until the drain is out / Stop and test when infection is suspected
- *It depends on:* implants placed, drain output and days, known MRSA, spinal fluid leak, earlier infection or radiation, kidney function and C. difficile history
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NASS: antibiotic prophylaxis in spine surgery
- <sub>`neuros-274`, draft</sub>

**Take out the wound drain after spine surgery today?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Take it out today / Keep it one more day / Take off suction and watch / Test the fluid for a leak
- *It depends on:* output over the last shift, clear fluid suggesting a leak, size of the operation, blood thinner restart time, days in place, going home today
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`neuros-301`, draft</sub>

**Take out the bladder catheter the morning after spine surgery?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Take it out early and scan the bladder / Keep it until walking / Keep it and examine for cord or nerve pressure
- *It depends on:* walking yet, opioid dose, prostate trouble, past retention, new leg weakness or numbness, spinal fluid leak on bed rest
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: catheter-associated urinary infection prevention; ERAS Society: lumbar fusion care
- <sub>`neuros-302`, draft</sub>

**Send home the same day after one-level neck or lumbar surgery, or keep overnight?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home after a set observation time / Overnight ward stay / Monitored bed for airway risk
- *It depends on:* front neck surgery with airway risk, sleep apnea, leg and arm strength, bladder emptying, pain control, adult at home and distance
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`neuros-275`, draft</sub>

**Refill, taper or stop opioids at the first visit after spine surgery?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop and use other pain relief / Taper over a set period / Refill once with a review date / Look for a surgical cause of pain
- *It depends on:* weeks since surgery, opioid use before surgery, pain trend, daily function, sedatives or sleep apnea, prescription monitoring record
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: opioid prescribing; AANS and CNS: perioperative spine guidelines
- <sub>`neuros-315`, draft</sub>

</details>

<details>
<summary><b>Peripheral nerve injury</b> (2)</summary>

**Explore a damaged limb nerve that shows no recovery, or keep waiting?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Wait with repeat nerve studies / Explore and graft / Nerve transfer / Tendon transfer later
- *It depends on:* open or closed injury, months since injury, reinnervation on needle study, advancing tingling sign, distance to target muscle, nerve gap on ultrasound or MRI
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Clinical Practice Guideline: The Treatment of Peripheral Nerve Injuries](https://doi.org/10.3238/arztebl.m2024.0071) (2024)
- <sub>`neuros-069`, checked by an AI acting as a specialist</sub>

**Operate on a baby's birth injury of the arm nerves when elbow bending has not returned?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Therapy and recheck / Nerve graft or nerve transfer / Later tendon transfer or shoulder surgery
- *It depends on:* age in months, biceps recovery, hand function and droopy eyelid, nerve root torn from the cord on imaging, shoulder position, family access to therapy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`neuros-189`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Pituitary tumor surgery</b> (8)</summary>

**Chase pituitary tumor into the cavernous sinus, or leave it for later radiation?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Leave the remnant and watch / Leave the remnant and give radiosurgery / Remove it from the sinus in an expert center
- *It depends on:* hormone-secreting or silent tumor, how far it wraps the carotid artery, firmness, distance from optic nerves, eye movement nerves, surgeon experience
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CNS: nonfunctioning pituitary adenoma; Pituitary Society: radiotherapy for pituitary adenomas
- *Documents:* [Congress of Neurological Surgeons Systematic Review and Evidence-Based Guideline for the…](https://doi.org/10.1227/neu.0000000000001385) (2016); [Pituitary Society Delphi consensus on the role of radiotherapy for pituitary adenomas](https://doi.org/10.1007/s11102-026-01759-6) (2026)
- <sub>`neuros-190`, checked by an AI acting as a specialist</sub>

**Go back to surgery at once for new sight loss hours after pituitary surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Reopen at once / Emergency CT or MRI, then reopen for a clot or tight packing / Raise blood pressure and recheck within the hour if the scan is clear
- *It depends on:* sight before surgery, speed of loss, pupils, drowsiness, headache, blood pressure and time to a scan
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`neuros-191`, checked by an AI acting as a specialist</sub>

**Offer surgery instead of a long-term dopamine drug for a small prolactinoma?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Dopamine drug / Surgery through the nose in an expert center / Switch to another dopamine drug
- *It depends on:* tumor size and spread into the cavernous sinus, drug tolerance and impulse control effects, pregnancy plans, prolactin response, surgeon volume, patient preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Pituitary Society: prolactinoma; Endocrine Society: hyperprolactinemia
- *Documents:* [Diagnosis and management of prolactin-secreting pituitary adenomas: a Pituitary Society…](https://doi.org/10.1038/s41574-023-00886-5) (2023)
- <sub>`neuros-192`, checked by an AI acting as a specialist</sub>

**Operate within days, or plan ahead, when a pituitary tumor is dimming sight?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Surgery within days / Planned surgery within weeks / Dopamine drug first when prolactin is very high
- *It depends on:* speed of vision loss, visual field and optic nerve scan results, prolactin level, sudden headache, morning cortisol, fitness for surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CNS: nonfunctioning pituitary adenoma
- *Documents:* [Congress of Neurological Surgeons Systematic Review and Evidence-Based Guideline on Primary…](https://doi.org/10.1227/neu.0000000000001389) (2016); [Congress of Neurological Surgeons Systematic Review and Evidence-Based Guideline on…](https://doi.org/10.1227/neu.0000000000001388) (2016)
- <sub>`neuros-193`, checked by an AI acting as a specialist</sub>

**Return to surgery for a nose fluid leak after pituitary surgery, or try a lumbar drain first?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Early surgical repair / Lumbar drain with bed rest / Repair plus lumbar drain / Brief watch while the fluid test runs
- *It depends on:* fluid test for a spinal fluid marker, days since surgery, air or low pressure in the head, fever or stiff neck, size of the opening, obesity
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`neuros-194`, checked by an AI acting as a specialist</sub>

**Allow a CPAP mask the first nights after pituitary or skull base surgery?**

- *When:* Monitor · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Restart CPAP now / Use oxygen by face tent, head up and close monitoring / Use a mouth-only device / Restart after the repair is checked
- *It depends on:* severity of sleep apnea, spinal fluid leak repaired, nasal packing, oxygen level asleep, opioid use, surgeon's repair method
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASA: perioperative sleep apnea care; Local policy
- <sub>`neuros-306`, draft</sub>

**Limit fluids for the week after pituitary surgery to prevent low sodium?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Fluid limit plus a planned sodium test / Planned sodium test without a limit / Drink to thirst when vasopressin is lacking
- *It depends on:* high urine output from vasopressin lack, sodium at discharge, steroid replacement, age, diuretic use, access to a blood test
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CNS: functioning pituitary adenoma perioperative care
- *Documents:* [Congress of Neurological Surgeons Systematic Review and Evidence-Based Guidelines for the Role…](https://doi.org/10.1227/neu.0000000000003608) (2025)
- <sub>`neuros-195`, checked by an AI acting as a specialist</sub>

**When to check sodium after going home from pituitary surgery?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* One test about a week after surgery / Two or more tests over the first two weeks / Test only for symptoms with clear return advice
- *It depends on:* sodium at discharge, urine output pattern, headache or nausea, fluid limit followed, age, distance to a lab
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AACE: care after pituitary surgery
- <sub>`neuros-307`, draft</sub>

</details>

<details>
<summary><b>Planned surgery day checks</b> (1)</summary>

**Go ahead today with planned brain or spine surgery when a fever, rash or high glucose turns up?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Go ahead as planned / Correct the problem and go later today / Postpone and treat first
- *It depends on:* temperature and source, skin over the cut site, glucose now, implant planned, speed of decline if delayed, next free date
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: surgical site infection prevention; ADA: hospital diabetes care
- <sub>`neuros-292`, draft</sub>

</details>

<details>
<summary><b>Seizure prevention</b> (1)</summary>

**Stop the preventive antiseizure drug early after brain injury or craniotomy with no seizures?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop after the first week / Continue for a longer set course / Continue pending EEG and neurology review
- *It depends on:* seizure since injury or surgery, days on the drug, cortical bruise or clot, tumor type and site, EEG findings, drug side effects
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCS: seizure prevention after traumatic brain injury; BTF: severe traumatic brain injury
- *Documents:* [Guidelines for Seizure Prophylaxis in Adults Hospitalized with Moderate-Severe Traumatic Brain…](https://doi.org/10.1007/s12028-023-01907-x) (2024); [Guidelines for Seizure Prophylaxis in Patients Undergoing Supratentorial Neurosurgery: A…](https://doi.org/10.1007/s12028-026-02522-2) (2026)
- *Also faced in:* [Rehabilitation medicine](rehabilitation-medicine.md)
- <sub>`neuros-070`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Severe traumatic brain injury</b> (13)</summary>

**Send a comatose head injury patient straight to a neurosurgical center, or stabilize and scan locally first?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Transfer at once with airway secured / Control bleeding locally, then transfer / Local CT only while transport is coming
- *It depends on:* pupil change, airway and oxygen, blood pressure and other bleeding, travel time, local CT and surgeon, blood thinner
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACS: traumatic brain injury best practices; BTF: prehospital traumatic brain injury
- *Documents:* [Best Practices Guidelines: The Management of Traumatic Brain Injury](https://ww2.facs.org/media/vgfgjpfk/best-practices-guidelines-traumatic-brain-injury.pdf) (2024); [Guidelines for Prehospital Management of Traumatic Brain Injury 3rd Edition: Executive Summary](https://doi.org/10.1227/neu.0000000000002672) (2023)
- <sub>`neuros-196`, checked by an AI acting as a specialist</sub>

**Move an unstable brain injury patient to CT now, or scan at the bedside or wait?**

- *When:* Choose tests · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Go now with a full transport team / Use a portable scanner / Steady the patient first and go within hours
- *It depends on:* brain pressure when lying flat, blood pressure and oxygen needs, what the scan would change, portable scanner on site, staff for the trip, time since last scan
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACS: traumatic brain injury; SCCM: transport of critically ill patients
- <sub>`neuros-290`, draft</sub>

**Is a sudden high brain pressure reading real or a monitor fault?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Treat as real now and check the monitor at the same time / Re-level, re-zero and straighten the neck first / Replace or add a second monitor
- *It depends on:* waveform shape, pupils and exam, recent turning or suction, zero level of the sensor, neck position, drain open or closed
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* BTF: severe traumatic brain injury; NCS: brain pressure monitoring
- <sub>`neuros-289`, draft</sub>

**Limit life support in the first days after a devastating brain injury?**

- *When:* Risk and prognosis · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Continue full treatment and reassess / Time-limited trial with set goals / Comfort-focused care
- *It depends on:* age, Glasgow Coma Scale after resuscitation, pupils, CT findings, sedatives on board, prior wishes
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* NCS: devastating brain injury; ACS: traumatic brain injury best practices
- *Documents:* [Guidelines for Neuroprognostication in Critically Ill Adults with Moderate-Severe Traumatic…](https://doi.org/10.1007/s12028-023-01902-2) (2024)
- <sub>`neuros-037`, checked by an AI acting as a specialist</sub>

**Share a calculated outcome score with the family in the first days after severe brain injury?**

- *When:* Risk and prognosis · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Share it with its wide range of doubt / Describe the outlook without a number / Wait and repeat the exam off sedation
- *It depends on:* age, coma score after resuscitation, pupils, CT findings, drugs that cloud the exam, wishes for numbers or plain words
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* NCS: outcome prediction after traumatic brain injury; ACS: traumatic brain injury best practices
- *Documents:* [Guidelines for Neuroprognostication in Critically Ill Adults with Moderate-Severe Traumatic…](https://doi.org/10.1007/s12028-023-01902-2) (2024)
- <sub>`neuros-197`, checked by an AI acting as a specialist</sub>

**Remove part of the skull when brain pressure stays high despite full medical treatment?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Large craniectomy / Continue or step up medical treatment / Barbiturate coma
- *It depends on:* age, pupils, how long and how high pressure has been, CT findings, likely disability, prior wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* BTF: decompressive craniectomy
- *Documents:* [Guidelines for the Management of Severe Traumatic Brain Injury: 2020 Update of the…](https://doi.org/10.1093/neuros/nyaa278) (2020); [A management algorithm for patients with intracranial pressure monitoring: the Seattle…](https://doi.org/10.1007/s00134-019-05805-9) (2019)
- <sub>`neuros-038`, checked by an AI acting as a specialist</sub>

**Which operation first when a patient has both belly bleeding and a brain clot?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stop the belly bleeding first / Both operations at the same time / Brain surgery first when blood pressure holds / Head CT on the way to surgery
- *It depends on:* blood pressure response to blood, pupil change, CT brain done or not, clot size and shift, two teams present, clotting tests
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACS: traumatic brain injury best practices
- *Documents:* [Best Practices Guidelines: The Management of Traumatic Brain Injury](https://ww2.facs.org/media/vgfgjpfk/best-practices-guidelines-traumatic-brain-injury.pdf) (2024)
- <sub>`neuros-198`, checked by an AI acting as a specialist</sub>

**Correct a raised INR or low platelets before placing a brain pressure monitor, or place it now?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Correct first, then place / Place a tissue probe now while correcting / Treat by exam and CT until corrected
- *It depends on:* INR and cause, platelet count, anticoagulant or antiplatelet drug, viscoelastic clotting test, pupil change, monitor type
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACS: traumatic brain injury best practices
- *Documents:* [Best Practices Guidelines: The Management of Traumatic Brain Injury](https://ww2.facs.org/media/vgfgjpfk/best-practices-guidelines-traumatic-brain-injury.pdf) (2024)
- <sub>`neuros-199`, checked by an AI acting as a specialist</sub>

**Start clot-prevention heparin soon after a traumatic brain bleed?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Leg compression devices only for now / Low-molecular-weight heparin / Unfractionated heparin
- *It depends on:* bleed stability on repeat CT, pressure monitor in place, recent craniotomy, other injuries, immobility, kidney function
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACS: traumatic brain injury best practices; BTF: severe traumatic brain injury
- *Documents:* [Best Practices Guidelines: The Management of Traumatic Brain Injury](https://ww2.facs.org/media/vgfgjpfk/best-practices-guidelines-traumatic-brain-injury.pdf) (2024)
- <sub>`neuros-039`, checked by an AI acting as a specialist</sub>

**Which brain pressure monitor: a drain in the ventricle or a probe in the brain tissue?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Drain in the ventricle / Probe in the brain tissue / Both together
- *It depends on:* ventricle size and shift, need to drain fluid, clotting tests, infection risk, expected days of monitoring, surgeon available to place it
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACS: traumatic brain injury best practices; BTF: severe traumatic brain injury
- *Documents:* [Best Practices Guidelines: The Management of Traumatic Brain Injury](https://ww2.facs.org/media/vgfgjpfk/best-practices-guidelines-traumatic-brain-injury.pdf) (2024)
- <sub>`neuros-200`, checked by an AI acting as a specialist</sub>

**Add a brain oxygen probe to pressure monitoring after severe brain injury?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Pressure monitoring alone / Add a brain oxygen probe / Add blood flow or pressure regulation testing
- *It depends on:* coma score, brain pressure and perfusion trend, lung injury, hemoglobin, CT injury pattern, team trained to use it
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACS: traumatic brain injury best practices; BTF: severe traumatic brain injury
- *Documents:* [A management algorithm for adult patients with both brain oxygen and intracranial pressure…](https://doi.org/10.1007/s00134-019-05900-x) (2020); [Best Practices Guidelines: The Management of Traumatic Brain Injury](https://ww2.facs.org/media/vgfgjpfk/best-practices-guidelines-traumatic-brain-injury.pdf) (2024)
- <sub>`neuros-201`, checked by an AI acting as a specialist</sub>

**Take out the brain pressure monitor now, or keep it another day?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Remove it / Keep it while sedation is lightened / Repeat CT, then decide
- *It depends on:* hours of normal pressure without treatment, exam off sedation, latest CT, days in place, surgery still planned, infection signs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [A management algorithm for patients with intracranial pressure monitoring: the Seattle…](https://doi.org/10.1007/s00134-019-05805-9) (2019)
- <sub>`neuros-202`, checked by an AI acting as a specialist</sub>

**Which treatment next when brain pressure rises despite sedation and head-up position?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Drain spinal fluid / Hypertonic saline / Mannitol / Repeat CT and call surgeon
- *It depends on:* ventricular drain already in place, blood pressure and perfusion trend, sodium and osmolality, kidney function, pupils or new clot on CT, carbon dioxide level
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* BTF: severe traumatic brain injury; NCS: cerebral edema
- *Documents:* [A management algorithm for patients with intracranial pressure monitoring: the Seattle…](https://doi.org/10.1007/s00134-019-05805-9) (2019); [Guidelines for the Acute Treatment of Cerebral Edema in Neurocritical Care Patients](https://doi.org/10.1007/s12028-020-00959-7) (2020)
- *Also faced in:* [Critical care](critical-care.md)
- <sub>`neuros-040`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Shunt and drain infection</b> (5)</summary>

**Continue antibiotics for as long as an external brain drain stays in?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Dose at insertion only / Continue until removal / Coated catheter without continued antibiotics
- *It depends on:* expected drain days, coated catheter, leak at the site, recent brain surgery, resistant germ or C. difficile risk, immune problem
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCS: external ventricular drains; IDSA: healthcare-associated ventriculitis and meningitis
- *Documents:* [2017 Infectious Diseases Society of America's Clinical Practice Guidelines for…](https://doi.org/10.1093/cid/ciw861) (2017)
- <sub>`neuros-203`, checked by an AI acting as a specialist</sub>

**Is the spinal fluid from a ventricular drain infected or only inflamed?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Start antibiotics and change the drain / Repeat sample and hold treatment / Start antibiotics pending culture
- *It depends on:* cell count trend, culture and Gram stain, fluid glucose, fever, mental status, blood in fluid, days since placement
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: healthcare-associated ventriculitis and meningitis
- *Documents:* [2017 Infectious Diseases Society of America's Clinical Practice Guidelines for…](https://doi.org/10.1093/cid/ciw861) (2017)
- <sub>`neuros-041`, checked by an AI acting as a specialist</sub>

**Add antibiotics into the ventricle when a drain or shunt infection is not clearing?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Intravenous drug alone / Add ventricular doses / Change the drain and look for pus first
- *It depends on:* germ and resistance, days of positive cultures, hardware removed or not, ventricle size, kidney function, seizures
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: healthcare-associated ventriculitis and meningitis
- *Documents:* [2017 Infectious Diseases Society of America's Clinical Practice Guidelines for…](https://doi.org/10.1093/cid/ciw861) (2017)
- *Also faced in:* [Infectious disease](infectious-disease.md)
- <sub>`neuros-204`, checked by an AI acting as a specialist</sub>

**Put a new shunt in now, or wait longer, after a shunt infection?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Replace after a set number of clean days / Wait for a longer course / Test without drainage to see if a shunt is still needed
- *It depends on:* germ, days of clean cultures, fluid cell count and protein, still needs drainage, belly infection, drain days so far
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: healthcare-associated ventriculitis and meningitis
- *Documents:* [2017 Infectious Diseases Society of America's Clinical Practice Guidelines for…](https://doi.org/10.1093/cid/ciw861) (2017)
- <sub>`neuros-205`, checked by an AI acting as a specialist</sub>

**Remove an infected shunt fully, or treat with the shunt in place?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Full removal with temporary drain / Bring out the lower end first / Antibiotics with shunt left in
- *It depends on:* germ, fluid culture trend, shunt dependence, abdominal infection, wound state, surgical risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: healthcare-associated ventriculitis and meningitis; CNS: pediatric hydrocephalus
- *Documents:* [Pediatric Hydrocephalus: Systematic Literature Review and Evidence-based Guidelines](https://www.cns.org/guideline/pediatric-hydrocephalus-guideline/) (2020); [2017 Infectious Diseases Society of America's Clinical Practice Guidelines for…](https://doi.org/10.1093/cid/ciw861) (2017)
- <sub>`neuros-042`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Shunt malfunction</b> (6)</summary>

**Send a child with a shunt and new headache and vomiting to emergency now, or to clinic today?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Emergency department with scan now / Ambulance to a neurosurgical center when drowsy / Same-day neurosurgery review when alert and improving
- *It depends on:* drowsiness, vomiting pattern, pattern in past shunt failures, recent shunt surgery, fever, distance from hospital
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`neuros-043`, checked by an AI acting as a specialist</sub>

**Which first scan for a suspected shunt failure?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Rapid MRI plus shunt X-rays / Low-dose CT plus shunt X-rays / Head ultrasound in a baby with an open soft spot / Straight to surgery when consciousness is falling
- *It depends on:* drowsiness, age, minutes to rapid MRI, past radiation, valve that MRI can reset, old scans to compare
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`neuros-206`, checked by an AI acting as a specialist</sub>

**Is new headache in a pregnant woman with a shunt from preeclampsia or shunt failure?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Preeclampsia tests and rapid MRI together / Treat severe blood pressure first, then scan / Neurosurgery exam and shunt tap
- *It depends on:* blood pressure and urine protein, weeks of pregnancy, drowsiness or vomiting, papilledema, old scans, belly pain
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: preeclampsia; Local policy
- *Documents:* [Gestational Hypertension and Preeclampsia: ACOG Practice Bulletin, Number 222](https://doi.org/10.1097/aog.0000000000003891) (2020)
- <sub>`neuros-207`, checked by an AI acting as a specialist</sub>

**Is the shunt failing when the ventricles look unchanged on the scan?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Tap the shunt / Admit and repeat scan with hourly checks / Explore the shunt in surgery / Measure pressure by monitor
- *It depends on:* symptom match with past failures, old scans, shunt X-rays, papilledema, valve type, time since last revision
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`neuros-044`, checked by an AI acting as a specialist</sub>

**Tap the shunt at the bedside when a shunted patient is losing consciousness before surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Emergency tap now / Osmotic drug and straight to surgery / Bedside ventricular drain when the tap is dry
- *It depends on:* pupils and pulse, minutes to surgeon, reservoir present, blockage above the valve likely, skin over the valve, clotting tests
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`neuros-208`, checked by an AI acting as a specialist</sub>

**Check the valve setting after every MRI in a person with an adjustable shunt?**

- *When:* Hand over and follow up · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Check after every MRI / No routine check for a lock-type valve unless symptoms / Skull X-ray to read the setting
- *It depends on:* valve model and MRI lock, setting before the scan, new headache or gait change, scanner strength, clinic access, past resets
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: magnetic fields and programmable shunt valves
- <sub>`neuros-209`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Skull bone replacement</b> (1)</summary>

**Use the stored skull bone, or order a custom plate, when it's time to close the skull?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Use the stored bone / Re-sterilize and use it / Order a custom plate / Delay until infection is cleared
- *It depends on:* culture of the stored bone, storage time and freezer record, bone broken or shrunken, past infection, size of the gap, child or adult
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AATB: tissue storage; Local policy
- <sub>`neuros-311`, draft</sub>

</details>

<details>
<summary><b>Skull fracture and fluid leak</b> (5)</summary>

**Give pneumococcal vaccine to a patient whose skull fracture leaks spinal fluid?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Vaccinate before discharge / Vaccinate at follow-up / No dose when records show it is complete
- *It depends on:* age, past pneumococcal doses, leak stopped or ongoing, immune problem, surgery planned, days since injury
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: pneumococcal vaccine recommendations
- <sub>`neuros-210`, checked by an AI acting as a specialist</sub>

**Is a soft lump over a toddler's old skull fracture a growing fracture that needs repair?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* MRI now / Ultrasound, then decide / Surgical repair / Recheck in weeks
- *It depends on:* age at injury, fracture width at first, weeks since injury, pulsing swelling, seizures or weakness, widening on new image
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`neuros-211`, checked by an AI acting as a specialist</sub>

**Give antibiotics to prevent meningitis when a skull base fracture leaks spinal fluid?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No antibiotics, watch for fever / Antibiotics only around repair / Spinal fluid test and treatment when infection is suspected
- *It depends on:* days of leak, fever or stiff neck, planned repair, open wound, immune problem, pneumococcal vaccine status
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: healthcare-associated ventriculitis and meningitis
- *Documents:* [2017 Infectious Diseases Society of America's Clinical Practice Guidelines for…](https://doi.org/10.1093/cid/ciw861) (2017)
- <sub>`neuros-212`, checked by an AI acting as a specialist</sub>

**Lift a depressed skull fracture in surgery, or treat it without an operation?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Wound care without lifting / Early surgery to clean and lift / Leave it when it lies over a venous sinus and watch
- *It depends on:* depth against bone thickness, open or closed wound, torn brain cover or air inside, site over a venous sinus, visible deformity, brain clot below
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACS: traumatic brain injury best practices; BTF: surgical management of traumatic brain injury
- *Documents:* [Best Practices Guidelines: The Management of Traumatic Brain Injury](https://ww2.facs.org/media/vgfgjpfk/best-practices-guidelines-traumatic-brain-injury.pdf) (2024)
- <sub>`neuros-213`, checked by an AI acting as a specialist</sub>

**Which step when spinal fluid still drips from the nose or ear days after a skull fracture?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Rest and wait a few more days / Lumbar drain / Repair through the nose / Open skull repair
- *It depends on:* days of leak, nose or ear source, air inside the skull, bone gap on CT, past meningitis, raised brain pressure or blocked flow
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: healthcare-associated ventriculitis and meningitis
- *Documents:* [2017 Infectious Diseases Society of America's Clinical Practice Guidelines for…](https://doi.org/10.1093/cid/ciw861) (2017)
- <sub>`neuros-214`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Spinal cord injury</b> (10)</summary>

**Is breathing failure likely enough to intubate early after a high neck cord injury?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Planned early intubation with the neck protected / ICU watch with repeated breathing measures / Mask or high-flow support with cough assistance
- *It depends on:* injury level and completeness, vital capacity trend, cough strength, carbon dioxide level, chest injury or pneumonia, long transfer ahead
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACS: spine injury best practices
- <sub>`neuros-263`, draft</sub>

**Decompress an acute spinal cord injury within the first day?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Surgery within the first day / Surgery after stabilization / Traction then surgery
- *It depends on:* injury level and completeness, hours since injury, cord compression on MRI, blood pressure stability, other injuries, age
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Praxis Spinal Cord Institute: acute spinal cord injury; ACS: spine injury best practices
- *Documents:* [An Update of a Clinical Practice Guideline for the Management of Patients With Acute Spinal…](https://doi.org/10.1177/21925682231181883) (2024); [Position Statement on the AO Spine/PRAXIS Clinical Practice Guidelines for the Management of…](https://www.aans.org/files/aans-and-cns-position-statement-cervical-spine-guidelines-final-1?view=1) (2024)
- <sub>`neuros-045`, checked by an AI acting as a specialist</sub>

**Operate early for arm-dominant weakness after a fall with a narrow neck canal and no fracture?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Decompression within the first day / Observe and operate if recovery stalls / Pressure support and rehabilitation without surgery
- *It depends on:* leg and hand strength grade, hours since injury, improving or stalled exam, cord signal and compression, age, blood pressure and lung disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AO Spine: acute spinal cord injury; AANS/CNS: acute spinal cord injury position statement
- *Documents:* [Position Statement on the AO Spine/PRAXIS Clinical Practice Guidelines for the Management of…](https://www.aans.org/files/aans-and-cns-position-statement-cervical-spine-guidelines-final-1?view=1) (2024); [AO Spine Clinical Practice Recommendations for the Surgical Management of Acute Traumatic…](https://doi.org/10.1177/21925682251350941) (2025)
- <sub>`neuros-215`, checked by an AI acting as a specialist</sub>

**Remove a bullet or fragments from the spine, or treat the wound only?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Wound care without spine surgery / Bullet removal and decompression / Dural repair or fixation only
- *It depends on:* complete or partial loss and trend, bullet level, spinal fluid leak, bowel injury on the path, spine stability, lead or movement of the fragment
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACS: spine injury best practices
- *Documents:* [ACS TQIP Best Practices Guidelines: Spine Injury](https://ww2.facs.org/media/k45gikqv/spine_injury_guidelines.pdf) (2022)
- <sub>`neuros-216`, checked by an AI acting as a specialist</sub>

**Add bone removal from the back when front surgery may leave the injured cord tight?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Front surgery alone / Front surgery plus laminectomy / Laminectomy with ultrasound check of the cord
- *It depends on:* cord swelling length on MRI, complete or partial loss, canal width, spinal fluid seen around the cord on ultrasound, number of levels, blood loss
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AO Spine: acute spinal cord injury
- *Documents:* [AO Spine Clinical Practice Recommendations for the Surgical Management of Acute Traumatic…](https://doi.org/10.1177/21925682251350941) (2025)
- <sub>`neuros-217`, checked by an AI acting as a specialist</sub>

**Give high-dose methylprednisolone in the first hours after spinal cord injury?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No steroid / Time-limited infusion after a documented discussion
- *It depends on:* hours since injury, complete or partial loss, neck or chest level, brain injury, infection or bleeding, diabetes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CNS: acute cervical spine and spinal cord injuries; AO Spine: acute spinal cord injury
- <sub>`neuros-218`, checked by an AI acting as a specialist</sub>

**Place a tracheostomy within days of front neck fixation for a high cord injury, or wait?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Tracheostomy within days / Wait for the neck wound to seal / Trial of extubation with cough support
- *It depends on:* injury level and completeness, cough strength and vital capacity, wound state, days on ventilator, secretions, extubation attempts
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACS: spine injury best practices
- *Documents:* [ACS TQIP Best Practices Guidelines: Spine Injury](https://ww2.facs.org/media/k45gikqv/spine_injury_guidelines.pdf) (2022)
- <sub>`neuros-219`, checked by an AI acting as a specialist</sub>

**Raise blood pressure with vasopressors in the first days after spinal cord injury?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Vasopressor to a raised target / Treat low pressure only / Target guided by spinal cord pressure in a trial
- *It depends on:* injury level, completeness, baseline pressure, heart disease, age, days since injury
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Praxis Spinal Cord Institute: acute spinal cord injury; AO Spine: acute spinal cord injury
- *Documents:* [AO Spine Clinical Practice Recommendations for Adjunctive Medical Therapies in Acute Traumatic…](https://doi.org/10.1177/21925682261423534) (2026)
- <sub>`neuros-046`, checked by an AI acting as a specialist</sub>

**Is a rising level of numbness or weakness days after cord injury reversible?**

- *When:* Monitor · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Emergency MRI / Raise blood pressure and re-examine / Return to surgery for a clot or lost alignment
- *It depends on:* change in sensory level, blood pressure, breathing strength, new pain, implant or alignment change, clot prevention dose
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`neuros-220`, checked by an AI acting as a specialist</sub>

**End the raised blood pressure goal early in the first week after spinal cord injury?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Keep the goal to the planned day / Lower the goal but keep support / Stop now because harm outweighs gain
- *It depends on:* days since injury, neurologic exam trend, vasopressor dose, heart rhythm or heart strain, cord decompressed, ICU bed need
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AO Spine and Praxis: acute spinal cord injury
- *Documents:* [An Update of a Clinical Practice Guideline for the Management of Patients With Acute Spinal…](https://doi.org/10.1177/21925682231181883) (2024)
- <sub>`neuros-316`, draft</sub>

</details>

<details>
<summary><b>Spinal cord tumors</b> (3)</summary>

**Biopsy a suspected chordoma or bone cancer of the spine locally, or refer first?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Refer to a sarcoma center before biopsy / CT-guided biopsy along the planned path / Urgent decompression with tissue
- *It depends on:* site and imaging pattern, cord compression, known cancer elsewhere, planned surgical path, tumor center access, pain or instability
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: bone cancer
- *Documents:* [ACR Appropriateness Criteria® Suspected Primary Bone Tumors: 2024 Update](https://doi.org/10.1016/j.jacr.2025.02.020) (2025)
- <sub>`neuros-221`, checked by an AI acting as a specialist</sub>

**Remove or watch a small nerve sheath tumor or meningioma found by chance in the spinal canal?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch with MRI / Surgical removal / Radiosurgery when surgery is unsuitable
- *It depends on:* growth on repeat MRI, cord displacement, gait or bladder signs, age and fitness, neurofibromatosis, tumor site
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: central nervous system cancers
- <sub>`neuros-222`, checked by an AI acting as a specialist</sub>

**Try full removal of a tumor inside the spinal cord, or only biopsy it?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Full removal with nerve monitoring / Biopsy with room made for the cord / Watch with MRI when stable
- *It depends on:* border with cord on MRI, ependymoma or astrocytoma pattern, walking and strength, lung cancer or inflammatory disease, speed of decline, frozen section
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: central nervous system cancers
- <sub>`neuros-223`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Spinal infection</b> (4)</summary>

**Drain a spinal epidural abscess, or treat with antibiotics alone?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Urgent surgical drainage / Antibiotics with hourly nerve checks / Needle drainage plus antibiotics
- *It depends on:* weakness or bladder change, abscess level and length, cord compression, germ found, diabetes, surgical risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: native vertebral osteomyelitis
- *Documents:* [2015 Infectious Diseases Society of America (IDSA) Clinical Practice Guidelines for the…](https://doi.org/10.1093/cid/civ482) (2015)
- <sub>`neuros-047`, checked by an AI acting as a specialist</sub>

**Operate for spinal tuberculosis, or treat with drugs alone?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Drugs with brace and close checks / Surgery from the back / Surgery from front and back / Drain abscess and continue drugs
- *It depends on:* weakness and trend, spine angle, abscess size, child still growing, drug resistance, number of vertebrae
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AO Spine: spinal tuberculosis
- *Documents:* [AO Spine Clinical Practice Recommendations for the Management of Spinal Tuberculosis](https://doi.org/10.1177/21925682261474130) (2026)
- <sub>`neuros-224`, checked by an AI acting as a specialist</sub>

**Remove spinal implants for infection, or wash out and keep them?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Wash out, keep implants and give long antibiotics / Exchange implants / Remove implants once bone has healed
- *It depends on:* weeks since surgery, bone healed or not, loose screws, germ and biofilm drugs, spine stability, wound and patient fitness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: MRSA infections
- <sub>`neuros-225`, checked by an AI acting as a specialist</sub>

**Stabilize the spine in vertebral infection, or rely on antibiotics and a brace?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Antibiotics with brace and X-rays / Percutaneous fixation / Clean out the bone with fixation
- *It depends on:* weakness, spine angle and bone loss, pain on standing, response of inflammation markers, bloodstream infection, surgical risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: native vertebral osteomyelitis
- *Documents:* [2015 Infectious Diseases Society of America (IDSA) Clinical Practice Guidelines for the…](https://doi.org/10.1093/cid/civ482) (2015)
- <sub>`neuros-226`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Spinal metastases</b> (9)</summary>

**Get tissue first or operate now for cord compression with no known cancer?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Decompress now and send tissue / Urgent needle biopsy first / Biopsy an easier site and scan the body
- *It depends on:* walking ability and hours since loss, spine stability, other lesion easier to biopsy, blood protein and tumor marker results, lymphoma or myeloma pattern, bleeding risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: central nervous system cancers
- <sub>`neuros-227`, checked by an AI acting as a specialist</sub>

**Is expected survival long enough to justify major spine tumor surgery?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Major decompression and fixation / Smaller procedure plus radiation / Radiation or comfort care alone
- *It depends on:* tumor type, walking ability, other organ spread, performance status, albumin and blood count, systemic options
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* NASS: neoplastic vertebral fractures; NCCN: central nervous system cancers
- *Documents:* [AO Spine Clinical Practice Recommendations: Current Systemic Oncological Treatments with the…](https://doi.org/10.1177/21925682251324138) (2025)
- <sub>`neuros-049`, checked by an AI acting as a specialist</sub>

**Refer a painful spinal metastasis to a surgeon as unstable before radiation?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Surgical review before radiation / Radiation first / Cement augmentation then radiation
- *It depends on:* pain with movement, spine level, bone loss type, vertebral collapse, alignment, involvement of rear elements
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* NASS: neoplastic vertebral fractures; ASTRO: spinal bone metastases
- *Documents:* [Guideline summary review: an evidence-based clinical guideline for the diagnosis and treatment…](https://doi.org/10.1016/j.spinee.2025.03.019) (2025); [External Beam Radiation Therapy for Palliation of Symptomatic Bone Metastases: An ASTRO…](https://doi.org/10.1016/j.prro.2024.04.018) (2024)
- <sub>`neuros-048`, checked by an AI acting as a specialist</sub>

**Block the tumor blood supply before surgery on a kidney or thyroid spine metastasis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Embolization then surgery within days / Surgery without embolization / Smaller surgery then focused radiation
- *It depends on:* tumor type, enhancement and flow voids, planned bone removal, speed of weakness, artery feeding the cord, kidney function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`neuros-228`, checked by an AI acting as a specialist</sub>

**Decompress the spinal cord before radiation when a metastasis presses on it?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Surgery then radiation / Radiation alone / Limited decompression then focused radiation
- *It depends on:* walking ability and hours since loss, tumor radiation sensitivity, spine stability, expected survival, number of levels, fitness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: central nervous system cancers; ASTRO: spinal bone metastases
- *Documents:* [AO Spine Clinical Practice Recommendations: Reducing the Surgical Footprint of Surgery for…](https://doi.org/10.1177/21925682251352442) (2026); [External Beam Radiation Therapy for Palliation of Symptomatic Bone Metastases: An ASTRO…](https://doi.org/10.1016/j.prro.2024.04.018) (2024)
- *Also faced in:* [Oncology](oncology.md)
- <sub>`neuros-050`, checked by an AI acting as a specialist</sub>

**Try for bone fusion when stabilizing a spine metastasis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Fixation without bone graft / Fixation with graft in likely long survivors
- *It depends on:* expected survival, tumor type and drug options, planned radiation, bone defect size, earlier radiation, spine level
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AO Spine: fusion in spinal metastases
- *Documents:* [AO Spine Clinical Practice Recommendations: An Overview of the Current State of Fusion Surgery…](https://doi.org/10.1177/21925682261426936) (2026)
- <sub>`neuros-229`, checked by an AI acting as a specialist</sub>

**Use small-incision screws or open surgery for an unstable spine metastasis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Percutaneous screws with or without cement / Open decompression and fixation / Cement alone
- *It depends on:* cord compression and weakness, collapse and movement pain, bone quality, expected survival, need for early cancer drugs, earlier radiation
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AO Spine: surgery for spinal metastases
- *Documents:* [AO Spine Clinical Practice Recommendations: Reducing the Surgical Footprint of Surgery for…](https://doi.org/10.1177/21925682251352442) (2026)
- <sub>`neuros-230`, checked by an AI acting as a specialist</sub>

**Which treatment when cord compression returns at a spine level already radiated?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Surgery then focused radiation / Repeat radiation alone / Change cancer drugs with close MRI / Comfort-focused care
- *It depends on:* earlier dose and months since, walking and pace of decline, stability, tumor type, wound and skin state, drug options and survival
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASTRO: spinal bone metastases
- *Documents:* [External Beam Radiation Therapy for Palliation of Symptomatic Bone Metastases: An ASTRO…](https://doi.org/10.1016/j.prro.2024.04.018) (2024)
- <sub>`neuros-231`, checked by an AI acting as a specialist</sub>

**Restart cancer drugs and radiation within weeks of spine tumor surgery, or wait for full healing?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start within a few weeks once the wound is sound / Radiation first then drugs / Wait for full healing or plastic surgery review
- *It depends on:* wound healing, drug effect on healing, earlier radiation, albumin and steroid dose, leftover tumor near the cord, disease elsewhere
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AO Spine: systemic cancer treatment in spinal metastases
- *Documents:* [AO Spine Clinical Practice Recommendations: Current Systemic Oncological Treatments with the…](https://doi.org/10.1177/21925682251324138) (2025)
- <sub>`neuros-232`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Spinal vascular lesions and bleeding</b> (3)</summary>

**Close a spinal dural fistula by surgery or by embolization?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Surgical disconnection / Embolization in the same session as angiogram / Embolization with early surgery if incomplete
- *It depends on:* artery supplying the cord at the same level, catheter access, walking and bladder decline, earlier failed embolization, fitness for surgery, contrast risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`neuros-233`, checked by an AI acting as a specialist</sub>

**Operate on a spinal epidural bleed in a patient on a blood thinner, or reverse and watch?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Reverse and operate at once / Reverse and watch with hourly strength checks / Transfer now to a spine center
- *It depends on:* weakness and hours since onset, improving or worsening exam, bleed length and level, drug and last dose, reason for the drug, fitness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`neuros-234`, checked by an AI acting as a specialist</sub>

**Raise blood pressure or drain spinal fluid after a spontaneous spinal cord stroke?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Avoid low pressure and give standard stroke care / Raise pressure with drugs / Raise pressure plus lumbar drain
- *It depends on:* hours since onset, starting blood pressure, aortic disease, heart disease, blood thinner use, degree of weakness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`neuros-235`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Spine operating room checks</b> (2)</summary>

**Does this spine operation need live nerve monitoring?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Book full monitoring / Book muscle signals only / Go ahead without monitoring / Move the case to a date with monitoring
- *It depends on:* cord compression on MRI, deformity correction, upper back or neck level, existing nerve loss, technologist available, pacemaker or seizure history
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AO Spine and Praxis: cord injury during surgery; AANS and CNS: intraoperative monitoring
- *Documents:* [A Clinical Practice Guideline for Prevention, Diagnosis and Management of Intraoperative…](https://doi.org/10.1177/21925682231202343) (2024)
- <sub>`neuros-296`, draft</sub>

**Repeat the spine level X-ray before removing bone?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Go on from the first image / Repeat the image with a marker on bone / Use 3D imaging or navigation / Ask a second reader before cutting
- *It depends on:* extra or fused vertebrae on scans, marker position clear, obesity or poor image, change in exposure since the first film, upper back level, radiologist or second surgeon available
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Joint Commission: Universal Protocol; NASS: wrong-level surgery prevention
- <sub>`neuros-295`, draft</sub>

</details>

<details>
<summary><b>Spine surgery referrals</b> (2)</summary>

**Which spine referrals see the surgeon first, and which see a therapist or pain clinic first?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Surgeon this week / Surgeon in turn / Therapist or spine nurse first / Return with advice
- *It depends on:* weakness or walking trouble, bladder change, cord pressure on MRI, weeks of treatment tried, cancer or infection history, patient wants surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NASS: appropriate use criteria; ACP: low back pain
- <sub>`neuros-317`, draft</sub>

**Does the file meet the insurer's rules for neck or back fusion?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Send the request now / Ask the clinic for the missing record / Ask for an urgent review / Change the plan with the surgeon
- *It depends on:* diagnosis, weeks of therapy recorded, imaging date and finding, smoking status, weakness or instability recorded, procedure code
- *AI:* ■ acts. Today: early research
- *Guidance to check:* CMS: prior authorization for hospital outpatient services; NASS: coverage recommendations
- <sub>`neuros-318`, draft</sub>

</details>

<details>
<summary><b>Subarachnoid hemorrhage</b> (13)</summary>

**Repeat catheter angiography after a subarachnoid hemorrhage with a normal first angiogram?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat catheter angiogram in about a week / No repeat for a typical blood pattern around the midbrain / MRI of brain and spine
- *It depends on:* blood pattern on CT, quality of the first angiogram, vessel spasm or clot hiding a segment, days since the bleed, neck or back pain, kidney function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: aneurysmal subarachnoid hemorrhage
- *Documents:* [2023 Guideline for the Management of Patients With Aneurysmal Subarachnoid Hemorrhage: A…](https://doi.org/10.1161/str.0000000000000436) (2023)
- *Also faced in:* [Neurology and stroke](neurology-and-stroke.md)
- <sub>`neuros-236`, checked by an AI acting as a specialist</sub>

**Is the risk of delayed brain ischemia low enough to leave ICU early after aneurysm repair?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Stay in ICU through the high-risk days / Step-down bed with frequent nerve checks / Ward bed with a clear plan to return
- *It depends on:* clinical grade, amount of blood on first CT, days since the bleed, artery ultrasound trend, ventricular drain in place, sodium and fluid balance
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AHA/ASA: aneurysmal subarachnoid hemorrhage
- *Documents:* [The VASOGRADE: A Simple Grading Scale for Prediction of Delayed Cerebral Ischemia After…](https://doi.org/10.1161/STROKEAHA.115.008728) (2015)
- *Also faced in:* [Neurology and stroke](neurology-and-stroke.md)
- <sub>`neuros-259`, draft</sub>

**Clip and remove the clot together when a ruptured aneurysm causes a large brain clot?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Clip and remove the clot at once / Coil first, then remove the clot / Add skull bone removal for swelling / Comfort-focused care
- *It depends on:* midline shift, pupil change, clot size and site, aneurysm site on CT angiogram, time to the operating room, age and prior function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: aneurysmal subarachnoid hemorrhage
- *Documents:* [2023 Guideline for the Management of Patients With Aneurysmal Subarachnoid Hemorrhage: A…](https://doi.org/10.1161/str.0000000000000436) (2023)
- <sub>`neuros-237`, checked by an AI acting as a specialist</sub>

**Clip or coil a ruptured brain aneurysm?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Coil / Surgical clip / Coil with balloon or other device support
- *It depends on:* age, aneurysm neck and site, clinical grade, brain clot needing removal, need for antiplatelet drugs, local skill
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: aneurysmal subarachnoid hemorrhage
- *Documents:* [2023 Guideline for the Management of Patients With Aneurysmal Subarachnoid Hemorrhage: A…](https://doi.org/10.1161/str.0000000000000436) (2023)
- <sub>`neuros-051`, checked by an AI acting as a specialist</sub>

**Place a ventricular drain in a drowsy patient with a ruptured aneurysm before it is secured?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Ventricular drain now / Watch with repeat CT / Secure the aneurysm first then drain
- *It depends on:* alertness and clinical grade, ventricle size, blood in the ventricles, time to aneurysm repair, antiplatelet or anticoagulant use, rebleeding risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: aneurysmal subarachnoid hemorrhage
- *Documents:* [2023 Guideline for the Management of Patients With Aneurysmal Subarachnoid Hemorrhage: A…](https://doi.org/10.1161/str.0000000000000436) (2023)
- <sub>`neuros-052`, checked by an AI acting as a specialist</sub>

**Repair a ruptured aneurysm tonight, or first thing in the morning?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repair tonight / First case in the morning with tight blood pressure control / Transfer tonight
- *It depends on:* hours since the bleed, repeat bleeding or falling alertness, blood pressure control, aneurysm size, team on call, transfer time
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: aneurysmal subarachnoid hemorrhage
- *Documents:* [2023 Guideline for the Management of Patients With Aneurysmal Subarachnoid Hemorrhage: A…](https://doi.org/10.1161/str.0000000000000436) (2023)
- <sub>`neuros-238`, checked by an AI acting as a specialist</sub>

**Repair the aneurysm in a deeply comatose or very old patient, or give comfort care?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Drain fluid and stabilize, then decide / Early repair / Comfort-focused care
- *It depends on:* change after ventricular drainage, pupils and brainstem reflexes, age, function before, clot or swelling on CT, prior wishes
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AHA/ASA: aneurysmal subarachnoid hemorrhage
- *Documents:* [2023 Guideline for the Management of Patients With Aneurysmal Subarachnoid Hemorrhage: A…](https://doi.org/10.1161/str.0000000000000436) (2023)
- <sub>`neuros-239`, checked by an AI acting as a specialist</sub>

**Treat vessel spasm from inside the arteries when raised blood pressure isn't enough?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Balloon widening / Drug infusion into the artery / Both together / Continue raised blood pressure and rescan
- *It depends on:* new weakness or speech loss, hours since onset, site of narrowing, perfusion scan, stroke already on CT, heart strain from vasopressors
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: aneurysmal subarachnoid hemorrhage
- *Documents:* [2023 Guideline for the Management of Patients With Aneurysmal Subarachnoid Hemorrhage: A…](https://doi.org/10.1161/str.0000000000000436) (2023)
- <sub>`neuros-240`, checked by an AI acting as a specialist</sub>

**Give a short course of tranexamic acid when repair of a ruptured aneurysm must wait?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No tranexamic acid, control blood pressure and speed up repair or transfer / No tranexamic acid, control blood pressure and monitor closely until the delayed repair / Short course stopped before repair
- *It depends on:* hours since the bleed, hours until repair, past clot or recent stent, seizures, repeat bleeding, kidney function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: aneurysmal subarachnoid hemorrhage
- *Documents:* [Ultra-early tranexamic acid after subarachnoid haemorrhage (ULTRA): a randomised controlled…](https://doi.org/10.1016/S0140-6736%2820%2932518-6) (2021)
- <sub>`neuros-267`, draft</sub>

**Lower high blood pressure before a ruptured aneurysm is repaired, or leave it?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Treat pain and recheck before adding a drug / Gentle infusion with close arterial pressure checks / Leave it until raised brain pressure is relieved
- *It depends on:* current and usual blood pressure, alertness and likely brain pressure, hours until repair, pain or vomiting, pressure swings, heart or kidney disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: aneurysmal subarachnoid hemorrhage
- *Documents:* [2023 Guideline for the Management of Patients With Aneurysmal Subarachnoid Hemorrhage: A…](https://doi.org/10.1161/str.0000000000000436) (2023)
- <sub>`neuros-268`, draft</sub>

**Clamp the ventricular drain early, wean it slowly, or place a permanent shunt?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Early clamp trial / Stepwise wean / Reopen and retry in days / Permanent shunt
- *It depends on:* daily drainage, pressure and alertness with the drain clamped, ventricle size, blood in fluid, days in place, infection signs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: aneurysmal subarachnoid hemorrhage; NCS: external ventricular drains
- *Documents:* [2023 Guideline for the Management of Patients With Aneurysmal Subarachnoid Hemorrhage: A…](https://doi.org/10.1161/str.0000000000000436) (2023)
- <sub>`neuros-241`, checked by an AI acting as a specialist</sub>

**Is new confusion days after an aneurysm bleed due to narrowed brain arteries?**

- *When:* Monitor · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Head CT with CT angiogram and perfusion now / Raise blood pressure at once, then scan / Open or place a ventricular drain / EEG, sodium and infection tests
- *It depends on:* day after bleed, focal weakness, transcranial Doppler trend, sodium, ventricle size, seizures or fever
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: aneurysmal subarachnoid hemorrhage
- *Documents:* [2023 Guideline for the Management of Patients With Aneurysmal Subarachnoid Hemorrhage: A…](https://doi.org/10.1161/str.0000000000000436) (2023)
- <sub>`neuros-053`, checked by an AI acting as a specialist</sub>

**How often, and until which day, to keep scanning brain vessel flow after an aneurysm bleed?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Scan every day / Scan on alternate days / Stop and follow the exam / Swap to CT angiography
- *It depends on:* days since the bleed, amount of blood on CT, last flow speeds, exam possible or sedated, skull window quality, technologist cover
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: aneurysmal subarachnoid hemorrhage
- *Documents:* [2023 Guideline for the Management of Patients With Aneurysmal Subarachnoid Hemorrhage: A…](https://doi.org/10.1161/str.0000000000000436) (2023)
- <sub>`neuros-308`, draft</sub>

</details>

<details>
<summary><b>Subdural hematoma</b> (13)</summary>

**Start an abuse workup for an infant with a subdural hematoma?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Full abuse workup and child protection report / Bleeding and metabolic tests alongside abuse workup / Medical follow-up only when a clear accident explains it
- *It depends on:* history offered, retinal bleeding, other fractures or bruises, clotting tests, birth history, siblings at home
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: abusive head trauma in infants and children
- <sub>`neuros-054`, checked by an AI acting as a specialist</sub>

**Call neurosurgery now for a possible subdural hematoma flagged on head CT?**

- *When:* Diagnose · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Open the scan and call now / Get urgent radiologist read first / Compare with old CT and repeat
- *It depends on:* drowsiness or pupil change, clot thickness, midline shift, prior CT, anticoagulant use, brain shrinkage or artifact
- *AI:* ▲ informs. Today: authorized product, such as Rapid SDH
- *Guidance to check:* BTF: surgical management of traumatic brain injury; ACS: traumatic brain injury best practices
- <sub>`neuros-055`, checked by an AI acting as a specialist</sub>

**Add middle meningeal artery embolization to drainage of a chronic subdural hematoma?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Drainage alone / Drainage plus embolization / Embolization later if it recurs
- *It depends on:* clot thickness, recurrence, blood thinner need, vessel anatomy near the eye artery, kidney function, age
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: Onyx liquid embolic system approval; FDA: SQUID liquid embolic agent approval
- *Documents:* [Adjunctive Middle Meningeal Artery Embolization for Subdural Hematoma](https://doi.org/10.1056/nejmoa2313472) (2024); [Management of Chronic Subdural Hematoma With Adjunctive Embolization of Middle Meningeal…](https://doi.org/10.1001/jama.2026.4910) (2026); [Meningeal Embolization for Preventing Chronic Subdural Hematoma Recurrence After Surgery: The…](https://doi.org/10.1001/jama.2025.7583) (2025); [Early middle meningeal artery embolisation plus standard treatment versus standard treatment…](https://doi.org/10.1016/s1474-4422%2826%2900360-1) (2026)
- *Also faced in:* [Radiology](radiology.md)
- <sub>`neuros-057`, checked by an AI acting as a specialist</sub>

**Drain an infant's subdural collection, or watch head growth and soft spot?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch with repeat imaging / Needle tap through the soft spot / Temporary outside drain / Shunt to the belly
- *It depends on:* seizures or drowsiness, bulging soft spot, head growth curve, fresh blood or old fluid, suspected abuse, anemia
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`neuros-242`, checked by an AI acting as a specialist</sub>

**Give dexamethasone for a chronic subdural hematoma when surgery is refused or too risky?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No steroid, watch with repeat CT / Artery embolization / Short steroid course with glucose checks / Bedside drainage under local anesthetic
- *It depends on:* weakness or confusion, clot thickness, diabetes, infection risk, blood thinner stopped, access to artery embolization
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Trial of Dexamethasone for Chronic Subdural Hematoma](https://doi.org/10.1056/nejmoa2020473) (2020); [Dexamethasone versus Surgery for Chronic Subdural Hematoma](https://doi.org/10.1056/nejmoa2216767) (2023)
- <sub>`neuros-243`, checked by an AI acting as a specialist</sub>

**Operate now on an acute subdural hematoma in an awake patient, or watch closely?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Open surgery now / ICU watch with early repeat CT / Watch now and drain later once the clot liquefies
- *It depends on:* clot thickness, midline shift, alertness trend, blood thinner, brain shrinkage, other brain injury
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACS: traumatic brain injury best practices; BTF: surgical management of traumatic brain injury
- *Documents:* [Best Practices Guidelines: The Management of Traumatic Brain Injury](https://ww2.facs.org/media/vgfgjpfk/best-practices-guidelines-traumatic-brain-injury.pdf) (2024)
- <sub>`neuros-244`, checked by an AI acting as a specialist</sub>

**Operate on a chronic subdural hematoma in an older adult with mild symptoms?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stop or reverse blood thinner and watch with repeat CT / Burr hole drainage / Burr hole drainage plus artery embolization / Middle meningeal artery embolization with close watch
- *It depends on:* clot thickness against device label limit, midline shift, weakness or confusion, frailty, blood thinner and reason for it, brain shrinkage
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: SQUID and Onyx liquid embolic labels; Local policy
- *Documents:* [Embolization of the Middle Meningeal Artery for Chronic Subdural Hematoma](https://doi.org/10.1056/nejmoa2409845) (2025)
- <sub>`neuros-056`, checked by an AI acting as a specialist</sub>

**Operate on a comatose older adult with an acute subdural hematoma and fixed pupils, or focus on comfort?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Emergency surgery / Surgery as a time-limited trial / Comfort-focused care
- *It depends on:* minutes since pupils changed, response to osmotic drug, frailty and prior function, blood thinner reversed, known wishes, other injuries
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ACS: traumatic brain injury best practices; NCS: devastating brain injury
- *Documents:* [Best Practices Guidelines: The Management of Traumatic Brain Injury](https://ww2.facs.org/media/vgfgjpfk/best-practices-guidelines-traumatic-brain-injury.pdf) (2024)
- <sub>`neuros-245`, checked by an AI acting as a specialist</sub>

**Continue or stop low-dose aspirin around drainage of a chronic subdural hematoma?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop, then restart after surgery / Continue through surgery / Cardiology advice first for a recent stent
- *It depends on:* reason for aspirin, months since stent or stroke, planned operation, second blood thinner, clot size, platelet count
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Aspirin Continuation or Discontinuation in Surgically Treated Chronic Subdural Hematoma: A…](https://doi.org/10.1001/jamaneurol.2025.0850) (2025)
- <sub>`neuros-246`, checked by an AI acting as a specialist</sub>

**Put the bone back or leave it out after removing an acute subdural hematoma?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Put the bone back / Leave the bone out / Fix the bone loosely so it can lift
- *It depends on:* brain swelling at the end of surgery, pupils before surgery, other brain bruises, age, wound risk, later skull repair needed
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACS: traumatic brain injury best practices; BTF: surgical management of traumatic brain injury
- *Documents:* [Best Practices Guidelines: The Management of Traumatic Brain Injury](https://ww2.facs.org/media/vgfgjpfk/best-practices-guidelines-traumatic-brain-injury.pdf) (2024); [Decompressive Craniectomy versus Craniotomy for Acute Subdural Hematoma](https://doi.org/10.1056/nejmoa2214172) (2023)
- <sub>`neuros-247`, checked by an AI acting as a specialist</sub>

**Which way to drain a chronic subdural hematoma: burr holes, bedside twist drill or small open flap?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Burr holes / Bedside twist drill / Small craniotomy
- *It depends on:* clot walls and layers on CT, fitness for general anesthesia, blood thinner, urgency, earlier drainage, clot thickness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Randomized Trial Comparing Burr Hole Craniostomy, Minicraniotomy, and Twist Drill Craniostomy…](https://doi.org/10.1227/neu.0000000000001997) (2022)
- <sub>`neuros-248`, checked by an AI acting as a specialist</sub>

**Which next step when a chronic subdural hematoma comes back after drainage?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Repeat drainage / Repeat drainage plus artery embolization / Artery embolization alone / Open surgery to remove clot walls
- *It depends on:* symptoms, clot thickness and layers, days since surgery, blood thinner restarted, vessel anatomy near the eye artery, frailty
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: Onyx liquid embolic system approval; Local policy
- *Documents:* [Meningeal Embolization for Preventing Chronic Subdural Hematoma Recurrence After Surgery: The…](https://doi.org/10.1001/jama.2025.7583) (2025)
- <sub>`neuros-249`, checked by an AI acting as a specialist</sub>

**Restart a blood thinner after a chronic subdural hematoma was drained?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Restart after a clear repeat CT / Restart later / Stop for good / Left atrial appendage closure
- *It depends on:* reason for drug, stroke risk score, mechanical valve or stent, leftover clot, falls, days since surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC: bleeding on oral anticoagulants; ACC/AHA/ACCP/HRS: atrial fibrillation
- *Documents:* [2023 ACC/AHA/ACCP/HRS Guideline for the Diagnosis and Management of Atrial Fibrillation: A…](https://doi.org/10.1161/cir.0000000000001193) (2024)
- <sub>`neuros-058`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Tethered spinal cord</b> (5)</summary>

**Image the spine of a newborn with a dimple or skin mark over the lower back?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* No imaging / Spine ultrasound / Spine MRI
- *It depends on:* dimple position and depth, hair patch or fatty lump, skin tag or birthmark, leg or foot findings, anal or urinary anomaly, age under 3 months
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: skin markers of spinal cord malformations; ACR: neonatal spine ultrasound
- <sub>`neuros-071`, checked by an AI acting as a specialist</sub>

**Operate on an adult with a tethered cord when pain is the only symptom?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Pain treatment and watch / Release the cord / Shorten the spine by removing bone when repeat release is risky
- *It depends on:* leg or back pain pattern, bladder testing, strength, fatty lesion type, disc or joint disease as another cause, past surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`neuros-250`, checked by an AI acting as a specialist</sub>

**Release a low-lying or fatty tethered cord in a child with no symptoms?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Watch with scheduled bladder tests and examinations / Release the cord now
- *It depends on:* bladder test results, leg strength and foot shape, type of fatty lesion, level of the cord tip, cyst in the cord, age
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`neuros-059`, checked by an AI acting as a specialist</sub>

**Release the cord again when a child with repaired spina bifida loses function?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Shunt check, then release / Release now / Watch with repeat testing / Remove a cyst found at the repair site
- *It depends on:* gait and strength trend, bladder testing change, shunt working, cyst or cavity on MRI, scoliosis progress, earlier releases
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CNS: myelomeningocele; Spina Bifida Association: care of people with spina bifida
- *Documents:* [Congress of Neurological Surgeons Systematic Review and Evidence-Based Guideline on the…](https://doi.org/10.1093/neuros/nyz263) (2019)
- <sub>`neuros-251`, checked by an AI acting as a specialist</sub>

**Remove a skin tract over a baby's spine early, before any infection?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Early planned removal / Treat infection, then remove / No surgery for a simple low dimple
- *It depends on:* tract above the buttock crease, MRI link to the spinal canal, drainage or redness, past meningitis, cyst inside, age
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: skin markers of spinal cord malformations
- <sub>`neuros-252`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Thoracic disc herniation</b> (1)</summary>

**Operate on a thoracic disc herniation that touches the spinal cord, or watch it?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch with repeat exams and MRI / Removal from the back or side / Removal through the chest
- *It depends on:* leg stiffness or gait change, bladder change, cord signal on MRI, calcium and size on CT, central or side position, lung disease and fitness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`neuros-271`, draft</sub>

</details>

<details>
<summary><b>Thoracolumbar fracture</b> (5)</summary>

**Add MRI to CT for a lower spine fracture without nerve damage?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* CT with upright X-rays only / MRI of the injured levels / Whole-spine MRI
- *It depends on:* gap or tenderness between spinous processes, vertebral wedging, fracture pattern on CT, reliable exam, choice between brace and surgery, stiff fused spine
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CNS: thoracolumbar spine trauma
- <sub>`neuros-253`, checked by an AI acting as a specialist</sub>

**Brace or fix a seat-belt type flexion injury of the spine?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Brace molded in extension / Percutaneous screws without fusion / Open fixation and fusion
- *It depends on:* bone or ligament path of injury, age, spine angle, abdominal injury, body size and skin for bracing, nerve deficit
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CNS: thoracolumbar spine trauma
- <sub>`neuros-254`, checked by an AI acting as a specialist</sub>

**Fix an unstable spine fracture early in a patient with several severe injuries?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Full fixation in the first days / Short percutaneous fixation then later completion / Bed rest precautions until stable
- *It depends on:* cord deficit, lactate and blood pressure, lung injury, brain injury and pressure, clotting, expected surgery length
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CNS: thoracolumbar spine trauma; ACS: spine injury best practices
- *Documents:* [ACS TQIP Best Practices Guidelines: Spine Injury](https://ww2.facs.org/media/k45gikqv/spine_injury_guidelines.pdf) (2022)
- <sub>`neuros-255`, checked by an AI acting as a specialist</sub>

**Operate on a burst fracture with no nerve damage, or treat without surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Early walking without brace / Brace / Screw fixation
- *It depends on:* fracture shape, ligament injury, canal narrowing, pain on standing, other injuries, bone quality
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* CNS: thoracolumbar spine trauma
- <sub>`neuros-060`, checked by an AI acting as a specialist</sub>

**Get a spine fracture patient out of bed before the brace or standing X-ray is ready?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Get up now without a brace / Wait for the brace and then get up / Get up in the brace and X-ray standing before walking far
- *It depends on:* fracture stability on CT, fixed by surgery or not, pain on rolling, new leg symptoms, hours until the brace arrives, lung or clot risk in bed
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACS: spine injury best practices
- *Documents:* [ACS TQIP Best Practices Guidelines: Spine Injury](https://ww2.facs.org/media/k45gikqv/spine_injury_guidelines.pdf) (2022)
- <sub>`neuros-303`, draft</sub>

</details>

<details>
<summary><b>Trigeminal neuralgia</b> (3)</summary>

**Refer trigeminal neuralgia for surgery now, or try another drug first?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Refer now while adjusting drugs / Try a second drug before referral / Admit for uncontrolled pain and dehydration
- *It depends on:* drugs tried and side effects, weight loss or poor eating, artery contact on MRI, multiple sclerosis or tumor, age and fitness, patient wish
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAN: trigeminal neuralgia
- <sub>`neuros-256`, checked by an AI acting as a specialist</sub>

**Which procedure for trigeminal neuralgia that drugs no longer control?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Microvascular decompression / Radiosurgery / Needle procedure on the nerve / No procedure and another drug plan
- *It depends on:* age, fitness for open surgery, artery contact on MRI, multiple sclerosis or tumor, pain type, numbness tolerance
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAN: trigeminal neuralgia
- <sub>`neuros-061`, checked by an AI acting as a specialist</sub>

**Which treatment when trigeminal pain comes back after a procedure?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Restart or change drugs / Repeat decompression / Radiosurgery / Needle procedure
- *It depends on:* first procedure and months of relief, facial numbness, new MRI for artery contact or slipped padding, multiple sclerosis, age, hearing
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAN: trigeminal neuralgia
- <sub>`neuros-257`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Wound problems after discharge</b> (2)</summary>

**Judge a phoned wound problem after brain or spine surgery by photo, or bring the patient in today?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Bring in today / Judge by photo and call back tomorrow / Move the clinic visit to this week
- *It depends on:* clear fluid or pus, fever, days since surgery, implant or shunt, headache or new weakness, photo quality
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CDC: surgical site infection; Local policy
- <sub>`neuros-313`, draft</sub>

**When, and by whom, should scalp or back staples come out?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Clinic nurse on the standard day / Family doctor or home nurse nearer home / Leave in longer and recheck
- *It depends on:* days since surgery, radiation or steroids, repeat operation through the same cut, diabetes or poor nutrition, edges closed, distance to clinic
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`neuros-314`, draft</sub>

</details>

## Documents behind this page

171 of 321 decisions name a document. When one of these changes, the decisions that use it need another look.

<details>
<summary>See all 119 documents</summary>

| Document | From | Decisions | How far AI read it |
| :--- | :--- | ---: | :--- |
| [Best Practices Guidelines: The Management of Traumatic Brain Injury](https://ww2.facs.org/media/vgfgjpfk/best-practices-guidelines-traumatic-brain-injury.pdf) (2024) | ACS | 14 | AI read the summary |
| [2023 Guideline for the Management of Patients With Aneurysmal Subarachnoid Hemorrhage: A Guideline From the American Heart Association/American Stroke Association](https://doi.org/10.1161/str.0000000000000436) (2023) | AHA/ASA | 12 | AI read the summary |
| [2017 Infectious Diseases Society of America's Clinical Practice Guidelines for Healthcare-Associated Ventriculitis and Meningitis](https://doi.org/10.1093/cid/ciw861) (2017) | IDSA | 8 | AI read the summary |
| [ACS TQIP Best Practices Guidelines: Spine Injury](https://ww2.facs.org/media/k45gikqv/spine_injury_guidelines.pdf) (2022) | ACS | 7 | AI saw it only in search results |
| [Management of unruptured cerebral aneurysms: a report of the SNIS standards and guidelines committee, endorsed by ANZSNR and ESMINT](https://doi.org/10.1136/jnis-2026-026362) (2026) | SNIS | 5 | AI read the summary |
| [Meningioma: International Consortium on Meningiomas consensus review on scientific advances and treatment paradigms for clinicians, researchers, and patients](https://doi.org/10.1093/neuonc/noae082) (2024) | International Consortium on Meningiomas | 5 | AI opened the full text |
| [AO Spine Clinical Practice Recommendations for Diagnosis and Management of Degenerative Cervical Myelopathy: Evidence Based Decision Making - A Review of Cutting Edge Recent Literature Related to Degenerative Cervical Myelopathy](https://doi.org/10.1177/21925682251331050) (2025) | AO Spine | 4 | AI read the summary |
| [Brain Trauma Foundation Guidelines for the Management of Penetrating Traumatic Brain Injury, Second Edition](https://doi.org/10.1227/neu.0000000000003738) (2026) | BTF | 4 | AI read the summary |
| [2026 Guideline for the Management of Spontaneous Intracerebral Hemorrhage: Top Messages](https://professional.heart.org/en/science-news/-/media/8F84B030E42A48F5A56370793520727F.ashx) (2026) | AHA/ASA | 3 | AI saw it only in search results |
| [A management algorithm for patients with intracranial pressure monitoring: the Seattle International Severe Traumatic Brain Injury Consensus Conference (SIBICC)](https://doi.org/10.1007/s00134-019-05805-9) (2019) | SIBICC | 3 | AI opened the full text |
| [Developing Consensus on the Diagnosis and Management of Cauda Equina Syndrome: A Modified Delphi Study](https://doi.org/10.1016/j.wneu.2026.125446) (2026) | Spine surgeon panel | 3 | AI read the summary |
| [Enhanced Recovery After Surgery Consensus Protocol for Cerebral Bypass in Moyamoya Disease](https://doi.org/10.1227/neuprac.0000000000000286) (2026) | Expert group (Neurosurgery Practice) | 3 | AI opened the full text |
| [European society of Clinical Microbiology and Infectious Diseases guidelines on diagnosis and treatment of brain abscess in children and adults](https://doi.org/10.1016/j.cmi.2023.08.016) (2024) | European Society of Clinical Microbiology and Infectious Diseases | 3 | AI read the summary |
| [External Beam Radiation Therapy for Palliation of Symptomatic Bone Metastases: An ASTRO Clinical Practice Guideline](https://doi.org/10.1016/j.prro.2024.04.018) (2024) | ASTRO | 3 | AI read the summary |
| [Guidelines for the Diagnosis and Clinical Management of Cavernous Malformations of the Brain and Spinal Cord: Consensus Recommendations Based on a Systematic Literature Review by the Alliance to Cure Cavernous Malformation Clinical Advisory Board Experts Panel](https://doi.org/10.1227/neu.0000000000003459) (2026) | Alliance to Cure Cavernous Malformation | 3 | AI opened the full text |
| [Treatment for Brain Metastases: ASCO-SNO-ASTRO Guideline](https://doi.org/10.1200/jco.21.02314) (2022) | ASCO/SNO/ASTRO | 3 | AI read the summary |
| [2015 Infectious Diseases Society of America (IDSA) Clinical Practice Guidelines for the Diagnosis and Treatment of Native Vertebral Osteomyelitis in Adults](https://doi.org/10.1093/cid/civ482) (2015) | IDSA | 2 | AI read the summary |
| [A Clinical Practice Guideline for Prevention, Diagnosis and Management of Intraoperative Spinal Cord Injury: Recommendations for Use of Intraoperative Neuromonitoring and for the Use of Preoperative and Intraoperative Protocols for Patients Undergoing Spine Surgery](https://doi.org/10.1177/21925682231202343) (2024) | AO Spine and Praxis | 2 | AI read the summary |
| [A Clinical Practice Guideline for the Management of Patients With Degenerative Cervical Myelopathy](https://journals.sagepub.com/doi/10.1177/2192568217701914) (2017) | AOSpine North America and CSRS | 2 | AI saw it only in search results |
| [ACR Appropriateness Criteria® Low Back Pain: 2021 Update](https://doi.org/10.1016/j.jacr.2021.08.002) (2021) | ACR | 2 | AI read the summary |
| [ACR Appropriateness Criteria® Myelopathy: 2026 Update](https://doi.org/10.1016/j.jacr.2026.06.003) (2026) | ACR | 2 | AI read the summary |
| [AO Spine Clinical Practice Recommendations for the Management of Subaxial Spine Fractures](https://doi.org/10.1177/21925682261421911) (2026) | AO Spine | 2 | AI read the summary |
| [AO Spine Clinical Practice Recommendations for the Surgical Management of Acute Traumatic Spinal Cord Injury: Contemporary Concepts](https://doi.org/10.1177/21925682251350941) (2025) | AO Spine | 2 | AI read the summary |
| [AO Spine Clinical Practice Recommendations: Current Systemic Oncological Treatments with the Largest Impact on Patients with Metastatic Spinal Disease](https://doi.org/10.1177/21925682251324138) (2025) | AO Spine | 2 | AI read the summary |
| [AO Spine Clinical Practice Recommendations: Evaluation, Implications and Management of Osteoporosis in Adult Spinal Deformity](https://doi.org/10.1177/21925682251357200) (2026) | AO Spine | 2 | AI read the summary |
| [AO Spine Clinical Practice Recommendations: Proximal Junctional Kyphosis and Failure Prevention](https://doi.org/10.1177/21925682261482063) (2026) | AO Spine | 2 | AI read the summary |
| [AO Spine Clinical Practice Recommendations: Reducing the Surgical Footprint of Surgery for Spinal Metastases](https://doi.org/10.1177/21925682251352442) (2026) | AO Spine | 2 | AI read the summary |
| [AO Spine Clinical Practice Recommendations: Sagittal Alignment Assessment and Planning in Adult Spinal Deformity Surgery](https://doi.org/10.1177/21925682261452195) (2026) | AO Spine | 2 | AI read the summary |
| [AO Spine Clinical Practice Recommendations: When to Operate in Lumbar Disc Herniation](https://doi.org/10.1177/21925682261492223) (2026) | AO Spine | 2 | AI read the summary |
| [An Update of a Clinical Practice Guideline for the Management of Patients With Acute Spinal Cord Injury: Recommendations on the Role and Timing of Decompressive Surgery](https://doi.org/10.1177/21925682231181883) (2024) | AO Spine and Praxis | 2 | AI saw it only in search results |
| [Antithrombotic Therapies for Adults Undergoing Spine Surgery, 2nd Edition, with Appropriate Use Criteria](https://www.spine.org/Research/Clinical-Guidelines) (2025) | NASS | 2 | AI saw it only in search results |
| [Congress of Neurological Surgeons Systematic Review and Evidence-Based Guidelines for Patients With Chiari Malformation: Surgical Interventions](https://doi.org/10.1227/neu.0000000000002635) (2023) | CNS | 2 | AI read the summary |
| [Consensus-based recommendations for diagnosis and surgical management of cranioplasty and post-traumatic hydrocephalus from a European panel](https://doi.org/10.1016/j.bas.2024.102761) (2024) | European expert panel | 2 | AI read the summary |
| [Guidelines for Neuroprognostication in Critically Ill Adults with Moderate-Severe Traumatic Brain Injury](https://doi.org/10.1007/s12028-023-01902-2) (2024) | NCS | 2 | AI read the summary |
| [Guidelines for Seizure Prophylaxis in Patients Undergoing Supratentorial Neurosurgery: A Statement for Healthcare Professionals from the Neurocritical Care Society](https://doi.org/10.1007/s12028-026-02522-2) (2026) | NCS | 2 | AI read the summary |
| [Meningeal Embolization for Preventing Chronic Subdural Hematoma Recurrence After Surgery: The EMPROTECT Randomized Clinical Trial](https://doi.org/10.1001/jama.2025.7583) (2025) | Trial (JAMA) | 2 | AI read the summary |
| [Pediatric Hydrocephalus: Systematic Literature Review and Evidence-based Guidelines](https://www.cns.org/guideline/pediatric-hydrocephalus-guideline/) (2020) | CNS | 2 | AI saw it only in search results |
| [Position Statement on the AO Spine/PRAXIS Clinical Practice Guidelines for the Management of Acute Spinal Cord Injury](https://www.aans.org/files/aans-and-cns-position-statement-cervical-spine-guidelines-final-1?view=1) (2024) | AANS and CNS | 2 | AI saw it only in search results |
| [Practice guideline: Idiopathic normal pressure hydrocephalus: Response to shunting and predictors of response: Report of the Guideline Development, Dissemination, and Implementation Subcommittee of the American Academy of Neurology](https://doi.org/10.1212/wnl.0000000000002193) (2015) | AAN | 2 | AI read the summary |
| [Premarket approval P150038/S037 (focused ultrasound)](https://www.accessdata.fda.gov/cdrh_docs/pdf15/P150038S037B.pdf) (2025) | FDA | 2 | AI saw it only in search results |
| [Radiation Therapy for Brain Metastases: An ASTRO Clinical Practice Guideline](https://doi.org/10.1016/j.prro.2022.02.003) (2022) | ASTRO | 2 | AI read the summary |
| [2023 ACC/AHA/ACCP/HRS Guideline for the Diagnosis and Management of Atrial Fibrillation: A Report of the American College of Cardiology/American Heart Association Joint Committee on Clinical Practice Guidelines](https://doi.org/10.1161/cir.0000000000001193) (2024) | ACC/AHA/ACCP/HRS | 1 | AI opened the full text |
| [2026 Guideline for the Management of Spontaneous Intracerebral Hemorrhage: A Guideline From the American Heart Association/American Stroke Association](https://doi.org/10.1161/str.0000000000000541) (2026) | AHA/ASA | 1 | AI read the summary |
| [4. Cerebrospinal fluid shunt or endoscopic third ventriculostomy for the treatment of hydrocephalus in children](https://www.cns.org/guidelines/pediatric-hydrocephalus/4-cerebrospinal-fluid-shunt-endoscopic-third-ventr) (2020) | CNS | 1 | AI saw it only in search results |
| [5. Effect of valve type on cerebrospinal fluid shunt efficacy](https://2021meeting.cns.org/guidelines/browse-guidelines-detail/5-effect-of-valve-type-on-cerebrospinal-fluid-shun) (2020) | CNS | 1 | AI saw it only in search results |
| [A Randomized Trial of Shunting for Idiopathic Normal-Pressure Hydrocephalus](https://doi.org/10.1056/nejmoa2503109) (2025) | Trial (NEJM) | 1 | AI read the summary |
| [A management algorithm for adult patients with both brain oxygen and intracranial pressure monitoring: the Seattle International Severe Traumatic Brain Injury Consensus Conference (SIBICC)](https://doi.org/10.1007/s00134-019-05900-x) (2020) | SIBICC | 1 | AI read the summary |
| [A multicenter validation of the modified brain injury guidelines: Are they safe and effective?](https://doi.org/10.1097/TA.0000000000003633) (2022) | Three-center trauma group | 1 | AI read the summary |
| [ACOG Committee Opinion No. 775: Nonobstetric Surgery During Pregnancy](https://doi.org/10.1097/aog.0000000000003174) (2019) | ACOG | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Brain Tumors](https://doi.org/10.1016/j.jacr.2025.02.036) (2025) | ACR | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Suspected Primary Bone Tumors: 2024 Update](https://doi.org/10.1016/j.jacr.2025.02.020) (2025) | ACR (radiology) | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Suspected Spine Trauma-Child](https://doi.org/10.1016/j.jacr.2019.02.003) (2019) | ACR | 1 | AI read the summary |
| [AO Spine Clinical Practice Recommendations for Adjunctive Medical Therapies in Acute Traumatic Spinal Cord Injury: Contemporary Concepts](https://doi.org/10.1177/21925682261423534) (2026) | AO Spine | 1 | AI read the summary |
| [AO Spine Clinical Practice Recommendations for Mild Degenerative Cervical Myelopathy: Contemporary Concepts](https://doi.org/10.1177/21925682261492222) (2026) | AO Spine | 1 | AI read the summary |
| [AO Spine Clinical Practice Recommendations for the Management of Spinal Tuberculosis](https://doi.org/10.1177/21925682261474130) (2026) | AO Spine | 1 | AI read the summary |
| [AO Spine Clinical Practice Recommendations for the Surgical Management of Degenerative Spondylolisthesis: When to Decompress Alone and When to Fuse](https://doi.org/10.1177/21925682251336755) (2025) | AO Spine | 1 | AI read the summary |
| [AO Spine Clinical Practice Recommendations: An Overview of the Current State of Fusion Surgery for Patients With Spinal Metastasis: Is Fusion Necessary?](https://doi.org/10.1177/21925682261426936) (2026) | AO Spine | 1 | AI read the summary |
| [AO Spine Clinical Practice Recommendations: Evidence-Based Surgical Strategies for Lumbar Synovial Cysts](https://doi.org/10.1177/21925682261470785) (2026) | AO Spine | 1 | AI read the summary |
| [Adjunctive Middle Meningeal Artery Embolization for Subdural Hematoma](https://doi.org/10.1056/nejmoa2313472) (2024) | Trial (NEJM) | 1 | AI read the summary |
| [American Epilepsy Society/Congress of Neurological Surgeons Epilepsy Surgery Clinical Practice Guideline](https://doi.org/10.1177/15357597261465347) (2026) | AES/CNS (neurosurgeons) | 1 | AI opened the full text |
| [American Society of Hematology 2019 guidelines for management of venous thromboembolism: prevention of venous thromboembolism in surgical hospitalized patients](https://doi.org/10.1182/bloodadvances.2019000975) (2019) | ASH | 1 | AI read the summary |
| [American Society of Hematology 2020 guidelines for sickle cell disease: prevention, diagnosis, and treatment of cerebrovascular disease in children and adults](https://doi.org/10.1182/bloodadvances.2019001142) (2020) | ASH | 1 | AI read the summary |
| [Aspirin Continuation or Discontinuation in Surgically Treated Chronic Subdural Hematoma: A Randomized Clinical Trial](https://doi.org/10.1001/jamaneurol.2025.0850) (2025) | Trial (JAMA Neurology) | 1 | AI read the summary |
| [CNS Publishes Update to Guidelines for Pediatric Hydrocephalus](https://www.cns.org/about/press-room-detail/cns-publishes-update-to-guidelines-pediatric-hydro) (2020) | CNS | 1 | AI saw it only in search results |
| [Chiari Malformation: Diagnosis, Classifications, Natural History, and Conservative Management. World Federation of Neurosurgical Societies Spine Committee Recommendations](https://doi.org/10.1097/brs.0000000000005289) (2025) | World Federation of Neurosurgical Societies | 1 | AI read the summary |
| [Clinical Practice Guideline: The Treatment of Peripheral Nerve Injuries](https://doi.org/10.3238/arztebl.m2024.0071) (2024) | German guideline group | 1 | AI read the summary |
| [Congress of Neurological Surgeons Systematic Review and Evidence-Based Guideline for the Management of Patients With Residual or Recurrent Nonfunctioning Pituitary Adenomas](https://doi.org/10.1227/neu.0000000000001385) (2016) | CNS | 1 | AI read the summary |
| [Congress of Neurological Surgeons Systematic Review and Evidence-Based Guideline on Closure of Myelomeningocele Within 48 Hours to Decrease Infection Risk](https://doi.org/10.1093/neuros/nyz264) (2019) | CNS | 1 | AI read the summary |
| [Congress of Neurological Surgeons Systematic Review and Evidence-Based Guideline on Pretreatment Ophthalmology Evaluation in Patients With Suspected Nonfunctioning Pituitary Adenomas](https://doi.org/10.1227/neu.0000000000001388) (2016) | CNS | 1 | AI read the summary |
| [Congress of Neurological Surgeons Systematic Review and Evidence-Based Guideline on Primary Management of Patients With Nonfunctioning Pituitary Adenomas](https://doi.org/10.1227/neu.0000000000001389) (2016) | CNS | 1 | AI read the summary |
| [Congress of Neurological Surgeons Systematic Review and Evidence-Based Guideline on Subthalamic Nucleus and Globus Pallidus Internus Deep Brain Stimulation for the Treatment of Patients With Parkinson's Disease: Executive Summary](https://doi.org/10.1093/neuros/nyy037) (2018) | CNS | 1 | AI read the summary |
| [Congress of Neurological Surgeons Systematic Review and Evidence-Based Guideline on the Management of Patients With Myelomeningocele: Whether Prenatal or Postnatal Closure Affects Future Ambulatory Status](https://doi.org/10.1093/neuros/nyz263) (2019) | CNS | 1 | AI read the summary |
| [Congress of Neurological Surgeons Systematic Review and Evidence-Based Guidelines for Patients With Chiari Malformation: Symptoms](https://doi.org/10.1227/neu.0000000000002634) (2023) | CNS | 1 | AI read the summary |
| [Congress of Neurological Surgeons Systematic Review and Evidence-Based Guidelines for Pediatric Myelomeningocele: Executive Summary](https://doi.org/10.1093/neuros/nyz261) (2019) | CNS | 1 | AI read the summary |
| [Congress of Neurological Surgeons Systematic Review and Evidence-Based Guidelines for Perioperative Spine: Preoperative Osteoporosis Assessment](https://doi.org/10.1093/neuros/nyab317) (2021) | CNS | 1 | AI read the summary |
| [Congress of Neurological Surgeons Systematic Review and Evidence-Based Guidelines for Perioperative Spine: Preoperative Surgical Risk Assessment](https://doi.org/10.1093/neuros/nyab316) (2021) | CNS | 1 | AI read the summary |
| [Congress of Neurological Surgeons Systematic Review and Evidence-Based Guidelines for the Role of Medical Perioperative Management for Patients With Functioning Pituitary Adenomas](https://doi.org/10.1227/neu.0000000000003608) (2025) | CNS | 1 | AI read the summary |
| [Decompression with or without Duraplasty for Chiari I and Syringomyelia](https://doi.org/10.1056/nejmoa2402821) (2026) | Trial (NEJM) | 1 | AI read the summary |
| [Decompressive Craniectomy versus Craniotomy for Acute Subdural Hematoma](https://doi.org/10.1056/nejmoa2214172) (2023) | Trial (NEJM) | 1 | AI read the summary |
| [Dexamethasone versus Surgery for Chronic Subdural Hematoma](https://doi.org/10.1056/nejmoa2216767) (2023) | Trial (NEJM) | 1 | AI read the summary |
| [Diagnosis and management of prolactin-secreting pituitary adenomas: a Pituitary Society international Consensus Statement](https://doi.org/10.1038/s41574-023-00886-5) (2023) | Pituitary Society | 1 | AI read the summary |
| [EANO guideline on the diagnosis and management of meningiomas](https://doi.org/10.1093/neuonc/noab150) (2021) | EANO | 1 | AI saw it only in search results |
| [Early middle meningeal artery embolisation plus standard treatment versus standard treatment alone for chronic subdural haematoma in France (OTEMACS): a randomised, open-label, controlled trial](https://doi.org/10.1016/s1474-4422%2826%2900360-1) (2026) | Trial (Lancet Neurology) | 1 | AI read the summary |
| [Embolization of the Middle Meningeal Artery for Chronic Subdural Hematoma](https://doi.org/10.1056/nejmoa2409845) (2025) | Trial (NEJM) | 1 | AI read the summary |
| [Evidence-Based Guidelines for the Surgical Management of Degenerative Lumbar Spondylolisthesis](https://doi.org/10.1016/j.nec.2025.09.001) (2026) | Neurosurgery Clinics of North America authors | 1 | AI read the summary |
| [FDA Approves Bilateral Focused Ultrasound to Treat Symptoms of Advanced Parkinson's Disease](https://www.nyp.org/advances/article/neurology-neurosurgery/fda-approves-bilateral-focused-ultrasound-to-treat-symptoms-of-advanced-parkinsons-disease) | NewYork-Presbyterian (hospital news of FDA action) | 1 | AI saw it only in search results |
| [Gestational Hypertension and Preeclampsia: ACOG Practice Bulletin, Number 222](https://doi.org/10.1097/aog.0000000000003891) (2020) | ACOG | 1 | AI read the summary |
| [Guideline summary review: an evidence-based clinical guideline for the diagnosis and treatment of adults with neoplastic vertebral fractures](https://doi.org/10.1016/j.spinee.2025.03.019) (2025) | NASS | 1 | AI read the summary |
| [Guidelines for Prehospital Management of Traumatic Brain Injury 3rd Edition: Executive Summary](https://doi.org/10.1227/neu.0000000000002672) (2023) | BTF | 1 | AI read the summary |
| [Guidelines for Seizure Prophylaxis in Adults Hospitalized with Moderate-Severe Traumatic Brain Injury: A Clinical Practice Guideline for Health Care Professionals from the Neurocritical Care Society](https://doi.org/10.1007/s12028-023-01907-x) (2024) | NCS | 1 | AI read the summary |
| [Guidelines for the Acute Treatment of Cerebral Edema in Neurocritical Care Patients](https://doi.org/10.1007/s12028-020-00959-7) (2020) | NCS | 1 | AI opened the full text |
| [Guidelines for the Management of Severe Traumatic Brain Injury: 2020 Update of the Decompressive Craniectomy Recommendations](https://doi.org/10.1093/neuros/nyaa278) (2020) | BTF | 1 | AI read the summary |
| [Guidelines in Action: Early Transfer for Hematoma Evacuation in Lobar Intracerebral Hemorrhage](https://doi.org/10.1161/strokeaha.126.057417) (2026) | AHA/ASA | 1 | AI saw it only in search results |
| [Management of Anticoagulation/Antiplatelet Medication and Venous Thromboembolism Prophylaxis in Elective Spine Surgery: Concise Clinical Recommendations Based on a Modified Delphi Process](https://vivo.weill.cornell.edu/display/pubid36730667) | Expert panel (Delphi) | 1 | AI saw it only in search results |
| [Management of Chronic Subdural Hematoma With Adjunctive Embolization of Middle Meningeal Artery: The EMMA-Can Randomized Clinical Trial](https://doi.org/10.1001/jama.2026.4910) (2026) | Trial (JAMA) | 1 | AI read the summary |
| [Multiple intracranial aneurysms: An international consensus statement](https://doi.org/10.1016/j.bas.2026.106091) (2026) | International Delphi panel | 1 | AI opened the full text |
| [Neuroanesthetic Emergencies: Critical Event Treatment Guides](https://neuroanesthesia.stanford.edu/sites/g/files/sbiybj26536/files/media/file/neuroanesthetic_emergencies.pdf) (2018) | SNACC | 1 | AI saw it only in search results |
| [Palliative Care for Patients With Cancer: ASCO Guideline Update](https://doi.org/10.1200/jco.24.00542) (2024) | ASCO | 1 | AI read the summary |
| [Parameters of care for craniosynostosis](https://scholars.mssm.edu/en/publications/parameters-of-care-for-craniosynostosis-4/) | Multidisciplinary US meeting | 1 | AI saw it only in search results |
| [Pituitary Society Delphi consensus on the role of radiotherapy for pituitary adenomas](https://doi.org/10.1007/s11102-026-01759-6) (2026) | Pituitary Society | 1 | AI read the summary |
| [Postoperative intensive care unit requirements after elective craniotomy](https://doi.org/10.1016/j.wneu.2012.11.068) (2014) | Massachusetts General Hospital cohort | 1 | AI read the summary |
| [Practice Advisory for Perioperative Visual Loss Associated with Spine Surgery 2019: An Updated Report by the American Society of Anesthesiologists Task Force on Perioperative Visual Loss, the North American Neuro-Ophthalmology Society, and the Society for Neuroscience in Anesthesiology and Critical Care](https://doi.org/10.1097/aln.0000000000002503) (2019) | ASA/NANOS/SNACC | 1 | AI saw it only in search results |
| [Prediction tools and risk stratification in epilepsy surgery.](https://doi.org/10.1111/epi.17851) (2024) | Multicenter epilepsy surgery cohort | 1 | AI read the summary |
| [Premarket Approval P250042: BAGUERA C Cervical Disc Prosthesis](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpma/pma.cfm?id=P250042) (2026) | FDA | 1 | AI saw it only in search results |
| [Premia Spine receives FDA approval of posterior spine replacement system](https://cm.healio.com/news/orthopedics/20230623/premia-spine-receives-fda-approval-of-posterior-spine-replacement-system) (2023) | FDA approval, reported by Healio | 1 | AI saw it only in search results |
| [Randomized Trial Comparing Burr Hole Craniostomy, Minicraniotomy, and Twist Drill Craniostomy for Treatment of Chronic Subdural Hematoma](https://doi.org/10.1227/neu.0000000000001997) (2022) | Trial (Neurosurgery) | 1 | AI read the summary |
| [Recommendations on the management of meningioma and sex hormone therapy: the results of a collaborative effort between neurosurgical, endocrine and gynecological societies](https://orbi.uliege.be/bitstream/2268/327688/1/brain%20and%20spine%202025.pdf) (2025) | European neurosurgery, endocrine and gynecology societies | 1 | AI saw it only in search results |
| [Return-to-Sport Recommendations in Athletes Requiring Cervical Spine Surgery: A Modified Delphi Consensus Survey of Expert Opinion](https://doi.org/10.1097/brs.0000000000005464) (2026) | Expert panel, United States and Australia | 1 | AI read the summary |
| [Safety and efficacy of decompressive craniectomy versus standard craniotomy for large acute epidural haematoma with tentorial herniation in China (PREDICT-AEDH): a nationwide, multicentre, open-label, parallel-group, randomised controlled trial](https://doi.org/10.1016/s1474-4422%2826%2900143-2) (2026) | Trial (Lancet Neurology) | 1 | AI read the summary |
| [Survival in Patients With Brain Metastases: Summary Report on the Updated Diagnosis-Specific Graded Prognostic Assessment and Definition of the Eligibility Quotient](https://doi.org/10.1200/JCO.20.01255) (2020) | Graded Prognostic Assessment authors | 1 | AI read the summary |
| [The VASOGRADE: A Simple Grading Scale for Prediction of Delayed Cerebral Ischemia After Subarachnoid Hemorrhage](https://doi.org/10.1161/STROKEAHA.115.008728) (2015) | VASOGRADE authors | 1 | AI read the summary |
| [The necessity for routine intensive care unit admission following elective craniotomy for epilepsy surgery: a retrospective single-center observational study](https://doi.org/10.3171/2021.12.JNS211799) (2022) | Single-center cohort (J Neurosurg) | 1 | AI read the summary |
| [Trial of Dexamethasone for Chronic Subdural Hematoma](https://doi.org/10.1056/nejmoa2020473) (2020) | Trial (NEJM) | 1 | AI read the summary |
| [Ultra-early tranexamic acid after subarachnoid haemorrhage (ULTRA): a randomised controlled trial](https://doi.org/10.1016/S0140-6736%2820%2932518-6) (2021) | Trial (Lancet) | 1 | AI read the summary |
| [Update on the Statement on Brain AVMs: Despite New Data, Questions Still Unanswered](https://professional.heart.org/en/science-news/management-of-brain-arteriovenous-malformations/commentary) (2017) | AHA | 1 | AI saw it only in search results |
| [Validating the Brain Injury Guidelines: Results of an American Association for the Surgery of Trauma prospective multi-institutional trial](https://doi.org/10.1097/TA.0000000000003554) (2022) | AAST multicenter trial authors | 1 | AI read the summary |
| [Validation of the supplemented Spetzler-Martin grading system for brain arteriovenous malformations in a multicenter cohort of 1009 surgical patients](https://doi.org/10.1227/NEU.0000000000000556) (2015) | Multicenter surgical cohort | 1 | AI read the summary |
| [Vascular Graft Infections, Mycotic Aneurysms, and Endovascular Infections: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/cir.0000000000000457) (2016) | AHA | 1 | AI saw it only in search results |
| [Venous Thromboembolism Prophylaxis and Treatment in Patients With Cancer: ASCO Guideline Update](https://doi.org/10.1200/jco.23.00294) (2023) | ASCO | 1 | AI read the summary |

</details>

## Shared with other specialties

These decisions come up here too. Each is kept once, on the page of the specialty that usually makes it.

- Add deeper therapy or operate when brain pressure stays uncontrolled in a child with head injury? ([Critical care](critical-care.md))
- Watch, radiate or remove a newly found vestibular schwannoma? ([Ear, nose and throat](ear-nose-and-throat.md))
- Operate urgently or treat with steroids and observe in pituitary apoplexy? ([Endocrinology and diabetes](endocrinology-and-diabetes.md))
- Which next step when Cushing disease persists or returns after pituitary surgery? ([Endocrinology and diabetes](endocrinology-and-diabetes.md))
- Clear the neck by exam alone or order a CT after blunt injury? ([General surgery and trauma](general-surgery-and-trauma.md))
- Take off the neck collar in an unconscious injured patient when the CT looks normal? ([General surgery and trauma](general-surgery-and-trauma.md))
- Treat a plexiform tumor with a MEK inhibitor, surgery or observation? ([Genetics and rare disease](genetics-and-rare-disease.md))
- Give platelets or desmopressin for a brain bleed in a patient on antiplatelet drugs? ([Neurology and stroke](neurology-and-stroke.md))
- Refer for repair before birth when the fetus has open spina bifida? ([Obstetrics and gynecology](obstetrics-and-gynecology.md))
