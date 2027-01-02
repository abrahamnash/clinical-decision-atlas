# Heart, chest and vascular surgery

[← Orthopedics and sports medicine](orthopedics-and-sports-medicine.md) · [All specialties](README.md) · [Neurosurgery and spine →](neurosurgery-and-spine.md)

[Studies, code and data for this specialty](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/library/landscape/specialties/heart-chest-and-vascular-surgery.md)

**314 decisions across 56 clinical problems.** Open a problem to see its decisions, in order of care.

■ AI acts, a clinician checks samples: 1 · ● AI recommends, the clinician decides: 48 · ▲ AI informs, the clinician decides: 265

AI might help with 304 of these. The other 10 rest on human judgment.

> **Research only. No clinician has reviewed it. Never use it for patient care.** AI wrote it. Each decision says how far it has been checked.

<details>
<summary><b>Abdominal aortic aneurysm</b> (20)</summary>

**Offer a one-time aortic ultrasound to an older woman, or a man who never smoked?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* One-time ultrasound / No screening / Review existing abdominal scans first
- *It depends on:* sex, age, lifetime smoking, first-degree relative with aneurysm, other vascular disease, fitness for repair
- *AI:* ■ acts. Today: early research
- *Guidance to check:* USPSTF: abdominal aortic aneurysm screening; SVS: abdominal aortic aneurysm
- *Documents:* [2022 ACC/AHA Guideline for the Diagnosis and Management of Aortic Disease: A Report of the…](https://doi.org/10.1161/cir.0000000000001106) (2022); [The Society for Vascular Surgery practice guidelines on the care of patients with an abdominal…](https://doi.org/10.1016/j.jvs.2017.10.044) (2018)
- <sub>`heart-001`, checked by an AI acting as a specialist</sub>

**Transfer a suspected ruptured aneurysm at once, or confirm it on CT locally first?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Transfer now without CT / CT then transfer / Repair locally / Comfort care
- *It depends on:* blood pressure, consciousness, known aneurysm, bedside ultrasound, transfer time, wishes about surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SVS: abdominal aortic aneurysm; ACC/AHA: aortic disease
- *Documents:* [2022 ACC/AHA Guideline for the Diagnosis and Management of Aortic Disease: A Report of the…](https://doi.org/10.1161/cir.0000000000001106) (2022); [The Society for Vascular Surgery practice guidelines on the care of patients with an abdominal…](https://doi.org/10.1016/j.jvs.2017.10.044) (2018)
- <sub>`heart-002`, checked by an AI acting as a specialist</sub>

**Does this abdominal CT angiogram show an aneurysm the vascular team should review now?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Urgent vascular surgery review / Routine referral / Ultrasound surveillance
- *It depends on:* aortic diameter, signs of rupture, symptoms, aneurysm shape, prior scans, whether already known
- *AI:* ▲ informs. Today: authorized product, such as Viz AAA
- *Guidance to check:* SVS: abdominal aortic aneurysm; ACC/AHA: aortic disease
- *Documents:* [The Society for Vascular Surgery practice guidelines on the care of patients with an abdominal…](https://doi.org/10.1016/j.jvs.2017.10.044) (2018)
- <sub>`heart-003`, checked by an AI acting as a specialist</sub>

**Repair an aneurysm with no symptoms at this size, or keep scanning?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Ultrasound surveillance / Elective repair / CT to plan repair
- *It depends on:* maximum diameter, sex, growth rate, saccular shape, operative risk, life expectancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SVS: abdominal aortic aneurysm; ACC/AHA: aortic disease
- *Documents:* [2022 ACC/AHA Guideline for the Diagnosis and Management of Aortic Disease: A Report of the…](https://doi.org/10.1161/cir.0000000000001106) (2022); [The Society for Vascular Surgery practice guidelines on the care of patients with an abdominal…](https://doi.org/10.1016/j.jvs.2017.10.044) (2018)
- <sub>`heart-004`, checked by an AI acting as a specialist</sub>

**Stop aneurysm scans or decline repair in a very frail person?**

- *When:* Risk and prognosis · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Stop scanning / Keep scanning with a clear plan / Stent graft under local anesthesia
- *It depends on:* life expectancy, frailty and dementia, diameter and growth, anatomy for a stent graft, patient goals, worry from repeated scans
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* SVS: abdominal aortic aneurysm
- *Documents:* [The Society for Vascular Surgery practice guidelines on the care of patients with an abdominal…](https://doi.org/10.1016/j.jvs.2017.10.044) (2018)
- <sub>`heart-068`, checked by an AI acting as a specialist</sub>

**Choose open or stent graft repair for an infrarenal aneurysm in a fit patient?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stent graft repair / Open repair / Continue surveillance
- *It depends on:* life expectancy, neck length and angle, iliac access, heart and lung function, willingness for lifelong scans, genetic aortic disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SVS: abdominal aortic aneurysm; ACC/AHA: aortic disease
- *Documents:* [2022 ACC/AHA Guideline for the Diagnosis and Management of Aortic Disease: A Report of the…](https://doi.org/10.1161/cir.0000000000001106) (2022)
- <sub>`heart-005`, checked by an AI acting as a specialist</sub>

**Choose stent graft or open repair for a ruptured abdominal aneurysm?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stent graft / Open repair / Aortic balloon first then repair / Comfort care
- *It depends on:* neck and iliac anatomy on CT, blood pressure, consciousness, stent graft team and stock on site, transfer time, known wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: aortic disease; SVS: abdominal aortic aneurysm
- *Documents:* [2022 ACC/AHA Guideline for the Diagnosis and Management of Aortic Disease: A Report of the…](https://doi.org/10.1161/cir.0000000000001106) (2022); [The Society for Vascular Surgery practice guidelines on the care of patients with an abdominal…](https://doi.org/10.1016/j.jvs.2017.10.044) (2018)
- <sub>`heart-069`, checked by an AI acting as a specialist</sub>

**Keep the pelvic artery open when an iliac aneurysm is repaired?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Branched iliac stent graft / Coil and cover the artery / Open repair with pelvic artery bypass
- *It depends on:* iliac artery diameter, one or both sides, walking and sexual function goals, pelvic artery anatomy, past bowel surgery, rupture
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: aortic disease; SVS: abdominal aortic aneurysm
- *Documents:* [2022 ACC/AHA Guideline for the Diagnosis and Management of Aortic Disease: A Report of the…](https://doi.org/10.1161/cir.0000000000001106) (2022)
- <sub>`heart-070`, checked by an AI acting as a specialist</sub>

**Offer repair or comfort care for a ruptured aneurysm in a very frail person or after arrest?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Emergency repair / Comfort care / CT while talking with family, then decide
- *It depends on:* cardiac arrest before arrival, consciousness, age and frailty, creatinine and hemoglobin, stent graft feasible, known wishes or past refusal
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* SVS: abdominal aortic aneurysm
- *Documents:* [The Society for Vascular Surgery practice guidelines on the care of patients with an abdominal…](https://doi.org/10.1016/j.jvs.2017.10.044) (2018)
- <sub>`heart-071`, checked by an AI acting as a specialist</sub>

**Repair a small aneurysm soon when the belly or back hurts but CT shows no rupture?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repair within a day or so / Admit, optimize the heart and lungs, then repair / Treat another cause and keep scanning
- *It depends on:* tenderness over the aneurysm, diameter and recent growth, warning signs on CT, other causes of pain, heart and lung fitness, life expectancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: aortic disease; SVS: abdominal aortic aneurysm
- *Documents:* [2022 ACC/AHA Guideline for the Diagnosis and Management of Aortic Disease: A Report of the…](https://doi.org/10.1161/cir.0000000000001106) (2022)
- <sub>`heart-072`, checked by an AI acting as a specialist</sub>

**Which repair suits an aneurysm that involves the kidney or gut arteries?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Fenestrated or branched stent graft / Open repair / Surveillance / Refer to an aortic center
- *It depends on:* aneurysm extent, branch artery anatomy, surgical risk, spinal cord risk, kidney function, center experience
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: aortic disease; FDA: thoracoabdominal branch stent graft label
- *Documents:* [2022 ACC/AHA Guideline for the Diagnosis and Management of Aortic Disease: A Report of the…](https://doi.org/10.1161/cir.0000000000001106) (2022); [FDA Approves VBX Balloon Expandable Endoprosthesis for Expanded Use in Aortic Repair](https://www.dicardiology.com/node/85559) (2026)
- <sub>`heart-006`, checked by an AI acting as a specialist</sub>

**Repair the aneurysm or remove the cancer first when both are found together?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stent graft first then cancer surgery / Cancer surgery first with aneurysm checks / Treat both in one session / Treat neither and agree other goals
- *It depends on:* aneurysm size and growth, cancer stage and bleeding or blockage, shape suited to a stent graft, chemotherapy planned, fitness for two operations
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SVS: abdominal aortic aneurysm care
- <sub>`heart-283`, draft</sub>

**Go ahead with a stent graft when the ideal size is not on the shelf?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Wait for delivery under close watch / Use an in-stock graft within its labeled range / Repair openly / Transfer to a center that has it
- *It depends on:* rupture or pain, neck width and length, nearest size in stock, delivery time, fitness for open surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SVS: abdominal aortic aneurysm care; FDA: endovascular graft instructions for use
- <sub>`heart-284`, draft</sub>

**Allow low blood pressure or transfuse on the way to repair of a ruptured aneurysm?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Allow low pressure while alert / Transfuse blood products to a modest target / Small vasopressor doses as a bridge
- *It depends on:* alertness, systolic pressure, pulse felt or not, chest pain or ECG change, hemoglobin, minutes to the operating room
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: aortic disease
- *Documents:* [2022 ACC/AHA Guideline for the Diagnosis and Management of Aortic Disease: A Report of the…](https://doi.org/10.1161/cir.0000000000001106) (2022)
- <sub>`heart-073`, checked by an AI acting as a specialist</sub>

**Look inside the colon now for bloody stool or rising lactate after aortic repair?**

- *When:* Monitor · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Bedside sigmoidoscopy now / Straight to surgery / CT angiogram first / Close checks for a few hours
- *It depends on:* stool blood or early diarrhea, lactate and white cells, rupture or low pressure during repair, lower gut artery tied or covered, belly signs, vasopressor need
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SVS: abdominal aortic aneurysm
- *Documents:* [The Society for Vascular Surgery practice guidelines on the care of patients with an abdominal…](https://doi.org/10.1016/j.jvs.2017.10.044) (2018)
- <sub>`heart-074`, checked by an AI acting as a specialist</sub>

**Treat a type 2 endoleak found after stent graft repair, or keep watching?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch with repeat scans / Embolize feeding vessels / Tie off feeding vessels surgically / Convert to open repair
- *It depends on:* sac growth, endoleak source, time since repair, seal zones, anticoagulant use, fitness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SVS: abdominal aortic aneurysm
- *Documents:* [The Society for Vascular Surgery practice guidelines on the care of patients with an abdominal…](https://doi.org/10.1016/j.jvs.2017.10.044) (2018)
- <sub>`heart-007`, checked by an AI acting as a specialist</sub>

**Which repair for a leak at the seal or joint of an aortic stent graft?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Extend or reline the graft / Fenestrated or branched extension / Convert to open repair / No repair, comfort-focused follow-up
- *It depends on:* leak site, sac growth, pain or rupture, neck length and angle, graft model, fitness and life expectancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SVS: abdominal aortic aneurysm
- *Documents:* [The Society for Vascular Surgery practice guidelines on the care of patients with an abdominal…](https://doi.org/10.1016/j.jvs.2017.10.044) (2018)
- <sub>`heart-075`, checked by an AI acting as a specialist</sub>

**Which treatment for a blocked stent graft limb after aneurysm repair?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Clot removal by surgery or catheter plus stent / Bypass from the other groin / Anticoagulant and walking plan if the leg is not threatened
- *It depends on:* feeling and strength in the leg, days since symptoms, kink or narrowing on CT, flow in the other limb, bleeding risk, surgical fitness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SVS: abdominal aortic aneurysm; ACC/AHA: peripheral artery disease
- *Documents:* [The Society for Vascular Surgery practice guidelines on the care of patients with an abdominal…](https://doi.org/10.1016/j.jvs.2017.10.044) (2018)
- <sub>`heart-076`, checked by an AI acting as a specialist</sub>

**Which scan schedule to follow after stent graft repair of an aortic aneurysm?**

- *When:* Hand over and follow up · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Yearly ultrasound plus CT every few years / Yearly CT angiogram / Earlier repeat CT / Stop scanning
- *It depends on:* first-month CT findings, endoleak, sac size change, seal zone length, kidney function, life expectancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SVS: abdominal aortic aneurysm
- *Documents:* [2022 ACC/AHA Guideline for the Diagnosis and Management of Aortic Disease: A Report of the…](https://doi.org/10.1161/cir.0000000000001106) (2022); [The Society for Vascular Surgery practice guidelines on the care of patients with an abdominal…](https://doi.org/10.1016/j.jvs.2017.10.044) (2018)
- <sub>`heart-008`, checked by an AI acting as a specialist</sub>

**Who chases an aneurysm patient who missed the yearly scan?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Vascular office calls and rebooks / Primary care takes over after confirmed acceptance / Registry books the scan and alerts both / Agree to stop scans with the patient
- *It depends on:* last size and growth, months overdue, working phone and address, frailty and wish for repair, who ordered the last scan
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SVS: abdominal aortic aneurysm care; AHRQ: closing the loop on test results
- <sub>`heart-285`, draft</sub>

</details>

<details>
<summary><b>Achalasia and reflux surgery</b> (4)</summary>

**Remove the esophagus or cut the muscle again in end-stage achalasia?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Repeat muscle cut by scope or surgery / Remove the esophagus / Balloon stretch / Feeding tube
- *It depends on:* width and bends of the esophagus, earlier treatments, aspiration, weight loss, cancer or precancer, fitness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACG: achalasia; SAGES: endoscopic myotomy for achalasia
- *Documents:* [2024 Update to SAGES guidelines for the use of peroral endoscopic myotomy (POEM) in the…](https://doi.org/10.1007/s00464-025-11789-z) (2025)
- <sub>`heart-077`, checked by an AI acting as a specialist</sub>

**Which first treatment for achalasia: scope muscle cut, keyhole muscle cut or balloon?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Muscle cut through the endoscope / Keyhole muscle cut with partial wrap / Balloon stretch / Botulinum toxin if unfit
- *It depends on:* achalasia type on pressure study, age, earlier treatment, hiatal hernia or reflux, esophagus width and shape, surgical fitness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SAGES: endoscopic myotomy for achalasia; ACG: achalasia
- *Documents:* [2024 Update to SAGES guidelines for the use of peroral endoscopic myotomy (POEM) in the…](https://doi.org/10.1007/s00464-025-11789-z) (2025)
- <sub>`heart-078`, checked by an AI acting as a specialist</sub>

**Reinforce a large hiatal hernia repair with mesh?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stitches alone / Absorbable mesh / Permanent mesh / Release cuts to ease tension
- *It depends on:* size of the opening, tissue strength, first or repeat repair, tension, shortened esophagus, absorbable or permanent mesh
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SAGES: hiatal hernia
- *Documents:* [SAGES guidelines for the surgical treatment of hiatal hernias](https://doi.org/10.1007/s00464-024-11092-3) (2024)
- <sub>`heart-079`, checked by an AI acting as a specialist</sub>

**Go back to surgery at once when the wrap slips into the chest days after repair?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Reoperate now / Stomach tube and repeat imaging / Plan later repair
- *It depends on:* pain, retching or no swallowing, days since surgery, position on CT, stomach blood supply, oxygen level
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`heart-080`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Acute aortic dissection</b> (14)</summary>

**Order an immediate CT aortogram for chest or back pain with a normal first troponin?**

- *When:* Triage · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* CT aortogram now / D-dimer first / Bedside echocardiogram while arranging CT / Look for another cause
- *It depends on:* pain onset and character, pulse or pressure difference, known aortic disease, new neurologic signs, D-dimer, family history
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACC/AHA: aortic disease; ACEP: thoracic aortic dissection
- *Documents:* [2022 ACC/AHA Guideline for the Diagnosis and Management of Aortic Disease: A Report of the…](https://doi.org/10.1161/cir.0000000000001106) (2022)
- <sub>`heart-009`, checked by an AI acting as a specialist</sub>

**Does this CT show a dissection that needs the aortic surgeon called before the final read?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Call surgeon now / Immediate radiologist read / Repeat gated CT
- *It depends on:* flap visible, ascending aorta involved, motion artifact, blood pressure, organ perfusion, prior aortic repair
- *AI:* ▲ informs. Today: authorized product, such as BriefCase-Triage
- *Guidance to check:* ACC/AHA: aortic disease
- *Documents:* [2022 ACC/AHA Guideline for the Diagnosis and Management of Aortic Disease: A Report of the…](https://doi.org/10.1161/cir.0000000000001106) (2022)
- <sub>`heart-010`, checked by an AI acting as a specialist</sub>

**Deliver the baby first or repair the aorta first for type A dissection in pregnancy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Cesarean then aortic repair at once / Aortic repair with the fetus in place and monitored / Transfer now to a center with both teams
- *It depends on:* weeks of pregnancy, fetal heartbeat, tamponade or shock, organ ischemia, heart surgery and newborn teams on site, patient wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: aortic disease
- *Documents:* [2022 ACC/AHA Guideline for the Diagnosis and Management of Aortic Disease: A Report of the…](https://doi.org/10.1161/cir.0000000000001106) (2022)
- <sub>`heart-081`, checked by an AI acting as a specialist</sub>

**Operate now or treat with drugs first for a wall hematoma of the ascending aorta?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Urgent open repair / Pressure control with early repeat CT, repair if it progresses / Comfort care
- *It depends on:* ongoing pain, aortic diameter, hematoma thickness, ulcer-like pouch, fluid around the heart, surgical risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: aortic disease
- *Documents:* [2022 ACC/AHA Guideline for the Diagnosis and Management of Aortic Disease: A Report of the…](https://doi.org/10.1161/cir.0000000000001106) (2022)
- <sub>`heart-082`, checked by an AI acting as a specialist</sub>

**Operate on type A dissection despite stroke, coma or very old age?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Emergency repair / Restore organ blood flow first / Medical care only / Comfort care
- *It depends on:* time since symptoms, depth of coma, brain imaging, organ malperfusion, age and frailty, family wishes
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACC/AHA: aortic disease; AATS: acute type A dissection
- *Documents:* [2022 ACC/AHA Guideline for the Diagnosis and Management of Aortic Disease: A Report of the…](https://doi.org/10.1161/cir.0000000000001106) (2022)
- <sub>`heart-011`, checked by an AI acting as a specialist</sub>

**Place a stent graft early for an uncomplicated type B dissection?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Medical therapy with repeat scans / Stent graft in the subacute phase
- *It depends on:* aortic diameter, false lumen size, entry tear size, ongoing pain or hypertension, organ perfusion, landing zone
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* STS/AATS: type B aortic dissection; ACC/AHA: aortic disease
- *Documents:* [2022 ACC/AHA Guideline for the Diagnosis and Management of Aortic Disease: A Report of the…](https://doi.org/10.1161/cir.0000000000001106) (2022)
- <sub>`heart-012`, checked by an AI acting as a specialist</sub>

**Repair or watch a penetrating ulcer of the descending aorta?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Pressure control with repeat CT / Stent graft / Open repair
- *It depends on:* pain that persists, ulcer width and depth, wall hematoma or contained rupture, growth between scans, landing zone and access, surgical risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: aortic disease
- *Documents:* [2022 ACC/AHA Guideline for the Diagnosis and Management of Aortic Disease: A Report of the…](https://doi.org/10.1161/cir.0000000000001106) (2022)
- <sub>`heart-083`, checked by an AI acting as a specialist</sub>

**Repair the aorta first or reopen the gut arteries first in type A dissection with bowel ischemia?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Immediate aortic repair / Reopen gut arteries then repair the aorta / Both in one hybrid operation / Comfort care
- *It depends on:* belly pain and lactate trend, gut artery flow on CT, tamponade or rupture, hours since onset, blood pressure, catheter team on site
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: aortic disease; AATS: acute type A dissection
- *Documents:* [2022 ACC/AHA Guideline for the Diagnosis and Management of Aortic Disease: A Report of the…](https://doi.org/10.1161/cir.0000000000001106) (2022)
- <sub>`heart-084`, checked by an AI acting as a specialist</sub>

**Replace only the underside of the arch, or extend the repair, in acute type A dissection?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Hemiarch repair / Hemiarch plus uncovered arch stent / Total arch with frozen elephant trunk
- *It depends on:* tear site, arch diameter, flap into arch branches, organ or limb malperfusion, age and stability, genetic aortic disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: aortic disease; FDA: AMDS Hybrid Prosthesis label
- *Documents:* [2022 ACC/AHA Guideline for the Diagnosis and Management of Aortic Disease: A Report of the…](https://doi.org/10.1161/cir.0000000000001106) (2022); [AMDS Hybrid Prosthesis, premarket approval P250055](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpma/pma.cfm?id=P250055) (2026)
- <sub>`heart-085`, checked by an AI acting as a specialist</sub>

**Which rescue for type B dissection when pain persists or an organ or leg loses blood flow?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stent graft, with branch stents if needed / Flap opening by catheter or bypass / Open aortic repair / More drugs with repeat CT within hours
- *It depends on:* rupture or blood in the chest, gut, kidney or leg ischemia, lactate, pain despite drugs, landing zone and access, genetic aortic disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: aortic disease; STS/AATS: type B aortic dissection
- *Documents:* [2022 ACC/AHA Guideline for the Diagnosis and Management of Aortic Disease: A Report of the…](https://doi.org/10.1161/cir.0000000000001106) (2022)
- <sub>`heart-086`, checked by an AI acting as a specialist</sub>

**Is new chest pain after a thoracic stent graft a tear running back into the ascending aorta?**

- *When:* Monitor · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* CT aortogram now / Echocardiogram through the gullet in the operating room / Coronary angiogram first
- *It depends on:* days since the stent graft, reason for the graft, graft oversizing, new heart murmur or fluid around the heart, pulse difference, ECG and troponin
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: aortic disease; SVS: thoracic endovascular repair
- *Documents:* [2022 ACC/AHA Guideline for the Diagnosis and Management of Aortic Disease: A Report of the…](https://doi.org/10.1161/cir.0000000000001106) (2022)
- <sub>`heart-087`, checked by an AI acting as a specialist</sub>

**Let blood pressure rise in dissection when urine output falls, confusion starts or legs weaken?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Raise the pressure goal and repeat CT now / Keep the goal and repeat CT now / Urgent procedure for the blocked branch
- *It depends on:* systolic pressure in both arms, urine output and lactate, mental state, leg strength, heart rate, branch artery flow on CT
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: aortic disease
- *Documents:* [2022 ACC/AHA Guideline for the Diagnosis and Management of Aortic Disease: A Report of the…](https://doi.org/10.1161/cir.0000000000001106) (2022)
- <sub>`heart-088`, checked by an AI acting as a specialist</sub>

**Repair a chronically dissected descending aorta that is enlarging, or keep scanning?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Keep scanning with pressure control / Stent graft with false channel closure / Open repair
- *It depends on:* total diameter, growth rate, flow in the false channel, genetic aortic disease, branches fed by the false channel, surgical risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: aortic disease; STS/AATS: type B aortic dissection
- *Documents:* [2022 ACC/AHA Guideline for the Diagnosis and Management of Aortic Disease: A Report of the…](https://doi.org/10.1161/cir.0000000000001106) (2022)
- <sub>`heart-089`, checked by an AI acting as a specialist</sub>

**Which scan schedule after repair or drug treatment of an aortic dissection?**

- *When:* Hand over and follow up · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* CT at set early dates then yearly / MRI instead of CT / Closer scans for growth or symptoms
- *It depends on:* dissection type and repair, aortic diameter, open false channel, genetic aortic disease, kidney function, pregnancy or young age
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: aortic disease
- *Documents:* [2022 ACC/AHA Guideline for the Diagnosis and Management of Aortic Disease: A Report of the…](https://doi.org/10.1161/cir.0000000000001106) (2022)
- <sub>`heart-275`, draft</sub>

</details>

<details>
<summary><b>Acute limb ischemia</b> (8)</summary>

**Transfer a cold, numb leg at once, or scan it at the local hospital first?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Start heparin and transfer now / CT angiogram then transfer / Operate locally / Comfort care
- *It depends on:* foot movement and feeling, hours since onset, Doppler signal, travel time, vascular team on site, heparin safe to start
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: peripheral artery disease; AHA: peripheral artery disease in acute care
- *Documents:* [2024 ACC/AHA/AACVPR/APMA/ABC/SCAI/SVM/SVN/SVS/SIR/VESS Guideline for the Management of Lower…](https://doi.org/10.1161/cir.0000000000001251) (2024); [Peripheral Artery Disease in Acute Care Settings: Diagnosis and Management of Common…](https://doi.org/10.1161/cir.0000000000001479) (2026)
- <sub>`heart-262`, draft</sub>

**Which search for the source after a leg artery clot with no clear cause?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Heart echo and rhythm monitoring / Add CT of the whole aorta / Add clotting and cancer tests
- *It depends on:* heart rhythm history, leg artery disease in the other leg, recent heart attack, cancer or clotting history, age, plaque or clot in the aorta on CT
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: peripheral artery disease
- *Documents:* [2024 ACC/AHA/AACVPR/APMA/ABC/SCAI/SVM/SVN/SVS/SIR/VESS Guideline for the Management of Lower…](https://doi.org/10.1161/cir.0000000000001251) (2024); [Peripheral Artery Disease in Acute Care Settings: Diagnosis and Management of Common…](https://doi.org/10.1161/cir.0000000000001479) (2026)
- <sub>`heart-090`, checked by an AI acting as a specialist</sub>

**Dissolve clot first or bypass at once for a blocked popliteal aneurysm?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Clot dissolving then bypass / Immediate vein bypass with clot removal / Stent graft after clot removal / Primary amputation
- *It depends on:* feeling and strength in the foot, hours since onset, open calf arteries on imaging, usable vein, bleeding risk, surgical fitness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SVS: popliteal artery aneurysm
- *Documents:* [The Society for Vascular Surgery clinical practice guidelines on popliteal artery aneurysms](https://doi.org/10.1016/j.jvs.2021.04.040) (2022)
- <sub>`heart-091`, checked by an AI acting as a specialist</sub>

**Open the artery at once, image first, or amputate a cold painless leg?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Emergency surgery / CT angiogram then surgery or catheter treatment / Primary amputation / Comfort care
- *It depends on:* motor and sensory loss, hours since onset, Doppler signal, atrial fibrillation or prior graft, muscle rigidity, fitness and wishes
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACC/AHA: peripheral artery disease
- *Documents:* [2024 ACC/AHA/AACVPR/APMA/ABC/SCAI/SVM/SVN/SVS/SIR/VESS Guideline for the Management of Lower…](https://doi.org/10.1161/cir.0000000000001251) (2024); [Peripheral Artery Disease in Acute Care Settings: Diagnosis and Management of Common…](https://doi.org/10.1161/cir.0000000000001479) (2026)
- <sub>`heart-013`, checked by an AI acting as a specialist</sub>

**Open the leg compartments when blood flow is restored to an acutely blocked leg?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Prophylactic fasciotomy at revascularization / Hourly checks / Measure pressures
- *It depends on:* ischemia hours, calf firmness, pain on stretch, compartment pressure, creatine kinase, ability to report pain
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: peripheral artery disease; AAOS: acute compartment syndrome
- *Documents:* [2024 ACC/AHA/AACVPR/APMA/ABC/SCAI/SVM/SVN/SVS/SIR/VESS Guideline for the Management of Lower…](https://doi.org/10.1161/cir.0000000000001251) (2024)
- <sub>`heart-014`, checked by an AI acting as a specialist</sub>

**Operate on a cold arm with a blocked artery, or give heparin alone?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Clot removal through the elbow / Heparin and close checks / CT angiogram then catheter treatment
- *It depends on:* hand strength and feeling, hours since onset, Doppler signal, atrial fibrillation, frailty, dominant hand and daily needs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`heart-092`, checked by an AI acting as a specialist</sub>

**Remove the line, give heparin or operate when a child's leg turns cold after artery puncture?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Remove the catheter and watch briefly / Heparin / Clot-dissolving drug / Surgical repair or clot removal
- *It depends on:* age and weight, hours since puncture, catheter still in place, Doppler signal and foot movement, bleeding risk, recent surgery or prematurity
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACCP: antithrombotic therapy in newborns and children
- <sub>`heart-093`, checked by an AI acting as a specialist</sub>

**Reopen a suddenly blocked leg bypass graft, make a new one or leave it?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Catheter clot dissolving or suction / Open clot removal and graft revision / New bypass / Anticoagulant and watch if the limb is not threatened
- *It depends on:* feeling and strength in the foot, days since blockage, weeks since surgery, vein or synthetic graft, vein left for a new bypass, bleeding risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: peripheral artery disease
- *Documents:* [2024 ACC/AHA/AACVPR/APMA/ABC/SCAI/SVM/SVN/SVS/SIR/VESS Guideline for the Management of Lower…](https://doi.org/10.1161/cir.0000000000001251) (2024); [Peripheral Artery Disease in Acute Care Settings: Diagnosis and Management of Common…](https://doi.org/10.1161/cir.0000000000001479) (2026)
- <sub>`heart-094`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Airway narrowing and bleeding</b> (4)</summary>

**Go straight to surgery when a tracheostomy bleeds briskly in its first weeks?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Overinflate cuff or press artery and operate / Bronchoscopy in the operating room / CT angiogram if bleeding stopped / Artery stent
- *It depends on:* days since tracheostomy, volume, warning bleed, pulsing tube, bleeding stopped by cuff, low tube position
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`heart-095`, checked by an AI acting as a specialist</sub>

**Repair a windpipe-to-esophagus hole now, or wait until the patient is off the ventilator?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Tube cuff below hole, feed by bowel and wait / Surgical repair now / Stent airway or esophagus / Comfort care
- *It depends on:* ventilator settings, hole size and level, cancer or tube injury, repeated aspiration, nutrition, infection
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`heart-096`, checked by an AI acting as a specialist</sub>

**Repair or watch a windpipe tear found after intubation?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch with antibiotics / Tube placed beyond the tear / Surgical repair / Airway stent
- *It depends on:* length and depth, ventilation still possible, air spreading, infection in the chest, need for ventilator, distance from the fork
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`heart-097`, checked by an AI acting as a specialist</sub>

**Resect, dilate or stent a windpipe narrowed after intubation or tracheostomy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Dilate by bronchoscopy / Resect and rejoin / Temporary stent / Tracheostomy or T-tube
- *It depends on:* length and level of narrowing, active inflammation, ventilator or steroid need, other illness, earlier dilations, breathing at rest
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACCP: central airway obstruction
- *Documents:* [Applying the CHEST Guidelines for Management of Central Airway Obstruction](https://doi.org/10.1016/j.chpulm.2026.100251) (2026)
- <sub>`heart-098`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Aortic valve disease</b> (8)</summary>

**Go ahead with open-heart surgery when the predicted risk of death or disability is high?**

- *When:* Risk and prognosis · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Operate as planned / Improve strength and treat risks, then reassess / Choose a catheter procedure / Treat with drugs and symptom care
- *It depends on:* surgical risk score, frailty and walking speed, kidney, liver and lung disease, porcelain aorta or past chest surgery, expected gain in years and function, patient goals
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACC/AHA: valvular heart disease; ACC/AHA/SCAI: coronary revascularization
- *Documents:* [2020 ACC/AHA Guideline for the Management of Patients With Valvular Heart Disease: Executive…](https://doi.org/10.1161/cir.0000000000000932) (2021); [2021 ACC/AHA/SCAI Guideline for Coronary Artery Revascularization: A Report of the American…](https://doi.org/10.1016/j.jacc.2021.09.006) (2022)
- <sub>`heart-255`, draft</sub>

**Add aortic valve replacement for moderate stenosis when operating for another heart problem?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Replace the valve now / Leave it and plan a catheter valve later / Leave it and repeat echo
- *It depends on:* speed of narrowing on past echoes, valve calcium, age and life expectancy, main operation planned, annulus size for a later catheter valve, added risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: valvular heart disease
- *Documents:* [2020 ACC/AHA Guideline for the Management of Patients With Valvular Heart Disease: Executive…](https://doi.org/10.1161/cir.0000000000000932) (2021)
- <sub>`heart-099`, checked by an AI acting as a specialist</sub>

**Choose a mechanical or a tissue valve for an adult having surgical valve replacement?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Tissue valve / Mechanical valve / Pulmonary autograft at an experienced center
- *It depends on:* age, ability and wish to take warfarin, bleeding risk, pregnancy plans, valve position, acceptance of a later repeat procedure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: valvular heart disease
- *Documents:* [2020 ACC/AHA Guideline for the Management of Patients With Valvular Heart Disease: Executive…](https://doi.org/10.1161/cir.0000000000000932) (2021); [2020 ACC/AHA Guideline for the Management of Patients With Valvular Heart Disease](https://www.ahajournals.org/doi/10.1161/CIR.0000000000000923) (2021)
- *Also faced in:* [Cardiology](cardiology.md)
- <sub>`heart-100`, checked by an AI acting as a specialist</sub>

**Enlarge a small aortic root at valve replacement, or fit a smaller valve?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Enlarge the root and fit a larger valve / Replace the root / Fit a high-flow or sutureless valve / Catheter valve instead
- *It depends on:* annulus size against body size, age and life expectancy, activity level, calcium in root, planned second valve later, added surgical risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AATS/STS: small aortic root and annulus
- *Documents:* [The 2026 American Association for Thoracic Surgery/The Society of Thoracic Surgeons (AATS/STS)…](https://doi.org/10.1016/j.athoracsur.2026.11.001) (2026)
- <sub>`heart-101`, checked by an AI acting as a specialist</sub>

**Keep the patient's own valve when replacing an enlarged aortic root?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Valve-sparing root replacement / Root replacement with mechanical valve / Root replacement with tissue valve
- *It depends on:* leaflet quality and number, leak severity, gene variant or connective tissue disease, age and pregnancy plans, emergency or planned surgery, surgeon experience
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: aortic disease
- *Documents:* [2022 ACC/AHA Guideline for the Diagnosis and Management of Aortic Disease: A Report of the…](https://doi.org/10.1016/j.jacc.2022.08.004) (2022)
- <sub>`heart-102`, checked by an AI acting as a specialist</sub>

**Replace a mildly enlarged ascending aorta during surgery on a bicuspid valve?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Valve surgery alone with aortic scans / Replace ascending aorta too / Replace root and ascending aorta
- *It depends on:* aortic diameter against height, growth rate, family history of dissection, root or tubular shape, age, added surgical risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: aortic disease
- *Documents:* [2022 ACC/AHA Guideline for the Diagnosis and Management of Aortic Disease: A Report of the…](https://doi.org/10.1016/j.jacc.2022.08.004) (2022)
- <sub>`heart-103`, checked by an AI acting as a specialist</sub>

**Offer a pulmonary autograft (Ross operation) to a young adult, or fit a manufactured valve?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Pulmonary autograft at an experienced center / Tissue valve accepting later replacement / Mechanical valve with lifelong warfarin / Valve repair if suitable
- *It depends on:* age, pregnancy plans, leaking or narrowed valve, aorta and annulus size, connective tissue disease, surgeon's experience with pulmonary autograft
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: valvular heart disease
- *Documents:* [2020 ACC/AHA Guideline for the Management of Patients With Valvular Heart Disease: Executive…](https://doi.org/10.1161/cir.0000000000000932) (2021)
- <sub>`heart-104`, checked by an AI acting as a specialist</sub>

**Open the chest, seal or watch when the aortic annulus tears during catheter valve placement?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Drain, reverse heparin and watch / Second catheter valve to seal / Emergency open repair / Comfort care if surgery was declined
- *It depends on:* blood pressure, fluid around the heart, contained or free leak, position of valve, wishes about emergency surgery agreed beforehand, frailty
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: valvular heart disease
- <sub>`heart-105`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Blood use in heart surgery</b> (1)</summary>

**Give back the patient's washed shed blood or order donor red cells during heart surgery?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Process and return shed blood / Give donor red cells / Concentrate the pump volume first / Accept the level and recheck
- *It depends on:* hemoglobin now, amount collected, infection or cancer in the field, clotting factors lost, speed of bleeding, blood refused
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SCA/STS: patient blood management; AABB: cell recovery
- <sub>`heart-291`, draft</sub>

</details>

<details>
<summary><b>Blunt aortic injury</b> (1)</summary>

**Repair a traumatic aortic tear now, later or not at all?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stent graft now / Delayed stent graft / Blood pressure control with repeat CT / Open repair when a stent graft will not fit
- *It depends on:* injury grade, blood outside the aorta, brain injury, other bleeding, blood pressure control, stent graft fit
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* SVS: blunt thoracic aortic injury; EAST: blunt aortic injury
- *Documents:* [2022 ACC/AHA Guideline for the Diagnosis and Management of Aortic Disease: A Report of the…](https://doi.org/10.1161/cir.0000000000001106) (2022); [The Society for Vascular Surgery clinical practice guideline on the management of blunt…](https://doi.org/10.1016/j.jvs.2026.02.013) (2026)
- <sub>`heart-016`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Carotid artery disease</b> (9)</summary>

**Delay carotid surgery after a large stroke or bleeding into the stroke?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Operate within two weeks / Wait for weeks and rescan / Drugs alone
- *It depends on:* infarct size, disability score, consciousness, bleeding on repeat scan, days since stroke, new or fluctuating symptoms
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SVS: extracranial cerebrovascular disease
- *Documents:* [Society for Vascular Surgery clinical practice guidelines for management of extracranial…](https://doi.org/10.1016/j.jvs.2021.04.073) (2022)
- <sub>`heart-106`, checked by an AI acting as a specialist</sub>

**Offer a procedure or drugs alone for a tight carotid narrowing with no symptoms?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Intensive drug therapy alone / Stent plus drug therapy / Endarterectomy plus drug therapy
- *It depends on:* degree of narrowing, age and life expectancy, plaque features and silent brain infarcts, center's procedural stroke rate, neck and arch anatomy, patient preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SVS: extracranial cerebrovascular disease
- *Documents:* [Society for Vascular Surgery clinical practice guidelines for management of extracranial…](https://doi.org/10.1016/j.jvs.2021.04.073) (2022); [SVS Issues Commentary on CREST-2](https://evtoday.com/news/svs-issues-commentary-on-crest-2?c4src=center) (2025)
- *Also faced in:* [Neurology and stroke](neurology-and-stroke.md)
- <sub>`heart-107`, checked by an AI acting as a specialist</sub>

**Treat a carotid artery that has narrowed again after surgery or stenting?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Drugs and repeat ultrasound / Stent / Repeat open surgery
- *It depends on:* symptoms, degree of narrowing and progression, months since the first procedure, state of the other carotid, neck scar or radiation, life expectancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SVS: extracranial cerebrovascular disease
- *Documents:* [Society for Vascular Surgery clinical practice guidelines for management of extracranial…](https://doi.org/10.1016/j.jvs.2021.04.073) (2022)
- <sub>`heart-108`, checked by an AI acting as a specialist</sub>

**Which carotid procedure once intervention is chosen: open surgery, neck-access stent or groin stent?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Endarterectomy / Neck-access stent / Groin-access stent
- *It depends on:* recent symptoms, age, arch and neck anatomy, prior neck surgery or radiation, plaque calcification, heart and lung risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SVS: extracranial cerebrovascular disease; CMS: carotid stenting coverage
- *Documents:* [Society for Vascular Surgery clinical practice guidelines for management of extracranial…](https://doi.org/10.1016/j.jvs.2021.04.073) (2022); [SVS Issues Commentary on CREST-2](https://evtoday.com/news/svs-issues-commentary-on-crest-2?c4src=center) (2025)
- <sub>`heart-058`, checked by an AI acting as a specialist</sub>

**Is this carotid stent covered by Medicare as planned, or is something missing?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Book the stent / Add the missing test or assessment / Complete and record the shared decision visit / Offer another covered treatment
- *It depends on:* degree of narrowing and how measured, symptoms, second imaging test, neurology assessment recorded, shared decision visit recorded
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* CMS: National Coverage Determination for carotid stenting
- <sub>`heart-287`, draft</sub>

**Which blood-thinning plan around carotid surgery or stenting?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Aspirin alone / Aspirin plus clopidogrel / Anticoagulant plus one antiplatelet / Switch clopidogrel to another drug
- *It depends on:* surgery or stent, drugs already taken, reason for an anticoagulant, recent stroke size, bleeding risk, poor clopidogrel response
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SVS: extracranial cerebrovascular disease
- *Documents:* [Society for Vascular Surgery clinical practice guidelines for management of extracranial…](https://doi.org/10.1016/j.jvs.2021.04.073) (2022)
- <sub>`heart-109`, checked by an AI acting as a specialist</sub>

**Is severe headache or a seizure days after carotid repair brain swelling from restored flow?**

- *When:* Monitor · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Lower pressure in ICU with CT now / CT angiogram for a blocked artery first / Hold blood thinners and call neurosurgery
- *It depends on:* blood pressure, headache side, seizure or new weakness, CT for bleeding or swelling, artery patency on ultrasound, blood thinners
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SVS: extracranial cerebrovascular disease
- *Documents:* [Society for Vascular Surgery clinical practice guidelines for management of extracranial…](https://doi.org/10.1016/j.jvs.2021.04.073) (2022)
- <sub>`heart-110`, checked by an AI acting as a specialist</sub>

**Open the wound at the bedside or intubate first for a swelling neck after carotid surgery?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Open the wound now, then secure the airway / Intubate at once, then explore / Explore in the operating room under local anesthesia / Close watch for a small stable swelling
- *It depends on:* noisy breathing, oxygen level, speed of swelling, voice or swallowing change, airway expert present, blood thinners given
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SVS: extracranial cerebrovascular disease
- *Documents:* [Society for Vascular Surgery clinical practice guidelines for management of extracranial…](https://doi.org/10.1016/j.jvs.2021.04.073) (2022)
- <sub>`heart-111`, checked by an AI acting as a specialist</sub>

**Reopen the artery at once or image first for a new stroke right after carotid surgery?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Reopen the artery now / CT and CT angiogram first / Catheter clot removal in the brain / Drugs and watch
- *It depends on:* minutes since surgery, stroke severity, artery flow on bedside ultrasound, CT for bleeding, how the artery was closed, catheter team on site
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SVS: extracranial cerebrovascular disease
- *Documents:* [Society for Vascular Surgery clinical practice guidelines for management of extracranial…](https://doi.org/10.1016/j.jvs.2021.04.073) (2022)
- <sub>`heart-112`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Chest drains after heart surgery</b> (2)</summary>

**Is a sudden stop in chest drain flow good news or a blocked drain?**

- *When:* Monitor · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Clear the drain and recheck / Bedside echo now / Call the surgeon to the bedside ready to reopen / Keep hourly records
- *It depends on:* flow in the last hours, clot in the tubing, neck veins and blood pressure, rising filling pressures, drug support going up, bedside echo
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ERAS Cardiac Society: chest drain management; STS: postoperative cardiac care
- <sub>`heart-298`, draft</sub>

**Remove the drains around the heart today, or wait?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Remove all today / Remove some and keep one / Keep until output falls further
- *It depends on:* fluid in the last hours, color of the fluid, air leak, anticoagulant starting, clotting tests, patient walking
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ERAS Cardiac Society: chest drain management
- <sub>`heart-299`, draft</sub>

</details>

<details>
<summary><b>Chest drains after lung surgery</b> (3)</summary>

**Is cloudy drain fluid after chest surgery lymph fluid, pus or a leak from the esophagus?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Send triglycerides, amylase and culture together / CT or swallow study today / Start antibiotics and call the surgeon now
- *It depends on:* operation done, day after surgery, color after eating fat, fever and white cells, fluid triglycerides, volume, fluid amylase
- *AI:* ● recommends. Today: early research
- *Guidance to check:* STS: thoracic surgery complications; AATS: empyema
- <sub>`heart-307`, draft</sub>

**Put the chest drain on suction or on water seal today?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Water seal / Gentle suction / Suction at night and water seal by day
- *It depends on:* air leak size, lung fully open on X-ray, air under the skin, oxygen need, day after surgery, patient walking
- *AI:* ● recommends. Today: early research
- *Guidance to check:* STS: pleural drains after lobectomy
- *Documents:* [The Society of Thoracic Surgeons Expert Consensus Document on the Management of Pleural Drains…](https://experts.umn.edu/en/publications/the-society-of-thoracic-surgeons-expert-consensus-document-on-the/) (2024)
- <sub>`heart-305`, draft</sub>

**X-ray every patient after the chest drain comes out, or only those with symptoms?**

- *When:* Monitor · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* No X-ray and watch / X-ray in a few hours / X-ray now
- *It depends on:* air leak before removal, breathlessness or oxygen fall, trouble during removal, last X-ray result, going home today
- *AI:* ● recommends. Today: early research
- *Guidance to check:* STS: pleural drains after lobectomy; ACR: chest imaging after procedures
- <sub>`heart-306`, draft</sub>

</details>

<details>
<summary><b>Chest wall and diaphragm</b> (5)</summary>

**Biopsy a rib or breastbone mass first, or remove it whole?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Needle biopsy / Open biopsy placed within later surgery / Remove whole without biopsy / Watch a benign-looking lesion
- *It depends on:* size and growth, cancer history, blood and urine protein tests, cartilage look on CT, pain, chest wall loss if removed
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: bone cancer
- <sub>`heart-113`, checked by an AI acting as a specialist</sub>

**Offer nerve-cutting chest surgery for severe hand sweating?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Creams or iontophoresis / Tablets or botulinum toxin / Keyhole nerve cutting
- *It depends on:* sites affected, treatments already failed, resting heart rate, body weight, acceptance of sweating elsewhere, age
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* STS: hyperhidrosis surgery; International Hyperhidrosis Society: hand sweating
- <sub>`heart-114`, checked by an AI acting as a specialist</sub>

**Remove an infected collarbone-breastbone joint or treat with antibiotics alone?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Antibiotics alone / Drain and clean / Remove the joint with muscle cover
- *It depends on:* abscess or bone loss on CT, spread into the chest, bacteremia, injection drug use, days of failed antibiotics, organism
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`heart-115`, checked by an AI acting as a specialist</sub>

**Repair a sunken chest in a teenager now, wait or use a non-surgical device?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Exercise and support / Suction bell / Bar repair now / Wait for later growth
- *It depends on:* age and growth left, depth index on CT, heart or lung limits on exercise, chest stiffness, distress about looks, metal allergy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Chest Wall International Group: pectus care
- *Documents:* [The pectus care guidelines: best practice consensus guidelines from the joint specialist…](https://doi.org/10.1093/ejcts/ezae166) (2024)
- <sub>`heart-116`, checked by an AI acting as a specialist</sub>

**Tighten a paralyzed diaphragm surgically, or wait for the nerve to recover?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Wait and retest / Surgical tightening / Nerve repair or pacing / Night mask support
- *It depends on:* breathlessness and lung function, months since onset, one or both sides, cause of nerve injury, body weight, sleep apnea
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [(Thoracic Surgical Management of Unilateral Symptomatic Diaphragmatic Paralysis: Consensus…](https://doi.org/10.1055/a-2738-2839) (2025)
- <sub>`heart-117`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Child lung malformation</b> (1)</summary>

**Remove or watch a lung malformation found before birth in a well baby?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Planned removal in infancy / Scan and watch / Gene test and early removal if tumor risk
- *It depends on:* type and size on CT, feeding blood vessel, infection or breathing trouble, more than one cyst, family history of childhood lung tumor, family wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`heart-271`, draft</sub>

</details>

<details>
<summary><b>Complications after heart surgery</b> (14)</summary>

**Give an amino acid infusion, a kidney care bundle or usual care to protect kidneys at heart surgery?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Usual care / Kidney care bundle for high-risk patients / Amino acid infusion / Bundle plus amino acid infusion
- *It depends on:* baseline eGFR, urine injury marker result, liver disease, diabetes and planned contrast, bypass length expected, blood pressure drugs stopped or not
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ERAS Cardiac Society/STS: perioperative care in cardiac surgery
- *Documents:* [Perioperative Care in Cardiac Surgery: A Joint Consensus Statement by the Enhanced Recovery…](https://doi.org/10.1016/j.athoracsur.2023.12.006) (2024)
- <sub>`heart-118`, checked by an AI acting as a specialist</sub>

**Which prevention for atrial fibrillation around planned heart surgery?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue beta blocker alone / Add amiodarone / Open the back of the heart sac at surgery / Amiodarone plus opening the sac
- *It depends on:* age, past atrial fibrillation, left atrial size, valve or bypass surgery, slow heart rate or long QT, lung or thyroid disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* STS: atrial fibrillation after cardiac surgery
- *Documents:* [The Society of Thoracic Surgeons 2026 Clinical Practice Guidelines for the Prevention and…](https://doi.org/10.1016/j.athoracsur.2026.04.002) (2026)
- <sub>`heart-119`, checked by an AI acting as a specialist</sub>

**Treat everyone's nose for staph before heart surgery, only carriers, or no one?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Treat everyone / Swab and treat carriers / Skin wash only
- *It depends on:* days until surgery, swab result available in time, known resistant staph, diabetes and obesity, implant or chest artery grafts planned, local mupirocin resistance
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AATS: sternal wound infection
- *Documents:* [A review of the AATS guidelines for the prevention and management of sternal wound infections](https://doi.org/10.1007/s12055-018-0686-3) (2018)
- <sub>`heart-260`, draft</sub>

**Look again for hidden clot around the heart when the ordinary echo looks clear?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Transesophageal echo now / CT chest / Reopen the chest without more imaging / Treat another cause and recheck within the hour
- *It depends on:* blood pressure and filling pressures, urine output and lactate, drains suddenly dry, anticoagulant use, days since surgery, quality of echo views
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASE: transesophageal echo in surgical decisions; STS: resuscitation after cardiac surgery
- *Documents:* [Guidelines for the Use of Transesophageal Echocardiography to Assist with Surgical…](https://doi.org/10.1016/j.echo.2020.03.002) (2020)
- <sub>`heart-120`, checked by an AI acting as a specialist</sub>

**Order CT angiography or operate for belly pain and rising lactate after heart surgery?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* CT angiogram now / Emergency belly surgery / Raise heart output and recheck within the hour / Comfort care
- *It depends on:* belly tenderness, vasopressor dose, aortic disease or balloon pump, low output or atrial fibrillation, kidney function, fitness for another operation
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: imaging of mesenteric ischemia
- <sub>`heart-121`, checked by an AI acting as a specialist</sub>

**Scan the brain now when a patient wakes with weakness, or won't wake, after heart surgery?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* CT and CT angiogram with stroke team now / Stop sedation and re-examine within the hour / EEG plus scan
- *It depends on:* time last known normal, one-sided signs, sedatives still acting and kidney function, seizure movements, bleeding risk today, aortic surgery or atrial fibrillation
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ASA: acute ischemic stroke
- *Documents:* [2026 Guideline for the Early Management of Patients With Acute Ischemic Stroke: A Guideline…](https://doi.org/10.1161/str.0000000000000513) (2026)
- <sub>`heart-122`, checked by an AI acting as a specialist</sub>

**Close with a flap or start vacuum dressing after cleaning out a deep breastbone infection?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Vacuum dressing then delayed closure / Rewire with drains / Muscle or fat flap now / Open packing if unstable
- *It depends on:* bone still alive, pus under the breastbone, sepsis, exposed grafts or heart, diabetes and obesity, chest artery already used
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AATS: sternal wound infection
- *Documents:* [A review of the AATS guidelines for the prevention and management of sternal wound infections](https://doi.org/10.1007/s12055-018-0686-3) (2018)
- <sub>`heart-123`, checked by an AI acting as a specialist</sub>

**Implant a permanent pacemaker for heart block after valve surgery, or wait?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Wait with temporary wires / Permanent pacemaker this admission / New temporary lead if wires fail / Leadless or surface leads if infection
- *It depends on:* days since surgery, underlying rhythm with pacing off, beat width and earlier bundle branch block, valve operated on, pacing wire thresholds, active infection
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA/HRS: bradycardia and conduction delay
- *Documents:* [2018 ACC/AHA/HRS Guideline on the Evaluation and Management of Patients With Bradycardia and…](https://doi.org/10.1016/j.jacc.2018.10.044) (2019); [2018 ACC/AHA/HRS Guideline on the Evaluation and Management of Patients With Bradycardia and…](https://doi.org/10.1161/cir.0000000000000628) (2019)
- <sub>`heart-124`, checked by an AI acting as a specialist</sub>

**Reopen a red or draining sternal wound, or treat it as a surface infection?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Antibiotics and daily wound review / Vacuum dressing after local cleaning / CT chest then decide / Urgent surgical exploration
- *It depends on:* sternal click, drainage type, fever, white count, CT findings, blood cultures
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AATS: sternal wound infection
- *Documents:* [A review of the AATS guidelines for the prevention and management of sternal wound infections](https://doi.org/10.1007/s12055-018-0686-3) (2018)
- <sub>`heart-017`, checked by an AI acting as a specialist</sub>

**Shock, give amiodarone or slow the rate for new atrial fibrillation after heart surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Beta blocker for rate / Amiodarone for rhythm / Electrical cardioversion now / Correct triggers and watch
- *It depends on:* blood pressure, hours in atrial fibrillation, heart rate and ejection fraction, potassium and magnesium, pacing wires present, anticoagulant safe or not
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* STS: atrial fibrillation after cardiac surgery; ACC/AHA/ACCP/HRS: atrial fibrillation
- *Documents:* [The Society of Thoracic Surgeons 2026 Clinical Practice Guidelines for the Prevention and…](https://doi.org/10.1016/j.athoracsur.2026.04.002) (2026)
- <sub>`heart-125`, checked by an AI acting as a specialist</sub>

**Add drugs or a mechanical pump for low heart output on the night after surgery?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Fix filling, rhythm and drugs / Balloon or catheter pump / Heart-lung support (ECMO) / Reopen or angiogram for a fixable cause
- *It depends on:* mixed venous oxygen and lactate, echo of both ventricles, tamponade or graft failure excluded, drug doses rising, rhythm and pacing, exit plan if a pump is placed
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ERAS Cardiac Society: temporary mechanical support; EACTS/STS/AATS: temporary mechanical support
- *Documents:* [Definitions of Cardiogenic Shock and Indications for Temporary Mechanical Circulatory Support:…](https://doi.org/10.1016/j.athoracsur.2025.01.040) (2025); [EACTS/STS/AATS Guidelines on Temporary Mechanical Circulatory Support in Adult Cardiac Surgery](https://doi.org/10.1016/j.athoracsur.2025.09.005) (2026)
- <sub>`heart-126`, checked by an AI acting as a specialist</sub>

**Go back to the operating room for heavy chest drain bleeding, or correct clotting first?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Correct clotting and watch / Re-explore now / Do both at once
- *It depends on:* hourly drain output, clot-based viscoelastic test, platelet count, temperature, hemodynamics, residual heparin
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* STS: patient blood management; SCA: perioperative bleeding
- *Documents:* [Cardiac Surgical Bleeding, Transfusion, and Quality Metrics: Joint Consensus Statement by the…](https://doi.org/10.1016/j.athoracsur.2024.06.039) (2025)
- <sub>`heart-019`, checked by an AI acting as a specialist</sub>

**Reopen the chest for sudden low blood pressure or arrest soon after heart surgery?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Reopen at the bedside now / Return to operating room / Urgent echo / Treat rhythm or volume first
- *It depends on:* drain output change, filling pressures, echo view, rhythm, pacing capture, hours since surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* STS: resuscitation after cardiac surgery
- <sub>`heart-018`, checked by an AI acting as a specialist</sub>

**Start an anticoagulant for new atrial fibrillation after bypass surgery?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* No anticoagulant with rhythm monitoring / Anticoagulant for a limited course then review / Reassess after a day or two
- *It depends on:* duration, stroke risk score, drain output, dual antiplatelet use, kidney function, prior atrial fibrillation
- *AI:* ● recommends. Today: early research
- *Guidance to check:* STS: atrial fibrillation after cardiac surgery; ACC/AHA/ACCP/HRS: atrial fibrillation
- *Documents:* [The Society of Thoracic Surgeons 2026 Clinical Practice Guidelines for the Prevention and…](https://doi.org/10.1016/j.athoracsur.2026.04.002) (2026)
- <sub>`heart-020`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Congenital heart disease</b> (15)</summary>

**Is this baby's risk between single-ventricle operations low enough to go home?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Home with daily oxygen and weight checks / Stay in hospital until the next operation / Fix arch or valve first then decide
- *It depends on:* type of first operation, ECMO after surgery, tricuspid valve leak, arch narrowing on echo, oxygen and opioid need, feeding and family support
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AHA: interstage care of single ventricle
- *Documents:* [Development of a validated risk score for interstage death or transplant after stage I…](https://doi.org/10.1016/j.jtcvs.2019.11.001) (2020); [The NEONATE score predicts freedom from interstage mortality or transplant in a modern cohort](https://doi.org/10.1017/S1047951123003542) (2024)
- <sub>`heart-257`, draft</sub>

**Aim for two ventricles or one in a newborn with a small but usable left heart?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Two-ventricle repair now / Staged growth of the left ventricle / Single-ventricle pathway / Transplant listing
- *It depends on:* mitral and aortic valve size, left ventricle volume on MRI, scarred inner lining, aortic flow, lung pressure, parents' goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* STS: borderline left heart
- *Documents:* [The Society of Thoracic Surgeons (2026) Expert Consensus Document on Management of Borderline…](https://doi.org/10.1016/j.athoracsur.2026.09.059) (2026)
- <sub>`heart-127`, checked by an AI acting as a specialist</sub>

**Choose a catheter or surgical pulmonary valve for a child after tetralogy repair?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Catheter valve / Surgical valve / Wait with yearly MRI and exercise test
- *It depends on:* symptoms, body size and vein access, right ventricle volume and function, outflow shape and coronary closeness, other repairs needed, later valve replacements expected
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* STS: pulmonary valve replacement after tetralogy repair; AHA: outflow problems after tetralogy repair
- *Documents:* [The Society of Thoracic Surgeons/World Society for Pediatric and Congenital Heart…](https://doi.org/10.1016/j.athoracsur.2026.07.010) (2026); [Long-Term Management of Right Ventricular Outflow Tract Dysfunction in Repaired Tetralogy of…](https://doi.org/10.1161/cir.0000000000001291) (2024)
- <sub>`heart-128`, checked by an AI acting as a specialist</sub>

**Do an arterial switch now, or prepare the left ventricle first, in a late-presenting baby?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Switch now with life support ready / Band and shunt then switch / Balloon opening of the atrial wall first / Atrial-level repair
- *It depends on:* age in weeks, left ventricle mass and pressure, open ductus or septal hole, oxygen level, coronary pattern, center's life-support backup
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`heart-129`, checked by an AI acting as a specialist</sub>

**Go on to Fontan surgery now, later or not at all in a child with one ventricle?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Fontan now / Fix valve or narrowed lung artery first / Wait and restudy / Refer for transplant assessment
- *It depends on:* oxygen level and exercise limits, lung artery pressure and size, ventricle function, valve leak, rhythm, age and size
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: Fontan circulation
- <sub>`heart-130`, checked by an AI acting as a specialist</sub>

**Offer staged surgery, transplant or comfort care for a newborn with a tiny left heart?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Staged surgery starting with a shunt or conduit / Hybrid banding and ductal stent first / Transplant listing / Comfort care
- *It depends on:* chamber and valve sizes, septum status, birth weight, genetic diagnosis, right heart function, parents' values
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`heart-021`, checked by an AI acting as a specialist</sub>

**Repair a newborn's aortic coarctation through the side of the chest or the breastbone?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Side-chest repair / Breastbone repair with arch enlargement / Medical care first, then surgery / Balloon or stent as a short bridge
- *It depends on:* size of the arch, site of narrowing, arch branching pattern, other heart defects, weight and prematurity, heart function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* STS: coarctation in newborns and infants
- *Documents:* [The Society of Thoracic Surgeons Clinical Practice Guidelines on the Management of Neonates…](https://doi.org/10.1016/j.athoracsur.2024.04.012) (2024)
- <sub>`heart-131`, checked by an AI acting as a specialist</sub>

**Repair an Ebstein valve in an older child or adult who feels well?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Yearly review with exercise test and MRI / Cone repair now / Repair plus rhythm surgery / Repair plus shunt to unload the right heart
- *It depends on:* exercise test result, oxygen level, right ventricle size on MRI, leak severity, leaflet suited to repair, rhythm problems
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AATS: Ebstein anomaly in children and adults; ACC/AHA: adult congenital heart disease
- *Documents:* [The American Association for Thoracic Surgery (AATS) 2025 Expert Consensus Document:…](https://doi.org/10.1016/j.jtcvs.2025.03.014) (2025); [2025 ACC/AHA/HRS/ISACHD/SCAI Guideline for the Management of Adults With Congenital Heart…](https://doi.org/10.1016/j.jacc.2025.09.006) (2026)
- <sub>`heart-132`, checked by an AI acting as a specialist</sub>

**Repair tetralogy in a blue infant now, or place a shunt or stent first?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Full repair now / Shunt or stent then repair / Drugs and wait
- *It depends on:* weight, prematurity, oxygen level, blue spells, lung artery size, coronary anatomy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AATS: tetralogy of Fallot
- *Documents:* [The American Association for Thoracic Surgery (AATS) 2022 Expert Consensus Document:…](https://doi.org/10.1016/j.jtcvs.2022.07.025) (2023)
- <sub>`heart-022`, checked by an AI acting as a specialist</sub>

**When to repair a complete canal defect in a baby with Down syndrome?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Full repair in early infancy / Repair now for failing growth / Band the lung artery first / Catheter study if presenting late
- *It depends on:* age and weight gain, heart failure on drugs, lung vessel pressure, valve leak, balance of the two ventricles, breathing infections
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: pulmonary hypertension in congenital heart disease
- <sub>`heart-133`, checked by an AI acting as a specialist</sub>

**Which first step for a sick newborn with a badly displaced tricuspid valve (Ebstein)?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Let the ductus close with drugs / Tie off the circular flow urgently / Stent or shunt for lung flow / Single-ventricle palliation or comfort care
- *It depends on:* shock, backward flow through the pulmonary valve and ductus, right ventricle pressure, blocked pulmonary valve, prematurity, heart size on X-ray
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AATS: Ebstein anomaly in newborns
- *Documents:* [The American Association for Thoracic Surgery (AATS) 2024 expert consensus document:…](https://doi.org/10.1016/j.jtcvs.2024.04.018) (2024)
- <sub>`heart-134`, checked by an AI acting as a specialist</sub>

**Operate tonight or stabilize first when a newborn's lung veins are blocked?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Emergency repair / ECMO then repair / Stent the narrowed vein then repair / Transfer now to a heart center
- *It depends on:* oxygen level and acidosis, where the veins drain and narrow, lung edema on X-ray, weight and prematurity, other heart defects, surgical team on site
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`heart-268`, draft</sub>

**Bring a baby between heart operations to hospital for low oxygen or poor weight gain?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Emergency admission / Same-day clinic with echo / Phone recheck today
- *It depends on:* home oxygen reading, weight trend, feeding, breathing effort, fever, shunt type
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: interstage care of single ventricle; AAP: congenital heart disease
- <sub>`heart-023`, checked by an AI acting as a specialist</sub>

**What first when a baby with a lung artery shunt suddenly turns blue?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Heparin, fluid and raise pressure / Reopen the chest now / Catheter opening or stent / Heart-lung support (ECMO) during resuscitation
- *It depends on:* shunt murmur present or gone, exhaled carbon dioxide, blood pressure, airway or tube problem, days since surgery, hematocrit and hydration
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: resuscitation in congenital heart disease
- <sub>`heart-135`, checked by an AI acting as a specialist</sub>

**Which step first for a fast junctional rhythm in an infant just out of heart surgery?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Cool, sedate and reduce inotropes / Pace the atrium faster / Amiodarone, procainamide or ivabradine / Heart-lung support (ECMO)
- *It depends on:* heart rate and blood pressure, body temperature, inotrope dose, magnesium and potassium, atrial pacing wires, residual defect on echo
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/AAP: pediatric advanced life support
- <sub>`heart-136`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Coronary artery surgery</b> (16)</summary>

**Scan the neck arteries before planned bypass surgery?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Ultrasound before surgery / No scan / CT or MR angiogram if symptoms are recent
- *It depends on:* past stroke or transient attack, age, neck bruit, left main disease, leg artery disease, urgency of surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SVS: extracranial cerebrovascular disease; ACC/AHA/SCAI: coronary revascularization
- *Documents:* [Society for Vascular Surgery clinical practice guidelines for management of extracranial…](https://doi.org/10.1016/j.jvs.2021.04.073) (2022)
- <sub>`heart-263`, draft</sub>

**Redo a bypass graft when flow measured before chest closure is poor?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Raise pressure, treat spasm and measure again / Revise the graft now / Accept and watch / Angiogram before leaving the operating room
- *It depends on:* flow rate and pulsatility, graft and target vessel, blood pressure and spasm, ECG and wall motion on echo, competing native flow, added clamp time
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA/SCAI: coronary revascularization
- <sub>`heart-265`, draft</sub>

**Move a person waiting for heart surgery ahead of their planned date?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Keep the date with scheduled symptom checks / Bring the date forward / Admit and operate this stay
- *It depends on:* left main narrowing, angina class and change since listing, ejection fraction and heart failure, type of operation, dialysis, days already waited
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACC/AHA/SCAI: coronary revascularization; Local policy
- *Documents:* [Derivation and validation of a clinical risk score to predict death among patients awaiting…](https://doi.org/10.9778/cmajo.20210031) (2022)
- <sub>`heart-254`, draft</sub>

**Choose bypass surgery or stents for left main or three-vessel disease?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Bypass surgery / Stents / Drug therapy alone / Hybrid procedure
- *It depends on:* coronary complexity score, diabetes, heart pumping function, surgical risk, ability to take two antiplatelets, patient goals
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACC/AHA: coronary revascularization
- *Documents:* [2021 ACC/AHA/SCAI Guideline for Coronary Artery Revascularization: A Report of the American…](https://doi.org/10.1016/j.jacc.2021.09.006) (2022)
- <sub>`heart-024`, checked by an AI acting as a specialist</sub>

**Delay planned bypass surgery to treat iron deficiency or anemia?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Intravenous iron then operate on schedule / Iron plus erythropoietin and a short delay / Look for bleeding first / Operate now with blood conservation
- *It depends on:* hemoglobin, ferritin and transferrin saturation, urgency and symptoms, kidney disease, hidden bleeding, refusal of transfusion
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: anemia and blood management in cardiac surgery; ERAS Cardiac Society: preoperative anemia
- *Documents:* [Perioperative Anemia and Patient Blood Management in Cardiac Surgery: A Scientific Statement…](https://doi.org/10.1161/cir.0000000000001446) (2026); [Perioperative Quality Initiative and Enhanced Recovery After Surgery-Cardiac Society Consensus…](https://doi.org/10.1213/ane.0000000000006148) (2022)
- <sub>`heart-137`, checked by an AI acting as a specialist</sub>

**Do bypass surgery within days of a heart attack, or wait for the heart to recover?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Operate today / Operate later this admission / Discharge and bring back / Stent the culprit and reassess
- *It depends on:* ongoing pain or shock, size of infarct, artery already opened or not, left main or front artery disease, ejection fraction, recent antiplatelet dose
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: acute coronary syndromes; ACC/AHA/SCAI: coronary revascularization
- *Documents:* [2021 ACC/AHA/SCAI Guideline for Coronary Artery Revascularization: A Report of the American…](https://doi.org/10.1016/j.jacc.2021.09.006) (2022)
- <sub>`heart-138`, checked by an AI acting as a specialist</sub>

**Fix a moderate leak of the mitral valve during bypass surgery, or leave it?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Bypass alone and recheck / Bypass plus ring repair / Bypass plus valve replacement / Bypass, then catheter clip if the leak persists
- *It depends on:* cause of the leak, leak severity before anesthesia, live muscle in the infarct zone, ventricle size, atrial fibrillation, added bypass time and risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: valvular heart disease; AATS: bypass surgery in ischemic cardiomyopathy
- *Documents:* [2020 ACC/AHA Guideline for the Management of Patients With Valvular Heart Disease: Executive…](https://doi.org/10.1161/cir.0000000000000932) (2021); [(Interpretation of the American Association for Thoracic Surgery expert consensus document:…](https://doi.org/10.3760/cma.j.cn112137-20210525-01199) (2021)
- <sub>`heart-139`, checked by an AI acting as a specialist</sub>

**Repair a rupture of the heart wall between the ventricles now, or support and wait?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Emergency surgery / Mechanical support then delayed surgery / Catheter closure / Comfort care
- *It depends on:* shock severity, days since heart attack, defect site and size, organ function, support devices available, frailty
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: acute coronary syndromes; AHA: mechanical complications of infarction
- *Documents:* [Mechanical Complications of Acute Myocardial Infarction: A Scientific Statement From the…](https://doi.org/10.1161/cir.0000000000000985) (2021)
- <sub>`heart-025`, checked by an AI acting as a specialist</sub>

**Repeat bypass or stent when old bypass grafts fail?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stent the native artery / Stent the vein graft with clot protection / Repeat bypass surgery / Drug therapy alone
- *It depends on:* which grafts are blocked, open chest artery graft at risk on reentry, native vessels that can be stented, symptoms on full drug therapy, ejection fraction, age and frailty
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA/SCAI: coronary revascularization
- *Documents:* [2021 ACC/AHA/SCAI Guideline for Coronary Artery Revascularization: A Report of the American…](https://doi.org/10.1016/j.jacc.2021.09.006) (2022)
- <sub>`heart-140`, checked by an AI acting as a specialist</sub>

**Treat a tight carotid artery before, with or after bypass surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Bypass alone with best drugs / Carotid surgery first / Both in one operation / Carotid stent then bypass
- *It depends on:* stroke or transient attack in past six months, narrowing on each side, left main or unstable heart disease, planned aortic clamping, surgical risk, neck anatomy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA/SCAI: coronary revascularization; SVS: extracranial cerebrovascular disease
- *Documents:* [2021 ACC/AHA/SCAI Guideline for Coronary Artery Revascularization: A Report of the American…](https://doi.org/10.1016/j.jacc.2021.09.006) (2022); [Society for Vascular Surgery clinical practice guidelines for management of extracranial…](https://doi.org/10.1016/j.jvs.2021.04.073) (2022)
- <sub>`heart-141`, checked by an AI acting as a specialist</sub>

**Use a second artery graft, or a leg vein, for the next most important blocked vessel?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Radial artery graft / Second internal chest artery graft / Leg vein graft
- *It depends on:* how tight the narrowing is and which vessel, age and life expectancy, diabetes and obesity, radial artery size and hand blood flow, kidney failure with dialysis fistula plans, recent wrist catheterization
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA/SCAI: coronary revascularization; AATS: bypass surgery in ischemic cardiomyopathy
- *Documents:* [2021 ACC/AHA/SCAI Guideline for Coronary Artery Revascularization: A Report of the American…](https://doi.org/10.1016/j.jacc.2021.09.006) (2022); [(Interpretation of the American Association for Thoracic Surgery expert consensus document:…](https://doi.org/10.3760/cma.j.cn112137-20210525-01199) (2021)
- <sub>`heart-142`, checked by an AI acting as a specialist</sub>

**What to change when the ascending aorta proves heavily calcified at bypass surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Off-pump grafting without touching the aorta / Bypass pump with another cannulation site and no clamp / Replace the aorta under cooling / Graft only the front vessel and stent the rest
- *It depends on:* extent of calcium on CT and direct ultrasound, vessels needing grafts, heart function, valve disease, stroke history, suitability for stents
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA/SCAI: coronary revascularization
- *Documents:* [2021 ACC/AHA/SCAI Guideline for Coronary Artery Revascularization: A Report of the American…](https://doi.org/10.1016/j.jacc.2021.09.006) (2022)
- <sub>`heart-143`, checked by an AI acting as a specialist</sub>

**Which rescue when a heart attack causes shock and the arteries do not suit stenting?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Open the culprit artery only / Emergency bypass surgery / Temporary heart pump then bypass surgery / Comfort care
- *It depends on:* culprit artery and whether it can be opened, minutes of shock, lactate and organ function, neurologic state after arrest, mechanical complication on echo, age and prior wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: acute coronary syndromes; ACC/AHA/SCAI: coronary revascularization
- *Documents:* [2021 ACC/AHA/SCAI Guideline for Coronary Artery Revascularization: A Report of the American…](https://doi.org/10.1016/j.jacc.2021.09.006) (2022)
- <sub>`heart-144`, checked by an AI acting as a specialist</sub>

**Operate soon or wait after a recent clopidogrel or ticagrelor dose?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Wait for drug washout / Shorten wait using platelet testing / Bridge with a short-acting intravenous antiplatelet / Operate urgently
- *It depends on:* drug and last dose time, stent placed in recent months, ongoing ischemia or left main disease, platelet function test, bleeding history, heart function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA/SCAI: coronary revascularization; ERAS Cardiac Society: cardiac surgical bleeding
- *Documents:* [2021 ACC/AHA/SCAI Guideline for Coronary Artery Revascularization: A Report of the American…](https://doi.org/10.1016/j.jacc.2021.09.006) (2022); [Cardiac Surgical Bleeding, Transfusion, and Quality Metrics: Joint Consensus Statement by the…](https://doi.org/10.1016/j.athoracsur.2024.06.039) (2025)
- *Also faced in:* [Anesthesia and pain](anesthesia-and-pain.md)
- <sub>`heart-026`, checked by an AI acting as a specialist</sub>

**Add a second antiplatelet drug to aspirin after bypass surgery?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Aspirin alone / Aspirin plus clopidogrel or ticagrelor / Anticoagulant plus one antiplatelet drug
- *It depends on:* recent heart attack or stent, vein or artery grafts, on-pump or off-pump surgery, bleeding risk and drain output, need for an anticoagulant, kidney function
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHA: secondary prevention after bypass surgery; ACC/AHA/SCAI: coronary revascularization
- *Documents:* [Secondary Prevention After Coronary Artery Bypass Graft Surgery: 2026 Update: A Scientific…](https://doi.org/10.1161/cir.0000000000001434) (2026)
- <sub>`heart-145`, checked by an AI acting as a specialist</sub>

**Go to angiography or reopen the chest for new ECG changes hours after bypass surgery?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Urgent angiogram and stent / Return to theater and redo the graft / Balloon pump while arranging angiogram / Treat spasm or pericarditis and repeat ECG
- *It depends on:* blood pressure and rhythm, new wall motion change on echo, troponin rise, drain output and tamponade signs, graft flow measured in theater, support drugs needed
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA/SCAI: coronary revascularization
- *Documents:* [2021 ACC/AHA/SCAI Guideline for Coronary Artery Revascularization: A Report of the American…](https://doi.org/10.1016/j.jacc.2021.09.006) (2022)
- <sub>`heart-146`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Discharge after chest surgery</b> (1)</summary>

**Bring back a patient with fever or breathlessness after lung or esophagus surgery?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Emergency department now / Same-day clinic with chest X-ray / Direct readmission to the surgical team / Stay home with a surgical team call within 24 hours when fever is mild and breathing is normal
- *It depends on:* oxygen level and breathing rate, temperature, heart rate and rhythm, days since surgery, chest pain or neck swelling or trouble swallowing, leg swelling, drain or wound change
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`heart-261`, draft</sub>

</details>

<details>
<summary><b>Discharge after heart surgery</b> (6)</summary>

**Bring back a patient with new breathlessness or weight gain a week after heart surgery?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Emergency department now / Same-day clinic with echo and chest X-ray / Direct readmission to the surgical team
- *It depends on:* oxygen saturation and breathing rate, chest pain or fainting, heart rhythm and blood pressure, temperature and wound drainage, weight change and days since surgery, anticoagulant use
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ERAS Cardiac Society/STS: perioperative care in cardiac surgery
- *Documents:* [Perioperative Care in Cardiac Surgery: A Joint Consensus Statement by the Enhanced Recovery…](https://doi.org/10.1016/j.athoracsur.2023.12.006) (2024)
- <sub>`heart-027`, checked by an AI acting as a specialist</sub>

**Send a patient home on day 4 or 5 after heart surgery, or keep them longer?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Home with early clinic visit / Stay another day / Discharge to a rehabilitation facility
- *It depends on:* heart rhythm, oxygen need, walking ability, kidney function trend, wound appearance, help at home
- *AI:* ● recommends. Today: early research
- *Guidance to check:* STS: perioperative care in cardiac surgery
- *Documents:* [Perioperative Care in Cardiac Surgery: A Joint Consensus Statement by the Enhanced Recovery…](https://doi.org/10.1016/j.athoracsur.2023.12.006) (2024)
- <sub>`heart-059`, checked by an AI acting as a specialist</sub>

**Stop amiodarone at the first visit after atrial fibrillation from heart surgery?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop now / Finish a short course then stop / Continue and refer to cardiology
- *It depends on:* rhythm on ECG or monitor, weeks since surgery, atrial fibrillation before surgery, slow heart rate or long QT, lung, liver or thyroid disease, drug interactions
- *AI:* ● recommends. Today: early research
- *Guidance to check:* STS: atrial fibrillation after cardiac surgery
- *Documents:* [The Society of Thoracic Surgeons 2026 Clinical Practice Guidelines for the Prevention and…](https://doi.org/10.1016/j.athoracsur.2026.04.002) (2026)
- <sub>`heart-274`, draft</sub>

**Send the patient home with visits, to rehabilitation or to a nursing facility?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home with nurse and therapy visits / Inpatient rehabilitation / Skilled nursing facility / Stay another day to improve
- *It depends on:* walking and self-care score, helper at home, wound and drain needs, living situation, insurance rules, delirium
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* CMS: discharge planning; APTA: AM-PAC mobility scores and discharge
- <sub>`heart-311`, draft</sub>

**Let the patient drive and lift again after the breastbone was opened?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Clear now / Graded return with a therapist / Wait and examine again in weeks
- *It depends on:* weeks since surgery, clicking or pain in the chest, opioids stopped, type of closure, job demands, strength with therapy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AACVPR: cardiac rehabilitation; CCS: fitness to drive
- <sub>`heart-314`, draft</sub>

**Which way to teach warfarin and wound care when the patient will not manage alone?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Teach the helper with teach-back / Book a home nurse for the first weeks / Use a pill organizer with clinic calls / Delay discharge until safe
- *It depends on:* memory and reading level, language, helper willing, eyesight and hands, phone or video access, distance to clinic
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AHRQ: teach-back and health literacy; Joint Commission: anticoagulant safety
- <sub>`heart-316`, draft</sub>

</details>

<details>
<summary><b>Esophageal cancer</b> (11)</summary>

**Offer esophagectomy, or chemoradiation alone, when predicted surgical risk is high?**

- *When:* Risk and prognosis · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Esophagectomy / Strength and nutrition program then reassess / Chemoradiation without surgery / Symptom care
- *It depends on:* age and performance status, heart, liver and artery disease, body mass index, hospital volume, cell type and response to treatment, patient goals
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ASCO: locally advanced esophageal cancer; NCCN: esophageal cancer
- *Documents:* [Treatment of Locally Advanced Esophageal Carcinoma: ASCO Guideline](https://doi.org/10.1200/jco.20.00866) (2020); [Risk Prediction Model of 90-Day Mortality After Esophagectomy for Cancer](https://doi.org/10.1001/jamasurg.2021.2376) (2021)
- <sub>`heart-258`, draft</sub>

**Offer larynx-removing surgery or chemoradiation for cancer at the very top of the esophagus?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Chemoradiation without planned surgery / Surgery including the larynx / Chemoradiation then planned surgery
- *It depends on:* distance from the voice box muscle, cell type, airway invasion, node spread, voice and swallowing goals, fitness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: esophageal cancer; ASCO: locally advanced esophageal cancer
- *Documents:* [Treatment of Locally Advanced Esophageal Carcinoma: ASCO Guideline](https://doi.org/10.1200/jco.20.00866) (2020)
- <sub>`heart-147`, checked by an AI acting as a specialist</sub>

**Offer rescue esophagectomy when cancer remains or returns after full-dose chemoradiation?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Rescue surgery / Endoscopic removal of a small shallow cancer / Drug treatment / Symptom care
- *It depends on:* site limited to the esophagus on PET, radiation dose and time since, heart and lung fitness, cell type, airway involvement, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: esophageal cancer; AATS: esophageal cancer surgery
- *Documents:* [The 2025 American Association for Thoracic Surgery (AATS) expert consensus document: Surgical…](https://profiles.wustl.edu/en/publications/the-2025-american-association-for-thoracic-surgery-aats-expert-co/) (2025)
- <sub>`heart-148`, checked by an AI acting as a specialist</sub>

**Operate or watch closely when esophageal cancer disappears after chemoradiation?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Planned esophagectomy / Active surveillance with surgery if it returns
- *It depends on:* biopsy and ultrasound findings, PET result, cell type, fitness for surgery, access to repeat endoscopy, patient preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: esophageal cancer
- *Documents:* [The 2025 American Association for Thoracic Surgery (AATS) expert consensus document: Surgical…](https://profiles.wustl.edu/en/publications/the-2025-american-association-for-thoracic-surgery-aats-expert-co/) (2025); [Treatment of Locally Advanced Esophageal Carcinoma: ASCO Guideline](https://doi.org/10.1200/jco.20.00866) (2020)
- <sub>`heart-028`, checked by an AI acting as a specialist</sub>

**Remove an early esophageal cancer through the endoscope, or by esophagectomy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Endoscopic removal, plus ablation of any Barrett's lining / Esophagectomy / Chemoradiation
- *It depends on:* cell type, invasion depth and lymph vessel invasion, tumor grade and size, margin after endoscopic removal, surgical fitness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: esophageal cancer; AGA: Barrett's esophagus with early cancer
- *Documents:* [The 2025 American Association for Thoracic Surgery (AATS) expert consensus document: Surgical…](https://profiles.wustl.edu/en/publications/the-2025-american-association-for-thoracic-surgery-aats-expert-co/) (2025); [AGA Clinical Practice Guideline on Endoscopic Eradication Therapy of Barrett's Esophagus and…](https://doi.org/10.1053/j.gastro.2024.03.019) (2024)
- <sub>`heart-060`, checked by an AI acting as a specialist</sub>

**Refer esophagus removal to a high-volume center, or operate locally?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Refer surgery and aftercare / Refer surgery, give drug treatment locally / Operate locally with an experienced team
- *It depends on:* yearly cases at each hospital, surgical risk, rescue services at night, travel and family support, wait time, tumor stage
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: esophageal cancer
- <sub>`heart-272`, draft</sub>

**Place a feeding tube before chemoradiation when surgery is planned later?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Food supplements with close dietitian follow-up / Small bowel tube / Nose feeding tube
- *It depends on:* weight loss, texture of food managed, dehydration, planned stomach pull-up, treatment length, home support
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASPEN: nutrition support in cancer
- <sub>`heart-149`, checked by an AI acting as a specialist</sub>

**Use keyhole, combined or fully open surgery to remove the esophagus?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Keyhole or robot throughout / Keyhole belly with open chest / Fully open / Route without opening the chest
- *It depends on:* tumor level, earlier chest or belly surgery, lung function, prior chemoradiation, stomach or bowel replacement, team volume
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AATS: esophageal cancer surgery; ERAS: esophagectomy
- *Documents:* [The 2025 American Association for Thoracic Surgery (AATS) expert consensus document: Surgical…](https://profiles.wustl.edu/en/publications/the-2025-american-association-for-thoracic-surgery-aats-expert-co/) (2025); [Guidelines for Perioperative Care in Esophagectomy: Enhanced Recovery After Surgery (ERAS®)…](https://doi.org/10.1007/s00268-018-4786-4) (2019)
- <sub>`heart-150`, checked by an AI acting as a specialist</sub>

**Close the lymph duct early when chyle pours from the drain after esophagectomy?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Diet change and vein feeding / Embolize the duct / Tie off the duct surgically
- *It depends on:* daily volume and trend, days since surgery, effect of fat-free or vein feeding, nutrition and immunity, leak site on imaging, fitness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Multidisciplinary management of adult patients with chylothorax: a consensus statement](https://doi.org/10.1183/13993003.00470-2024) (2024)
- <sub>`heart-151`, checked by an AI acting as a specialist</sub>

**Reoperate, stent or drain a leaking join after esophagectomy?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Endoscopic vacuum or stent plus drainage / Reoperation / Drainage with antibiotics alone / Remove conduit and divert
- *It depends on:* sepsis, leak size, conduit blood supply, contained or free leak, days since surgery, neck or chest join
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`heart-061`, checked by an AI acting as a specialist</sub>

**Take down the pulled-up stomach or give it time when its lining looks dusky on endoscopy?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Take down and divert / Repeat endoscopy within a day / Drain and support without removal
- *It depends on:* sepsis and lactate, patchy or full-thickness change, leak on CT, blood pressure support, days since surgery, drain fluid
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`heart-152`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Esophageal perforation</b> (5)</summary>

**Order a CT swallow study, a fluoroscopy swallow or endoscopy for a suspected esophageal tear?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* CT with swallowed contrast / Fluoroscopy swallow / Endoscopy in the operating room
- *It depends on:* vomiting or recent scope, stability, aspiration risk, air or fluid already seen, food stuck, time since onset
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* STS: esophageal perforation
- *Documents:* [The Society of Thoracic Surgeons (2026) Expert Consensus Document on Management of Esophageal…](https://doi.org/10.1016/j.athoracsur.2026.08.015) (2027)
- <sub>`heart-153`, checked by an AI acting as a specialist</sub>

**Skip swallow tests in a well young person with air around the heart after coughing or vaping?**

- *When:* Choose tests · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* No swallow test, brief watch / CT with swallowed contrast / Admit for observation
- *It depends on:* forceful vomiting, fever, trouble swallowing, pleural fluid, white count, recent scope or injury
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* STS: esophageal perforation
- *Documents:* [The Society of Thoracic Surgeons (2026) Expert Consensus Document on Management of Esophageal…](https://doi.org/10.1016/j.athoracsur.2026.08.015) (2027)
- <sub>`heart-154`, checked by an AI acting as a specialist</sub>

**Divert or remove the esophagus when a vomiting tear is found late with sepsis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Repair over a tissue patch with drainage / Vacuum or stent with chest washout / Divert in the neck and drain / Remove the esophagus
- *It depends on:* shock, tissue quality, lung infection extent, failed stent or repair, underlying esophageal disease, fitness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* STS: esophageal perforation
- *Documents:* [The Society of Thoracic Surgeons (2026) Expert Consensus Document on Management of Esophageal…](https://doi.org/10.1016/j.athoracsur.2026.08.015) (2027)
- <sub>`heart-155`, checked by an AI acting as a specialist</sub>

**How to treat a perforation when cancer or achalasia lies below it?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Repair plus muscle cut on the other side / Stent with drainage / Remove the esophagus / Comfort care
- *It depends on:* cancer stage and curable intent, blockage below the hole, sepsis, hours since injury, fitness, damaged esophagus beyond saving
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* STS: esophageal perforation; AGA: endoscopic management of perforations
- *Documents:* [The Society of Thoracic Surgeons (2026) Expert Consensus Document on Management of Esophageal…](https://doi.org/10.1016/j.athoracsur.2026.08.015) (2027)
- <sub>`heart-156`, checked by an AI acting as a specialist</sub>

**Repair, stent or watch an esophageal perforation?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Emergency surgical repair / Stent plus drainage / Vacuum therapy / Close watch with antibiotics
- *It depends on:* hours since injury, contained or free leak, sepsis, cancer or stricture, site, CT findings
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* STS: esophageal perforation; AGA: endoscopic management of perforations
- *Documents:* [The Society of Thoracic Surgeons (2026) Expert Consensus Document on Management of Esophageal…](https://doi.org/10.1016/j.athoracsur.2026.08.015) (2027)
- <sub>`heart-029`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Heart and lung transplant</b> (13)</summary>

**Accept donor lungs that are larger or smaller than the recipient's chest?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Accept as they are / Accept and trim or use lobes / Decline and wait
- *It depends on:* predicted lung capacity of donor and recipient, fibrosis or emphysema, single or double transplant, chest size on imaging, urgency, sex and height
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* OPTN: lung allocation
- <sub>`heart-157`, checked by an AI acting as a specialist</sub>

**Accept this donor heart or decline and wait?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Accept / Decline / Accept with machine perfusion / Get coronary angiogram first
- *It depends on:* donor age, echo function, expected cold time, circulatory or brain death donor, size match, recipient urgency
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ISHLT: donor heart selection; OPTN: heart allocation
- *Documents:* [The American Association for Thoracic Surgery 2023 Expert Consensus Document: Adult cardiac…](https://doi.org/10.1016/j.jtcvs.2023.03.014) (2023)
- <sub>`heart-031`, checked by an AI acting as a specialist</sub>

**Accept this donor lung, test it on a perfusion machine first, or decline?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Accept / Assess on machine perfusion / Decline
- *It depends on:* oxygen level on full oxygen, chest imaging, smoking history, donor age, circulatory death donor, recipient urgency
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ISHLT: donor heart and lung procurement; FDA: XPS lung perfusion system label
- <sub>`heart-032`, checked by an AI acting as a specialist</sub>

**List for heart and kidney together, or heart first with kidney later if needed?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Heart alone with safety-net kidney listing / Combined heart and kidney / Improve output on a pump then recheck kidneys
- *It depends on:* eGFR and how long it has been low, dialysis need, kidney size and urine protein, reversible low output, urgency status, age
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* OPTN: heart-kidney allocation; ISHLT: heart transplant candidates
- *Documents:* [International Society for Heart and Lung Transplantation Guidelines for the Evaluation and…](https://doi.org/10.1016/j.healun.2024.05.010) (2024)
- <sub>`heart-158`, checked by an AI acting as a specialist</sub>

**List this heart failure patient for transplant now?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* List now / Treat barriers then reassess / Durable pump instead / Do not list, focus on symptom care
- *It depends on:* exercise capacity, lung vessel resistance, kidney function, cancer history, body weight, adherence and support
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ISHLT: heart transplant candidate selection; OPTN: heart allocation
- *Documents:* [International Society for Heart and Lung Transplantation Guidelines for the Evaluation and…](https://doi.org/10.1016/j.healun.2024.05.010) (2024)
- <sub>`heart-030`, checked by an AI acting as a specialist</sub>

**Support a pregnancy after heart or lung transplant, or advise against it?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Change drugs and plan pregnancy / Delay with safe contraception / Advise surrogacy or adoption
- *It depends on:* time since transplant, recent rejection and graft function, donor-specific antibodies, mycophenolate use, kidney function and blood pressure, inherited cause of heart disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ISHLT: reproductive health after transplant
- *Documents:* [Reproductive health after thoracic transplantation: An ISHLT expert consensus statement](https://doi.org/10.1016/j.healun.2022.10.009) (2023)
- <sub>`heart-159`, checked by an AI acting as a specialist</sub>

**Transplant one lung or two?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Two lungs / One lung / Heart and lungs together
- *It depends on:* lung infection or bronchiectasis, lung artery pressure, age and frailty, prior chest surgery on one side, urgency and donor supply, surgical risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* OPTN: lung allocation; ISHLT: lung transplant candidates
- <sub>`heart-160`, checked by an AI acting as a specialist</sub>

**Treat high antibody levels before heart transplant, or wait for a matched donor?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Wait for a donor with no antibody match / Lower antibodies with drugs and plasma exchange / Accept weak antibodies with treatment at surgery
- *It depends on:* antibody breadth and strength, complement-binding antibodies, urgency status, pump or pregnancy or transfusion history, infection risk, expected wait
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ISHLT: heart transplant candidates
- *Documents:* [International Society for Heart and Lung Transplantation Guidelines for the Evaluation and…](https://doi.org/10.1016/j.healun.2024.05.010) (2024)
- <sub>`heart-161`, checked by an AI acting as a specialist</sub>

**Which support when a newly transplanted heart fails in its first day?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Drugs and nitric oxide / Catheter pump for one side / Heart-lung support (ECMO) / Relist for another heart
- *It depends on:* left, right or both ventricles failing, echo and tamponade check, rising drug doses, donor cold time, bleeding, crossmatch result
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ISHLT: early graft dysfunction after heart transplant
- *Documents:* [Summary of the International Society for Heart and Lung Transplantation (ISHLT) Consensus…](https://doi.org/10.1016/j.healun.2025.12.029) (2026)
- <sub>`heart-162`, checked by an AI acting as a specialist</sub>

**Is an exception request justified to raise this patient's heart transplant priority?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Request the exception with evidence / Stay at the present status and review on a set date / Update the status because standard criteria are now met
- *It depends on:* current support and status, failed or unsafe standard options, complications on support, blood group and antibodies, regional review rules, recent measurements
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* OPTN: adult heart allocation policy; ISHLT: heart transplant candidacy
- <sub>`heart-288`, draft</sub>

**Permit restoring blood flow inside the body after circulatory death to recover the heart?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Direct recovery with machine perfusion / Regional perfusion under protocol / Do not recover the heart
- *It depends on:* state law, hospital policy, family consent, time after death, brain flow exclusion, alternative recovery method
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* OPTN: donation after circulatory death; ACP: normothermic regional perfusion
- *Documents:* [The American Association for Thoracic Surgery 2023 Expert Consensus Document: Adult cardiac…](https://doi.org/10.1016/j.jtcvs.2023.03.014) (2023)
- <sub>`heart-033`, checked by an AI acting as a specialist</sub>

**Start or continue heart-lung support (ECMO) as a bridge to lung transplant?**

- *When:* Monitor · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Awake support with rehabilitation / Support while assessment is finished quickly / Ventilator alone / Stop and give comfort care
- *It depends on:* age, single organ failure or more, walking and strength, already listed or not, expected wait, patient's wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ISHLT: life support around lung transplant
- *Documents:* [ISHLT Consensus Statement on the Perioperative use of ECLS in Lung Transplantation: Part I:…](https://doi.org/10.1016/j.healun.2025.07.033) (2026)
- <sub>`heart-163`, checked by an AI acting as a specialist</sub>

**Treat a narrowed airway join after lung transplant, or watch it?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Repeat bronchoscopy and airway clearance / Balloon dilation / Temporary stent / Repeat surgery
- *It depends on:* breathlessness and lung function fall, narrowing on bronchoscopy, dead tissue or gap in wall, fungal infection, weeks since surgery, response to past dilation
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ISHLT: airway complications after lung transplant
- <sub>`heart-164`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Heart-lung machine</b> (2)</summary>

**Give another dose of heart-stopping solution now, or finish the stitches first?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Give a dose now / Finish the short step then give it / Give it by another route / Cool the heart further
- *It depends on:* minutes since the last dose, electrical activity, heart temperature, solution type, minutes of work left, leaking aortic valve
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AmSECT: perfusion standards; STS: myocardial protection
- <sub>`heart-292`, draft</sub>

**Swap a failing oxygenator on bypass, or finish the operation with it?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Raise gas flow, check the supply and watch closely / Cool the patient and swap the unit / Finish quickly and come off bypass
- *It depends on:* oxygen level in the return line, pressure across the unit, clot seen, minutes left on bypass, patient temperature, spare circuit ready
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AmSECT: perfusion standards and failure checklists
- <sub>`heart-293`, draft</sub>

</details>

<details>
<summary><b>Infective endocarditis</b> (8)</summary>

**Use CT or catheter angiography to check coronary arteries before surgery for aortic valve endocarditis?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* CT coronary angiogram / Catheter angiogram avoiding the valve / Go to surgery without coronary imaging
- *It depends on:* vegetation size and mobility on aortic valve, age and coronary risk, prior bypass grafts, kidney function, heart rate and rhythm, urgency of surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: valvular heart disease
- *Documents:* [2020 ACC/AHA Guideline for the Management of Patients With Valvular Heart Disease: Executive…](https://doi.org/10.1161/cir.0000000000000932) (2021)
- <sub>`heart-165`, checked by an AI acting as a specialist</sub>

**Deal with a spleen abscess before, with or after valve surgery for endocarditis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Antibiotics and repeat CT / Drain through the skin first / Remove spleen first / Valve surgery first then treat the spleen
- *It depends on:* abscess or simple infarct on CT, sepsis despite antibiotics, urgency of valve surgery, single or multiple abscesses, bleeding risk on bypass, fitness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AATS: surgery for endocarditis
- <sub>`heart-166`, checked by an AI acting as a specialist</sub>

**Delay valve surgery after an endocarditis stroke?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Operate without delay / Wait weeks and rescan / Treat brain aneurysm first
- *It depends on:* infarct size, bleeding on brain imaging, coma, heart failure severity, aneurysm in brain, recurrent emboli
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AATS: surgery for endocarditis; AHA: infective endocarditis
- *Documents:* [Infective Endocarditis: Diagnosis, Antibiotic Therapy, and Management: A Scientific Statement…](https://doi.org/10.1161/cir.0000000000001466) (2026)
- <sub>`heart-036`, checked by an AI acting as a specialist</sub>

**Offer another valve operation when infection returns after a person injects drugs again?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Repeat operation plus addiction care / Antibiotics plus addiction care / Suction removal if right-sided / Palliative care
- *It depends on:* heart failure or abscess, addiction treatment offered and accepted, time since last operation, surgical risk, housing and support, patient's own goals
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AHA: endocarditis in people who inject drugs; AATS: surgery for endocarditis
- *Documents:* [Management of Infective Endocarditis in People Who Inject Drugs: A Scientific Statement From…](https://doi.org/10.1161/cir.0000000000001090) (2022)
- <sub>`heart-167`, checked by an AI acting as a specialist</sub>

**Operate for an infected replacement valve when heart failure and abscess are absent?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Antibiotics with repeat echo within days / Early repeat valve surgery / Heart CT or PET then decide / Lifelong suppressive antibiotics
- *It depends on:* organism such as staphylococcus, months since valve surgery, leak around valve or loosening, emboli, positive cultures after days of treatment, repeat surgery risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: valvular heart disease; AHA: infective endocarditis
- *Documents:* [2020 ACC/AHA Guideline for the Management of Patients With Valvular Heart Disease: Executive…](https://doi.org/10.1161/cir.0000000000000932) (2021); [Infective Endocarditis: Diagnosis, Antibiotic Therapy, and Management: A Scientific Statement…](https://doi.org/10.1161/cir.0000000000001466) (2026)
- <sub>`heart-168`, checked by an AI acting as a specialist</sub>

**Operate now or finish antibiotics first in left-sided endocarditis?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Emergency surgery today / Surgery within days / Finish antibiotics with planned reassessment / Antibiotics and palliative care when surgery is not wanted or possible
- *It depends on:* heart failure, abscess or heart block, organism, vegetation size and mobility, embolic events, prosthetic valve
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: valvular heart disease; AHA: infective endocarditis
- *Documents:* [2020 ACC/AHA Guideline for the Management of Patients With Valvular Heart Disease: Executive…](https://doi.org/10.1161/cir.0000000000000932) (2021); [Infective Endocarditis: Diagnosis, Antibiotic Therapy, and Management: A Scientific Statement…](https://doi.org/10.1161/cir.0000000000001466) (2026)
- <sub>`heart-035`, checked by an AI acting as a specialist</sub>

**Which procedure for tricuspid endocarditis in a person who injects drugs?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Antibiotics plus addiction care / Suction removal of vegetation / Valve repair / Valve replacement
- *It depends on:* vegetation size, septic lung emboli, valve leak, right heart failure, addiction treatment engagement, prior valve surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AATS: surgery for endocarditis; AHA: endocarditis in people who inject drugs
- *Documents:* [Infective Endocarditis: Diagnosis, Antibiotic Therapy, and Management: A Scientific Statement…](https://doi.org/10.1161/cir.0000000000001466) (2026); [Management of Infective Endocarditis in People Who Inject Drugs: A Scientific Statement From…](https://doi.org/10.1161/cir.0000000000001090) (2022)
- <sub>`heart-037`, checked by an AI acting as a specialist</sub>

**Which reconstruction when endocarditis has formed an abscess in the aortic root?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Patch the abscess and replace the valve / Prosthetic root replacement / Donor human root / Transfer to an experienced center
- *It depends on:* abscess size and tissue lost, natural or prosthetic valve, heart block, organism, age, donor valve available
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AATS: surgery for endocarditis; ACC/AHA: valvular heart disease
- <sub>`heart-169`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Leg artery disease</b> (14)</summary>

**Is calf pain in a young athlete a trapped knee artery rather than a muscle problem?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Ultrasound or MR angiogram with foot movements / Compartment pressure test first / Rest and physical therapy then recheck / Refer to vascular surgery now
- *It depends on:* pain with exercise and recovery time, pulses with foot pointed and flexed, ankle pressure after exercise, both legs affected, smoking, muscle compartment pressures
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`heart-264`, draft</sub>

**Is a toe or forefoot amputation likely to heal without restoring blood flow first?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Amputate now and watch healing / Restore blood flow first / Drain infection now, then restore blood flow / Amputate at a higher level
- *It depends on:* toe pressure or skin oxygen, wound depth, infection grade, pulses and ankle pressure, kidney failure, walking ability
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* SVS: chronic limb-threatening ischemia; ACC/AHA: peripheral artery disease
- *Documents:* [Global vascular guidelines on the management of chronic limb-threatening ischemia](https://doi.org/10.1016/j.jvs.2019.02.016) (2019); [2024 ACC/AHA/AACVPR/APMA/ABC/SCAI/SVM/SVN/SVS/SIR/VESS Guideline for the Management of Lower…](https://doi.org/10.1161/cir.0000000000001251) (2024)
- <sub>`heart-259`, draft</sub>

**Amputate below or above the knee when the leg cannot be saved?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Below the knee / Through the knee / Above the knee / Emergency open amputation then a second stage
- *It depends on:* skin and muscle health at the calf, blood flow at the knee, fixed knee bend, chance of walking again, sepsis, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: peripheral artery disease
- *Documents:* [2024 ACC/AHA/AACVPR/APMA/ABC/SCAI/SVM/SVN/SVS/SIR/VESS Guideline for the Management of Lower…](https://doi.org/10.1161/cir.0000000000001251) (2024)
- <sub>`heart-170`, checked by an AI acting as a specialist</sub>

**Bypass first or balloon first for a limb-threatening foot wound?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Vein bypass / Balloon, stent or hybrid procedure / Wound care without revascularization / Primary amputation
- *It depends on:* usable vein, wound and infection grade, artery pattern, surgical risk, life expectancy, kidney failure
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* SVS: chronic limb-threatening ischemia; ACC/AHA: peripheral artery disease
- *Documents:* [2024 ACC/AHA/AACVPR/APMA/ABC/SCAI/SVM/SVN/SVS/SIR/VESS Guideline for the Management of Lower…](https://doi.org/10.1161/cir.0000000000001251) (2024); [Global vascular guidelines on the management of chronic limb-threatening ischemia](https://doi.org/10.1016/j.jvs.2019.02.016) (2019)
- <sub>`heart-038`, checked by an AI acting as a specialist</sub>

**Offer a procedure for leg pain on walking, or continue exercise and drug therapy?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Supervised exercise and drugs / Balloon or stent / Bypass surgery
- *It depends on:* walking distance, job and lifestyle limits, response to supervised exercise, artery segment involved, smoking, diabetes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: peripheral artery disease; SVS: claudication
- *Documents:* [2024 ACC/AHA/AACVPR/APMA/ABC/SCAI/SVM/SVN/SVS/SIR/VESS Guideline for the Management of Lower…](https://doi.org/10.1161/cir.0000000000001251) (2024); [Society for Vascular Surgery Clinical Practice Guideline on the management of intermittent…](https://doi.org/10.1016/j.jvs.2025.04.041) (2025)
- *Also faced in:* [Cardiology](cardiology.md)
- <sub>`heart-062`, checked by an AI acting as a specialist</sub>

**Offer vein arterialization, wound care or amputation when no leg artery can be reopened?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Vein arterialization / Wound care with pneumatic compression / Major amputation / Pain control and palliative care
- *It depends on:* open vein for turning into an artery, tissue loss and infection, pain, kidney failure, walking ability, life expectancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: peripheral artery disease; FDA: LimFlow system label
- *Documents:* [2024 ACC/AHA/AACVPR/APMA/ABC/SCAI/SVM/SVN/SVS/SIR/VESS Guideline for the Management of Lower…](https://doi.org/10.1161/cir.0000000000001251) (2024)
- <sub>`heart-171`, checked by an AI acting as a specialist</sub>

**Reopen arteries, amputate or give comfort care for foot gangrene in a bedbound or dialysis patient?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Reopen the arteries / Primary amputation / Wound and pain care without a procedure
- *It depends on:* mobility before illness, life expectancy, wound extent and infection, pain, artery pattern, patient wishes
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ACC/AHA: peripheral artery disease; SVS: chronic limb-threatening ischemia
- *Documents:* [2024 ACC/AHA/AACVPR/APMA/ABC/SCAI/SVM/SVN/SVS/SIR/VESS Guideline for the Management of Lower…](https://doi.org/10.1161/cir.0000000000001251) (2024); [Global vascular guidelines on the management of chronic limb-threatening ischemia](https://doi.org/10.1016/j.jvs.2019.02.016) (2019)
- <sub>`heart-172`, checked by an AI acting as a specialist</sub>

**Repair a popliteal aneurysm that causes no symptoms, and by which route?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Ultrasound follow-up / Vein bypass / Stent graft
- *It depends on:* diameter, clot in the sac, open calf arteries, usable vein, knee bending job, fitness and life expectancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SVS: popliteal artery aneurysm
- *Documents:* [The Society for Vascular Surgery clinical practice guidelines on popliteal artery aneurysms](https://doi.org/10.1016/j.jvs.2021.04.040) (2022)
- <sub>`heart-173`, checked by an AI acting as a specialist</sub>

**Which catheter treatment for blocked arteries below the knee in a threatened limb?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Plain balloon / Drug-eluting dissolving scaffold / Drug-eluting stent / Vein bypass instead
- *It depends on:* narrowing length and calcium, vessel size, wound severity, earlier failed balloon, usable vein, kidney failure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SVS: chronic limb-threatening ischemia; FDA: Esprit BTK scaffold label
- *Documents:* [Global vascular guidelines on the management of chronic limb-threatening ischemia](https://doi.org/10.1016/j.jvs.2019.02.016) (2019)
- <sub>`heart-174`, checked by an AI acting as a specialist</sub>

**Which graft for a leg bypass when the main leg vein is unusable?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Arm or spliced vein / Synthetic graft / Cadaver vein graft / Balloon or stent instead
- *It depends on:* other leg and arm veins on mapping, target artery below the knee, foot infection, earlier failed graft, life expectancy, tolerance of blood thinners
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: peripheral artery disease
- *Documents:* [2024 ACC/AHA/AACVPR/APMA/ABC/SCAI/SVM/SVN/SVS/SIR/VESS Guideline for the Management of Lower…](https://doi.org/10.1161/cir.0000000000001251) (2024)
- <sub>`heart-175`, checked by an AI acting as a specialist</sub>

**Open aortic bypass or stents for blocked aorta and iliac arteries?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stents / Stents plus groin artery clean-out / Open aortic bypass / Bypass from the armpit or other groin
- *It depends on:* length and site of blockage, groin artery disease, heart and lung fitness, age, tissue loss or walking pain only, earlier stents
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: peripheral artery disease
- *Documents:* [2024 ACC/AHA/AACVPR/APMA/ABC/SCAI/SVM/SVN/SVS/SIR/VESS Guideline for the Management of Lower…](https://doi.org/10.1161/cir.0000000000001251) (2024)
- <sub>`heart-269`, draft</sub>

**Go ahead with a leg artery procedure for walking pain while the patient still smokes?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Go ahead and start quit treatment now / Delay for a dated quit program / Keep to exercise and drugs for now
- *It depends on:* limb at risk or only walking pain, past quit attempts, readiness to quit, exercise program tried, type of repair
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SVS: intermittent claudication; AHA/ACC: lower extremity artery disease
- <sub>`heart-289`, draft</sub>

**Which plan when a patient refuses an amputation the team calls urgent?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Second opinion and repeat the talk today / Treat infection and drain or trim only / Agree comfort-focused care / Formal capacity assessment
- *It depends on:* able to explain the risks, spread of infection, pain, reasons for refusing, second opinion wanted, smaller operation possible
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* SVS: limb-threatening ischemia; AMA: informed consent and refusal
- <sub>`heart-315`, draft</sub>

**Fix a silent narrowing found in a leg bypass vein, or repeat the ultrasound?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat ultrasound soon / Balloon the narrowing / Open patch or new segment
- *It depends on:* flow speed at the narrowing, flow through the graft, ankle pressure drop, months since surgery, wound healing, narrowing length
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: peripheral artery disease; SVS: chronic limb-threatening ischemia
- *Documents:* [2024 ACC/AHA/AACVPR/APMA/ABC/SCAI/SVM/SVN/SVS/SIR/VESS Guideline for the Management of Lower…](https://doi.org/10.1161/cir.0000000000001251) (2024); [Global vascular guidelines on the management of chronic limb-threatening ischemia](https://doi.org/10.1016/j.jvs.2019.02.016) (2019)
- <sub>`heart-176`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Leg vein disease</b> (7)</summary>

**Ablate symptomatic varicose veins now, or try compression stockings first?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Vein ablation / Compression stockings / Ablation plus removal of branch veins / Foam injection
- *It depends on:* symptoms, reflux on ultrasound, vein diameter, skin changes, deep vein blockage, patient preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SVS: varicose veins
- *Documents:* [The 2023 Society for Vascular Surgery, American Venous Forum, and American Vein and Lymphatic…](https://doi.org/10.1016/j.jvsv.2023.08.011) (2024)
- <sub>`heart-063`, checked by an AI acting as a specialist</sub>

**Clear the clot now for a tense, blue, painful leg from a massive vein clot?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Catheter clot removal plus anticoagulant / Open clot removal, with muscle release if tight / Anticoagulant (not heparin if platelets fell on it), leg elevation and hourly checks
- *It depends on:* foot pulses, feeling and movement, skin blistering or gangrene, hours since onset, bleeding risk, cancer or platelet fall on heparin
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASH: venous thromboembolism treatment; SVS: early clot removal for deep vein thrombosis
- *Documents:* [Society of Interventional Radiology Position Statement on the Endovascular Management of Acute…](https://doi.org/10.1016/j.jvir.2022.10.038) (2023)
- *Also faced in:* [Radiology](radiology.md)
- <sub>`heart-177`, checked by an AI acting as a specialist</sub>

**Remove a new pelvic and thigh vein clot by catheter when the leg is not threatened?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Anticoagulant alone / Catheter clot removal plus anticoagulant / Open surgical clot removal
- *It depends on:* clot extent, days of symptoms, swelling and pain severity, bleeding risk, age and life expectancy, mobility before the clot
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASH: venous thromboembolism treatment; SVS: early clot removal for deep vein thrombosis
- *Documents:* [American Society of Hematology 2020 guidelines for management of venous thromboembolism:…](https://doi.org/10.1182/bloodadvances.2020001830) (2020); [Society of Interventional Radiology Position Statement on the Endovascular Management of Acute…](https://doi.org/10.1016/j.jvir.2022.10.038) (2023)
- <sub>`heart-064`, checked by an AI acting as a specialist</sub>

**Stent a blocked iliac vein for a swollen or ulcerated leg years after a clot?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Compression and exercise / Iliac vein stent / Treat leaking surface veins first / Open vein bypass
- *It depends on:* ulcer or walking pain, vein narrowing on ultrasound inside the vein, inflow from the thigh, compression already tried, ability to take blood thinners, age
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* American Venous Forum: venous leg ulcers
- *Documents:* [Society of Interventional Radiology Position Statement on the Management of Chronic…](https://doi.org/10.1016/j.jvir.2023.06.013) (2023)
- *Also faced in:* [Radiology](radiology.md)
- <sub>`heart-178`, checked by an AI acting as a specialist</sub>

**Stitch, inject or just compress a bleeding varicose vein?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Leg elevation and direct pressure / Injection treatment of the vein / Stitch the vein
- *It depends on:* blood loss and blood pressure, bleeding despite pressure, thin skin or ulcer, blood thinner use, living alone, access to a vein clinic
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SVS/AVF/AVLS: varicose veins
- *Documents:* [The 2023 Society for Vascular Surgery, American Venous Forum, and American Vein and Lymphatic…](https://doi.org/10.1016/j.jvsv.2023.08.011) (2024)
- <sub>`heart-179`, checked by an AI acting as a specialist</sub>

**Treat a leaking surface vein early in someone with an open leg ulcer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Compression plus early vein ablation / Compression alone / Treat arteries first
- *It depends on:* ulcer duration, vein reflux on ultrasound, deep vein blockage, foot artery pressure, compression tolerance, mobility
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SVS: varicose veins; American Venous Forum: venous leg ulcers
- <sub>`heart-039`, checked by an AI acting as a specialist</sub>

**Give an anticoagulant for clot reaching a deep vein after varicose vein ablation?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Repeat ultrasound without drugs / Oral anticoagulant until clot retracts / Full course as for a deep vein clot
- *It depends on:* how far clot extends into the deep vein, symptoms, past clot or cancer, bleeding risk, heat or glue method, days since the procedure
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SVS/AVF/AVLS: varicose veins
- *Documents:* [The 2023 Society for Vascular Surgery, American Venous Forum, and American Vein and Lymphatic…](https://doi.org/10.1016/j.jvsv.2023.08.011) (2024)
- <sub>`heart-180`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Limb artery injury</b> (3)</summary>

**Repair with vein, a synthetic or engineered graft, or a temporary shunt after limb trauma?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Vein graft / Temporary shunt / Synthetic or engineered graft / Primary amputation
- *It depends on:* ischemia time, wound contamination, usable vein, other life threats, nerve and bone damage, artery size
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* EAST: extremity vascular trauma; FDA: Symvess label
- *Documents:* [Extremity vascular injury: A Western Trauma Association critical decisions algorithm](https://doi.org/10.1097/ta.0000000000004186) (2024)
- *Also faced in:* [General surgery and trauma](general-surgery-and-trauma.md)
- <sub>`heart-040`, checked by an AI acting as a specialist</sub>

**Tie off or repair an injured limb artery in a patient in shock?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Tie off / Temporary shunt then repair / Repair now / Primary amputation
- *It depends on:* which artery, other life-threatening bleeding, foot or hand blood supply, temperature and acidosis, nerve and muscle damage, hours without flow
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* WTA: extremity vascular injury; EAST: extremity vascular trauma
- *Documents:* [Extremity vascular injury: A Western Trauma Association critical decisions algorithm](https://doi.org/10.1097/ta.0000000000004186) (2024)
- <sub>`heart-181`, checked by an AI acting as a specialist</sub>

**Treat or watch a small inner tear in a limb artery when pulses are normal?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Pulse checks and repeat imaging, with aspirin if safe / Stent / Open repair
- *It depends on:* tear size and flow on CT, ankle pressure ratio, which artery, bleeding risk of aspirin, ability to recheck, joint surgery planned
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* WTA: extremity vascular injury
- *Documents:* [Extremity vascular injury: A Western Trauma Association critical decisions algorithm](https://doi.org/10.1097/ta.0000000000004186) (2024)
- <sub>`heart-182`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Limb checks after artery surgery</b> (2)</summary>

**Check leg pulses and feeling every few minutes, hourly or less tonight?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Every quarter hour with the surgeon's call limits / Hourly / Every four hours on the ward
- *It depends on:* hours since surgery, kind of repair, pulse or Doppler signal now, foot swelling or pain, kidney and clotting state, unit able to do it
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SVN: vascular nursing care; AHA/ACC: lower extremity artery disease
- <sub>`heart-303`, draft</sub>

**Is a lost foot pulse signal after bypass a blocked graft or a poor reading?**

- *When:* Monitor · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Retry at the marked site with a second checker / Urgent ultrasound at the bedside / Call the surgeon now to return to the operating room
- *It depends on:* color, warmth and movement, signal at other points, earlier marked site, blood pressure and cold room, graft pulse
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA/ACC: lower extremity artery disease; SVN: vascular nursing care
- <sub>`heart-304`, draft</sub>

</details>

<details>
<summary><b>Lung cancer surgery</b> (17)</summary>

**Is a growing shadow at the staple line cancer come back, or scar?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Repeat CT in a few months / PET scan / Biopsy / Treat as recurrence after team review
- *It depends on:* growth over time, shape, PET uptake, margin at surgery, infection signs, fitness for more treatment
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: non-small cell lung cancer
- <sub>`heart-267`, draft</sub>

**Can this patient with poor lung function survive removal of a lobe?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Lobe removal / Smaller resection / Focused radiation / Rehabilitation then retest
- *It depends on:* predicted remaining lung function, exercise oxygen uptake, stair climb, heart disease, frailty, tumor site
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACCP: evaluation before lung resection
- *Documents:* [European Respiratory Society and European Society of Thoracic Surgeons clinical practice…](https://doi.org/10.1183/13993003.00156-2025) (2025)
- *Also faced in:* [Anesthesia and pain](anesthesia-and-pain.md)
- <sub>`heart-041`, checked by an AI acting as a specialist</sub>

**Go ahead with surgery when central chest nodes still hold cancer after chemoimmunotherapy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Surgery as planned / Chemoradiation instead / Repeat node sampling then decide / Change drug treatment
- *It depends on:* number and place of positive nodes, shrinkage on scan, lobe or whole lung needed, fitness, gene changes, team agreement
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AATS: node-positive lung cancer; STS: locally advanced lung cancer
- *Documents:* [The 2026 American Association for Thoracic Surgery Expert Consensus Document: Evaluation and…](https://profiles.wustl.edu/en/publications/the-2026-american-association-for-thoracic-surgery-expert-consens/) (2026); [The Society of Thoracic Surgeons Expert Consensus on the Multidisciplinary Management and…](https://doi.org/10.1016/j.athoracsur.2024.09.041) (2025)
- <sub>`heart-183`, checked by an AI acting as a specialist</sub>

**Operate on the largest of several ground-glass lung nodules, or keep scanning them all?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Scan all on a schedule / Remove the dominant nodule and watch the rest / Remove several in one lung / Focused radiation
- *It depends on:* size of solid part, growth, location and lobes involved, prior lung cancer, lung reserve, age and other illness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AATS: subsolid lung nodules
- *Documents:* [The 2023 American Association for Thoracic Surgery (AATS) Expert Consensus Document:…](https://doi.org/10.1016/j.jtcvs.2024.02.026) (2024)
- <sub>`heart-184`, checked by an AI acting as a specialist</sub>

**Remove a segment or the whole lobe for a small peripheral lung cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Segment removal / Lobe removal / Wedge removal / Focused radiation
- *It depends on:* tumor size, solid part, margin achievable, node status, lung reserve, second cancers
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: non-small cell lung cancer; AATS: early-stage lung cancer
- *Documents:* [Management of Patients With Early-Stage Non-Small Cell Lung Cancer: An American College of…](https://doi.org/10.1016/j.chest.2025.06.023) (2025); [The American Association for Thoracic Surgery (AATS) 2023 Expert Consensus Document: Staging…](https://doi.org/10.1016/j.jtcvs.2023.04.039) (2023)
- <sub>`heart-042`, checked by an AI acting as a specialist</sub>

**Remove the lung tumor too when its only spread is one brain or adrenal metastasis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Surgery at both sites with drug treatment / Focused radiation at one or both sites with drugs / Drug treatment alone
- *It depends on:* central node status, metastasis fully treatable, time between the two, response to drugs, gene changes, fitness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASTRO: oligometastatic lung cancer; NCCN: non-small cell lung cancer
- *Documents:* [Treatment of Oligometastatic Non-Small Cell Lung Cancer: An ASTRO/ESTRO Clinical Practice…](https://doi.org/10.1016/j.prro.2023.04.004) (2023)
- <sub>`heart-185`, checked by an AI acting as a specialist</sub>

**Remove the whole lung, or rebuild the airway to save part of it, for a central tumor?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Sleeve resection / Whole lung removal / Chemoradiation without surgery
- *It depends on:* clear margin possible, artery involvement, predicted lung function, right or left side, prior chemoradiation, heart function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: non-small cell lung cancer; ACCP: evaluation before lung resection
- <sub>`heart-186`, checked by an AI acting as a specialist</sub>

**Which operation for a lung carcinoid tumor?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Lobe removal with nodes / Airway-sparing sleeve resection / Segment removal with nodes / Removal through a bronchoscope
- *It depends on:* central or peripheral site, typical or atypical type, node status, blocked lung behind it, lung reserve, spread elsewhere
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NANETS: lung neuroendocrine tumors; NCCN: neuroendocrine tumors
- <sub>`heart-187`, checked by an AI acting as a specialist</sub>

**Which plan for a lung cancer growing into the top ribs and arm nerves?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Chemoradiation then surgery / Chemoimmunotherapy then surgery / Chemoradiation without surgery / Pain-relieving radiation
- *It depends on:* central node status, nerve roots involved, spine or artery invasion, arm weakness, fitness, distant spread
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: non-small cell lung cancer; ACCP: lung cancer
- *Documents:* [Management of Stage III Non-Small-Cell Lung Cancer: ASCO Guideline](https://doi.org/10.1200/jco.21.02528) (2022)
- <sub>`heart-188`, checked by an AI acting as a specialist</sub>

**Which treatment for a new cancer in the lung after an earlier lung resection?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Small repeat resection / Focused radiation / Heat or freezing ablation / Drug treatment
- *It depends on:* new primary or return of the first, lung function left, tumor size and site, node status, time since surgery, scarring
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: non-small cell lung cancer; ACCP: early-stage lung cancer
- <sub>`heart-189`, checked by an AI acting as a specialist</sub>

**Which lung cancer patient gets the next surgery date when the list is full?**

- *When:* Choose treatment · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Give the next date to the patient at most risk from delay / Send one to a partner hospital / Offer radiation as an agreed alternative / Keep the order and set a latest date
- *It depends on:* stage and growth rate, weeks since diagnosis, time since drug treatment ended, tests still missing, date flexibility, other curative option available
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACS: Commission on Cancer standards; STS: lung cancer surgery
- <sub>`heart-280`, draft</sub>

**Delay lung cancer surgery for exercise training or stopping smoking in a frail patient?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Operate now and quit smoking today / Short training program then surgery / Focused radiation instead
- *It depends on:* tumor stage and growth, weeks since last scan, walking and strength tests, current smoking, lung function, access to a program
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* STS: screen-detected lung nodules; ERAS: lung surgery
- *Documents:* [European Respiratory Society and European Society of Thoracic Surgeons clinical practice…](https://doi.org/10.1183/13993003.00156-2025) (2025); [The Society of Thoracic Surgeons (2025) Expert Consensus Document on Interventions for…](https://research.bidmc.org/oscar/publications/society-thoracic-surgeons-2025-expert-consensus-document-interventions-screen-detected) (2026)
- <sub>`heart-190`, checked by an AI acting as a specialist</sub>

**Finish the resection when frozen section finds unexpected cancer in a central chest node?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Complete lung and node removal / Close and give drug or radiation treatment first
- *It depends on:* one or several node stations, bulky or tiny deposit, complete removal possible, lobe or whole lung needed, lung reserve
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AATS: node-positive lung cancer; NCCN: non-small cell lung cancer
- *Documents:* [The 2026 American Association for Thoracic Surgery Expert Consensus Document: Evaluation and…](https://profiles.wustl.edu/en/publications/the-2026-american-association-for-thoracic-surgery-expert-consens/) (2026)
- <sub>`heart-191`, checked by an AI acting as a specialist</sub>

**Change to open surgery during a keyhole lung operation that is going badly?**

- *When:* Dose and deliver · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Open the chest now / Press on the vessel and repair through the ports / Call a second surgeon before the next step
- *It depends on:* bleeding rate and control, stuck vessels or nodes, oxygen on one lung, surgeon's experience, time without progress
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* STS: lung cancer surgery; AATS: minimally invasive lung resection
- <sub>`heart-295`, draft</sub>

**Which scan schedule after lung cancer removal, and when to stop?**

- *When:* Monitor · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* CT every six months then yearly / Yearly low-dose CT / Stop routine scans
- *It depends on:* stage, years since surgery, extent of resection, smoking, fitness for more treatment, patient wishes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO: lung cancer surveillance; NCCN: non-small cell lung cancer
- <sub>`heart-192`, checked by an AI acting as a specialist</sub>

**Continue clot prevention injections at home after lung or esophagus cancer surgery?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop at discharge / Continue for about a month / Continue only if clot risk is high
- *It depends on:* clot risk score, extent of surgery, prior clot, drain output or bleeding, kidney function, mobility
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AATS: venous thromboembolism prevention in thoracic cancer surgery
- <sub>`heart-193`, checked by an AI acting as a specialist</sub>

**Who acts on a lung cancer pathology report that arrives after discharge?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Surgeon calls and books oncology / Cancer board coordinator tracks until seen / Share at the surgical visit with oncology booked the same day
- *It depends on:* stage higher than expected, margin clear or not, gene tests pending, visit date, oncologist named, patient told
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACS: Commission on Cancer standards; CAP: lung cancer reporting
- <sub>`heart-310`, draft</sub>

</details>

<details>
<summary><b>Lung fungus ball</b> (1)</summary>

**Remove, embolize, treat with drugs or watch a fungus ball in a lung cavity?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Surgical removal / Artery embolization / Antifungal drug / Watch with repeat scans
- *It depends on:* amount and frequency of bleeding, lung function, one or several cavities, immune suppression, growth or symptoms, fitness for surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: aspergillosis
- <sub>`heart-270`, draft</sub>

</details>

<details>
<summary><b>Lung metastases</b> (3)</summary>

**Operate again when new lung metastases appear after an earlier removal?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Repeat removal / Ablation or focused radiation / Drug treatment / Watch growth first
- *It depends on:* months since last operation, number and site, lung function left, tumor type, working drug options, patient goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* STS: pulmonary metastases
- *Documents:* [The Society of Thoracic Surgeons Consensus Statements for the Surgical Treatment of Pulmonary…](https://doi.org/10.1053/j.jvca.2019.02.035) (2019)
- <sub>`heart-194`, checked by an AI acting as a specialist</sub>

**Remove lung metastases from colorectal cancer, or watch or treat them another way?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Keyhole removal / Focused radiation / Drug treatment first / Watch with repeat CT
- *It depends on:* number and both sides, time since first cancer, liver spread, tumor marker level, lung reserve, primary site controlled
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* STS: pulmonary metastases; NCCN: colon cancer
- *Documents:* [The Society of Thoracic Surgeons Consensus Statements for the Surgical Treatment of Pulmonary…](https://doi.org/10.1053/j.jvca.2019.02.035) (2019)
- <sub>`heart-195`, checked by an AI acting as a specialist</sub>

**Feel both lungs through open surgery, or use keyhole, for a child's bone cancer metastases?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Open surgery with hand search / Keyhole removal of seen nodules / Focused radiation or ablation instead
- *It depends on:* number of nodules on CT, one or both sides, nodule depth, age and size, response to chemotherapy, lung function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* COG: osteosarcoma
- *Documents:* [Osteosarcoma and Undifferentiated Pleomorphic Sarcoma of Bone Treatment (PDQ)-Health…](https://www.cancer.gov/types/bone/hp/osteosarcoma-treatment-pdq?cid=eb_govdel); [The Society of Thoracic Surgeons Consensus Statements for the Surgical Treatment of Pulmonary…](https://doi.org/10.1053/j.jvca.2019.02.035) (2019)
- <sub>`heart-196`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Mechanical heart support</b> (11)</summary>

**Is survival likely enough to start heart-lung support (ECMO) when the heart fails after surgery?**

- *When:* Risk and prognosis · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Start support with a set review date / Keep drugs and balloon or catheter pump / Reoperate on a fixable cause first / Do not start, give comfort care
- *It depends on:* age, lactate and its trend, cause that can be fixed, right heart function, neurologic state, suitability for transplant or a long-term pump
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* EACTS/STS/AATS: temporary mechanical support; ELSO: adult cardiac support
- *Documents:* [EACTS/STS/AATS Guidelines on Temporary Mechanical Circulatory Support in Adult Cardiac Surgery](https://doi.org/10.1016/j.athoracsur.2025.09.005) (2026); [External validation of the PC-ECMO score in postcardiotomy veno-arterial extracorporeal…](https://doi.org/10.1177/03913988241237701) (2024)
- <sub>`heart-256`, draft</sub>

**Exchange the pump or treat with drugs when clot blocks a long-term heart pump?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Heparin or bivalirudin and watch / Clot-dissolving drug / Surgical pump exchange / Urgent transplant listing
- *It depends on:* shock or stable, pump model, hemolysis markers and power readings, outflow kink on CT, stroke or bleeding risk, transplant eligibility
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ISHLT: mechanical circulatory support
- *Documents:* [The 2023 International Society for Heart and Lung Transplantation Guidelines for Mechanical…](https://doi.org/10.1016/j.healun.2022.12.004) (2023)
- <sub>`heart-197`, checked by an AI acting as a specialist</sub>

**Plan right heart support when implanting a long-term left heart pump?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Left pump with drugs and nitric oxide / Left pump plus planned temporary right pump / Two-sided pump or total artificial heart / List for transplant instead
- *It depends on:* right heart pressures and pumping on echo, liver and kidney function, tricuspid leak, inotrope need, lung vessel resistance, transplant eligibility
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ISHLT: mechanical circulatory support
- *Documents:* [The 2023 International Society for Heart and Lung Transplantation Guidelines for Mechanical…](https://doi.org/10.1016/j.healun.2022.12.004) (2023)
- <sub>`heart-198`, checked by an AI acting as a specialist</sub>

**Which temporary pump for shock after a heart attack or failure to leave bypass?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Microaxial left pump, with a right pump if needed / Balloon pump / Heart-lung support (ECMO) / Drugs only
- *It depends on:* shock stage, left or right failure, oxygen level, leg artery size, aortic regurgitation, brain status
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: acute coronary syndromes; EACTS/STS/AATS: temporary mechanical support
- *Documents:* [Definitions of Cardiogenic Shock and Indications for Temporary Mechanical Circulatory Support:…](https://doi.org/10.1016/j.athoracsur.2025.01.040) (2025); [EACTS/STS/AATS Guidelines on Temporary Mechanical Circulatory Support in Adult Cardiac Surgery](https://doi.org/10.1016/j.athoracsur.2025.09.005) (2026)
- <sub>`heart-043`, checked by an AI acting as a specialist</sub>

**Send the on-call perfusionist out on an ECMO transport, or keep them for surgery here?**

- *When:* Choose treatment · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Send the perfusionist and call in backup / Ask a partner center to collect the patient / Keep the perfusionist and guide local care by phone until cover arrives
- *It depends on:* patient's condition at the other hospital, heart cases running or likely tonight, backup perfusionist, travel time, another transport team nearby
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ELSO: ECMO transport; AmSECT: perfusion standards
- <sub>`heart-278`, draft</sub>

**Hold or start an anticoagulant on heart-lung support (ECMO) in the first day after heart surgery?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* No anticoagulant until bleeding slows / Low-target heparin / Full heparin / Bivalirudin instead
- *It depends on:* chest drain output, clot in circuit, aortic valve opening or heart clot, mechanical valve, pump flow, heparin antibodies
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ELSO: anticoagulation for adults and children
- *Documents:* [EACTS/STS/AATS Guidelines on Temporary Mechanical Circulatory Support in Adult Cardiac Surgery](https://doi.org/10.1016/j.athoracsur.2025.09.005) (2026)
- <sub>`heart-199`, checked by an AI acting as a specialist</sub>

**Remove a long-term heart pump when the patient's own heart recovers?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Keep pump and repeat turn-down tests / Surgical removal / Leave pump in place but switch it off with outflow closed
- *It depends on:* ejection fraction with pump turned down, right heart catheter numbers at low speed, cause of heart failure, months of support, pump infection or clot, patient preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ISHLT: mechanical circulatory support
- *Documents:* [The 2023 International Society for Heart and Lung Transplantation Guidelines for Mechanical…](https://doi.org/10.1016/j.healun.2022.12.004) (2023)
- <sub>`heart-200`, checked by an AI acting as a specialist</sub>

**Remove temporary heart support, keep going, or move to a long-term solution?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Trial of removal / Continue support / Upgrade to durable pump or transplant / Withdraw support
- *It depends on:* pulse pressure, echo at low flow, inotrope dose, organ function, neurologic state, transplant eligibility
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ELSO: adult cardiac support; ISHLT: mechanical circulatory support
- *Documents:* [The 2023 International Society for Heart and Lung Transplantation Guidelines for Mechanical…](https://doi.org/10.1016/j.healun.2022.12.004) (2023)
- <sub>`heart-044`, checked by an AI acting as a specialist</sub>

**Restart or drop antithrombotic drugs after gut bleeding on a heart pump?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Resume warfarin without aspirin / Lower INR goal / Resume all drugs / Hold longer
- *It depends on:* pump model, bleeding source, INR at bleed, prior stroke or pump clot, repeat bleeds, other reason for aspirin
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ISHLT: mechanical circulatory support; FDA: HeartMate 3 labeling
- *Documents:* [The 2023 International Society for Heart and Lung Transplantation Guidelines for Mechanical…](https://doi.org/10.1016/j.healun.2022.12.004) (2023)
- <sub>`heart-045`, checked by an AI acting as a specialist</sub>

**Turn off the heart pump at the patient's or family's request?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Turn off with comfort care / Time-limited trial of continued support / Ethics and palliative review first
- *It depends on:* decision capacity, advance directive, prognosis, reversible problems, family views, symptom plan
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ISHLT: mechanical circulatory support; AHA: palliative care in cardiovascular disease
- *Documents:* [The 2023 International Society for Heart and Lung Transplantation Guidelines for Mechanical…](https://doi.org/10.1016/j.healun.2022.12.004) (2023)
- <sub>`heart-046`, checked by an AI acting as a specialist</sub>

**Send a heart pump patient with a home alarm to the nearest hospital or the pump center?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Call an ambulance to the nearest hospital with the pump center on the phone / Go straight to the pump center / Fix by phone and see in clinic tomorrow
- *It depends on:* pump running or stopped, symptoms, alarm type, spare controller and batteries tried, travel time, local team's experience
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ISHLT: mechanical circulatory support; AHA: resuscitation with heart pumps
- <sub>`heart-312`, draft</sub>

</details>

<details>
<summary><b>Mediastinal mass</b> (5)</summary>

**Biopsy an anterior chest mass before removing it?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Remove without biopsy / Needle biopsy / Surgical biopsy / Tumor markers first
- *It depends on:* age, tumor markers, CT invasion, myasthenia symptoms, lymph nodes elsewhere, airway compression lying flat
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: thymomas and thymic carcinomas; ACR: mediastinal mass imaging
- *Documents:* [The Society of Thoracic Surgeons Expert Consensus Document on the Surgical Management of…](https://pure.psu.edu/en/publications/the-society-of-thoracic-surgeons-expert-consensus-document-on-the/) (2024)
- <sub>`heart-047`, checked by an AI acting as a specialist</sub>

**Remove or watch a small front chest mass found by chance on CT?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Chest MRI first / Repeat scan later / Remove now
- *It depends on:* size and shape, fluid or solid on MRI, fat signal of normal thymus, age, myasthenia symptoms or antibodies, growth
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: mediastinal mass imaging; STS: thymoma surgery
- *Documents:* [The Society of Thoracic Surgeons Expert Consensus Document on the Surgical Management of…](https://pure.psu.edu/en/publications/the-society-of-thoracic-surgeons-expert-consensus-document-on-the/) (2024)
- <sub>`heart-201`, checked by an AI acting as a specialist</sub>

**Drain by the neck alone or open the chest when a throat or dental infection spreads down?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Neck drainage / Neck plus keyhole chest drainage / Neck plus open chest surgery
- *It depends on:* lowest level of gas or fluid on CT, sepsis, pleural or heart sac fluid, airway swelling, response to first drainage, frailty
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`heart-202`, checked by an AI acting as a specialist</sub>

**Operate first or shrink first when a thymoma appears to invade nearby vessels or lung?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Surgery first / Chemotherapy then surgery / Chemoradiation then surgery / No surgery, chemoradiation
- *It depends on:* vessels involved, chance of complete removal, biopsy type, pleural spread, myasthenia, fitness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* STS: thymoma surgery; NCCN: thymomas and thymic carcinomas
- *Documents:* [The Society of Thoracic Surgeons Expert Consensus Document on the Surgical Management of…](https://pure.psu.edu/en/publications/the-society-of-thoracic-surgeons-expert-consensus-document-on-the/) (2024)
- <sub>`heart-203`, checked by an AI acting as a specialist</sub>

**Remove what is left of a chest germ cell tumor after chemotherapy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Remove the remnant / Watch with scans / More chemotherapy first
- *It depends on:* nonseminoma or seminoma, marker trend, size and PET result, growth during treatment, lung harm from bleomycin, vessels involved
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: testicular cancer
- <sub>`heart-204`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Mesothelioma and pleural tumors</b> (3)</summary>

**Which biopsy route when mesothelioma is suspected?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Keyhole surgical biopsy / Medical thoracoscopy / Image-guided needle biopsy / Small open biopsy
- *It depends on:* fluid or free space around the lung, thick pleura to target, fitness for anesthesia, earlier test results, asbestos exposure, need for pleurodesis
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO: pleural mesothelioma; NCCN: pleural mesothelioma
- *Documents:* [Treatment of Pleural Mesothelioma: ASCO Guideline Update](https://doi.org/10.1200/jco-24-02425) (2025)
- <sub>`heart-205`, checked by an AI acting as a specialist</sub>

**Offer surgery to strip the tumor from the lung lining in pleural mesothelioma?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Drug treatment without surgery / Lung-sparing stripping within multimodal care / Fluid control and symptom care
- *It depends on:* cell type, stage and node status, one-sided disease, fitness and lung function, response to drugs, patient priorities
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: pleural mesothelioma; NCCN: pleural mesothelioma
- *Documents:* [Treatment of Pleural Mesothelioma: ASCO Guideline Update](https://doi.org/10.1200/jco-24-02425) (2025)
- *Also faced in:* [Oncology](oncology.md)
- <sub>`heart-206`, checked by an AI acting as a specialist</sub>

**Remove or watch a solitary fibrous tumor of the pleura?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Complete removal / Scan and watch / Shrink its blood supply first then remove
- *It depends on:* size and growth, symptoms or low sugar, attached to lung or chest wall, biopsy features, age and fitness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: soft tissue sarcoma
- <sub>`heart-207`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Mitral valve disease</b> (8)</summary>

**Add ablation and closure of the left atrial appendage during heart surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Ablation plus appendage closure / Appendage closure alone / Neither, continue anticoagulant
- *It depends on:* persistent or occasional atrial fibrillation, left atrial size, main operation and whether the atrium is opened, stroke risk score, added bypass time, emergency or planned
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* STS: surgical treatment of atrial fibrillation
- *Documents:* [The Society of Thoracic Surgeons 2023 Clinical Practice Guidelines for the Surgical Treatment…](https://doi.org/10.1016/j.athoracsur.2024.01.007) (2024)
- <sub>`heart-208`, checked by an AI acting as a specialist</sub>

**Operate early on a severe primary mitral valve leak with no symptoms, or watch?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Early repair at a high-volume center / Echo every six months / Exercise test then decide
- *It depends on:* ejection fraction, ventricle size at end of contraction, new atrial fibrillation, lung artery pressure, likelihood of durable repair, surgical risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: valvular heart disease
- *Documents:* [2020 ACC/AHA Guideline for the Management of Patients With Valvular Heart Disease: Executive…](https://doi.org/10.1161/cir.0000000000000932) (2021)
- <sub>`heart-209`, checked by an AI acting as a specialist</sub>

**Remove the calcium or work around it when replacing a heavily calcified mitral valve?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Remove calcium and rebuild the annulus / Leave calcium and seat the valve on it / Open placement of a catheter valve / Stop and refer for a catheter procedure
- *It depends on:* calcium depth and extent on CT, narrowing or leak, age and frailty, outflow blockage risk, circumflex artery closeness, surgeon experience
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AATS: mitral annular calcification; FDA: SAPIEN M3 labeling
- *Documents:* [The American Association for Thoracic Surgery (AATS) 2025 Expert Consensus Document: Surgical…](https://doi.org/10.1016/j.jtcvs.2025.04.003) (2025); [SAPIEN M3 Transcatheter Mitral Valve Replacement System premarket approval P250019](https://www.accessdata.fda.gov/cdrh_docs/pdf25/P250019B.pdf) (2025)
- <sub>`heart-210`, checked by an AI acting as a specialist</sub>

**Repair a leaking tricuspid valve while operating on the left-sided heart valves?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Ring repair at the same operation / Leave it and repeat echo / Replace the valve
- *It depends on:* leak severity, annulus diameter, right ventricle function, lung artery pressure, pacemaker lead across the valve, atrial fibrillation
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: valvular heart disease
- *Documents:* [2020 ACC/AHA Guideline for the Management of Patients With Valvular Heart Disease: Executive…](https://doi.org/10.1161/cir.0000000000000932) (2021); [2020 ACC/AHA Guideline for the Management of Patients With Valvular Heart Disease](https://www.ahajournals.org/doi/10.1161/CIR.0000000000000923) (2021); [10 Issues for the Clinician in Tricuspid Regurgitation Evaluation and Management: 2025 ACC…](https://doi.org/10.1016/j.jacc.2025.07.002) (2026)
- *Also faced in:* [Cardiology](cardiology.md)
- <sub>`heart-211`, checked by an AI acting as a specialist</sub>

**Repair or replace a badly leaking mitral valve at open surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Repair here / Refer to a high-volume repair center / Replacement keeping the chords / Catheter treatment instead
- *It depends on:* degenerative, ischemic or rheumatic cause, leaflet and chord damage, annulus calcium, ventricle size, surgeon's repair rate, pregnancy or anticoagulant concerns
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: valvular heart disease
- *Documents:* [2020 ACC/AHA Guideline for the Management of Patients With Valvular Heart Disease: Executive…](https://doi.org/10.1161/cir.0000000000000932) (2021)
- <sub>`heart-212`, checked by an AI acting as a specialist</sub>

**Use a small side incision or open the breastbone for mitral valve surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Small right chest incision or robot / Full breastbone incision / Partial breastbone incision
- *It depends on:* leaflet complexity, leg artery and aortic disease on CT, annulus calcium, prior chest surgery or radiation, other heart surgery needed, team experience
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ISMICS: minimally invasive mitral valve surgery
- <sub>`heart-213`, checked by an AI acting as a specialist</sub>

**Which mitral procedure fits severe leakage in a patient too frail for surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Clip repair / Catheter valve replacement / Drug therapy only / Reconsider surgery
- *It depends on:* primary or secondary cause, leaflet anatomy, symptoms on best drugs, ventricle size, valve area, life expectancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: valvular heart disease; FDA: SAPIEN M3 labeling
- *Documents:* [2020 ACC/AHA Guideline for the Management of Patients With Valvular Heart Disease: Executive…](https://doi.org/10.1161/cir.0000000000000932) (2021); [SAPIEN M3 Transcatheter Mitral Valve Replacement System premarket approval P250019](https://www.accessdata.fda.gov/cdrh_docs/pdf25/P250019B.pdf) (2025)
- <sub>`heart-048`, checked by an AI acting as a specialist</sub>

**Go back on bypass when a repaired mitral valve blocks blood leaving the heart?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stop inotropes, give fluid and slow the rate / Go back and revise the repair / Go back and replace the valve
- *It depends on:* gradient and leak on echo, heart rate and filling, inotrope in use, septum thickness, leaflet height, response to first steps
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASE: transesophageal echo in surgical decisions
- *Documents:* [Guidelines for the Use of Transesophageal Echocardiography to Assist with Surgical…](https://doi.org/10.1016/j.echo.2020.03.002) (2020)
- <sub>`heart-214`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Myasthenia gravis</b> (6)</summary>

**Remove the thymus by scope or robot, or through the breastbone?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Scope or robot route / Breastbone split / Neck route
- *It depends on:* thymoma present and size, invasion on CT, breathing strength, earlier chest surgery, surgeon experience, scar preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* MGFA: myasthenia gravis management; STS: thymoma surgery
- *Documents:* [International Consensus Guidance for Management of Myasthenia Gravis: 2020 Update](https://doi.org/10.1212/wnl.0000000000011124) (2021); [The Society of Thoracic Surgeons Expert Consensus Document on the Surgical Management of…](https://pure.psu.edu/en/publications/the-society-of-thoracic-surgeons-expert-consensus-document-on-the/) (2024)
- <sub>`heart-215`, checked by an AI acting as a specialist</sub>

**Remove the thymus early in a child with generalized myasthenia, or wait?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Wait on drug treatment / Thymectomy now / Recheck antibodies then decide
- *It depends on:* age and puberty, antibody type, chance of natural remission, steroid needs and growth, swallowing or breathing weakness, family view
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* MGFA: myasthenia gravis management
- *Documents:* [International Consensus Guidance for Management of Myasthenia Gravis: 2020 Update](https://doi.org/10.1212/wnl.0000000000011124) (2021)
- <sub>`heart-216`, checked by an AI acting as a specialist</sub>

**Remove the thymus in myasthenia gravis when no thymoma is seen?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Thymectomy plus drugs / Drugs alone / Reassess after a drug trial
- *It depends on:* antibody type, age, generalized or eye-only weakness, years since onset, steroid dose, fitness for surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAN: thymectomy for myasthenia gravis; MGFA: myasthenia gravis management
- *Documents:* [International Consensus Guidance for Management of Myasthenia Gravis: 2020 Update](https://doi.org/10.1212/wnl.0000000000011124) (2021)
- <sub>`heart-065`, checked by an AI acting as a specialist</sub>

**Go ahead with thymectomy now, or first treat swallowing or breathing weakness?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Operate as planned / Immune globulin or plasma exchange first / Postpone until weakness is controlled
- *It depends on:* swallowing and speech weakness, vital capacity, steroid dose, recent crisis, thymoma present, urgency of surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* MGFA: myasthenia gravis management
- <sub>`heart-066`, checked by an AI acting as a specialist</sub>

**Remove the breathing tube in the operating room after thymectomy, or keep it in?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Remove at end of surgery / Keep ventilated and wean in ICU / Remove to mask pressure support
- *It depends on:* vital capacity before surgery, swallowing weakness, recent crisis, muscle relaxant fully reversed, open or scope route, pain control
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`heart-217`, checked by an AI acting as a specialist</sub>

**Which step first when breathing weakens in the days after thymectomy?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* ICU transfer with immune globulin or plasma exchange / Intubate now / Look for lung or nerve cause first / Adjust pyridostigmine
- *It depends on:* vital capacity trend, secretions, pneumonia or nerve injury, pyridostigmine dose and gut cramps, steroid changes, trigger drugs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* MGFA: myasthenia gravis management
- <sub>`heart-218`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Operating room flow</b> (2)</summary>

**Which vascular emergency goes to the operating room first: cold leg, bleeding fistula or leaking aneurysm?**

- *When:* Choose treatment · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Operate on the fastest threat to life first / Open a second room with the backup team / Buy time for one with pressure, a shunt or heparin / Transfer one to another center
- *It depends on:* blood pressure and bleeding rate, hours of lost feeling or movement, whether pressure or a shunt can buy time, second team or room, transfer time
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SVS: vascular emergencies; ACS: emergency general surgery standards
- <sub>`heart-276`, draft</sub>

**Who gets the last heart surgery ICU bed when two operations are ready to start?**

- *When:* Choose treatment · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Start the more urgent case first / Move a ready patient out and run both / Start the case suited to a fast-recovery bed / Postpone one with a firm new date
- *It depends on:* urgency of each case, expected ICU days, step-down bed opening today, staffing overnight, earlier cancellations, suitability for fast recovery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* STS: cardiac surgery quality and resource use; SCCM: ICU admission and triage
- <sub>`heart-277`, draft</sub>

</details>

<details>
<summary><b>Operating room safety</b> (1)</summary>

**Close the chest when the needle or sponge count does not match?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Keep searching and X-ray before closing / Close for safety and X-ray in the room / Leave the chest open and packed for a return
- *It depends on:* item missing, patient stability, search and recount done, X-ray ready, temporary packing used, item visible on X-ray
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AORN: retained surgical items; Joint Commission: unintended retained objects
- <sub>`heart-294`, draft</sub>

</details>

<details>
<summary><b>Pediatric heart transplant</b> (5)</summary>

**Implant a heart pump in a child failing drug infusions while waiting for a transplant?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Implanted continuous-flow pump / External pulsatile pump / Temporary life support / Continue infusions
- *It depends on:* body weight, one or two ventricles, kidney and liver function, ventilator need, expected wait, stroke and bleeding risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ISHLT: pediatric heart failure; FDA: Berlin Heart EXCOR labeling
- <sub>`heart-049`, checked by an AI acting as a specialist</sub>

**Keep, change or stop life support for a child who may never reach transplant?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Continue with an agreed review date / Move to a longer-term pump / Stop support with comfort care / Ethics and palliative review first
- *It depends on:* days of support, brain injury on imaging, other organ failure, still on the waiting list or not, change to longer-term pump possible, parents' and child's values
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AHA: palliative care in cardiovascular disease; ERAS Cardiac Society: ethics of ECMO
- *Documents:* [Ethical Challenges of Extracorporeal Membrane Oxygenation: Enhanced Recovery After Surgery…](https://doi.org/10.1097/mat.0000000000002707) (2026)
- <sub>`heart-219`, checked by an AI acting as a specialist</sub>

**List a child with a failing Fontan circulation, or treat a fixable cause first?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Open narrowed pathway or fix valve / List for transplant / Heart pump as a bridge / List for heart and liver
- *It depends on:* low pumping or good pumping with high pressure, protein-losing gut disease or casts, liver scarring, narrowed pathway on catheter study, antibody level, lung vessel resistance
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: Fontan circulation; AHA: heart failure in children with congenital heart disease
- *Documents:* [Evaluation and Management of Chronic Heart Failure in Children and Adolescents With Congenital…](https://doi.org/10.1161/cir.0000000000001245) (2024)
- <sub>`heart-220`, checked by an AI acting as a specialist</sub>

**List an infant for donor hearts of an incompatible blood group as well as compatible ones?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* List for compatible and incompatible donors / List for compatible donors only / Recheck antibody level then decide
- *It depends on:* age, blood group antibody level, urgency status, expected wait, body size, mechanical support in place
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* OPTN: pediatric heart allocation; ISHLT: pediatric heart transplantation
- <sub>`heart-067`, checked by an AI acting as a specialist</sub>

**Lower antibodies before listing a sensitized child, or list and accept only matched donors?**

- *When:* Choose treatment · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* List and avoid matching antigens / Lower antibodies first / Accept a mismatch with treatment at transplant
- *It depends on:* antibody breadth and strength, past donor-tissue patches or transfusions, urgency and pump in place, expected wait, infection risk, repeat testing results
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ISHLT: pediatric heart transplantation
- <sub>`heart-221`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Planning recovery after heart surgery</b> (1)</summary>

**Is a long ICU stay likely enough after this operation to change the date or bed plan?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Reserve a longer ICU bed and warn the family / Use the fast-recovery path / Improve fitness first and set a new date
- *It depends on:* age and frailty, kidney function, ejection fraction, lung disease, type of operation, emergency or planned
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* STS: adult cardiac surgery risk calculator
- <sub>`heart-290`, draft</sub>

</details>

<details>
<summary><b>Pleural infection</b> (5)</summary>

**Operate on a loculated pleural infection or try a tube with clot-dissolving drugs?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Tube plus enzyme therapy / Keyhole surgery / Open peel / Second tube
- *It depends on:* days of illness, loculation, pleural thickening, sepsis, fitness for surgery, child or adult
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AATS: empyema
- *Documents:* [The American Association for Thoracic Surgery consensus guidelines for the management of…](https://doi.org/10.1016/j.jtcvs.2017.01.030) (2017)
- <sub>`heart-050`, checked by an AI acting as a specialist</sub>

**Peel a chronically trapped lung after infection, or accept long-term drainage?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Lung peel surgery / Long-term tube drainage / Open window / Watch if no infection or symptoms
- *It depends on:* weeks since onset, lung healthy enough to expand, breathlessness, ongoing sepsis, fitness and frailty, nutrition
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AATS: empyema
- *Documents:* [The American Association for Thoracic Surgery consensus guidelines for the management of…](https://doi.org/10.1016/j.jtcvs.2017.01.030) (2017)
- <sub>`heart-222`, checked by an AI acting as a specialist</sub>

**Which way to manage an infected empty space after lung removal?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Open window with packing / Muscle or fat flap to fill the space / Clean and close with antibiotic fluid / Long-term drain
- *It depends on:* airway leak open or closed, sepsis, nutrition, muscle available for a flap, fitness, cancer outlook
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AATS: empyema
- *Documents:* [The American Association for Thoracic Surgery consensus guidelines for the management of…](https://doi.org/10.1016/j.jtcvs.2017.01.030) (2017)
- <sub>`heart-223`, checked by an AI acting as a specialist</sub>

**Stop antibiotics or go on after surgery has cleared an empyema?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop after a short set course / Continue several weeks / Continue until markers and scan settle
- *It depends on:* lung expansion, fever and inflammation markers, organism and resistance, infected space left, airway leak, immune suppression
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AATS: empyema
- *Documents:* [The American Association for Thoracic Surgery consensus guidelines for the management of…](https://doi.org/10.1016/j.jtcvs.2017.01.030) (2017)
- <sub>`heart-224`, checked by an AI acting as a specialist</sub>

**Reopen the chest or drain first when the airway stump leaks after a lung is removed?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Drain, position good side up and secure airway / Drain then early stump repair with tissue cover / Scope sealing of a small hole
- *It depends on:* days since surgery, coughing up fluid, falling fluid level on X-ray, sepsis, hole size, ventilator need
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AATS: empyema
- *Documents:* [The American Association for Thoracic Surgery consensus guidelines for the management of…](https://doi.org/10.1016/j.jtcvs.2017.01.030) (2017)
- <sub>`heart-225`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Pneumothorax and air leak</b> (10)</summary>

**Offer surgery after a first or second collapsed lung?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Observe or drain without surgery / Keyhole surgery with pleurodesis / Chemical pleurodesis through the drain if unfit
- *It depends on:* episode number, wish to avoid another collapse, underlying lung disease, ongoing air leak, blebs on CT, job such as pilot or diver
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACCP: spontaneous pneumothorax
- *Documents:* [Joint ERS/EACTS/ESTS clinical practice guidelines on adults with spontaneous pneumothorax](https://doi.org/10.1183/13993003.00797-2023) (2024)
- <sub>`heart-051`, checked by an AI acting as a specialist</sub>

**Seal the pleura after a collapsed lung in cystic fibrosis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Drain only / Surgical pleurodesis / Chemical pleurodesis / Transplant team advice first
- *It depends on:* first or repeat collapse, size, lung function, transplant plans, ongoing leak, infection flare
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Cystic Fibrosis Foundation: pneumothorax
- *Documents:* [Pneumothorax and Hemoptysis Clinical Care Guidelines (listed on Clinical Care Guidelines page)](https://www.cff.org/medical-professionals/clinical-care-guidelines)
- <sub>`heart-226`, checked by an AI acting as a specialist</sub>

**Which step when a leak persists after drainage of a collapsed lung in severe emphysema?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Keep draining / Blood patch / Keyhole surgery / Bronchial valves or chemical pleurodesis
- *It depends on:* days of leak, fitness for surgery, lung expansion, steroid use, oxygen need, transplant candidacy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACCP: spontaneous pneumothorax
- *Documents:* [Joint ERS/EACTS/ESTS clinical practice guidelines on adults with spontaneous pneumothorax](https://doi.org/10.1183/13993003.00797-2023) (2024)
- <sub>`heart-227`, checked by an AI acting as a specialist</sub>

**Which treatment for a lung collapse during pregnancy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch closely / Needle or small drain / Keyhole surgery during pregnancy / Drain now and surgery after birth
- *It depends on:* size, symptoms and oxygen level, weeks of pregnancy, earlier collapse, ongoing leak, birth plan
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACCP: spontaneous pneumothorax
- <sub>`heart-228`, checked by an AI acting as a specialist</sub>

**Which treatment for an air leak still present five days after lung resection?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Wait with drain on water seal or portable valve / Blood patch or chemical pleurodesis / Bronchial valves / Reoperate
- *It depends on:* leak size, lung fully expanded, days since surgery, infection, oxygen need, tolerance of suction off
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* STS: pleural drains after lobectomy; FDA: Spiration Valve humanitarian device label
- *Documents:* [The Society of Thoracic Surgeons Expert Consensus Document on the Management of Pleural Drains…](https://experts.umn.edu/en/publications/the-society-of-thoracic-surgeons-expert-consensus-document-on-the/) (2024)
- <sub>`heart-229`, checked by an AI acting as a specialist</sub>

**Which treatment when a woman's lung keeps collapsing around her periods?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Keyhole surgery plus hormones / Keyhole surgery alone / Hormones alone
- *It depends on:* link in time with periods, side, pelvic endometriosis, what earlier surgery found, pregnancy plans, safety of hormones
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`heart-230`, checked by an AI acting as a specialist</sub>

**Which step when air under the skin spreads to the neck and face after lung surgery?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Unblock or replace the drain / Add suction or a second drain / Secure the airway / Watch closely
- *It depends on:* voice change or breathing trouble, drain blocked or displaced, lung collapse on X-ray, leak size, speed of spread, ventilator use
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`heart-231`, checked by an AI acting as a specialist</sub>

**Take the chest drain out today or leave it after part of a lung is removed?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Remove today / Leave and recheck tomorrow / Clamp trial with repeat X-ray
- *It depends on:* air leak on cough, daily fluid volume, fluid color or chyle, lung expansion on X-ray, suction or water seal, blood thinners
- *AI:* ● recommends. Today: early research
- *Guidance to check:* STS: pleural drains after lobectomy
- *Documents:* [The Society of Thoracic Surgeons Expert Consensus Document on the Management of Pleural Drains…](https://experts.umn.edu/en/publications/the-society-of-thoracic-surgeons-expert-consensus-document-on-the/) (2024)
- <sub>`heart-273`, draft</sub>

**Clear a person to scuba dive again after a collapsed lung?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Advise permanent stop / Specialist review with CT after surgery on both sides / Clear after a healed injury and normal tests
- *It depends on:* spontaneous or injury cause, surgery on one or both sides, blebs on CT, lung function, job diver or leisure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* UHMS: diving medical fitness
- <sub>`heart-232`, checked by an AI acting as a specialist</sub>

**Discharge with a chest drain in place for an air leak after lung surgery?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home with portable drain valve / Stay with the drain / Pleurodesis or valve treatment before discharge
- *It depends on:* leak size, lung expansion off suction, days since surgery, oxygen need, home support, distance from hospital
- *AI:* ● recommends. Today: early research
- *Guidance to check:* STS: pleural drains after lobectomy
- *Documents:* [The Society of Thoracic Surgeons Expert Consensus Document on the Management of Pleural Drains…](https://experts.umn.edu/en/publications/the-society-of-thoracic-surgeons-expert-consensus-document-on-the/) (2024)
- <sub>`heart-052`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Pulmonary embolism surgery</b> (1)</summary>

**Offer surgery, balloon treatment or drugs for lung hypertension from old clots?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Surgical clot removal / Balloon opening of lung arteries / Drug treatment / Staged combination
- *It depends on:* clot location on imaging, lung vessel resistance, right heart function, other illness and fitness, expert center review, symptoms
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CTS: chronic thromboembolic pulmonary hypertension
- <sub>`heart-233`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Readiness for heart surgery</b> (2)</summary>

**Test platelet function before urgent bypass after clopidogrel or ticagrelor?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Test and operate once function recovers / Wait the standard number of days / Stop the drug and bridge with a short-acting one by vein / Operate now with a bleeding plan ready
- *It depends on:* hours since the last dose, chest pain or unstable arteries, which drug, bleeding history, hours for the result, platelets available, recent stent and its date
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* STS: antiplatelet drugs and cardiac surgery; ACC/AHA/SCAI: coronary revascularization
- <sub>`heart-282`, draft</sub>

**Go ahead with planned heart surgery when a cough, fever or skin sore appears that morning?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Go ahead / Test first and decide the same day / Treat and give a new date soon
- *It depends on:* temperature and chest exam, site of the sore, white cell count, virus test result, how urgent the heart problem is, implant planned
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* STS: infection prevention in cardiac surgery; CDC: surgical site infection prevention
- <sub>`heart-281`, draft</sub>

</details>

<details>
<summary><b>Recalled implants</b> (1)</summary>

**Who contacts patients carrying a recalled stent graft or heart valve?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Implanting team phones and books imaging / Hospital device office sends letters and tracks replies / Current cardiologist or surgeon tells the patient after a confirmed handover
- *It depends on:* model and serial number match, where the implant was done, type and urgency of the fault, last imaging, current address
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* FDA: medical device recalls and tracking; Joint Commission: recalled product response
- <sub>`heart-286`, draft</sub>

</details>

<details>
<summary><b>Recovery after esophagus surgery</b> (1)</summary>

**Start food by mouth, by feeding tube or wait after the esophagus is removed?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Tube feeding first / Sips by mouth now / Wait for a contrast study / Vein feeding if the gut fails
- *It depends on:* signs of a leak, voice and swallow safety, feeding tube in place, weight loss before surgery, stomach tube drainage, day after surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ERAS Society: esophagectomy care; ASPEN: surgical nutrition
- *Documents:* [Guidelines for Perioperative Care in Esophagectomy: Enhanced Recovery After Surgery (ERAS®)…](https://doi.org/10.1007/s00268-018-4786-4) (2019)
- <sub>`heart-308`, draft</sub>

</details>

<details>
<summary><b>Recovery after heart surgery</b> (1)</summary>

**Get the patient out of bed on the evening of heart surgery?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stand or sit in a chair tonight / Sit on the edge of the bed / Stay in bed and retry in the morning
- *It depends on:* blood pressure and drug support, chest drain output, breathing tube out and when, alertness, groin pump or line, pain
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ERAS Cardiac Society: perioperative care in cardiac surgery; STS: recovery after surgery
- *Documents:* [Perioperative Care in Cardiac Surgery: A Joint Consensus Statement by the Enhanced Recovery…](https://doi.org/10.1016/j.athoracsur.2023.12.006) (2024)
- <sub>`heart-297`, draft</sub>

</details>

<details>
<summary><b>Recovery after lung surgery</b> (2)</summary>

**Send this patient to ICU, step-down or the surgical ward after a lung lobe is removed?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Surgical ward with monitoring / Step-down unit / ICU for the first night / Longer recovery room stay then decide
- *It depends on:* lung function, heart disease, open or keyhole surgery, blood loss, oxygen need now, pain control method
- *AI:* ● recommends. Today: early research
- *Guidance to check:* STS: general thoracic surgery; SCCM: ICU admission and triage
- <sub>`heart-296`, draft</sub>

**Take out the urinary catheter while the chest epidural is still running?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Remove today and scan the bladder / Keep until the epidural stops / Remove and use timed in-and-out catheters if needed
- *It depends on:* past trouble emptying the bladder, prostate disease, epidural level and drug, urine output being tracked, walking, bladder scanner available
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: catheter-associated urinary infection prevention; ERAS Society: lung surgery
- <sub>`heart-309`, draft</sub>

</details>

<details>
<summary><b>Spinal drain care after aortic repair</b> (1)</summary>

**Change the spinal drain limit when leg strength, pressure or fluid color changes?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Drain more and raise blood pressure / Clamp the drain and scan the head or spine / Keep settings and recheck within the hour
- *It depends on:* leg movement now, spinal fluid pressure, volume drained this hour, blood in the fluid, headache or drowsiness, arterial pressure and hemoglobin
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SVS: thoracic endovascular aortic repair; AHA/ACC: aortic disease
- <sub>`heart-302`, draft</sub>

</details>

<details>
<summary><b>Temporary pacing after heart surgery</b> (2)</summary>

**Pull the temporary pacing wires today?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Pull today and watch for bleeding / Pause the blood thinner then pull / Keep another day / Cut at the skin and record it
- *It depends on:* rhythm and pacing used in the last day, blood thinner level, platelets, valve surgery near the conduction system, discharge date, echo available
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AACN: epicardial pacing wire removal; STS: postoperative cardiac care
- <sub>`heart-300`, draft</sub>

**Which fix first when surface pacing wires stop capturing?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Raise the output and check every connection / Reverse the wires or use a skin ground wire / Pace through chest pads while a vein wire is placed
- *It depends on:* patient's own rhythm and blood pressure, output setting, loose connection, which wires are in place, potassium and acid level
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* STS: resuscitation after cardiac surgery; AACN: temporary pacing
- <sub>`heart-301`, draft</sub>

</details>

<details>
<summary><b>Thoracic aortic aneurysm</b> (9)</summary>

**Order gene testing and scan relatives after finding a thoracic aortic aneurysm?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Gene panel plus relatives' scans / Scan relatives only / No family testing
- *It depends on:* age at diagnosis, family aneurysm or sudden death, features of a syndrome, dissection history, valve type, relatives willing to test
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: aortic disease
- *Documents:* [2022 ACC/AHA Guideline for the Diagnosis and Management of Aortic Disease: A Report of the…](https://doi.org/10.1161/cir.0000000000001106) (2022)
- <sub>`heart-053`, checked by an AI acting as a specialist</sub>

**Operate on this ascending aneurysm now or keep scanning?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repair now / Repeat scan in months / Yearly scan
- *It depends on:* diameter indexed to body size, growth rate, gene variant, family dissection, bicuspid valve, other planned heart surgery
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACC/AHA: aortic disease
- *Documents:* [2022 ACC/AHA Guideline for the Diagnosis and Management of Aortic Disease: A Report of the…](https://doi.org/10.1161/cir.0000000000001106) (2022)
- *Also faced in:* [Cardiology](cardiology.md)
- <sub>`heart-054`, checked by an AI acting as a specialist</sub>

**Stent, repair openly or keep watching an aneurysm of the descending thoracic aorta?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Keep scanning / Stent graft / Open repair
- *It depends on:* diameter and growth, saccular shape, sex and body size, genetic aortic disease, landing zones and access, surgical risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: aortic disease; SVS: thoracic endovascular repair
- *Documents:* [2022 ACC/AHA Guideline for the Diagnosis and Management of Aortic Disease: A Report of the…](https://doi.org/10.1161/cir.0000000000001106) (2022); [Society for Vascular Surgery clinical practice guidelines of thoracic endovascular aortic…](https://doi.org/10.1016/j.jvs.2020.05.076) (2021)
- <sub>`heart-234`, checked by an AI acting as a specialist</sub>

**Which blood pressure drug for a thoracic aortic aneurysm being watched?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Beta-blocker / Angiotensin receptor blocker / Both together / No drug if pressure is normal
- *It depends on:* average blood pressure, cause of the aneurysm, asthma or slow heart rate, eGFR and potassium, pregnancy plans, current drugs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: aortic disease
- *Documents:* [2022 ACC/AHA Guideline for the Diagnosis and Management of Aortic Disease: A Report of the…](https://doi.org/10.1161/cir.0000000000001106) (2022)
- <sub>`heart-235`, checked by an AI acting as a specialist</sub>

**Which repair for an aortic arch aneurysm: open, hybrid or branched stent graft?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Open arch replacement / Neck artery bypass plus stent graft / Branched arch stent graft / Keep scanning
- *It depends on:* arch diameter, symptoms, surgical risk, past dissection repair, landing zones, stroke risk from arch plaque
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: aortic disease; FDA: NEXUS Aortic Arch Stent Graft label
- *Documents:* [2022 ACC/AHA Guideline for the Diagnosis and Management of Aortic Disease: A Report of the…](https://doi.org/10.1161/cir.0000000000001106) (2022); [NEXUS Aortic Arch Stent Graft System, premarket approval P250033](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpma/pma.cfm?id=P250033) (2026)
- <sub>`heart-236`, checked by an AI acting as a specialist</sub>

**Bypass the left arm artery before a thoracic stent graft covers it?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Bypass or move the artery first / Cover it and bypass later if needed / Stent graft with a branch for the artery
- *It depends on:* elective or emergency case, heart bypass graft from the left chest artery, dominant left vertebral artery, length of aorta covered, past aortic repair, left arm dialysis fistula
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: aortic disease; SVS: thoracic endovascular repair
- *Documents:* [2022 ACC/AHA Guideline for the Diagnosis and Management of Aortic Disease: A Report of the…](https://doi.org/10.1161/cir.0000000000001106) (2022); [Society for Vascular Surgery clinical practice guidelines of thoracic endovascular aortic…](https://doi.org/10.1016/j.jvs.2020.05.076) (2021)
- <sub>`heart-237`, checked by an AI acting as a specialist</sub>

**Place a spinal fluid drain before extensive aortic repair, or only if the legs weaken?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Drain before repair / Drain only for new weakness / Repair in stages, with or without a drain
- *It depends on:* length of aorta covered, open or stent graft repair, past abdominal aortic repair, pelvic and left subclavian artery flow, clotting and blood thinners, emergency case
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: aortic disease
- *Documents:* [2022 ACC/AHA Guideline for the Diagnosis and Management of Aortic Disease: A Report of the…](https://doi.org/10.1161/cir.0000000000001106) (2022)
- <sub>`heart-238`, checked by an AI acting as a specialist</sub>

**Place a spinal fluid drain for new leg weakness after aortic repair?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Raise blood pressure and drain now / Raise blood pressure alone / Urgent spine MRI first
- *It depends on:* onset time, blood pressure, length of aorta covered, clotting status, hemoglobin, spinal bleeding on scan
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: aortic disease; SVS: thoracic endovascular repair
- *Documents:* [2022 ACC/AHA Guideline for the Diagnosis and Management of Aortic Disease: A Report of the…](https://doi.org/10.1161/cir.0000000000001106) (2022)
- <sub>`heart-055`, checked by an AI acting as a specialist</sub>

**Allow heavy lifting, sport or manual work after aortic repair or dissection?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Supervised graded exercise / Light activity only / Full return with limits on straining
- *It depends on:* remaining aortic diameter, residual dissection, blood pressure with exercise, genetic diagnosis, time since surgery, job demands
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: aortic disease; AHA/ACC: sports participation
- *Documents:* [2022 ACC/AHA Guideline for the Diagnosis and Management of Aortic Disease: A Report of the…](https://doi.org/10.1161/cir.0000000000001106) (2022)
- <sub>`heart-056`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Thoracic outlet syndrome</b> (4)</summary>

**Dissolve an effort clot in the arm and remove the rib, or give an anticoagulant alone?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Anticoagulant alone / Clot removal then first rib removal / Anticoagulant then planned first rib removal
- *It depends on:* days since swelling began, symptom severity, vein pinched with arm raised, bleeding risk, arm use at work or sport, other clot causes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* American Venous Forum: upper extremity deep vein thrombosis
- *Documents:* [The American Venous Forum clinical practice guideline on the care of patients with upper…](https://doi.org/10.1016/j.jvsv.2026.102461) (2026)
- <sub>`heart-239`, checked by an AI acting as a specialist</sub>

**Keep or remove pacemaker wires that have clotted the arm vein?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Anticoagulant and keep the wires / Remove wires, then balloon or stent / Move to a system without vein wires
- *It depends on:* arm or face swelling, wire infection, pacing dependence, number and age of wires, response to anticoagulant, need for more wires or dialysis access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* American Venous Forum: upper extremity deep vein thrombosis; HRS: lead management and extraction
- *Documents:* [The American Venous Forum clinical practice guideline on the care of patients with upper…](https://doi.org/10.1016/j.jvsv.2026.102461) (2026)
- <sub>`heart-240`, checked by an AI acting as a specialist</sub>

**Operate for a damaged arm artery squeezed at the collarbone when fingers turn blue?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Clot removal, then rib removal and artery repair / Rib removal and artery repair without clot removal / Anticoagulant and watch
- *It depends on:* clots in the hand, artery widening on CT, extra neck rib, hand strength and feeling, days since onset, throwing or overhead work
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`heart-241`, checked by an AI acting as a specialist</sub>

**Operate for nerve-type thoracic outlet syndrome, or continue therapy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Physical therapy longer / Rib and muscle removal / Muscle block with botulinum toxin / Look for another cause
- *It depends on:* hand weakness or wasting, months of therapy, response to test injection, neck spine disease ruled out, extra rib on X-ray, work demands
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SVS: thoracic outlet syndrome
- *Documents:* [Consensus Recommendations for Neurogenic Thoracic Outlet Syndrome from the INTOS Workgroup](https://doi.org/10.1097/gox.0000000000006107) (2024)
- <sub>`heart-242`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Vascular graft infection</b> (6)</summary>

**Is fluid or gas around an aortic graft infection, or normal healing?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Repeat CT in weeks / PET or labeled white cell scan / Sample the fluid by needle / Urgent surgical review
- *It depends on:* weeks since surgery, fever and inflammation markers, blood cultures, growth on repeat scan, gut bleeding, PET uptake
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: vascular graft infections
- *Documents:* [Vascular Graft Infections, Mycotic Aneurysms, and Endovascular Infections: A Scientific…](https://doi.org/10.1161/cir.0000000000000457) (2016)
- <sub>`heart-266`, draft</sub>

**Remove an infected aortic graft or try to save it?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Remove and rebuild with infection-resistant graft / Remove with bypass through clean tissue / Drain and keep graft on long antibiotics / Stent graft as a bridge
- *It depends on:* bleeding or gut connection, sepsis, organism, graft location, PET and CT findings, surgical fitness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: vascular graft infections
- *Documents:* [2022 ACC/AHA Guideline for the Diagnosis and Management of Aortic Disease: A Report of the…](https://doi.org/10.1161/cir.0000000000001106) (2022); [Vascular Graft Infections, Mycotic Aneurysms, and Endovascular Infections: A Scientific…](https://doi.org/10.1161/cir.0000000000000457) (2016)
- <sub>`heart-057`, checked by an AI acting as a specialist</sub>

**Save or remove an infected leg bypass graft in the groin?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Clean out, muscle flap and keep the graft / Remove and replace with vein / Remove and bypass through clean tissue / Remove without new bypass
- *It depends on:* bleeding, infection at the join, synthetic or vein graft, organism, sepsis, leg blood supply without the graft
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHA: vascular graft infections
- *Documents:* [Vascular Graft Infections, Mycotic Aneurysms, and Endovascular Infections: A Scientific…](https://doi.org/10.1161/cir.0000000000000457) (2016)
- <sub>`heart-243`, checked by an AI acting as a specialist</sub>

**Stent the leak or go straight to open surgery for gut bleeding from an aortic graft?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stent graft as a bridge, then graft removal / Open graft removal and bowel repair now / Stent graft with long antibiotics / Comfort care
- *It depends on:* shock, earlier small bleed, gas or fluid by the graft on CT, sepsis, fitness for major surgery, extent of old graft
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: aortic disease; AHA: vascular graft infections
- *Documents:* [2022 ACC/AHA Guideline for the Diagnosis and Management of Aortic Disease: A Report of the…](https://doi.org/10.1161/cir.0000000000001106) (2022); [Vascular Graft Infections, Mycotic Aneurysms, and Endovascular Infections: A Scientific…](https://doi.org/10.1161/cir.0000000000000457) (2016)
- <sub>`heart-244`, checked by an AI acting as a specialist</sub>

**Which repair for an infected aortic aneurysm with no earlier graft?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Antibiotics then open repair / Emergency repair by the fastest route / Stent graft plus long antibiotics / Antibiotics with comfort-focused care if unfit for repair
- *It depends on:* rupture or contained leak, sepsis control, organism, aortic segment, tissue destruction, surgical fitness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACC/AHA: aortic disease; AHA: vascular graft infections
- *Documents:* [2022 ACC/AHA Guideline for the Diagnosis and Management of Aortic Disease: A Report of the…](https://doi.org/10.1161/cir.0000000000001106) (2022); [Vascular Graft Infections, Mycotic Aneurysms, and Endovascular Infections: A Scientific…](https://doi.org/10.1161/cir.0000000000000457) (2016)
- <sub>`heart-245`, checked by an AI acting as a specialist</sub>

**Stop antibiotics after the planned course or continue long term after aortic graft infection?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop after the planned course and watch / Months of tablets then stop / Lifelong tablets
- *It depends on:* whether all graft was removed, organism and susceptibility, stent graft left in place, C-reactive protein trend, repeat imaging, drug side effects
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACC/AHA: aortic disease; AHA: vascular graft infections
- *Documents:* [2022 ACC/AHA Guideline for the Diagnosis and Management of Aortic Disease: A Report of the…](https://doi.org/10.1161/cir.0000000000001106) (2022); [Vascular Graft Infections, Mycotic Aneurysms, and Endovascular Infections: A Scientific…](https://doi.org/10.1161/cir.0000000000000457) (2016)
- <sub>`heart-246`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Vascular ultrasound access</b> (1)</summary>

**Which vascular ultrasound request should be scanned first today?**

- *When:* Choose tests · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Scan now and phone the result / Scan today in risk order / Book within weeks / Start treatment first and scan later
- *It depends on:* cold limb or lost pulse, recent graft or stent, suspected vein clot, stroke symptoms, waiting for surgery or discharge, routine yearly check
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SVU: vascular laboratory practice; IAC: vascular testing standards
- <sub>`heart-279`, draft</sub>

</details>

<details>
<summary><b>Vessel malformation and dialysis steal</b> (4)</summary>

**Inject, embolize, operate or use a drug for a painful vascular malformation?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Compression and watch / Injection or embolization / Surgical removal / Targeted drug such as alpelisib or sirolimus
- *It depends on:* slow or fast flow, extent on MRI, bleeding or heart strain, clotting tests, gene result, child or adult
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: alpelisib for PIK3CA overgrowth label
- *Documents:* [A standard of care for individuals with PIK3CA-related disorders: An international expert…](https://doi.org/10.1111/cge.14027) (2022)
- *Also faced in:* [Dermatology](dermatology.md)
- <sub>`heart-247`, checked by an AI acting as a specialist</sub>

**Revise, stent or tie off a bulging dialysis fistula with thin or scabbed skin?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Emergency tie-off or repair / Planned open revision / Stent graft across the bulge / Rest the site and move needles
- *It depends on:* skin ulcer or non-healing scab, recent bleeding, infection, outflow narrowing, needle sites left, other access options
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* KDOQI: vascular access
- *Documents:* [KDOQI Clinical Practice Guideline for Vascular Access: 2019 Update](https://doi.org/10.1053/j.ajkd.2019.12.001) (2020)
- <sub>`heart-248`, checked by an AI acting as a specialist</sub>

**Which fix for a painful, cold or ulcerated hand caused by a dialysis fistula?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Warmth and close follow-up / Narrow the fistula or move its inflow / Bypass with artery tie-off / Close the fistula
- *It depends on:* rest pain or tissue loss, fistula flow rate, finger pressure with the fistula pressed shut, inflow artery narrowing, other access options, life expectancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* KDOQI: vascular access
- *Documents:* [KDOQI Clinical Practice Guideline for Vascular Access: 2019 Update](https://doi.org/10.1053/j.ajkd.2019.12.001) (2020)
- <sub>`heart-249`, checked by an AI acting as a specialist</sub>

**Close a new dialysis fistula tonight for sudden hand weakness and numbness?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Close the fistula now / Improve hand flow and keep the fistula / Recheck when the nerve block wears off
- *It depends on:* hours since surgery, finger movement and feeling, hand warmth and pulse, diabetes, upper arm site, nerve block still working
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* KDOQI: vascular access
- *Documents:* [KDOQI Clinical Practice Guideline for Vascular Access: 2019 Update](https://doi.org/10.1053/j.ajkd.2019.12.001) (2020)
- <sub>`heart-250`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Visceral and kidney artery disease</b> (3)</summary>

**Open surgery or catheter treatment for a blocked gut artery found on CT?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Open surgery with bowel inspection / Catheter clot removal or stent, with bowel check if needed / Stent through an open abdomen / Comfort care
- *It depends on:* belly wall rigidity, hours since onset, clot from the heart or plaque, dead bowel signs on CT, lactate, fitness and wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: management of mesenteric ischemia
- *Documents:* [ACR Appropriateness Criteria® Radiologic Management of Mesenteric Ischemia: 2022 Update](https://doi.org/10.1016/j.jacr.2022.09.006) (2022)
- *Also faced in:* [General surgery and trauma](general-surgery-and-trauma.md)
- <sub>`heart-251`, checked by an AI acting as a specialist</sub>

**Repair or watch an aneurysm of a kidney, liver or gut artery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch with scans / Coil or stent / Open repair or bypass / Remove the organ
- *It depends on:* which artery, diameter and growth, true or false aneurysm, pain or bleeding, sex and pregnancy plans, high blood pressure or single kidney
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SVS: visceral artery aneurysm
- *Documents:* [The Society for Vascular Surgery clinical practice guidelines on the management of visceral…](https://doi.org/10.1016/j.jvs.2020.01.039) (2020)
- <sub>`heart-252`, checked by an AI acting as a specialist</sub>

**Stent or bypass narrowed gut arteries causing pain after meals and weight loss?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Covered stent / Open bypass / Nutrition support and watch if symptoms are doubtful
- *It depends on:* weight loss and fear of eating, number of arteries narrowed, lesion length and calcium, nutrition, surgical risk, earlier failed stent
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SVS: chronic mesenteric ischemia
- *Documents:* [Chronic mesenteric ischemia: Clinical practice guidelines from the Society for Vascular Surgery](https://doi.org/10.1016/j.jvs.2020.10.029) (2021)
- *Also faced in:* [Gastroenterology and liver](gastroenterology-and-liver.md)
- <sub>`heart-253`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Wound problems after heart or leg surgery</b> (1)</summary>

**Which response when a patient phones about a weeping leg or groin wound?**

- *When:* Hand over and follow up · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Review a photo and call back today / See in clinic today or tomorrow / Send to emergency care now
- *It depends on:* graft under the wound, fever, pus or bleeding, edges open, diabetes, can send a photo
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SVS: surgical site infection after vascular surgery; STS: wound care
- <sub>`heart-313`, draft</sub>

</details>

## Documents behind this page

218 of 314 decisions name a document. When one of these changes, the decisions that use it need another look.

<details>
<summary>See all 103 documents</summary>

| Document | From | Decisions | How far AI read it |
| :--- | :--- | ---: | :--- |
| [2022 ACC/AHA Guideline for the Diagnosis and Management of Aortic Disease: A Report of the American Heart Association/American College of Cardiology Joint Committee on Clinical Practice Guidelines](https://doi.org/10.1161/cir.0000000000001106) (2022) | ACC/AHA | 38 | AI opened the full text |
| [2024 ACC/AHA/AACVPR/APMA/ABC/SCAI/SVM/SVN/SVS/SIR/VESS Guideline for the Management of Lower Extremity Peripheral Artery Disease: A Report of the American College of Cardiology/American Heart Association Joint Committee on Clinical Practice Guidelines](https://doi.org/10.1161/cir.0000000000001251) (2024) | ACC/AHA | 14 | AI opened the full text |
| [2020 ACC/AHA Guideline for the Management of Patients With Valvular Heart Disease: Executive Summary: A Report of the American College of Cardiology/American Heart Association Joint Committee on Clinical Practice Guidelines](https://doi.org/10.1161/cir.0000000000000932) (2021) | ACC/AHA | 12 | AI saw it only in search results |
| [The Society for Vascular Surgery practice guidelines on the care of patients with an abdominal aortic aneurysm](https://doi.org/10.1016/j.jvs.2017.10.044) (2018) | SVS | 12 | AI read the summary |
| [2021 ACC/AHA/SCAI Guideline for Coronary Artery Revascularization: A Report of the American College of Cardiology/American Heart Association Joint Committee on Clinical Practice Guidelines](https://doi.org/10.1016/j.jacc.2021.09.006) (2022) | ACC/AHA/SCAI | 10 | AI read the summary |
| [Society for Vascular Surgery clinical practice guidelines for management of extracranial cerebrovascular disease](https://doi.org/10.1016/j.jvs.2021.04.073) (2022) | SVS | 10 | AI read the summary |
| [The 2023 International Society for Heart and Lung Transplantation Guidelines for Mechanical Circulatory Support: A 10- Year Update](https://doi.org/10.1016/j.healun.2022.12.004) (2023) | ISHLT | 6 | AI saw it only in search results |
| [Vascular Graft Infections, Mycotic Aneurysms, and Endovascular Infections: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/cir.0000000000000457) (2016) | AHA | 6 | AI saw it only in search results |
| [Global vascular guidelines on the management of chronic limb-threatening ischemia](https://doi.org/10.1016/j.jvs.2019.02.016) (2019) | Global Vascular Guidelines (SVS and partners) | 5 | AI read the summary |
| [The American Association for Thoracic Surgery consensus guidelines for the management of empyema](https://doi.org/10.1016/j.jtcvs.2017.01.030) (2017) | AATS | 5 | AI saw it only in search results |
| [The Society of Thoracic Surgeons (2026) Expert Consensus Document on Management of Esophageal Perforation](https://doi.org/10.1016/j.athoracsur.2026.08.015) (2027) | STS | 5 | AI read the summary |
| [EACTS/STS/AATS Guidelines on Temporary Mechanical Circulatory Support in Adult Cardiac Surgery](https://doi.org/10.1016/j.athoracsur.2025.09.005) (2026) | EACTS/STS/AATS | 4 | AI saw it only in search results |
| [Infective Endocarditis: Diagnosis, Antibiotic Therapy, and Management: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/cir.0000000000001466) (2026) | AHA | 4 | AI read the summary |
| [Perioperative Care in Cardiac Surgery: A Joint Consensus Statement by the Enhanced Recovery After Surgery (ERAS) Cardiac Society, ERAS International Society, and The Society of Thoracic Surgeons (STS)](https://doi.org/10.1016/j.athoracsur.2023.12.006) (2024) | ERAS Cardiac Society/ERAS International/STS | 4 | AI read the summary |
| [Peripheral Artery Disease in Acute Care Settings: Diagnosis and Management of Common Presentations and Emergencies: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/cir.0000000000001479) (2026) | AHA | 4 | AI opened the full text |
| [The 2025 American Association for Thoracic Surgery (AATS) expert consensus document: Surgical management of esophageal and gastroesophageal junction cancer](https://profiles.wustl.edu/en/publications/the-2025-american-association-for-thoracic-surgery-aats-expert-co/) (2025) | AATS | 4 | AI saw it only in search results |
| [The Society of Thoracic Surgeons 2026 Clinical Practice Guidelines for the Prevention and Treatment of New-Onset Postoperative Atrial Fibrillation After Cardiac Surgery](https://doi.org/10.1016/j.athoracsur.2026.04.002) (2026) | STS | 4 | AI read the summary |
| [The Society of Thoracic Surgeons Expert Consensus Document on the Management of Pleural Drains After Pulmonary Lobectomy: Expert Consensus Document](https://experts.umn.edu/en/publications/the-society-of-thoracic-surgeons-expert-consensus-document-on-the/) (2024) | STS | 4 | AI saw it only in search results |
| [The Society of Thoracic Surgeons Expert Consensus Document on the Surgical Management of Thymomas](https://pure.psu.edu/en/publications/the-society-of-thoracic-surgeons-expert-consensus-document-on-the/) (2024) | STS | 4 | AI saw it only in search results |
| [A review of the AATS guidelines for the prevention and management of sternal wound infections](https://doi.org/10.1007/s12055-018-0686-3) (2018) | Journal review of AATS guideline | 3 | AI read the summary |
| [Extremity vascular injury: A Western Trauma Association critical decisions algorithm](https://doi.org/10.1097/ta.0000000000004186) (2024) | WTA | 3 | AI saw it only in search results |
| [International Consensus Guidance for Management of Myasthenia Gravis: 2020 Update](https://doi.org/10.1212/wnl.0000000000011124) (2021) | MGFA task force | 3 | AI opened the full text |
| [International Society for Heart and Lung Transplantation Guidelines for the Evaluation and Care of Cardiac Transplant Candidates-2024](https://doi.org/10.1016/j.healun.2024.05.010) (2024) | ISHLT | 3 | AI read the summary |
| [KDOQI Clinical Practice Guideline for Vascular Access: 2019 Update](https://doi.org/10.1053/j.ajkd.2019.12.001) (2020) | NKF | 3 | AI read the summary |
| [The 2023 Society for Vascular Surgery, American Venous Forum, and American Vein and Lymphatic Society clinical practice guidelines for the management of varicose veins of the lower extremities. Part II: Endorsed by the Society of Interventional Radiology and the Society for Vascular Medicine](https://doi.org/10.1016/j.jvsv.2023.08.011) (2024) | SVS/AVF/AVLS | 3 | AI opened the full text |
| [The Society of Thoracic Surgeons Consensus Statements for the Surgical Treatment of Pulmonary Metastases](https://doi.org/10.1053/j.jvca.2019.02.035) (2019) | STS | 3 | AI saw it only in search results |
| [Treatment of Locally Advanced Esophageal Carcinoma: ASCO Guideline](https://doi.org/10.1200/jco.20.00866) (2020) | ASCO | 3 | AI read the summary |
| [2020 ACC/AHA Guideline for the Management of Patients With Valvular Heart Disease](https://www.ahajournals.org/doi/10.1161/CIR.0000000000000923) (2021) | ACC/AHA | 2 | AI opened the full text |
| [2022 ACC/AHA Guideline for the Diagnosis and Management of Aortic Disease: A Report of the American Heart Association/American College of Cardiology Joint Committee on Clinical Practice Guidelines](https://doi.org/10.1016/j.jacc.2022.08.004) (2022) | ACC/AHA | 2 | AI read the summary |
| [2024 Update to SAGES guidelines for the use of peroral endoscopic myotomy (POEM) in the treatment of achalasia](https://doi.org/10.1007/s00464-025-11789-z) (2025) | SAGES | 2 | AI read the summary |
| [Cardiac Surgical Bleeding, Transfusion, and Quality Metrics: Joint Consensus Statement by the Enhanced Recovery After Surgery Cardiac Society and Society for the Advancement of Patient Blood Management](https://doi.org/10.1016/j.athoracsur.2024.06.039) (2025) | ERAS Cardiac Society/SABM | 2 | AI read the summary |
| [Definitions of Cardiogenic Shock and Indications for Temporary Mechanical Circulatory Support: Joint Consensus Report of the PeriOperative Quality Initiative and the Enhanced Recovery After Surgery Cardiac Society](https://doi.org/10.1016/j.athoracsur.2025.01.040) (2025) | POQI/ERAS Cardiac Society | 2 | AI read the summary |
| [European Respiratory Society and European Society of Thoracic Surgeons clinical practice guideline on fitness for curative intent treatment of lung cancer](https://doi.org/10.1183/13993003.00156-2025) (2025) | ERS and ESTS | 2 | AI read the summary |
| [Guidelines for Perioperative Care in Esophagectomy: Enhanced Recovery After Surgery (ERAS®) Society Recommendations](https://doi.org/10.1007/s00268-018-4786-4) (2019) | ERAS Society | 2 | AI read the summary |
| [Guidelines for the Use of Transesophageal Echocardiography to Assist with Surgical Decision-Making in the Operating Room: A Surgery-Based Approach: From the American Society of Echocardiography in Collaboration with the Society of Cardiovascular Anesthesiologists and the Society of Thoracic Surgeons](https://doi.org/10.1016/j.echo.2020.03.002) (2020) | ASE/SCA/STS | 2 | AI read the summary |
| [Joint ERS/EACTS/ESTS clinical practice guidelines on adults with spontaneous pneumothorax](https://doi.org/10.1183/13993003.00797-2023) (2024) | ERS, EACTS and ESTS | 2 | AI read the summary |
| [Management of Infective Endocarditis in People Who Inject Drugs: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/cir.0000000000001090) (2022) | AHA | 2 | AI read the summary |
| [SAPIEN M3 Transcatheter Mitral Valve Replacement System premarket approval P250019](https://www.accessdata.fda.gov/cdrh_docs/pdf25/P250019B.pdf) (2025) | FDA | 2 | AI saw it only in search results |
| [SVS Issues Commentary on CREST-2](https://evtoday.com/news/svs-issues-commentary-on-crest-2?c4src=center) (2025) | SVS | 2 | AI saw it only in search results |
| [Society for Vascular Surgery clinical practice guidelines of thoracic endovascular aortic repair for descending thoracic aortic aneurysms](https://doi.org/10.1016/j.jvs.2020.05.076) (2021) | SVS | 2 | AI read the summary |
| [Society of Interventional Radiology Position Statement on the Endovascular Management of Acute Iliofemoral Deep Vein Thrombosis](https://doi.org/10.1016/j.jvir.2022.10.038) (2023) | SIR | 2 | AI read the summary |
| [The 2026 American Association for Thoracic Surgery Expert Consensus Document: Evaluation and management of N2+ non–small cell lung cancer](https://profiles.wustl.edu/en/publications/the-2026-american-association-for-thoracic-surgery-expert-consens/) (2026) | AATS | 2 | AI saw it only in search results |
| [The American Association for Thoracic Surgery 2023 Expert Consensus Document: Adult cardiac transplantation utilizing donors after circulatory death](https://doi.org/10.1016/j.jtcvs.2023.03.014) (2023) | AATS | 2 | AI saw it only in search results |
| [The American Venous Forum clinical practice guideline on the care of patients with upper extremity deep venous thrombosis](https://doi.org/10.1016/j.jvsv.2026.102461) (2026) | AVF | 2 | AI opened the full text |
| [The Society for Vascular Surgery clinical practice guidelines on popliteal artery aneurysms](https://doi.org/10.1016/j.jvs.2021.04.040) (2022) | SVS | 2 | AI read the summary |
| [Treatment of Pleural Mesothelioma: ASCO Guideline Update](https://doi.org/10.1200/jco-24-02425) (2025) | ASCO | 2 | AI read the summary |
| [(Interpretation of the American Association for Thoracic Surgery expert consensus document: coronary artery bypass grafting in patients with ischemic cardiomyopathy and heart failure in 2021)](https://doi.org/10.3760/cma.j.cn112137-20210525-01199) (2021) | AATS (summary in Chinese journal) | 2 | AI read the summary |
| [10 Issues for the Clinician in Tricuspid Regurgitation Evaluation and Management: 2025 ACC Expert Consensus Decision Pathway: A Report of the American College of Cardiology Solution Set Oversight Committee](https://doi.org/10.1016/j.jacc.2025.07.002) (2026) | ACC | 1 | AI saw it only in search results |
| [2018 ACC/AHA/HRS Guideline on the Evaluation and Management of Patients With Bradycardia and Cardiac Conduction Delay: A Report of the American College of Cardiology/American Heart Association Task Force on Clinical Practice Guidelines and the Heart Rhythm Society](https://doi.org/10.1016/j.jacc.2018.10.044) (2019) | ACC/AHA/HRS | 1 | AI saw it only in search results |
| [2018 ACC/AHA/HRS Guideline on the Evaluation and Management of Patients With Bradycardia and Cardiac Conduction Delay: A Report of the American College of Cardiology/American Heart Association Task Force on Clinical Practice Guidelines and the Heart Rhythm Society](https://doi.org/10.1161/cir.0000000000000628) (2019) | ACC/AHA/HRS | 1 | AI saw it only in search results |
| [2025 ACC/AHA/HRS/ISACHD/SCAI Guideline for the Management of Adults With Congenital Heart Disease: A Report of the American College of Cardiology/American Heart Association Joint Committee on Clinical Practice Guidelines](https://doi.org/10.1016/j.jacc.2025.09.006) (2026) | ACC/AHA and partners | 1 | AI read the summary |
| [2026 Guideline for the Early Management of Patients With Acute Ischemic Stroke: A Guideline From the American Heart Association/American Stroke Association](https://doi.org/10.1161/str.0000000000000513) (2026) | AHA/ASA | 1 | AI read the summary |
| [A standard of care for individuals with PIK3CA-related disorders: An international expert consensus statement](https://doi.org/10.1111/cge.14027) (2022) | International expert panel | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Radiologic Management of Mesenteric Ischemia: 2022 Update](https://doi.org/10.1016/j.jacr.2022.09.006) (2022) | ACR | 1 | AI read the summary |
| [AGA Clinical Practice Guideline on Endoscopic Eradication Therapy of Barrett's Esophagus and Related Neoplasia](https://doi.org/10.1053/j.gastro.2024.03.019) (2024) | AGA | 1 | AI opened the full text |
| [AMDS Hybrid Prosthesis, premarket approval P250055](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpma/pma.cfm?id=P250055) (2026) | FDA | 1 | AI saw it only in search results |
| [American Society of Hematology 2020 guidelines for management of venous thromboembolism: treatment of deep vein thrombosis and pulmonary embolism](https://doi.org/10.1182/bloodadvances.2020001830) (2020) | ASH | 1 | AI read the summary |
| [Applying the CHEST Guidelines for Management of Central Airway Obstruction](https://doi.org/10.1016/j.chpulm.2026.100251) (2026) | CHEST authors | 1 | AI read the summary |
| [Chronic mesenteric ischemia: Clinical practice guidelines from the Society for Vascular Surgery](https://doi.org/10.1016/j.jvs.2020.10.029) (2021) | SVS | 1 | AI read the summary |
| [Consensus Recommendations for Neurogenic Thoracic Outlet Syndrome from the INTOS Workgroup](https://doi.org/10.1097/gox.0000000000006107) (2024) | INTOS Workgroup | 1 | AI read the summary |
| [Derivation and validation of a clinical risk score to predict death among patients awaiting cardiac surgery in Ontario, Canada: a population-based study](https://doi.org/10.9778/cmajo.20210031) (2022) | CMAJ Open (CorHealth Ontario data) | 1 | AI read the summary |
| [Development of a validated risk score for interstage death or transplant after stage I palliation for single-ventricle heart disease](https://doi.org/10.1016/j.jtcvs.2019.11.001) (2020) | J Thorac Cardiovasc Surg (NPC-QIC registry) | 1 | AI read the summary |
| [Ethical Challenges of Extracorporeal Membrane Oxygenation: Enhanced Recovery After Surgery Cardiac Society Consensus on Key Issues and Practical Recommendations](https://doi.org/10.1097/mat.0000000000002707) (2026) | ERAS Cardiac Society | 1 | AI read the summary |
| [Evaluation and Management of Chronic Heart Failure in Children and Adolescents With Congenital Heart Disease: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/cir.0000000000001245) (2024) | AHA | 1 | AI read the summary |
| [External validation of the PC-ECMO score in postcardiotomy veno-arterial extracorporeal membrane oxygenation](https://doi.org/10.1177/03913988241237701) (2024) | Int J Artif Organs | 1 | AI read the summary |
| [FDA Approves VBX Balloon Expandable Endoprosthesis for Expanded Use in Aortic Repair](https://www.dicardiology.com/node/85559) (2026) | Diagnostic and Interventional Cardiology (news of FDA approval) | 1 | AI saw it only in search results |
| [ISHLT Consensus Statement on the Perioperative use of ECLS in Lung Transplantation: Part I: Preoperative Considerations](https://doi.org/10.1016/j.healun.2025.07.033) (2026) | ISHLT | 1 | AI read the summary |
| [Long-Term Management of Right Ventricular Outflow Tract Dysfunction in Repaired Tetralogy of Fallot: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/cir.0000000000001291) (2024) | AHA | 1 | AI read the summary |
| [Management of Patients With Early-Stage Non-Small Cell Lung Cancer: An American College of Chest Physicians Clinical Practice Guideline](https://doi.org/10.1016/j.chest.2025.06.023) (2025) | CHEST | 1 | AI read the summary |
| [Management of Stage III Non-Small-Cell Lung Cancer: ASCO Guideline](https://doi.org/10.1200/jco.21.02528) (2022) | ASCO | 1 | AI read the summary |
| [Mechanical Complications of Acute Myocardial Infarction: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/cir.0000000000000985) (2021) | AHA | 1 | AI read the summary |
| [Multidisciplinary management of adult patients with chylothorax: a consensus statement](https://doi.org/10.1183/13993003.00470-2024) (2024) | International expert panel | 1 | AI read the summary |
| [NEXUS Aortic Arch Stent Graft System, premarket approval P250033](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpma/pma.cfm?id=P250033) (2026) | FDA | 1 | AI saw it only in search results |
| [Osteosarcoma and Undifferentiated Pleomorphic Sarcoma of Bone Treatment (PDQ)-Health Professional Version](https://www.cancer.gov/types/bone/hp/osteosarcoma-treatment-pdq?cid=eb_govdel) | NCI | 1 | AI saw it only in search results |
| [Perioperative Anemia and Patient Blood Management in Cardiac Surgery: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/cir.0000000000001446) (2026) | AHA | 1 | AI read the summary |
| [Perioperative Quality Initiative and Enhanced Recovery After Surgery-Cardiac Society Consensus Statement on the Management of Preoperative Anemia and Iron Deficiency in Adult Cardiac Surgery Patients](https://doi.org/10.1213/ane.0000000000006148) (2022) | POQI/ERAS Cardiac Society | 1 | AI read the summary |
| [Pneumothorax and Hemoptysis Clinical Care Guidelines (listed on Clinical Care Guidelines page)](https://www.cff.org/medical-professionals/clinical-care-guidelines) | Cystic Fibrosis Foundation | 1 | AI saw it only in search results |
| [Reproductive health after thoracic transplantation: An ISHLT expert consensus statement](https://doi.org/10.1016/j.healun.2022.10.009) (2023) | ISHLT | 1 | AI read the summary |
| [Risk Prediction Model of 90-Day Mortality After Esophagectomy for Cancer](https://doi.org/10.1001/jamasurg.2021.2376) (2021) | JAMA Surg (International Esodata Study Group) | 1 | AI read the summary |
| [SAGES guidelines for the surgical treatment of hiatal hernias](https://doi.org/10.1007/s00464-024-11092-3) (2024) | SAGES | 1 | AI read the summary |
| [Secondary Prevention After Coronary Artery Bypass Graft Surgery: 2026 Update: A Scientific Statement From the American Heart Association](https://doi.org/10.1161/cir.0000000000001434) (2026) | AHA | 1 | AI read the summary |
| [Society for Vascular Surgery Clinical Practice Guideline on the management of intermittent claudication: Focused update](https://doi.org/10.1016/j.jvs.2025.04.041) (2025) | SVS | 1 | AI read the summary |
| [Society of Interventional Radiology Position Statement on the Management of Chronic Iliofemoral Venous Obstruction with Endovascular Placement of Metallic Stents](https://doi.org/10.1016/j.jvir.2023.06.013) (2023) | SIR | 1 | AI read the summary |
| [Summary of the International Society for Heart and Lung Transplantation (ISHLT) Consensus Conference on Graft Dysfunction within the First 72 hours after Heart Transplantation: A 10-year Update](https://doi.org/10.1016/j.healun.2025.12.029) (2026) | ISHLT | 1 | AI read the summary |
| [The 2023 American Association for Thoracic Surgery (AATS) Expert Consensus Document: Management of subsolid lung nodules](https://doi.org/10.1016/j.jtcvs.2024.02.026) (2024) | AATS | 1 | AI read the summary |
| [The 2026 American Association for Thoracic Surgery/The Society of Thoracic Surgeons (AATS/STS) Expert Consensus Document: Surgical Management of the Small Aortic Root and Annulus](https://doi.org/10.1016/j.athoracsur.2026.11.001) (2026) | AATS/STS | 1 | AI read the summary |
| [The American Association for Thoracic Surgery (AATS) 2022 Expert Consensus Document: Management of infants and neonates with tetralogy of Fallot](https://doi.org/10.1016/j.jtcvs.2022.07.025) (2023) | AATS | 1 | AI read the summary |
| [The American Association for Thoracic Surgery (AATS) 2023 Expert Consensus Document: Staging and multidisciplinary management of patients with early-stage non-small cell lung cancer](https://doi.org/10.1016/j.jtcvs.2023.04.039) (2023) | AATS | 1 | AI read the summary |
| [The American Association for Thoracic Surgery (AATS) 2024 expert consensus document: Management of neonates and infants with Ebstein anomaly](https://doi.org/10.1016/j.jtcvs.2024.04.018) (2024) | AATS | 1 | AI read the summary |
| [The American Association for Thoracic Surgery (AATS) 2025 Expert Consensus Document: Management of Ebstein anomaly in children and adults](https://doi.org/10.1016/j.jtcvs.2025.03.014) (2025) | AATS | 1 | AI read the summary |
| [The American Association for Thoracic Surgery (AATS) 2025 Expert Consensus Document: Surgical management of mitral annular calcification](https://doi.org/10.1016/j.jtcvs.2025.04.003) (2025) | AATS | 1 | AI read the summary |
| [The NEONATE score predicts freedom from interstage mortality or transplant in a modern cohort](https://doi.org/10.1017/S1047951123003542) (2024) | Cardiol Young (NPC-QIC registry) | 1 | AI read the summary |
| [The Society for Vascular Surgery clinical practice guideline on the management of blunt thoracic aortic injury: Focused update](https://doi.org/10.1016/j.jvs.2026.02.013) (2026) | SVS | 1 | AI read the summary |
| [The Society for Vascular Surgery clinical practice guidelines on the management of visceral aneurysms](https://doi.org/10.1016/j.jvs.2020.01.039) (2020) | SVS | 1 | AI read the summary |
| [The Society of Thoracic Surgeons (2025) Expert Consensus Document on Interventions for Screen-Detected Lung Nodules.](https://research.bidmc.org/oscar/publications/society-thoracic-surgeons-2025-expert-consensus-document-interventions-screen-detected) (2026) | STS | 1 | AI saw it only in search results |
| [The Society of Thoracic Surgeons (2026) Expert Consensus Document on Management of Borderline Left Heart Excluding Unbalanced Atrioventricular Septal Defect and Strategies for Biventricular Conversion](https://doi.org/10.1016/j.athoracsur.2026.09.059) (2026) | STS | 1 | AI read the summary |
| [The Society of Thoracic Surgeons 2023 Clinical Practice Guidelines for the Surgical Treatment of Atrial Fibrillation](https://doi.org/10.1016/j.athoracsur.2024.01.007) (2024) | STS | 1 | AI read the summary |
| [The Society of Thoracic Surgeons Clinical Practice Guidelines on the Management of Neonates and Infants With Coarctation](https://doi.org/10.1016/j.athoracsur.2024.04.012) (2024) | STS | 1 | AI read the summary |
| [The Society of Thoracic Surgeons Expert Consensus on the Multidisciplinary Management and Resectability of Locally Advanced Non-small Cell Lung Cancer](https://doi.org/10.1016/j.athoracsur.2024.09.041) (2025) | STS | 1 | AI read the summary |
| [The Society of Thoracic Surgeons/World Society for Pediatric and Congenital Heart Surgery/European Congenital Heart Surgeons Association 2026 Expert Consensus Document on Timing, Indications, and Options for Pulmonary Valve Replacement in Children With Repaired Tetralogy of Fallot](https://doi.org/10.1016/j.athoracsur.2026.07.010) (2026) | STS and partners | 1 | AI read the summary |
| [The pectus care guidelines: best practice consensus guidelines from the joint specialist societies SCTS/MF/CWIG/BOA/BAPS for the treatment of patients with pectus abnormalities](https://doi.org/10.1093/ejcts/ezae166) (2024) | SCTS, CWIG and partners | 1 | AI read the summary |
| [Treatment of Oligometastatic Non-Small Cell Lung Cancer: An ASTRO/ESTRO Clinical Practice Guideline](https://doi.org/10.1016/j.prro.2023.04.004) (2023) | ASTRO/ESTRO | 1 | AI read the summary |
| [(Thoracic Surgical Management of Unilateral Symptomatic Diaphragmatic Paralysis: Consensus Statement of an Expert Group Based on the Modified Delphi Method)](https://doi.org/10.1055/a-2738-2839) (2025) | German Society for Thoracic Surgery | 1 | AI read the summary |

</details>

## Shared with other specialties

These decisions come up here too. Each is kept once, on the page of the specialty that usually makes it.

- Choose transcatheter or surgical valve replacement for severe aortic stenosis? ([Cardiology](cardiology.md))
- Implant a long-term heart pump or wait for a transplant in end-stage heart failure? ([Cardiology](cardiology.md))
- Intervene early in severe aortic stenosis with no symptoms? ([Cardiology](cardiology.md))
- Offer a transcatheter valve for severe symptomatic aortic regurgitation when surgery is high risk? ([Cardiology](cardiology.md))
- When to replace a leaking pulmonary valve after childhood repair of tetralogy of Fallot? ([Cardiology](cardiology.md))
- Fix broken ribs surgically or continue pain control and breathing support? ([General surgery and trauma](general-surgery-and-trauma.md))
- Repair or watch a paraesophageal hernia with few or no symptoms? ([General surgery and trauma](general-surgery-and-trauma.md))
- Advise against pregnancy, or for surgery first, in a woman with Marfan or Loeys-Dietz syndrome? ([Genetics and rare disease](genetics-and-rare-disease.md))
- Create a fistula, graft or tunneled catheter for planned hemodialysis? ([Nephrology](nephrology.md))
- Give chemotherapy around surgery or chemoradiation first for cancer at the esophagus-stomach junction? ([Oncology](oncology.md))
- Give immunotherapy with chemotherapy before resection of stage II or III lung cancer? ([Oncology](oncology.md))
- Start prostaglandin before an echo in a blue or shocked newborn? ([Pediatrics and newborn care](pediatrics-and-newborn-care.md))
- Go straight to airway control and embolization in a patient coughing up large amounts of blood? ([Pulmonology and sleep](pulmonology-and-sleep.md))
- Is cancer likely enough in a solid lung nodule to remove it without a biopsy first? ([Pulmonology and sleep](pulmonology-and-sleep.md))
- Open a windpipe or main airway blocked by tumor before cancer treatment starts? ([Pulmonology and sleep](pulmonology-and-sleep.md))
- Refer severe emphysema for endobronchial valves or lung volume reduction surgery? ([Pulmonology and sleep](pulmonology-and-sleep.md))
