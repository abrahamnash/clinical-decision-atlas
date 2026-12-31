# Heart, chest and vascular surgery

[← Orthopedics and sports medicine](orthopedics-and-sports-medicine.md) · [All specialties](../README.md#explore-the-37-specialties) · [Neurosurgery and spine →](neurosurgery-and-spine.md)

[Who is working on this: hospitals, code and data](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/landscape/specialties/heart-chest-and-vascular-surgery.md)

**67 decisions across 27 clinical problems.** Open a problem to see its decisions, in order of care.

🟦 AI acts, clinician audits: 1 · 🟡 AI suggests, clinician confirms: 13 · 🔺 Clinician decides: 53

> Drafted and checked by AI agents. No clinician has reviewed this page. Don't use it for patient care.

<details>
<summary><b>Abdominal aortic aneurysm</b> (8)</summary>

**🟦 Offer a one-time aortic ultrasound to an older woman, or a man who never smoked?**

- *When:* Prevent and screen
- *Options:* One-time ultrasound / No screening / Review existing abdominal scans first
- *It depends on:* sex, age, lifetime smoking, first-degree relative with aneurysm, other vascular disease, fitness for repair
- *AI today:* Early research
- *Guidance to check:* USPSTF: abdominal aortic aneurysm screening; SVS: abdominal aortic aneurysm
- <sub>`heart-001`, reviewed by an AI specialist</sub>

**🔺 Transfer a suspected ruptured aneurysm at once, or confirm it on CT locally first?**

- *When:* Triage
- *Options:* Transfer now without CT / CT then transfer / Repair locally / Comfort care
- *It depends on:* blood pressure, consciousness, known aneurysm, bedside ultrasound, transfer time, wishes about surgery
- *AI today:* Early research
- *Guidance to check:* SVS: abdominal aortic aneurysm; ACC/AHA: aortic disease
- <sub>`heart-002`, reviewed by an AI specialist</sub>

**🔺 Does this abdominal CT angiogram show an aneurysm the vascular team should review now?**

- *When:* Diagnose
- *Options:* Urgent vascular surgery review / Routine referral / Ultrasound surveillance
- *It depends on:* aortic diameter, signs of rupture, symptoms, aneurysm shape, prior scans, whether already known
- *AI today:* Authorized product, such as Viz AAA
- *Guidance to check:* SVS: abdominal aortic aneurysm; ACC/AHA: aortic disease
- <sub>`heart-003`, reviewed by an AI specialist</sub>

**🔺 Repair an aneurysm with no symptoms at this size, or keep scanning?**

- *When:* Judge risk and stage
- *Options:* Ultrasound surveillance / Elective repair / CT to plan repair
- *It depends on:* maximum diameter, sex, growth rate, saccular shape, operative risk, life expectancy
- *AI today:* Early research
- *Guidance to check:* SVS: abdominal aortic aneurysm; ACC/AHA: aortic disease
- <sub>`heart-004`, reviewed by an AI specialist</sub>

**🔺 Choose open or stent graft repair for an infrarenal aneurysm in a fit patient?**

- *When:* Choose treatment
- *Options:* Stent graft repair / Open repair / Continue surveillance
- *It depends on:* life expectancy, neck length and angle, iliac access, heart and lung function, willingness for lifelong scans, genetic aortic disease
- *AI today:* Validated tools
- *Guidance to check:* SVS: abdominal aortic aneurysm; ACC/AHA: aortic disease
- <sub>`heart-005`, reviewed by an AI specialist</sub>

**🔺 Which repair suits an aneurysm that involves the kidney or gut arteries?**

- *When:* Choose treatment
- *Options:* Fenestrated or branched stent graft / Open repair / Surveillance / Refer to an aortic center
- *It depends on:* aneurysm extent, branch artery anatomy, surgical risk, spinal cord risk, kidney function, center experience
- *AI today:* Early research
- *Guidance to check:* ACC/AHA: aortic disease; FDA: thoracoabdominal branch stent graft label
- <sub>`heart-006`, reviewed by an AI specialist</sub>

**🟡 Treat a type 2 endoleak found after stent graft repair, or keep watching?**

- *When:* Monitor
- *Options:* Watch with repeat scans / Embolize feeding vessels / Tie off feeding vessels surgically / Convert to open repair
- *It depends on:* sac growth, endoleak source, time since repair, seal zones, anticoagulant use, fitness
- *AI today:* Early research
- *Guidance to check:* SVS: abdominal aortic aneurysm
- <sub>`heart-007`, reviewed by an AI specialist</sub>

**🟡 Which scan schedule to follow after stent graft repair of an aortic aneurysm?**

- *When:* Hand over and follow up
- *Options:* Yearly ultrasound / Yearly CT angiogram / Earlier repeat CT / Stop scanning
- *It depends on:* first-month CT findings, endoleak, sac size change, seal zone length, kidney function, life expectancy
- *AI today:* Early research
- *Guidance to check:* SVS: abdominal aortic aneurysm
- <sub>`heart-008`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Acute aortic dissection</b> (4)</summary>

**🔺 Order an immediate CT aortogram for chest or back pain with a normal first troponin?**

- *When:* Triage
- *Options:* CT aortogram now / D-dimer first / Bedside echocardiogram while arranging CT / Look for another cause
- *It depends on:* pain onset and character, pulse or pressure difference, known aortic disease, new neurologic signs, D-dimer, family history
- *AI today:* Validated tools
- *Guidance to check:* ACC/AHA: aortic disease; ACEP: thoracic aortic dissection
- <sub>`heart-009`, reviewed by an AI specialist</sub>

**🔺 Does this CT show a dissection that needs the aortic surgeon called before the final read?**

- *When:* Diagnose
- *Options:* Call surgeon now / Immediate radiologist read / Repeat gated CT
- *It depends on:* flap visible, ascending aorta involved, motion artifact, blood pressure, organ perfusion, prior aortic repair
- *AI today:* Authorized product, such as BriefCase-Triage
- *Guidance to check:* ACC/AHA: aortic disease
- <sub>`heart-010`, reviewed by an AI specialist</sub>

**🔺 Operate on type A dissection despite stroke, coma or very old age?**

- *When:* Choose treatment
- *Options:* Emergency repair / Restore organ blood flow first / Medical care only / Comfort care
- *It depends on:* time since symptoms, depth of coma, brain imaging, organ malperfusion, age and frailty, family wishes
- *AI today:* Validated tools
- *Guidance to check:* ACC/AHA: aortic disease; AATS: acute type A dissection
- <sub>`heart-011`, reviewed by an AI specialist</sub>

**🔺 Place a stent graft early for an uncomplicated type B dissection?**

- *When:* Choose treatment
- *Options:* Medical therapy with repeat scans / Stent graft in the subacute phase
- *It depends on:* aortic diameter, false lumen size, entry tear size, ongoing pain or hypertension, organ perfusion, landing zone
- *AI today:* Early research
- *Guidance to check:* STS/AATS: type B aortic dissection; ACC/AHA: aortic disease
- <sub>`heart-012`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Acute limb ischemia</b> (2)</summary>

**🔺 Open the artery at once, image first, or amputate a cold painless leg?**

- *When:* Choose treatment
- *Options:* Emergency surgery / CT angiogram then procedure / Catheter clot removal / Primary amputation
- *It depends on:* motor and sensory loss, hours since onset, Doppler signal, atrial fibrillation or prior graft, muscle rigidity, fitness
- *AI today:* Validated tools
- *Guidance to check:* ACC/AHA: peripheral artery disease
- <sub>`heart-013`, reviewed by an AI specialist</sub>

**🔺 Open the leg compartments when blood flow is restored to an acutely blocked leg?**

- *When:* Choose treatment
- *Options:* Prophylactic fasciotomy at revascularization / Hourly checks / Measure pressures
- *It depends on:* ischemia hours, calf firmness, pain on stretch, compartment pressure, creatine kinase, ability to report pain
- *AI today:* Early research
- *Guidance to check:* ACC/AHA and Society for Vascular Surgery: peripheral artery disease; AAOS: acute compartment syndrome
- <sub>`heart-014`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Aortic valve disease</b> (1)</summary>

**🔺 Offer a catheter valve for severe native aortic regurgitation when surgery is high risk?**

- *When:* Choose treatment
- *Options:* Surgical replacement / Dedicated catheter valve / Medical therapy / Palliative care
- *It depends on:* symptoms, surgical risk, annulus size, root dilation, ventricle size, two or three valve leaflets
- *AI today:* Early research
- *Guidance to check:* ACC/AHA: valvular heart disease; FDA: Trilogy valve labeling
- <sub>`heart-015`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Blunt aortic injury</b> (1)</summary>

**🔺 Repair a traumatic aortic tear now, later or not at all?**

- *When:* Choose treatment
- *Options:* Stent graft now / Delayed stent graft / Blood pressure control with repeat CT
- *It depends on:* injury grade, blood outside the aorta, brain injury, other bleeding, blood pressure control, age
- *AI today:* Validated tools
- *Guidance to check:* SVS: blunt thoracic aortic injury; EAST: blunt aortic injury
- <sub>`heart-016`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Carotid artery disease</b> (1)</summary>

**🔺 Which carotid procedure once intervention is chosen: open surgery, neck-access stent or groin stent?**

- *When:* Choose treatment
- *Options:* Endarterectomy / Neck-access stent / Groin-access stent
- *It depends on:* recent symptoms, age, arch and neck anatomy, prior neck surgery or radiation, plaque calcification, heart and lung risk
- *AI today:* Early research
- *Guidance to check:* SVS: extracranial cerebrovascular disease; CMS: carotid stenting coverage
- <sub>`heart-058`, draft</sub>

</details>

<details>
<summary><b>Complications after heart surgery</b> (4)</summary>

**🔺 Reopen a red or draining sternal wound, or treat it as a surface infection?**

- *When:* Choose treatment
- *Options:* Antibiotics and wound care / CT chest / Urgent surgical exploration
- *It depends on:* sternal click, drainage type, fever, white count, CT findings, blood cultures
- *AI today:* Early research
- *Guidance to check:* AATS: sternal wound infection; IDSA: skin and soft tissue infection
- <sub>`heart-017`, reviewed by an AI specialist</sub>

**🔺 Reopen the chest for sudden low blood pressure or arrest soon after heart surgery?**

- *When:* Monitor
- *Options:* Reopen at the bedside now / Return to operating room / Urgent echo / Treat rhythm or volume first
- *It depends on:* drain output change, filling pressures, echo view, rhythm, pacing capture, hours since surgery
- *AI today:* Early research
- *Guidance to check:* STS: resuscitation after cardiac surgery
- <sub>`heart-018`, reviewed by an AI specialist</sub>

**🔺 Go back to the operating room for heavy chest drain bleeding, or correct clotting first?**

- *When:* Monitor
- *Options:* Correct clotting and watch / Re-explore now / Do both at once
- *It depends on:* hourly drain output, clot-based viscoelastic test, platelet count, temperature, hemodynamics, residual heparin
- *AI today:* Early research
- *Guidance to check:* STS: patient blood management; Society of Cardiovascular Anesthesiologists: perioperative bleeding
- <sub>`heart-019`, reviewed by an AI specialist</sub>

**🟡 Start an anticoagulant for new atrial fibrillation after bypass surgery?**

- *When:* Monitor
- *Options:* No anticoagulant with rhythm monitoring / Start anticoagulant / Reassess after a day or two
- *It depends on:* duration, stroke risk score, drain output, dual antiplatelet use, kidney function, prior atrial fibrillation
- *AI today:* Validated tools
- *Guidance to check:* AATS: perioperative atrial fibrillation; ACC/AHA: atrial fibrillation
- <sub>`heart-020`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Congenital heart disease</b> (3)</summary>

**🔺 Offer staged surgery, transplant or comfort care for a newborn with a tiny left heart?**

- *When:* Choose treatment
- *Options:* Staged surgery / Two-ventricle repair / Transplant listing / Comfort care
- *It depends on:* chamber and valve sizes, septum status, birth weight, genetic diagnosis, right heart function, parents' values
- *AI today:* Early research
- *Guidance to check:* AHA: single ventricle care
- <sub>`heart-021`, reviewed by an AI specialist</sub>

**🔺 Repair tetralogy in a blue infant now, or place a shunt or stent first?**

- *When:* Choose treatment
- *Options:* Full repair now / Shunt or stent then repair / Drugs and wait
- *It depends on:* weight, prematurity, oxygen level, blue spells, lung artery size, coronary anatomy
- *AI today:* Early research
- *Guidance to check:* AATS: tetralogy of Fallot
- <sub>`heart-022`, reviewed by an AI specialist</sub>

**🔺 Bring a baby between heart operations to hospital for low oxygen or poor weight gain?**

- *When:* Monitor
- *Options:* Emergency admission / Same-day clinic with echo / Phone recheck today
- *It depends on:* home oxygen reading, weight trend, feeding, breathing effort, fever, shunt type
- *AI today:* Early research
- *Guidance to check:* AHA: interstage care of single ventricle; AAP: congenital heart disease
- <sub>`heart-023`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Coronary artery surgery</b> (3)</summary>

**🔺 Choose bypass surgery or stents for left main or three-vessel disease?**

- *When:* Choose treatment
- *Options:* Bypass surgery / Stents / Drug therapy alone / Hybrid procedure
- *It depends on:* coronary complexity score, diabetes, heart pumping function, surgical risk, ability to take two antiplatelets, patient goals
- *AI today:* Validated tools
- *Guidance to check:* ACC/AHA: coronary revascularization
- <sub>`heart-024`, reviewed by an AI specialist</sub>

**🔺 Repair a rupture of the heart wall between the ventricles now, or support and wait?**

- *When:* Choose treatment
- *Options:* Emergency surgery / Mechanical support then delayed surgery / Catheter closure / Comfort care
- *It depends on:* shock severity, days since heart attack, defect site and size, organ function, support devices available, frailty
- *AI today:* Early research
- *Guidance to check:* ACC/AHA: acute coronary syndromes; AHA: mechanical complications of infarction
- <sub>`heart-025`, reviewed by an AI specialist</sub>

**🔺 Operate soon or wait after a recent clopidogrel or ticagrelor dose?**

- *When:* Dose and deliver
- *Options:* Wait for drug washout / Shorten wait using platelet testing / Operate urgently
- *It depends on:* last dose time, ongoing ischemia, left main disease, platelet function test, bleeding history, heart function
- *AI today:* Early research
- *Guidance to check:* ACC/AHA: coronary revascularization; STS: antiplatelet drugs and cardiac surgery
- *Also faced in:* [Anesthesia and pain](anesthesia-and-pain.md)
- <sub>`heart-026`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Discharge after heart surgery</b> (2)</summary>

**🔺 Bring back a patient with new breathlessness or weight gain a week after heart surgery?**

- *When:* Triage
- *Options:* Emergency department now / Same-day clinic with echo and chest X-ray / Phone advice with next-day review
- *It depends on:* oxygen saturation and breathing rate, chest pain or fainting, heart rhythm and blood pressure, temperature and wound drainage, weight change and days since surgery, anticoagulant use
- *AI today:* Early research
- *Guidance to check:* STS and ERAS Cardiac Society: perioperative care in cardiac surgery; Local policy
- <sub>`heart-027`, reviewed by an AI specialist</sub>

**🟡 Send a patient home on day 4 or 5 after heart surgery, or keep them longer?**

- *When:* Hand over and follow up
- *Options:* Home with early clinic visit / Stay another day / Discharge to a rehabilitation facility
- *It depends on:* heart rhythm, oxygen need, walking ability, kidney function trend, wound appearance, help at home
- *AI today:* Validated tools
- *Guidance to check:* STS: perioperative care in cardiac surgery
- <sub>`heart-059`, draft</sub>

</details>

<details>
<summary><b>Esophageal cancer</b> (3)</summary>

**🔺 Operate or watch closely when esophageal cancer disappears after chemoradiation?**

- *When:* Choose treatment
- *Options:* Planned esophagectomy / Active surveillance with surgery if it returns
- *It depends on:* biopsy and ultrasound findings, PET result, cell type, fitness for surgery, access to repeat endoscopy, patient preference
- *AI today:* Early research
- *Guidance to check:* NCCN: esophageal cancer
- <sub>`heart-028`, reviewed by an AI specialist</sub>

**🔺 Remove an early esophageal cancer through the endoscope, or by esophagectomy?**

- *When:* Choose treatment
- *Options:* Endoscopic removal plus ablation / Esophagectomy / Chemoradiation
- *It depends on:* invasion depth, lymph vessel invasion, tumor grade, lesion size, margin after endoscopic removal, surgical fitness
- *AI today:* Early research
- *Guidance to check:* NCCN: esophageal cancer; AGA: Barrett's esophagus with early cancer
- <sub>`heart-060`, draft</sub>

**🔺 Reoperate, stent or drain a leaking join after esophagectomy?**

- *When:* Monitor
- *Options:* Endoscopic vacuum or stent plus drainage / Reoperation / Drainage with antibiotics alone / Remove conduit and divert
- *It depends on:* sepsis, leak size, conduit blood supply, contained or free leak, days since surgery, neck or chest join
- *AI today:* Early research
- *Guidance to check:* Local policy
- <sub>`heart-061`, draft</sub>

</details>

<details>
<summary><b>Esophageal perforation</b> (1)</summary>

**🔺 Repair, stent or watch an esophageal perforation?**

- *When:* Choose treatment
- *Options:* Emergency surgical repair / Stent plus drainage / Vacuum therapy / Close watch with antibiotics
- *It depends on:* hours since injury, contained or free leak, sepsis, cancer or stricture, site, CT findings
- *AI today:* Validated tools
- *Guidance to check:* AGA: endoscopic management of perforations
- <sub>`heart-029`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Heart and lung transplant</b> (5)</summary>

**🔺 List this heart failure patient for transplant now?**

- *When:* Choose treatment
- *Options:* List now / Treat barriers then reassess / Durable pump instead / Do not list, focus on symptom care
- *It depends on:* exercise capacity, lung vessel resistance, kidney function, cancer history, body weight, adherence and support
- *AI today:* Validated tools
- *Guidance to check:* ISHLT: heart transplant candidate selection; OPTN: heart allocation
- <sub>`heart-030`, reviewed by an AI specialist</sub>

**🔺 Accept this donor heart or decline and wait?**

- *When:* Choose treatment
- *Options:* Accept / Decline / Accept with machine perfusion / Get coronary angiogram first
- *It depends on:* donor age, echo function, expected cold time, circulatory or brain death donor, size match, recipient urgency
- *AI today:* Validated tools
- *Guidance to check:* ISHLT: donor heart selection; OPTN: heart allocation
- <sub>`heart-031`, reviewed by an AI specialist</sub>

**🔺 Accept this donor lung, test it on a perfusion machine first, or decline?**

- *When:* Choose treatment
- *Options:* Accept / Assess on machine perfusion / Decline
- *It depends on:* oxygen level on full oxygen, chest imaging, smoking history, donor age, circulatory death donor, recipient urgency
- *AI today:* Early research
- *Guidance to check:* OPTN: lung allocation
- <sub>`heart-032`, reviewed by an AI specialist</sub>

**🔺 Permit restoring blood flow inside the body after circulatory death to recover the heart?**

- *When:* Dose and deliver
- *Options:* Direct recovery with machine perfusion / Regional perfusion under protocol / Do not recover the heart
- *It depends on:* state law, hospital policy, family consent, time after death, brain flow exclusion, alternative recovery method
- *AI today:* Human judgment
- *Guidance to check:* OPTN: donation after circulatory death; ACP: normothermic regional perfusion
- <sub>`heart-033`, reviewed by an AI specialist</sub>

**🟡 Does a changed blood test mean rejection that needs biopsy in a stable heart recipient?**

- *When:* Monitor
- *Options:* Repeat test / Heart biopsy / Adjust drugs / Treat for rejection now
- *It depends on:* donor-derived DNA level, gene expression score, time since transplant, echo change, antibodies, drug levels
- *AI today:* Validated tools
- *Guidance to check:* ISHLT: care of heart transplant recipients
- <sub>`heart-034`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Infective endocarditis</b> (3)</summary>

**🔺 Operate now or finish antibiotics first in left-sided endocarditis?**

- *When:* Choose treatment
- *Options:* Surgery within days / Finish antibiotics then reassess / Emergency surgery / Antibiotics alone
- *It depends on:* heart failure, abscess or heart block, organism, vegetation size and mobility, embolic events, prosthetic valve
- *AI today:* Early research
- *Guidance to check:* AATS: surgery for endocarditis; ACC/AHA: valvular heart disease
- <sub>`heart-035`, reviewed by an AI specialist</sub>

**🔺 Delay valve surgery after an endocarditis stroke?**

- *When:* Choose treatment
- *Options:* Operate without delay / Wait weeks and rescan / Treat brain aneurysm first
- *It depends on:* infarct size, bleeding on brain imaging, coma, heart failure severity, aneurysm in brain, recurrent emboli
- *AI today:* Early research
- *Guidance to check:* AATS: surgery for endocarditis; AHA: infective endocarditis
- <sub>`heart-036`, reviewed by an AI specialist</sub>

**🔺 Which procedure for tricuspid endocarditis in a person who injects drugs?**

- *When:* Choose treatment
- *Options:* Antibiotics plus addiction care / Suction removal of vegetation / Valve repair / Valve replacement
- *It depends on:* vegetation size, septic lung emboli, valve leak, right heart failure, addiction treatment engagement, prior valve surgery
- *AI today:* Early research
- *Guidance to check:* AATS: endocarditis in people who inject drugs; AHA: endocarditis in people who inject drugs
- <sub>`heart-037`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Leg artery disease</b> (2)</summary>

**🔺 Bypass first or balloon first for a limb-threatening foot wound?**

- *When:* Choose treatment
- *Options:* Vein bypass / Balloon or stent / Hybrid procedure / Primary amputation
- *It depends on:* usable vein, wound and infection grade, artery pattern, surgical risk, life expectancy, kidney failure
- *AI today:* Validated tools
- *Guidance to check:* SVS: chronic limb-threatening ischemia; ACC/AHA: peripheral artery disease
- <sub>`heart-038`, reviewed by an AI specialist</sub>

**🟡 Offer a procedure for leg pain on walking, or continue exercise and drug therapy?**

- *When:* Choose treatment
- *Options:* Supervised exercise and drugs / Balloon or stent / Bypass surgery
- *It depends on:* walking distance, job and lifestyle limits, response to supervised exercise, artery segment involved, smoking, diabetes
- *AI today:* Early research
- *Guidance to check:* ACC/AHA: peripheral artery disease; SVS: claudication
- *Also faced in:* [Cardiology](cardiology.md)
- <sub>`heart-062`, draft</sub>

</details>

<details>
<summary><b>Leg vein disease</b> (3)</summary>

**🟡 Treat a leaking surface vein early in someone with an open leg ulcer?**

- *When:* Choose treatment
- *Options:* Compression plus early vein ablation / Compression alone / Treat arteries first
- *It depends on:* ulcer duration, vein reflux on ultrasound, deep vein blockage, foot artery pressure, compression tolerance, mobility
- *AI today:* Early research
- *Guidance to check:* SVS: varicose veins; American Venous Forum: venous leg ulcers
- <sub>`heart-039`, reviewed by an AI specialist</sub>

**🟡 Ablate symptomatic varicose veins now, or try compression stockings first?**

- *When:* Choose treatment
- *Options:* Vein ablation / Compression stockings / Ablation plus removal of branch veins / Foam injection
- *It depends on:* symptoms, reflux on ultrasound, vein diameter, skin changes, deep vein blockage, patient preference
- *AI today:* Early research
- *Guidance to check:* SVS: varicose veins
- <sub>`heart-063`, draft</sub>

**🟡 Remove a new pelvic and thigh vein clot by catheter, or give an anticoagulant alone?**

- *When:* Choose treatment
- *Options:* Anticoagulant alone / Catheter clot removal plus anticoagulant / Open surgical clot removal
- *It depends on:* clot extent, days of symptoms, threat to the limb, bleeding risk, life expectancy, mobility before the clot
- *AI today:* Early research
- *Guidance to check:* ASH: venous thromboembolism treatment; SVS: early clot removal for deep vein thrombosis
- <sub>`heart-064`, draft</sub>

</details>

<details>
<summary><b>Limb artery injury</b> (1)</summary>

**🔺 Repair with vein, a synthetic or engineered graft, or a temporary shunt after limb trauma?**

- *When:* Choose treatment
- *Options:* Vein graft / Temporary shunt / Synthetic or engineered graft / Primary amputation
- *It depends on:* ischemia time, wound contamination, usable vein, other life threats, nerve and bone damage, artery size
- *AI today:* Early research
- *Guidance to check:* EAST: extremity vascular trauma; FDA: Symvess label
- *Also faced in:* [General surgery and trauma](general-surgery-and-trauma.md)
- <sub>`heart-040`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Lung cancer surgery</b> (2)</summary>

**🔺 Can this patient with poor lung function survive removal of a lobe?**

- *When:* Judge risk and stage
- *Options:* Lobe removal / Smaller resection / Focused radiation / Rehabilitation then retest
- *It depends on:* predicted remaining lung function, exercise oxygen uptake, stair climb, heart disease, frailty, tumor site
- *AI today:* Validated tools
- *Guidance to check:* ACCP: evaluation before lung resection
- *Also faced in:* [Anesthesia and pain](anesthesia-and-pain.md)
- <sub>`heart-041`, reviewed by an AI specialist</sub>

**🔺 Remove a segment or the whole lobe for a small peripheral lung cancer?**

- *When:* Choose treatment
- *Options:* Segment removal / Lobe removal / Wedge removal / Focused radiation
- *It depends on:* tumor size, solid part, margin achievable, node status, lung reserve, second cancers
- *AI today:* Early research
- *Guidance to check:* NCCN: non-small cell lung cancer; AATS: early-stage lung cancer
- <sub>`heart-042`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Mechanical heart support</b> (4)</summary>

**🔺 Which temporary pump for shock after a heart attack or failure to leave bypass?**

- *When:* Choose treatment
- *Options:* Microaxial pump / Balloon pump / Veno-arterial life support / Drugs only
- *It depends on:* shock stage, left or right failure, oxygen level, leg artery size, aortic regurgitation, brain status
- *AI today:* Validated tools
- *Guidance to check:* ACC/AHA: acute coronary syndromes; STS: post-cardiotomy life support
- <sub>`heart-043`, reviewed by an AI specialist</sub>

**🔺 Remove temporary heart support, keep going, or move to a long-term solution?**

- *When:* Monitor
- *Options:* Trial of removal / Continue support / Upgrade to durable pump or transplant / Withdraw support
- *It depends on:* pulse pressure, echo at low flow, inotrope dose, organ function, neurologic state, transplant eligibility
- *AI today:* Early research
- *Guidance to check:* ELSO: adult cardiac support; ISHLT: mechanical circulatory support
- <sub>`heart-044`, reviewed by an AI specialist</sub>

**🔺 Restart or drop antithrombotic drugs after gut bleeding on a heart pump?**

- *When:* Monitor
- *Options:* Resume warfarin without aspirin / Lower INR goal / Resume all drugs / Hold longer
- *It depends on:* pump model, bleeding source, INR at bleed, prior stroke or pump clot, repeat bleeds, other reason for aspirin
- *AI today:* Early research
- *Guidance to check:* ISHLT: mechanical circulatory support; FDA: HeartMate 3 labeling
- <sub>`heart-045`, reviewed by an AI specialist</sub>

**🔺 Turn off the heart pump at the patient's or family's request?**

- *When:* Hand over and follow up
- *Options:* Turn off with comfort care / Time-limited trial of continued support / Ethics and palliative review first
- *It depends on:* decision capacity, advance directive, prognosis, reversible problems, family views, symptom plan
- *AI today:* Human judgment
- *Guidance to check:* ISHLT: mechanical circulatory support; AHA: palliative care in cardiovascular disease
- <sub>`heart-046`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Mediastinal mass</b> (1)</summary>

**🟡 Biopsy an anterior chest mass before removing it?**

- *When:* Choose tests
- *Options:* Remove without biopsy / Needle biopsy / Surgical biopsy / Tumor markers first
- *It depends on:* age, tumor markers, CT invasion, myasthenia symptoms, lymph nodes elsewhere, airway compression lying flat
- *AI today:* Early research
- *Guidance to check:* NCCN: thymomas and thymic carcinomas; ACR: mediastinal mass imaging
- <sub>`heart-047`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Mitral valve disease</b> (1)</summary>

**🔺 Which mitral procedure fits severe leakage in a patient too frail for surgery?**

- *When:* Choose treatment
- *Options:* Clip repair / Catheter valve replacement / Drug therapy only / Reconsider surgery
- *It depends on:* primary or secondary cause, leaflet anatomy, symptoms on best drugs, ventricle size, valve area, life expectancy
- *AI today:* Early research
- *Guidance to check:* ACC/AHA: valvular heart disease; FDA: SAPIEN M3 labeling
- <sub>`heart-048`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Myasthenia gravis</b> (2)</summary>

**🔺 Remove the thymus in myasthenia gravis when no thymoma is seen?**

- *When:* Choose treatment
- *Options:* Thymectomy plus drugs / Drugs alone / Reassess after a drug trial
- *It depends on:* antibody type, age, generalized or eye-only weakness, years since onset, steroid dose, fitness for surgery
- *AI today:* Early research
- *Guidance to check:* AAN: thymectomy for myasthenia gravis; Myasthenia Gravis Foundation of America: myasthenia gravis management
- <sub>`heart-065`, draft</sub>

**🔺 Go ahead with thymectomy now, or first treat swallowing or breathing weakness?**

- *When:* Dose and deliver
- *Options:* Operate as planned / Immune globulin or plasma exchange first / Postpone until weakness is controlled
- *It depends on:* swallowing and speech weakness, vital capacity, steroid dose, recent crisis, thymoma present, urgency of surgery
- *AI today:* Early research
- *Guidance to check:* Myasthenia Gravis Foundation of America: myasthenia gravis management
- <sub>`heart-066`, draft</sub>

</details>

<details>
<summary><b>Pediatric heart transplant</b> (2)</summary>

**🔺 Implant a heart pump in a child failing drug infusions while waiting for a transplant?**

- *When:* Choose treatment
- *Options:* Implanted continuous-flow pump / External pulsatile pump / Temporary life support / Continue infusions
- *It depends on:* body weight, one or two ventricles, kidney and liver function, ventilator need, expected wait, stroke and bleeding risk
- *AI today:* Early research
- *Guidance to check:* ISHLT: pediatric heart failure; FDA: Berlin Heart EXCOR labeling
- <sub>`heart-049`, reviewed by an AI specialist</sub>

**🔺 List an infant for donor hearts of an incompatible blood group as well as compatible ones?**

- *When:* Choose treatment
- *Options:* List for compatible and incompatible donors / List for compatible donors only / Recheck antibody level then decide
- *It depends on:* age, blood group antibody level, urgency status, expected wait, body size, mechanical support in place
- *AI today:* Early research
- *Guidance to check:* OPTN: pediatric heart allocation; ISHLT: pediatric heart transplantation
- <sub>`heart-067`, draft</sub>

</details>

<details>
<summary><b>Pleural infection</b> (1)</summary>

**🔺 Operate on a loculated pleural infection or try a tube with clot-dissolving drugs?**

- *When:* Choose treatment
- *Options:* Tube plus enzyme therapy / Keyhole surgery / Open peel / Second tube
- *It depends on:* days of illness, loculation, pleural thickening, sepsis, fitness for surgery, child or adult
- *AI today:* Validated tools
- *Guidance to check:* AATS: empyema
- <sub>`heart-050`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Pneumothorax and air leak</b> (2)</summary>

**🔺 Offer surgery after a first or second collapsed lung?**

- *When:* Choose treatment
- *Options:* Observe / Drain only / Keyhole surgery with pleurodesis
- *It depends on:* episode number, underlying lung disease, air leak days, blebs on CT, side, job such as pilot or diver
- *AI today:* Early research
- *Guidance to check:* ACCP: spontaneous pneumothorax
- <sub>`heart-051`, reviewed by an AI specialist</sub>

**🟡 Discharge with a chest drain in place for an air leak after lung surgery?**

- *When:* Hand over and follow up
- *Options:* Home with portable drain valve / Stay with the drain / Pleurodesis or valve treatment before discharge
- *It depends on:* leak size, lung expansion off suction, days since surgery, oxygen need, home support, distance from hospital
- *AI today:* Early research
- *Guidance to check:* Local policy
- <sub>`heart-052`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Thoracic aortic aneurysm</b> (4)</summary>

**🟡 Order gene testing and scan relatives after finding a thoracic aortic aneurysm?**

- *When:* Prevent and screen
- *Options:* Gene panel plus relatives' scans / Scan relatives only / No family testing
- *It depends on:* age at diagnosis, family aneurysm or sudden death, features of a syndrome, dissection history, valve type, relatives willing to test
- *AI today:* Early research
- *Guidance to check:* ACC/AHA: aortic disease
- <sub>`heart-053`, reviewed by an AI specialist</sub>

**🔺 Operate on this ascending aneurysm now or keep scanning?**

- *When:* Judge risk and stage
- *Options:* Repair now / Repeat scan in months / Yearly scan
- *It depends on:* diameter indexed to body size, growth rate, gene variant, family dissection, bicuspid valve, other planned heart surgery
- *AI today:* Validated tools
- *Guidance to check:* ACC/AHA: aortic disease
- *Also faced in:* [Cardiology](cardiology.md)
- <sub>`heart-054`, reviewed by an AI specialist</sub>

**🔺 Place a spinal fluid drain for new leg weakness after aortic repair?**

- *When:* Monitor
- *Options:* Raise blood pressure and drain now / Raise blood pressure alone / Urgent spine MRI first
- *It depends on:* onset time, blood pressure, length of aorta covered, clotting status, hemoglobin, spinal bleeding on scan
- *AI today:* Early research
- *Guidance to check:* ACC/AHA: aortic disease; SVS: thoracic endovascular repair
- <sub>`heart-055`, reviewed by an AI specialist</sub>

**🟡 Allow heavy lifting, sport or manual work after aortic repair or dissection?**

- *When:* Hand over and follow up
- *Options:* Supervised graded exercise / Light activity only / Full return with limits on straining
- *It depends on:* remaining aortic diameter, residual dissection, blood pressure with exercise, genetic diagnosis, time since surgery, job demands
- *AI today:* Early research
- *Guidance to check:* ACC/AHA: aortic disease; AHA/ACC: sports participation
- <sub>`heart-056`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Vascular graft infection</b> (1)</summary>

**🔺 Remove an infected aortic graft or try to save it?**

- *When:* Choose treatment
- *Options:* Remove and rebuild with infection-resistant graft / Drain and keep graft on long antibiotics / Stent graft as a bridge
- *It depends on:* bleeding or gut connection, sepsis, organism, graft location, PET and CT findings, surgical fitness
- *AI today:* Early research
- *Guidance to check:* AHA: vascular graft infections
- <sub>`heart-057`, reviewed by an AI specialist</sub>

</details>

## Shared with other specialties

These decisions come up here too. Each is kept once, on the page of the specialty that usually makes it.

- Choose a mechanical or tissue valve in a middle-aged adult needing valve replacement? ([Cardiology](cardiology.md))
- Choose transcatheter or surgical valve replacement for severe aortic stenosis? ([Cardiology](cardiology.md))
- Implant a long-term heart pump or wait for a transplant in end-stage heart failure? ([Cardiology](cardiology.md))
- Intervene early in severe aortic stenosis with no symptoms? ([Cardiology](cardiology.md))
- When to replace a leaking pulmonary valve after childhood repair of tetralogy of Fallot? ([Cardiology](cardiology.md))
- Advise against pregnancy, or for surgery first, in a woman with Marfan or Loeys-Dietz syndrome? ([Genetics and rare disease](genetics-and-rare-disease.md))
- Give immunotherapy with chemotherapy before resection of stage II or III lung cancer? ([Oncology](oncology.md))
- Start prostaglandin before an echo in a blue or shocked newborn? ([Pediatrics and newborn care](pediatrics-and-newborn-care.md))
