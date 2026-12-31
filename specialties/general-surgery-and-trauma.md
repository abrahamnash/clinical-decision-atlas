# General surgery and trauma

[← Dermatology](dermatology.md) · [All specialties](../README.md#explore-the-37-specialties) · [Orthopedics and sports medicine →](orthopedics-and-sports-medicine.md)

[Who is working on this: hospitals, code and data](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/landscape/specialties/general-surgery-and-trauma.md)

**68 decisions across 27 clinical problems.** Open a problem to see its decisions, in order of care.

🟦 AI acts, clinician audits: 0 · 🟡 AI suggests, clinician confirms: 15 · 🔺 Clinician decides: 53

> Drafted and checked by AI agents. No clinician has reviewed this page. Don't use it for patient care.

<details>
<summary><b>Acute abdominal pain</b> (3)</summary>

**🔺 Go ahead with emergency surgery when the patient cannot consent and no family is found?**

- *When:* Triage
- *Options:* Operate under emergency exception / Keep searching for surrogate while preparing / Limit to life-saving steps
- *It depends on:* Threat to life, decision capacity, known advance directive, surrogate search, time available
- *AI today:* Human judgment
- *Guidance to check:* ACS: informed consent
- <sub>`genera-001`, reviewed by an AI specialist</sub>

**🔺 Read this abdominal CT ahead of the queue for possible free air or bowel obstruction?**

- *When:* Diagnose
- *Options:* Read now and call surgeon / Keep place in queue / Bedside surgical review while waiting
- *It depends on:* Software alert, pain severity, vital signs, prior surgery, queue length, image quality
- *AI today:* Authorized product, such as a2z-Unified-Triage
- *Guidance to check:* ACR: acute nonlocalized abdominal pain
- <sub>`genera-002`, reviewed by an AI specialist</sub>

**🔺 Offer emergency abdominal surgery or comfort-focused care to a very frail older adult?**

- *When:* Choose treatment
- *Options:* Surgery with full support / Surgery with agreed limits / Treatment without surgery / Comfort-focused care
- *It depends on:* Predicted risk of death, frailty before illness, dementia, patient's stated goals, cause of sepsis, acceptable outcomes
- *AI today:* Validated tools
- *Guidance to check:* ACS: geriatric surgery; ACS: surgical risk calculator
- <sub>`genera-003`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Anal abscess</b> (1)</summary>

**🔺 Drain an anal abscess at the bedside, or take the patient to the operating room?**

- *When:* Choose treatment
- *Options:* Bedside drainage / Exam and drainage under anesthesia / CT or MRI first for a deep abscess
- *It depends on:* Size and depth, fever or sepsis, diabetes or immune suppression, Crohn disease, spreading skin infection, recurrence
- *AI today:* Early research
- *Guidance to check:* ASCRS: anorectal abscess and fistula
- <sub>`genera-004`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Appendicitis</b> (7)</summary>

**🟡 Scan, observe or discharge an adult with possible appendicitis based on a risk score?**

- *When:* Choose tests
- *Options:* CT with contrast / Ultrasound first / Observe and re-examine / Discharge with next-day recheck
- *It depends on:* Pain migration, right lower tenderness, white cells, C-reactive protein, fever, age and sex
- *AI today:* Validated tools
- *Guidance to check:* ACR: right lower quadrant pain; SAGES: appendicitis
- <sub>`genera-005`, reviewed by an AI specialist</sub>

**🟡 Which next test when ultrasound is unclear for appendicitis in a child?**

- *When:* Choose tests
- *Options:* Repeat exam and ultrasound / MRI / Low-dose CT
- *It depends on:* Clinical risk score, white cells, symptom duration, body size, MRI availability, need for sedation
- *AI today:* Validated tools
- *Guidance to check:* ACR: suspected appendicitis in children
- <sub>`genera-006`, reviewed by an AI specialist</sub>

**🔺 Use MRI or go straight to laparoscopy for suspected appendicitis in pregnancy?**

- *When:* Choose tests
- *Options:* MRI without contrast / Low-dose CT if MRI unavailable / Diagnostic laparoscopy
- *It depends on:* Weeks pregnant, ultrasound result, peritonitis, fever, MRI availability, fetal status
- *AI today:* Early research
- *Guidance to check:* ACR: right lower quadrant pain; SAGES: laparoscopy in pregnancy
- <sub>`genera-007`, reviewed by an AI specialist</sub>

**🔺 Operate or treat with antibiotics for uncomplicated appendicitis?**

- *When:* Choose treatment
- *Options:* Laparoscopic appendectomy / Antibiotics with rescue surgery
- *It depends on:* Appendix stone, appendix width, symptom duration, age over 40, pregnancy or immune suppression, patient preference
- *AI today:* Early research
- *Guidance to check:* SAGES: appendicitis; SIS: intra-abdominal infection
- <sub>`genera-008`, reviewed by an AI specialist</sub>

**🔺 Take uncomplicated appendicitis to the operating room tonight or in the morning?**

- *When:* Choose treatment
- *Options:* Next available daytime list with antibiotics / Operate tonight
- *It depends on:* Hours of symptoms, appendix stone, sepsis signs, pregnancy or older age, staffing, other emergencies
- *AI today:* Early research
- *Guidance to check:* SAGES: appendicitis
- <sub>`genera-009`, reviewed by an AI specialist</sub>

**🔺 Operate now or treat with antibiotics first when a child's perforated appendix has formed an abscess?**

- *When:* Choose treatment
- *Options:* Antibiotics plus drainage / Early appendectomy / Antibiotics alone
- *It depends on:* Abscess size, days of symptoms, sepsis, bowel obstruction, appendix stone, drainage access
- *AI today:* Early research
- *Guidance to check:* APSA: appendicitis; SIS: pediatric intra-abdominal infection
- <sub>`genera-010`, reviewed by an AI specialist</sub>

**🟡 Stop antibiotics or continue after surgery for a perforated appendix?**

- *When:* Monitor
- *Options:* Stop after a short course / Switch to tablets / Continue and scan for abscess
- *It depends on:* Source fully controlled, temperature, eating, white cells, days given, immune suppression
- *AI today:* Early research
- *Guidance to check:* SIS: intra-abdominal infection
- <sub>`genera-011`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Bleeding after trauma</b> (6)</summary>

**🔺 Give whole blood or separate blood components to an adult in shock from injury?**

- *When:* Choose treatment
- *Options:* Low-titer group O whole blood / Balanced red cells, plasma and platelets / Freeze-dried plasma when no other plasma is available
- *It depends on:* Shock severity, whole blood in stock, childbearing potential and Rh type, expected transfusion need, transport time
- *AI today:* Early research
- *Guidance to check:* ACS: transfusion in trauma; EAST: whole blood resuscitation
- <sub>`genera-012`, reviewed by an AI specialist</sub>

**🔺 Give tranexamic acid to this injured patient?**

- *When:* Choose treatment
- *Options:* Give now / Do not give / Give only if clotting tests show clot breakdown
- *It depends on:* Time since injury, blood pressure and pulse, suspected internal bleeding, head injury severity, recent clot
- *AI today:* Early research
- *Guidance to check:* ACS: transfusion in trauma
- <sub>`genera-013`, reviewed by an AI specialist</sub>

**🔺 Reverse an anticoagulant now, before clotting tests return, in an injured patient?**

- *When:* Choose treatment
- *Options:* Prothrombin complex concentrate / Vitamin K plus prothrombin complex concentrate / Idarucizumab for dabigatran / Hold drug and observe
- *It depends on:* Drug and last dose time, bleeding site, head CT result, kidney function, clot risk, blood pressure
- *AI today:* Early research
- *Guidance to check:* ACS: transfusion in trauma; ACC: bleeding on oral anticoagulants
- <sub>`genera-014`, reviewed by an AI specialist</sub>

**🔺 Open the chest in the emergency department after cardiac arrest from injury?**

- *When:* Choose treatment
- *Options:* Resuscitative thoracotomy / Decompress both sides of chest and continue resuscitation / Stop resuscitation
- *It depends on:* Penetrating or blunt mechanism, signs of life, minutes of chest compressions, heart motion on ultrasound, surgeon availability
- *AI today:* Early research
- *Guidance to check:* EAST: emergency department thoracotomy; WTA: resuscitative thoracotomy
- <sub>`genera-015`, reviewed by an AI specialist</sub>

**🔺 Stop at damage control surgery and pack, or finish the repairs in one operation?**

- *When:* Dose and deliver
- *Options:* Pack, control leaks and return later / Finish all repairs now / Pack then embolize
- *It depends on:* Temperature, acidosis and lactate, clotting, blood units given, contamination, number of injuries
- *AI today:* Early research
- *Guidance to check:* EAST: damage control resuscitation; EAST: open abdomen
- <sub>`genera-016`, reviewed by an AI specialist</sub>

**🔺 Start clot-preventing heparin when an injured patient also has brain or spleen bleeding?**

- *When:* Monitor
- *Options:* Start low molecular weight heparin now / Compression devices and reassess daily / Delay heparin until a repeat head CT is stable
- *It depends on:* Stability of repeat head CT, hours since injury, organ injury grade, hemoglobin trend, planned surgery, clot risk
- *AI today:* Validated tools
- *Guidance to check:* ACS: venous thromboembolism in trauma; WTA: venous thromboembolism prophylaxis
- <sub>`genera-017`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Blunt abdominal injury</b> (3)</summary>

**🔺 Does free fluid on CT without organ injury mean a torn bowel that needs exploring?**

- *When:* Diagnose
- *Options:* Serial exams and repeat CT / Diagnostic laparoscopy / Laparotomy now
- *It depends on:* Fluid amount, seat belt sign, mesenteric changes, tenderness, white cell trend, ability to examine
- *AI today:* Validated tools
- *Guidance to check:* EAST: blunt abdominal trauma; WTA: blunt bowel injury
- <sub>`genera-018`, reviewed by an AI specialist</sub>

**🔺 Observe, embolize or remove the spleen after blunt spleen injury in an adult?**

- *When:* Choose treatment
- *Options:* Observe in monitored bed / Embolize splenic artery / Splenectomy
- *It depends on:* Blood pressure response, injury grade, contrast leak on CT, age, brain injury, interventional radiology access
- *AI today:* Validated tools
- *Guidance to check:* EAST: blunt splenic injury; WTA: blunt splenic trauma
- *Also faced in:* [Radiology](radiology.md)
- <sub>`genera-019`, reviewed by an AI specialist</sub>

**🔺 Intervene when a child with a liver or spleen injury keeps needing blood?**

- *When:* Monitor
- *Options:* Continue monitored care without surgery / Embolize / Operate
- *It depends on:* Transfused volume by weight, pulse and blood pressure, contrast leak, hemoglobin trend, other injuries
- *AI today:* Validated tools
- *Guidance to check:* APSA: blunt liver and spleen injury
- <sub>`genera-020`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Bowel emergencies in children</b> (4)</summary>

**🔺 Get an urgent contrast study or go straight to surgery for green vomiting in a newborn?**

- *When:* Choose tests
- *Options:* Upper bowel contrast study now / Surgery now / Contrast enema first when low blockage is likely
- *It depends on:* Belly distension or tenderness, blood in stool, shock, X-ray gas pattern, age in days
- *AI today:* Early research
- *Guidance to check:* ACR: vomiting in infants
- *Also faced in:* [Radiology](radiology.md)
- <sub>`genera-021`, reviewed by an AI specialist</sub>

**🔺 Repeat the enema or operate when the first enema fails to undo an intussusception?**

- *When:* Choose treatment
- *Options:* Delayed repeat enema / Laparoscopic or open reduction / Transfer to pediatric surgical center
- *It depends on:* Peritonitis, stability after first try, partial movement of bowel, hours of symptoms, suspected lead point
- *AI today:* Early research
- *Guidance to check:* APSA: intussusception
- <sub>`genera-022`, reviewed by an AI specialist</sub>

**🔺 Place a drain or open the abdomen for perforated bowel in a very preterm baby?**

- *When:* Choose treatment
- *Options:* Bedside drain / Laparotomy / Drain then laparotomy if no better
- *It depends on:* Birth weight, likely necrotizing enterocolitis or single perforation, blood pressure support, transfer safety, extent of illness
- *AI today:* Early research
- *Guidance to check:* APSA: necrotizing enterocolitis
- <sub>`genera-023`, reviewed by an AI specialist</sub>

**🔺 Operate today or correct fluids and blood salts first in a baby with pyloric stenosis?**

- *When:* Choose treatment
- *Options:* Correct fluids then operate the next day / Operate today when blood salts are normal / Transfer to a children's surgical center
- *It depends on:* Bicarbonate, chloride, potassium, dehydration signs, urine output, weight
- *AI today:* Early research
- *Guidance to check:* APSA: pyloric stenosis
- <sub>`genera-057`, draft</sub>

</details>

<details>
<summary><b>Bowel obstruction</b> (3)</summary>

**🔺 Go to diagnostic laparoscopy when CT is unclear for belly pain after gastric bypass?**

- *When:* Choose tests
- *Options:* Laparoscopy now / Admit with repeat exam and imaging / Upper endoscopy for ulcer
- *It depends on:* Time since bypass, weight lost, pain after meals, twisted mesentery on CT, pregnancy, lactate
- *AI today:* Early research
- *Guidance to check:* ASMBS: small bowel obstruction after gastric bypass
- <sub>`genera-024`, reviewed by an AI specialist</sub>

**🔺 Operate now or try tube drainage and a contrast challenge for small bowel obstruction?**

- *When:* Choose treatment
- *Options:* Stomach tube plus contrast challenge / Surgery now / Stomach tube and repeat exams
- *It depends on:* Peritonitis, lactate, closed loop or poor bowel enhancement on CT, prior surgery, hernia, white cells
- *AI today:* Validated tools
- *Guidance to check:* EAST: small bowel obstruction
- <sub>`genera-025`, reviewed by an AI specialist</sub>

**🔺 Untwist a sigmoid volvulus by scope then resect this admission, or operate at once?**

- *When:* Choose treatment
- *Options:* Scope untwisting then resection this admission / Emergency resection / Scope untwisting alone when unfit for surgery
- *It depends on:* Peritonitis, lactate, bowel lining seen on scope, CT signs of dead bowel, frailty, prior episodes
- *AI today:* Early research
- *Guidance to check:* ASCRS: colonic volvulus
- <sub>`genera-058`, draft</sub>

</details>

<details>
<summary><b>Breast cancer surgery</b> (2)</summary>

**🟡 Leave out sentinel node biopsy in early breast cancer with normal armpit ultrasound?**

- *When:* Judge risk and stage
- *Options:* Sentinel node biopsy / No armpit surgery / Needle biopsy of suspicious node first
- *It depends on:* Age and menopause, tumor size and grade, receptor status, planned radiation, effect on drug choice
- *AI today:* Early research
- *Guidance to check:* ASCO: sentinel node biopsy in early breast cancer
- <sub>`genera-026`, reviewed by an AI specialist</sub>

**🟡 Does this lumpectomy edge contain cancer, so more tissue should come out now?**

- *When:* Dose and deliver
- *Options:* Take a directed extra shave / Close and wait for pathology / Take shaves from all sides
- *It depends on:* Specimen imaging, tumor type, ductal carcinoma in situ, distance to edge, breast size, prior drug treatment
- *AI today:* Authorized product, such as Claire OCT System
- *Guidance to check:* American Society of Breast Surgeons: lumpectomy margins
- <sub>`genera-027`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Chest injury</b> (3)</summary>

**🔺 Admit an older adult with several rib fractures to ICU, a ward or send home?**

- *When:* Judge risk and stage
- *Options:* Ward with pain control / ICU or step-down unit / Home with early review
- *It depends on:* Number of ribs broken, age, oxygen level, breathing volume or cough strength, lung disease, anticoagulant use
- *AI today:* Validated tools
- *Guidance to check:* ACS: chest wall injuries; WTA: rib fractures
- *Also faced in:* [Emergency medicine](emergency-medicine.md)
- <sub>`genera-028`, reviewed by an AI specialist</sub>

**🔺 Fix broken ribs surgically or continue pain control and breathing support?**

- *When:* Choose treatment
- *Options:* Pain control without surgery / Surgical fixation within days / Fixation if ventilator weaning fails
- *It depends on:* Flail segment, displacement, ventilator need, pain despite nerve block, lung bruising, age
- *AI today:* Early research
- *Guidance to check:* EAST: rib fracture fixation; ACS: chest wall injuries
- <sub>`genera-029`, reviewed by an AI specialist</sub>

**🔺 Place a chest tube or watch a small pneumothorax or hemothorax seen only on CT?**

- *When:* Choose treatment
- *Options:* Watch with repeat chest X-ray / Small-bore chest drain / Large-bore chest tube
- *It depends on:* Size on CT, breathing effort and oxygen level, planned ventilator or air transport, blood in the chest, number of rib fractures, ability to recheck
- *AI today:* Validated tools
- *Guidance to check:* EAST: pneumothorax and hemothorax; ACS: chest wall injuries
- <sub>`genera-059`, draft</sub>

</details>

<details>
<summary><b>Colon and rectal cancer</b> (3)</summary>

**🔺 Resect, stent or divert an obstructing left colon cancer that may be curable?**

- *When:* Choose treatment
- *Options:* Resect now with or without joining the bowel / Stent as a bridge to planned surgery / Diverting stoma then staged resection
- *It depends on:* Cecal width and tenderness, perforation signs, spread on CT, tumor site and length, frailty, endoscopist with stent skill
- *AI today:* Early research
- *Guidance to check:* ASCRS: colon cancer
- <sub>`genera-060`, draft</sub>

**🔺 Offer watch and wait instead of removing the rectum after a complete clinical response?**

- *When:* Choose treatment
- *Options:* Watch and wait with close surveillance / Rectal removal / Local removal of the scar
- *It depends on:* Scope and finger exam findings, MRI response, starting tumor stage, ability to attend close surveillance, distance from anal muscle, patient preference
- *AI today:* Early research
- *Guidance to check:* ASCRS: rectal cancer; NCCN: rectal cancer
- *Also faced in:* [Oncology](oncology.md)
- <sub>`genera-061`, draft</sub>

**🔺 Add a temporary diverting stoma to a low rectal join?**

- *When:* Dose and deliver
- *Options:* Diverting loop ileostomy / No stoma with close watching / End colostomy without a join
- *It depends on:* Height of join above the anus, prior radiation, air leak test, blood supply check, steroids or malnutrition, male sex and narrow pelvis
- *AI today:* Early research
- *Guidance to check:* ASCRS: rectal cancer
- <sub>`genera-062`, draft</sub>

</details>

<details>
<summary><b>Diverticulitis</b> (3)</summary>

**🟡 Give antibiotics or manage without them for uncomplicated diverticulitis?**

- *When:* Choose treatment
- *Options:* No antibiotics with early review / Oral antibiotics at home / Admit for intravenous antibiotics
- *It depends on:* Immune suppression, fever or sepsis signs, CT findings, vomiting, comorbidity, C-reactive protein
- *AI today:* Early research
- *Guidance to check:* SAGES: diverticulitis; ACG: colonic diverticulitis
- <sub>`genera-030`, reviewed by an AI specialist</sub>

**🔺 Offer planned colon removal after recovery from diverticulitis?**

- *When:* Choose treatment
- *Options:* Watch without surgery / Elective resection / Manage symptoms and review
- *It depends on:* Abscess, fistula or narrowing, number and severity of attacks, ongoing symptoms, immune suppression, patient preference
- *AI today:* Early research
- *Guidance to check:* ASCRS: left-sided diverticulitis; SAGES: diverticulitis
- <sub>`genera-031`, reviewed by an AI specialist</sub>

**🔺 Rejoin the bowel or make an end stoma after resecting perforated diverticulitis?**

- *When:* Dose and deliver
- *Options:* Rejoin with temporary diverting stoma / End stoma / Damage control and second look
- *It depends on:* Blood pressure and vasopressors, stool contamination, immune suppression, nutrition, surgeon experience, frailty
- *AI today:* Early research
- *Guidance to check:* ASCRS: left-sided diverticulitis
- <sub>`genera-032`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Gallbladder disease</b> (5)</summary>

**🟡 Clear the bile duct before gallbladder removal, or image the duct during the operation?**

- *When:* Choose tests
- *Options:* Gallbladder removal with duct imaging during surgery / MRI of the bile ducts first / Endoscopic duct clearance first
- *It depends on:* Bilirubin level, duct width on ultrasound, stone seen in duct, cholangitis, liver enzyme trend, pancreatitis
- *AI today:* Validated tools
- *Guidance to check:* ASGE: suspected bile duct stones; SAGES: bile duct stones
- <sub>`genera-063`, draft</sub>

**🔺 Remove the gallbladder this admission or drain it in a high-risk adult with acute cholecystitis?**

- *When:* Choose treatment
- *Options:* Early laparoscopic removal / Drainage through skin or endoscope / Antibiotics then delayed surgery
- *It depends on:* Organ failure, frailty, days of symptoms, anticoagulant use, sepsis, expected survival
- *AI today:* Validated tools
- *Guidance to check:* SAGES: laparoscopic biliary surgery
- <sub>`genera-033`, reviewed by an AI specialist</sub>

**🔺 Remove the gallbladder this admission or weeks later after gallstone pancreatitis?**

- *When:* Choose treatment
- *Options:* Remove before discharge after a mild attack / Delay until collections settle after a severe attack / Endoscopic duct opening when unfit for surgery
- *It depends on:* Pancreatitis severity, organ failure, fluid collections on CT, bilirubin trend, pain gone and eating, fitness for anesthesia
- *AI today:* Early research
- *Guidance to check:* ACG: acute pancreatitis; SAGES: laparoscopic biliary surgery
- *Also faced in:* [Gastroenterology and liver](gastroenterology-and-liver.md)
- <sub>`genera-034`, reviewed by an AI specialist</sub>

**🔺 Cut the cystic duct now or bail out when the safe view is not fully seen?**

- *When:* Dose and deliver
- *Options:* Continue dissection with bile duct imaging / Partial gallbladder removal / Convert to open / Drain and stop
- *It depends on:* Two structures only, cleared triangle, gallbladder lifted off liver bed, inflammation, bleeding, second surgeon available
- *AI today:* Early research
- *Guidance to check:* SAGES: safe cholecystectomy
- <sub>`genera-035`, reviewed by an AI specialist</sub>

**🔺 Repair a bile duct injury locally or refer to a liver and bile duct surgeon?**

- *When:* Monitor
- *Options:* Drain and refer / Endoscopic stent / Repair now with experienced surgeon
- *It depends on:* Injury level, time since surgery, sepsis or bile leak, artery injury, local expertise
- *AI today:* Early research
- *Guidance to check:* SAGES: bile duct injury after cholecystectomy
- <sub>`genera-036`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Going home after surgery</b> (3)</summary>

**🟡 Discharge early after colon surgery or keep another night?**

- *When:* Hand over and follow up
- *Options:* Home with next-day call / Stay another night / Home with remote monitoring
- *It depends on:* Eating and drinking, pain on tablets, walking, C-reactive protein, vital signs, home support
- *AI today:* Early research
- *Guidance to check:* ASCRS: enhanced recovery after colorectal surgery
- <sub>`genera-037`, reviewed by an AI specialist</sub>

**🟡 Send the patient home with an opioid or non-opioid pain relief only?**

- *When:* Hand over and follow up
- *Options:* Non-opioid tablets only / Small opioid supply plus non-opioids / Suzetrigine plus non-opioids
- *It depends on:* Opioid use in last day in hospital, procedure, prior opioid use or addiction, sleep apnea, kidney function, drug interactions
- *AI today:* Early research
- *Guidance to check:* CDC: opioid prescribing for pain; FDA: Journavx label
- *Also faced in:* [Anesthesia and pain](anesthesia-and-pain.md), [Emergency medicine](emergency-medicine.md), [Medication safety and care transitions](medication-safety-and-care-transitions.md)
- <sub>`genera-038`, reviewed by an AI specialist</sub>

**🟡 Continue clot-preventing injections for four weeks after abdominal cancer surgery?**

- *When:* Hand over and follow up
- *Options:* Stop at discharge / Continue low molecular weight heparin for four weeks / Switch to an oral anticoagulant for four weeks
- *It depends on:* Cancer operation, clot risk score, prior clot, bleeding risk, kidney function, mobility
- *AI today:* Validated tools
- *Guidance to check:* ASCO: venous thromboembolism in cancer; ASCRS: venous thromboembolism prevention
- <sub>`genera-064`, draft</sub>

</details>

<details>
<summary><b>Hernia</b> (3)</summary>

**🔺 Push back a stuck groin hernia at the bedside or go straight to surgery?**

- *When:* Triage
- *Options:* Surgery now / Gentle reduction then surgery this admission / CT before deciding
- *It depends on:* Hours stuck, skin redness, bowel obstruction, fever or raised lactate, pain severity, femoral location
- *AI today:* Early research
- *Guidance to check:* Local policy
- <sub>`genera-039`, reviewed by an AI specialist</sub>

**🔺 Repair a belly wall hernia now or improve weight, smoking and diabetes first?**

- *When:* Choose treatment
- *Options:* Delay for risk reduction / Repair now / Watch without surgery
- *It depends on:* Body mass index, smoking, A1c, hernia width, skin condition, obstruction symptoms
- *AI today:* Early research
- *Guidance to check:* SAGES: laparoscopic ventral hernia repair
- <sub>`genera-040`, reviewed by an AI specialist</sub>

**🔺 Repair a preterm baby's groin hernia before leaving the neonatal unit or after going home?**

- *When:* Choose treatment
- *Options:* Repair after discharge / Repair before discharge / Urgent repair if hernia sticks
- *It depends on:* Age since conception, lung disease, breathing pauses, hernia stuck before, access to emergency care
- *AI today:* Early research
- *Guidance to check:* AAP: inguinal hernia in infants
- <sub>`genera-041`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Major trauma triage</b> (3)</summary>

**🔺 Take this injured patient straight to a trauma center, bypassing the nearest hospital?**

- *When:* Triage
- *Options:* Go straight to trauma center / Nearest emergency department / Call for air transport
- *It depends on:* Vital signs and consciousness, visible serious injuries, mechanism, age over 65 or child, anticoagulant use, travel time
- *AI today:* Validated tools
- *Guidance to check:* ACS: field triage of injured patients
- <sub>`genera-042`, reviewed by an AI specialist</sub>

**🔺 Transfer from a small hospital right away, or scan and operate locally first?**

- *When:* Triage
- *Options:* Transfer now without more scans / Control bleeding locally then transfer / Keep and treat locally
- *It depends on:* Blood pressure response, injuries beyond local skill, local surgeon and blood supply, transport time, airway safety
- *AI today:* Early research
- *Guidance to check:* ACS: interfacility transfer of injured patients
- <sub>`genera-043`, reviewed by an AI specialist</sub>

**🟡 Order whole-body CT or only selected scans for a stable adult after a high-energy crash?**

- *When:* Choose tests
- *Options:* Selected CT scans / Whole-body CT / X-rays and observation
- *It depends on:* Mechanism, consciousness, exam findings, bedside ultrasound, intoxication, age or pregnancy
- *AI today:* Early research
- *Guidance to check:* ACR: major blunt trauma
- <sub>`genera-044`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Neck injury</b> (3)</summary>

**🟡 Clear the neck by exam alone or order a CT after blunt injury?**

- *When:* Choose tests
- *Options:* Clear without imaging / CT of the cervical spine / CT plus MRI
- *It depends on:* Neck midline tenderness, age over 65, limb tingling or weakness, intoxication, distracting injury, mechanism
- *AI today:* Validated tools
- *Guidance to check:* ACR: acute spinal trauma
- *Also faced in:* [Neurosurgery and spine](neurosurgery-and-spine.md)
- <sub>`genera-045`, reviewed by an AI specialist</sub>

**🟡 Add CT angiography of the neck to look for artery injury after blunt trauma?**

- *When:* Choose tests
- *Options:* Add neck CT angiography / No vessel imaging / Repeat angiography within days
- *It depends on:* Cervical spine fracture pattern, facial or skull base fracture, unexplained stroke signs, neck bruise or hanging, high-energy mechanism
- *AI today:* Validated tools
- *Guidance to check:* EAST: blunt cerebrovascular injury; WTA: blunt cerebrovascular injury
- <sub>`genera-046`, reviewed by an AI specialist</sub>

**🟡 Take off the neck collar in an unconscious injured patient when the CT looks normal?**

- *When:* Diagnose
- *Options:* Remove collar on CT alone / Keep collar and get MRI / Keep collar until awake exam
- *It depends on:* CT quality, limb movement before sedation, mechanism, expected time to waking, degenerative spine disease
- *AI today:* Early research
- *Guidance to check:* EAST: cervical collar removal in obtunded patients
- *Also faced in:* [Neurosurgery and spine](neurosurgery-and-spine.md)
- <sub>`genera-047`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Neck swelling after surgery</b> (1)</summary>

**🔺 Open the neck wound at the bedside for swelling after thyroid surgery?**

- *When:* Monitor
- *Options:* Open wound at bedside now / Go to operating room at once / Watch with scope check of airway
- *It depends on:* Swelling size and speed, noisy breathing, oxygen level, voice change, drain output, time to operating room
- *AI today:* Early research
- *Guidance to check:* American Association of Endocrine Surgeons: thyroidectomy
- *Also faced in:* [Ear, nose and throat](ear-nose-and-throat.md)
- <sub>`genera-048`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Necrotizing soft tissue infection</b> (1)</summary>

**🔺 Explore in the operating room now or image first when necrotizing infection is suspected?**

- *When:* Choose treatment
- *Options:* Surgical exploration now / CT only if it causes no delay / Antibiotics and re-examine within hours
- *It depends on:* Pain out of proportion, skin blisters or gas under the skin, blood pressure and lactate, sodium and white cells, diabetes or immune suppression, spread over hours
- *AI today:* Early research
- *Guidance to check:* EAST: necrotizing soft tissue infection; IDSA: skin and soft tissue infection
- *Also faced in:* [Infectious disease](infectious-disease.md), [Plastic surgery and burns](plastic-surgery-and-burns.md)
- <sub>`genera-065`, draft</sub>

</details>

<details>
<summary><b>Pelvic fracture bleeding</b> (1)</summary>

**🔺 Embolize or pack the pelvis first when a pelvic fracture causes shock?**

- *When:* Choose treatment
- *Options:* Angioembolization / Preperitoneal packing plus external fixation / Laparotomy first when the abdomen is bleeding
- *It depends on:* Blood pressure response, binder in place, abdominal ultrasound, contrast leak, time to angiography, open fracture
- *AI today:* Early research
- *Guidance to check:* WTA: pelvic fracture with shock; EAST: pelvic fracture hemorrhage
- <sub>`genera-049`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Penetrating injury</b> (1)</summary>

**🔺 Operate at once or observe a stab wound to the front of the abdomen?**

- *When:* Choose treatment
- *Options:* Laparotomy now / Serial exams in hospital / Diagnostic laparoscopy / Local wound exploration then discharge
- *It depends on:* Blood pressure, peritonitis, bowel or fat protruding, local wound exploration, CT findings, ability to examine
- *AI today:* Early research
- *Guidance to check:* WTA: abdominal stab wounds; EAST: penetrating abdominal trauma
- <sub>`genera-050`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Problems after bowel surgery</b> (2)</summary>

**🔺 Scan, reoperate or watch when pulse and inflammation markers rise after a bowel join?**

- *When:* Monitor
- *Options:* CT with contrast / Reoperate now / Repeat blood tests and exam in hours
- *It depends on:* C-reactive protein trend, pulse and temperature, belly pain, ileus, day after surgery, steroid use
- *AI today:* Validated tools
- *Guidance to check:* Local policy
- <sub>`genera-051`, reviewed by an AI specialist</sub>

**🔺 Return to the operating room, embolize or transfuse for bleeding after abdominal surgery?**

- *When:* Monitor
- *Options:* Return to operating room / Embolize / Transfuse, correct clotting and watch
- *It depends on:* Blood pressure trend, hemoglobin fall, drain output, clotting, time since surgery, CT angiography
- *AI today:* Early research
- *Guidance to check:* Local policy
- <sub>`genera-052`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Risk before surgery</b> (1)</summary>

**🔺 Go ahead, delay to improve health, or offer a smaller operation given predicted risk?**

- *When:* Judge risk and stage
- *Options:* Go ahead / Delay for optimization / Offer smaller procedure or no surgery
- *It depends on:* Procedure, age, daily function or frailty, heart or lung or kidney disease, urgency
- *AI today:* Validated tools
- *Guidance to check:* ACS: surgical risk calculator; ACC/AHA: perioperative cardiovascular care
- <sub>`genera-053`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Severe colon infection</b> (1)</summary>

**🔺 Remove the colon, divert with washout or continue drugs for worsening C. difficile colitis?**

- *When:* Choose treatment
- *Options:* Continue drugs with review in hours / Total colon removal with end ileostomy / Loop ileostomy with colon washout
- *It depends on:* Vasopressor need, lactate, white cell count, mental state, megacolon or perforation on CT, age and frailty
- *AI today:* Early research
- *Guidance to check:* ASCRS: Clostridioides difficile infection; EAST: Clostridioides difficile colitis
- <sub>`genera-066`, draft</sub>

</details>

<details>
<summary><b>Severe limb injury</b> (1)</summary>

**🔺 Open the leg compartments at the same time as repairing a limb artery?**

- *When:* Dose and deliver
- *Options:* Fasciotomy at the same operation / Watch closely with repeated exams / Continuous pressure monitoring
- *It depends on:* Hours without blood flow, combined vein injury, calf firmness, compartment pressure, crush injury, ability to examine later
- *AI today:* Early research
- *Guidance to check:* WTA: peripheral vascular injury; AAOS: acute compartment syndrome
- <sub>`genera-054`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Soft tissue tumors</b> (2)</summary>

**🟡 Image and biopsy a soft tissue lump before removing it, or excise it directly?**

- *When:* Choose tests
- *Options:* MRI then core needle biopsy / Refer to a sarcoma center before any biopsy / Excise a small superficial lump directly
- *It depends on:* Size over 5 cm, depth below the fascia, growth rate, firmness and fixation, pain, ultrasound appearance
- *AI today:* Early research
- *Guidance to check:* NCCN: soft tissue sarcoma
- <sub>`genera-067`, draft</sub>

**🔺 Re-excise or watch after a lump removed without planning proves to be a sarcoma?**

- *When:* Choose treatment
- *Options:* Refer to a sarcoma center for re-excision / Radiation plus re-excision / Close surveillance with MRI
- *It depends on:* Margin status, grade, tumor size and depth, residual tumor on MRI, site and expected function loss, patient preference
- *AI today:* Early research
- *Guidance to check:* NCCN: soft tissue sarcoma
- <sub>`genera-068`, draft</sub>

</details>

<details>
<summary><b>Trauma in pregnancy</b> (1)</summary>

**🔺 Monitor the fetus for a few hours or admit overnight after injury in later pregnancy?**

- *When:* Monitor
- *Options:* Several hours of monitoring then home / Admit for a day of monitoring / Transfer to obstetric trauma center
- *It depends on:* Weeks pregnant, contractions or belly pain, vaginal bleeding, mechanism, fetal heart tracing, Rh type
- *AI today:* Early research
- *Guidance to check:* EAST: pregnancy and trauma
- <sub>`genera-055`, reviewed by an AI specialist</sub>

</details>

<details>
<summary><b>Wound infection</b> (1)</summary>

**🔺 Open this surgical wound or recheck it tomorrow?**

- *When:* Monitor
- *Options:* Open and drain / Recheck in a day / Antibiotics for spreading redness / Urgent exploration
- *It depends on:* Redness spread, discharge, fever, pain out of proportion, days since surgery, mesh or implant
- *AI today:* Early research
- *Guidance to check:* IDSA: skin and soft tissue infection; SIS: surgical site infection
- <sub>`genera-056`, reviewed by an AI specialist</sub>

</details>

## Shared with other specialties

These decisions come up here too. Each is kept once, on the page of the specialty that usually makes it.

- Give cefazolin before surgery to a patient who reports a severe penicillin allergy? ([Allergy and immunology](allergy-and-immunology.md))
- Intubate early after a facial burn or smoke exposure when breathing is still comfortable? ([Emergency medicine](emergency-medicine.md))
- Order abdominal CT in a child after blunt trauma with a mild belly exam? ([Emergency medicine](emergency-medicine.md))
- Repair with vein, a synthetic or engineered graft, or a temporary shunt after limb trauma? ([Heart, chest and vascular surgery](heart-chest-and-vascular-surgery.md))
- Change the hourly fluid rate when urine output is off target in the first day? ([Plastic surgery and burns](plastic-surgery-and-burns.md))
- Transfer this burn to a burn center now, or treat locally with remote burn advice? ([Plastic surgery and burns](plastic-surgery-and-burns.md))
- Treat this burn as deep and unlikely to heal within three weeks on its own? ([Plastic surgery and burns](plastic-surgery-and-burns.md))
