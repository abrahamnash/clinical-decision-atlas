# Radiology

[← Rehabilitation medicine](rehabilitation-medicine.md) · [All specialties](README.md) · [Pathology and laboratory →](pathology-and-laboratory.md)

[Studies, code and data for this specialty](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/library/landscape/specialties/radiology.md)

**296 decisions across 66 clinical problems.** Open a problem to see its decisions, in order of care.

■ AI acts, a clinician checks samples: 1 · ● AI recommends, the clinician decides: 181 · ▲ AI informs, the clinician decides: 114

AI might help with 290 of these. The other 6 rest on human judgment.

> **Research only. No clinician has reviewed it. Never use it for patient care.** AI wrote it. Each decision says how far it has been checked.

<details>
<summary><b>Abscess drain</b> (5)</summary>

**Puncture a liver cyst that could be a tapeworm (hydatid) cyst?**

- *When:* Diagnose · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Blood test and ultrasound staging before any needle / Drain under antiparasitic drug cover / Surgery / Watch an inactive cyst
- *It depends on:* travel or sheep and dog contact, cyst wall and daughter cysts, blood antibody test, link to bile ducts, size, rupture risk
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* CDC: echinococcosis
- <sub>`radiol-065`, checked by an AI acting as a specialist</sub>

**Drain an abscess tonight, or start antibiotics and drain in the morning?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Drain tonight / Antibiotics now and drain within hours by day / Surgery tonight / Transfer now
- *It depends on:* blood pressure and lactate, organ failure, size and site, gas or bowel leak, anticoagulant use, team on site
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCCM: sepsis and septic shock in adults; SIR: percutaneous drainage of abscesses and fluid collections
- *Documents:* [Society of Interventional Radiology Quality Improvement Standards for Image-Guided…](https://doi.org/10.1016/j.jvir.2019.12.001) (2020)
- <sub>`radiol-066`, checked by an AI acting as a specialist</sub>

**Leave a drain in, or only empty the abscess by needle?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Leave a drain / Empty by needle and rescan / Sample for culture only and treat with antibiotics
- *It depends on:* size, thickness of the fluid, how fully it empties, link to bowel or bile, organ involved, fever or sepsis
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SIR: percutaneous drainage of abscesses and fluid collections
- *Documents:* [Society of Interventional Radiology Quality Improvement Standards for Image-Guided…](https://doi.org/10.1016/j.jvir.2019.12.001) (2020)
- <sub>`radiol-067`, checked by an AI acting as a specialist</sub>

**Put a clot-dissolving drug through a drain that no longer empties a thick or walled abscess?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Flush, reposition or enlarge the drain / Clot-dissolving drug through the drain / Add a second drain / Surgical washout
- *It depends on:* recent surgery or bleeding, walls inside the cavity, drain position and size, output, ongoing fever, anticoagulant use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SIR: percutaneous drainage of abscesses and fluid collections
- *Documents:* [Society of Interventional Radiology Quality Improvement Standards for Image-Guided…](https://doi.org/10.1016/j.jvir.2019.12.001) (2020)
- <sub>`radiol-068`, checked by an AI acting as a specialist</sub>

**Take out an abscess drain now that the output has fallen?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Remove / Flush and image the tube / Reposition or enlarge / Keep and recheck
- *It depends on:* daily output, fever and white cell count, cavity on scan, fluid color, suspected bowel leak, tube blocked
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SIR: percutaneous drainage of abscesses and fluid collections
- *Documents:* [Society of Interventional Radiology Quality Improvement Standards for Image-Guided…](https://doi.org/10.1016/j.jvir.2019.12.001) (2020)
- <sub>`radiol-001`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Acute abdomen</b> (7)</summary>

**Which test next when ultrasound is unclear for an infected gallbladder?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Tracer scan of the gallbladder / CT with contrast / MRI of the bile ducts / Surgeon decides on exam without more scans
- *It depends on:* fever and white cells, stones seen, tenderness masked by pain drugs, critical illness or no food for days, bilirubin, pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: Appropriateness Criteria on right upper quadrant pain
- *Documents:* [ACR Appropriateness Criteria® Right Upper Quadrant Pain: 2022 Update](https://doi.org/10.1016/j.jacr.2023.02.011) (2023)
- <sub>`radiol-069`, checked by an AI acting as a specialist</sub>

**Call the surgeon now for a possible closed loop on a bowel obstruction CT?**

- *When:* Diagnose · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Surgeon to bedside now / Tube drainage with contrast challenge and close exams / Repeat CT within hours when unclear and stable
- *It depends on:* two narrowings at one point, twisted vessels, poor wall enhancement, free fluid, lactate and tenderness, past surgery or gastric bypass
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* EAST: small bowel obstruction; ACR: Appropriateness Criteria on small bowel obstruction
- <sub>`radiol-070`, checked by an AI acting as a specialist</sub>

**Does free air in the abdomen on CT need surgery tonight, or can it be watched?**

- *When:* Diagnose · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Surgeon now / CT with swallowed or rectal contrast to find a leak / Watch with repeat exams when a harmless source fits
- *It depends on:* days since surgery or endoscopy, tenderness and fever, fluid or leak of contrast, gas next to one bowel segment, ventilator pressure or chest air leak, steroid use
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: Appropriateness Criteria on acute abdominal pain
- <sub>`radiol-071`, checked by an AI acting as a specialist</sub>

**Does gas in the bowel wall on CT mean dying bowel that needs surgery now?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Call surgeon now / CT angiogram if vessels unseen / Close watch when patient is well
- *It depends on:* lactate, tenderness, bowel enhancement, gas in liver veins, blocked artery, steroid or chemotherapy use
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: Appropriateness Criteria on acute mesenteric ischemia
- <sub>`radiol-002`, checked by an AI acting as a specialist</sub>

**Is poor bowel enhancement on CT a blocked artery, a clotted vein or low flow from shock?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Call vascular and general surgeons now / Start an anticoagulant for vein clot / Restore blood flow and pressure, then rescan
- *It depends on:* artery and vein filling, drug support for blood pressure, irregular heartbeat, wall thick or paper thin, lactate and tenderness, clotting disorder
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: Appropriateness Criteria on acute mesenteric ischemia; ACG: disorders of the mesenteric circulation
- *Documents:* [ACR Appropriateness Criteria® Radiologic Management of Mesenteric Ischemia: 2022 Update](https://doi.org/10.1016/j.jacr.2022.09.006) (2022)
- <sub>`radiol-072`, checked by an AI acting as a specialist</sub>

**What next when a CT angiogram finds no bleeding point in heavy rectal bleeding?**

- *When:* Diagnose · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Colonoscopy this admission / Repeat CT angiogram when bleeding restarts / Upper endoscopy when bleeding is severe / Tagged red cell scan or catheter angiogram
- *It depends on:* still bleeding, blood pressure and transfusions, anticoagulant use, upper gut source possible, earlier colonoscopy, kidney function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACG: lower gastrointestinal bleeding
- *Documents:* [Management of Patients With Acute Lower Gastrointestinal Bleeding: An Updated ACG Guideline](https://doi.org/10.14309/ajg.0000000000002130) (2023); [ACR Appropriateness Criteria® Radiologic Management of Lower Gastrointestinal Tract Bleeding:…](https://doi.org/10.1016/j.jacr.2021.02.018) (2021)
- <sub>`radiol-073`, checked by an AI acting as a specialist</sub>

**What next when an adult's appendix looks borderline on CT?**

- *When:* Diagnose · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Surgeon exam now / Observe with repeat exam and blood tests / Ultrasound or MRI / Home with a next-day recheck when signs are mild
- *It depends on:* width, wall and nearby fat, stone or air inside, hours of pain, tenderness, white cells and C-reactive protein, pregnancy or weak immunity
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACR: Appropriateness Criteria on right lower quadrant pain
- *Documents:* [ACR Appropriateness Criteria® Right Lower Quadrant Pain: 2022 Update](https://doi.org/10.1016/j.jacr.2022.09.011) (2022)
- <sub>`radiol-074`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>After a procedure</b> (2)</summary>

**Let this patient sit up and walk after an artery puncture, or keep flat longer?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Walk now / Raise the head and wait / Keep flat and recheck the site
- *It depends on:* puncture site and sheath size, closure device, blood thinner, oozing or swelling, back pain or confusion
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SIR: arterial access and closure
- <sub>`radiol-296`, draft</sub>

**Order a chest X-ray after this ultrasound-guided chest fluid tap, or skip it?**

- *When:* Monitor · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Skip it / Bedside ultrasound check / Chest X-ray now
- *It depends on:* cough, pain or breathlessness, air drawn back, number of needle passes, ventilator use, ultrasound check after
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SIR: thoracentesis quality; CHEST: pleural procedures
- <sub>`radiol-297`, draft</sub>

</details>

<details>
<summary><b>After-hours ultrasound</b> (1)</summary>

**Call in the on-call ultrasound technologist tonight, or book the first morning slot?**

- *When:* Triage · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Call in now / First slot in the morning / Bedside scan by the clinician / CT instead
- *It depends on:* organ or life at risk by morning, bedside scan result, treatment that can start without it, technologist hours worked, CT as a substitute
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: after-hours ultrasound coverage; Local policy
- <sub>`radiol-286`, draft</sub>

</details>

<details>
<summary><b>Biliary drainage</b> (8)</summary>

**Is life expectancy long enough to drain cancer jaundice through the liver, or treat symptoms only?**

- *When:* Risk and prognosis · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Drain or stent through the liver / Endoscopic stent / Itch and comfort treatment without drainage / Short trial of drainage with a review date
- *It depends on:* weeks or months expected, infection or severe itch, chemotherapy possible if bilirubin falls, level of blockage, ascites, wish to avoid a tube
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SIR: percutaneous biliary drainage
- *Documents:* [Society of Interventional Radiology Quality Improvement Standards for Percutaneous…](https://doi.org/10.1016/j.jvir.2020.07.015) (2020)
- <sub>`radiol-246`, draft</sub>

**Drain an infected gallbladder by tube in a patient too sick for surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Antibiotics alone with early recheck / Tube through the skin / Endoscopic gallbladder drainage / Surgery once stabilized
- *It depends on:* surgical risk and organ failure, days of symptoms, response to antibiotics, clotting and ascites, perforation or gangrene on scan, endoscopic drainage expertise
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SIR: percutaneous cholecystostomy and biliary interventions; ACR: Appropriateness Criteria on right upper quadrant pain
- *Documents:* [Society of Interventional Radiology Quality Improvement Standards for Percutaneous…](https://doi.org/10.1016/j.jvir.2020.07.015) (2020); [ACR Appropriateness Criteria® Right Upper Quadrant Pain: 2022 Update](https://doi.org/10.1016/j.jacr.2023.02.011) (2023)
- <sub>`radiol-075`, checked by an AI acting as a specialist</sub>

**Drain infected blocked bile ducts by endoscopy or through the liver tonight?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Endoscopic drainage / Drain through the liver / Endoscopic ultrasound-guided drainage when anatomy is altered / Antibiotics with drainage within a day
- *It depends on:* blood pressure and organ failure, level of blockage, gut anatomy altered by surgery, clotting and blood thinners, ascites, endoscopy team access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASGE: endoscopy in cholangitis; SIR: percutaneous biliary drainage
- *Documents:* [Society of Interventional Radiology Quality Improvement Standards for Percutaneous…](https://doi.org/10.1016/j.jvir.2020.07.015) (2020)
- <sub>`radiol-003`, checked by an AI acting as a specialist</sub>

**Drain one liver lobe or both for a cancer blocking the bile ducts at the liver hilum?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Drain the larger healthy lobe / Drain both lobes / Endoscopic stent first / No drainage
- *It depends on:* level of blockage, volume of each lobe, shrunken lobe or blocked portal vein, infection, planned surgery or chemotherapy, bilirubin
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SIR: percutaneous biliary drainage; NCCN: biliary tract cancers
- *Documents:* [Society of Interventional Radiology Quality Improvement Standards for Percutaneous…](https://doi.org/10.1016/j.jvir.2020.07.015) (2020)
- <sub>`radiol-053`, checked by an AI acting as a specialist</sub>

**Which drainage for a bile leak after gallbladder or liver surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Drain the collection and wait / Endoscopic stent across the outlet / Drain through the liver / Surgical repair at an expert center
- *It depends on:* leak site on scan, output, infection, duct cut or only leaking, altered gut anatomy, days since surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASGE: bile leak and bile duct injury; SIR: percutaneous biliary drainage
- *Documents:* [Society of Interventional Radiology Quality Improvement Standards for Percutaneous…](https://doi.org/10.1016/j.jvir.2020.07.015) (2020)
- <sub>`radiol-076`, checked by an AI acting as a specialist</sub>

**Check a new biliary drain tonight when chills and fever follow its placement?**

- *When:* Monitor · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Open to a bag, antibiotics and close watch / Contrast check of the tube tonight / Exchange or add a drain tonight
- *It depends on:* blood pressure, tube output, side holes in the duct, undrained segments, bile culture, blood in the tube
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SIR: percutaneous biliary drainage
- *Documents:* [Society of Interventional Radiology Quality Improvement Standards for Percutaneous…](https://doi.org/10.1016/j.jvir.2020.07.015) (2020)
- <sub>`radiol-077`, checked by an AI acting as a specialist</sub>

**How to stop fresh blood coming from a biliary drain?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Reposition or enlarge the tube / CT angiogram first / Liver artery angiogram and embolization / Correct clotting and watch if trivial
- *It depends on:* bright or dark blood, blood pressure and hemoglobin fall, days since placement, side holes in a vein, clotting, tumor
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SIR: percutaneous biliary drainage
- *Documents:* [Society of Interventional Radiology Quality Improvement Standards for Percutaneous…](https://doi.org/10.1016/j.jvir.2020.07.015) (2020)
- <sub>`radiol-078`, checked by an AI acting as a specialist</sub>

**Take out, internalize or keep a biliary drain once the infection has settled?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Convert to internal stent / Cap trial then remove / Keep with routine exchange
- *It depends on:* cause of blockage, tube study result, output and bilirubin trend, planned surgery, leak around the tube, life expectancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SIR: percutaneous biliary drainage
- *Documents:* [Society of Interventional Radiology Quality Improvement Standards for Percutaneous…](https://doi.org/10.1016/j.jvir.2020.07.015) (2020)
- <sub>`radiol-054`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Bone and joint injury</b> (4)</summary>

**Does this limb X-ray of an adult or child over 2 show a subtle fracture that needs splinting?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Splint and refer / CT or MRI / Repeat X-ray later / Treat as sprain
- *It depends on:* software box, point of tenderness, weight bearing, growth plates, views taken, old injury
- *AI:* ● recommends. Today: authorized product, such as BoneView
- *Guidance to check:* ACR: Appropriateness Criteria on acute trauma imaging
- *Documents:* [BoneView 1.1-US 510(k) K222176](https://www.accessdata.fda.gov/cdrh_docs/pdf22/K222176.pdf) (2023)
- <sub>`radiol-004`, checked by an AI acting as a specialist</sub>

**Order CT when an X-ray leaves it unclear whether a fracture has joined?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Repeat X-ray in weeks / CT with metal-reducing settings / MRI or nuclear scan for possible infection / Surgeon review without more imaging
- *It depends on:* months since injury, pain on loading, callus on several views, metalwork, smoking or diabetes, signs of infection
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: Appropriateness Criteria on delayed fracture healing
- *Documents:* [ACR Appropriateness Criteria® Delayed Fracture Healing](https://doi.org/10.1016/j.jacr.2026.11.015) (2026)
- <sub>`radiol-079`, checked by an AI acting as a specialist</sub>

**Send an unexpected bone lesion to a sarcoma center, or leave it alone?**

- *When:* Diagnose · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No follow-up / Repeat X-ray or MRI / Search for metastasis or myeloma / Sarcoma center before any biopsy
- *It depends on:* age, edge pattern, cortex damage, pain at night, cancer history, soft tissue mass
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACR: Appropriateness Criteria on suspected primary bone tumors; NCCN: bone cancer
- *Documents:* [ACR Appropriateness Criteria® Suspected Primary Bone Tumors: 2024 Update](https://doi.org/10.1016/j.jacr.2025.02.020) (2025)
- <sub>`radiol-005`, checked by an AI acting as a specialist</sub>

**Treat as a hidden break when a child's injured elbow X-ray shows only joint fluid?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Splint and repeat X-ray in one to two weeks / Ultrasound, MRI or CT now / Move freely with return advice when exam is reassuring
- *It depends on:* age and growth centers, raised fat pads, point of tenderness, elbow movement, true side view taken, nerve or pulse change
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: Appropriateness Criteria on acute elbow and forearm pain
- <sub>`radiol-080`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Bone, joint and muscle imaging</b> (5)</summary>

**Add gadolinium to an MRI ordered for possible bone infection, or scan without it?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* MRI without contrast / MRI without and with contrast / Start without and add contrast if it is unclear
- *It depends on:* fever and blood markers, ulcer or wound nearby, abscess suspected, eGFR, metal in the area, earlier surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: Appropriateness Criteria on suspected osteomyelitis, septic arthritis or soft tissue infection
- <sub>`radiol-081`, checked by an AI acting as a specialist</sub>

**Which next test for a painful hip replacement when the X-ray looks normal?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Joint fluid sample under imaging / MRI with metal-reducing technique / CT for loosening or hidden break / Ultrasound for tendon or bursa pain
- *It depends on:* infection signs and blood markers, metal-on-metal parts, years since surgery, pain at rest or on loading, recent fall, tenderness over the side of the hip
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: Appropriateness Criteria on imaging after total hip arthroplasty
- *Documents:* [ACR Appropriateness Criteria® Imaging After Total Hip Arthroplasty](https://doi.org/10.1016/j.jacr.2023.08.015) (2023)
- <sub>`radiol-082`, checked by an AI acting as a specialist</sub>

**Which whole-body scan to look for bone damage in suspected or new myeloma?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Low-dose whole-body CT / PET with CT / Whole-body MRI, or spine and pelvis MRI when CT is clear
- *It depends on:* abnormal protein level, marrow result, bone or back pain, kidney function, scanner access, solitary tumor suspected
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: multiple myeloma
- <sub>`radiol-083`, checked by an AI acting as a specialist</sub>

**Which scan for suspected bone infection around metalwork when MRI is blurred or unsafe?**

- *When:* Choose tests · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Labeled white cell scan with marrow scan / Sugar PET with CT / CT with metal-reducing settings / Sample fluid or bone without another scan
- *It depends on:* time since surgery, blood markers, wound or sinus, CT or X-ray change, nuclear scan access, fluid that could be sampled
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: Appropriateness Criteria on suspected osteomyelitis, septic arthritis or soft tissue infection
- <sub>`radiol-253`, draft</sub>

**Go ahead with a joint steroid injection today, or postpone it?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Inject today / Postpone / Take a fluid sample first / Local anesthetic only
- *It depends on:* skin or body infection, joint replacement planned or already there, last steroid injection, diabetes control, blood thinner, suspected break or bone death
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAOS: management of hip osteoarthritis
- <sub>`radiol-084`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Bone, thyroid and other nuclear scans</b> (3)</summary>

**Which scan next when ultrasound does not find the overactive parathyroid gland?**

- *When:* Choose tests · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Parathyroid nuclear scan with CT / Multiphase neck CT / Choline PET where available / Surgery without more scans
- *It depends on:* first or repeat surgery, thyroid nodules, eGFR and contrast allergy, pregnancy, inherited syndrome, surgeon experience
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: Appropriateness Criteria on parathyroid adenoma
- *Documents:* [ACR Appropriateness Criteria® Parathyroid Adenoma](https://doi.org/10.1016/j.jacr.2021.08.013) (2021)
- <sub>`radiol-086`, checked by an AI acting as a specialist</sub>

**Repeat a heart sugar PET when even uptake suggests the diet preparation failed?**

- *When:* Diagnose · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat after a longer diet preparation / Accept with blood flow and MRI findings / Use a different tracer
- *It depends on:* diet record, last meal and insulin, uptake pattern, blood flow defects, uptake outside the heart, steroid use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SNMMI/ASNC: heart PET in sarcoidosis
- <sub>`radiol-087`, checked by an AI acting as a specialist</sub>

**Give a blocking or clearing drug after a wrong or leaked radioactive dose?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Blocking or clearing drug now / Dose estimate and watch / Local care with surgical review for a leaked therapy dose
- *It depends on:* which radioactive drug and amount, minutes since dose, pregnancy or breastfeeding, organ at risk, therapy or scan dose, skin site
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Nuclear Regulatory Commission: medical events; FDA: potassium iodide
- <sub>`radiol-085`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Bowel imaging</b> (3)</summary>

**Which small bowel scan for a person with known Crohn's disease and new symptoms?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* MR enterography / CT enterography or standard CT when urgent / Bowel ultrasound / Scope without a scan
- *It depends on:* fever or severe pain, abscess or blockage suspected, age and number of past CT scans, pregnancy, disease site, bowel ultrasound skill on site
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: Appropriateness Criteria on Crohn disease; ACG: Crohn's disease in adults
- *Documents:* [ACG Clinical Guideline: Management of Crohn's Disease in Adults](https://doi.org/10.14309/ajg.0000000000003465) (2025)
- <sub>`radiol-250`, draft</sub>

**What next when colonoscopy could not reach the whole colon?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* CT colonography, same day if clean / Repeat colonoscopy with another operator, scope or preparation / Capsule study of the colon / Surgical review for a blocking tumor
- *It depends on:* reason it stopped, blocking tumor seen, poor bowel preparation, sedation or perforation risk, positive stool test or bleeding, patient preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: Appropriateness Criteria on colorectal cancer screening
- <sub>`radiol-251`, draft</sub>

**Remove a small polyp seen on CT colonography now, or rescan later?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Colonoscopy with removal / Repeat CT colonography in up to three years / Return to routine screening for tiny spots
- *It depends on:* largest polyp size, number of polyps, sure or doubtful finding, age and fitness, family history, blood thinner use
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACR: C-RADS CT colonography reporting
- *Documents:* [CT Colonography Reporting and Data System (C-RADS): Version 2023 Update.](https://doi.org/10.1148/radiol.232007) (2024)
- <sub>`radiol-252`, draft</sub>

</details>

<details>
<summary><b>Brain imaging</b> (8)</summary>

**Add CT angiography tonight for a dense artery or subtle stroke change on a plain head CT?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* CT angiography now and call the stroke team / MRI with vessel views when the signs do not fit / Transfer now and scan the vessels there / Report as old change when symptoms do not match
- *It depends on:* time last known well, stroke score, dense vessel or lost gray-white edge, prior CT, age and earlier disability, thrombectomy center distance
- *AI:* ▲ informs. Today: authorized product, such as Rapid NCCT Stroke
- *Guidance to check:* AHA/ASA: acute ischemic stroke; ACR: Appropriateness Criteria on stroke and stroke-related conditions
- *Documents:* [2026 Guideline for the Early Management of Patients With Acute Ischemic Stroke: A Guideline…](https://doi.org/10.1161/str.0000000000000513) (2026); [ACR Appropriateness Criteria® Cerebrovascular Diseases-Stroke and Stroke-Related Conditions](https://doi.org/10.1016/j.jacr.2024.02.015) (2024)
- <sub>`radiol-088`, checked by an AI acting as a specialist</sub>

**Is a bright area on CT soon after stroke clot removal fresh bleeding or leaked contrast?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Dual-energy CT or MRI now / Repeat CT in a day and hold blood thinners meanwhile / Treat as bleeding and call neurosurgery
- *It depends on:* hours since the procedure, density and shape, swelling or pressure effect, new headache or weakness, blood thinner or clot-dissolving drug given, dual-energy CT available
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: acute ischemic stroke
- <sub>`radiol-089`, checked by an AI acting as a specialist</sub>

**Is a missing or narrow brain sinus on vein imaging a clot or just a small normal channel?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* CT venogram or contrast MRI of the veins / Report as a normal variant / Repeat vein imaging in days / Phone the team to treat as clot
- *It depends on:* side and symmetry, bone groove size on CT, clot signal on other sequences, scan method and flow gaps, pregnancy or clotting risk, headache or swollen optic nerves
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: cerebral venous thrombosis
- *Documents:* [Diagnosis and Management of Cerebral Venous Thrombosis: A Scientific Statement From the…](https://doi.org/10.1161/str.0000000000000456) (2024)
- <sub>`radiol-090`, checked by an AI acting as a specialist</sub>

**Is a ring-enhancing brain lesion an abscess, a tumor or a demyelinating plaque?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Phone tonight as possible abscess and advise surgical sampling / Add diffusion and perfusion MRI first / Search the body for a primary cancer / Short-interval MRI when a plaque looks likely
- *It depends on:* fever and blood markers, immune state, diffusion signal, ring thickness or gap, number and site, known cancer
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: Appropriateness Criteria on brain tumors
- <sub>`radiol-091`, checked by an AI acting as a specialist</sub>

**Is a small bright spot on a head CT a bleed, calcium or a harmless vessel lesion?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* MRI with blood-sensitive sequence or dual-energy CT / Repeat CT within hours / Report as calcium with no action / Treat as a bleed and call the team
- *It depends on:* density number, site, head injury, blood thinner use, swelling around it, earlier CT
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: Appropriateness Criteria on head trauma
- <sub>`radiol-092`, checked by an AI acting as a specialist</sub>

**Is a tiny bulge on brain MR angiography an aneurysm that needs more imaging?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Report as a normal vessel origin and stop / CT angiography / Repeat MR angiography in a year / Catheter angiogram and neurosurgery review
- *It depends on:* size and shape, a branch leaving its tip, site, scan strength and motion, family history or earlier bleed, sudden headache
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: Appropriateness Criteria on aneurysm, vascular malformation and subarachnoid hemorrhage
- *Documents:* [ACR Appropriateness Criteria® Cerebrovascular Diseases-Aneurysm, Vascular Malformation, and…](https://doi.org/10.1016/j.jacr.2021.08.012) (2021)
- <sub>`radiol-093`, checked by an AI acting as a specialist</sub>

**Give gadolinium at each routine follow-up MRI in multiple sclerosis, or leave it out?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No contrast when a comparable scan exists / Contrast for a suspected attack or an unclear new lesion / Contrast with a new baseline scan
- *It depends on:* new symptoms, last scan on this treatment, comparable earlier MRI, drug started recently, pregnancy, number of past gadolinium doses
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Consortium of MS Centers: MRI protocol for multiple sclerosis; ACR: Manual on Contrast Media
- <sub>`radiol-094`, checked by an AI acting as a specialist</sub>

**Follow up a pineal cyst found by chance on a brain scan?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No follow-up / One repeat MRI / Contrast MRI now / Neurosurgery referral
- *It depends on:* size, solid or irregular enhancement, pressure on the fluid channel, headache or upward gaze trouble, age, earlier scans
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: incidental pineal cyst
- *Documents:* [Management of Incidentally Discovered Pineal Cyst on CT and MRI: Recommendations from the ACR…](https://doi.org/10.1016/j.jacr.2025.09.006) (2026)
- <sub>`radiol-095`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Breast imaging</b> (21)</summary>

**Add another test to mammography for a woman with very dense breasts?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* 3D mammography alone / Add full or abbreviated MRI / Add contrast mammography / Add ultrasound
- *It depends on:* breast density, lifetime risk, gene variant, prior chest radiation, worry about false alarms, access and cost
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACR: Appropriateness Criteria on supplemental breast screening by density; ACOG: management of dense breasts
- *Documents:* [ACR Appropriateness Criteria® Supplemental Breast Cancer Screening Based on Breast Density:…](https://doi.org/10.1016/j.jacr.2025.02.023) (2025)
- <sub>`radiol-006`, checked by an AI acting as a specialist</sub>

**Start yearly breast MRI early for a woman with a gene variant or past chest radiation?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Yearly MRI now / MRI plus mammography from 30 / Contrast mammography when MRI is not possible / Average-risk schedule
- *It depends on:* gene variant, age at chest radiation, lifetime risk estimate, age of youngest affected relative, current age, pregnancy or breastfeeding
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACR: breast cancer screening in women at higher-than-average risk; NCCN: breast cancer screening and diagnosis
- *Documents:* [ACR Appropriateness Criteria® Female Breast Cancer Screening: 2025 Update](https://doi.org/10.1016/j.jacr.2025.08.044) (2025)
- <sub>`radiol-055`, checked by an AI acting as a specialist</sub>

**Start yearly mammograms in a man at higher risk of breast cancer?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Yearly mammogram / Exam and self-awareness only / Genetic counseling first when no test has been done
- *It depends on:* BRCA or other gene variant, own past breast cancer, past chest radiation, extra X chromosome syndrome, close male relative with breast cancer, age
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: Appropriateness Criteria on male breast cancer screening
- *Documents:* [ACR Appropriateness Criteria® Male Breast Cancer Screening](https://doi.org/10.1016/j.jacr.2025.08.040) (2025)
- <sub>`radiol-096`, checked by an AI acting as a specialist</sub>

**Stop yearly breast MRI in an older woman at high inherited risk?**

- *When:* Prevent and screen · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Keep MRI plus mammogram / Mammogram alone / Stop all breast screening after a shared talk
- *It depends on:* life expectancy, gene variant and age, breast density, other illness, would accept cancer treatment, false alarms so far
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ACR: breast cancer screening in women at higher-than-average risk
- *Documents:* [ACR Appropriateness Criteria® Female Breast Cancer Screening: 2025 Update](https://doi.org/10.1016/j.jacr.2025.08.044) (2025)
- <sub>`radiol-260`, draft</sub>

**Keep a booked screening mammogram when she reports a breast symptom at check-in, or change the test?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Go ahead as screening / Change to a diagnostic visit today / Rebook as diagnostic with ultrasound
- *It depends on:* type of symptom, how long present, age, date of last mammogram, radiologist on site, order on file
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: screening and diagnostic mammography; FDA: Mammography Quality Standards Act
- <sub>`radiol-269`, draft</sub>

**Which recalled woman should get the next diagnostic mammogram appointment?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* First open slot / Standard booking / Same-day visit with biopsy slot held
- *It depends on:* suspicion on the screening film, breast lump or symptoms, days since recall, anxiety and travel, past breast cancer
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: mammography audit and recall; FDA: Mammography Quality Standards Act
- <sub>`radiol-268`, draft</sub>

**Add a mammogram to ultrasound for a breast lump in pregnancy or breastfeeding?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Ultrasound alone when it shows a clear benign cause / Add a mammogram now / Add needle biopsy for a suspicious or unexplained solid lump / Add contrast MRI only when breastfeeding, not pregnant
- *It depends on:* age, ultrasound result, weeks of pregnancy or breastfeeding, gene variant, skin or node change, cancer already proven
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: Appropriateness Criteria on breast imaging in pregnancy; ACR: Appropriateness Criteria on breast imaging in lactation
- *Documents:* [ACR Appropriateness Criteria® Breast Imaging During Lactation](https://doi.org/10.1016/j.jacr.2026.03.002) (2026); [ACR Appropriateness Criteria® Breast Imaging During Pregnancy](https://doi.org/10.1016/j.jacr.2025.08.045) (2025)
- <sub>`radiol-097`, checked by an AI acting as a specialist</sub>

**Use contrast mammography in place of breast MRI?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Breast MRI / Contrast mammography / Ultrasound when neither contrast test is safe / No extra test
- *It depends on:* reason for the test, kidney function, past iodine contrast reaction, implanted device or claustrophobia, pregnancy, lesion near the chest wall or armpit
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: contrast-enhanced mammography practice parameter
- <sub>`radiol-098`, checked by an AI acting as a specialist</sub>

**Biopsy a probably benign breast finding now, or recheck it in six months?**

- *When:* Diagnose · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Recheck in six months / Biopsy now / Return to yearly screening once stable for two to three years
- *It depends on:* full diagnostic views done, new or stable against old films, gene variant or strong family history, planned pregnancy or transplant, cancer already proven in either breast, chance of missing the recheck
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACR: BI-RADS
- <sub>`radiol-099`, checked by an AI acting as a specialist</sub>

**Biopsy an enlarged armpit node in a woman with silicone implants, or accept it as leaked silicone?**

- *When:* Diagnose · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Ultrasound, with mammogram by age, then decide / Needle biopsy / Accept as silicone when the look is typical / Implant MRI and surgeon review
- *It depends on:* present or past silicone implant, typical snowstorm look on ultrasound, one side or both, breast cancer history, recent vaccine, lump or fluid around the implant
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: Appropriateness Criteria on breast implant evaluation
- *Documents:* [ACR Appropriateness Criteria® Breast Implant Evaluation: Update 2025](https://doi.org/10.1016/j.jacr.2026.01.013) (2026)
- <sub>`radiol-100`, checked by an AI acting as a specialist</sub>

**Biopsy distorted breast tissue seen only on 3D mammography when ultrasound shows nothing?**

- *When:* Diagnose · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* 3D-guided needle biopsy / Contrast MRI or contrast mammography first / Remove it at surgery when a needle cannot reach / Leave alone when an old scar explains it
- *It depends on:* past surgery or biopsy at that spot, seen on one or two views, size, breast density, cancer risk, prior films
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACR: BI-RADS
- <sub>`radiol-101`, checked by an AI acting as a specialist</sub>

**Biopsy or recheck a solid breast lump that looks benign in a girl or woman under 22?**

- *When:* Diagnose · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Recheck exam and ultrasound in months / Needle biopsy / Surgeon review for a fast-growing or very large lump / No imaging follow-up when clearly benign
- *It depends on:* speed of growth, size, ultrasound shape and edge, gene variant or chest radiation, past cancer, skin change, patient and family worry
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: Appropriateness Criteria on palpable breast masses
- *Documents:* [ACR Appropriateness Criteria® Palpable Breast Masses: 2022 Update](https://doi.org/10.1016/j.jacr.2023.02.013) (2023)
- <sub>`radiol-102`, checked by an AI acting as a specialist</sub>

**Biopsy these mammogram calcium specks, recheck them, or call them harmless?**

- *When:* Diagnose · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Magnification views before deciding / Vacuum-assisted needle biopsy / Recheck in six months / Return to routine screening
- *It depends on:* shape, grouping along a duct or in one segment, new or growing, magnification views done, past cancer or radiation in that breast, high personal risk
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACR: BI-RADS
- <sub>`radiol-103`, checked by an AI acting as a specialist</sub>

**Get a second radiologist to read a screening mammogram, guided by the software score?**

- *When:* Diagnose · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Single radiologist reading / Single radiologist with software shown / Second radiologist when score is high or reader and software disagree
- *It depends on:* software score, whether reader and software disagree, breast density, prior films available, reader experience, symptoms or high personal risk
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACR: screening mammography practice parameter
- <sub>`radiol-104`, checked by an AI acting as a specialist</sub>

**Is this breast lump in a woman 22 or over suspicious enough on ultrasound to biopsy?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Core needle biopsy / Short-interval ultrasound / Return to routine screening
- *It depends on:* shape and edge, growth, age, pregnancy, gene variant, matching mammogram finding
- *AI:* ● recommends. Today: authorized product, such as Koios DS
- *Guidance to check:* ACR: BI-RADS
- *Documents:* [ACR Appropriateness Criteria® Palpable Breast Masses: 2022 Update](https://doi.org/10.1016/j.jacr.2023.02.013) (2023)
- <sub>`radiol-008`, checked by an AI acting as a specialist</sub>

**Recall a woman from screening for a possible finding on 3D mammography?**

- *When:* Diagnose · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Return to routine screening / Recall for extra views and ultrasound / Get older films before deciding
- *It depends on:* software mark and score, change from prior films, seen on two views, density, breast symptoms, family history
- *AI:* ● recommends. Today: authorized product, such as Lunit INSIGHT DBT
- *Guidance to check:* ACR: BI-RADS
- <sub>`radiol-007`, checked by an AI acting as a specialist</sub>

**Repeat the biopsy when a benign result does not match a suspicious breast image?**

- *When:* Diagnose · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Larger-needle repeat biopsy / Surgical removal / Joint review of images and slides first, then resample if still unmatched
- *It depends on:* image suspicion, pathology type, clip position, number of samples, target still visible, second pathology opinion
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: image-guided breast biopsy practice parameters; American Society of Breast Surgeons: benign or high-risk lesions
- *Documents:* [Resource Guide: Surgical Management of Benign or High-Risk Lesions](https://www.breastsurgeons.org/docs/statements/asbrs-high-risk-lesions.pdf) (2024)
- <sub>`radiol-009`, checked by an AI acting as a specialist</sub>

**What next when the biopsy clip does not sit where the breast target was?**

- *When:* Diagnose · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Accept when target removal is proven and note the offset / Repeat biopsy with another guidance method / Place a second marker before surgery or chemotherapy
- *It depends on:* target gone or still visible, distance from the target, tissue result and match with the image, specimen X-ray showing calcium, bleeding at the site, surgery planned
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: image-guided breast biopsy practice parameters
- <sub>`radiol-105`, checked by an AI acting as a specialist</sub>

**Order breast MRI to map cancer extent before breast surgery?**

- *When:* Risk and prognosis · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* MRI of both breasts, with biopsy of any new spot before changing surgery / Contrast mammography instead / Mammogram and ultrasound only
- *It depends on:* breast density, lobular type, size mismatch between exam and scans, gene variant, breast-conserving surgery or partial radiation planned, cancer in a node with no breast tumor seen, delay to surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: Appropriateness Criteria on invasive breast cancer
- *Documents:* [ACR Appropriateness Criteria® Imaging of Invasive Breast Cancer](https://doi.org/10.1016/j.jacr.2024.02.021) (2024)
- <sub>`radiol-106`, checked by an AI acting as a specialist</sub>

**Offer breast MRI when a mammogram-based software score puts a woman at high five-year risk?**

- *When:* Risk and prognosis · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Keep routine mammograms / Add breast MRI or contrast mammography / Full risk review and gene counseling first
- *It depends on:* five-year score from the image, breast density, family history or gene variant, age, tested in women like her, MRI access and false alarm worry
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACR: breast cancer screening in women at higher-than-average risk
- *Documents:* [Toward robust mammography-based models for breast cancer risk.](https://doi.org/10.1126/scitranslmed.aba4373) (2021); [ACR Appropriateness Criteria® Female Breast Cancer Screening: 2025 Update](https://doi.org/10.1016/j.jacr.2025.08.044) (2025)
- <sub>`radiol-240`, draft</sub>

**Which scan should judge how a breast cancer is shrinking on chemotherapy before surgery?**

- *When:* Monitor · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Contrast MRI / Ultrasound with or without mammogram / Contrast mammography when MRI is not possible / Exam only until chemotherapy ends
- *It depends on:* scan that showed the tumor best at the start, receptor status, calcium specks, kidney function and MRI safety, exam change, marker clip in place
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: Appropriateness Criteria on response to chemotherapy before breast surgery
- *Documents:* [ACR Appropriateness Criteria® Monitoring Response to Neoadjuvant Systemic Therapy for Breast…](https://doi.org/10.1016/j.jacr.2023.02.016) (2023)
- <sub>`radiol-107`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Cardiac amyloidosis</b> (1)</summary>

**Diagnose heart amyloid from a bone-tracer scan without a heart biopsy?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Accept and order gene test / Repeat with 3D images when uptake is unclear / Hematology review and tissue biopsy for abnormal protein / Heart biopsy when tests conflict
- *It depends on:* blood and urine protein tests, uptake grade, 3D images, heart wall thickness, kidney function, nerve symptoms
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACC/AHA: heart failure; ASNC: cardiac amyloidosis imaging
- *Documents:* [2023 ACC Expert Consensus Decision Pathway on Comprehensive Multidisciplinary Care for the…](https://doi.org/10.1016/j.jacc.2022.11.022) (2023)
- <sub>`radiol-010`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Catheter clot treatment</b> (3)</summary>

**Add catheter treatment when a gut or portal vein clot worsens on heparin?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue heparin with repeat CT / Catheter clot dissolving or removal / Clot removal plus liver shunt / Surgery for dead bowel
- *It depends on:* pain and lactate, bowel wall change, spread of clot, cirrhosis, bleeding risk, days since onset
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: Appropriateness Criteria on mesenteric ischemia
- *Documents:* [ACR Appropriateness Criteria® Radiologic Management of Mesenteric Ischemia: 2022 Update](https://doi.org/10.1016/j.jacr.2022.09.006) (2022)
- <sub>`radiol-108`, checked by an AI acting as a specialist</sub>

**Clear an arm vein clot brought on by exertion, or use a blood thinner alone?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Blood thinner alone / Catheter clot removal then first rib surgery / Blood thinner then planned rib surgery
- *It depends on:* days since onset, arm swelling, age and work or sport, vein squeezed at the first rib, bleeding risk, other clot causes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CHEST: antithrombotic therapy for venous thromboembolism; ACR: Appropriateness Criteria on thoracic outlet syndrome
- <sub>`radiol-109`, checked by an AI acting as a specialist</sub>

**Stop a clot-dissolving catheter infusion for oozing or a falling fibrinogen?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop now / Lower the rate and recheck / Continue with closer checks / Switch to mechanical removal
- *It depends on:* bleeding site and amount, new headache, fibrinogen trend, hemoglobin, clot cleared so far, danger to limb or life
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SIR: catheter-directed thrombolysis
- <sub>`radiol-110`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Chest scan patterns</b> (5)</summary>

**Add face-down or breathed-out views when CT for suspected lung scarring is unclear?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Report from the standard scan / Add face-down views / Add breathed-out views / Add both
- *It depends on:* shadow only at the back of the lung bases, patchy light and dark areas, breathlessness when lying down, exposure history, earlier CT, ability to hold breath
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Canadian Association of Radiologists: CT in fibrotic lung disease; ACR: Appropriateness Criteria on diffuse lung disease
- *Documents:* [ACR Appropriateness Criteria® Diffuse Lung Disease: 2026 Update](https://doi.org/10.1016/j.jacr.2026.07.004) (2026); [Fibrotic Interstitial Lung Diseases: CAR/CSTR Practice Guidelines for HRCT Diagnosis](https://doi.org/10.1177/08465371261486850) (2026)
- <sub>`radiol-111`, checked by an AI acting as a specialist</sub>

**Biopsy, rescan or ignore an enlarged central chest node found by chance on CT?**

- *When:* Diagnose · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* No follow-up when a benign cause fits / CT in three to six months / PET scan / Needle sampling through the airway
- *It depends on:* short-side size, normal shape with fat center, known cancer, heart failure or lung scarring, fever or weight loss, other enlarged nodes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: incidental mediastinal findings
- <sub>`radiol-112`, checked by an AI acting as a specialist</sub>

**Use, move or stop using a central line whose tip looks wrong on the X-ray?**

- *When:* Diagnose · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Use it / Pull back or exchange, then X-ray again / Stop use, leave it in and call vascular surgery if in an artery / CT when the path is unclear
- *It depends on:* tip site, blood color and pressure wave, line crosses the midline or follows an artery, new lung collapse or wide chest shadow, need for urgent drugs, easy blood return
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASA: central venous access; ACR: Appropriateness Criteria on intensive care unit patients
- <sub>`radiol-113`, checked by an AI acting as a specialist</sub>

**What to test for when chest CT shows clusters of tiny branching spots?**

- *When:* Diagnose · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Isolate and send sputum for tuberculosis / Three sputum samples for other mycobacteria / Treat as common infection and rescan / Swallow and aspiration check
- *It depends on:* cough and weight loss, tuberculosis exposure, widened airways, swallowing trouble or reflux, days or months of symptoms, weak immunity
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: tuberculosis testing and diagnosis; ATS/IDSA: nontuberculous mycobacterial lung disease
- <sub>`radiol-114`, checked by an AI acting as a specialist</sub>

**Which cause to act on first when CT shows new hazy shadows through both lungs?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Treat fluid overload and re-image / Start infection cover and send tests / Bronchoscopy for bleeding or rare infection / Stop the suspect drug and discuss steroids
- *It depends on:* oxygen need and speed of onset, heart failure signs, falling hemoglobin or blood in sputum, weak immunity, new drug or cancer immunotherapy, fever
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: Appropriateness Criteria on diffuse lung disease
- *Documents:* [ACR Appropriateness Criteria® Diffuse Lung Disease: 2026 Update](https://doi.org/10.1016/j.jacr.2026.07.004) (2026)
- <sub>`radiol-115`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Childhood imaging</b> (10)</summary>

**Order a full skeletal survey or targeted X-rays for suspected abuse in a child over 2?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Targeted X-rays of painful areas / Full skeletal survey / Skeletal survey plus head CT / Child abuse team review first
- *It depends on:* exact age, ability to speak and show pain, developmental delay, type of injury seen, bruise pattern, nerve or brain signs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: Appropriateness Criteria on suspected physical abuse in a child; AAP: child physical abuse
- *Documents:* [ACR Appropriateness Criteria® Suspected Physical Abuse-Child: Update 2025](https://doi.org/10.1016/j.jacr.2026.02.017) (2026)
- <sub>`radiol-116`, checked by an AI acting as a specialist</sub>

**Stage a child's neuroblastoma with an MIBG scan or a PET scan?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* MIBG scan with 3D images / FDG PET when the tumor does not take up MIBG / Receptor PET / MIBG PET where available
- *It depends on:* uptake on earlier MIBG scan, tumor stage and risk, thyroid blocking given, interfering drugs, sedation need, MIBG treatment planned
- *AI:* ● recommends. Today: early research
- *Guidance to check:* COG: neuroblastoma imaging; SNMMI: MIBG scanning
- <sub>`radiol-117`, checked by an AI acting as a specialist</sub>

**Use head CT or fast MRI to look for brain injury in an infant with suspected abuse?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Head CT now / Fast MRI without sedation when well / Head CT now then full MRI in days
- *It depends on:* alertness and vital signs, head swelling or bruising, seizures, MRI open now, need for sedation, time since injury
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: Appropriateness Criteria on suspected physical abuse in a child; AAP: abusive head trauma
- *Documents:* [ACR Appropriateness Criteria® Suspected Physical Abuse-Child: Update 2025](https://doi.org/10.1016/j.jacr.2026.02.017) (2026)
- <sub>`radiol-118`, checked by an AI acting as a specialist</sub>

**Which bladder study to look for urine reflux in a child: X-ray, nuclear or bubble ultrasound?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* X-ray bladder study / Bubble contrast ultrasound / Nuclear bladder study / No study now
- *It depends on:* sex and age, first study or follow-up, suspected outlet blockage, radiation concern, bubble agent skill on site, bladder emptying problem
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: Appropriateness Criteria on urinary tract infection in a child; AUA: vesicoureteral reflux in children
- <sub>`radiol-119`, checked by an AI acting as a specialist</sub>

**Is a round disc in a child's food pipe on X-ray a coin or a button battery?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Treat as a battery and call the removal team now / Repeat magnified front and side views at once / Report as a coin after both views agree
- *It depends on:* double ring or step edge, hours since swallowing, object missing at home, drooling or blood, magnified and side views, disc size
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NASPGHAN: ingested foreign bodies in children; National Capital Poison Center: button battery ingestion
- *Documents:* [Battery Ingestion Triage and Treatment Guideline](https://www.poison.org:443/battery/guideline) (2018)
- <sub>`radiol-120`, checked by an AI acting as a specialist</sub>

**Is bone age on a hand X-ray of a child 2 or over far enough off to need a hormone work-up?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Refer to endocrinology / Repeat in a year / No follow-up
- *It depends on:* calendar age, bone age, height and growth rate, puberty stage, parents' heights, steroid use
- *AI:* ● recommends. Today: authorized product, such as BoneXpert
- *Guidance to check:* Pediatric Endocrine Society: short stature and growth failure in children
- <sub>`radiol-011`, checked by an AI acting as a specialist</sub>

**Is the bowel turn on an upper GI study abnormal enough to operate on a vomiting infant?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Surgeon now / Repeat or delayed film / Ultrasound of the bowel vessels / Contrast enema to find the cecum
- *It depends on:* green vomit, position of the bowel turn on two views, corkscrew or blocked look, gas-filled bowel pushing it, ultrasound of the vessels, belly tenderness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: Appropriateness Criteria on vomiting in infants; APSA: malrotation
- *Documents:* [ACR Appropriateness Criteria® Vomiting in Infants](https://doi.org/10.1016/j.jacr.2020.09.002) (2020)
- <sub>`radiol-121`, checked by an AI acting as a specialist</sub>

**Try the air enema again when a child's telescoped bowel does not reduce at first?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Repeat attempt after a wait / Surgery now / Transfer to children's hospital
- *It depends on:* bowel movement on first try, hours of symptoms, vital signs, belly tenderness, free air, surgeon on site
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR/SPR: contrast enema in children
- <sub>`radiol-012`, checked by an AI acting as a specialist</sub>

**Sedate a young child for MRI, or try feed-and-wrap, distraction or a fast scan?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Feed-and-wrap or sleep scan / Child life coaching and video / Fast sequences without sedation / Sedation or anesthesia
- *It depends on:* age and weight, scan length, airway or breathing problems, preterm birth, urgency, child life and anesthesia support
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: sedation of children for procedures
- *Documents:* [Guidelines for Monitoring and Management of Pediatric Patients Before, During, and After…](https://doi.org/10.1542/peds.2019-1000) (2019)
- <sub>`radiol-122`, checked by an AI acting as a specialist</sub>

**Check thyroid function after a child under 3 has had iodinated contrast?**

- *When:* Hand over and follow up · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Thyroid blood test within three weeks / Test only high-risk infants / No test, parent advice only
- *It depends on:* age and preterm birth, contrast amount and route, repeat doses, heart disease or intensive care, thyroid disease in mother or child, feeding or growth change
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: iodinated contrast labels; ACR: Manual on Contrast Media
- *Documents:* [ACR Manual on Contrast Media](https://ACR.org/-/media/ACR/Files/Clinical-Resources/Contrast_Media.pdf) (2025)
- <sub>`radiol-123`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Choosing contrast</b> (5)</summary>

**Which gadolinium agent suits a patient who will need many MRI scans over the years?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Standard macrocyclic agent / Newer reduced-gadolinium agent / Liver-specific agent / No contrast this time
- *It depends on:* age, organ being imaged, expected number of scans, eGFR, past reaction, need for liver-specific uptake
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: Manual on Contrast Media; FDA: gadoquatrane label
- *Documents:* [Ambelvist (gadoquatrane) prescribing information](https://www.accessdata.fda.gov/drugsatfda_docs/label/2026/219627Orig1s000lbl.pdf) (2026)
- <sub>`radiol-013`, checked by an AI acting as a specialist</sub>

**Which scans still get iodinated contrast when supply runs short?**

- *When:* Choose tests · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Full contrast for emergencies with no other test / Lower dose with changed scanner settings / Scan without contrast, MRI or ultrasound / Postpone routine scans
- *It depends on:* danger of the suspected illness, would a scan without contrast answer, MRI or ultrasound open, stock and resupply date, dose by weight, can the scan wait
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: contrast media shortage
- <sub>`radiol-254`, draft</sub>

**Give oral contrast before a belly CT, or IV contrast alone?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* IV contrast alone / Water-soluble oral or rectal contrast / Water-like oral contrast for small bowel detail
- *It depends on:* suspected leak or fistula, recent bowel surgery, very thin build, blockage or vomiting, hours the scan can wait, small bowel disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: Manual on Contrast Media
- *Documents:* [ACR Manual on Contrast Media](https://ACR.org/-/media/ACR/Files/Clinical-Resources/Contrast_Media.pdf) (2025)
- <sub>`radiol-124`, checked by an AI acting as a specialist</sub>

**Power inject CT contrast through a central line or port, or place an arm vein line?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Arm vein line / Power-rated central line at its limit / Slower injection with changed scan timing / Other scan
- *It depends on:* power rating on the device, tip position, line age and blood return, flow rate the scan needs, arm veins, infection risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: Manual on Contrast Media
- *Documents:* [ACR Manual on Contrast Media](https://ACR.org/-/media/ACR/Files/Clinical-Resources/Contrast_Media.pdf) (2025)
- <sub>`radiol-125`, checked by an AI acting as a specialist</sub>

**Which swallow contrast, barium or water-based, when a leak or choking is possible?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Water-based first then barium / Thin barium / Low-osmolar contrast / CT with swallowed contrast
- *It depends on:* leak suspected, risk of breathing it in, recent surgery, allergy to contrast, CT available
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: esophagram and oral contrast
- <sub>`radiol-283`, draft</sub>

</details>

<details>
<summary><b>Choosing the scan</b> (4)</summary>

**Approve, change or decline a scan request that does not fit the clinical question?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Approve as asked / Switch to a better scan / Decline and phone the requester
- *It depends on:* symptoms and working diagnosis, prior imaging, radiation exposure, pregnancy, kidney function, urgency
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACR: Appropriateness Criteria
- <sub>`radiol-014`, checked by an AI acting as a specialist</sub>

**Repeat a scan done at another hospital, or work from the outside images?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Read the outside images / Add only the missing series / Repeat the full scan
- *It depends on:* time since the scan, change in condition, image quality and phases, images received or report only, radiation and contrast, surgery planned today
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`radiol-126`, checked by an AI acting as a specialist</sub>

**Does this scan request meet the insurer's rules, or should a clinician appeal?**

- *When:* Choose tests · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Submit as written / Add missing notes / Change the scan / Ask for a peer-to-peer call
- *It depends on:* diagnosis on the order, tests already done, symptoms and exam in the notes, urgency, plan policy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CMS: coverage of imaging services; ACR: prior authorization
- <sub>`radiol-294`, draft</sub>

**Use MRI in place of CT for a young adult who needs years of repeat belly scans?**

- *When:* Monitor · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* MRI without ionizing radiation / Low-dose CT / CT and MRI in turn / Fewer scans with blood tests between
- *It depends on:* age, number of scans still planned, lung views also needed, MRI access and scan length, kidney function, size of lesion that must be seen
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: Appropriateness Criteria
- <sub>`radiol-259`, draft</sub>

</details>

<details>
<summary><b>Contrast and kidneys</b> (5)</summary>

**Give gadolinium to a patient on dialysis or with very low eGFR?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Give a lowest-risk group agent / Unenhanced MRI / Different test
- *It depends on:* eGFR and trend, acute kidney injury, dialysis timing, agent safety group, need for contrast, past gadolinium exposure
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR/NKF: gadolinium in kidney disease; FDA: gadolinium contrast labels
- *Documents:* [Use of Intravenous Gadolinium-based Contrast Media in Patients with Kidney Disease: Consensus…](https://doi.org/10.1148/radiol.2020202903) (2021)
- <sub>`radiol-016`, checked by an AI acting as a specialist</sub>

**Give iodinated contrast to a patient with very low eGFR or acute kidney injury?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Give contrast because the benefit is greater / Give with IV fluid protection / Unenhanced or different scan
- *It depends on:* eGFR and trend, acute injury, dialysis status, danger of the suspected illness, heart failure, other scan options
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR/NKF: IV iodinated contrast in kidney disease
- *Documents:* [Use of Intravenous Iodinated Contrast Media in Patients with Kidney Disease: Consensus…](https://doi.org/10.1148/radiol.2019192094) (2020)
- <sub>`radiol-015`, checked by an AI acting as a specialist</sub>

**Give saline before iodinated contrast when eGFR is 30 to 44 and stable?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No extra fluid / IV saline before and after / Oral fluids and stop kidney-harming drugs / Scan without contrast
- *It depends on:* eGFR trend, vein or artery injection, diabetes or low fluid intake, heart failure, other kidney-harming drugs, repeat contrast planned
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR/NKF: IV iodinated contrast in kidney disease
- *Documents:* [Use of Intravenous Iodinated Contrast Media in Patients with Kidney Disease: Consensus…](https://doi.org/10.1148/radiol.2019192094) (2020)
- <sub>`radiol-127`, checked by an AI acting as a specialist</sub>

**Hold metformin around a scan with iodinated contrast?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue metformin / Hold and restart once kidney tests are stable / Scan without contrast
- *It depends on:* eGFR, acute kidney injury, vein or artery injection, liver disease or alcohol use, infection or low oxygen, chance to recheck kidney tests
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: Manual on Contrast Media; FDA: metformin label
- *Documents:* [ACR Manual on Contrast Media](https://ACR.org/-/media/ACR/Files/Clinical-Resources/Contrast_Media.pdf) (2025)
- <sub>`radiol-128`, checked by an AI acting as a specialist</sub>

**Bring dialysis forward after contrast, or keep the usual schedule?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Keep the usual schedule / Dialysis soon after a gadolinium scan when a session is easy to move / Extra session for fluid overload only
- *It depends on:* contrast type and gadolinium group, urine output left, fluid overload, potassium, next session date, access type
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR/NKF: gadolinium in kidney disease; ACR: Manual on Contrast Media
- *Documents:* [Use of Intravenous Gadolinium-based Contrast Media in Patients with Kidney Disease: Consensus…](https://doi.org/10.1148/radiol.2020202903) (2021)
- <sub>`radiol-129`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Contrast leak</b> (2)</summary>

**Finish the scan after contrast has leaked into the arm, or stop?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* New line in the other arm and repeat contrast / Read the images obtained / Rebook or use another scan
- *It depends on:* amount leaked, amount that reached the bloodstream, images already obtained, urgency, vein access in the other arm, eGFR
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: Manual on Contrast Media
- *Documents:* [ACR Manual on Contrast Media](https://ACR.org/-/media/ACR/Files/Clinical-Resources/Contrast_Media.pdf) (2025)
- <sub>`radiol-130`, checked by an AI acting as a specialist</sub>

**Get a surgeon to see an arm swollen by leaked contrast, or watch it?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Elevate and recheck on site / Urgent surgical review / Home with return advice
- *It depends on:* pain, finger movement and sensation, pulse and capillary refill, skin blistering, volume leaked, swelling trend
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: Manual on Contrast Media
- *Documents:* [ACR Manual on Contrast Media](https://ACR.org/-/media/ACR/Files/Clinical-Resources/Contrast_Media.pdf) (2025)
- <sub>`radiol-017`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Contrast reaction</b> (7)</summary>

**Change the contrast plan because of a shellfish or iodine allergy label?**

- *When:* Triage · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Give contrast as usual and correct the record / Treat as a true contrast reaction and switch agent / Delay for allergy history when the scan can wait
- *It depends on:* what the label really describes, past injected contrast and outcome, reaction signs, skin cleanser reaction, wheeze today
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR/AAAAI: hypersensitivity to iodinated contrast
- *Documents:* [Navigating Contrast Media Hypersensitivity: Insights From the 2025 ACR-AAAAI Consensus and the…](https://doi.org/10.3348/kjr.2025.1000) (2025)
- <sub>`radiol-131`, checked by an AI acting as a specialist</sub>

**Give contrast again after a rash that started hours or days after the last dose?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Different agent with skin watch / Allergy or skin testing first / Scan without contrast / Avoid the whole drug group after a severe skin reaction
- *It depends on:* blisters or mouth sores, fever and organ involvement, delay before onset, agent used, other new drugs, value of contrast now
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR/AAAAI: hypersensitivity to iodinated contrast; ACR: Manual on Contrast Media
- *Documents:* [Navigating Contrast Media Hypersensitivity: Insights From the 2025 ACR-AAAAI Consensus and the…](https://doi.org/10.3348/kjr.2025.1000) (2025)
- <sub>`radiol-132`, checked by an AI acting as a specialist</sub>

**Give contrast again to someone who reacted to it before?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Switch to a different contrast agent / Switch agent plus premedication / Scan without contrast or by another method / Allergy testing first after a severe reaction
- *It depends on:* severity of past reaction, true allergy or simple faint or nausea, agent used then, urgency of today's scan, whether another scan can answer
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR/AAAAI: hypersensitivity to iodinated contrast; ACR: Manual on Contrast Media
- *Documents:* [Navigating Contrast Media Hypersensitivity: Insights From the 2025 ACR-AAAAI Consensus and the…](https://doi.org/10.3348/kjr.2025.1000) (2025)
- *Also faced in:* [Allergy and immunology](allergy-and-immunology.md)
- <sub>`radiol-018`, checked by an AI acting as a specialist</sub>

**Give iodinated contrast to a patient with an overactive thyroid or thyroid cancer?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Give contrast and warn of symptoms / Give with endocrinology plan and thyroid drug cover / Scan without contrast or MRI / Postpone until radioiodine is done
- *It depends on:* thyroid blood tests, symptoms and heart rhythm, nodular goiter, radioiodine planned soon, urgency, other scan options
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: Manual on Contrast Media; ATA: hyperthyroidism
- *Documents:* [ACR Manual on Contrast Media](https://ACR.org/-/media/ACR/Files/Clinical-Resources/Contrast_Media.pdf) (2025); [2016 American Thyroid Association Guidelines for Diagnosis and Management of Hyperthyroidism…](https://doi.org/10.1089/thy.2016.0229) (2016)
- <sub>`radiol-133`, checked by an AI acting as a specialist</sub>

**Delay an urgent CT for fast steroid cover after a past contrast reaction?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Scan now with a different agent and team ready / Give fast IV steroids then scan with a different agent / Scan now without contrast / MRI or ultrasound now
- *It depends on:* severity of past reaction, agent used then, hours the diagnosis can wait, different agent on hand, asthma active now, resuscitation team nearby
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR/AAAAI: hypersensitivity to iodinated contrast; ACR: Manual on Contrast Media
- *Documents:* [Navigating Contrast Media Hypersensitivity: Insights From the 2025 ACR-AAAAI Consensus and the…](https://doi.org/10.3348/kjr.2025.1000) (2025)
- <sub>`radiol-134`, checked by an AI acting as a specialist</sub>

**Give epinephrine now for hives, wheeze or faintness just after contrast?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Epinephrine now and call the emergency team / Oxygen and fluids for a fainting reaction / Antihistamine and close watch for skin signs only / Inhaled bronchodilator for mild wheeze alone
- *It depends on:* blood pressure, heart rate, wheeze or throat swelling, spread of rash, beta-blocker use, speed of change
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: Manual on Contrast Media
- *Documents:* [ACR Manual on Contrast Media](https://ACR.org/-/media/ACR/Files/Clinical-Resources/Contrast_Media.pdf) (2025)
- <sub>`radiol-019`, checked by an AI acting as a specialist</sub>

**Send home, observe or admit after a contrast reaction has settled?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home after observation with written agent name / Emergency department for hours of watch / Admit overnight
- *It depends on:* epinephrine given and number of doses, blood pressure and breathing now, asthma, beta blocker use, distance from care, adult at home
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: Manual on Contrast Media; AAAAI/ACAAI: anaphylaxis
- *Documents:* [ACR Manual on Contrast Media](https://ACR.org/-/media/ACR/Files/Clinical-Resources/Contrast_Media.pdf) (2025)
- <sub>`radiol-135`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Coronary CT preparation</b> (1)</summary>

**Give a heart-slowing drug before this coronary CT, or scan at the current heart rate?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Scan at the current rate / Give a beta blocker and recheck / Use another rate-slowing drug / Choose a different heart test
- *It depends on:* heart rate and rhythm, asthma or heart block, blood pressure, scanner speed, heart failure
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SCCT: coronary CT angiography acquisition
- <sub>`radiol-277`, draft</sub>

</details>

<details>
<summary><b>Dialysis access</b> (6)</summary>

**Clear a clotted dialysis access tonight, or place a temporary catheter first?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Clear the clot within a day / Temporary catheter then clear the clot / Surgical revision
- *It depends on:* potassium and fluid overload, hours since last dialysis, access age and type, infection signs, right-to-left heart shunt, team availability
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NKF: vascular access; SIR: dialysis access interventions
- *Documents:* [KDOQI Clinical Practice Guideline for Vascular Access: 2019 Update](https://doi.org/10.1053/j.ajkd.2019.12.001) (2020)
- <sub>`radiol-057`, checked by an AI acting as a specialist</sub>

**Make a dialysis fistula by catheter or by open surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Open surgery / Catheter-made fistula / Graft / Peritoneal dialysis instead
- *It depends on:* vein and artery size on mapping, connecting vein in the forearm, arm side, weeks until dialysis, body size, expertise
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SIR: percutaneous arteriovenous fistulas; NKF: vascular access
- *Documents:* [A Society of Interventional Radiology Practice Guidance Document on Percutaneous Arteriovenous…](https://www.jvir.org/article/S1051-0443%2825%2900539-1/fulltext) (2025)
- <sub>`radiol-136`, checked by an AI acting as a specialist</sub>

**Treat a narrowed chest vein on the dialysis fistula side when swelling is mild?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Leave alone and watch / Balloon the vein / Covered stent / Reduce or close the fistula
- *It depends on:* arm or face swelling, dialysis flow and bleeding time, pacemaker leads or catheter, earlier balloon treatments, other access sites
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NKF: vascular access
- *Documents:* [KDOQI Clinical Practice Guideline for Vascular Access: 2019 Update](https://doi.org/10.1053/j.ajkd.2019.12.001) (2020)
- <sub>`radiol-137`, checked by an AI acting as a specialist</sub>

**Treat a narrowed dialysis fistula with plain balloon, drug-coated balloon or stent graft?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Plain balloon / Drug-coated balloon / Stent graft / Surgical revision
- *It depends on:* site of narrowing, months since last treatment, fistula or graft, flow and clinical signs, recoil after ballooning, access sites left
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NKF: vascular access; SIR: dialysis access interventions
- *Documents:* [KDOQI Clinical Practice Guideline for Vascular Access: 2019 Update](https://doi.org/10.1053/j.ajkd.2019.12.001) (2020)
- <sub>`radiol-056`, checked by an AI acting as a specialist</sub>

**Balloon a fistula narrowing found on a routine scan when dialysis runs well?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch by exam and dialysis data / Repeat flow test soon / Balloon the narrowing
- *It depends on:* dialysis dose and pressures, flow trend, bleeding time, exam of pulse and thrill, past clotting, narrowing severity
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NKF: vascular access
- *Documents:* [KDOQI Clinical Practice Guideline for Vascular Access: 2019 Update](https://doi.org/10.1053/j.ajkd.2019.12.001) (2020)
- <sub>`radiol-138`, checked by an AI acting as a specialist</sub>

**Balloon a new dialysis fistula that is not maturing, or give it more time?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Wait and re-scan / Balloon the narrowing / Surgical revision / Plan a new access
- *It depends on:* weeks since creation, vein diameter and depth, flow on ultrasound, narrowing near the join, side branches, catheter in place
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NKF: vascular access; SIR: dialysis access interventions
- *Documents:* [KDOQI Clinical Practice Guideline for Vascular Access: 2019 Update](https://doi.org/10.1053/j.ajkd.2019.12.001) (2020)
- <sub>`radiol-058`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Emergency bleeding embolization</b> (4)</summary>

**Embolize a large muscle or belly-wall bleed in a person on a blood thinner?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Reverse the drug and watch closely / Reverse the drug and embolize / Surgical release for nerve or pressure damage
- *It depends on:* blood pressure, hemoglobin fall, active leak on CT, nerve weakness, kidney function, reason for the drug
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SIR: transcatheter embolization; ACC: bleeding on oral anticoagulants
- *Documents:* [Society of Interventional Radiology Quality Improvement Standards for Percutaneous…](https://doi.org/10.1016/j.jvir.2020.10.022) (2021)
- <sub>`radiol-139`, checked by an AI acting as a specialist</sub>

**Block the main spleen artery or only the bleeding branch after a spleen injury?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Main artery / Bleeding branches only / Both / Stop and go to surgery
- *It depends on:* injury grade, leak or false aneurysm on CT, one or many bleeding points, blood pressure, artery shape, age
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SIR: endovascular intervention for trauma
- <sub>`radiol-140`, checked by an AI acting as a specialist</sub>

**Go on with bronchial artery embolization when a spinal cord artery is seen?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Advance past the branch and embolize / Embolize other feeding arteries only / Stop and plan surgery or bronchoscopy
- *It depends on:* spinal artery on angiogram, catheter position beyond it, bleeding rate, lung function for surgery, other feeding arteries
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SIR: transcatheter embolization
- *Documents:* [Society of Interventional Radiology Quality Improvement Standards for Percutaneous…](https://doi.org/10.1016/j.jvir.2020.10.022) (2021)
- <sub>`radiol-141`, checked by an AI acting as a specialist</sub>

**What next when the angiogram shows no leak but the patient is still bleeding?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Embolize the likely artery without a visible leak / Repeat angiogram or CT during bleeding / Provoke bleeding with a drug, team ready / Surgery or repeat endoscopy
- *It depends on:* blood pressure, CT or endoscopy site, clip or marker in view, bleeding artery territory, clotting, bowel at risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: Appropriateness Criteria on lower gastrointestinal bleeding
- *Documents:* [ACR Appropriateness Criteria® Radiologic Management of Lower Gastrointestinal Tract Bleeding:…](https://doi.org/10.1016/j.jacr.2021.02.018) (2021)
- <sub>`radiol-142`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Feeding tube position</b> (2)</summary>

**Clear this feeding tube for use, or is it in the airway?**

- *When:* Diagnose · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Clear for use / Remove and replace / Repeat X-ray centered lower
- *It depends on:* tip position, path relative to the airway, whole tube visible, coughing, recent repositioning
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: Appropriateness Criteria on intensive care unit patients
- <sub>`radiol-020`, checked by an AI acting as a specialist</sub>

**Restart feeds or repeat the X-ray when a feeding tube may have moved?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Hold feeds and repeat X-ray / Restart when the mark and checks are unchanged / Remove and place a new tube
- *It depends on:* mark at the nose, vomiting or coughing fit, oxygen drop, tube aspirate, earlier tip position, stomach or small bowel target
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASPEN: enteral nutrition safe practices
- *Documents:* [ASPEN Safe Practices for Enteral Nutrition Therapy (Formula: see text)](https://doi.org/10.1177/0148607116673053) (2017)
- <sub>`radiol-143`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Finding seen at the console</b> (2)</summary>

**Get the radiologist to look before this patient leaves the scanner?**

- *When:* Diagnose · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Let the patient go and read in turn / Hold the patient for a quick look / Call the emergency team
- *It depends on:* what the technologist saw, symptoms, contrast still possible, outpatient or inpatient, radiologist nearby
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: communication of imaging findings; ASRT: communicating critical observations
- <sub>`radiol-287`, draft</sub>

**Send an outpatient with an urgent scan finding home, to the clinic or to the emergency department?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Emergency department now / Same-day clinic visit / Home with a booked call
- *It depends on:* nature of the finding, symptoms and vital signs, clinician reached, ability to drive, treatment needed today
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: communication of imaging findings
- <sub>`radiol-288`, draft</sub>

</details>

<details>
<summary><b>Fluoroscopy skin injury</b> (3)</summary>

**Biopsy a sore on the back that appears weeks after a long fluoroscopy procedure?**

- *When:* Diagnose · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Treat as radiation injury without biopsy and refer / Biopsy when cancer is still possible / Usual wound care and recheck
- *It depends on:* dose record, shape and site against the beam, weeks since procedure, infection signs, skin cancer history
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: fluoroscopy skin injury; NCRP: fluoroscopically guided interventions
- <sub>`radiol-144`, checked by an AI acting as a specialist</sub>

**Stop or stage a long X-ray guided procedure once skin dose passes the alert level?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Go on with new beam angle and lower settings / Stop and finish another day / Hand over to a second operator / Change to surgery or ultrasound guidance
- *It depends on:* dose so far, same skin area in the beam, what is left to do, harm of stopping now, recent procedures on the same skin, body size
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SIR: patient radiation dose management; NCRP: fluoroscopically guided interventions
- <sub>`radiol-257`, draft</sub>

**Book a skin check after a long X-ray guided procedure?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No special follow-up / Phone check in weeks / Skin exam in clinic / Specialist wound referral
- *It depends on:* estimated skin dose, same skin area treated before, body size, beam angles, connective tissue disease, radiation history
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SIR: patient radiation dose management; NCRP: fluoroscopically guided interventions
- <sub>`radiol-021`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Head, neck and spine imaging</b> (7)</summary>

**Start with temporal bone CT or inner ear MRI for hearing loss, discharge or pulsing tinnitus?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* CT of the temporal bone / MRI of the inner ear canals / Both before surgery / Vessel imaging for pulsing tinnitus
- *It depends on:* type of hearing loss on audiogram, sudden onset, one or both sides, ear drum findings, past ear surgery, implant planned
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: Appropriateness Criteria on hearing loss and vertigo; ACR: Appropriateness Criteria on tinnitus
- *Documents:* [ACR Appropriateness Criteria® Hearing Loss and/or Vertigo](https://doi.org/10.1016/j.jacr.2018.09.020) (2018)
- <sub>`radiol-145`, checked by an AI acting as a specialist</sub>

**Which scan, if any, for vision loss in an adult when the eye exam does not explain it?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* MRI of the orbits and brain with contrast / CT of the orbits for injury / Artery imaging of head and neck / Back to ophthalmology before any scan
- *It depends on:* one or both eyes, field pattern, speed of onset, pain on eye movement, injury, scalp pain or age over 50
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: Appropriateness Criteria on vision loss
- *Documents:* [ACR Appropriateness Criteria® Vision Loss](https://doi.org/10.1016/j.jacr.2025.08.030) (2025)
- <sub>`radiol-146`, checked by an AI acting as a specialist</sub>

**Is a collapsed vertebra on a scan from weak bone or from cancer?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Add contrast or diffusion MRI / Biopsy / Repeat MRI in two to three months / Treat as osteoporotic
- *It depends on:* known cancer, marrow signal and pedicle change, soft tissue mass, number of levels, injury and steroid use, blood count and protein tests
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: Appropriateness Criteria on vertebral compression fractures; NASS: neoplastic vertebral fractures
- *Documents:* [ACR Appropriateness Criteria® Management of Vertebral Compression Fractures: 2022 Update](https://doi.org/10.1016/j.jacr.2023.02.015) (2023)
- <sub>`radiol-147`, checked by an AI acting as a specialist</sub>

**Is a neck lymph node on CT suspicious enough to sample when no primary tumor is seen?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Needle sample under ultrasound / PET scan and throat exam / Short-interval ultrasound / No follow-up
- *It depends on:* size and shape, dead center or cystic look, site, age and smoking, papillomavirus risk, recent infection or tuberculosis exposure
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: Appropriateness Criteria on neck mass and adenopathy; AAO-HNS: neck mass in adults
- *Documents:* [ACR Appropriateness Criteria® Neck Mass-Adenopathy](https://doi.org/10.1016/j.jacr.2019.02.025) (2019)
- <sub>`radiol-148`, checked by an AI acting as a specialist</sub>

**Is disc and bone change on a spine MRI infection or only wear?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Add contrast MRI / PET scan or repeat MRI in weeks / Blood cultures then disc biopsy / Report as wear with no follow-up
- *It depends on:* disc fluid signal, bone edge loss, fever and blood markers, dialysis or drug injection, recent spine procedure, bacteria in blood
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: Appropriateness Criteria on suspected spine infection; IDSA: native vertebral osteomyelitis
- *Documents:* [ACR Appropriateness Criteria® Suspected Spine Infection](https://doi.org/10.1016/j.jacr.2021.09.001) (2021)
- <sub>`radiol-149`, checked by an AI acting as a specialist</sub>

**Is narrowing of a neck artery on CT angiography after injury real or an artifact?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Repeat CT angiography in days / MRI with wall views / Catheter angiogram / Report as injury and call the trauma team now
- *It depends on:* motion, metal or pulsation artifact, vessel irregularity or flap, neck or skull base fracture, stroke signs, bleeding elsewhere
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* EAST: blunt cerebrovascular injury
- *Documents:* [Evaluation and management of blunt cerebrovascular injury: A practice management guideline…](https://doi.org/10.1097/ta.0000000000002668) (2020)
- <sub>`radiol-150`, checked by an AI acting as a specialist</sub>

**Which next step for a doubtful spot on a routine scan after head and neck cancer treatment?**

- *When:* Diagnose · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Continue routine scans / Look directly at the lining / Early repeat scan or PET / Biopsy
- *It depends on:* surface or deep site, uptake on PET, weeks since radiation, change from earlier scans, voice or pain symptoms, treatment still possible
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACR: NI-RADS
- *Documents:* [NI-RADS in posttreatment head and neck cancer surveillance: a framework for standardized…](https://doi.org/10.1186/s40644-026-00989-y) (2026)
- <sub>`radiol-151`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Heart and vessel scans</b> (7)</summary>

**Scan for living heart muscle before bypass or stents in a weak heart?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Heart MRI / PET scan / Stress echocardiogram / Decide on symptoms and anatomy without this test
- *It depends on:* angina, ejection fraction, artery anatomy, wall thinning, surgical risk, kidney function and implanted device
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: coronary artery revascularization; ACC/AHA: heart failure
- <sub>`radiol-152`, checked by an AI acting as a specialist</sub>

**Which scan for suspected inflammation of the large arteries?**

- *When:* Choose tests · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* CT or MRI angiogram of the aorta and branches / PET with angiogram / Ultrasound of temple and armpit arteries / Treat at once and scan within days
- *It depends on:* age, days on steroids, headache or vision symptoms, arm pain or pulse loss, kidney function, pregnancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: aortic disease; ACR (rheumatology): giant cell and Takayasu arteritis
- *Documents:* [2022 ACC/AHA Guideline for the Diagnosis and Management of Aortic Disease: A Report of the…](https://doi.org/10.1161/cir.0000000000001106) (2022)
- <sub>`radiol-153`, checked by an AI acting as a specialist</sub>

**Add software plaque measurement to a coronary CT, or grade the plaque by eye?**

- *When:* Diagnose · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Grade by eye only / Add software measurement when it would change prevention / Repeat plaque scan later to judge treatment
- *It depends on:* narrowing and plaque seen, symptoms, current statin and cholesterol, image quality, same scanner for later comparison, cost to patient
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACC: quantitative coronary plaque analysis; SCCT/ACC/ACR: coronary artery disease reporting
- *Documents:* [CAD-RADS™ 2.0 - 2022 Coronary Artery Disease-Reporting and Data System: An Expert Consensus…](https://doi.org/10.1016/j.jcct.2022.07.002) (2022); [Quantitative Coronary Plaque Analysis in Clinical Practice: 2025 ACC Scientific Statement](https://www.acc.org/guidelines/guidelines/2025/12/17/15/14/quantitative-coronary-plaque-analysis-in-clinical-practice) (2025)
- <sub>`radiol-154`, checked by an AI acting as a specialist</sub>

**Call the surgeon tonight for a bright crescent in the aortic wall, or watch on medicines?**

- *When:* Diagnose · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Call surgeon now / Pressure control in intensive care with early repeat scan / Unenhanced CT or MRI when old clot is possible
- *It depends on:* ascending or descending aorta, thickness and aortic width, ulcer or leak, fluid around the heart, ongoing pain, brightness before contrast
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: aortic disease
- *Documents:* [2022 ACC/AHA Guideline for the Diagnosis and Management of Aortic Disease: A Report of the…](https://doi.org/10.1161/cir.0000000000001106) (2022)
- <sub>`radiol-155`, checked by an AI acting as a specialist</sub>

**Repeat an aorta CT with heartbeat timing when the root looks torn or widened?**

- *When:* Diagnose · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat with heartbeat timing now / Echo through the gullet / Call the surgeon now without another scan / Accept as motion when pain is absent
- *It depends on:* blurred double wall at the root, pain pattern, blood pressure and arm difference, fluid around the heart, stability, echo team on site
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: aortic disease
- *Documents:* [2022 ACC/AHA Guideline for the Diagnosis and Management of Aortic Disease: A Report of the…](https://doi.org/10.1161/cir.0000000000001106) (2022)
- <sub>`radiol-156`, checked by an AI acting as a specialist</sub>

**What next when part of a coronary CT cannot be read because of calcium or motion?**

- *When:* Diagnose · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Repeat the CT with better rate control / Stress imaging / Catheter angiography / Treat risk factors and stop testing when symptoms are unlikely cardiac
- *It depends on:* which artery and how central, chest pain pattern, heart rate at scan, other narrowings seen, earlier stress test, kidney function
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SCCT/ACC/ACR: coronary artery disease reporting; AHA/ACC: chest pain
- *Documents:* [CAD-RADS™ 2.0 - 2022 Coronary Artery Disease-Reporting and Data System: An Expert Consensus…](https://doi.org/10.1016/j.jcct.2022.07.002) (2022)
- <sub>`radiol-157`, checked by an AI acting as a specialist</sub>

**Which work-up does this scar pattern on heart MRI call for?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Coronary imaging / Treat as heart muscle inflammation and repeat MRI / Amyloid or sarcoid tests / Gene test and rhythm review
- *It depends on:* scar on inner wall, mid-wall or outer wall, matches one artery territory, swelling signal, wall thickness, troponin and symptoms, family history of sudden death
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SCMR: heart MRI interpretation; ACC: myocarditis
- <sub>`radiol-158`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Image-guided biopsy</b> (4)</summary>

**Repeat a needle biopsy that found no cancer when the scan still looks suspicious?**

- *When:* Diagnose · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat with larger cores or another target / Surgical biopsy / Early repeat scan / Accept a specific benign diagnosis
- *It depends on:* scan suspicion, needle position on images, sample size and dead tissue, specific benign diagnosis, growth, risk of repeat
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR/SIR: image-guided percutaneous needle biopsy
- <sub>`radiol-159`, checked by an AI acting as a specialist</sub>

**Is bleeding likely enough to take a liver biopsy through the neck vein, not the skin?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Through the skin / Through the neck vein / Drain ascites or correct clotting first / Blood and stiffness tests instead
- *It depends on:* platelet count and INR, ascites, kidney failure, blood thinner or antiplatelet drug, one lesion or whole-liver disease, pressure reading needed
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AASLD: liver biopsy; SIR: periprocedural bleeding and thrombotic risk
- *Documents:* [Society of Interventional Radiology Consensus Guidelines for the Periprocedural Management of…](https://doi.org/10.1016/j.jvir.2019.04.017) (2019)
- <sub>`radiol-244`, draft</sub>

**Scan, embolize or watch when pain or falling blood count follows a liver or kidney biopsy?**

- *When:* Monitor · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Bed rest and repeat blood count / CT angiogram now / Angiogram and embolization now / Surgery if embolization is not available
- *It depends on:* blood pressure and pulse, hemoglobin fall, pain or blood in urine, clotting, anticoagulant use, hours since biopsy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SIR: percutaneous needle biopsy quality improvement
- <sub>`radiol-160`, checked by an AI acting as a specialist</sub>

**Send home the same day after a liver or kidney biopsy, or keep overnight?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home after hours of observation with return advice / Repeat blood count or ultrasound then decide / Keep overnight
- *It depends on:* blood pressure and kidney function, platelets and INR, bleeding on the post-biopsy scan, pain or blood in urine, adult at home, distance from hospital
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SIR: percutaneous needle biopsy quality improvement
- <sub>`radiol-261`, draft</sub>

</details>

<details>
<summary><b>Imaging in pregnancy</b> (5)</summary>

**Test for pregnancy, scan at once or postpone when pregnancy status is unknown?**

- *When:* Triage · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Scan without a test / Urine or blood test first / Ultrasound or MRI instead / Rebook
- *It depends on:* age and last period, contraception or past hysterectomy, womb inside the beam, expected dose, urgency, consent to testing
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: imaging of pregnant patients with ionizing radiation
- <sub>`radiol-161`, checked by an AI acting as a specialist</sub>

**Give gadolinium for an MRI during pregnancy?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* MRI without contrast / Lowest-risk agent after consent / Wait until after birth / Contrast CT or ultrasound instead
- *It depends on:* question that needs contrast, whether the answer changes care before birth, weeks of pregnancy, MRI without contrast already done, agent available, her wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: diagnostic imaging in pregnancy; ACR: Manual on Contrast Media
- *Documents:* [ACR Manual on Contrast Media](https://ACR.org/-/media/ACR/Files/Clinical-Resources/Contrast_Media.pdf) (2025)
- <sub>`radiol-162`, checked by an AI acting as a specialist</sub>

**Go ahead tonight with belly and pelvis CT in an injured pregnant woman?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Contrast CT now / Operating room without CT when unstable / Observe with repeat ultrasound and fetal monitoring / MRI when stable and quickly available
- *It depends on:* blood pressure and pulse, force of injury, bedside ultrasound result, weeks of pregnancy, belly or pelvic pain, fetal heart rate
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: diagnostic imaging in pregnancy; ACR: imaging of pregnant patients with ionizing radiation
- <sub>`radiol-163`, checked by an AI acting as a specialist</sub>

**Pause breastfeeding after a contrast or nuclear medicine scan?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Continue as normal / Pause and discard milk for a set time / Stop for this infant before radioiodine treatment
- *It depends on:* agent or tracer used, activity given, infant age, prematurity, stored milk, mother's preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: Manual on Contrast Media; Nuclear Regulatory Commission: breastfeeding after radioactive drugs
- *Documents:* [ACR Manual on Contrast Media](https://ACR.org/-/media/ACR/Files/Clinical-Resources/Contrast_Media.pdf) (2025)
- <sub>`radiol-023`, checked by an AI acting as a specialist</sub>

**Reassure or refer a woman who had a CT before knowing she was pregnant?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Reassure with written facts / Physicist dose estimate then counsel / Refer to maternal-fetal specialist
- *It depends on:* body part scanned, estimated fetal dose, weeks at exposure, number of scans, her worries and plans
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACOG: diagnostic imaging in pregnancy; ACR: imaging of pregnant patients with ionizing radiation
- <sub>`radiol-022`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Incidental findings</b> (9)</summary>

**Which test settles an adrenal lump of unclear density found on a contrast CT?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Unenhanced CT / MRI for fat / PET scan when cancer is known / No more scans when older films show long stability
- *It depends on:* size, change from older scans, cancer history, density without contrast, hormone tests done or not, pregnancy
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACR: incidental adrenal masses; AAES: adrenalectomy
- *Documents:* [Management of Incidental Adrenal Masses: A White Paper of the ACR Incidental Findings Committee](https://doi.org/10.1016/j.jacr.2017.05.001) (2017)
- <sub>`radiol-164`, checked by an AI acting as a specialist</sub>

**Does this routine non-contrast chest CT show enough coronary calcium to prompt a heart-risk review?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Report and prompt risk review / Report without action when already treated / Order a dedicated heart scan
- *It depends on:* calcium score group, age 30 or over, known heart disease, statin use, diabetes, scan motion
- *AI:* ● recommends. Today: authorized product, such as iCAC Device
- *Guidance to check:* ACC/AHA: primary prevention of cardiovascular disease; SCCT: coronary calcium scoring
- <sub>`radiol-025`, checked by an AI acting as a specialist</sub>

**Investigate patchy bone marrow signal seen by chance on MRI?**

- *When:* Diagnose · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* No action when a harmless cause fits / Blood count and protein tests / Fat-sensitive MRI views / Hematology review for marrow biopsy
- *It depends on:* age, anemia or abnormal counts, smoking, weight or growth-factor drugs, cancer history, signal darker than disc or muscle, bone pain
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: incidental findings management
- <sub>`radiol-165`, checked by an AI acting as a specialist</sub>

**Order a bone density test for someone 50 or over whose routine X-ray suggests thin bones?**

- *When:* Diagnose · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Order bone density test / Usual screening schedule / Treat as known osteoporosis
- *It depends on:* software report, sex and menopausal status, earlier fracture, steroid use, last bone density test
- *AI:* ● recommends. Today: authorized product, such as Rho
- *Guidance to check:* USPSTF: osteoporosis screening
- *Documents:* [Screening for Osteoporosis to Prevent Fractures: US Preventive Services Task Force…](https://doi.org/10.1001/jama.2024.27154) (2025)
- <sub>`radiol-026`, checked by an AI acting as a specialist</sub>

**Order a neck ultrasound for a thyroid nodule seen by chance on CT, MRI or PET?**

- *When:* Diagnose · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* No further test / Neck ultrasound / Ultrasound with needle biopsy when PET-bright / Check old scans
- *It depends on:* size, age, bright on PET, invasion or enlarged neck nodes, thyroid cancer risk, life expectancy
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACR: incidental thyroid nodules
- *Documents:* [Managing incidental thyroid nodules detected on imaging: white paper of the ACR Incidental…](https://doi.org/10.1016/j.jacr.2014.09.038) (2015)
- <sub>`radiol-166`, checked by an AI acting as a specialist</sub>

**Send a person for colonoscopy because CT shows a thick bowel wall?**

- *When:* Diagnose · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Colonoscopy / Stool tests and treat colitis, then reassess / Repeat CT with full bowel / No action when recent colonoscopy was clear
- *It depends on:* short or long segment, nodes or narrowing, collapsed bowel, last colonoscopy, bleeding or anemia, diarrhea or recent infection
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: incidental findings management
- <sub>`radiol-167`, checked by an AI acting as a specialist</sub>

**Repair, rescan or stop following a kidney or gut artery aneurysm found by chance?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Repeat imaging on a schedule / Catheter repair / Open surgery / Stop when tiny, calcified and life expectancy is short
- *It depends on:* size and growth, true or false aneurysm, artery involved, pregnancy possible, high blood pressure or pain, liver disease or pancreatitis
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SVS: visceral artery aneurysms; ACR: Appropriateness Criteria on renal and splanchnic artery aneurysm
- *Documents:* [ACR Appropriateness Criteria® Suspected and Known Renal or Splanchnic Artery Aneurysm](https://doi.org/10.1016/j.jacr.2026.02.030) (2026)
- <sub>`radiol-168`, checked by an AI acting as a specialist</sub>

**Recall a patient whose recommended follow-up scan never happened?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Contact the patient directly / Alert the ordering clinician / Close as no longer needed
- *It depends on:* recommendation text, date due, cancer suspicion, later scans, life expectancy, contact details
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: incidental findings management
- <sub>`radiol-027`, checked by an AI acting as a specialist</sub>

**Who owns a scan follow-up advised in the emergency department for a patient with no family doctor?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Radiology tracking team / Emergency follow-up nurse / New primary care clinic / Specialist clinic directly
- *It depends on:* risk of the finding, due date, insurance, working phone, tracking program on site
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: incidental finding follow-up; ACEP: incidental findings
- <sub>`radiol-290`, draft</sub>

</details>

<details>
<summary><b>Interventional on-call cover</b> (2)</summary>

**Which patient goes first when two need emergency image-guided treatment and one team is on call?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Treat the bleeding or least stable patient first / Call a second team / Bridge one with surgery, endoscopy or bedside drainage / Transfer one patient
- *It depends on:* blood pressure and transfusion rate, sepsis with a blocked duct or kidney, limb or brain at risk, what can bridge each patient, time to call a second team, transfer time
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`radiol-248`, draft</sub>

**Transfer a bleeding patient for embolization, or operate here, when no team is on site?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Operate or pack here / Transfer now with blood and an escort / Endoscopy or balloon control then transfer / Call in a remote or visiting team
- *It depends on:* response to transfusion, bleeding site on CT, travel time, surgeon and operating room ready, anticoagulant reversed, blood supply on the journey
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SIR: transcatheter embolization; CMS: EMTALA
- *Documents:* [Society of Interventional Radiology Quality Improvement Standards for Percutaneous…](https://doi.org/10.1016/j.jvir.2020.10.022) (2021)
- <sub>`radiol-249`, draft</sub>

</details>

<details>
<summary><b>Kidney, uterus and scrotum imaging</b> (3)</summary>

**Order pelvic MRI when ultrasound cannot tell adenomyosis from fibroids?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Pelvic MRI / Repeat expert ultrasound through the vagina / Treat symptoms without more scans / Biopsy or cancer review when growth is worrying
- *It depends on:* heavy or painful periods, size of uterus, treatment being planned, wish for pregnancy, quality of the ultrasound, fast growth or bleeding after menopause
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: Appropriateness Criteria on fibroids and abnormal uterine bleeding
- <sub>`radiol-169`, checked by an AI acting as a specialist</sub>

**Call the urologist now when testicular flow looks reduced but not absent on ultrasound?**

- *When:* Diagnose · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Urologist now for surgery without more scans / Repeat ultrasound within an hour while the urologist is coming / Untwist by hand if surgery is delayed, then operate
- *It depends on:* hours of pain, age, cord twist seen, comparison with other side, high or sideways testis, fever or urine infection, pain that came and went
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: Appropriateness Criteria on acute scrotal pain
- <sub>`radiol-170`, checked by an AI acting as a specialist</sub>

**What next when a kidney cyst cannot be classed as simple or complex on CT?**

- *When:* Diagnose · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* CT with and without contrast or MRI / Contrast ultrasound / Repeat scan in months / No follow-up when likely benign
- *It depends on:* density without contrast, contrast given or not, size, septa and wall, eGFR, inherited kidney disease, older scans
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACR: Appropriateness Criteria on indeterminate renal mass; ACR: incidental renal masses
- *Documents:* [Bosniak Classification of Cystic Renal Masses, Version 2019: An Update Proposal and Needs…](https://doi.org/10.1148/radiol.2019182646) (2019); [ACR Appropriateness Criteria® Indeterminate Renal Mass](https://doi.org/10.1016/j.jacr.2020.09.010) (2020)
- <sub>`radiol-171`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Labels and identity</b> (1)</summary>

**Does this scan carry the wrong name or the wrong side marker?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Release as labeled / Hold and check with the technologist / Correct with an audit note / Repeat the image
- *It depends on:* match with past films, body habitus and implants, order details, side of pain, technologist notes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Joint Commission: patient identification; ACR: image labeling
- <sub>`radiol-292`, draft</sub>

</details>

<details>
<summary><b>Liver cancer treatment</b> (12)</summary>

**Is enhancement around a treated liver tumor live cancer or expected change?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Treat as live tumor / Repeat the scan at the next interval / Use the other scan type or contrast ultrasound / Biopsy
- *It depends on:* treatment type, weeks since treatment, shape of enhancement, washout, change from last scan, alpha-fetoprotein
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACR: LI-RADS
- *Documents:* [Locoregional Therapy of Hepatocellular Carcinoma: Reporting Recommendations from the Liver…](https://doi.org/10.1016/j.jvir.2023.07.032) (2023)
- <sub>`radiol-172`, checked by an AI acting as a specialist</sub>

**Is liver reserve strong enough to radioembolize a whole lobe?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Treat the whole lobe / Treat only the tumor segment / Treat in stages with liver tests between / Systemic drugs or supportive care
- *It depends on:* albumin and bilirubin (ALBI grade), Child-Pugh class and ascites, share of liver left untreated, earlier liver treatment, tumor load, performance status
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AASLD: hepatocellular carcinoma; FDA: yttrium-90 microsphere labels
- *Documents:* [Prognostic Role of Albumin, Bilirubin, and ALBI Scores: Analysis of 1000 Patients with…](https://doi.org/10.3390/cancers11060879) (2019); [AASLD Practice Guidance on prevention, diagnosis, and treatment of hepatocellular carcinoma](https://doi.org/10.1097/hep.0000000000000466) (2023)
- <sub>`radiol-242`, draft</sub>

**Is regrowth likely enough to add embolization before burning a medium-sized liver cancer?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Heat ablation alone / Embolization then ablation / Surgery or transplant review / Radioembolization of the segment
- *It depends on:* size over 3 cm, number, nearness to large vessels, liver function, edge and growth pattern, transplant plan
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: Appropriateness Criteria on management of liver cancer; AASLD: hepatocellular carcinoma
- *Documents:* [ACR Appropriateness Criteria® Management of Liver Cancer: 2022 Update](https://doi.org/10.1016/j.jacr.2022.09.005) (2022); [AASLD Practice Guidance on prevention, diagnosis, and treatment of hepatocellular carcinoma](https://doi.org/10.1097/hep.0000000000000466) (2023)
- <sub>`radiol-243`, draft</sub>

**Burn or cut out a small colorectal cancer spread in the liver?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Thermal ablation / Surgical removal / Surgery and ablation together / Focused radiation
- *It depends on:* size and number, depth, nearness to large vessels or ducts, fitness, liver left behind, disease elsewhere
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: Appropriateness Criteria on management of liver cancer; ASCO: metastatic colorectal cancer
- *Documents:* [ACR Appropriateness Criteria® Management of Liver Cancer: 2022 Update](https://doi.org/10.1016/j.jacr.2022.09.005) (2022)
- <sub>`radiol-174`, checked by an AI acting as a specialist</sub>

**Burn, embolize or operate on a small liver cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Ablation / Surgery or transplant referral / Radioembolization or chemoembolization / Focused external radiation
- *It depends on:* size and number, liver function, portal pressure, nearness to vessels, transplant candidacy, general fitness
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AASLD: hepatocellular carcinoma; ASTRO: external beam radiation for primary liver cancers
- *Documents:* [ACR Appropriateness Criteria® Management of Liver Cancer: 2022 Update](https://doi.org/10.1016/j.jacr.2022.09.005) (2022)
- <sub>`radiol-028`, checked by an AI acting as a specialist</sub>

**Offer radioembolization when liver cancer has grown into a portal vein branch?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Systemic drugs / Radioembolization in selected patients / External radiation with or without chemoembolization / Comfort care
- *It depends on:* branch or main vein, Child-Pugh class, tumor share of the liver, spread outside the liver, varices, performance status
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AASLD: hepatocellular carcinoma; ASTRO: external beam radiation for primary liver cancers
- *Documents:* [Y-90 Resin Microspheres Receive FDA Approval for the Treatment of Unresectable HCC](https://ascopost.com/news/july-2025/y-90-resin-microspheres-receive-fda-approval-for-the-treatment-of-unresectable-hcc/) (2025)
- <sub>`radiol-175`, checked by an AI acting as a specialist</sub>

**Radioembolization or chemoembolization for liver-only cancer that cannot be cut out or ablated?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Radioembolization / Chemoembolization alone / Chemoembolization plus systemic drugs / Systemic drugs alone
- *It depends on:* tumor size and number, Child-Pugh class and bilirubin, large vein invasion, performance status, lung shunt, transplant plan
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AASLD: hepatocellular carcinoma; FDA: yttrium-90 microsphere labels
- *Documents:* [ACR Appropriateness Criteria® Management of Liver Cancer: 2022 Update](https://doi.org/10.1016/j.jacr.2022.09.005) (2022); [Y-90 Resin Microspheres Receive FDA Approval for the Treatment of Unresectable HCC](https://ascopost.com/news/july-2025/y-90-resin-microspheres-receive-fda-approval-for-the-treatment-of-unresectable-hcc/) (2025)
- <sub>`radiol-176`, checked by an AI acting as a specialist</sub>

**Use focused sound waves (histotripsy) for a liver tumor when heat ablation is a poor fit?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Histotripsy / Heat ablation with bowel moved away / Focused radiation / Systemic drugs
- *It depends on:* ultrasound view of the tumor, size, nearness to bowel or ducts, breathing control, anticoagulant use, aim of treatment
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: histotripsy device authorization for liver tumors
- <sub>`radiol-177`, checked by an AI acting as a specialist</sub>

**Does the treated zone fully cover the liver tumor before the ablation is ended?**

- *When:* Dose and deliver · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Stop / Place needle again now / Rescan in weeks and retreat if needed
- *It depends on:* smallest margin on overlay scan, nearby bile duct or bowel, scan alignment, patient stability, tumor type
- *AI:* ● recommends. Today: authorized product, such as VisAble.IO
- *Guidance to check:* SIR: thermal ablation of liver tumors
- <sub>`radiol-029`, checked by an AI acting as a specialist</sub>

**Reduce or cancel radioembolization because the mapping scan shows lung shunting?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Proceed / Reduce the activity / Switch to another treatment
- *It depends on:* lung shunt fraction, estimated lung dose, earlier lung radiation, liver reserve, tumor size, bowel uptake
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* FDA: yttrium-90 microsphere labels; SIR: radioembolization
- <sub>`radiol-030`, checked by an AI acting as a specialist</sub>

**Is fever after liver embolization or ablation the expected reaction or an abscess?**

- *When:* Monitor · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Fever medicine and watch / Blood cultures and antibiotics / CT now / Drain a collection
- *It depends on:* days since treatment, past bile duct surgery or stent, chills, white cell count, gas on scan, pain trend
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SIR: transcatheter embolization
- *Documents:* [Society of Interventional Radiology Quality Improvement Standards for Percutaneous…](https://doi.org/10.1016/j.jvir.2020.10.022) (2021)
- <sub>`radiol-173`, checked by an AI acting as a specialist</sub>

**Repeat embolization, switch or stop when liver cancer is still active on the scan?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat embolization / Switch to ablation or radioembolization / Switch to systemic drugs / Stop treatment and give comfort care
- *It depends on:* live tumor on scan, sessions so far, bilirubin and albumin trend, new tumors, alpha-fetoprotein, performance status
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AASLD: hepatocellular carcinoma
- *Documents:* [AASLD Practice Guidance on prevention, diagnosis, and treatment of hepatocellular carcinoma](https://doi.org/10.1097/hep.0000000000000466) (2023)
- <sub>`radiol-178`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Liver mass</b> (6)</summary>

**Switch liver cancer surveillance from ultrasound to MRI when the ultrasound view is poor?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Repeat ultrasound at the usual interval / Switch to MRI or CT / Abbreviated MRI
- *It depends on:* ultrasound visualization score, body size, fatty or nodular liver, cause of cirrhosis, alpha-fetoprotein trend, MRI access
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AASLD: hepatocellular carcinoma; ACR: LI-RADS
- *Documents:* [ACR Appropriateness Criteria® Staging and Follow-Up of Primary Liver Cancer](https://doi.org/10.1016/j.jacr.2025.08.032) (2025)
- <sub>`radiol-059`, checked by an AI acting as a specialist</sub>

**Biopsy, follow or stop following a liver lump that looks benign on MRI?**

- *When:* Diagnose · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* No follow-up for typical benign lesions / Stop hormones and rescan / Biopsy when type is unclear / Surgeon review for a large or high-risk adenoma
- *It depends on:* type suggested on MRI, size and growth, sex and hormone use, fatty liver or cirrhosis, pain, pregnancy planned
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACG: focal liver lesions
- *Documents:* [ACG Clinical Guideline: Focal Liver Lesions](https://doi.org/10.14309/ajg.0000000000002857) (2024)
- <sub>`radiol-179`, checked by an AI acting as a specialist</sub>

**Order MRI for tiny dark liver spots on CT in a person with cancer?**

- *When:* Diagnose · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Liver MRI now / Look again on the next planned CT / Contrast ultrasound / Biopsy only if treatment would change
- *It depends on:* cancer type and stage, size and edge, seen on older scans, liver surgery planned, tumor marker trend, other metastases
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: Appropriateness Criteria on liver lesion characterization
- <sub>`radiol-180`, checked by an AI acting as a specialist</sub>

**Order more tests for a liver spot found by chance in a healthy adult?**

- *When:* Diagnose · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Stop here for clear cysts or typical benign spots / MRI with contrast / Contrast ultrasound / Repeat scan in months
- *It depends on:* size, density and edge, enhancement pattern, known liver disease, past cancer, scan phase, hormone use
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACR: incidental liver lesions; ACG: focal liver lesions
- *Documents:* [ACG Clinical Guideline: Focal Liver Lesions](https://doi.org/10.14309/ajg.0000000000002857) (2024)
- <sub>`radiol-181`, checked by an AI acting as a specialist</sub>

**Treat a liver mass as cancer from its scan alone, or biopsy it first?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Treat without biopsy / Biopsy / Second type of scan / Repeat scan
- *It depends on:* cirrhosis or hepatitis B, enhancement and washout, size, alpha-fetoprotein, vein invasion, other cancer history
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACR: LI-RADS; AASLD: hepatocellular carcinoma
- *Documents:* [AASLD Practice Guidance on prevention, diagnosis, and treatment of hepatocellular carcinoma](https://doi.org/10.1097/hep.0000000000000466) (2023)
- <sub>`radiol-031`, checked by an AI acting as a specialist</sub>

**Treat a portal vein blockage beside a liver tumor as cancer in the vein or plain clot?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Treat as tumor in the vein and refer to the cancer team / Anticoagulate as plain clot and rescan / Contrast ultrasound or MRI / Biopsy the vein
- *It depends on:* enhancement within the clot, vein widened, contact with the tumor, alpha-fetoprotein, transplant listing, bleeding risk
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACR: LI-RADS; AASLD: hepatocellular carcinoma
- <sub>`radiol-182`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Lung biopsy</b> (3)</summary>

**Put in a chest drain for a collapsed lung after a lung biopsy?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Oxygen and repeat X-ray / Needle aspiration / Small chest drain
- *It depends on:* size and growth on repeat film, breathlessness, oxygen level, emphysema, blood pressure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SIR: percutaneous needle biopsy quality improvement
- <sub>`radiol-032`, checked by an AI acting as a specialist</sub>

**Send for hyperbaric oxygen when air enters the arteries during a lung biopsy?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Full oxygen lying flat and transfer to a chamber / Full oxygen and intensive care on site / Heart or stroke team treatment first
- *It depends on:* stroke or heart signs, air on brain or chest CT, blood pressure, collapsed lung needing a drain first, distance, time since onset
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* UHMS: arterial gas embolism
- *Documents:* [Hyperbaric Treatment of Air or Gas Embolism: Current Recommendations](https://pubmed.ncbi.nlm.nih.gov/40249721/) (2025)
- <sub>`radiol-183`, checked by an AI acting as a specialist</sub>

**Send home a patient with a small, stable collapsed lung after a lung biopsy?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home with return advice and next-day X-ray / Keep overnight / Home with a small drain and one-way valve
- *It depends on:* size on repeat X-ray, breathlessness, oxygen level, emphysema, someone at home, distance from hospital
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SIR: percutaneous needle biopsy quality improvement
- *Also faced in:* [Pulmonology and sleep](pulmonology-and-sleep.md)
- <sub>`radiol-184`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Lung nodule</b> (12)</summary>

**Is this software mark on a lung screening CT a real nodule that belongs in the report?**

- *When:* Diagnose · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Report with follow-up plan / Dismiss the mark / Compare with prior CT first
- *It depends on:* software marks, nodule size and type, vessel or scar mimic, prior CT, scan quality
- *AI:* ● recommends. Today: authorized product, such as Synapse Lung Nodule AI
- *Guidance to check:* ACR: Lung-RADS
- *Documents:* [ACR Lung-RADS v2022: Assessment Categories and Management Recommendations](https://doi.org/10.1016/j.jacr.2023.09.009) (2024)
- <sub>`radiol-060`, checked by an AI acting as a specialist</sub>

**Rescan in weeks, or act now, on a large new nodule that may be infection on a screening CT?**

- *When:* Diagnose · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Low-dose CT in one to three months / PET scan or biopsy now / Treat proven infection then rescan
- *It depends on:* cough or fever, new since the last scan, several at once or patchy shape, solid size, weak immunity, past cancer
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACR: Lung-RADS
- *Documents:* [ACR Lung-RADS v2022: Assessment Categories and Management Recommendations](https://doi.org/10.1016/j.jacr.2023.09.009) (2024)
- <sub>`radiol-190`, checked by an AI acting as a specialist</sub>

**Rescan or biopsy a small new lung nodule in a person who has had cancer?**

- *When:* Diagnose · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* CT in about three months / PET scan / Biopsy now / Remove it for diagnosis and treatment together
- *It depends on:* earlier cancer type and stage, years since treatment, nodule size and number, growth, whether the result changes treatment, lung biopsy risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: Appropriateness Criteria on pulmonary nodules and masses
- *Documents:* [ACR Appropriateness Criteria® Radiologic Management of Pulmonary Nodules and Masses: Update…](https://doi.org/10.1016/j.jacr.2026.01.027) (2026)
- <sub>`radiol-185`, checked by an AI acting as a specialist</sub>

**Rescan, or work up as cancer, a lung cyst with a thick or changing wall?**

- *When:* Diagnose · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* CT in three to six months / PET scan and biopsy or surgery review / Next yearly screening scan when thin-walled and stable
- *It depends on:* wall thickness, nodule in or beside the wall, growth or new chambers over time, emphysema, smoking, fever or recent infection
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACR: Lung-RADS; ACR: Appropriateness Criteria on indolent lung cancer
- *Documents:* [ACR Appropriateness Criteria® Indolent Lung Cancer](https://doi.org/10.1016/j.jacr.2026.07.003) (2026); [ACR Lung-RADS v2022: Assessment Categories and Management Recommendations](https://doi.org/10.1016/j.jacr.2023.09.009) (2024)
- <sub>`radiol-186`, checked by an AI acting as a specialist</sub>

**What next when chest CT shows many small lung nodules by chance?**

- *When:* Diagnose · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Follow the most suspicious nodule with CT / Look for infection with sputum and blood tests / Look for a primary cancer / No follow-up when all are tiny and risk is low
- *It depends on:* largest nodule, solid or ground-glass, spread near airways or at random, known cancer, fever or weak immunity, travel and tuberculosis exposure
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Fleischner Society: incidental pulmonary nodules
- *Documents:* [Guidelines for Management of Incidental Pulmonary Nodules Detected on CT Images: From the…](https://doi.org/10.1148/radiol.2017161659) (2017)
- <sub>`radiol-187`, checked by an AI acting as a specialist</sub>

**Is a 6 to 15 mm nodule found by chance in an adult suspicious enough to go beyond repeat CT?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Repeat CT / PET scan / Needle or bronchoscopic biopsy / Surgical review
- *It depends on:* size, edge and location, growth, age and smoking history, emphysema, past cancer
- *AI:* ● recommends. Today: authorized product, such as RevealAI-Lung
- *Guidance to check:* Fleischner Society: incidental pulmonary nodules; CHEST: evaluation of pulmonary nodules
- *Documents:* [ACR Appropriateness Criteria® Radiologic Management of Pulmonary Nodules and Masses: Update…](https://doi.org/10.1016/j.jacr.2026.01.027) (2026); [Guidelines for Management of Incidental Pulmonary Nodules Detected on CT Images: From the…](https://doi.org/10.1148/radiol.2017161659) (2017)
- *Also faced in:* [Oncology](oncology.md), [Pulmonology and sleep](pulmonology-and-sleep.md)
- <sub>`radiol-033`, checked by an AI acting as a specialist</sub>

**Is lung cancer risk low enough after a clear screening CT to wait longer than a year?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Yearly CT as scheduled / Longer interval within a study or agreed local protocol / Earlier visit if symptoms appear
- *It depends on:* nodules on this scan, software risk score from the CT, age and smoking history, emphysema, family history, likely return for later scans
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACR: Lung-RADS; USPSTF: lung cancer screening
- *Documents:* [Significance of Image Reconstruction Parameters for Future Lung Cancer Risk Prediction Using…](https://doi.org/10.1097/RLI.0000000000001131) (2025); [ACR Lung-RADS v2022: Assessment Categories and Management Recommendations](https://doi.org/10.1016/j.jacr.2023.09.009) (2024)
- <sub>`radiol-241`, draft</sub>

**Keep scanning a part-solid lung nodule, or treat it now, when its solid part grows?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Repeat CT in three to six months / PET scan and biopsy / Surgery / Focused radiation when unfit for surgery
- *It depends on:* size of the solid part, speed of growth, lung function, other nodules, past cancer, patient preference
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACR: Appropriateness Criteria on indolent lung cancer; ACR: Appropriateness Criteria on pulmonary nodules and masses
- *Documents:* [ACR Appropriateness Criteria® Indolent Lung Cancer](https://doi.org/10.1016/j.jacr.2026.07.003) (2026); [ACR Appropriateness Criteria® Radiologic Management of Pulmonary Nodules and Masses: Update…](https://doi.org/10.1016/j.jacr.2026.01.027) (2026)
- <sub>`radiol-188`, checked by an AI acting as a specialist</sub>

**Offer needle ablation for an early lung cancer or lung spread when surgery is unsafe?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Focused radiation / Needle ablation / Limited surgery / Watch growth in a frail person
- *It depends on:* size, nearness to large vessels and airways, lung function, tissue proof, earlier radiation, number of tumors
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SIR: percutaneous ablation of lung cancer; ACR: Appropriateness Criteria on management of pulmonary nodules
- *Documents:* [ACR Appropriateness Criteria® Radiologic Management of Pulmonary Nodules and Masses: Update…](https://doi.org/10.1016/j.jacr.2026.01.027) (2026); [Society of Interventional Radiology Multidisciplinary Position Statement on Percutaneous…](https://doi.org/10.1016/j.jvir.2021.04.024) (2021)
- <sub>`radiol-189`, checked by an AI acting as a specialist</sub>

**Bring back a screened smoker early for a slowly growing nodule?**

- *When:* Hand over and follow up · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Next yearly CT / Early repeat CT / PET scan / Lung cancer team review
- *It depends on:* solid, part-solid or ground-glass type, measured growth, time between scans, size of solid part, fitness for treatment
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACR: Lung-RADS
- *Documents:* [ACR Appropriateness Criteria® Indolent Lung Cancer](https://doi.org/10.1016/j.jacr.2026.07.003) (2026); [ACR Lung-RADS v2022: Assessment Categories and Management Recommendations](https://doi.org/10.1016/j.jacr.2023.09.009) (2024)
- <sub>`radiol-034`, checked by an AI acting as a specialist</sub>

**Rescan, biopsy or stop following a persistent pure ground-glass lung nodule?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* CT at a long interval / Team review for biopsy or removal / Stop after years of stability or when treatment would not follow
- *It depends on:* size, growth over years, new solid part, number of nodules, past lung cancer, age and fitness for treatment
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* Fleischner Society: incidental pulmonary nodules; ACR: Appropriateness Criteria on indolent lung cancer
- *Documents:* [ACR Appropriateness Criteria® Indolent Lung Cancer](https://doi.org/10.1016/j.jacr.2026.07.003) (2026); [Guidelines for Management of Incidental Pulmonary Nodules Detected on CT Images: From the…](https://doi.org/10.1148/radiol.2017161659) (2017)
- <sub>`radiol-191`, checked by an AI acting as a specialist</sub>

**Stop lung nodule scans in a frail older adult?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Stop after shared talk / One more scan then decide / Keep the planned schedule
- *It depends on:* life expectancy, would accept surgery or radiation, nodule type and growth so far, breathlessness and other illness, patient's own wishes, worry caused by scans
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* CHEST: evaluation of pulmonary nodules
- *Documents:* [Evaluation of individuals with pulmonary nodules: when is it lung cancer? Diagnosis and…](https://doi.org/10.1378/chest.12-2351) (2013)
- <sub>`radiol-192`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Moving to the scanner</b> (2)</summary>

**Take a portable chest X-ray at the bedside, or bring the patient down for an upright film?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Portable film at the bedside / Upright film in the department / Lung ultrasound at the bedside
- *It depends on:* oxygen and monitoring needs, clinical question, ability to stand, infection isolation, staff for the trip
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: portable chest radiography
- <sub>`radiol-270`, draft</sub>

**Take an unstable ICU patient to CT now, or wait or test at the bedside?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Go now with full support / Stabilize first and set a recheck time / Bedside test instead
- *It depends on:* what the scan could change, blood pressure support, oxygen needs, bedside ultrasound answer, team free for the trip
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCCM: intrahospital transport
- <sub>`radiol-271`, draft</sub>

</details>

<details>
<summary><b>MRI safety</b> (11)</summary>

**Do an MRI on a patient with a brain aneurysm clip of unknown make?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Find the operation record then scan / CT or CT angiography instead / MRI after MR safety officer and radiologist sign off
- *It depends on:* operation date and hospital, clip record, earlier MRI since surgery, other scan that could answer, urgency, clip appearance on X-ray
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: Manual on MR Safety
- *Documents:* [American College of Radiology Manual on MR Safety: 2024 Update and Revisions](https://doi.org/10.1148/radiol.241405) (2025)
- <sub>`radiol-194`, checked by an AI acting as a specialist</sub>

**Do an urgent MRI on an unconscious patient whose implants are unknown?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* X-ray survey and records then MRI / CT instead / Wait for implant details
- *It depends on:* suspected diagnosis, scars and exam, old X-rays and records, family contact, whether CT can answer
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: Manual on MR Safety
- *Documents:* [American College of Radiology Manual on MR Safety: 2024 Update and Revisions](https://doi.org/10.1148/radiol.241405) (2025)
- <sub>`radiol-036`, checked by an AI acting as a specialist</sub>

**Go ahead with MRI in a patient with a nerve stimulator or implanted drug pump?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* MRI within the label after device check / Implant team programs or empties it first / CT or other scan / Postpone for records
- *It depends on:* device and lead model, body part and scanner strength, broken or left-over leads, ability to set MRI mode, drug in the pump, urgency
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: neurostimulator and implanted pump MRI labeling; ACR: Manual on MR Safety
- *Documents:* [American College of Radiology Manual on MR Safety: 2024 Update and Revisions](https://doi.org/10.1148/radiol.241405) (2025)
- <sub>`radiol-195`, checked by an AI acting as a specialist</sub>

**Order eye X-rays before MRI for someone who once had metal in the eye?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* X-rays of the orbits / Read existing head CT for metal / Proceed on a clear history / CT instead of MRI
- *It depends on:* type of injury, eye exam done at the time, symptoms since, CT or MRI since the injury, metal grinding work, urgency
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: Manual on MR Safety
- *Documents:* [American College of Radiology Manual on MR Safety: 2024 Update and Revisions](https://doi.org/10.1148/radiol.241405) (2025)
- <sub>`radiol-193`, checked by an AI acting as a specialist</sub>

**Scan a patient whose pacemaker or defibrillator is not labeled for MRI?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* MRI with reprogramming and monitoring / CT or other scan / Heart rhythm team review first
- *It depends on:* device model, abandoned leads, pacing dependence, time since implant, body part, value of MRI over CT
- *AI:* ● recommends. Today: early research
- *Guidance to check:* HRS: MRI in patients with cardiac devices; ACR: Manual on MR Safety
- *Documents:* [SCMR expert consensus statement for cardiovascular magnetic resonance of patients with a…](https://doi.org/10.1016/j.jocmr.2024.100995) (2024)
- <sub>`radiol-035`, checked by an AI acting as a specialist</sub>

**Scan with the cochlear implant magnet in place, take it out first, or use another scan?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* MRI within the label with head bandage / Magnet removed by the implant surgeon first / CT or other scan / Center with a suitable scanner
- *It depends on:* implant model and MRI label, scanner strength, body part, image blur near the implant, skin state, number of scans expected
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: cochlear implant MRI labeling; ACR: Manual on MR Safety
- *Documents:* [American College of Radiology Manual on MR Safety: 2024 Update and Revisions](https://doi.org/10.1148/radiol.241405) (2025)
- <sub>`radiol-196`, checked by an AI acting as a specialist</sub>

**Quench the magnet when a metal object has pinned a person to the scanner?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Quench now and evacuate / Free the person by hand when injury is minor and the object is light / Controlled magnet shutdown by the engineer once the person is free
- *It depends on:* breathing and bleeding, pressure on chest or neck, object size, whether hands can free it, vent pipe working, staff and exits
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: Manual on MR Safety
- *Documents:* [American College of Radiology Manual on MR Safety: 2024 Update and Revisions](https://doi.org/10.1148/radiol.241405) (2025)
- <sub>`radiol-197`, checked by an AI acting as a specialist</sub>

**Remove an insulin pump, glucose sensor or medicine patch before MRI, or leave it on?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Take off and plan glucose checks / Leave on when the label allows / Book the scan for the sensor change day
- *It depends on:* device model and MRI label, insulin dependence, time off the pump, sensor days left, metal backing on the patch, glucose now
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: insulin pump and glucose sensor labels; ACR: Manual on MR Safety
- <sub>`radiol-198`, checked by an AI acting as a specialist</sub>

**Which help for a patient who cannot bear the MRI scanner: coaching, tablet or anesthesia?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Coaching, music and wide or open scanner / Anxiety tablet with escort / Monitored sedation or anesthesia / Another type of scan
- *It depends on:* past failed scans, sleep apnea or lung disease, frailty, escort home, scan length, other test that would answer
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: sedation in imaging; ACR: Manual on MR Safety
- <sub>`radiol-199`, checked by an AI acting as a specialist</sub>

**Let this patient into the magnet room when the safety form and the chart disagree?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Check records and films first / Clear with the MR safety officer / Use another scan / Enter after the conflict is settled
- *It depends on:* operation notes, scar or device on exam, past X-rays or CT, reliability of the history, urgency
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: MR safety screening
- *Documents:* [American College of Radiology Manual on MR Safety: 2024 Update and Revisions](https://doi.org/10.1148/radiol.241405) (2025)
- <sub>`radiol-272`, draft</sub>

**Continue, reposition or end an MRI when the patient reports heat at one spot?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Pause, inspect and re-pad / Resume with lower energy settings / End the scan and examine the skin
- *It depends on:* wires or coil touching skin, implant or tattoo at the spot, skin redness, padding, images still needed
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: MRI burns and heating; FDA: MRI thermal injury
- *Documents:* [American College of Radiology Manual on MR Safety: 2024 Update and Revisions](https://doi.org/10.1148/radiol.241405) (2025)
- <sub>`radiol-273`, draft</sub>

</details>

<details>
<summary><b>MRI tolerance</b> (1)</summary>

**End this MRI early once the key images are in, or finish the whole protocol?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* End now / Run one more key series / Finish the protocol / Ask the radiologist at the console
- *It depends on:* clinical question, series already usable, pain or distress, contrast already given, chance of needing recall
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: MRI protocols
- <sub>`radiol-274`, draft</sub>

</details>

<details>
<summary><b>Other targeted embolization</b> (2)</summary>

**Embolize a lung vessel malformation in hereditary telangiectasia, or keep scanning?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Embolize now / Rescan at set intervals / Embolize after the first trimester / Surgery when embolization is not possible
- *It depends on:* feeding artery size, oxygen level, past stroke or brain abscess, pregnancy or plans for it, growth, child or adult
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Cure HHT: hereditary hemorrhagic telangiectasia guidelines
- <sub>`radiol-200`, checked by an AI acting as a specialist</sub>

**Treat enlarged pelvic veins in a woman with long-standing pelvic pain?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Look for other causes first / Embolize refluxing veins / Stent a squeezed pelvic vein / Hormone treatment and pelvic floor therapy
- *It depends on:* pain on standing or after sex, vulvar or thigh veins, reflux on scan, squeezed left pelvic or kidney vein, other gynecologic cause, pregnancy plans
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SIR: venous-origin chronic pelvic pain in women
- *Documents:* [SIR Practice Guidance Document on Venous-Origin Chronic Pelvic Pain in Women](https://www.jvir.org/article/S1051-0443%2825%2900794-8/fulltext) (2026)
- <sub>`radiol-201`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Pancreas and bile duct imaging</b> (2)</summary>

**What next for a widened pancreatic duct on CT with no mass?**

- *When:* Diagnose · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* MRI of the ducts / Endoscopic ultrasound / Pancreas-timed CT / Repeat imaging in months when mild and unchanged
- *It depends on:* duct width and cut-off point, bile duct wide too, new diabetes or weight loss, alcohol and pancreatitis, small cysts, age and family history
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: Appropriateness Criteria on pancreatic cancer; ASGE: endoscopy for pancreatic lesions
- *Documents:* [ACR Appropriateness Criteria® Screening, Locoregional Assessment, and Surveillance of…](https://doi.org/10.1016/j.jacr.2025.08.037) (2025)
- <sub>`radiol-202`, checked by an AI acting as a specialist</sub>

**Repeat an outside CT with pancreas timing before deciding if a tumor can be removed?**

- *When:* Risk and prognosis · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Accept the outside scan / Repeat pancreas-timed CT / Add liver MRI / Look inside with a camera when spread is suspected
- *It depends on:* weeks since the scan, slice thickness and contrast phase, stent already placed, tumor contact with vessels, unclear liver spots, tumor marker CA 19-9
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: Appropriateness Criteria on pancreatic cancer; NCCN: pancreatic cancer
- *Documents:* [ACR Appropriateness Criteria® Screening, Locoregional Assessment, and Surveillance of…](https://doi.org/10.1016/j.jacr.2025.08.037) (2025)
- <sub>`radiol-203`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>PET scanning</b> (5)</summary>

**Which scan for possible Alzheimer disease: amyloid PET, tau PET or neither?**

- *When:* Choose tests · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Amyloid PET / Tau PET / Spinal fluid or blood test instead / No biomarker test
- *It depends on:* proven memory loss on testing, age at onset, blood or spinal fluid result, antibody treatment being considered, atypical symptoms, whether the result changes care
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* Alzheimer's Association/SNMMI: amyloid and tau PET; FDA: amyloid and tau PET labels
- *Documents:* [Updated Appropriate Use Criteria for Amyloid and Tau PET: A Report from the Alzheimer's…](https://doi.org/10.2967/jnumed.124.268756) (2025); [Advancing Theranostics in Alzheimer Disease: FDA Approval of Amyloid-beta PET Drugs for…](https://jnm.snmjournals.org/content/67/6/846) (2026); [Lantheus wins FDA approval for tau PET imaging agent](https://www.auntminnie.com/industry-news/regulatory/fda?page=1) (2026)
- <sub>`radiol-204`, checked by an AI acting as a specialist</sub>

**Act on a single faint bone spot on prostate-specific PET, or treat it as harmless?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Treat as harmless and go on with curative plan / MRI or CT of the spot / Bone biopsy / Repeat PET in months
- *It depends on:* rib or spine site, uptake strength, tracer used, CT or MRI change, PSA and grade, whether it would cancel curative treatment
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* SNMMI: PSMA PET
- <sub>`radiol-205`, checked by an AI acting as a specialist</sub>

**Investigate a bright bowel spot found by chance on PET?**

- *When:* Diagnose · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Colonoscopy soon / Look again on the next PET / No action when diffuse or explained by metformin / Defer when advanced cancer sets outlook
- *It depends on:* focal or diffuse uptake, metformin use, CT change at the spot, last colonoscopy, bleeding or anemia, cancer stage and outlook
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SNMMI: FDG PET in oncology
- <sub>`radiol-206`, checked by an AI acting as a specialist</sub>

**Is a bright PET spot after treatment live cancer or just inflammation?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Continue and repeat PET later / Biopsy / MRI or contrast CT of the spot / Change treatment only when growth is clear
- *It depends on:* weeks since radiation or surgery, immunotherapy, uptake level, shape on CT, prior scan, symptoms
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* SNMMI: FDG PET in oncology; NCCN: imaging appropriate use criteria
- <sub>`radiol-037`, checked by an AI acting as a specialist</sub>

**Go ahead with a sugar PET when blood glucose is high on arrival?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Scan now and note the limit / Give fluids and wait for a lower level / Fast-acting insulin then delay the tracer for hours / Rebook after better control
- *It depends on:* glucose level, last insulin and meal, diabetes type, cancer, brain or infection question, urgency of staging, chance to rebook soon
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SNMMI: FDG PET in oncology
- <sub>`radiol-256`, draft</sub>

</details>

<details>
<summary><b>Preparing for the scan</b> (3)</summary>

**Scan the gallbladder now in someone who has just eaten, or wait for a fast?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Scan now and note the limits / Wait and scan later today / Rebook fasting / Change to CT
- *It depends on:* fever or severe pain, time since food, question asked, clinic or emergency patient, slots later today
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AIUM: abdominal ultrasound; ACR: gallbladder ultrasound
- <sub>`radiol-280`, draft</sub>

**Which should go first when one patient needs a barium study, a belly CT and endoscopy?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* CT first / Endoscopy first / Barium study first / Drop the test that adds least
- *It depends on:* urgency of each, leak or blockage suspected, bowel preparation, dye left in the bowel, sedation days
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: fluoroscopic contrast studies; Local policy
- <sub>`radiol-282`, draft</sub>

**Run the gallbladder nuclear scan soon after an opioid dose, or wait?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Wait for the opioid to wear off / Scan now and read with caution / Use another gallbladder test
- *It depends on:* time and type of opioid, pain now, sepsis signs, ultrasound result, time the tracer is available
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SNMMI: hepatobiliary scintigraphy
- <sub>`radiol-281`, draft</sub>

</details>

<details>
<summary><b>Procedure bleeding risk</b> (4)</summary>

**Order clotting tests before an image-guided procedure in a child?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Bleeding history only / Platelet count and INR / Full tests and hematology advice
- *It depends on:* bleeding history, family history, procedure bleeding risk, liver disease or sepsis, anticoagulant use, age
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SIR: periprocedural bleeding risk in children
- *Documents:* [Appendix to the Society of Interventional Radiology Consensus Guidelines for the…](https://doi.org/10.1016/j.jvir.2022.07.006) (2022)
- <sub>`radiol-207`, checked by an AI acting as a specialist</sub>

**Correct a low platelet count or high INR before an image-guided procedure?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Go ahead without correction / Platelet transfusion / Vitamin K or clotting factors / Choose a lower-risk route
- *It depends on:* procedure bleeding risk, platelet count, INR and warfarin use, cirrhosis, urgency, past bleeding
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SIR: periprocedural bleeding and thrombotic risk; AABB: platelet transfusion
- *Documents:* [Society of Interventional Radiology Consensus Guidelines for the Periprocedural Management of…](https://doi.org/10.1016/j.jvir.2019.04.017) (2019)
- <sub>`radiol-208`, checked by an AI acting as a specialist</sub>

**Hold the blood thinner before an image-guided procedure, or go ahead on it?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue / Hold for a set time, with bridging if clot risk is high / Reverse or correct and proceed / Choose a lower-risk route or postpone
- *It depends on:* procedure bleeding risk and urgency, blood thinner or antiplatelet drug and last dose, reason for drug, recent clot or stent, INR and platelet count, eGFR
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SIR: periprocedural bleeding and thrombotic risk
- *Documents:* [Society of Interventional Radiology Consensus Guidelines for the Periprocedural Management of…](https://doi.org/10.1016/j.jvir.2019.04.017) (2019)
- <sub>`radiol-038`, checked by an AI acting as a specialist</sub>

**When to restart a blood thinner after a high-risk image-guided procedure?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Restart the next day / Wait two to three days / Start with a short-acting heparin infusion / Hold until a bleed is excluded
- *It depends on:* procedure bleeding risk, bleeding seen, reason for the drug and clot risk, drug type, eGFR, drain or repeat procedure planned
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SIR: periprocedural bleeding and thrombotic risk
- *Documents:* [Society of Interventional Radiology Consensus Guidelines for the Periprocedural Management of…](https://doi.org/10.1016/j.jvir.2019.04.017) (2019)
- <sub>`radiol-209`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Procedure room list</b> (1)</summary>

**Which inpatient gets the last image-guided procedure slot today: drain, biopsy or vein access?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Drain first / Biopsy first / Vein access first / Open an extra case with the on-call team
- *It depends on:* sepsis or organ at risk, treatment waiting on the result, discharge waiting, fasting and blood test readiness, bedside option
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SIR: emergent and urgent procedures; Local policy
- <sub>`radiol-267`, draft</sub>

</details>

<details>
<summary><b>Prostate MRI</b> (3)</summary>

**Is this spot on prostate MRI suspicious enough to biopsy in a man 40 or over?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Targeted plus systematic biopsy / Repeat PSA and MRI / No biopsy now
- *It depends on:* lesion score, PSA density, prior biopsy, prior prostate treatment, family history, image quality
- *AI:* ● recommends. Today: authorized product, such as Prostate MR AI
- *Guidance to check:* ACR: PI-RADS; AUA: early detection of prostate cancer
- *Documents:* [ACR Appropriateness Criteria® Pretreatment Detection, Surveillance, and Staging of Prostate…](https://doi.org/10.1016/j.jacr.2023.02.010) (2023)
- <sub>`radiol-039`, checked by an AI acting as a specialist</sub>

**Repeat a poor-quality prostate MRI, or decide on biopsy without it?**

- *When:* Diagnose · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat after bowel or scanner preparation / Biopsy now on PSA risk / Accept when a clear target is seen / Repeat PSA first
- *It depends on:* which views failed, hip metal or rectal gas, PSA density, family history or gene variant, earlier biopsy, target already visible
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACR: PI-RADS
- *Documents:* [PI-QUAL version 2: an update of a standardised scoring system for the assessment of image…](https://doi.org/10.1007/s00330-024-10795-4) (2024)
- <sub>`radiol-210`, checked by an AI acting as a specialist</sub>

**Repeat prostate MRI on a schedule, or only when something changes, during active surveillance?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* MRI at a set interval / MRI only when PSA or exam changes / Biopsy on schedule whatever MRI shows / Stop when treatment would not follow
- *It depends on:* MRI target seen before, PSA trend and density, grade group, last biopsy date, exam change, life expectancy
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACR: Appropriateness Criteria on prostate cancer detection and surveillance; AUA/ASTRO: localized prostate cancer
- *Documents:* [ACR Appropriateness Criteria® Pretreatment Detection, Surveillance, and Staging of Prostate…](https://doi.org/10.1016/j.jacr.2023.02.010) (2023)
- <sub>`radiol-211`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Pulmonary embolism</b> (3)</summary>

**Repeat a poor-quality lung clot CT now, or settle it another way?**

- *When:* Diagnose · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat CT now with changed timing / Leg vein ultrasound or lung perfusion scan / Start a blood thinner and test again within hours / Stop only when central arteries are clear, probability is low and D-dimer is normal
- *It depends on:* which arteries can be read, clinical probability and D-dimer, blood pressure and oxygen, cause of the poor scan, kidney function, pregnancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: Appropriateness Criteria on suspected pulmonary embolism
- <sub>`radiol-212`, checked by an AI acting as a specialist</sub>

**Treat a lung clot on CT as new, or refer it as long-standing clot disease?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Treat as new and reassess at three months / Perfusion scan and echo after three months of treatment / Refer to a chronic clot center now
- *It depends on:* webs or clot lining the wall, thick right heart muscle, enlarged chest wall arteries, months of breathlessness, earlier clot and scans, treatment so far
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: Appropriateness Criteria on known pulmonary embolism; AHA/ACC: acute pulmonary embolism
- *Documents:* [ACR Appropriateness Criteria® Imaging for Pulmonary Embolism, Known Clot](https://doi.org/10.1016/j.jacr.2025.02.028) (2025)
- <sub>`radiol-213`, checked by an AI acting as a specialist</sub>

**Call the clot response team tonight for right heart strain seen on a lung clot CT?**

- *When:* Risk and prognosis · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Call the team now / Phone the treating doctor for troponin and echo, then decide / Routine clot treatment without escalation
- *It depends on:* right to left heart size ratio, blood pressure and heart rate, oxygen need, troponin and lactate, known lung or heart disease, clot in the main arteries
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AHA/ACC: acute pulmonary embolism; ACR: Appropriateness Criteria on management of acute pulmonary embolism
- *Documents:* [2026 AHA/ACC/ACCP/ACEP/CHEST/SCAI/SHM/SIR/SVM/SVN Guideline for the Evaluation and Management…](https://doi.org/10.1161/cir.0000000000001415) (2026); [ACR Appropriateness Criteria® Management of Acute Pulmonary Embolism](https://doi.org/10.1016/j.jacr.2025.08.039) (2025)
- <sub>`radiol-214`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Radioiodine safety</b> (3)</summary>

**Give a fixed or a calculated radioiodine dose for an overactive thyroid?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Fixed dose / Dose calculated from size and uptake / Larger dose to remove all function
- *It depends on:* Graves or nodular disease, gland size, iodine uptake, age, wish to avoid lifelong thyroid pills, dialysis
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* SNMMI: radioiodine therapy; ATA: hyperthyroidism
- *Documents:* [2016 American Thyroid Association Guidelines for Diagnosis and Management of Hyperthyroidism…](https://doi.org/10.1089/thy.2016.0229) (2016)
- <sub>`radiol-215`, checked by an AI acting as a specialist</sub>

**Postpone radioiodine after a recent contrast CT or amiodarone?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Go ahead / Wait and recheck urine iodine / Tracer uptake test first / Choose surgery or drugs instead
- *It depends on:* weeks since contrast, amiodarone dose and last use, urine iodine, low-iodine diet, urgency, uptake on tracer scan
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SNMMI: radioiodine therapy; ATA: hyperthyroidism
- *Documents:* [2016 American Thyroid Association Guidelines for Diagnosis and Management of Hyperthyroidism…](https://doi.org/10.1089/thy.2016.0229) (2016)
- <sub>`radiol-216`, checked by an AI acting as a specialist</sub>

**Send a patient home after high-dose radioactive iodine, or keep in isolation?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home with written precautions / Overnight isolation / Alternative lodging after review
- *It depends on:* activity given, measured dose rate, young children or pregnancy at home, travel, incontinence, own bathroom
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* Nuclear Regulatory Commission: release of patients given radioactive material; ATA: radiation safety after radioiodine
- <sub>`radiol-041`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Radioligand therapy</b> (7)</summary>

**Is prostate-specific PET uptake good enough for lutetium when some tumors do not light up?**

- *When:* Risk and prognosis · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Proceed with lutetium / Sugar PET to look for mismatch / Biopsy a tumor without uptake / Choose another treatment
- *It depends on:* uptake compared with liver, large tumors without uptake, liver spread, sugar PET result, new growth on CT, PSA
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* SNMMI: appropriate use of PSMA PET; FDA: lutetium vipivotide tetraxetan label
- <sub>`radiol-217`, checked by an AI acting as a specialist</sub>

**Is receptor PET uptake high enough for lutetium treatment of a neuroendocrine tumor?**

- *When:* Risk and prognosis · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Proceed to lutetium dotatate / Get a sugar PET first / Choose another treatment
- *It depends on:* uptake compared with liver, tumor sites without uptake, tumor grade, mismatch on sugar PET, timing of last somatostatin dose
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* SNMMI: appropriate use of somatostatin receptor PET; FDA: lutetium dotatate label
- <sub>`radiol-061`, checked by an AI acting as a specialist</sub>

**Add lutetium to hormone drugs for newly spread prostate cancer that lights up on targeted PET, or save it?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Hormone drugs now, lutetium kept for later / Hormone drugs plus lutetium / Hormone drugs plus docetaxel
- *It depends on:* uptake on prostate-specific (PSMA) PET, amount and site of spread, docetaxel fitness, kidney function and blood counts, dry mouth, life expectancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: lutetium vipivotide tetraxetan label
- *Documents:* [FDA approves lutetium Lu 177 vipivotide tetraxetan with androgen receptor pathway inhibitor…](https://www.fda.gov/drugs/resources-information-approved-drugs/fda-approves-lutetium-lu-177-vipivotide-tetraxetan-androgen-receptor-pathway-inhibitor-therapy) (2026)
- <sub>`radiol-218`, checked by an AI acting as a specialist</sub>

**Start lutetium dotatate for a neuroendocrine tumor, first or after a somatostatin drug fails?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Somatostatin drug alone / Lutetium dotatate / Targeted pills or chemotherapy / Liver-directed embolization
- *It depends on:* tumor grade and growth rate, receptor PET uptake, primary site, liver tumor burden, eGFR and blood counts, hormone symptoms, progression on a somatostatin drug
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: lutetium dotatate label; NCCN: neuroendocrine and adrenal tumors
- *Documents:* [NCCN Guidelines® Insights: Neuroendocrine and Adrenal Tumors, Version 2.2026](https://doi.org/10.6004/jnccn.2026.0056) (2026); [Systemic Therapy for Tumor Control in Metastatic Well-Differentiated Gastroenteropancreatic…](https://doi.org/10.1200/jco.23.01529) (2023)
- <sub>`radiol-062`, checked by an AI acting as a specialist</sub>

**Go ahead with lutetium when eGFR is low or a ureter is blocked?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Go ahead with closer kidney checks / Relieve the blockage and retest first / Choose another treatment
- *It depends on:* eGFR and trend, blocked ureter on scan, past cisplatin or single kidney, blood counts, tumor growth rate, other treatments left
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: lutetium vipivotide tetraxetan label; FDA: lutetium dotatate label
- <sub>`radiol-258`, draft</sub>

**Delay, reduce or stop the next lutetium dose when blood counts or eGFR fall?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Give on time / Delay and recheck / Reduce the dose / Stop for good
- *It depends on:* platelets, neutrophils, hemoglobin, eGFR trend, marrow metastases, response on scan
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: lutetium vipivotide tetraxetan label; FDA: lutetium dotatate label
- <sub>`radiol-042`, checked by an AI acting as a specialist</sub>

**Which first treatment for flushing and low blood pressure during a lutetium dotatate infusion?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stop, give octreotide and fluids / Epinephrine for likely allergy / Slow the infusion and watch when mild
- *It depends on:* wheeze or hives, tumor load and hormone level, last somatostatin dose, blood pressure, heart disease, infusion of amino acids
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: lutetium dotatate label; ASCO: symptom management of neuroendocrine tumors
- *Documents:* [Symptom Management for Well-Differentiated Gastroenteropancreatic Neuroendocrine Tumors: ASCO…](https://doi.org/10.1200/op-25-00133) (2026)
- <sub>`radiol-219`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Reading worklist</b> (8)</summary>

**Move a routine adult contrast CT up the queue for a possible unsuspected lung clot?**

- *When:* Diagnose · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Read now / Read the same day / Keep queue order
- *It depends on:* software flag, cancer type, scan timing and motion, symptoms, patient already home, anticoagulant use
- *AI:* ▲ informs. Today: authorized product, such as BriefCase-Triage
- *Guidance to check:* ACR: communication of diagnostic imaging findings
- <sub>`radiol-045`, checked by an AI acting as a specialist</sub>

**Read this adult chest X-ray ahead of the queue for a possible collapsed lung or free air?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Read now / Ask the bedside team to check the patient first / Keep queue order
- *It depends on:* software flag, breathlessness, blood pressure, recent line or surgery, ventilator use, time waiting
- *AI:* ▲ informs. Today: authorized product, such as Annalise Enterprise
- *Guidance to check:* ACR: communication of diagnostic imaging findings
- <sub>`radiol-044`, checked by an AI acting as a specialist</sub>

**Read this adult plain head CT ahead of the queue for a possible brain bleed?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Read now and phone the team / Ask the bedside team to check the patient first / Keep queue order
- *It depends on:* software flag, head injury or stroke symptoms, blood thinner use, patient location, scan motion, time waiting
- *AI:* ▲ informs. Today: authorized product, such as Rapid NCCT Stroke
- *Guidance to check:* ACR: communication of diagnostic imaging findings
- <sub>`radiol-220`, checked by an AI acting as a specialist</sub>

**Wake the subspecialty radiologist for an unclear overnight scan, or leave it for morning?**

- *When:* Diagnose · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Phone the subspecialist now / Issue a preliminary report with morning review / Get a clearer scan tonight / Send images to a tertiary center
- *It depends on:* patient stability, treatment that hinges on the answer, reader's experience, scan type, hours until morning
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: radiologist coverage of emergency department imaging
- <sub>`radiol-046`, checked by an AI acting as a specialist</sub>

**Which unread adult chest, abdomen or pelvis CT should the radiologist open first?**

- *When:* Diagnose · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Open the flagged scan now / Open the sicker patient's scan first / Keep queue order
- *It depends on:* software flag and finding type, patient location, vital signs, clinical question, time waiting
- *AI:* ▲ informs. Today: authorized product, such as BriefCase-Triage: CARE Multi-triage CT Body
- *Guidance to check:* ACR: communication of diagnostic imaging findings
- <sub>`radiol-043`, checked by an AI acting as a specialist</sub>

**What to do when reading software flags an urgent finding the radiologist does not see?**

- *When:* Diagnose · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Report own reading and log the mismatch / Second radiologist now / Repeat or add a targeted scan / Phone the team about the doubt
- *It depends on:* finding type and danger, image quality, software approved for this scan type, symptoms and exam, older scans, second reader on hand
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: imaging AI quality program
- <sub>`radiol-255`, draft</sub>

**Finish this report now, or hold it until outside scans arrive?**

- *When:* Diagnose · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Report now and amend later / Hold with a set deadline / Give a phone result first
- *It depends on:* urgency, chance old films change the meaning, expected arrival, cancer follow-up, clinician waiting
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: comparison with prior imaging
- <sub>`radiol-293`, draft</sub>

**Keep, limit or switch off reading software whose misses or false alarms are rising?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Keep with closer audit / Limit to scanners or groups where it works / Switch off and warn readers / Return to the earlier version
- *It depends on:* missed cases on audit, false alarm rate, new scanner or protocol, software version change, patient groups affected, delay to urgent reads
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: imaging AI quality program; FDA: AI-enabled device software
- <sub>`radiol-221`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Reports and communication</b> (5)</summary>

**Call the team now when the final report differs from the overnight reading?**

- *When:* Hand over and follow up · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Phone the responsible clinician now and document / Same-day message with receipt / Correct the report only
- *It depends on:* danger of the change, treatment already given, patient home or in hospital, who acted on the first report, time since the scan
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: communication of diagnostic imaging findings
- <sub>`radiol-222`, checked by an AI acting as a specialist</sub>

**Phone the clinician now about this finding, or leave it to the written report?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Phone now / Same-day message with confirmed receipt / Written report only
- *It depends on:* danger if missed, whether already known, patient location, time since scan, who is responsible tonight
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: communication of diagnostic imaging findings
- <sub>`radiol-047`, checked by an AI acting as a specialist</sub>

**What to do when an old scan shows a finding that was missed at the time?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Phone the clinician and add an addendum / Also tell the patient with the safety team / Describe it in the new report only when harmless
- *It depends on:* harm or delay caused, whether it could be seen then, cancer suspicion, who ordered the scan, patient told or not, legal or safety process
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ACR: communication of diagnostic imaging findings; AHRQ: disclosure of errors
- <sub>`radiol-223`, checked by an AI acting as a specialist</sub>

**Who tells the patient when the ordering clinician cannot be reached about an urgent finding?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Covering clinician / Radiologist calls the patient / Emergency department physician / Medical director on call
- *It depends on:* time since first call, seriousness, covering clinician, patient phone and language, chain of command
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ACR: communication of imaging findings; Joint Commission: critical results
- <sub>`radiol-289`, draft</sub>

**Tell a patient who asks what the scan shows, or leave it to the clinician?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Radiologist explains now / Say when and who will explain / Arrange a clinician visit today
- *It depends on:* role of the person asked, certainty, seriousness, pregnancy loss or cancer fear, clinician available today
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ACR: patient communication; AIUM: sonographer communication
- <sub>`radiol-291`, draft</sub>

</details>

<details>
<summary><b>Scan protocol</b> (5)</summary>

**Which plan when a patient is above the weight or width limit of the scanner?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Transfer to a larger scanner / Ultrasound or X-ray here / Scan part of the body in range / Treat on clinical grounds now
- *It depends on:* weight and widest girth, table and bore limits, danger of suspected illness, distance to a larger scanner, transfer safety, ultrasound view
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`radiol-224`, checked by an AI acting as a specialist</sub>

**Repeat an X-ray that is badly positioned or clipped, or send it to be read?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Accept and note the limit / Repeat one view / Ask the radiologist before repeating / Change to another view
- *It depends on:* part missing from view, clinical question, patient pain and movement, earlier films, age
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASRT: repeat imaging; AAPM: reject analysis
- <sub>`radiol-279`, draft</sub>

**Accept, repeat or change a scan blurred by movement?**

- *When:* Dose and deliver · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Report with stated limits / Repeat the blurred part only / Fast or motion-correcting sequence / Repeat later with sedation or pain relief
- *It depends on:* clinical question, area blurred, cause of movement, contrast already used, radiation of a repeat, patient stability
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: CT practice parameters; ACR: MRI practice parameters
- <sub>`radiol-225`, checked by an AI acting as a specialist</sub>

**Add an unenhanced or delayed series to this CT, or keep to one pass?**

- *When:* Dose and deliver · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Single pass / Add one targeted series / Split-dose contrast in one pass
- *It depends on:* clinical question, prior CT, age, suspected bleeding or urine leak, known incidental mass, dose per pass
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: CT practice parameters; AAPM: CT scan protocols
- <sub>`radiol-048`, checked by an AI acting as a specialist</sub>

**Which radiation and scan length settings for this patient's CT?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Low-dose protocol / Standard protocol / Higher output for a large body / Shorter scan range
- *It depends on:* body size, age, clinical question, number of past scans, arms up or down
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: CT dose index registry; AAPM: CT protocol management
- <sub>`radiol-278`, draft</sub>

</details>

<details>
<summary><b>Scanner breakdown</b> (1)</summary>

**Divert, delay or use another scan when the only CT scanner goes down?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Divert time-critical ambulances / Transfer selected patients / Use MRI or ultrasound here / Hold stable patients
- *It depends on:* time-critical patients on the way, expected repair time, nearest working scanner, MRI or ultrasound on site, transfer risk
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* Joint Commission: emergency operations; Local policy
- <sub>`radiol-285`, draft</sub>

</details>

<details>
<summary><b>Scanner slots</b> (5)</summary>

**Which waiting inpatient should get the next free MRI slot?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Next slot now / Later today / Overnight or tomorrow / Swap to CT or ultrasound after a call
- *It depends on:* how the result changes care today, neurologic or infection risk, discharge waiting on the scan, readiness and screening form, hours already waited
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: MRI access and workflow; Local policy
- <sub>`radiol-262`, draft</sub>

**Bump a scheduled outpatient from CT for this unplanned hospital request?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Scan the hospital patient first / Keep the outpatient on time / Use a second scanner or site
- *It depends on:* urgency of the unplanned scan, harm to the outpatient from delay, contrast already given, other scanners free, travel distance
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`radiol-263`, draft</sub>

**Who gets the one MRI slot with anesthesia support this week?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Give this patient the slot / Try again awake with coaching / Transfer to a site with more sessions / Use another scan
- *It depends on:* urgency of the diagnosis, age and airway risk, failed awake attempts, other procedures that could share the anesthetic, time waiting
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: MRI sedation and anesthesia; ASA: anesthesia in MRI
- <sub>`radiol-264`, draft</sub>

**Which deadline should this scan request carry: now, today, within weeks or routine?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Now / Same day / Within one or two weeks / Routine list
- *It depends on:* clinical question, red flag symptoms, known cancer or infection, treatment waiting on the result, wording of the request
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Canadian Association of Radiologists: referral priority; ACR: appropriate timing of imaging
- <sub>`radiol-265`, draft</sub>

**Is this patient likely enough to miss an MRI booking to call ahead or offer a new time?**

- *When:* Triage · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Standard reminder / Personal call / Offer another time or a ride / Keep a standby patient ready
- *It depends on:* past missed visits, weeks since booking, distance and transport, language, phone contact working
- *AI:* ■ acts. Today: validated tools
- *Guidance to check:* Local policy
- *Documents:* [Artificial Intelligence Predictive Analytics in the Management of Outpatient MRI Appointment…](https://doi.org/10.2214/AJR.19.22594) (2020)
- <sub>`radiol-266`, draft</sub>

</details>

<details>
<summary><b>Sedation and procedure complications</b> (3)</summary>

**Is decline likely enough after an image-guided procedure to book an ICU or step-down bed?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Recovery area then ward / Step-down bed / ICU bed / Short-stay observation then home
- *It depends on:* blood loss or transfusion, sepsis before drainage, vasopressor need, heart and lung disease, sedation or anesthesia used, access site and sheath left in
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`radiol-247`, draft</sub>

**Give an antibiotic before this image-guided procedure?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No antibiotic / Single dose before the procedure / Dose before and a course after
- *It depends on:* clean or infected field, blocked bile or urine, past bile duct surgery or stent, implant placed, immune state, drug allergy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SIR: antibiotic prophylaxis in interventional radiology
- <sub>`radiol-226`, checked by an AI acting as a specialist</sub>

**CT, angiogram or pressure for back pain and low blood pressure after groin puncture?**

- *When:* Monitor · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* CT angiogram now / Straight to angiogram and covered stent / Pressure, reverse heparin and transfuse with close watch / Open repair
- *It depends on:* blood pressure and pulse, puncture above the ligament, heparin or lytic given, hemoglobin fall, groin swelling, hours since
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SIR: periprocedural bleeding and thrombotic risk
- <sub>`radiol-227`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Sedation for procedures</b> (1)</summary>

**Go ahead, drop the sedation or delay when a patient arrives for a drain having eaten?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Local numbing only / Delay to complete the fast / Go ahead with an anesthesia team
- *It depends on:* time and type of food, sepsis, depth of sedation planned, reflux or slow stomach, pain tolerance
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASA: preoperative fasting; SIR: procedural sedation
- <sub>`radiol-295`, draft</sub>

</details>

<details>
<summary><b>Shunt for portal hypertension</b> (5)</summary>

**Go ahead with a planned liver shunt when the heart echo is borderline?**

- *When:* Risk and prognosis · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Go ahead / Right heart catheter study first / Treat the heart and reassess / Drainage or transplant instead
- *It depends on:* ejection fraction, diastolic function, right heart pressure estimate, valve disease, kidney function, reason for the shunt
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AASLD: transjugular intrahepatic portosystemic shunt
- <sub>`radiol-228`, checked by an AI acting as a specialist</sub>

**Is the liver strong enough to survive a planned shunt for fluid build-up?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Go ahead / Transplant review first / Keep draining fluid / Comfort-focused care
- *It depends on:* bilirubin and INR, creatinine and sodium, age, past confusion, muscle loss, active infection
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AASLD: transjugular intrahepatic portosystemic shunt
- *Documents:* [ACR Appropriateness Criteria® Radiologic Management of Portal Hypertension](https://doi.org/10.1016/j.jacr.2021.02.013) (2021)
- <sub>`radiol-229`, checked by an AI acting as a specialist</sub>

**Is survival likely enough to offer a rescue liver shunt when variceal bleeding will not stop?**

- *When:* Risk and prognosis · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Rescue shunt now / Balloon or stent bridge while teams and family decide / Transfer to a transplant center / Comfort-focused care
- *It depends on:* lactate, MELD score and Child-Pugh class, number of failing organs, balloon or stent holding the bleed, transplant candidacy, patient's known wishes
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AASLD: portal hypertension and varices; ACR: Appropriateness Criteria on radiologic management of portal hypertension
- *Documents:* [AASLD Practice Guidance on risk stratification and management of portal hypertension and…](https://doi.org/10.1097/hep.0000000000000647) (2024); [ACR Appropriateness Criteria® Radiologic Management of Portal Hypertension](https://doi.org/10.1016/j.jacr.2021.02.013) (2021)
- <sub>`radiol-245`, draft</sub>

**Narrow a liver shunt when confusion keeps coming back?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* More medicine and trigger search / Narrow the shunt / Close the shunt / Transplant review
- *It depends on:* confusion grade, triggers treated, medicines tried, reason for shunt, pressure gradient, liver function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AASLD: transjugular intrahepatic portosystemic shunt
- <sub>`radiol-049`, checked by an AI acting as a specialist</sub>

**What next when liver tests and INR worsen fast in the days after a liver shunt?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* CT or ultrasound of liver blood flow / Narrow or close the shunt / Urgent transplant review / Supportive care and daily tests
- *It depends on:* liver artery and shunt flow, lactate, confusion, blood pressure, infection, transplant candidacy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AASLD: transjugular intrahepatic portosystemic shunt
- <sub>`radiol-230`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Spinal nerve compression</b> (3)</summary>

**Call in the MRI team tonight for possible cauda equina syndrome?**

- *When:* Choose tests · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* MRI tonight / Transfer for MRI / CT myelogram or CT if MRI is impossible / First morning MRI only when bladder scan and exam are reassuring
- *It depends on:* bladder scan volume, saddle or anal tone loss, leg weakness, time since onset, implants, surgeon on site
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: Appropriateness Criteria on low back pain
- *Documents:* [ACR Appropriateness Criteria® Low Back Pain: 2021 Update](https://doi.org/10.1016/j.jacr.2021.08.002) (2021)
- <sub>`radiol-050`, checked by an AI acting as a specialist</sub>

**Scan the whole spine or only the painful level when cord compression is suspected?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Whole spine without contrast / Whole spine with contrast / Painful level plus one quick whole-spine view
- *It depends on:* known cancer, level of numbness, fever or drug injection, pain at more than one level, bladder change, time the patient can lie flat
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: Appropriateness Criteria on myelopathy
- *Documents:* [ACR Appropriateness Criteria® Myelopathy: 2026 Update](https://doi.org/10.1016/j.jacr.2026.06.003) (2026)
- <sub>`radiol-231`, checked by an AI acting as a specialist</sub>

**What to do for suspected cord compression when MRI is unsafe or not available?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Transfer now to a hospital with MRI / CT myelogram / Contrast CT of the spine tonight / Surgeon decides on exam and plain CT
- *It depends on:* weakness and bladder signs, reason MRI is blocked, blood thinner and platelet count, spine metalwork, kidney function, transfer time
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: Appropriateness Criteria on myelopathy
- *Documents:* [ACR Appropriateness Criteria® Myelopathy: 2026 Update](https://doi.org/10.1016/j.jacr.2026.06.003) (2026)
- <sub>`radiol-232`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Spine and bone procedures</b> (2)</summary>

**Burn out a painful osteoid osteoma, or use anti-inflammatory pills?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Anti-inflammatory pills and wait / Heat ablation by needle / Focused ultrasound / Surgical removal
- *It depends on:* night pain, response to pills, side effects, distance to nerve or joint, certainty on CT, growth plate
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: focused ultrasound for osteoid osteoma
- <sub>`radiol-233`, checked by an AI acting as a specialist</sub>

**Get emergency imaging and a surgeon for new leg weakness after spine cement?**

- *When:* Monitor · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Emergency CT and spine surgeon / Emergency MRI for bleeding / Nerve root pain relief and recheck when strength is normal
- *It depends on:* weakness level, bladder control, cement in the canal on films, minutes since injection, anticoagulant use, pain pattern
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SIR: percutaneous vertebral augmentation
- <sub>`radiol-234`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Tracer shortage</b> (1)</summary>

**Who gets scanned when a delivery failure cuts the day's nuclear tracer supply?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Scan now with the limited supply / Use another tracer or test / Share a lower activity with longer imaging / Rebook first on the list
- *It depends on:* urgency, whether another test can answer, distance travelled, fasting or drug holds already done, treatment date
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SNMMI: radiopharmaceutical shortages
- <sub>`radiol-284`, draft</sub>

</details>

<details>
<summary><b>Tubes, ports and vein access</b> (3)</summary>

**Replace a kidney drain that fell out tonight, or wait until morning?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Replace tonight through the tract / New puncture tonight / Hold a catheter in the tract until morning / Ureteral stent instead
- *It depends on:* weeks since placement, single kidney, fever, creatinine, urine from the tract, ureter still blocked
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR/SIR/SPR: percutaneous nephrostomy
- *Documents:* [ACR-SIR-SPR Practice Parameter for the Performance of Percutaneous Nephrostomy](https://gravitas.acr.org/PPTS/GetDocumentView?docId=182) (2026)
- <sub>`radiol-235`, checked by an AI acting as a specialist</sub>

**Choose a port, arm line or tunneled line for months of vein treatment?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Implanted port / Arm line (PICC) / Tunneled chest line / Midline for shorter courses
- *It depends on:* length and frequency of use, drug that injures veins, eGFR and future dialysis, clot history, infection risk, daily life
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACR: Appropriateness Criteria on central venous access
- *Documents:* [ACR Appropriateness Criteria® Central Venous Access Device and Site Selection](https://doi.org/10.1016/j.jacr.2023.02.021) (2023)
- <sub>`radiol-236`, checked by an AI acting as a specialist</sub>

**Exchange this long-term bile or kidney drain now, or keep to the next planned date?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Exchange today / Bring the date forward / Keep the planned date / Flush and recheck
- *It depends on:* weeks since last change, leak or low output, fever, past early blockage, trips and holidays
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SIR: biliary and nephrostomy catheter care
- <sub>`radiol-298`, draft</sub>

</details>

<details>
<summary><b>Uterine fibroids</b> (3)</summary>

**Is this fibroid uterus suitable for embolization on MRI, or better treated another way?**

- *When:* Risk and prognosis · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Embolization / Myomectomy or hysterectomy / Focused ultrasound or radiofrequency treatment / Further work-up for possible cancer
- *It depends on:* fibroid position and stalk, size and number, enhancement, adenomyosis or suspicious features, wish for pregnancy, ovarian artery supply
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: Appropriateness Criteria on management of uterine fibroids; SIR: uterine artery embolization
- *Documents:* [ACR Appropriateness Criteria® Management of Uterine Fibroids: 2023 Update](https://doi.org/10.1016/j.jacr.2024.02.022) (2024); [Quality Improvement Guidelines for Uterine Artery Embolization for Symptomatic Leiomyomata](https://www.jvir.org/article/S1051-0443%2814%2900847-1/fulltext) (2024)
- <sub>`radiol-063`, checked by an AI acting as a specialist</sub>

**Offer embolization to a woman with fibroids who still hopes for pregnancy?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Surgical fibroid removal / Embolization after fertility counseling / Focused ultrasound or radiofrequency treatment / Medicine or watchful waiting
- *It depends on:* age and time to pregnancy, fibroid size and position, past surgery, ovarian reserve, fitness for surgery, her priorities
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: Appropriateness Criteria on management of uterine fibroids; ACOG: management of symptomatic uterine leiomyomas
- *Documents:* [ACR Appropriateness Criteria® Management of Uterine Fibroids: 2023 Update](https://doi.org/10.1016/j.jacr.2024.02.022) (2024)
- <sub>`radiol-237`, checked by an AI acting as a specialist</sub>

**Readmit a woman with fever and pain days after fibroid embolization?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home with pain and nausea medicine / Clinic review and MRI / Admit for antibiotics and gynecology review
- *It depends on:* days since procedure, temperature, pain control, discharge or passed tissue, white cell count, fibroid position near the cavity
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SIR: uterine artery embolization; ACOG: management of symptomatic uterine leiomyomas
- *Documents:* [Quality Improvement Guidelines for Uterine Artery Embolization for Symptomatic Leiomyomata](https://www.jvir.org/article/S1051-0443%2814%2900847-1/fulltext) (2024)
- <sub>`radiol-064`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Vein access for contrast</b> (2)</summary>

**Inject contrast through this small or hand vein line, or place another one?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Use this line / Lower the injection rate / Place a larger forearm line / Use ultrasound to place a line
- *It depends on:* line size and site, blood return and flush test, flow rate the scan needs, hard veins, urgency
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: contrast injection and extravasation; INS: vascular access for contrast
- *Documents:* [ACR Manual on Contrast Media](https://ACR.org/-/media/ACR/Files/Clinical-Resources/Contrast_Media.pdf) (2025)
- <sub>`radiol-275`, draft</sub>

**Call the vascular access team after failed needle tries before a contrast CT, or go without contrast?**

- *When:* Dose and deliver · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Call the access team / Use a rated central line or port / Scan without contrast / Change to ultrasound or MRI
- *It depends on:* number of failed tries, urgency, value of contrast for the question, existing central line or port, ultrasound skill on site
- *AI:* ● recommends. Today: early research
- *Guidance to check:* INS: escalation of vascular access; ACR: contrast administration
- <sub>`radiol-276`, draft</sub>

</details>

<details>
<summary><b>Vena cava filter</b> (4)</summary>

**Place a vena cava filter before major surgery in a person with a past clot but none now?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No filter, preventive heparin and compression / Compression devices and leg ultrasound checks / Filter with a removal date
- *It depends on:* months since the last clot, heparin allowed after surgery, type of surgery, lung reserve, plan for removal
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SIR: vena cava filters in venous thromboembolism
- *Documents:* [Society of Interventional Radiology Clinical Practice Guideline for Inferior Vena Cava Filters…](https://doi.org/10.1016/j.jvir.2020.06.014) (2020)
- <sub>`radiol-238`, checked by an AI acting as a specialist</sub>

**Place a vena cava filter when blood thinners must stop soon after a clot?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Filter with removal date / Restart blood thinner early / Watch with repeat leg ultrasound
- *It depends on:* days since clot, clot in lungs or legs, bleeding site, how long blood thinner is off, heart and lung reserve
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SIR: vena cava filters in venous thromboembolism
- *Documents:* [Society of Interventional Radiology Clinical Practice Guideline for Inferior Vena Cava Filters…](https://doi.org/10.1016/j.jvir.2020.06.014) (2020)
- <sub>`radiol-051`, checked by an AI acting as a specialist</sub>

**Which treatment when a vena cava filter is full of clot?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Blood thinner and repeat scan / Catheter clot removal / Remove the filter with a small clot in it / Leave and treat symptoms
- *It depends on:* leg swelling, amount of clot in the filter, lung clot symptoms, kidney function, bleeding risk, filter still needed
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SIR: vena cava filters in venous thromboembolism
- *Documents:* [Society of Interventional Radiology Clinical Practice Guideline for Inferior Vena Cava Filters…](https://doi.org/10.1016/j.jvir.2020.06.014) (2020)
- <sub>`radiol-239`, checked by an AI acting as a specialist</sub>

**Take out a vena cava filter now, or leave it in?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Remove now / Set a new review date / Leave permanently with follow-up
- *It depends on:* why it was placed, blood thinner restarted, time in place, tilt or clot in filter, life expectancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: removal of retrievable vena cava filters; SIR: vena cava filters in venous thromboembolism
- *Documents:* [Society of Interventional Radiology Clinical Practice Guideline for Inferior Vena Cava Filters…](https://doi.org/10.1016/j.jvir.2020.06.014) (2020)
- <sub>`radiol-052`, checked by an AI acting as a specialist</sub>

</details>

## Documents behind this page

166 of 296 decisions name a document. When one of these changes, the decisions that use it need another look.

<details>
<summary>See all 106 documents</summary>

| Document | From | Decisions | How far AI read it |
| :--- | :--- | ---: | :--- |
| [ACR Manual on Contrast Media](https://ACR.org/-/media/ACR/Files/Clinical-Resources/Contrast_Media.pdf) (2025) | ACR | 12 | AI saw it only in search results |
| [American College of Radiology Manual on MR Safety: 2024 Update and Revisions](https://doi.org/10.1148/radiol.241405) (2025) | ACR | 8 | AI read the summary |
| [Society of Interventional Radiology Quality Improvement Standards for Percutaneous Cholecystostomy and Percutaneous Transhepatic Biliary Interventions](https://doi.org/10.1016/j.jvir.2020.07.015) (2020) | SIR | 8 | AI saw it only in search results |
| [ACR Lung-RADS v2022: Assessment Categories and Management Recommendations](https://doi.org/10.1016/j.jacr.2023.09.009) (2024) | ACR | 5 | AI read the summary |
| [KDOQI Clinical Practice Guideline for Vascular Access: 2019 Update](https://doi.org/10.1053/j.ajkd.2019.12.001) (2020) | NKF | 5 | AI read the summary |
| [AASLD Practice Guidance on prevention, diagnosis, and treatment of hepatocellular carcinoma](https://doi.org/10.1097/hep.0000000000000466) (2023) | AASLD | 4 | AI opened the full text |
| [ACR Appropriateness Criteria® Indolent Lung Cancer](https://doi.org/10.1016/j.jacr.2026.07.003) (2026) | ACR | 4 | AI opened the full text |
| [ACR Appropriateness Criteria® Management of Liver Cancer: 2022 Update](https://doi.org/10.1016/j.jacr.2022.09.005) (2022) | ACR | 4 | AI read the summary |
| [ACR Appropriateness Criteria® Radiologic Management of Pulmonary Nodules and Masses: Update 2025](https://doi.org/10.1016/j.jacr.2026.01.027) (2026) | ACR | 4 | AI read the summary |
| [Navigating Contrast Media Hypersensitivity: Insights From the 2025 ACR-AAAAI Consensus and the 2022 Korean Guidelines](https://doi.org/10.3348/kjr.2025.1000) (2025) | Korean J Radiol editorial | 4 | AI opened the full text |
| [Society of Interventional Radiology Clinical Practice Guideline for Inferior Vena Cava Filters in the Treatment of Patients with Venous Thromboembolic Disease: Developed in collaboration with the American College of Cardiology, American College of Chest Physicians, American College of Surgeons Committee on Trauma, American Heart Association, Society for Vascular Surgery, and Society for Vascular Medicine](https://doi.org/10.1016/j.jvir.2020.06.014) (2020) | SIR | 4 | AI read the summary |
| [Society of Interventional Radiology Consensus Guidelines for the Periprocedural Management of Thrombotic and Bleeding Risk in Patients Undergoing Percutaneous Image-Guided Interventions-Part II: Recommendations: Endorsed by the Canadian Association for Interventional Radiology and the Cardiovascular and Interventional Radiological Society of Europe](https://doi.org/10.1016/j.jvir.2019.04.017) (2019) | SIR | 4 | AI saw it only in search results |
| [Society of Interventional Radiology Quality Improvement Standards for Image-Guided Percutaneous Drainage and Aspiration of Abscesses and Fluid Collections](https://doi.org/10.1016/j.jvir.2019.12.001) (2020) | SIR | 4 | AI saw it only in search results |
| [Society of Interventional Radiology Quality Improvement Standards for Percutaneous Transcatheter Embolization](https://doi.org/10.1016/j.jvir.2020.10.022) (2021) | SIR | 4 | AI saw it only in search results |
| [2016 American Thyroid Association Guidelines for Diagnosis and Management of Hyperthyroidism and Other Causes of Thyrotoxicosis](https://doi.org/10.1089/thy.2016.0229) (2016) | ATA | 3 | AI read the summary |
| [2022 ACC/AHA Guideline for the Diagnosis and Management of Aortic Disease: A Report of the American Heart Association/American College of Cardiology Joint Committee on Clinical Practice Guidelines](https://doi.org/10.1161/cir.0000000000001106) (2022) | ACC/AHA | 3 | AI opened the full text |
| [ACR Appropriateness Criteria® Female Breast Cancer Screening: 2025 Update](https://doi.org/10.1016/j.jacr.2025.08.044) (2025) | ACR | 3 | AI read the summary |
| [Guidelines for Management of Incidental Pulmonary Nodules Detected on CT Images: From the Fleischner Society 2017](https://doi.org/10.1148/radiol.2017161659) (2017) | Fleischner Society | 3 | AI read the summary |
| [ACG Clinical Guideline: Focal Liver Lesions](https://doi.org/10.14309/ajg.0000000000002857) (2024) | ACG | 2 | AI read the summary |
| [ACR Appropriateness Criteria® Diffuse Lung Disease: 2026 Update](https://doi.org/10.1016/j.jacr.2026.07.004) (2026) | ACR | 2 | AI read the summary |
| [ACR Appropriateness Criteria® Management of Uterine Fibroids: 2023 Update](https://doi.org/10.1016/j.jacr.2024.02.022) (2024) | ACR | 2 | AI read the summary |
| [ACR Appropriateness Criteria® Myelopathy: 2026 Update](https://doi.org/10.1016/j.jacr.2026.06.003) (2026) | ACR | 2 | AI read the summary |
| [ACR Appropriateness Criteria® Palpable Breast Masses: 2022 Update](https://doi.org/10.1016/j.jacr.2023.02.013) (2023) | ACR | 2 | AI read the summary |
| [ACR Appropriateness Criteria® Pretreatment Detection, Surveillance, and Staging of Prostate Cancer: 2022 Update](https://doi.org/10.1016/j.jacr.2023.02.010) (2023) | ACR | 2 | AI read the summary |
| [ACR Appropriateness Criteria® Radiologic Management of Lower Gastrointestinal Tract Bleeding: 2021 Update](https://doi.org/10.1016/j.jacr.2021.02.018) (2021) | ACR | 2 | AI read the summary |
| [ACR Appropriateness Criteria® Radiologic Management of Mesenteric Ischemia: 2022 Update](https://doi.org/10.1016/j.jacr.2022.09.006) (2022) | ACR | 2 | AI read the summary |
| [ACR Appropriateness Criteria® Radiologic Management of Portal Hypertension](https://doi.org/10.1016/j.jacr.2021.02.013) (2021) | ACR | 2 | AI read the summary |
| [ACR Appropriateness Criteria® Right Upper Quadrant Pain: 2022 Update](https://doi.org/10.1016/j.jacr.2023.02.011) (2023) | ACR | 2 | AI read the summary |
| [ACR Appropriateness Criteria® Screening, Locoregional Assessment, and Surveillance of Pancreatic Ductal Adenocarcinoma: 2025 Update](https://doi.org/10.1016/j.jacr.2025.08.037) (2025) | ACR | 2 | AI read the summary |
| [ACR Appropriateness Criteria® Suspected Physical Abuse-Child: Update 2025](https://doi.org/10.1016/j.jacr.2026.02.017) (2026) | ACR | 2 | AI read the summary |
| [CAD-RADS™ 2.0 - 2022 Coronary Artery Disease-Reporting and Data System: An Expert Consensus Document of the Society of Cardiovascular Computed Tomography (SCCT), the American College of Cardiology (ACC), the American College of Radiology (ACR), and the North America Society of Cardiovascular Imaging (NASCI)](https://doi.org/10.1016/j.jcct.2022.07.002) (2022) | SCCT/ACC/ACR/NASCI | 2 | AI read the summary |
| [Quality Improvement Guidelines for Uterine Artery Embolization for Symptomatic Leiomyomata](https://www.jvir.org/article/S1051-0443%2814%2900847-1/fulltext) (2024) | SIR | 2 | AI saw it only in search results |
| [Use of Intravenous Gadolinium-based Contrast Media in Patients with Kidney Disease: Consensus Statements from the American College of Radiology and the National Kidney Foundation](https://doi.org/10.1148/radiol.2020202903) (2021) | ACR/NKF | 2 | AI read the summary |
| [Use of Intravenous Iodinated Contrast Media in Patients with Kidney Disease: Consensus Statements from the American College of Radiology and the National Kidney Foundation](https://doi.org/10.1148/radiol.2019192094) (2020) | ACR/NKF | 2 | AI read the summary |
| [Y-90 Resin Microspheres Receive FDA Approval for the Treatment of Unresectable HCC](https://ascopost.com/news/july-2025/y-90-resin-microspheres-receive-fda-approval-for-the-treatment-of-unresectable-hcc/) (2025) | FDA (via ASCO Post) | 2 | AI read the summary |
| [2023 ACC Expert Consensus Decision Pathway on Comprehensive Multidisciplinary Care for the Patient With Cardiac Amyloidosis: A Report of the American College of Cardiology Solution Set Oversight Committee](https://doi.org/10.1016/j.jacc.2022.11.022) (2023) | ACC | 1 | AI saw it only in search results |
| [2026 AHA/ACC/ACCP/ACEP/CHEST/SCAI/SHM/SIR/SVM/SVN Guideline for the Evaluation and Management of Acute Pulmonary Embolism in Adults: A Report of the American College of Cardiology/American Heart Association Joint Committee on Clinical Practice Guidelines](https://doi.org/10.1161/cir.0000000000001415) (2026) | AHA/ACC and partners | 1 | AI read the summary |
| [2026 Guideline for the Early Management of Patients With Acute Ischemic Stroke: A Guideline From the American Heart Association/American Stroke Association](https://doi.org/10.1161/str.0000000000000513) (2026) | AHA/ASA | 1 | AI read the summary |
| [A Society of Interventional Radiology Practice Guidance Document on Percutaneous Arteriovenous Fistulae for Dialysis Access](https://www.jvir.org/article/S1051-0443%2825%2900539-1/fulltext) (2025) | SIR | 1 | AI saw it only in search results |
| [AASLD Practice Guidance on risk stratification and management of portal hypertension and varices in cirrhosis](https://doi.org/10.1097/hep.0000000000000647) (2024) | AASLD | 1 | AI saw it only in search results |
| [ACG Clinical Guideline: Management of Crohn's Disease in Adults](https://doi.org/10.14309/ajg.0000000000003465) (2025) | ACG | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Breast Imaging During Lactation](https://doi.org/10.1016/j.jacr.2026.03.002) (2026) | ACR | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Breast Imaging During Pregnancy](https://doi.org/10.1016/j.jacr.2025.08.045) (2025) | ACR | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Breast Implant Evaluation: Update 2025](https://doi.org/10.1016/j.jacr.2026.01.013) (2026) | ACR | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Central Venous Access Device and Site Selection](https://doi.org/10.1016/j.jacr.2023.02.021) (2023) | ACR | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Cerebrovascular Diseases-Aneurysm, Vascular Malformation, and Subarachnoid Hemorrhage](https://doi.org/10.1016/j.jacr.2021.08.012) (2021) | ACR | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Cerebrovascular Diseases-Stroke and Stroke-Related Conditions](https://doi.org/10.1016/j.jacr.2024.02.015) (2024) | ACR | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Delayed Fracture Healing](https://doi.org/10.1016/j.jacr.2026.11.015) (2026) | ACR | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Hearing Loss and/or Vertigo](https://doi.org/10.1016/j.jacr.2018.09.020) (2018) | ACR | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Imaging After Total Hip Arthroplasty](https://doi.org/10.1016/j.jacr.2023.08.015) (2023) | ACR | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Imaging for Pulmonary Embolism, Known Clot](https://doi.org/10.1016/j.jacr.2025.02.028) (2025) | ACR | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Imaging of Invasive Breast Cancer](https://doi.org/10.1016/j.jacr.2024.02.021) (2024) | ACR | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Indeterminate Renal Mass](https://doi.org/10.1016/j.jacr.2020.09.010) (2020) | ACR | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Low Back Pain: 2021 Update](https://doi.org/10.1016/j.jacr.2021.08.002) (2021) | ACR | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Male Breast Cancer Screening](https://doi.org/10.1016/j.jacr.2025.08.040) (2025) | ACR | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Management of Acute Pulmonary Embolism](https://doi.org/10.1016/j.jacr.2025.08.039) (2025) | ACR | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Management of Vertebral Compression Fractures: 2022 Update](https://doi.org/10.1016/j.jacr.2023.02.015) (2023) | ACR | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Monitoring Response to Neoadjuvant Systemic Therapy for Breast Cancer: 2022 Update](https://doi.org/10.1016/j.jacr.2023.02.016) (2023) | ACR | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Neck Mass-Adenopathy](https://doi.org/10.1016/j.jacr.2019.02.025) (2019) | ACR | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Parathyroid Adenoma](https://doi.org/10.1016/j.jacr.2021.08.013) (2021) | ACR | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Right Lower Quadrant Pain: 2022 Update](https://doi.org/10.1016/j.jacr.2022.09.011) (2022) | ACR | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Staging and Follow-Up of Primary Liver Cancer](https://doi.org/10.1016/j.jacr.2025.08.032) (2025) | ACR | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Supplemental Breast Cancer Screening Based on Breast Density: 2024 Update](https://doi.org/10.1016/j.jacr.2025.02.023) (2025) | ACR | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Suspected Primary Bone Tumors: 2024 Update](https://doi.org/10.1016/j.jacr.2025.02.020) (2025) | ACR (radiology) | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Suspected Spine Infection](https://doi.org/10.1016/j.jacr.2021.09.001) (2021) | ACR | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Suspected and Known Renal or Splanchnic Artery Aneurysm](https://doi.org/10.1016/j.jacr.2026.02.030) (2026) | ACR | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Vision Loss](https://doi.org/10.1016/j.jacr.2025.08.030) (2025) | ACR | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Vomiting in Infants](https://doi.org/10.1016/j.jacr.2020.09.002) (2020) | ACR | 1 | AI read the summary |
| [ACR-SIR-SPR Practice Parameter for the Performance of Percutaneous Nephrostomy](https://gravitas.acr.org/PPTS/GetDocumentView?docId=182) (2026) | ACR/SIR/SPR | 1 | AI saw it only in search results |
| [ASPEN Safe Practices for Enteral Nutrition Therapy (Formula: see text)](https://doi.org/10.1177/0148607116673053) (2017) | ASPEN | 1 | AI read the summary |
| [Advancing Theranostics in Alzheimer Disease: FDA Approval of Amyloid-beta PET Drugs for Selection of Patients for Amyloid-beta-Directed Therapies and Other Labeling Updates](https://jnm.snmjournals.org/content/67/6/846) (2026) | FDA (journal report) | 1 | AI saw it only in search results |
| [Ambelvist (gadoquatrane) prescribing information](https://www.accessdata.fda.gov/drugsatfda_docs/label/2026/219627Orig1s000lbl.pdf) (2026) | FDA | 1 | AI saw it only in search results |
| [Appendix to the Society of Interventional Radiology Consensus Guidelines for the Periprocedural Management of Thrombotic and Bleeding Risk in Patients Undergoing Percutaneous Image-Guided Interventions: Pediatric Considerations](https://doi.org/10.1016/j.jvir.2022.07.006) (2022) | SIR | 1 | AI read the summary |
| [Artificial Intelligence Predictive Analytics in the Management of Outpatient MRI Appointment No-Shows](https://doi.org/10.2214/AJR.19.22594) (2020) | AJR Am J Roentgenol | 1 | AI read the summary |
| [Battery Ingestion Triage and Treatment Guideline](https://www.poison.org:443/battery/guideline) (2018) | National Capital Poison Center | 1 | AI saw it only in search results |
| [BoneView 1.1-US 510(k) K222176](https://www.accessdata.fda.gov/cdrh_docs/pdf22/K222176.pdf) (2023) | FDA | 1 | AI saw it only in search results |
| [Bosniak Classification of Cystic Renal Masses, Version 2019: An Update Proposal and Needs Assessment](https://doi.org/10.1148/radiol.2019182646) (2019) | Bosniak working group | 1 | AI read the summary |
| [CT Colonography Reporting and Data System (C-RADS): Version 2023 Update.](https://doi.org/10.1148/radiol.232007) (2024) | C-RADS committee | 1 | AI read the summary |
| [Diagnosis and Management of Cerebral Venous Thrombosis: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/str.0000000000000456) (2024) | AHA | 1 | AI read the summary |
| [Evaluation and management of blunt cerebrovascular injury: A practice management guideline from the Eastern Association for the Surgery of Trauma](https://doi.org/10.1097/ta.0000000000002668) (2020) | EAST | 1 | AI read the summary |
| [Evaluation of individuals with pulmonary nodules: when is it lung cancer? Diagnosis and management of lung cancer, 3rd ed: American College of Chest Physicians evidence-based clinical practice guidelines](https://doi.org/10.1378/chest.12-2351) (2013) | CHEST | 1 | AI read the summary |
| [FDA approves lutetium Lu 177 vipivotide tetraxetan with androgen receptor pathway inhibitor therapy for metastatic androgen pathway modulation-naive or -sensitive prostate cancer](https://www.fda.gov/drugs/resources-information-approved-drugs/fda-approves-lutetium-lu-177-vipivotide-tetraxetan-androgen-receptor-pathway-inhibitor-therapy) (2026) | FDA | 1 | AI read the summary |
| [Fibrotic Interstitial Lung Diseases: CAR/CSTR Practice Guidelines for HRCT Diagnosis](https://doi.org/10.1177/08465371261486850) (2026) | CAR/CSTR | 1 | AI read the summary |
| [Guidelines for Monitoring and Management of Pediatric Patients Before, During, and After Sedation for Diagnostic and Therapeutic Procedures](https://doi.org/10.1542/peds.2019-1000) (2019) | AAP | 1 | AI read the summary |
| [Hyperbaric Treatment of Air or Gas Embolism: Current Recommendations](https://pubmed.ncbi.nlm.nih.gov/40249721/) (2025) | UHMS | 1 | AI read the summary |
| [Lantheus wins FDA approval for tau PET imaging agent](https://www.auntminnie.com/industry-news/regulatory/fda?page=1) (2026) | FDA (news report) | 1 | AI saw it only in search results |
| [Locoregional Therapy of Hepatocellular Carcinoma: Reporting Recommendations from the Liver Imaging Reporting and Data System and Society of Interventional Radiology Reporting Committees to Improve Assessment of Response](https://doi.org/10.1016/j.jvir.2023.07.032) (2023) | LI-RADS/SIR | 1 | AI saw it only in search results |
| [Management of Incidental Adrenal Masses: A White Paper of the ACR Incidental Findings Committee](https://doi.org/10.1016/j.jacr.2017.05.001) (2017) | ACR | 1 | AI read the summary |
| [Management of Incidentally Discovered Pineal Cyst on CT and MRI: Recommendations from the ACR Incidental Findings Committee](https://doi.org/10.1016/j.jacr.2025.09.006) (2026) | ACR | 1 | AI read the summary |
| [Management of Patients With Acute Lower Gastrointestinal Bleeding: An Updated ACG Guideline](https://doi.org/10.14309/ajg.0000000000002130) (2023) | ACG | 1 | AI read the summary |
| [Managing incidental thyroid nodules detected on imaging: white paper of the ACR Incidental Thyroid Findings Committee](https://doi.org/10.1016/j.jacr.2014.09.038) (2015) | ACR | 1 | AI read the summary |
| [NCCN Guidelines® Insights: Neuroendocrine and Adrenal Tumors, Version 2.2026](https://doi.org/10.6004/jnccn.2026.0056) (2026) | NCCN | 1 | AI read the summary |
| [NI-RADS in posttreatment head and neck cancer surveillance: a framework for standardized imaging with clinical impact](https://doi.org/10.1186/s40644-026-00989-y) (2026) | Review of ACR NI-RADS | 1 | AI read the summary |
| [PI-QUAL version 2: an update of a standardised scoring system for the assessment of image quality of prostate MRI](https://doi.org/10.1007/s00330-024-10795-4) (2024) | PI-QUAL group | 1 | AI read the summary |
| [Prognostic Role of Albumin, Bilirubin, and ALBI Scores: Analysis of 1000 Patients with Hepatocellular Carcinoma Undergoing Radioembolization.](https://doi.org/10.3390/cancers11060879) (2019) | Radioembolization cohort authors | 1 | AI read the summary |
| [Quantitative Coronary Plaque Analysis in Clinical Practice: 2025 ACC Scientific Statement](https://www.acc.org/guidelines/guidelines/2025/12/17/15/14/quantitative-coronary-plaque-analysis-in-clinical-practice) (2025) | ACC | 1 | AI saw it only in search results |
| [Resource Guide: Surgical Management of Benign or High-Risk Lesions](https://www.breastsurgeons.org/docs/statements/asbrs-high-risk-lesions.pdf) (2024) | American Society of Breast Surgeons | 1 | AI saw it only in search results |
| [SCMR expert consensus statement for cardiovascular magnetic resonance of patients with a cardiac implantable electronic device](https://doi.org/10.1016/j.jocmr.2024.100995) (2024) | SCMR | 1 | AI saw it only in search results |
| [SIR Practice Guidance Document on Venous-Origin Chronic Pelvic Pain in Women](https://www.jvir.org/article/S1051-0443%2825%2900794-8/fulltext) (2026) | SIR | 1 | AI saw it only in search results |
| [Screening for Osteoporosis to Prevent Fractures: US Preventive Services Task Force Recommendation Statement](https://doi.org/10.1001/jama.2024.27154) (2025) | USPSTF | 1 | AI read the summary |
| [Significance of Image Reconstruction Parameters for Future Lung Cancer Risk Prediction Using Low-Dose Chest Computed Tomography and the Open-Access Sybil Algorithm.](https://doi.org/10.1097/RLI.0000000000001131) (2025) | Sybil developers | 1 | AI read the summary |
| [Society of Interventional Radiology Multidisciplinary Position Statement on Percutaneous Ablation of Non-small Cell Lung Cancer and Metastatic Disease to the Lungs: Endorsed by the Canadian Association for Interventional Radiology, the Cardiovascular and Interventional Radiological Society of Europe, and the Society of Interventional Oncology](https://doi.org/10.1016/j.jvir.2021.04.024) (2021) | SIR | 1 | AI read the summary |
| [Symptom Management for Well-Differentiated Gastroenteropancreatic Neuroendocrine Tumors: ASCO Guideline](https://doi.org/10.1200/op-25-00133) (2026) | ASCO | 1 | AI read the summary |
| [Systemic Therapy for Tumor Control in Metastatic Well-Differentiated Gastroenteropancreatic Neuroendocrine Tumors: ASCO Guideline](https://doi.org/10.1200/jco.23.01529) (2023) | ASCO | 1 | AI read the summary |
| [Toward robust mammography-based models for breast cancer risk.](https://doi.org/10.1126/scitranslmed.aba4373) (2021) | Mirai developers | 1 | AI read the summary |
| [Updated Appropriate Use Criteria for Amyloid and Tau PET: A Report from the Alzheimer's Association and Society for Nuclear Medicine and Molecular Imaging Workgroup](https://doi.org/10.2967/jnumed.124.268756) (2025) | Alzheimer's Association/SNMMI | 1 | AI opened the full text |

</details>

## Shared with other specialties

These decisions come up here too. Each is kept once, on the page of the specialty that usually makes it.

- Add catheter or clot-dissolving treatment to anticoagulation for a lung clot with right heart strain? ([Cardiology](cardiology.md))
- Is a moderate narrowing on CT coronary angiography limiting blood flow enough for catheterization? ([Cardiology](cardiology.md))
- Order CT angiography or plan colonoscopy for heavy rectal bleeding? ([Emergency medicine](emergency-medicine.md))
- Biopsy this thyroid nodule or follow it with ultrasound? ([Endocrinology and diabetes](endocrinology-and-diabetes.md))
- Which hormone tests or repeat imaging does an adrenal mass found by chance need? ([Endocrinology and diabetes](endocrinology-and-diabetes.md))
- Biopsy the liver through the skin, through the neck vein, or not at all when blood tests leave doubt? ([Gastroenterology and liver](gastroenterology-and-liver.md))
- Offer an early shunt (TIPS) within days of controlling a variceal bleed? ([Gastroenterology and liver](gastroenterology-and-liver.md))
- Watch, sample or remove an incidental pancreatic cyst? ([Gastroenterology and liver](gastroenterology-and-liver.md))
- Which treatment for bleeding stomach varices? ([Gastroenterology and liver](gastroenterology-and-liver.md))
- Embolize or pack the pelvis first when a pelvic fracture causes shock? ([General surgery and trauma](general-surgery-and-trauma.md))
- Get an urgent contrast study or go straight to surgery for green vomiting in a newborn? ([General surgery and trauma](general-surgery-and-trauma.md))
- Observe, embolize or remove the spleen after blunt spleen injury in an adult? ([General surgery and trauma](general-surgery-and-trauma.md))
- Operate or observe when breast needle biopsy shows atypia or lobular change? ([General surgery and trauma](general-surgery-and-trauma.md))
- Clear the clot now for a tense, blue, painful leg from a massive vein clot? ([Heart, chest and vascular surgery](heart-chest-and-vascular-surgery.md))
- Stent a blocked iliac vein for a swollen or ulcerated leg years after a clot? ([Heart, chest and vascular surgery](heart-chest-and-vascular-surgery.md))
- Add middle meningeal artery embolization to drainage of a chronic subdural hematoma? ([Neurosurgery and spine](neurosurgery-and-spine.md))
- Is new enhancement on MRI after chemoradiation true tumor growth or treatment effect? ([Neurosurgery and spine](neurosurgery-and-spine.md))
- Send an ovarian mass to a gynecologic oncologist, or watch with repeat ultrasound? ([Obstetrics and gynecology](obstetrics-and-gynecology.md))
- Which treatment to add to hormone therapy plus an androgen pathway drug in new metastatic prostate cancer? ([Oncology](oncology.md))
- Scan the neck arteries tonight for a new small pupil with a slightly droopy lid? ([Ophthalmology](ophthalmology.md))
- Offer a nerve or artery procedure for knee arthritis pain when replacement is unsafe or unwanted? ([Orthopedics and sports medicine](orthopedics-and-sports-medicine.md))
- Offer cement augmentation for a painful osteoporotic spine fracture? ([Orthopedics and sports medicine](orthopedics-and-sports-medicine.md))
- Which scan first when pulmonary embolism is suspected in pregnancy? ([Pulmonology and sleep](pulmonology-and-sleep.md))
- Which step for milky chest fluid when diet and drainage do not stop the leak? ([Pulmonology and sleep](pulmonology-and-sleep.md))
- Drain an infected, blocked kidney tonight by stent or nephrostomy tube? ([Urology](urology.md))
- Order a prostate-specific PET scan or CT and bone scan to stage new higher-risk prostate cancer? ([Urology](urology.md))
- Remove, ablate or watch a solid kidney mass under 4 cm? ([Urology](urology.md))
- Which procedure for bothersome urinary symptoms from an enlarged prostate? ([Urology](urology.md))
