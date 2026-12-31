# Radiology

[← Rehabilitation medicine](rehabilitation-medicine.md) · [All specialties](../README.md#explore-the-37-specialties) · [Pathology and laboratory →](pathology-and-laboratory.md)

[Who is working on this: hospitals, code and data](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/landscape/specialties/radiology.md)

**64 decisions across 35 clinical problems.** Open a problem to see its decisions, in order of care.

🟦 AI acts, clinician audits: 0 · 🟡 AI suggests, clinician confirms: 43 · 🔺 Clinician decides: 21

> Drafted and checked by AI agents. No clinician has reviewed this page. Don't use it for patient care.

<details>
<summary><b>Abscess drain</b> (1)</summary>

**🟡 Take out an abscess drain now that the output has fallen?**

- *When:* Monitor
- *Options:* Remove / Flush and image the tube / Reposition or enlarge / Keep and recheck
- *It depends on:* daily output, fever and white cell count, cavity on scan, fluid color, suspected bowel leak, tube blocked
- *AI today:* Early research
- *Guidance to check:* SIR: percutaneous drainage of abscesses and fluid collections
- <sub>`radiol-001`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Acute abdomen</b> (1)</summary>

**🔺 Does gas in the bowel wall on CT mean dying bowel that needs surgery now?**

- *When:* Diagnose
- *Options:* Call surgeon now / CT angiogram if vessels unseen / Close watch when patient is well
- *It depends on:* lactate, tenderness, bowel enhancement, gas in liver veins, blocked artery, steroid or chemotherapy use
- *AI today:* Early research
- *Guidance to check:* ACR: Appropriateness Criteria on acute mesenteric ischemia
- <sub>`radiol-002`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Biliary drainage</b> (3)</summary>

**🔺 Drain infected blocked bile ducts by endoscopy or through the liver tonight?**

- *When:* Choose treatment
- *Options:* Endoscopic drainage / Drain through the liver / Antibiotics with drainage within a day
- *It depends on:* blood pressure and organ failure, level of blockage, gut anatomy altered by surgery, clotting and blood thinners, ascites, endoscopy team access
- *AI today:* Validated tools
- *Guidance to check:* ASGE: endoscopy in cholangitis; SIR: percutaneous biliary drainage
- <sub>`radiol-003`, reviewed by an AI specialist</sub>

**🟡 Drain one liver lobe or both for a cancer blocking the bile ducts at the liver hilum?**

- *When:* Choose treatment
- *Options:* Drain the larger healthy lobe / Drain both lobes / Endoscopic stent first / No drainage
- *It depends on:* level of blockage, volume of each lobe, shrunken lobe or blocked portal vein, infection, planned surgery or chemotherapy, bilirubin
- *AI today:* Early research
- *Guidance to check:* SIR: percutaneous biliary drainage; NCCN: biliary tract cancers
- <sub>`radiol-053`, draft</sub>

**🟡 Take out, internalize or keep a biliary drain once the infection has settled?**

- *When:* Hand over and follow up
- *Options:* Convert to internal stent / Cap trial then remove / Keep with routine exchange
- *It depends on:* cause of blockage, tube study result, output and bilirubin trend, planned surgery, leak around the tube, life expectancy
- *AI today:* Early research
- *Guidance to check:* SIR: percutaneous biliary drainage
- <sub>`radiol-054`, draft</sub>

</details>

<details>
<summary><b>Bone and joint injury</b> (2)</summary>

**🟡 Does this limb X-ray of an adult or child over 2 show a subtle fracture that needs splinting?**

- *When:* Diagnose
- *Options:* Splint and refer / CT or MRI / Repeat X-ray later / Treat as sprain
- *It depends on:* software box, point of tenderness, weight bearing, growth plates, views taken, old injury
- *AI today:* Authorized product, such as BoneView
- *Guidance to check:* ACR: Appropriateness Criteria on acute trauma imaging
- <sub>`radiol-004`, reviewed by an AI specialist</sub>

**🟡 Send an unexpected bone lesion to a sarcoma center, or leave it alone?**

- *When:* Diagnose
- *Options:* No follow-up / Repeat X-ray / MRI / Sarcoma center before any biopsy
- *It depends on:* age, edge pattern, cortex damage, pain at night, cancer history, soft tissue mass
- *AI today:* Validated tools
- *Guidance to check:* ACR: Appropriateness Criteria on primary bone tumors; NCCN: bone cancer
- <sub>`radiol-005`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Breast imaging</b> (5)</summary>

**🟡 Add another test to mammography for a woman with very dense breasts?**

- *When:* Prevent and screen
- *Options:* 3D mammography alone / Add full or abbreviated MRI / Add contrast mammography / Add ultrasound
- *It depends on:* breast density, lifetime risk, gene variant, prior chest radiation, worry about false alarms, access and cost
- *AI today:* Validated tools
- *Guidance to check:* ACR: Appropriateness Criteria on supplemental breast screening by density; ACOG: management of dense breasts
- <sub>`radiol-006`, reviewed by an AI specialist</sub>

**🟡 Start yearly breast MRI early for a woman with a gene variant or past chest radiation?**

- *When:* Prevent and screen
- *Options:* Yearly MRI now / MRI plus mammography from 30 / Contrast mammography when MRI is not possible / Average-risk schedule
- *It depends on:* gene variant, age at chest radiation, lifetime risk estimate, age of youngest affected relative, current age, pregnancy or breastfeeding
- *AI today:* Validated tools
- *Guidance to check:* ACR: breast cancer screening in women at higher-than-average risk; NCCN: breast cancer screening and diagnosis
- <sub>`radiol-055`, draft</sub>

**🟡 Recall a woman from screening for a possible finding on 3D mammography?**

- *When:* Diagnose
- *Options:* Return to routine screening / Recall for extra views and ultrasound / Get older films before deciding
- *It depends on:* software mark and score, change from prior films, seen on two views, density, breast symptoms, family history
- *AI today:* Authorized product, such as Lunit INSIGHT DBT
- *Guidance to check:* ACR: BI-RADS
- <sub>`radiol-007`, reviewed by an AI specialist</sub>

**🟡 Is this breast lump in a woman 22 or over suspicious enough on ultrasound to biopsy?**

- *When:* Diagnose
- *Options:* Core needle biopsy / Short-interval ultrasound / Return to routine screening
- *It depends on:* shape and edge, growth, age, pregnancy, gene variant, matching mammogram finding
- *AI today:* Authorized product, such as Koios DS
- *Guidance to check:* ACR: BI-RADS
- <sub>`radiol-008`, reviewed by an AI specialist</sub>

**🟡 Repeat the biopsy when a benign result does not match a suspicious breast image?**

- *When:* Diagnose
- *Options:* Larger-needle repeat biopsy / Surgical removal / Accept with early follow-up when the result fits
- *It depends on:* image suspicion, pathology type, clip position, number of samples, change on follow-up
- *AI today:* Early research
- *Guidance to check:* ACR: image-guided breast biopsy practice parameters
- <sub>`radiol-009`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Cardiac amyloidosis</b> (1)</summary>

**🟡 Diagnose heart amyloid from a bone-tracer scan without a heart biopsy?**

- *When:* Diagnose
- *Options:* Accept and order gene test / Biopsy / Hematology review for abnormal protein
- *It depends on:* blood and urine protein tests, uptake grade, 3D images, heart wall thickness, nerve symptoms
- *AI today:* Validated tools
- *Guidance to check:* ACC/AHA: heart failure; ASNC: cardiac amyloidosis imaging
- <sub>`radiol-010`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Childhood imaging</b> (2)</summary>

**🟡 Is bone age on a hand X-ray of a child 2 or over far enough off to need a hormone work-up?**

- *When:* Diagnose
- *Options:* Refer to endocrinology / Repeat in a year / No follow-up
- *It depends on:* calendar age, bone age, height and growth rate, puberty stage, parents' heights, steroid use
- *AI today:* Authorized product, such as BoneXpert
- *Guidance to check:* Pediatric Endocrine Society: short stature and growth failure in children
- <sub>`radiol-011`, reviewed by an AI specialist</sub>

**🔺 Try the air enema again when a child's telescoped bowel does not reduce at first?**

- *When:* Choose treatment
- *Options:* Repeat attempt after a wait / Surgery now / Transfer to children's hospital
- *It depends on:* bowel movement on first try, hours of symptoms, vital signs, belly tenderness, free air, surgeon on site
- *AI today:* Early research
- *Guidance to check:* ACR/SPR: contrast enema in children
- <sub>`radiol-012`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Choosing contrast</b> (1)</summary>

**🟡 Which gadolinium agent suits a patient who will need many MRI scans over the years?**

- *When:* Choose tests
- *Options:* Standard macrocyclic agent / Newer reduced-gadolinium agent / Liver-specific agent / No contrast this time
- *It depends on:* age, organ being imaged, expected number of scans, eGFR, past reaction, need for liver-specific uptake
- *AI today:* Early research
- *Guidance to check:* ACR: Manual on Contrast Media; FDA: gadoquatrane label
- <sub>`radiol-013`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Choosing the scan</b> (1)</summary>

**🟡 Approve, change or decline a scan request that does not fit the clinical question?**

- *When:* Choose tests
- *Options:* Approve as asked / Switch to a better scan / Decline and phone the requester
- *It depends on:* symptoms and working diagnosis, prior imaging, radiation exposure, pregnancy, kidney function, urgency
- *AI today:* Validated tools
- *Guidance to check:* ACR: Appropriateness Criteria
- <sub>`radiol-014`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Contrast and kidneys</b> (2)</summary>

**🟡 Give iodinated contrast to a patient with very low eGFR or acute kidney injury?**

- *When:* Choose tests
- *Options:* Give contrast because the benefit is greater / Give with IV fluid protection / Unenhanced or different scan
- *It depends on:* eGFR and trend, acute injury, dialysis status, danger of the suspected illness, heart failure, other scan options
- *AI today:* Early research
- *Guidance to check:* ACR and National Kidney Foundation: IV iodinated contrast in kidney disease
- <sub>`radiol-015`, reviewed by an AI specialist</sub>

**🟡 Give gadolinium to a patient on dialysis or with very low eGFR?**

- *When:* Choose tests
- *Options:* Give a lowest-risk group agent / Unenhanced MRI / Different test
- *It depends on:* eGFR, dialysis timing, agent safety group, need for contrast, past gadolinium exposure
- *AI today:* Early research
- *Guidance to check:* ACR and National Kidney Foundation: gadolinium in kidney disease; FDA: gadolinium contrast labels
- <sub>`radiol-016`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Contrast leak</b> (1)</summary>

**🔺 Get a surgeon to see an arm swollen by leaked contrast, or watch it?**

- *When:* Monitor
- *Options:* Elevate and recheck on site / Urgent surgical review / Home with return advice
- *It depends on:* pain, finger movement and sensation, pulse and capillary refill, skin blistering, volume leaked, swelling trend
- *AI today:* Early research
- *Guidance to check:* ACR: Manual on Contrast Media
- <sub>`radiol-017`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Contrast reaction</b> (2)</summary>

**🟡 Give contrast again to someone who reacted to it before?**

- *When:* Choose tests
- *Options:* Switch to a different contrast agent / Switch agent plus premedication / Scan without contrast / Use another type of scan
- *It depends on:* severity of past reaction, agent used then, immediate or delayed, urgency of today's scan, value of contrast today, other scan options
- *AI today:* Early research
- *Guidance to check:* ACR/AAAAI: hypersensitivity to iodinated contrast; ACR: Manual on Contrast Media
- *Also faced in:* [Allergy and immunology](allergy-and-immunology.md)
- <sub>`radiol-018`, reviewed by an AI specialist</sub>

**🔺 Give epinephrine now for hives, wheeze or faintness just after contrast?**

- *When:* Dose and deliver
- *Options:* Epinephrine now and call the emergency team / Oxygen and fluids for a fainting reaction / Antihistamine and close watch for skin signs only
- *It depends on:* blood pressure, heart rate, wheeze or throat swelling, spread of rash, beta-blocker use, speed of change
- *AI today:* Early research
- *Guidance to check:* ACR: Manual on Contrast Media
- <sub>`radiol-019`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Dialysis access</b> (3)</summary>

**🟡 Treat a narrowed dialysis fistula with plain balloon, drug-coated balloon or stent graft?**

- *When:* Choose treatment
- *Options:* Plain balloon / Drug-coated balloon / Stent graft / Surgical revision
- *It depends on:* site of narrowing, months since last treatment, fistula or graft, flow and clinical signs, recoil after ballooning, access sites left
- *AI today:* Early research
- *Guidance to check:* NKF: vascular access; SIR: dialysis access interventions
- <sub>`radiol-056`, draft</sub>

**🔺 Clear a clotted dialysis access tonight, or place a temporary catheter first?**

- *When:* Choose treatment
- *Options:* Clear the clot within a day / Temporary catheter then clear the clot / Surgical revision
- *It depends on:* potassium and fluid overload, hours since last dialysis, access age and type, infection signs, right-to-left heart shunt, team availability
- *AI today:* Early research
- *Guidance to check:* NKF: vascular access; SIR: dialysis access interventions
- <sub>`radiol-057`, draft</sub>

**🟡 Balloon a new dialysis fistula that is not maturing, or give it more time?**

- *When:* Monitor
- *Options:* Wait and re-scan / Balloon the narrowing / Surgical revision / Plan a new access
- *It depends on:* weeks since creation, vein diameter and depth, flow on ultrasound, narrowing near the join, side branches, catheter in place
- *AI today:* Early research
- *Guidance to check:* NKF: vascular access; SIR: dialysis access interventions
- <sub>`radiol-058`, draft</sub>

</details>

<details>
<summary><b>Feeding tube position</b> (1)</summary>

**🔺 Clear this feeding tube for use, or is it in the airway?**

- *When:* Diagnose
- *Options:* Clear for use / Remove and replace / Repeat X-ray centered lower
- *It depends on:* tip position, path relative to the airway, whole tube visible, coughing, recent repositioning
- *AI today:* Early research
- *Guidance to check:* ACR: Appropriateness Criteria on intensive care unit patients
- <sub>`radiol-020`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Fluoroscopy skin injury</b> (1)</summary>

**🟡 Book a skin check after a long X-ray guided procedure?**

- *When:* Hand over and follow up
- *Options:* No special follow-up / Phone check in weeks / Skin exam in clinic / Specialist wound referral
- *It depends on:* estimated skin dose, same skin area treated before, body size, beam angles, connective tissue disease, radiation history
- *AI today:* Early research
- *Guidance to check:* SIR: patient radiation dose management; NCRP: fluoroscopically guided interventions
- <sub>`radiol-021`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Imaging in pregnancy</b> (2)</summary>

**🔺 Reassure or refer a woman who had a CT before knowing she was pregnant?**

- *When:* Hand over and follow up
- *Options:* Reassure with written facts / Physicist dose estimate then counsel / Refer to maternal-fetal specialist
- *It depends on:* body part scanned, estimated fetal dose, weeks at exposure, number of scans, her worries and plans
- *AI today:* Early research
- *Guidance to check:* ACOG: diagnostic imaging in pregnancy; ACR: imaging of pregnant patients with ionizing radiation
- <sub>`radiol-022`, reviewed by an AI specialist</sub>

**🟡 Pause breastfeeding after a contrast or nuclear medicine scan?**

- *When:* Hand over and follow up
- *Options:* Continue as normal / Pause and discard milk for a set time / Stop for this infant before radioiodine treatment
- *It depends on:* agent or tracer used, activity given, infant age, prematurity, stored milk, mother's preference
- *AI today:* Early research
- *Guidance to check:* ACR: Manual on Contrast Media; Nuclear Regulatory Commission: breastfeeding after radioactive drugs
- <sub>`radiol-023`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Incidental findings</b> (4)</summary>

**🟡 Order a dedicated kidney scan for a small kidney lesion found by chance?**

- *When:* Diagnose
- *Options:* No further scan / Contrast CT or MRI / Contrast ultrasound / Refer to urology
- *It depends on:* density and enhancement, size, wall and septa features, fat content, age and life expectancy
- *AI today:* Validated tools
- *Guidance to check:* ACR: incidental renal masses; AUA: renal mass and localized renal cancer
- <sub>`radiol-024`, reviewed by an AI specialist</sub>

**🟡 Does this routine non-contrast chest CT show enough coronary calcium to prompt a heart-risk review?**

- *When:* Diagnose
- *Options:* Report and prompt risk review / Report without action when already treated / Order a dedicated heart scan
- *It depends on:* calcium score group, age 30 or over, known heart disease, statin use, diabetes, scan motion
- *AI today:* Authorized product, such as iCAC Device
- *Guidance to check:* ACC/AHA: primary prevention of cardiovascular disease; SCCT: coronary calcium scoring
- <sub>`radiol-025`, reviewed by an AI specialist</sub>

**🟡 Order a bone density test for someone 50 or over whose routine X-ray suggests thin bones?**

- *When:* Diagnose
- *Options:* Order bone density test / Usual screening schedule / Treat as known osteoporosis
- *It depends on:* software report, sex and menopausal status, earlier fracture, steroid use, last bone density test
- *AI today:* Authorized product, such as Rho
- *Guidance to check:* USPSTF: osteoporosis screening
- <sub>`radiol-026`, reviewed by an AI specialist</sub>

**🟡 Recall a patient whose recommended follow-up scan never happened?**

- *When:* Hand over and follow up
- *Options:* Contact the patient directly / Alert the ordering clinician / Close as no longer needed
- *It depends on:* recommendation text, date due, cancer suspicion, later scans, life expectancy, contact details
- *AI today:* Early research
- *Guidance to check:* ACR: incidental findings management
- <sub>`radiol-027`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Liver cancer treatment</b> (3)</summary>

**🔺 Burn, embolize or operate on a small liver cancer?**

- *When:* Choose treatment
- *Options:* Ablation / Surgery / Radioembolization or chemoembolization / Transplant referral
- *It depends on:* size and number, liver function, portal pressure, nearness to vessels, transplant candidacy, general fitness
- *AI today:* Validated tools
- *Guidance to check:* AASLD: hepatocellular carcinoma; NCCN: hepatocellular carcinoma
- <sub>`radiol-028`, reviewed by an AI specialist</sub>

**🟡 Does the treated zone fully cover the liver tumor before the ablation is ended?**

- *When:* Dose and deliver
- *Options:* Stop / Place needle again now / Rescan in weeks and retreat if needed
- *It depends on:* smallest margin on overlay scan, nearby bile duct or bowel, scan alignment, patient stability, tumor type
- *AI today:* Authorized product, such as VisAble.IO
- *Guidance to check:* SIR: thermal ablation of liver tumors
- <sub>`radiol-029`, reviewed by an AI specialist</sub>

**🟡 Reduce or cancel radioembolization because the mapping scan shows lung shunting?**

- *When:* Dose and deliver
- *Options:* Proceed / Reduce the activity / Switch to another treatment
- *It depends on:* lung shunt fraction, estimated lung dose, earlier lung radiation, liver reserve, tumor size, bowel uptake
- *AI today:* Validated tools
- *Guidance to check:* FDA: yttrium-90 microsphere labels; SIR: radioembolization
- <sub>`radiol-030`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Liver mass</b> (2)</summary>

**🟡 Switch liver cancer surveillance from ultrasound to MRI when the ultrasound view is poor?**

- *When:* Prevent and screen
- *Options:* Repeat ultrasound at the usual interval / Switch to MRI or CT / Abbreviated MRI
- *It depends on:* ultrasound visualization score, body size, fatty or nodular liver, cause of cirrhosis, alpha-fetoprotein trend, MRI access
- *AI today:* Validated tools
- *Guidance to check:* AASLD: hepatocellular carcinoma; ACR: LI-RADS
- <sub>`radiol-059`, draft</sub>

**🟡 Treat a liver mass as cancer from its scan alone, or biopsy it first?**

- *When:* Diagnose
- *Options:* Treat without biopsy / Biopsy / Second type of scan / Repeat scan
- *It depends on:* cirrhosis or hepatitis B, enhancement and washout, size, alpha-fetoprotein, vein invasion, other cancer history
- *AI today:* Validated tools
- *Guidance to check:* ACR: LI-RADS; AASLD: hepatocellular carcinoma
- <sub>`radiol-031`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Lung biopsy</b> (1)</summary>

**🔺 Put in a chest drain for a collapsed lung after a lung biopsy?**

- *When:* Monitor
- *Options:* Oxygen and repeat X-ray / Needle aspiration / Small chest drain
- *It depends on:* size and growth on repeat film, breathlessness, oxygen level, emphysema, blood pressure
- *AI today:* Early research
- *Guidance to check:* SIR: percutaneous needle biopsy quality improvement
- <sub>`radiol-032`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Lung nodule</b> (3)</summary>

**🟡 Is this software mark on a lung screening CT a real nodule that belongs in the report?**

- *When:* Diagnose
- *Options:* Report with follow-up plan / Dismiss the mark / Compare with prior CT first
- *It depends on:* software marks, nodule size and type, vessel or scar mimic, prior CT, scan quality
- *AI today:* Authorized product, such as Synapse Lung Nodule AI
- *Guidance to check:* ACR: Lung-RADS
- <sub>`radiol-060`, draft</sub>

**🟡 Is a 6 to 15 mm nodule found by chance in an adult suspicious enough to go beyond repeat CT?**

- *When:* Judge risk and stage
- *Options:* Repeat CT / PET scan / Needle or bronchoscopic biopsy / Surgical review
- *It depends on:* size, edge and location, growth, age and smoking history, emphysema, past cancer
- *AI today:* Authorized product, such as RevealAI-Lung
- *Guidance to check:* Fleischner Society: incidental pulmonary nodules; CHEST: evaluation of pulmonary nodules
- *Also faced in:* [Oncology](oncology.md), [Pulmonology and sleep](pulmonology-and-sleep.md)
- <sub>`radiol-033`, reviewed by an AI specialist</sub>

**🟡 Bring back a screened smoker early for a slowly growing nodule?**

- *When:* Hand over and follow up
- *Options:* Next yearly CT / Early repeat CT / PET scan / Lung cancer team review
- *It depends on:* solid, part-solid or ground-glass type, measured growth, time between scans, size of solid part, fitness for treatment
- *AI today:* Validated tools
- *Guidance to check:* ACR: Lung-RADS
- <sub>`radiol-034`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>MRI safety</b> (2)</summary>

**🟡 Scan a patient whose pacemaker or defibrillator is not labeled for MRI?**

- *When:* Choose tests
- *Options:* MRI with reprogramming and monitoring / CT or other scan / Heart rhythm team review first
- *It depends on:* device model, abandoned leads, pacing dependence, time since implant, body part, value of MRI over CT
- *AI today:* Early research
- *Guidance to check:* HRS: MRI in patients with cardiac devices; ACR: Manual on MR Safety
- <sub>`radiol-035`, reviewed by an AI specialist</sub>

**🔺 Do an urgent MRI on an unconscious patient whose implants are unknown?**

- *When:* Choose tests
- *Options:* X-ray survey and records then MRI / CT instead / Wait for implant details
- *It depends on:* suspected diagnosis, scars and exam, old X-rays and records, family contact, whether CT can answer
- *AI today:* Early research
- *Guidance to check:* ACR: Manual on MR Safety
- <sub>`radiol-036`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>PET scanning</b> (1)</summary>

**🟡 Is a bright PET spot after treatment live cancer or just inflammation?**

- *When:* Diagnose
- *Options:* Repeat PET later / Biopsy / MRI / Change treatment
- *It depends on:* weeks since radiation or surgery, immunotherapy, uptake level, shape on CT, prior scan, symptoms
- *AI today:* Validated tools
- *Guidance to check:* SNMMI: FDG PET in oncology; NCCN: imaging appropriate use criteria
- <sub>`radiol-037`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Procedure bleeding risk</b> (1)</summary>

**🟡 Hold the blood thinner before an image-guided procedure, or go ahead on it?**

- *When:* Dose and deliver
- *Options:* Continue / Hold for a set time, with bridging if clot risk is high / Reverse or correct and proceed / Choose a lower-risk route or postpone
- *It depends on:* procedure bleeding risk and urgency, blood thinner or antiplatelet drug and last dose, reason for drug, recent clot or stent, INR and platelet count, eGFR
- *AI today:* Early research
- *Guidance to check:* SIR: periprocedural bleeding and thrombotic risk
- <sub>`radiol-038`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Prostate MRI</b> (1)</summary>

**🟡 Is this spot on prostate MRI suspicious enough to biopsy in a man 40 or over?**

- *When:* Diagnose
- *Options:* Targeted plus systematic biopsy / Repeat PSA and MRI / No biopsy now
- *It depends on:* lesion score, PSA density, prior biopsy, prior prostate treatment, family history, image quality
- *AI today:* Authorized product, such as Prostate MR AI
- *Guidance to check:* ACR: PI-RADS; AUA: early detection of prostate cancer
- <sub>`radiol-039`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Pulmonary embolism</b> (1)</summary>

**🔺 Add catheter clot treatment when the right heart is strained but blood pressure holds?**

- *When:* Choose treatment
- *Options:* Blood thinner alone with close watch / Catheter clot dissolving / Catheter clot removal
- *It depends on:* clinical category, heart rate and oxygen need, troponin and lactate, right heart size, clot location, bleeding risk
- *AI today:* Validated tools
- *Guidance to check:* AHA/ACC: acute pulmonary embolism
- <sub>`radiol-040`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Radioiodine safety</b> (1)</summary>

**🟡 Send a patient home after high-dose radioactive iodine, or keep in isolation?**

- *When:* Hand over and follow up
- *Options:* Home with written precautions / Overnight isolation / Alternative lodging after review
- *It depends on:* activity given, measured dose rate, young children or pregnancy at home, travel, incontinence, own bathroom
- *AI today:* Validated tools
- *Guidance to check:* Nuclear Regulatory Commission: release of patients given radioactive material; ATA: radiation safety after radioiodine
- <sub>`radiol-041`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Radioligand therapy</b> (3)</summary>

**🟡 Is receptor PET uptake high enough for lutetium treatment of a neuroendocrine tumor?**

- *When:* Judge risk and stage
- *Options:* Proceed to lutetium dotatate / Get a sugar PET first / Choose another treatment
- *It depends on:* uptake compared with liver, tumor sites without uptake, tumor grade, mismatch on sugar PET, timing of last somatostatin dose
- *AI today:* Validated tools
- *Guidance to check:* SNMMI: appropriate use of somatostatin receptor PET; FDA: lutetium dotatate label
- <sub>`radiol-061`, draft</sub>

**🟡 Start lutetium dotatate for a neuroendocrine tumor, first or after a somatostatin drug fails?**

- *When:* Choose treatment
- *Options:* Somatostatin drug alone / Lutetium dotatate / Targeted pills or chemotherapy / Liver-directed embolization
- *It depends on:* tumor grade and growth rate, receptor PET uptake, primary site, liver tumor burden, eGFR and blood counts, hormone symptoms
- *AI today:* Early research
- *Guidance to check:* FDA: lutetium dotatate label; NCCN: neuroendocrine and adrenal tumors
- <sub>`radiol-062`, draft</sub>

**🟡 Delay, reduce or stop the next lutetium dose when blood counts or eGFR fall?**

- *When:* Monitor
- *Options:* Give on time / Delay and recheck / Reduce the dose / Stop for good
- *It depends on:* platelets, neutrophils, hemoglobin, eGFR trend, marrow metastases, response on scan
- *AI today:* Early research
- *Guidance to check:* FDA: lutetium vipivotide tetraxetan label; FDA: lutetium dotatate label
- <sub>`radiol-042`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Reading worklist</b> (4)</summary>

**🔺 Which unread adult chest, abdomen or pelvis CT should the radiologist open first?**

- *When:* Diagnose
- *Options:* Open the flagged scan now / Open the sicker patient's scan first / Keep queue order
- *It depends on:* software flag and finding type, patient location, vital signs, clinical question, time waiting
- *AI today:* Authorized product, such as BriefCase-Triage: CARE Multi-triage CT Body
- *Guidance to check:* ACR: communication of diagnostic imaging findings
- <sub>`radiol-043`, reviewed by an AI specialist</sub>

**🔺 Read this adult chest X-ray ahead of the queue for a possible collapsed lung or free air?**

- *When:* Diagnose
- *Options:* Read now / Ask the bedside team to check the patient first / Keep queue order
- *It depends on:* software flag, breathlessness, blood pressure, recent line or surgery, ventilator use, time waiting
- *AI today:* Authorized product, such as Annalise Enterprise
- *Guidance to check:* ACR: communication of diagnostic imaging findings
- <sub>`radiol-044`, reviewed by an AI specialist</sub>

**🔺 Move a routine adult contrast CT up the queue for a possible unsuspected lung clot?**

- *When:* Diagnose
- *Options:* Read now / Read the same day / Keep queue order
- *It depends on:* software flag, cancer type, scan timing and motion, symptoms, patient already home, anticoagulant use
- *AI today:* Authorized product, such as BriefCase-Triage
- *Guidance to check:* ACR: communication of diagnostic imaging findings
- <sub>`radiol-045`, reviewed by an AI specialist</sub>

**🔺 Wake the subspecialty radiologist for an unclear overnight scan, or leave it for morning?**

- *When:* Diagnose
- *Options:* Phone the subspecialist now / Issue a preliminary report with morning review / Get another scan tonight
- *It depends on:* patient stability, treatment that hinges on the answer, reader's experience, scan type, hours until morning
- *AI today:* Early research
- *Guidance to check:* Local policy
- <sub>`radiol-046`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Reports and communication</b> (1)</summary>

**🔺 Phone the clinician now about this finding, or leave it to the written report?**

- *When:* Hand over and follow up
- *Options:* Phone now / Same-day message with confirmed receipt / Written report only
- *It depends on:* danger if missed, whether already known, patient location, time since scan, who is responsible tonight
- *AI today:* Early research
- *Guidance to check:* ACR: communication of diagnostic imaging findings
- <sub>`radiol-047`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Scan protocol</b> (1)</summary>

**🟡 Add an unenhanced or delayed series to this CT, or keep to one pass?**

- *When:* Dose and deliver
- *Options:* Single pass / Add one targeted series / Split-dose contrast in one pass
- *It depends on:* clinical question, prior CT, age, suspected bleeding or urine leak, known incidental mass, dose per pass
- *AI today:* Early research
- *Guidance to check:* ACR: CT practice parameters; AAPM: CT scan protocols
- <sub>`radiol-048`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Shunt for portal hypertension</b> (1)</summary>

**🔺 Narrow a liver shunt when confusion keeps coming back?**

- *When:* Monitor
- *Options:* More medicine and trigger search / Narrow the shunt / Close the shunt / Transplant review
- *It depends on:* confusion grade, triggers treated, medicines tried, reason for shunt, pressure gradient, liver function
- *AI today:* Early research
- *Guidance to check:* AASLD: transjugular intrahepatic portosystemic shunt
- <sub>`radiol-049`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Spinal nerve compression</b> (1)</summary>

**🔺 Call in the MRI team tonight for possible cauda equina syndrome?**

- *When:* Choose tests
- *Options:* MRI tonight / Transfer for MRI / CT if MRI is impossible / Early morning MRI
- *It depends on:* bladder scan volume, saddle numbness, leg weakness, time since onset, implants, surgeon on site
- *AI today:* Early research
- *Guidance to check:* ACR: Appropriateness Criteria on low back pain
- <sub>`radiol-050`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Uterine fibroids</b> (2)</summary>

**🟡 Is this fibroid uterus suitable for embolization on MRI, or better treated by surgery?**

- *When:* Judge risk and stage
- *Options:* Embolization / Refer for myomectomy or hysterectomy / Further work-up for possible cancer
- *It depends on:* fibroid position and stalk, size and number, enhancement, adenomyosis or suspicious features, wish for pregnancy, ovarian artery supply
- *AI today:* Early research
- *Guidance to check:* ACR: Appropriateness Criteria on management of uterine fibroids; SIR: uterine artery embolization
- <sub>`radiol-063`, draft</sub>

**🔺 Readmit a woman with fever and pain days after fibroid embolization?**

- *When:* Monitor
- *Options:* Home with pain and nausea medicine / Clinic review and MRI / Admit for antibiotics and gynecology review
- *It depends on:* days since procedure, temperature, pain control, discharge or passed tissue, white cell count, fibroid position near the cavity
- *AI today:* Early research
- *Guidance to check:* SIR: uterine artery embolization; ACOG: management of symptomatic uterine leiomyomas
- <sub>`radiol-064`, draft</sub>

</details>

<details>
<summary><b>Vena cava filter</b> (2)</summary>

**🔺 Place a vena cava filter when blood thinners must stop soon after a clot?**

- *When:* Choose treatment
- *Options:* Filter with removal date / Restart blood thinner early / Watch with repeat leg ultrasound
- *It depends on:* days since clot, clot in lungs or legs, bleeding site, how long blood thinner is off, heart and lung reserve
- *AI today:* Early research
- *Guidance to check:* SIR: vena cava filters in venous thromboembolism
- <sub>`radiol-051`, reviewed by an AI specialist</sub>

**🟡 Take out a vena cava filter now, or leave it in?**

- *When:* Hand over and follow up
- *Options:* Remove now / Set a new review date / Leave permanently with follow-up
- *It depends on:* why it was placed, blood thinner restarted, time in place, tilt or clot in filter, life expectancy
- *AI today:* Early research
- *Guidance to check:* FDA: removal of retrievable vena cava filters; SIR: vena cava filters in venous thromboembolism
- <sub>`radiol-052`, reviewed by an AI specialist</sub>

</details>

## Shared with other specialties

These decisions come up here too. Each is kept once, on the page of the specialty that usually makes it.

- Is a moderate narrowing on CT coronary angiography limiting blood flow enough for catheterization? ([Cardiology](cardiology.md))
- Order CT angiography or plan colonoscopy for heavy rectal bleeding? ([Emergency medicine](emergency-medicine.md))
- Biopsy this thyroid nodule or follow it with ultrasound? ([Endocrinology and diabetes](endocrinology-and-diabetes.md))
- Which hormone tests or repeat imaging does an adrenal mass found by chance need? ([Endocrinology and diabetes](endocrinology-and-diabetes.md))
- Get an urgent contrast study or go straight to surgery for green vomiting in a newborn? ([General surgery and trauma](general-surgery-and-trauma.md))
- Observe, embolize or remove the spleen after blunt spleen injury in an adult? ([General surgery and trauma](general-surgery-and-trauma.md))
- Add middle meningeal artery embolization to drainage of a chronic subdural hematoma? ([Neurosurgery and spine](neurosurgery-and-spine.md))
- Which treatment to add to hormone therapy plus an androgen pathway drug in new metastatic prostate cancer? ([Oncology](oncology.md))
- Which scan first when pulmonary embolism is suspected in pregnancy? ([Pulmonology and sleep](pulmonology-and-sleep.md))
- Drain an infected, blocked kidney tonight by stent or nephrostomy tube? ([Urology](urology.md))
- Order a prostate-specific PET scan or CT and bone scan to stage new higher-risk prostate cancer? ([Urology](urology.md))
