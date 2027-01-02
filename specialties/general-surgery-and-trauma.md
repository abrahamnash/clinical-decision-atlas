# General surgery and trauma

[← Dermatology](dermatology.md) · [All specialties](README.md) · [Orthopedics and sports medicine →](orthopedics-and-sports-medicine.md)

[Studies, code and data for this specialty](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/library/landscape/specialties/general-surgery-and-trauma.md)

**324 decisions across 67 clinical problems.** Open a problem to see its decisions, in order of care.

■ AI acts, a clinician checks samples: 1 · ● AI recommends, the clinician decides: 73 · ▲ AI informs, the clinician decides: 250

AI might help with 308 of these. The other 16 rest on human judgment.

> **Research only. No clinician has reviewed it. Never use it for patient care.** AI wrote it. Each decision says how far it has been checked.

<details>
<summary><b>Acute abdominal pain</b> (10)</summary>

**Look inside the belly at the bedside when an ICU patient is too unstable for CT?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Bedside ultrasound with fluid sampling / Bedside laparoscopy / Open exploration now / Stabilize and move to CT
- *It depends on:* Vasopressor dose trend, lactate, belly pressure, bedside ultrasound findings, recent surgery or low blood flow, other sources of sepsis
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SAGES: diagnostic laparoscopy
- <sub>`genera-069`, checked by an AI acting as a specialist</sub>

**Read this abdominal CT ahead of the queue for possible free air or bowel obstruction?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Read now and call surgeon / Keep place in queue / Bedside surgical review while waiting
- *It depends on:* Software alert, pain severity, vital signs, prior surgery, queue length, image quality
- *AI:* ▲ informs. Today: authorized product, such as a2z-Unified-Triage
- *Guidance to check:* ACR: acute nonlocalized abdominal pain
- <sub>`genera-002`, checked by an AI acting as a specialist</sub>

**Is decline likely enough after emergency belly surgery to send this patient to ICU?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* ICU / Step-down bed / Surgical ward with closer checks
- *It depends on:* age and frailty, lactate and blood pressure, bowel leak or dead bowel, blood loss, kidney and lung function
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACS: surgical risk calculator and emergency general surgery standards
- <sub>`genera-317`, draft</sub>

**Go ahead with emergency surgery when the patient cannot consent and no family is found?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Operate under emergency exception / Keep searching for surrogate while preparing / Limit to life-saving steps / Ask the on-call administrator or ethics service when time allows
- *It depends on:* Threat to life, decision capacity, known advance directive, surrogate search, time available
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ACS: informed consent
- <sub>`genera-001`, checked by an AI acting as a specialist</sub>

**Observe, close by scope or operate for free air after endoscopy or colonoscopy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Bowel rest, antibiotics and repeat exams / Close the hole by scope / Laparoscopic or open repair now
- *It depends on:* Belly tenderness, fever and white cells, hole seen or suspected, contrast leak or fluid on CT, hours since procedure, bowel cleanliness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AGA: endoscopic perforation
- *Documents:* [AGA Clinical Practice Update on Endoscopic Management of Perforations in Gastrointestinal…](https://doi.org/10.1016/j.cgh.2021.06.045) (2021)
- <sub>`genera-070`, checked by an AI acting as a specialist</sub>

**Offer emergency abdominal surgery or comfort-focused care to a very frail older adult?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Surgery with full support / Surgery with agreed limits / Treatment without surgery / Comfort-focused care
- *It depends on:* Predicted risk of death, frailty before illness, dementia, patient's stated goals, cause of sepsis, acceptable outcomes
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACS: geriatric surgery; ACS: surgical risk calculator
- <sub>`genera-003`, checked by an AI acting as a specialist</sub>

**Operate before clear belly signs appear in a patient on steroids or chemotherapy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Urgent CT, then surgeon decides within the hour / Explore now / Antibiotics, bowel rest and repeat exams
- *It depends on:* White cell count, steroid dose, free air or dead bowel on CT, thickened cecum, lactate, blood pressure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: acute nonlocalized abdominal pain
- <sub>`genera-071`, checked by an AI acting as a specialist</sub>

**Operate here or transfer for emergency abdominal surgery at a small hospital?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Transfer now with antibiotics and fluids running / Operate here now / Damage control here, then transfer / Keep here with remote surgical advice
- *It depends on:* sepsis or shock, time-critical cause such as dead bowel, surgeon and anesthesia skill on site, ICU and blood supply, travel time, frailty and wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACS: emergency general surgery
- <sub>`genera-266`, draft</sub>

**Resect, restore blood flow first or close for comfort when much of the bowel looks dead?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Restore blood flow, cut out dead bowel and plan a second look / Cut out all dead bowel now / Close and give comfort care
- *It depends on:* Length of living bowel, artery or vein clot, organ failure, frailty, stated goals, view on lifelong intravenous feeding
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`genera-072`, checked by an AI acting as a specialist</sub>

**Reoperate, continue or stop when organs keep failing after emergency abdominal surgery?**

- *When:* Monitor · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Reoperate for a fixable cause / Continue support to an agreed review date / Stop and give comfort care
- *It depends on:* source of sepsis still fixable, number of failing organs and trend, length of living bowel, frailty before illness, known wishes, days since surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACS: geriatric surgery
- <sub>`genera-265`, draft</sub>

</details>

<details>
<summary><b>Adrenal surgery</b> (3)</summary>

**Remove an adrenal mass by keyhole or open surgery when cancer is possible?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Keyhole removal / Open removal in one piece with nearby tissue as needed / Refer to a high-volume adrenal cancer center
- *It depends on:* Size, CT density and edges, growth into nearby tissue or veins, hormone excess, spread on scans, surgeon volume
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAES: adrenalectomy
- *Documents:* [American Association of Endocrine Surgeons Guidelines for Adrenalectomy: Executive Summary](https://doi.org/10.1001/jamasurg.2022.3544) (2022)
- <sub>`genera-073`, checked by an AI acting as a specialist</sub>

**Spare part of the adrenal gland or remove it all for inherited or two-sided pheochromocytoma?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Remove part and keep working tissue / Remove the whole gland / Treat one side now and watch the other
- *It depends on:* Gene variant, one or both sides, earlier adrenal removal, tumor position, risk of spread, ability to manage lifelong steroids
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAES: adrenalectomy
- *Documents:* [American Association of Endocrine Surgeons Guidelines for Adrenalectomy: Executive Summary](https://doi.org/10.1001/jamasurg.2022.3544) (2022)
- <sub>`genera-074`, checked by an AI acting as a specialist</sub>

**Start steroid replacement after removing a cortisol-making adrenal tumor?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start replacement at surgery and taper later / Test cortisol the next morning before deciding / No steroids with sick-day advice
- *It depends on:* Overt Cushing syndrome or mild excess, morning cortisol after surgery, stimulation test, blood pressure and sodium, vomiting or weakness, function of the other adrenal on testing
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAES: adrenalectomy; Endocrine Society: Cushing syndrome treatment
- *Documents:* [American Association of Endocrine Surgeons Guidelines for Adrenalectomy: Executive Summary](https://doi.org/10.1001/jamasurg.2022.3544) (2022)
- <sub>`genera-075`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Anal abscess</b> (5)</summary>

**Drain an anal abscess at the bedside, or take the patient to the operating room?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Bedside drainage / Exam and drainage under anesthesia / CT or MRI first for a deep abscess
- *It depends on:* Size and depth, fever or sepsis, diabetes or immune suppression, Crohn disease, spreading skin infection, recurrence
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCRS: anorectal abscess and fistula
- *Documents:* [The American Society of Colon and Rectal Surgeons Clinical Practice Guidelines for the…](https://doi.org/10.1097/dcr.0000000000002473) (2022)
- <sub>`genera-004`, checked by an AI acting as a specialist</sub>

**Drain or give antibiotics alone for anal pain and fever when white cells are very low?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Broad antibiotics and daily surgical exam / Drain a visible collection / Urgent exploration for dead tissue or sepsis
- *It depends on:* Neutrophil count and expected recovery, fluctuance, collection on CT or MRI, sepsis, dead tissue, platelet count
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCRS: anorectal abscess and fistula
- *Documents:* [The American Society of Colon and Rectal Surgeons Clinical Practice Guidelines for the…](https://doi.org/10.1097/dcr.0000000000002473) (2022)
- <sub>`genera-076`, checked by an AI acting as a specialist</sub>

**Which operation for an anal fistula that crosses the sphincter muscle?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Tie the tract between the muscles / Flap repair / Long-term loose seton with drug treatment for Crohn's / Lay open when little muscle is involved
- *It depends on:* Muscle involved on MRI, bowel control, active Crohn's in the rectum, earlier repairs, tract settled with a seton, childbirth injury
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCRS: anorectal abscess and fistula; AGA: perianal Crohn's disease
- *Documents:* [The American Society of Colon and Rectal Surgeons Clinical Practice Guidelines for the…](https://doi.org/10.1097/dcr.0000000000002473) (2022)
- <sub>`genera-077`, checked by an AI acting as a specialist</sub>

**Wait, repair or divert for an opening between the rectum and vagina?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Treat infection and wait for healing / Local flap repair / Muscle flap or belly repair / Diverting stoma first
- *It depends on:* cause such as birth injury, Crohn's or radiation, size and height, active infection, sphincter damage, earlier repairs, severity of symptoms
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCRS: anorectal abscess and fistula
- *Documents:* [The American Society of Colon and Rectal Surgeons Clinical Practice Guidelines for the…](https://doi.org/10.1097/dcr.0000000000002473) (2022)
- <sub>`genera-270`, draft</sub>

**Lay open, place a seton or leave a fistula found while draining an anal abscess?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Drain only and review later / Place a loose seton / Lay open a shallow tract
- *It depends on:* Amount of sphincter crossed, ease of finding the tract, Crohn's disease, front-side fistula in a woman, bowel control, surgeon experience
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCRS: anorectal abscess and fistula
- *Documents:* [The American Society of Colon and Rectal Surgeons Clinical Practice Guidelines for the…](https://doi.org/10.1097/dcr.0000000000002473) (2022)
- <sub>`genera-078`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Anal cancer</b> (3)</summary>

**Screen a person with HIV for anal precancer, and by which test?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Anal swab with or without HPV test plus finger exam / Finger exam only when anoscopy is not available / Straight to anoscopy for symptoms or a lump / No screening yet
- *It depends on:* Age, sexual history, anal symptoms or a lump, earlier HPV disease, high-resolution anoscopy available nearby, life expectancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCRS: anal dysplasia and cancer; NIH: opportunistic infections in HIV
- *Documents:* [The American Society of Colon and Rectal Surgeons Clinical Practice Guidelines for the…](https://doi.org/10.1097/dcr.0000000000004511) (2026)
- <sub>`genera-079`, checked by an AI acting as a specialist</sub>

**Biopsy an anal sore or lump assumed to be a hemorrhoid or fissure?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Exam under anesthesia with biopsy / Office biopsy / Short treatment trial with a fixed recheck date
- *It depends on:* Weeks without healing, hard edge or mass, groin nodes, HIV or transplant, earlier HPV precancer, bleeding and pain
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCRS: anal dysplasia and cancer
- *Documents:* [The American Society of Colon and Rectal Surgeons Clinical Practice Guidelines for the…](https://doi.org/10.1097/dcr.0000000000004511) (2026)
- <sub>`genera-080`, checked by an AI acting as a specialist</sub>

**Operate or keep waiting when anal cancer has not gone after chemoradiation?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Re-examine for up to about six months while shrinking / Biopsy growing or new disease / Remove the anus and rectum for proven failure
- *It depends on:* Weeks since treatment ended, shrinking or growing, biopsy result, new nodes or spread, fitness, wish to avoid a stoma
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCRS: anal dysplasia and cancer; NCCN: anal carcinoma
- *Documents:* [The American Society of Colon and Rectal Surgeons Clinical Practice Guidelines for the…](https://doi.org/10.1097/dcr.0000000000004511) (2026)
- <sub>`genera-081`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Appendicitis</b> (12)</summary>

**Scan, observe or discharge an adult with possible appendicitis based on a risk score?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* CT with contrast / Ultrasound first / Observe and re-examine / Discharge with next-day recheck
- *It depends on:* Pain migration, right lower tenderness, white cells, C-reactive protein, fever, age and sex
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACR: right lower quadrant pain; SAGES: appendicitis
- *Documents:* [Diagnosis and Treatment of Acute Appendicitis: 2025 Edition of the World Society of Emergency…](https://doi.org/10.1001/jamasurg.2025.6218) (2026); [ACR Appropriateness Criteria® Right Lower Quadrant Pain: 2022 Update](https://doi.org/10.1016/j.jacr.2022.09.011) (2022)
- <sub>`genera-005`, checked by an AI acting as a specialist</sub>

**Use MRI or go straight to laparoscopy for suspected appendicitis in pregnancy?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* MRI without contrast / Low-dose CT if MRI unavailable / Diagnostic laparoscopy
- *It depends on:* Weeks pregnant, ultrasound result, peritonitis, fever, MRI availability, fetal status
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: right lower quadrant pain; SAGES: laparoscopy in pregnancy
- *Documents:* [SAGES guidelines for the use of laparoscopy during pregnancy](https://doi.org/10.1007/s00464-024-10810-1) (2024); [ACR Appropriateness Criteria® Right Lower Quadrant Pain: 2022 Update](https://doi.org/10.1016/j.jacr.2022.09.011) (2022)
- <sub>`genera-007`, checked by an AI acting as a specialist</sub>

**Which next test when ultrasound is unclear for appendicitis in a child?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Repeat exam and ultrasound / MRI / Low-dose CT
- *It depends on:* Clinical risk score, white cells, symptom duration, body size, MRI availability, need for sedation
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACR: suspected appendicitis in children
- *Documents:* [Clinical Policy: Critical Issues in the Evaluation and Management of Emergency Department…](https://doi.org/10.1016/j.annemergmed.2023.01.015) (2023)
- <sub>`genera-006`, checked by an AI acting as a specialist</sub>

**Operate now or treat with antibiotics first when a child's perforated appendix has formed an abscess?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Antibiotics plus drainage / Early appendectomy / Antibiotics alone
- *It depends on:* Abscess size, days of symptoms, sepsis, bowel obstruction, appendix stone, drainage access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* APSA: appendicitis; SIS: pediatric intra-abdominal infection
- *Documents:* [SAGES guideline for the diagnosis and treatment of appendicitis](https://doi.org/10.1007/s00464-024-10813-y) (2024)
- <sub>`genera-010`, checked by an AI acting as a specialist</sub>

**Operate or treat with antibiotics for uncomplicated appendicitis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Laparoscopic appendectomy / Antibiotics with rescue surgery
- *It depends on:* Appendix stone, appendix width, symptom duration, age over 40, pregnancy or immune suppression, patient preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SAGES: appendicitis; SIS: intra-abdominal infection
- *Documents:* [SAGES guideline for the diagnosis and treatment of appendicitis](https://doi.org/10.1007/s00464-024-10813-y) (2024); [Diagnosis and Treatment of Acute Appendicitis: 2025 Edition of the World Society of Emergency…](https://doi.org/10.1001/jamasurg.2025.6218) (2026)
- <sub>`genera-008`, checked by an AI acting as a specialist</sub>

**Take uncomplicated appendicitis to the operating room tonight or in the morning?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Next available daytime list with antibiotics / Operate tonight
- *It depends on:* Hours of symptoms, appendix stone, sepsis signs, pregnancy or older age, staffing, other emergencies
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SAGES: appendicitis
- *Documents:* [SAGES guideline for the diagnosis and treatment of appendicitis](https://doi.org/10.1007/s00464-024-10813-y) (2024); [Diagnosis and Treatment of Acute Appendicitis: 2025 Edition of the World Society of Emergency…](https://doi.org/10.1001/jamasurg.2025.6218) (2026)
- <sub>`genera-009`, checked by an AI acting as a specialist</sub>

**Use camera or open surgery for appendicitis in the third trimester of pregnancy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Laparoscopic removal with higher ports / Open removal / Antibiotics and transfer first if stable and support is lacking
- *It depends on:* Weeks pregnant, height of the womb, perforation or abscess, surgeon experience, fetal status, obstetric and newborn support on site
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SAGES: laparoscopy in pregnancy
- *Documents:* [SAGES guidelines for the use of laparoscopy during pregnancy](https://doi.org/10.1007/s00464-024-10810-1) (2024)
- <sub>`genera-082`, checked by an AI acting as a specialist</sub>

**Remove or leave an appendix that looks normal at surgery for suspected appendicitis?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Remove it and search for another cause / Leave it and treat the cause found / Leave it and image later
- *It depends on:* Another cause found, health of the cecum at its base, signs of Crohn disease, pregnancy, symptom pattern, patient consent
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SAGES: appendicitis
- *Documents:* [Diagnosis and Treatment of Acute Appendicitis: 2025 Edition of the World Society of Emergency…](https://doi.org/10.1001/jamasurg.2025.6218) (2026)
- <sub>`genera-083`, checked by an AI acting as a specialist</sub>

**Operate or repeat antibiotics when belly pain returns after antibiotic-only appendicitis care?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Appendectomy this admission / CT first when signs are unclear / Second antibiotic course
- *It depends on:* Time since first attack, perforation or abscess on CT, appendix stone, peritonitis, fitness for surgery, patient preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SAGES: appendicitis
- <sub>`genera-084`, checked by an AI acting as a specialist</sub>

**Stop antibiotics or continue after surgery for a perforated appendix?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop after a short course / Switch to tablets / Continue and scan for abscess
- *It depends on:* Source fully controlled, temperature, eating, white cells, days given, immune suppression
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SIS: intra-abdominal infection
- *Documents:* [SAGES guideline for the diagnosis and treatment of appendicitis](https://doi.org/10.1007/s00464-024-10813-y) (2024); [Diagnosis and Treatment of Acute Appendicitis: 2025 Edition of the World Society of Emergency…](https://doi.org/10.1001/jamasurg.2025.6218) (2026)
- <sub>`genera-011`, checked by an AI acting as a specialist</sub>

**Go back to remove the right colon when the appendix specimen contains a tumor?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No more surgery / Right colon removal with nodes / Refer to a peritoneal surface tumor center
- *It depends on:* Tumor type and grade, size over 2 cm, edge at the base, spread into nearby fat, vessel invasion, mucin outside the appendix
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCRS: appendiceal neoplasms; NANETS: midgut neuroendocrine tumors
- <sub>`genera-085`, checked by an AI acting as a specialist</sub>

**Plan appendix removal after an abscess settles without surgery, or investigate and watch?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Planned appendectomy, after colonoscopy where due / Colonoscopy and repeat CT without surgery / Watch and operate if it returns
- *It depends on:* Age over 40, appendix stone, mass or thick cecum on CT, last colonoscopy, ongoing pain, surgical risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SAGES: appendicitis
- *Documents:* [SAGES guideline for the diagnosis and treatment of appendicitis](https://doi.org/10.1007/s00464-024-10813-y) (2024); [Diagnosis and Treatment of Acute Appendicitis: 2025 Edition of the World Society of Emergency…](https://doi.org/10.1001/jamasurg.2025.6218) (2026)
- <sub>`genera-086`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Benign breast disease</b> (5)</summary>

**Biopsy a red, swollen breast that has not cleared after antibiotics?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Imaging plus core needle and skin biopsy now / Culture and change antibiotic with early recheck / Drain a collection and send tissue
- *It depends on:* Weeks of redness, orange-peel skin, lump or armpit nodes, breastfeeding, smoking, ultrasound and mammogram findings
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: breast cancer; American Society of Breast Surgeons: breast infection and inflammation
- *Documents:* [American Society of Breast Surgeons, Society of Breast Imaging, and College of American…](https://doi.org/10.1001/jamasurg.2026.0613) (2026)
- <sub>`genera-087`, checked by an AI acting as a specialist</sub>

**Order breast MRI or remove the duct for bloody nipple discharge with normal imaging?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Breast MRI / Remove the duct surgically / Recheck exam and imaging in a few months
- *It depends on:* Spontaneous or squeezed, one or many ducts, blood, age, mammogram and ultrasound findings, pregnancy or breastfeeding
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: evaluation of nipple discharge
- *Documents:* [ACR Appropriateness Criteria® Evaluation of Nipple Discharge: 2022 Update](https://doi.org/10.1016/j.jacr.2022.09.020) (2022)
- <sub>`genera-088`, checked by an AI acting as a specialist</sub>

**Drain a breast abscess by needle or by a small cut in a breastfeeding patient?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Ultrasound-guided needle drainage / Small cut with a drain in the office / Operating room drainage when the office is not tolerated
- *It depends on:* Thickness and size of the collection on ultrasound, thinned skin, failed needle drainage, fever or sepsis, pain tolerance, days of antibiotics
- *AI:* ● recommends. Today: early research
- *Guidance to check:* American Society of Breast Surgeons: breast infection and inflammation; ABM: mastitis
- *Documents:* [American Society of Breast Surgeons, Society of Breast Imaging, and College of American…](https://doi.org/10.1001/jamasurg.2026.0613) (2026); [Academy of Breastfeeding Medicine Clinical Protocol #36: The Mastitis Spectrum, Revised 2022](https://doi.org/10.1089/bfm.2022.29207.kbm) (2022)
- <sub>`genera-089`, checked by an AI acting as a specialist</sub>

**Operate or observe when breast needle biopsy shows atypia or lobular change?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Surgical excision / Imaging follow-up plus risk-reducing advice / Second pathology review before deciding
- *It depends on:* Exact lesion type, match with imaging, amount of target left behind, second pathology opinion, family or gene risk, lump or discharge
- *AI:* ● recommends. Today: early research
- *Guidance to check:* American Society of Breast Surgeons: atypia and lobular carcinoma in situ
- *Documents:* [American Society of Breast Surgeons, Society of Breast Imaging, and College of American…](https://doi.org/10.1001/jamasurg.2026.3552) (2026); [Resource Guide: Surgical Management of Benign or High-Risk Lesions](https://www.breastsurgeons.org/docs/statements/asbrs-high-risk-lesions.pdf) (2024)
- *Also faced in:* [Radiology](radiology.md)
- <sub>`genera-090`, checked by an AI acting as a specialist</sub>

**Remove a needle biopsy-proven fibroadenoma or possible phyllodes tumor, or leave it?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Leave it and return to routine screening / Remove the whole lump / Freeze a proven fibroadenoma with a needle probe
- *It depends on:* Biopsy wording and match with imaging, size, growth, pain or worry, age, atypia or phyllodes features
- *AI:* ● recommends. Today: early research
- *Guidance to check:* American Society of Breast Surgeons: fibroepithelial lesions
- *Documents:* [American Society of Breast Surgeons and Society of Breast Imaging 2025 Guidelines for the…](https://doi.org/10.1001/jamasurg.2025.4392) (2025)
- <sub>`genera-091`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Birth defects needing surgery</b> (3)</summary>

**Close a newborn's gastroschisis at once or place a silo and close over days?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Primary closure in the operating room / Bedside sutureless closure / Silo with staged reduction
- *It depends on:* Bowel swelling and matting, belly pressure on trial closure, breathing pressures, bowel atresia or dead bowel, birth weight, weeks of gestation
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* APSA: gastroschisis
- <sub>`genera-092`, checked by an AI acting as a specialist</sub>

**Join the esophagus now or stage the repair in a newborn with esophageal atresia?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Close the fistula and join the ends now / Close the fistula now and join later / Stomach feeding tube and delayed repair for a long gap
- *It depends on:* Gap length, fistula to the windpipe, birth weight and prematurity, heart defect, ventilator need with stomach distension, other anomalies
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* APSA: esophageal atresia
- <sub>`genera-093`, checked by an AI acting as a specialist</sub>

**Repair a newborn's diaphragm hernia now or wait until lungs and circulation settle?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Wait for set stability targets, then repair / Repair early on heart-lung support / Repair after coming off heart-lung support
- *It depends on:* Oxygen and ventilator needs, lung artery pressure on heart ultrasound, blood pressure support, lactate and urine output, on heart-lung support, liver in the chest
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Canadian Congenital Diaphragmatic Hernia Collaborative: diaphragmatic hernia; APSA: congenital diaphragmatic hernia
- *Also faced in:* [Pediatrics and newborn care](pediatrics-and-newborn-care.md)
- <sub>`genera-094`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Bleeding after trauma</b> (13)</summary>

**Operate, rescan or look elsewhere when bedside ultrasound is normal but injury shock persists?**

- *When:* Diagnose · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Repeat ultrasound and treat other bleeding sites / CT with the team present if pressure holds / Surgery now when no other source is found
- *It depends on:* response to blood, pelvic fracture, scan quality, chest X-ray, outside blood loss, spinal cord signs, time since injury
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* EAST: blunt abdominal trauma; ACS: trauma initial assessment
- <sub>`genera-264`, draft</sub>

**Add fibrinogen for an injured patient who keeps bleeding, or wait for a level?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Give when the level or clot trace is low / Continue balanced products alone / Give early without a level when no rapid test exists / Fibrinogen and factor concentrates when plasma is unavailable
- *It depends on:* Fibrinogen level or clot-strength test, blood units given, time to result, bleeding site controlled, pregnancy, clot risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACS: transfusion in trauma; EAST: viscoelastic testing in bleeding
- *Documents:* [Thromboelastography and rotational thromboelastometry in bleeding patients with coagulopathy:…](https://doi.org/10.1097/ta.0000000000002944) (2020); [Factors in the Initial Resuscitation of Patients With Severe Trauma: The FiiRST-2 Randomized…](https://doi.org/10.1001/jamanetworkopen.2025.32702) (2025)
- <sub>`genera-095`, checked by an AI acting as a specialist</sub>

**Give tranexamic acid to this injured patient?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Give now / Do not give / Give only if clotting tests show clot breakdown
- *It depends on:* Time since injury, blood pressure and pulse, suspected internal bleeding, head injury severity, recent clot
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACS: transfusion in trauma
- *Documents:* [The use of tranexamic acid in the management of injured patients at risk of hemorrhage: a…](https://doi.org/10.1097/ta.0000000000004773) (2025)
- <sub>`genera-013`, checked by an AI acting as a specialist</sub>

**Give whole blood or separate blood components to an adult in shock from injury?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Low-titer group O whole blood / Balanced red cells, plasma and platelets / Freeze-dried plasma when no other plasma is available
- *It depends on:* Shock severity, whole blood in stock, childbearing potential and Rh type, expected transfusion need, transport time
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACS: transfusion in trauma; EAST: whole blood resuscitation
- *Documents:* [Whole blood resuscitation for injured patients requiring transfusion: A systematic review,…](https://doi.org/10.1097/ta.0000000000004327) (2024); [Prehospital Resuscitation with Type O Whole Blood for Trauma and Hemorrhage](https://doi.org/10.1056/nejmoa2602167) (2026); [Prehospital Whole Blood in Traumatic Hemorrhage - A Randomized Controlled Trial](https://doi.org/10.1056/nejmoa2516043) (2026); [FDA Licenses First-Ever Freeze-Dried Plasma Product in the U.S.](https://fda.gov/news-events/press-announcements/fda-licenses-first-ever-freeze-dried-plasma-product-us) (2026)
- <sub>`genera-012`, checked by an AI acting as a specialist</sub>

**Open the chest in the emergency department after cardiac arrest from injury?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Resuscitative thoracotomy / Decompress both sides of chest and continue resuscitation / Aortic balloon for likely bleeding below the diaphragm / Stop resuscitation
- *It depends on:* Penetrating or blunt mechanism, signs of life, minutes of chest compressions, heart motion on ultrasound, likely bleeding site, surgeon and balloon skill present
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* EAST: emergency department thoracotomy; EAST: aortic balloon occlusion
- *Documents:* [Resuscitative Endovascular Balloon Occlusion of the Aorta in surgical and trauma patients: a…](https://doi.org/10.1136/tsaco-2024-001730) (2025); [Adult emergency resuscitative thoracotomy: A Western Trauma Association clinical decisions…](https://doi.org/10.1097/ta.0000000000004462) (2024)
- <sub>`genera-015`, checked by an AI acting as a specialist</sub>

**Reverse an anticoagulant now, before clotting tests return, in an injured patient?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Prothrombin complex concentrate / Vitamin K plus prothrombin complex concentrate / Idarucizumab for dabigatran / Hold drug and observe
- *It depends on:* Drug and last dose time, bleeding site, head CT result, kidney function, clot risk, blood pressure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACS: transfusion in trauma; ACC: bleeding on oral anticoagulants
- *Documents:* [Early anticoagulant reversal after trauma: A Western Trauma Association critical decisions…](https://doi.org/10.1097/ta.0000000000002979) (2021)
- <sub>`genera-014`, checked by an AI acting as a specialist</sub>

**Use an aortic balloon or go straight to surgery for shock from bleeding below the chest?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Surgery or embolization now without a balloon / Aortic balloon as a short bridge to surgery / Open the chest and clamp the aorta if the pulse is lost
- *It depends on:* Blood pressure response, suspected bleeding site, chest or aortic injury, minutes to operating room, team trained with the balloon, pulse present or lost
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* EAST: aortic balloon occlusion; WTA: aortic balloon occlusion
- *Documents:* [Resuscitative Endovascular Balloon Occlusion of the Aorta in surgical and trauma patients: a…](https://doi.org/10.1136/tsaco-2024-001730) (2025)
- <sub>`genera-096`, checked by an AI acting as a specialist</sub>

**Hold blood pressure low until bleeding is controlled, or raise it toward normal after injury?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Low target with blood products until surgery / Higher target for brain or cord injury / Vasopressor as a brief bridge while blood runs
- *It depends on:* Head or spinal cord injury, penetrating or blunt mechanism, minutes to surgery, usual blood pressure and age, pregnancy, consciousness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACS: damage control resuscitation
- *Documents:* [American Association for the Surgery of Trauma/American College of Surgeons Committee on…](https://doi.org/10.1097/ta.0000000000004088) (2024); [Prehospital Trauma Compendium: Fluid Resuscitation in Trauma - a Position Statement and…](https://doi.org/10.1080/10903127.2024.2433146) (2024)
- *Also faced in:* [Emergency medicine](emergency-medicine.md)
- <sub>`genera-097`, checked by an AI acting as a specialist</sub>

**Stop at damage control surgery and pack, or finish the repairs in one operation?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Pack, control leaks and return later / Finish all repairs now / Pack then embolize
- *It depends on:* Temperature, acidosis and lactate, clotting, blood units given, contamination, number of injuries
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* EAST: damage control resuscitation; EAST: open abdomen
- *Documents:* [American Association for the Surgery of Trauma/American College of Surgeons Committee on…](https://doi.org/10.1097/ta.0000000000004088) (2024)
- <sub>`genera-016`, checked by an AI acting as a specialist</sub>

**Continue or stop transfusion when an injured patient keeps bleeding despite surgery?**

- *When:* Monitor · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Continue with repeat surgery or embolization / Agree a short time-limited trial / Stop and give comfort care
- *It depends on:* Bleeding source still treatable, units given and stock left, brain injury severity, cardiac arrest time, lactate and temperature trend, known wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACS: palliative care in trauma
- <sub>`genera-098`, checked by an AI acting as a specialist</sub>

**Give Rh immune globulin after RhD-positive trauma blood in an RhD-negative woman or girl?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Rh immune globulin after a small exposure / No immune globulin, with antibody checks over months / Specialist advice on red cell exchange plus immune globulin
- *It depends on:* RhD-positive red cell units given, chance of future pregnancy, days since transfusion, antibody screen, risk of red cell breakdown, her wishes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACS: RhD-positive transfusion in trauma
- *Documents:* [Posttransfusion Management of RhD-Negative Females of Childbearing Potential Who Receive…](https://doi.org/10.1097/xcs.0000000000002099) (2026)
- <sub>`genera-099`, checked by an AI acting as a specialist</sub>

**Start clot-preventing heparin when an injured patient also has brain or spleen bleeding?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start low molecular weight heparin now / Compression devices and reassess daily / Delay heparin until a repeat head CT is stable
- *It depends on:* Stability of repeat head CT, hours since injury, organ injury grade, hemoglobin trend, planned surgery, clot risk
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACS: venous thromboembolism in trauma; WTA: venous thromboembolism prophylaxis
- *Documents:* [When is it safe to start venous thromboembolism prophylaxis after blunt solid organ injury? A…](https://doi.org/10.1097/ta.0000000000004163) (2024)
- <sub>`genera-017`, checked by an AI acting as a specialist</sub>

**Stop the massive transfusion protocol now, or keep fixed-ratio blood packs coming?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Switch to blood products guided by tests / Keep fixed-ratio packs coming / Stop all products and recheck within the hour
- *It depends on:* Surgical or embolization control, blood pressure without vasopressors, lactate trend, clotting tests, fibrinogen and platelets, calcium and temperature
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACS: transfusion in trauma
- *Documents:* [American Association for the Surgery of Trauma/American College of Surgeons Committee on…](https://doi.org/10.1097/ta.0000000000004088) (2024)
- <sub>`genera-100`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Blunt abdominal injury</b> (13)</summary>

**Does free fluid on CT without organ injury mean a torn bowel that needs exploring?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Serial exams and repeat CT / Diagnostic laparoscopy / Laparotomy now
- *It depends on:* Fluid amount, seat belt sign, mesenteric changes, tenderness, white cell trend, ability to examine
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* EAST: blunt abdominal trauma; WTA: blunt bowel injury
- *Documents:* [Evaluation and management of bowel and mesenteric injuries after blunt trauma: A Western…](https://doi.org/10.1097/ta.0000000000003327) (2021)
- <sub>`genera-018`, checked by an AI acting as a specialist</sub>

**Watch a stable liver or spleen injury in ICU, a step-down bed or the ward?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Ward with planned exams and blood tests / Step-down bed / ICU
- *It depends on:* injury grade, contrast leak or belly blood on CT, blood pressure since arrival, hemoglobin trend, age and blood thinner, other injuries
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* WTA: blunt splenic trauma; WTA: blunt liver injury
- *Documents:* [American Association for the Surgery of Trauma/American College of Surgeons-Committee on…](https://doi.org/10.1097/ta.0000000000005157) (2026); [Blunt splenic injury, Emergency Department to discharge: A Western Trauma Association critical…](https://doi.org/10.1097/ta.0000000000003829) (2023); [Adult blunt hepatic injury: A Western Trauma Association critical decisions algorithm](https://doi.org/10.1097/ta.0000000000004141) (2024)
- <sub>`genera-262`, draft</sub>

**Observe, embolize or operate for a blunt liver injury in an adult?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Observe in a monitored bed / Embolize the liver artery / Operate and pack
- *It depends on:* Blood pressure response, peritonitis, contrast leak on CT, injury grade, transfusion need, interventional radiology access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* WTA: blunt liver injury
- *Documents:* [Adult blunt hepatic injury: A Western Trauma Association critical decisions algorithm](https://doi.org/10.1097/ta.0000000000004141) (2024)
- <sub>`genera-101`, checked by an AI acting as a specialist</sub>

**Observe, embolize or remove the spleen after blunt spleen injury in an adult?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Observe in monitored bed / Embolize splenic artery / Splenectomy
- *It depends on:* Blood pressure response, injury grade, contrast leak on CT, age, brain injury, interventional radiology access
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* EAST: blunt splenic injury; WTA: blunt splenic trauma
- *Documents:* [American Association for the Surgery of Trauma/American College of Surgeons-Committee on…](https://doi.org/10.1097/ta.0000000000005157) (2026); [Blunt splenic injury, Emergency Department to discharge: A Western Trauma Association critical…](https://doi.org/10.1097/ta.0000000000003829) (2023)
- *Also faced in:* [Radiology](radiology.md)
- <sub>`genera-019`, checked by an AI acting as a specialist</sub>

**Remove part of the pancreas, stent the duct or drain when a blow tears the pancreatic duct?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Remove the tail of the pancreas / Drain or damage control now, repair later / Endoscopic duct stent / Bowel rest, feeding plan and repeat imaging without surgery
- *It depends on:* Duct tear seen on MRI or endoscopic study, head or tail site, hours since injury, shock, other bowel injury, child or adult
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* EAST: pancreatic injury; WTA: blunt pancreatic trauma
- *Documents:* [Management of adult pancreatic injuries: A practice management guideline from the Eastern…](https://doi.org/10.1097/ta.0000000000001300) (2017); [Blunt pancreatic trauma: A Western Trauma Association critical decisions algorithm](https://doi.org/10.1097/ta.0000000000003794) (2023)
- <sub>`genera-102`, checked by an AI acting as a specialist</sub>

**Wait or operate for a duodenal wall blood clot blocking the gut in a child?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stomach tube and nutrition support while it settles / Drain the clot through the skin or by keyhole surgery / Operate now for a leak
- *It depends on:* Free air or contrast leak on CT, vomiting and stomach output, days of blockage, pancreas injury, abuse concern, weight loss
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`genera-103`, checked by an AI acting as a specialist</sub>

**Intervene when a child with a liver or spleen injury keeps needing blood?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue monitored care without surgery / Embolize / Operate
- *It depends on:* Transfused volume by weight, pulse and blood pressure, contrast leak, hemoglobin trend, other injuries
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* APSA: blunt liver and spleen injury
- *Documents:* [Updated APSA Guidelines for the Management of Blunt Liver and Spleen Injuries](https://doi.org/10.1016/j.jpedsurg.2023.03.012) (2023); [Outcomes of pediatric blunt liver and spleen injury in 1029 patients using the ATOMAC+…](https://doi.org/10.1016/j.jpedsurg.2026.163107) (2026)
- <sub>`genera-020`, checked by an AI acting as a specialist</sub>

**Repeat the CT before discharge after a high-grade spleen injury treated without surgery?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* CT angiography within days / Contrast ultrasound / No repeat scan unless symptoms return
- *It depends on:* Injury grade, embolization done, hemoglobin trend, new pain or fever, contrast leak on first scan, blood thinner need
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAST: blunt splenic injury; WTA: blunt splenic trauma
- *Documents:* [American Association for the Surgery of Trauma/American College of Surgeons-Committee on…](https://doi.org/10.1097/ta.0000000000005157) (2026); [Blunt splenic injury, Emergency Department to discharge: A Western Trauma Association critical…](https://doi.org/10.1097/ta.0000000000003829) (2023)
- <sub>`genera-104`, checked by an AI acting as a specialist</sub>

**Which procedure for fever, pain or jaundice in the weeks after a serious liver injury?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Drain the collection through the skin / Drain plus endoscopic bile duct stent / Keyhole washout of bile or old blood / Remove dead liver tissue
- *It depends on:* Collection on CT, bile in the fluid, bilirubin, sepsis signs, earlier embolization, size of dead liver tissue
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* WTA: blunt liver injury
- *Documents:* [Adult blunt hepatic injury: A Western Trauma Association critical decisions algorithm](https://doi.org/10.1097/ta.0000000000004141) (2024)
- <sub>`genera-105`, checked by an AI acting as a specialist</sub>

**How often to recheck the blood count while watching a stable adult spleen or liver injury?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Every few hours for the first day / Twice a day then stop when steady / Only if pulse, pressure or pain changes
- *It depends on:* injury grade, first results and trend, pulse and blood pressure, blood thinner use, other bleeding sites
- *AI:* ● recommends. Today: early research
- *Guidance to check:* WTA: blunt spleen and liver injury; EAST: blunt spleen injury
- <sub>`genera-294`, draft</sub>

**Let an adult with a watched spleen or liver injury get up and walk today?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Walk today with staff / Sit out of bed today and walk tomorrow / Stay in bed until the count is steady
- *It depends on:* injury grade, blood count trend, pulse when standing, vessel leak on CT, pelvic or leg fractures
- *AI:* ● recommends. Today: early research
- *Guidance to check:* EAST: blunt spleen injury
- <sub>`genera-295`, draft</sub>

**Admit a patient with a seat belt bruise across the belly and a normal CT?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Admit for repeat exams / Observe for some hours with repeat blood tests then discharge / Discharge with return advice
- *It depends on:* Abdominal tenderness, white cells and lactate, scan quality, spine fracture, intoxication or head injury, child or adult
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* WTA: blunt bowel injury
- *Documents:* [Evaluation and management of bowel and mesenteric injuries after blunt trauma: A Western…](https://doi.org/10.1097/ta.0000000000003327) (2021)
- <sub>`genera-106`, checked by an AI acting as a specialist</sub>

**Give spleen-loss vaccines after embolization, or only after the spleen is removed?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Vaccinate after spleen removal only / Vaccinate after embolization too / Test spleen function first
- *It depends on:* Spleen removed or embolized, main artery or branch blocked, spleen tissue left on scan, immune disease, past vaccines, follow-up likely
- *AI:* ● recommends. Today: early research
- *Guidance to check:* EAST: vaccination after spleen embolization; CDC: vaccination without a spleen
- *Documents:* [Vaccination after spleen embolization: A practice management guideline from the Eastern…](https://doi.org/10.1016/j.injury.2022.08.006) (2022)
- <sub>`genera-107`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Bowel emergencies in children</b> (9)</summary>

**Get an urgent contrast study or go straight to surgery for green vomiting in a newborn?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Upper bowel contrast study now / Bowel ultrasound now where staff are skilled, contrast study if unclear / Surgery now / Contrast enema first when low blockage is likely
- *It depends on:* Belly distension or tenderness, blood in stool, shock, X-ray gas pattern, age in days
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: vomiting in infants
- *Documents:* [ACR Appropriateness Criteria® Vomiting in Infants](https://doi.org/10.1016/j.jacr.2020.09.002) (2020)
- *Also faced in:* [Radiology](radiology.md)
- <sub>`genera-021`, checked by an AI acting as a specialist</sub>

**Scan first or go to laparoscopy for heavy painless rectal bleeding in a young child?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Meckel scan first / Laparoscopy without a scan / Upper and lower endoscopy
- *It depends on:* Blood pressure and pulse, hemoglobin fall, age, stool appearance, transfusion need, past intussusception
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`genera-108`, checked by an AI acting as a specialist</sub>

**Operate or watch when malrotation is found by chance in a child with no symptoms?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Planned Ladd operation / Diagnostic laparoscopy, then decide / Watch with family taught warning signs
- *It depends on:* Age, width of the bowel's attachment, certainty of imaging, vague past symptoms, severe heart disease, access to emergency care
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* APSA: intestinal malrotation
- *Documents:* [Asymptomatic malrotation: Diagnosis and surgical management: An American Pediatric Surgical…](https://doi.org/10.1016/j.jpedsurg.2015.06.019) (2015)
- <sub>`genera-109`, checked by an AI acting as a specialist</sub>

**Operate today or correct fluids and blood salts first in a baby with pyloric stenosis?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Correct fluids and operate once blood salts are normal / Operate today when blood salts are already normal / Transfer to a children's surgical center
- *It depends on:* Bicarbonate, chloride, potassium, dehydration signs, urine output, weight
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`genera-057`, checked by an AI acting as a specialist</sub>

**Oral treatment at home, hospital washouts or a stoma for bowel infection in Hirschsprung disease?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Oral antibiotics and fluids with next-day review / Admit for washouts and intravenous antibiotics / Emergency stoma
- *It depends on:* Fever, swollen belly, explosive or bloody stool, shock, X-ray gas pattern, before or after pull-through surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* APSA: Hirschsprung enterocolitis
- *Documents:* [Guidelines for the diagnosis and management of Hirschsprung-associated enterocolitis](https://doi.org/10.1007/s00383-017-4065-8) (2017)
- *Also faced in:* [Pediatrics and newborn care](pediatrics-and-newborn-care.md)
- <sub>`genera-110`, checked by an AI acting as a specialist</sub>

**Place a drain or open the abdomen for perforated bowel in a very preterm baby?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Bedside drain / Laparotomy / Drain then laparotomy if no better
- *It depends on:* Birth weight, likely necrotizing enterocolitis or single perforation, blood pressure support, transfer safety, extent of illness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* APSA: necrotizing enterocolitis
- <sub>`genera-023`, checked by an AI acting as a specialist</sub>

**Repeat the enema or operate when the first enema fails to undo an intussusception?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Delayed repeat enema / Laparoscopic or open reduction / Transfer to pediatric surgical center
- *It depends on:* Peritonitis, stability after first try, partial movement of bowel, hours of symptoms, suspected lead point
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* APSA: intussusception
- <sub>`genera-022`, checked by an AI acting as a specialist</sub>

**Scope, operate or follow by X-ray when a child's swallowed magnets are past the stomach?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Endoscopic or colonoscopic removal / Surgery now / Admit with X-rays every few hours
- *It depends on:* Number of magnets, other metal swallowed, belly pain or vomiting, movement between X-rays, hours since swallowing, free air
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NASPGHAN: magnet ingestion
- <sub>`genera-111`, checked by an AI acting as a specialist</sub>

**Cut out doubtful bowel or plan a second look after untwisting a baby's gut?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Untwist, close temporarily and look again in a day or two / Cut out clearly dead bowel and make stomas / Close for comfort care
- *It depends on:* Color after warming, length of clearly living bowel, perforation, blood pressure support, weeks of gestation, family goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* APSA: intestinal malrotation
- <sub>`genera-112`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Bowel obstruction</b> (9)</summary>

**Go to diagnostic laparoscopy when CT is unclear for belly pain after gastric bypass?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Laparoscopy now / Admit with repeat exam and imaging / Upper endoscopy for ulcer
- *It depends on:* Time since bypass, weight lost, pain after meals, twisted mesentery on CT, pregnancy, lactate
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASMBS: internal hernia after gastric bypass
- *Documents:* [American Society for Metabolic and Bariatric Surgery literature review on prevention,…](https://doi.org/10.1016/j.soard.2023.03.019) (2023)
- <sub>`genera-024`, checked by an AI acting as a specialist</sub>

**Explore or try tube drainage first for small bowel blockage with no past surgery or hernia?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Tube drainage with contrast challenge / Laparoscopy this admission / Settle first, then bowel imaging or scope
- *It depends on:* Cause on CT, closed loop or poor blood flow, age, weight loss or known cancer, prior attacks, contrast challenge result
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* EAST: small bowel obstruction
- <sub>`genera-113`, checked by an AI acting as a specialist</sub>

**Give neostigmine, decompress by scope or operate for a ballooned colon without blockage?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Correct salts, stop slowing drugs and recheck daily / Neostigmine with heart monitoring / Scope decompression / Surgery for dead or perforated bowel
- *It depends on:* Cecal width, days swollen, peritonitis or perforation, slow heart rate or recent heart attack, asthma, kidney function
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCRS: colonic volvulus and pseudo-obstruction; ASGE: acute colonic pseudo-obstruction
- *Documents:* [The American Society of Colon and Rectal Surgeons Clinical Practice Guidelines for the…](https://doi.org/10.1097/dcr.0000000000002159) (2021); [American Society for Gastrointestinal Endoscopy guideline on the role of endoscopy in the…](https://doi.org/10.1016/j.gie.2019.09.007) (2020)
- <sub>`genera-227`, checked by an AI acting as a specialist</sub>

**Join the bowel, make a stoma or do a lesser operation for a twisted cecum?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Resect and join / Resect with end stoma / Untwist and fix in place when resection is too risky
- *It depends on:* Dead or perforated bowel, blood pressure and vasopressors, frailty, nutrition, cecal width, surgeon experience
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCRS: colonic volvulus
- *Documents:* [The American Society of Colon and Rectal Surgeons Clinical Practice Guidelines for the…](https://doi.org/10.1097/dcr.0000000000002159) (2021)
- <sub>`genera-114`, checked by an AI acting as a specialist</sub>

**Operate now or try tube drainage and a contrast challenge for small bowel obstruction?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stomach tube plus contrast challenge / Surgery now / Stomach tube and repeat exams
- *It depends on:* Peritonitis, lactate, closed loop or poor bowel enhancement on CT, prior surgery, hernia, white cells
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* EAST: small bowel obstruction
- *Documents:* [American Association for the Surgery of Trauma emergency general surgery guideline summaries…](https://doi.org/10.1136/tsaco-2018-000281) (2019)
- <sub>`genera-025`, checked by an AI acting as a specialist</sub>

**Untwist a sigmoid volvulus by scope then resect this admission, or operate at once?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Scope untwisting then resection this admission / Emergency resection / Scope untwisting alone when unfit for surgery
- *It depends on:* Peritonitis, lactate, bowel lining seen on scope, CT signs of dead bowel, frailty, prior episodes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCRS: colonic volvulus
- *Documents:* [The American Society of Colon and Rectal Surgeons Clinical Practice Guidelines for the…](https://doi.org/10.1097/dcr.0000000000002159) (2021)
- <sub>`genera-058`, checked by an AI acting as a specialist</sub>

**Remove only the stone, or repair the gallbladder opening too, when a gallstone blocks the bowel?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Remove the stone through the bowel only / Remove the stone and repair the gallbladder opening later / Do both at one operation
- *It depends on:* blood pressure and sepsis, age and heart disease, inflammation around the gallbladder, more stones, dead bowel, surgeon experience
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`genera-267`, draft</sub>

**Keep waiting or operate when an adhesive blockage has not opened after several days?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Operate this admission / Continue tube drainage with a set limit and intravenous feeding / Repeat CT, then decide
- *It depends on:* Days blocked, contrast reaching the colon, tube output, new tenderness or fever, number of past operations, nutrition
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* EAST: small bowel obstruction; AAST: small bowel obstruction
- *Documents:* [American Association for the Surgery of Trauma emergency general surgery guideline summaries…](https://doi.org/10.1136/tsaco-2018-000281) (2019)
- <sub>`genera-115`, checked by an AI acting as a specialist</sub>

**Wait or reoperate for small bowel blockage in the first weeks after abdominal surgery?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Tube drainage with intravenous feeding / Reoperate now / Drain an abscess and re-examine
- *It depends on:* Days since surgery, port-site or internal hernia on CT, poor bowel blood flow, leak or abscess, pain and fever, nutrition
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* EAST: small bowel obstruction
- <sub>`genera-116`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Breast cancer surgery</b> (10)</summary>

**Choose lumpectomy or mastectomy for early breast cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Lumpectomy with radiation planned as needed / Mastectomy with reconstruction offered / Drug treatment first to shrink the tumor
- *It depends on:* Tumor size against breast size, number and spread of tumors, earlier chest radiation, able to have radiation, high-risk gene variant, patient preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: breast cancer
- <sub>`genera-117`, checked by an AI acting as a specialist</sub>

**Do more armpit surgery when one or two sentinel nodes contain cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No more armpit surgery with breast radiation as planned / Node radiation instead of node removal / Full armpit node removal
- *It depends on:* Lumpectomy or mastectomy, planned radiation, tumor size, spread outside the node, nodes felt before surgery, effect on drug choice
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ASCO: sentinel node biopsy in early breast cancer; ASTRO: postmastectomy radiation
- *Documents:* [Sentinel Lymph Node Biopsy in Early-Stage Breast Cancer: ASCO Guideline Update](https://doi.org/10.1200/jco-25-00099) (2025); [Postmastectomy Radiation Therapy: An ASTRO-ASCO-SSO Clinical Practice Guideline](https://doi.org/10.1200/jco-25-01747) (2025)
- <sub>`genera-118`, checked by an AI acting as a specialist</sub>

**Leave out sentinel node biopsy in early breast cancer with normal armpit ultrasound?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Sentinel node biopsy / No armpit surgery / Needle biopsy of suspicious node first
- *It depends on:* Breast-conserving surgery or mastectomy, age and menopause, tumor size and grade, hormone receptor and HER2 status, planned radiation, effect on drug choice
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCO: sentinel node biopsy in early breast cancer
- *Documents:* [Sentinel Lymph Node Biopsy in Early-Stage Breast Cancer: ASCO Guideline Update](https://doi.org/10.1200/jco-25-00099) (2025)
- <sub>`genera-026`, checked by an AI acting as a specialist</sub>

**Offer a second lumpectomy or a mastectomy when cancer returns in a conserved breast?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Mastectomy / Second lumpectomy plus partial breast radiation / Drug treatment first when there is distant spread or it cannot be removed
- *It depends on:* Years since first treatment, tumor size against breast size, receptor type, late radiation damage, spread on staging scans, patient preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: breast cancer
- *Documents:* [Local management of second ipsilateral breast cancer events after primary breast-conserving…](https://doi.org/10.1016/s1470-2045%2826%2900177-4) (2026)
- *Also faced in:* [Oncology](oncology.md)
- <sub>`genera-119`, checked by an AI acting as a specialist</sub>

**Operate on or actively monitor low-risk ductal carcinoma in situ?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Lumpectomy with or without radiation / Mastectomy for widespread disease / Active monitoring with or without hormone tablets
- *It depends on:* Grade, hormone receptor status, dead cells or a lump, extent on imaging, age and other illness, willingness for regular imaging
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Ontario Health: ductal carcinoma in situ; NCCN: breast cancer
- *Documents:* [Active Monitoring With or Without Endocrine Therapy for Low-Risk Ductal Carcinoma In Situ: The…](https://doi.org/10.1001/jama.2024.26698) (2025); [Management of Ductal Carcinoma In Situ: An Ontario Health (Cancer Care Ontario) Clinical…](https://doi.org/10.3390/curroncol31120569) (2024)
- *Also faced in:* [Oncology](oncology.md)
- <sub>`genera-120`, checked by an AI acting as a specialist</sub>

**Operate or use hormone tablets alone for hormone-positive breast cancer in a very frail person?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Lumpectomy under local or light anesthesia / Hormone tablets alone with regular exams / Mastectomy to control a large or ulcerated tumor
- *It depends on:* Life expectancy, estrogen receptor status, tumor size and growth, anesthesia risk, daily function, patient's goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: older adult oncology
- <sub>`genera-121`, checked by an AI acting as a specialist</sub>

**Operate, give chemotherapy first or wait for birth when breast cancer is found in pregnancy?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Surgery now with radiation after birth / Chemotherapy after the first trimester then surgery / Surgery soon after birth when near term
- *It depends on:* Weeks pregnant, stage, receptor and HER2 status, need for radiation, fetal growth, patient's wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: breast cancer
- <sub>`genera-122`, checked by an AI acting as a specialist</sub>

**Remove the healthy breast too when cancer is in one breast?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Operate on the affected breast only / Remove both breasts / Wait for gene test results before deciding
- *It depends on:* High-risk gene variant, family history, earlier chest radiation, outlook from the known cancer, surgical risk, patient's reasons
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Society of Surgical Oncology: contralateral mastectomy
- *Documents:* [Society of Surgical Oncology Breast Disease Site Working Group Statement on Contralateral…](https://doi.org/10.1245/s10434-024-14893-x) (2024)
- <sub>`genera-123`, checked by an AI acting as a specialist</sub>

**Which armpit surgery when drug treatment has cleared nodes that held cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Remove the marked node plus sentinel nodes / Sentinel node biopsy with two tracers / Full armpit node removal
- *It depends on:* Number of nodes involved at diagnosis, armpit exam and ultrasound now, marked node found, number of sentinel nodes removed, cancer left in nodes, planned radiation
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: breast cancer
- <sub>`genera-124`, checked by an AI acting as a specialist</sub>

**Does this lumpectomy edge contain cancer, so more tissue should come out now?**

- *When:* Dose and deliver · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Take a directed extra shave / Close and wait for pathology / Take shaves from all sides
- *It depends on:* Specimen imaging, tumor type, ductal carcinoma in situ, distance to edge, breast size, prior drug treatment
- *AI:* ● recommends. Today: authorized product, such as Claire OCT System
- *Guidance to check:* American Society of Breast Surgeons: lumpectomy margins
- *Documents:* [P250008: FDA Summary of Safety and Effectiveness Data, Claire OCT System](https://www.accessdata.fda.gov/cdrh_docs/pdf25/P250008B.pdf) (2026)
- <sub>`genera-027`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Cancer planning meeting</b> (1)</summary>

**Hold surgery until the tumor board has met, or operate first?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Wait for the meeting / Ask key members by phone today / Operate first for an emergency and discuss after
- *It depends on:* cancer type and stage, would drug treatment come first, bleeding or blockage, date of next meeting, missing test results
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* ACS: cancer program and tumor board standards
- <sub>`genera-316`, draft</sub>

</details>

<details>
<summary><b>Chest injury</b> (13)</summary>

**Look into the airway by scope for a large air leak after chest injury, or keep draining?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Bronchoscopy now for a torn airway / Second drain and suction / Early camera surgery for a lasting lung leak / Open surgery now when the lungs cannot be ventilated
- *It depends on:* Size and timing of leak, lung not expanding, oxygen level and ability to ventilate, air under the skin, coughing blood, days since injury
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* WTA: lung injury
- *Documents:* [Western Trauma Association critical decisions in trauma: Lung injury](https://doi.org/10.1097/ta.0000000000005127) (2026)
- <sub>`genera-125`, checked by an AI acting as a specialist</sub>

**Send home, monitor or order a heart ultrasound after a hard blow to the chest?**

- *When:* Diagnose · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Discharge when ECG and troponin are normal / Monitor in hospital with repeat ECG / Heart ultrasound for low pressure or rhythm trouble
- *It depends on:* New ECG change, troponin, blood pressure, irregular rhythm, sternal fracture, age and known heart disease
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* EAST: blunt cardiac injury; WTA: blunt cardiac injury
- *Documents:* [Screening for blunt cardiac injury: an Eastern Association for the Surgery of Trauma practice…](https://doi.org/10.1097/ta.0b013e318270193a) (2012); [Western Trauma Association critical decisions in trauma: Significant blunt cardiac injury](https://doi.org/10.1097/ta.0000000000004929) (2026)
- <sub>`genera-126`, checked by an AI acting as a specialist</sub>

**Admit an older adult with several rib fractures to ICU, a ward or send home?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Ward with pain control / ICU or step-down unit / Home with early review
- *It depends on:* Number of ribs broken, age, oxygen level, breathing volume or cough strength, lung disease, anticoagulant use
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACS: chest wall injuries; WTA: rib fractures
- *Documents:* [Best Practices Guidelines: Management of Chest Wall Injuries](https://www.facs.org/media/qdgliayt/2025_tr_bestpracticesguidelines_chest-wall.pdf) (2025); [Non-surgical management and analgesia strategies for older adults with multiple rib fractures:…](https://doi.org/10.1097/ta.0000000000003830) (2023)
- *Also faced in:* [Emergency medicine](emergency-medicine.md)
- <sub>`genera-028`, checked by an AI acting as a specialist</sub>

**Fix broken ribs surgically or continue pain control and breathing support?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Pain control without surgery / Surgical fixation within days / Fixation if ventilator weaning fails
- *It depends on:* Flail segment, displacement, ventilator need, pain despite nerve block, lung bruising, age
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* EAST: rib fracture fixation; ACS: chest wall injuries
- *Documents:* [Best Practices Guidelines: Management of Chest Wall Injuries](https://www.facs.org/media/qdgliayt/2025_tr_bestpracticesguidelines_chest-wall.pdf) (2025); [Chest Wall Injury Society guidelines for surgical stabilization of rib fractures: Indications,…](https://doi.org/10.1097/ta.0000000000004750) (2025)
- *Also faced in:* [Heart, chest and vascular surgery](heart-chest-and-vascular-surgery.md)
- <sub>`genera-029`, checked by an AI acting as a specialist</sub>

**Place a chest tube or watch a small pneumothorax or hemothorax seen only on CT?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch with repeat chest X-ray / Small-bore chest drain / Large-bore chest tube
- *It depends on:* Size on CT, breathing effort and oxygen level, planned ventilator or air transport, blood in the chest, number of rib fractures, ability to recheck
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* EAST: pneumothorax and hemothorax; ACS: chest wall injuries
- *Documents:* [Evaluation and management of traumatic pneumothorax: A Western Trauma Association critical…](https://doi.org/10.1097/ta.0000000000003411) (2022)
- <sub>`genera-059`, checked by an AI acting as a specialist</sub>

**Place a small pigtail drain or a large chest tube for blood in the chest?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Small pigtail drain / Large chest tube / Drain with washout of the chest at insertion
- *It depends on:* Blood pressure, amount and age of blood, arrest or emergency placement, clot on CT, operator skill, planned ventilation
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* EAST: hemothorax; WTA: hemothorax
- *Documents:* [Western Trauma Association critical decisions in trauma: Traumatic hemothorax](https://doi.org/10.1097/ta.0000000000005207) (2026); [Management of simple and retained hemothorax: A practice management guideline from the Eastern…](https://doi.org/10.1016/j.amjsurg.2020.11.032) (2021)
- <sub>`genera-127`, checked by an AI acting as a specialist</sub>

**Which nerve block for painful broken ribs in a patient on a blood thinner?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Chest wall plane block / Paravertebral block / Epidural after a safe drug-free interval / Drugs by mouth or vein without a block
- *It depends on:* Drug and last dose, clotting tests and platelets, number and site of ribs, spine fracture, breathing volume, blood pressure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACS: chest wall injuries
- *Documents:* [Best Practices Guidelines: Management of Chest Wall Injuries](https://www.facs.org/media/qdgliayt/2025_tr_bestpracticesguidelines_chest-wall.pdf) (2025)
- <sub>`genera-128`, checked by an AI acting as a specialist</sub>

**Open the chest for bleeding when a chest tube keeps draining blood after injury?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Open or keyhole chest surgery now / Correct clotting, give blood and watch output / CT angiography then embolize
- *It depends on:* Blood out at insertion and per hour, blood pressure response, transfusion need, clotting, mechanism, blood left on X-ray
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* WTA: hemothorax
- *Documents:* [Western Trauma Association critical decisions in trauma: Traumatic hemothorax](https://doi.org/10.1097/ta.0000000000005207) (2026)
- <sub>`genera-129`, checked by an AI acting as a specialist</sub>

**Remove the chest tube today or leave it in after injury?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Remove today and repeat X-ray / Keep on water seal and recheck tomorrow / Clamp trial with X-ray before removal
- *It depends on:* Drainage in the last day, air leak, lung expanded on X-ray, ventilator use, fluid color, reason it was placed
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACS: chest wall injuries; WTA: hemothorax
- *Documents:* [Best Practices Guidelines: Management of Chest Wall Injuries](https://www.facs.org/media/qdgliayt/2025_tr_bestpracticesguidelines_chest-wall.pdf) (2025)
- <sub>`genera-130`, checked by an AI acting as a specialist</sub>

**Which treatment for blood left in the chest after the first chest tube?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Early camera surgery / Second drain / Clot-dissolving drug through the drain / Watch a small amount
- *It depends on:* Volume on CT, days since injury, fever or infection signs, breathing, fitness for one-lung anesthesia, bleeding risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* EAST: hemothorax; WTA: hemothorax
- *Documents:* [Western Trauma Association critical decisions in trauma: Traumatic hemothorax](https://doi.org/10.1097/ta.0000000000005207) (2026); [Management of simple and retained hemothorax: A practice management guideline from the Eastern…](https://doi.org/10.1016/j.amjsurg.2020.11.032) (2021)
- <sub>`genera-131`, checked by an AI acting as a specialist</sub>

**Move a ward patient with broken ribs to ICU when breathing volumes fall?**

- *When:* Monitor · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Move to ICU or step-down now / Improve pain relief on the ward and recheck within hours / Stay on the ward with closer checks
- *It depends on:* measured breath volume trend, oxygen need, cough strength, pain control, age, number of broken ribs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* EAST: older adults with rib fractures; Chest Wall Injury Society: rib fracture care
- <sub>`genera-305`, draft</sub>

**Take the chest tube off suction and onto water seal today?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Change to water seal today / Stay on suction another day / Repeat the X-ray, then decide
- *It depends on:* air leak, lung position on X-ray, daily drainage, breathing machine in use, days since placement
- *AI:* ● recommends. Today: early research
- *Guidance to check:* WTA: traumatic pneumothorax
- <sub>`genera-306`, draft</sub>

**Which step first when a chest tube slips out or comes apart on the ward?**

- *When:* Monitor · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Reconnect or place the end in sterile water and call the doctor / Cover the site, watch closely and get an urgent X-ray / Call the emergency team and prepare a new tube
- *It depends on:* breathing and oxygen, air leak before it happened, on a breathing machine or not, tube out or only disconnected, time since placement
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* Local policy
- <sub>`genera-307`, draft</sub>

</details>

<details>
<summary><b>Clot prevention after injury</b> (2)</summary>

**Dose the clot-prevention shot by weight, by set dose or by blood level after major injury?**

- *When:* Dose and deliver · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Set starting dose / Weight-based starting dose / Start, then adjust by a blood level
- *It depends on:* body weight, kidney function, brain or spine bleeding, blood count trend, leg or pelvic fractures
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACS: clot prevention after trauma; AAST: clot prevention after trauma
- *Documents:* [American Association for the Surgery of Trauma/American College of Surgeons-Committee on…](https://doi.org/10.1097/TA.0000000000003475) (2022)
- <sub>`genera-292`, draft</sub>

**Give tonight's clot-prevention shot when surgery is planned for tomorrow?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Give it on time / Give it earlier this evening / Skip it, use leg compression and restart after surgery
- *It depends on:* time of surgery, type of operation, spinal or epidural planned, kidney function, clot risk, doses already missed
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACS: clot prevention after trauma; ASRA: blood thinners and spinal or epidural block
- <sub>`genera-293`, draft</sub>

</details>

<details>
<summary><b>Colitis and Crohn's surgery</b> (4)</summary>

**Build an ileal pouch in two stages or three for ulcerative colitis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Three stages with colon removal first / Two stages with a temporary ileostomy / Permanent ileostomy without a pouch
- *It depends on:* Emergency or planned surgery, steroid dose, recent biologic, nutrition and anemia, certainty it is not Crohn's, fertility plans
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCRS: ulcerative colitis surgery
- *Documents:* [The American Society of Colon and Rectal Surgeons Clinical Practice Guidelines for the…](https://doi.org/10.1097/dcr.0000000000002037) (2021)
- <sub>`genera-132`, checked by an AI acting as a specialist</sub>

**Delay bowel surgery to taper steroids or let a biologic wear off?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Operate on time and add a protective stoma if risk is high / Delay to lower steroids and improve nutrition / Operate now for emergency
- *It depends on:* Urgency, steroid dose, drug and last dose date, albumin and weight loss, abscess, anemia
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCRS: Crohn's disease surgery; ASCRS: ulcerative colitis surgery
- *Documents:* [The American Society of Colon and Rectal Surgeons Clinical Practice Guidelines for the…](https://doi.org/10.1097/dcr.0000000000002037) (2021); [The American Society of Colon and Rectal Surgeons Clinical Practice Guidelines for the…](https://doi.org/10.1097/dcr.0000000000001716) (2020)
- <sub>`genera-133`, checked by an AI acting as a specialist</sub>

**Remove the colon or continue scope checks when colitis biopsies show dysplasia?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Remove by scope and repeat colonoscopy soon / Remove the whole colon and rectum / Repeat dye-spray colonoscopy at an expert center
- *It depends on:* Low or high grade, visible or invisible, removed completely, second pathologist agrees, bile duct disease, number of sites
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCRS: ulcerative colitis surgery; AGA: dysplasia in inflammatory bowel disease
- *Documents:* [The American Society of Colon and Rectal Surgeons Clinical Practice Guidelines for the…](https://doi.org/10.1097/dcr.0000000000002037) (2021); [The American Society of Colon and Rectal Surgeons Clinical Practice Guidelines for the…](https://doi.org/10.1097/dcr.0000000000001716) (2020)
- <sub>`genera-134`, checked by an AI acting as a specialist</sub>

**Stretch, widen or remove a narrowed bowel segment in Crohn's disease?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Balloon stretch by scope / Surgical widening that keeps the bowel / Remove the segment / Drug treatment first when mostly inflamed
- *It depends on:* Length and number of narrowings, reachable by scope, abscess or fistula, active inflammation, bowel already removed, chance of cancer
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCRS: Crohn's disease surgery
- *Documents:* [The American Society of Colon and Rectal Surgeons Clinical Practice Guidelines for the…](https://doi.org/10.1097/dcr.0000000000001716) (2020)
- <sub>`genera-135`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Colon and rectal cancer</b> (10)</summary>

**Is local removal through the anus enough for this early rectal cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Local removal and close surveillance / Rectal removal with its nodes / Local removal plus chemoradiation
- *It depends on:* Depth on MRI or ultrasound, size, grade, invasion of vessels or nerves, edges of the specimen, fitness for major surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCRS: rectal cancer
- *Documents:* [The American Society of Colon and Rectal Surgeons Clinical Practice Guidelines for the…](https://doi.org/10.1097/dcr.0000000000001762) (2020); [Radiation Therapy for Rectal Cancer: An ASTRO Clinical Practice Guideline Focused Update](https://doi.org/10.1016/j.prro.2024.11.003) (2025)
- <sub>`genera-136`, checked by an AI acting as a specialist</sub>

**Offer watch and wait instead of removing the rectum after a complete clinical response?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch and wait with close surveillance / Rectal removal / Local removal of the scar
- *It depends on:* Scope and finger exam findings, MRI response, starting tumor stage, ability to attend close surveillance, distance from anal muscle, patient preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCRS: rectal cancer; NCCN: rectal cancer
- *Documents:* [The American Society of Colon and Rectal Surgeons Clinical Practice Guidelines for the…](https://doi.org/10.1097/dcr.0000000000003057) (2024); [Management of Locally Advanced Rectal Cancer: ASCO Guideline](https://doi.org/10.1200/jco.24.01160) (2024); [Radiation Therapy for Rectal Cancer: An ASTRO Clinical Practice Guideline Focused Update](https://doi.org/10.1016/j.prro.2024.11.003) (2025)
- *Also faced in:* [Oncology](oncology.md)
- <sub>`genera-061`, checked by an AI acting as a specialist</sub>

**Remove a segment or most of the colon for cancer in Lynch syndrome or with two tumors?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Remove one segment with yearly colonoscopy / Remove most of the colon and join to the rectum / Two separate segment removals
- *It depends on:* Which Lynch gene, age, sites of tumors, bowel control, willingness for yearly scopes, uterine or other cancer risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCRS: colon cancer
- *Documents:* [The American Society of Colon and Rectal Surgeons Clinical Practice Guidelines for the…](https://doi.org/10.1097/dcr.0000000000002323) (2022)
- <sub>`genera-138`, checked by an AI acting as a specialist</sub>

**Remove the bowel segment when a polyp taken out by scope contains cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Surveillance with an early repeat scope / Bowel resection with nodes / Further removal by scope or through the anus
- *It depends on:* Edge distance, depth of invasion, grade, vessel invasion, tumor budding, removed whole or in pieces, fitness for surgery
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ASCRS: colon cancer; US Multi-Society Task Force: malignant colorectal polyps
- *Documents:* [The American Society of Colon and Rectal Surgeons Clinical Practice Guidelines for the…](https://doi.org/10.1097/dcr.0000000000002323) (2022); [Endoscopic Recognition and Management Strategies for Malignant Colorectal Polyps:…](https://doi.org/10.1053/j.gastro.2020.08.050) (2020)
- <sub>`genera-139`, checked by an AI acting as a specialist</sub>

**Resect, stent or divert an obstructing left colon cancer that may be curable?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Resect now with or without joining the bowel / Stent as a bridge to planned surgery / Diverting stoma then staged resection
- *It depends on:* Cecal width and tenderness, perforation signs, spread on CT, tumor site and length, frailty, endoscopist with stent skill
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCRS: colon cancer
- *Documents:* [The American Society of Colon and Rectal Surgeons Clinical Practice Guidelines for the…](https://doi.org/10.1097/dcr.0000000000002323) (2022)
- <sub>`genera-060`, checked by an AI acting as a specialist</sub>

**Remove the bowel tumor first when colon cancer has spread but causes no blockage or bleeding?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Chemotherapy first with the tumor left in place / Remove the bowel tumor first / Plan removal of both tumor and spread
- *It depends on:* spread removable or not, symptoms, scope passes the tumor, anemia, fitness, response to chemotherapy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCO: metastatic colorectal cancer; NCCN: colon cancer
- <sub>`genera-271`, draft</sub>

**Add a temporary diverting stoma to a low rectal join?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Diverting loop ileostomy / No stoma with close watching / End colostomy without a join
- *It depends on:* Height of join above the anus, prior radiation, air leak test, blood supply check, steroids or malnutrition, male sex and narrow pelvis
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCRS: rectal cancer
- *Documents:* [The American Society of Colon and Rectal Surgeons Clinical Practice Guidelines for the…](https://doi.org/10.1097/dcr.0000000000001762) (2020)
- <sub>`genera-062`, checked by an AI acting as a specialist</sub>

**Use robotic, laparoscopic or open surgery for a planned bowel cancer operation?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Laparoscopic / Robotic / Open
- *It depends on:* tumor site and growth into nearby organs, past belly surgery, body mass index, narrow pelvis, heart and lung fitness, surgeon volume with each method
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCRS: colon cancer; ASCRS: rectal cancer
- <sub>`genera-272`, draft</sub>

**Close the temporary ileostomy early, on schedule or after chemotherapy ends?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Close in the usual two to three month window / Close early within weeks when the join is proven healed / Wait until chemotherapy ends
- *It depends on:* Leak test by scope or contrast study, chemotherapy plan, dehydration or skin problems, nutrition, narrowing at the join, expected bowel control
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCRS: ostomy surgery
- *Documents:* [The American Society of Colon and Rectal Surgeons Clinical Practice Guidelines for Ostomy…](https://doi.org/10.1097/dcr.0000000000002498) (2022)
- <sub>`genera-140`, checked by an AI acting as a specialist</sub>

**Plan frequent, standard or no follow-up scans after curative bowel cancer surgery?**

- *When:* Hand over and follow up · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Regular CT, CEA and colonoscopy for about five years / Colonoscopy only for early stage / Stop scans when relapse would not be treated
- *It depends on:* stage, high-risk pathology, fitness for treating a relapse, CEA before surgery, complete colonoscopy done, age and wishes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCRS: colorectal cancer surveillance; NCCN: colon cancer
- <sub>`genera-276`, draft</sub>

</details>

<details>
<summary><b>Crush injury and mass casualty</b> (3)</summary>

**Add bicarbonate, start dialysis or stay with fluids when crushed muscle threatens the kidneys?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* High-volume fluids alone / Fluids plus bicarbonate for severe acidosis only / Dialysis for dangerous potassium or fluid overload
- *It depends on:* Potassium and ECG, urine output and color, creatine kinase trend, acidosis, lung fluid, fluid given so far
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* EAST: rhabdomyolysis
- *Documents:* [Management of rhabdomyolysis: A practice management guideline from the Eastern Association for…](https://doi.org/10.1016/j.amjsurg.2021.11.022) (2022)
- <sub>`genera-141`, checked by an AI acting as a specialist</sub>

**Give intravenous fluid before freeing a crushed, trapped limb, or free it at once?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Fluid before and during release / Free at once and start fluid straight after / Delay release briefly for potassium treatment
- *It depends on:* Hours trapped, amount of muscle crushed, vein or bone access, scene danger, external bleeding, ECG signs of high potassium
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`genera-142`, checked by an AI acting as a specialist</sub>

**Limit each casualty to short damage control surgery when blood and staff run short?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Short damage control operations for all who need surgery / Full repair when supplies allow / Transfer after bleeding control / Comfort care when survival is unlikely
- *It depends on:* Casualties still waiting, blood stock, operating rooms and staff, chance of survival, transfer options, time to next wave
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`genera-143`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Diverticulitis</b> (6)</summary>

**Drain a diverticular abscess or treat with antibiotics alone?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Antibiotics alone with repeat exam / Drain through the skin plus antibiotics / Surgery when unstable or not improving
- *It depends on:* Abscess size, safe path for a needle, fever or sepsis, response over two to three days, immune suppression, anticoagulant use
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCRS: left-sided diverticulitis; SIS: intra-abdominal infection
- *Documents:* [The American Society of Colon and Rectal Surgeons Clinical Practice Guidelines for the…](https://doi.org/10.1097/dcr.0000000000004382) (2026); [The Surgical Infection Society Guidelines on the Management of Intra-Abdominal Infection: 2024…](https://doi.org/10.1089/sur.2024.137) (2024)
- <sub>`genera-144`, checked by an AI acting as a specialist</sub>

**Offer planned colon removal after recovery from diverticulitis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch without surgery / Elective resection / Manage symptoms and review
- *It depends on:* Abscess, fistula or narrowing, number and severity of attacks, ongoing symptoms, immune suppression, patient preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCRS: left-sided diverticulitis; SAGES: diverticulitis
- *Documents:* [The American Society of Colon and Rectal Surgeons Clinical Practice Guidelines for the…](https://doi.org/10.1097/dcr.0000000000004382) (2026)
- <sub>`genera-031`, checked by an AI acting as a specialist</sub>

**Operate early or treat with drugs for diverticulitis in a transplant or steroid patient?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Admit for intravenous antibiotics and close surgical review / Drain an abscess plus antibiotics / Operate now / Recover then plan early elective resection
- *It depends on:* Perforation or abscess on CT, steroid and transplant drug doses, days without improvement, white cells unreliable, kidney function, number of attacks
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCRS: left-sided diverticulitis
- *Documents:* [The American Society of Colon and Rectal Surgeons Clinical Practice Guidelines for the…](https://doi.org/10.1097/dcr.0000000000004382) (2026)
- <sub>`genera-145`, checked by an AI acting as a specialist</sub>

**Wash out or resect when perforated diverticulitis shows pus but no stool in the abdomen?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Remove the diseased bowel / Laparoscopic washout with drains / Damage control with a planned second look
- *It depends on:* Pus or stool seen, visible hole, blood pressure and organ failure, immune suppression, chance of hidden cancer, surgeon experience
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCRS: left-sided diverticulitis; SAGES: diverticulitis
- *Documents:* [The American Society of Colon and Rectal Surgeons Clinical Practice Guidelines for the…](https://doi.org/10.1097/dcr.0000000000004382) (2026)
- <sub>`genera-146`, checked by an AI acting as a specialist</sub>

**Rejoin the bowel or make an end stoma after resecting perforated diverticulitis?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Rejoin with or without a diverting stoma / End stoma / Damage control and second look
- *It depends on:* Blood pressure and vasopressors, stool contamination, immune suppression, nutrition, surgeon experience, frailty
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCRS: left-sided diverticulitis
- *Documents:* [The American Society of Colon and Rectal Surgeons Clinical Practice Guidelines for the…](https://doi.org/10.1097/dcr.0000000000004382) (2026)
- <sub>`genera-032`, checked by an AI acting as a specialist</sub>

**Book a colonoscopy after recovery from diverticulitis?**

- *When:* Hand over and follow up · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Colonoscopy after about six to eight weeks / No colonoscopy when a recent good one exists / Repeat CT when colonoscopy is unsafe
- *It depends on:* Date and quality of last colonoscopy, abscess or other complication, mass or shoulder on CT, bleeding or weight loss, age, frailty
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCRS: left-sided diverticulitis; AGA: colonic diverticulitis
- *Documents:* [The American Society of Colon and Rectal Surgeons Clinical Practice Guidelines for the…](https://doi.org/10.1097/dcr.0000000000004382) (2026)
- <sub>`genera-147`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Eating after surgery</b> (1)</summary>

**Let the patient eat solid food tonight after bowel surgery, or stay on liquids?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Offer solid food tonight / Liquids tonight and food tomorrow / Nothing by mouth until reviewed
- *It depends on:* nausea or vomiting, belly swelling, type of join or repair, alertness, swallowing safety
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCRS: enhanced recovery after colon surgery; SAGES: enhanced recovery after colon surgery
- *Documents:* [Clinical practice guidelines for enhanced recovery after colon and rectal surgery from the…](https://doi.org/10.1007/s00464-022-09758-x) (2023)
- <sub>`genera-300`, draft</sub>

</details>

<details>
<summary><b>Emergency surgery queue</b> (3)</summary>

**Which emergency patient goes next when two need the only free operating room?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Operate first on the patient closest to harm / Open a second room or call in another team / Hold one safely with antibiotics, drainage or blood and operate in turn / Transfer one patient
- *It depends on:* hours left before each patient's safe limit, blood pressure and signs of sepsis, bleeding or blocked blood supply, expected length of each operation, what can safely hold each patient, time to open another room
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* WSES: timing in acute care surgery
- *Documents:* [The new timing in acute care surgery (new TACS) classification: a WSES Delphi consensus study](https://doi.org/10.1186/s13017-023-00499-3) (2023)
- <sub>`genera-277`, draft</sub>

**Interrupt the planned list for this emergency, or wait for the next free room?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Use the next room that opens, moving a planned patient / Wait with set rechecks and a latest start time / Open an extra room
- *It depends on:* safe limit for the emergency, trend in vital signs, time until a room frees up, urgency of the planned patient who would be moved, whether that patient was canceled before, staff and equipment needed
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* WSES: timing in acute care surgery
- *Documents:* [The new timing in acute care surgery (new TACS) classification: a WSES Delphi consensus study](https://doi.org/10.1186/s13017-023-00499-3) (2023)
- <sub>`genera-278`, draft</sub>

**Move a patient up the emergency surgery list because they are getting worse while waiting?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Operate now / Move up and recheck within the hour / Keep the place and recheck at a set time / Return to the surgeon to rethink the plan
- *It depends on:* heart rate and blood pressure trend, lactate, pain that is spreading or worsening, urine output, hours waited against the safe limit, new imaging
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* WSES: timing in acute care surgery
- *Documents:* [The new timing in acute care surgery (new TACS) classification: a WSES Delphi consensus study](https://doi.org/10.1186/s13017-023-00499-3) (2023)
- <sub>`genera-279`, draft</sub>

</details>

<details>
<summary><b>Gallbladder disease</b> (13)</summary>

**Remove a gallbladder with silent stones because of another risk?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Watch and teach warning signs / Planned laparoscopic removal / Remove during another planned operation
- *It depends on:* Sickle cell disease, planned organ transplant, wall calcium pattern, very large stone, polyp with stones, other planned belly surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SAGES: laparoscopic biliary tract surgery; NIH: sickle cell disease
- <sub>`genera-148`, checked by an AI acting as a specialist</sub>

**Clear the bile duct before gallbladder removal, or image the duct during the operation?**

- *When:* Choose tests · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Gallbladder removal with duct imaging, and stone clearance if found / MRI or endoscopic ultrasound of the bile ducts first / Endoscopic duct clearance first
- *It depends on:* Bilirubin level, duct width on ultrasound, stone seen in duct, cholangitis, liver enzyme trend, pancreatitis
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ASGE: suspected bile duct stones; SAGES: bile duct imaging during surgery
- *Documents:* [SAGES guidelines for the use of intraoperative imaging of the common bile duct](https://doi.org/10.1007/s00464-025-12142-0) (2025)
- <sub>`genera-063`, checked by an AI acting as a specialist</sub>

**Remove, rescan or stop following a gallbladder polyp?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* No follow-up / Repeat ultrasound / Laparoscopic removal
- *It depends on:* Polyp size and growth, wide base or nearby wall thickening, age, primary sclerosing cholangitis, symptoms or stones, fitness for surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Society of Radiologists in Ultrasound: gallbladder polyps
- *Documents:* [Management of Incidentally Detected Gallbladder Polyps: Society of Radiologists in Ultrasound…](https://doi.org/10.1148/radiol.213079) (2022); [Management and follow-up of gallbladder polyps: updated joint guidelines between the ESGAR,…](https://doi.org/10.1007/s00330-021-08384-w) (2022)
- <sub>`genera-149`, checked by an AI acting as a specialist</sub>

**Drain, remove or keep treating the gallbladder in an ICU patient without stones?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Drain through the skin / Laparoscopic removal / Endoscopic drainage / Antibiotics and repeat imaging within a day
- *It depends on:* Ultrasound or CT signs, gangrene or perforation, vasopressors, clotting, other source of sepsis, days without eating
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: right upper quadrant pain
- <sub>`genera-150`, checked by an AI acting as a specialist</sub>

**Operate now or wait until after birth for gallbladder disease in pregnancy?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Laparoscopic removal now / Supportive care and removal after birth / Endoscopic duct clearance, then removal
- *It depends on:* Trimester, acute cholecystitis or repeated pain, duct stone or pancreatitis, weight loss, signs of early labor, past admissions
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SAGES: laparoscopy in pregnancy
- *Documents:* [SAGES guidelines for the use of laparoscopy during pregnancy](https://doi.org/10.1007/s00464-024-10810-1) (2024)
- <sub>`genera-151`, checked by an AI acting as a specialist</sub>

**Operate, drain or avoid surgery for acute cholecystitis in a patient with cirrhosis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Laparoscopic removal, partial if unsafe / Endoscopic stent drainage / Antibiotics and transplant center advice
- *It depends on:* Liver severity score, ascites, platelet count and varices, transplant candidate, sepsis, INR and bilirubin
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AGA: surgery in cirrhosis
- *Documents:* [ACG Clinical Guideline: Perioperative Risk Assessment and Management in Patients With Cirrhosis](https://doi.org/10.14309/ajg.0000000000003616) (2025)
- <sub>`genera-152`, checked by an AI acting as a specialist</sub>

**Remove the gallbladder this admission or drain it in a high-risk adult with acute cholecystitis?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Early laparoscopic removal / Drainage through skin or endoscope / Antibiotics then delayed surgery
- *It depends on:* Organ failure, frailty, days of symptoms, anticoagulant use, sepsis, expected survival
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AAST: acute cholecystitis; AGA: endoscopic gallbladder drainage
- *Documents:* [American Association for the Surgery of Trauma emergency general surgery guideline summaries…](https://doi.org/10.1136/tsaco-2018-000281) (2019)
- <sub>`genera-033`, checked by an AI acting as a specialist</sub>

**Remove the gallbladder this admission or weeks later after gallstone pancreatitis?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Remove before discharge after a mild attack / Delay until collections settle after a severe attack / Endoscopic duct opening when unfit for surgery
- *It depends on:* Pancreatitis severity, organ failure, fluid collections on CT, bilirubin trend, pain gone and eating, fitness for anesthesia
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACG: acute pancreatitis; AAST: acute pancreatitis
- *Documents:* [American Association for the Surgery of Trauma emergency general surgery guideline summaries…](https://doi.org/10.1136/tsaco-2018-000281) (2019); [American College of Gastroenterology Guidelines: Management of Acute Pancreatitis](https://doi.org/10.14309/ajg.0000000000002645) (2024)
- *Also faced in:* [Gastroenterology and liver](gastroenterology-and-liver.md)
- <sub>`genera-034`, checked by an AI acting as a specialist</sub>

**Cut the cystic duct now or bail out when the safe view is not fully seen?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue dissection with bile duct imaging / Partial gallbladder removal / Convert to open / Drain and stop
- *It depends on:* Two structures only, cleared triangle, gallbladder lifted off liver bed, inflammation, bleeding, second surgeon available
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SAGES: safe cholecystectomy
- *Documents:* [Safe cholecystectomy multi-society practice guideline and state-of-the-art consensus…](https://doi.org/10.1007/s00464-020-07568-7) (2020)
- <sub>`genera-035`, checked by an AI acting as a specialist</sub>

**Repair a major bile duct injury early or after a planned delay?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Drain and delay until inflammation settles / Early repair at a specialist center / Endoscopic or radiology treatment first
- *It depends on:* Days since injury, sepsis controlled, bile leak drained, artery injury, duct level and width, nutrition
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SAGES: bile duct injury; AHPBA: bile duct injury
- *Documents:* [SAGES-AHPBA 2025 guideline for the surgical management of bile duct injury following…](https://doi.org/10.1007/s00464-025-12352-6) (2026)
- <sub>`genera-153`, checked by an AI acting as a specialist</sub>

**Drain, stent or reoperate for pain and fever in the days after gallbladder removal?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* CT or ultrasound now, then drain a collection / Endoscopic stent for a proven leak / Reoperate now for peritonitis with shock
- *It depends on:* Peritonitis, blood pressure, fluid collection on scan, bile in drain, bilirubin trend, day after surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`genera-154`, checked by an AI acting as a specialist</sub>

**Repair a bile duct injury locally or refer to a liver and bile duct surgeon?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Drain and refer to a specialist center / Endoscopic stent for a small side leak / Repair now only if a bile duct surgeon is present
- *It depends on:* Injury level, time since surgery, sepsis or bile leak, artery injury, local expertise
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SAGES: bile duct injury; AHPBA: bile duct injury
- *Documents:* [SAGES-AHPBA 2025 guideline for the surgical management of bile duct injury following…](https://doi.org/10.1007/s00464-025-12352-6) (2026); [Safe cholecystectomy multi-society practice guideline and state-of-the-art consensus…](https://doi.org/10.1007/s00464-020-07568-7) (2020)
- <sub>`genera-036`, checked by an AI acting as a specialist</sub>

**Remove the gallbladder, take out the tube or keep draining after a cholecystostomy?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Planned gallbladder removal / Take out the tube when the duct is open / Swap for an endoscopic stent / Keep the tube with exchanges
- *It depends on:* Fitness for surgery now, tube study showing an open duct, remaining stones, expected survival, tube problems, patient preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AGA: endoscopic gallbladder drainage
- <sub>`genera-155`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Going home after surgery</b> (8)</summary>

**Admit, observe or send home a patient who returns with vomiting days after belly surgery?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Admit to surgery / Observe with fluids for some hours / Home with a call tomorrow
- *It depends on:* able to keep fluids down, belly swelling and pain, pulse and fever, blood tests, scan result, distance from hospital
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`genera-324`, draft</sub>

**Take out the skin staples or stitches today, or leave them longer?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Remove all today / Remove every other one and tape / Leave and recheck in days
- *It depends on:* days since surgery, body site and tension, redness or gaping, steroids or poor nutrition, diabetes
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* Local policy
- <sub>`genera-321`, draft</sub>

**Continue clot-preventing injections for four weeks after abdominal cancer surgery?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop at discharge / Continue low molecular weight heparin for four weeks / Switch to an oral anticoagulant for four weeks
- *It depends on:* Cancer operation, clot risk score, prior clot, bleeding risk, kidney function, mobility
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ASCO: venous thromboembolism in cancer; ASCRS: venous thromboembolism prevention
- *Documents:* [The American Society of Colon and Rectal Surgeons Clinical Practice Guidelines for the…](https://doi.org/10.1097/dcr.0000000000002975) (2023)
- <sub>`genera-064`, checked by an AI acting as a specialist</sub>

**Discharge early after colon surgery or keep another night?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home with next-day call / Stay another night / Home with remote monitoring
- *It depends on:* Eating and drinking, pain on tablets, walking, C-reactive protein, vital signs, home support
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCRS: enhanced recovery after colorectal surgery
- *Documents:* [Clinical practice guidelines for enhanced recovery after colon and rectal surgery from the…](https://doi.org/10.1007/s00464-022-09758-x) (2023)
- <sub>`genera-037`, checked by an AI acting as a specialist</sub>

**Send the patient home with an opioid or non-opioid pain relief only?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Non-opioid tablets only / Small opioid supply plus non-opioids / Suzetrigine plus non-opioids
- *It depends on:* Opioid use in last day in hospital, procedure, prior opioid use or addiction, sleep apnea, kidney function, drug interactions
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: opioid prescribing for pain; FDA: Journavx label
- *Also faced in:* [Anesthesia and pain](anesthesia-and-pain.md), [Emergency medicine](emergency-medicine.md), [Medication safety and care transitions](medication-safety-and-care-transitions.md)
- <sub>`genera-038`, checked by an AI acting as a specialist</sub>

**Send home the same day after keyhole appendix or gallbladder removal?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home the same day with a next-day call / Overnight stay / Admit for antibiotics or a drain
- *It depends on:* perforation or difficult surgery, pain and vomiting control, heart or lung disease, time of day, bleeding risk, adult at home
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SAGES: laparoscopic biliary tract surgery; SAGES: appendicitis
- <sub>`genera-275`, draft</sub>

**See a worried patient about a surgical wound today, by photo or at the planned visit?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Same-day visit / Photo or video review today / Keep the planned visit with clear warning signs
- *It depends on:* fever, spreading redness or pus, days since surgery, mesh or implant, pain trend, able to send a photo
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: surgical site infection; ACS: wound care after surgery
- <sub>`genera-322`, draft</sub>

**Who can skip the clinic visit after simple hernia, appendix or gallbladder surgery?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Phone or video check / Clinic visit / Visit only if the patient asks
- *It depends on:* course in hospital, tissue report back, wound worries, drain or stitches to remove, access to phone, language
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`genera-323`, draft</sub>

</details>

<details>
<summary><b>Hemorrhoids, fissure and prolapse</b> (5)</summary>

**Bring in tonight a patient with pain, fever or trouble passing urine after hemorrhoid banding?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Emergency exam with antibiotics and surgical review / Same-day clinic exam and band removal / Home advice with next-day call for mild ache only
- *It depends on:* Days since banding, rising pain, fever, urine retention, immune suppression, spreading redness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCRS: hemorrhoids
- *Documents:* [The American Society of Colon and Rectal Surgeons Clinical Practice Guidelines for the…](https://doi.org/10.1097/dcr.0000000000003276) (2024)
- <sub>`genera-156`, checked by an AI acting as a specialist</sub>

**Band or surgically remove hemorrhoids that still bleed or slip down despite fiber?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Rubber band ligation / Surgical removal / Injection treatment when bleeding risk is high / Tying off the arteries in surgery
- *It depends on:* Degree of slipping, bleeding and anemia, external part, anticoagulant that cannot be stopped, immune suppression, earlier banding
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCRS: hemorrhoids
- *Documents:* [The American Society of Colon and Rectal Surgeons Clinical Practice Guidelines for the…](https://doi.org/10.1097/dcr.0000000000003276) (2024)
- <sub>`genera-157`, checked by an AI acting as a specialist</sub>

**Cut out a clotted external hemorrhoid or let it settle?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Remove the clot and overlying skin under local anesthetic / Pain relief, stool softener and time / Operating room for mixed or dead tissue
- *It depends on:* Hours since pain began, pain severity, skin breakdown or bleeding, anticoagulant use, immune suppression, pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCRS: hemorrhoids
- *Documents:* [The American Society of Colon and Rectal Surgeons Clinical Practice Guidelines for the…](https://doi.org/10.1097/dcr.0000000000003276) (2024)
- <sub>`genera-158`, checked by an AI acting as a specialist</sub>

**Move from cream to botulinum toxin or muscle-cutting surgery for a chronic anal fissure?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Another cream course plus fiber / Botulinum toxin injection / Cut part of the inner sphincter / Flap repair when leakage risk is high
- *It depends on:* Weeks of cream used, bowel control now, childbirth injury, anal muscle tone, Crohn's or off-center fissure, earlier anal surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCRS: anal fissure
- *Documents:* [The American Society of Colon and Rectal Surgeons Clinical Practice Guidelines for the…](https://doi.org/10.1097/dcr.0000000000002664) (2023)
- <sub>`genera-159`, checked by an AI acting as a specialist</sub>

**Repair full rectal prolapse through the belly or from below in an older adult?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Laparoscopic or robotic belly repair / Repair from below under spinal anesthesia / Conservative care when surgery is unwanted
- *It depends on:* Fitness for general anesthesia, frailty, constipation or leakage, length of prolapse, earlier repair, stuck or dark bowel
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCRS: rectal prolapse
- *Documents:* [The American Society of Colon and Rectal Surgeons Clinical Practice Guidelines for the…](https://doi.org/10.1097/dcr.0000000000004484) (2027)
- <sub>`genera-160`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Hernia</b> (17)</summary>

**Add preventive mesh when making a permanent colostomy?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No mesh, careful stoma placement / Permanent synthetic mesh / Biologic or absorbable mesh
- *It depends on:* Permanent or temporary stoma, body mass index, contamination, expected survival, past hernia, connective tissue disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCRS: ostomy surgery
- *Documents:* [The American Society of Colon and Rectal Surgeons Clinical Practice Guidelines for Ostomy…](https://doi.org/10.1097/dcr.0000000000002498) (2022); [EHS Rapid Guideline: Evidence-Informed European Recommendations on Parastomal Hernia…](https://doi.org/10.3389/jaws.2023.11549) (2023)
- <sub>`genera-161`, checked by an AI acting as a specialist</sub>

**Push back a stuck groin hernia at the bedside or go straight to surgery?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Surgery now / Gentle reduction only if no sign of dead bowel, then surgery this admission / CT before deciding
- *It depends on:* Hours stuck, skin redness, bowel obstruction, fever or raised lactate, pain severity, femoral location
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* EAST: incarcerated inguinal hernia
- *Documents:* [Surgical management of incarcerated and strangulated inguinal hernias requiring urgent…](https://doi.org/10.1097/ta.0000000000004740) (2025)
- <sub>`genera-039`, checked by an AI acting as a specialist</sub>

**Scan, examine again or send elsewhere when groin pain suggests a hernia but none is felt?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Ultrasound with straining / MRI or CT when ultrasound is unclear / Recheck in weeks without a scan / Hip or sports medicine review
- *It depends on:* lump seen by the patient, pain with strain or hip movement, sex and femoral site, sport, past repair, bowel symptoms
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACR: hernia; Americas Hernia Society: groin hernia
- <sub>`genera-273`, draft</sub>

**Is the risk of a later hernia high enough to add mesh when closing a midline belly cut?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Small-bite stitched closure without mesh / Permanent mesh above or behind the muscle / Avoid the midline with a keyhole or side cut
- *It depends on:* body mass index, aortic aneurysm or connective tissue disease, past hernia, planned or emergency surgery, contamination, smoking and steroids, expected survival
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* Americas Hernia Society: abdominal wall closure
- *Documents:* [Updated guideline for closure of abdominal wall incisions from the European and American…](https://doi.org/10.1093/bjs/znac302) (2022)
- <sub>`genera-255`, draft</sub>

**Refer, prepare the muscles or repair locally a belly wall hernia too wide to close?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Refer to a hernia center / Botulinum toxin or gradual stretching first / Muscle release with mesh / Binder without surgery
- *It depends on:* Hernia width, share of organs outside the belly, past mesh or muscle release, smoking and A1c, lung disease, skin condition
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`genera-162`, checked by an AI acting as a specialist</sub>

**Repair a belly wall hernia now or improve weight, smoking and diabetes first?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Delay for risk reduction / Repair now / Watch without surgery
- *It depends on:* Body mass index, smoking, A1c, hernia width, skin condition, obstruction symptoms
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SAGES: laparoscopic ventral hernia repair
- *Documents:* [American Society for Metabolic and Bariatric Surgery and American Hernia Society consensus…](https://doi.org/10.1016/j.soard.2018.07.005) (2018)
- <sub>`genera-040`, checked by an AI acting as a specialist</sub>

**Repair a preterm baby's groin hernia before leaving the neonatal unit or after going home?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repair after discharge / Repair before discharge / Urgent repair if hernia sticks
- *It depends on:* Age since conception, lung disease, breathing pauses, hernia stuck before, access to emergency care
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAP: inguinal hernia in infants
- <sub>`genera-041`, checked by an AI acting as a specialist</sub>

**Repair an umbilical hernia before, during or after pregnancy?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Wait until months after the last birth / Stitch or mesh repair before pregnancy / Repair at cesarean / Urgent repair when stuck
- *It depends on:* Pregnant now, plans for more children, stuck bowel or pain, hernia width, planned cesarean, weight
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Americas Hernia Society: umbilical hernia
- <sub>`genera-163`, checked by an AI acting as a specialist</sub>

**Repair an umbilical hernia in a young child, or wait for it to close?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Watch and recheck / Planned repair / Urgent repair when stuck
- *It depends on:* Age, opening width, any stuck episode, skin over the hernia, pain, anesthesia risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: umbilical hernia
- *Documents:* [Impact of consensus guideline publication on the timing of elective pediatric umbilical hernia…](https://doi.org/10.1016/j.surg.2023.07.024) (2023)
- <sub>`genera-164`, checked by an AI acting as a specialist</sub>

**Repair an umbilical hernia in cirrhosis with ascites now, or control the fluid first?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Control ascites, then planned repair / Urgent repair with ascites control / Repair during liver transplant / Watch
- *It depends on:* Skin breakdown or fluid leak, stuck bowel, ascites control, liver severity score, transplant plans, kidney function
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AASLD: ascites; AGA: surgery in cirrhosis
- *Documents:* [ACG Clinical Guideline: Perioperative Risk Assessment and Management in Patients With Cirrhosis](https://doi.org/10.14309/ajg.0000000000003616) (2025)
- <sub>`genera-165`, checked by an AI acting as a specialist</sub>

**Repair or watch a groin hernia with few symptoms?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Watch with return advice / Planned repair at a convenient time / Early repair within weeks
- *It depends on:* Femoral or inguinal site, sex, pregnancy, growth or discomfort, work and activity, surgical risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Americas Hernia Society: groin hernia
- <sub>`genera-166`, checked by an AI acting as a specialist</sub>

**Support, repair, move or close when a hernia forms beside a stoma?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Belt and stoma nurse care / Mesh repair around the stoma / Close the stoma / Move the stoma
- *It depends on:* Bowel blockage or pain, leaking pouch, can the stoma be closed, past repairs, hernia size, surgical risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCRS: ostomy surgery
- *Documents:* [The American Society of Colon and Rectal Surgeons Clinical Practice Guidelines for Ostomy…](https://doi.org/10.1097/dcr.0000000000002498) (2022); [Parastomal Hernia Prevention, Assessment, and Management: A Scoping Review and Consensus-Based…](https://doi.org/10.1097/won.0000000000001255) (2026)
- <sub>`genera-167`, checked by an AI acting as a specialist</sub>

**Open mesh, camera mesh or tissue repair for a groin hernia?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Open mesh repair / Laparoscopic or robotic mesh repair / Tissue repair without mesh
- *It depends on:* One or both sides, past repair and its approach, prior prostate or pelvic surgery, general anesthesia risk, female sex, view on mesh
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Americas Hernia Society: groin hernia
- <sub>`genera-168`, checked by an AI acting as a specialist</sub>

**Use mesh when repairing a stuck hernia after bowel resection or spillage?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Permanent synthetic mesh in a clean or lightly soiled field / Tissue repair now, mesh later if needed / Absorbable or biologic mesh
- *It depends on:* Amount of contamination, sepsis or shock, hernia site and width, immune suppression, tissue quality, recurrence risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* EAST: incarcerated inguinal hernia
- *Documents:* [Surgical management of incarcerated and strangulated inguinal hernias requiring urgent…](https://doi.org/10.1097/ta.0000000000004740) (2025)
- <sub>`genera-169`, checked by an AI acting as a specialist</sub>

**Save or remove an infected hernia mesh?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Drain and give antibiotics with mesh kept / Remove part of the mesh / Remove all mesh with staged repair
- *It depends on:* Sepsis, bowel fistula, mesh material and position, exposed mesh, time since repair, smoking
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`genera-170`, checked by an AI acting as a specialist</sub>

**Which next step for groin pain lasting months after hernia repair?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Imaging for recurrence plus nerve pain drugs / Nerve block / Refer for nerve cutting or mesh removal
- *It depends on:* Burning or numb area map, recurrence on imaging, repair type and mesh, testicle pain, effect on daily life, opioid use
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Americas Hernia Society: groin hernia
- <sub>`genera-171`, checked by an AI acting as a specialist</sub>

**How soon may this patient lift heavy loads or do hard work again after hernia repair?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* As soon as comfort allows / After a few weeks with lighter duties first / Later, after a clinic check
- *It depends on:* repair type and mesh, hernia size, pain when moving, job demands, past repair failure
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`genera-325`, draft</sub>

</details>

<details>
<summary><b>Hiatal hernia and reflux surgery</b> (5)</summary>

**Do more tests before reflux surgery, or go ahead?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Go ahead with current results / Acid test off drugs plus muscle test first / Stomach emptying study as well
- *It depends on:* Acid test off drugs, esophagitis grade or Barrett's, swallowing muscle test, symptom response to drugs, trouble swallowing, stomach emptying
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACG: gastroesophageal reflux disease; SAGES: gastroesophageal reflux surgery
- *Documents:* [SAGES guidelines for the surgical treatment of gastroesophageal reflux (GERD)](https://doi.org/10.1007/s00464-021-08625-5) (2021)
- <sub>`genera-172`, checked by an AI acting as a specialist</sub>

**Full wrap, partial wrap or magnetic ring for reflux surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Full wrap / Partial wrap / Magnetic ring / Gastric bypass when obesity is severe
- *It depends on:* Swallowing muscle strength, trouble swallowing, hernia size, severe obesity, likely need for MRI, metal allergy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SAGES: gastroesophageal reflux surgery
- *Documents:* [SAGES guidelines for the surgical treatment of gastroesophageal reflux (GERD)](https://doi.org/10.1007/s00464-021-08625-5) (2021)
- <sub>`genera-173`, checked by an AI acting as a specialist</sub>

**Repair or watch a paraesophageal hernia with few or no symptoms?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Watch with warning signs taught / Planned repair with a wrap / Stomach fixation alone in a frail person
- *It depends on:* Anemia or bleeding, trouble eating, breathlessness, share of stomach in the chest, age and frailty, past stuck episode
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SAGES: hiatal hernia
- *Documents:* [SAGES guidelines for the surgical treatment of hiatal hernias](https://doi.org/10.1007/s00464-024-11092-3) (2024)
- *Also faced in:* [Heart, chest and vascular surgery](heart-chest-and-vascular-surgery.md)
- <sub>`genera-174`, checked by an AI acting as a specialist</sub>

**Tube, scope or surgery first when a large hiatal hernia twists the stomach?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stomach tube, then repair this admission / Scope to untwist and check the lining / Emergency surgery
- *It depends on:* Retching without vomit, tube passes into stomach, stomach wall blood flow on CT, lactate and shock, free air, frailty
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`genera-175`, checked by an AI acting as a specialist</sub>

**Stretch, redo or convert to bypass when symptoms return after reflux or hiatal hernia surgery?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Medicines and watch / Endoscopic stretching / Redo wrap and hernia repair / Convert to gastric bypass
- *It depends on:* Main symptom, months since surgery, wrap position on imaging, acid test, body mass index, number of past repairs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SAGES: hiatal hernia
- *Documents:* [SAGES guidelines for the surgical treatment of hiatal hernias](https://doi.org/10.1007/s00464-024-11092-3) (2024)
- <sub>`genera-176`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Incidental finding</b> (1)</summary>

**Who tells an injured patient about an unrelated lump seen on the trauma scan, and books follow-up?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Trauma team tells the patient and books the test / Trauma team tells the patient and hands over to a named family doctor / Ask the specialist to see the patient before discharge
- *It depends on:* size and look of the lump, known before or not, patient awake or not, family doctor named, length of stay
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACS: trauma imaging best practices; ACR: incidental findings
- <sub>`genera-286`, draft</sub>

</details>

<details>
<summary><b>Injured child</b> (3)</summary>

**Open the chest in the emergency department for an injured child without a pulse?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Open the chest now / Drain both sides of the chest and give blood without opening / Stop resuscitation
- *It depends on:* Signs of life on arrival, penetrating or blunt cause, minutes of compressions, heart motion on ultrasound, chest source likely, surgeon present
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* EAST: emergency thoracotomy in children; Pediatric Trauma Society: emergency thoracotomy in children
- *Documents:* [Emergency department thoracotomy in children: A Pediatric Trauma Society, Western Trauma…](https://doi.org/10.1097/ta.0000000000003879) (2023)
- <sub>`genera-177`, checked by an AI acting as a specialist</sub>

**Start blood for an injured child with a fast pulse but normal blood pressure?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Blood now while finding the source / One small fluid bolus then reassess / Treat pain and fear and repeat vital signs
- *It depends on:* Pulse for age, skin color and refill time, sleepiness, belly tenderness or bruising, lactate or base deficit, response to first fluid
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* Pediatric Trauma Society: pediatric massive hemorrhage
- *Documents:* [Pediatric Trauma Society/American Association for the Surgery of Trauma/American College of…](https://doi.org/10.1097/ta.0000000000005262) (2026)
- <sub>`genera-178`, checked by an AI acting as a specialist</sub>

**Clear a child for contact sport after a liver or spleen injury?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Return after the grade-based rest period / Extend rest and scan because of symptoms / Allow non-contact activity only for now
- *It depends on:* Injury grade, weeks since injury, belly pain, sport contact level, embolization or surgery done, other injuries
- *AI:* ● recommends. Today: early research
- *Guidance to check:* APSA: blunt liver and spleen injury
- *Documents:* [Updated APSA Guidelines for the Management of Blunt Liver and Spleen Injuries](https://doi.org/10.1016/j.jpedsurg.2023.03.012) (2023)
- <sub>`genera-179`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Injured older adult</b> (3)</summary>

**Bring in geriatric co-management at admission, or only when problems arise after injury?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Co-management plus delirium prevention from day one / Delirium prevention by the trauma team / Consult only for a new problem
- *It depends on:* Frailty score, memory problems, number of drugs, rib or hip fracture, delirium screen, mobility before injury
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACS: geriatric trauma; AAST: delirium in trauma intensive care
- *Documents:* [Best Practices Guidelines: Geriatric Trauma Management](https://ww2.facs.org/media/ubyj2ubl/best-practices-guidelines-geriatric-trauma.pdf) (2023); [Delirium in surgical and trauma patients requiring intensive care: an American Association for…](https://doi.org/10.1136/tsaco-2026-002569) (2026)
- <sub>`genera-180`, checked by an AI acting as a specialist</sub>

**Offer full treatment, a time-limited trial or comfort care after severe injury in a frail elder?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Full treatment / Time-limited trial with agreed review date / Comfort-focused care
- *It depends on:* Frailty before injury, brain or cord injury severity, advance directive, chosen decision maker, acceptable function, reversible causes
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACS: geriatric trauma; ACS: palliative care in trauma
- *Documents:* [Best Practices Guidelines: Geriatric Trauma Management](https://ww2.facs.org/media/ubyj2ubl/best-practices-guidelines-geriatric-trauma.pdf) (2023)
- <sub>`genera-181`, checked by an AI acting as a specialist</sub>

**Restart the blood thinner after a bleeding injury outside the brain in an older adult?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Restart at the usual dose / Low preventive dose first then restart / Delay with a set review date / Stop for good, with heart appendage closure considered in atrial fibrillation
- *It depends on:* Bleeding site and control, reason for the drug and clot risk, days since bleeding stopped, planned surgery, kidney function, repeat falls
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACS: geriatric trauma; ACC: bleeding on oral anticoagulants
- *Documents:* [Best Practices Guidelines: Geriatric Trauma Management](https://ww2.facs.org/media/ubyj2ubl/best-practices-guidelines-geriatric-trauma.pdf) (2023)
- <sub>`genera-182`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Liver abscess</b> (1)</summary>

**Needle, tube drain or surgery for a bacterial liver abscess?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Tube drain plus antibiotics / Needle drainage plus antibiotics / Antibiotics alone for small abscesses / Surgery for rupture or failed drainage
- *It depends on:* size and number, walls inside the cavity, rupture, sepsis, blocked bile duct, response to antibiotics over days, safe needle path
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SIS: intra-abdominal infection
- <sub>`genera-268`, draft</sub>

</details>

<details>
<summary><b>Liver and bile duct tumors</b> (3)</summary>

**Grow the remaining liver before a major resection, or go ahead now?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Resect now / Block the portal vein, with or without a liver vein, then resect / Two-stage resection / Ablate or treat without major resection
- *It depends on:* Predicted liver volume left, liver function test, cirrhosis or portal pressure, chemotherapy damage, jaundice, tumor growth, age and fitness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`genera-183`, checked by an AI acting as a specialist</sub>

**Re-operate when cancer is found in a gallbladder removed for stones?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No more surgery for the shallowest tumors / Staging scans, then liver bed and node resection / Staging laparoscopy before resection / Refer to a liver and bile duct center
- *It depends on:* Depth of tumor in the wall, cystic duct edge, bile spill or torn gallbladder, spread on staging scans, fitness, weeks since first operation
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: biliary tract cancers; AHPBA: gallbladder cancer
- *Also faced in:* [Oncology](oncology.md)
- <sub>`genera-184`, checked by an AI acting as a specialist</sub>

**Refer for a liver transplant when bowel cancer spread in the liver can never be removed?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Transplant center referral while chemotherapy continues / Chemotherapy alone / Liver artery pump or ablation at an expert center
- *It depends on:* spread outside the liver, months of response to chemotherapy, BRAF result, primary tumor removed, age and daily function, CEA level, largest tumor size
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* Local policy
- *Documents:* [Liver transplantation plus chemotherapy versus chemotherapy alone in patients with permanently…](https://doi.org/10.1016/S0140-6736%2824%2901595-2) (2024)
- <sub>`genera-263`, draft</sub>

</details>

<details>
<summary><b>Lower gut bleeding</b> (1)</summary>

**Resect bowel when heavy lower gut bleeding continues after scope and embolization?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Repeat angiography or colonoscopy / Remove the bleeding segment / Remove most of the colon when the site is unknown
- *It depends on:* Bleeding site found or not, blood units given, blood pressure response, repeat CT angiography, upper source ruled out, frailty
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACG: lower gastrointestinal bleeding; ACR: lower gastrointestinal bleeding
- *Documents:* [Management of Patients With Acute Lower Gastrointestinal Bleeding: An Updated ACG Guideline](https://doi.org/10.14309/ajg.0000000000002130) (2023); [ACR Appropriateness Criteria® Radiologic Management of Lower Gastrointestinal Tract Bleeding:…](https://doi.org/10.1016/j.jacr.2021.02.018) (2021)
- <sub>`genera-185`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Major trauma triage</b> (9)</summary>

**Screen an injured patient for risky alcohol use and counsel before discharge?**

- *When:* Prevent and screen · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Brief counseling before discharge / Refer to addiction treatment / No action after a negative screen
- *It depends on:* Blood alcohol on arrival, screening questionnaire score, injury cause, earlier injury visits, withdrawal signs, readiness to change
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACS: alcohol screening and brief intervention; USPSTF: unhealthy alcohol use
- *Documents:* [Screening and Behavioral Counseling Interventions to Reduce Unhealthy Alcohol Use in…](https://doi.org/10.1001/jama.2018.16789) (2018)
- <sub>`genera-186`, checked by an AI acting as a specialist</sub>

**Call the full trauma team or a smaller team from the ambulance report?**

- *When:* Triage · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Full trauma team / Smaller team with surgeon on standby / Emergency department assessment first
- *It depends on:* Blood pressure and pulse, consciousness, penetrating wound to neck or trunk, breathing trouble or intubation, blood given on the way, age over 65
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACS: trauma team activation
- <sub>`genera-187`, checked by an AI acting as a specialist</sub>

**Take this injured patient straight to a trauma center, bypassing the nearest hospital?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Go straight to trauma center / Nearest emergency department / Call for air transport
- *It depends on:* Vital signs and consciousness, visible serious injuries, mechanism, age over 65 or child, anticoagulant use, travel time
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACS: field triage of injured patients
- *Documents:* [Performance of updated American College of Surgeons field triage guidelines in identifying…](https://doi.org/10.1007/s43678-026-01299-9) (2026)
- <sub>`genera-042`, checked by an AI acting as a specialist</sub>

**Transfer from a small hospital right away, or scan and operate locally first?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Transfer now without more scans / Control bleeding locally then transfer / Keep and treat locally
- *It depends on:* Blood pressure response, injuries beyond local skill, local surgeon and blood supply, transport time, airway safety
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACS: interfacility transfer of injured patients
- <sub>`genera-043`, checked by an AI acting as a specialist</sub>

**Upgrade to the full trauma team when the patient looks worse on arrival than reported?**

- *When:* Triage · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Call the full team now / Keep the smaller team with one senior added / Keep the smaller team and recheck in minutes
- *It depends on:* blood pressure and pulse, breathing and alertness, injury pattern seen, age and blood thinner use, who is already in the room
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACS: trauma team activation criteria
- <sub>`genera-287`, draft</sub>

**Which injured patient goes into the only CT scanner first when two arrive together?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Patient with signs of brain injury first / Patient with suspected torso bleeding first / One straight to surgery and the other to CT
- *It depends on:* blood pressure trend, alertness and pupils, likely bleeding site, bedside ultrasound result, can either go straight to surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACS: trauma center standards
- <sub>`genera-288`, draft</sub>

**Order whole-body CT or only selected scans for a stable adult after a high-energy crash?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Selected CT scans / Whole-body CT / X-rays, bedside ultrasound and observation
- *It depends on:* Mechanism, consciousness, exam findings, bedside ultrasound, intoxication, age or pregnancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACR: major blunt trauma
- *Documents:* [ACR Appropriateness Criteria® Major Blunt Trauma: Update 2025](https://doi.org/10.1016/j.jacr.2026.01.030) (2026)
- <sub>`genera-044`, checked by an AI acting as a specialist</sub>

**Which team admits an injured older adult with one broken bone and several medical problems?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Trauma surgery with medical advice / Orthopedics with shared geriatric care / Medicine after a trauma team check
- *It depends on:* other injuries found or excluded, need for surgery, active medical illness, blood thinner use, bed and team available
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACS: care of injured older adults and nonsurgical admissions
- <sub>`genera-290`, draft</sub>

**Call in the backup trauma surgeon tonight, or manage with the team in house?**

- *When:* Dose and deliver · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Call the backup surgeon in now / Put the backup on standby / Send the next patients to another trauma center
- *It depends on:* operations already running, patients expected, surgeon hours on duty, backup travel time, transfer option nearby
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ACS: backup trauma surgeon call standards
- <sub>`genera-289`, draft</sub>

</details>

<details>
<summary><b>Missed injury</b> (1)</summary>

**Repeat the head-to-toe check for missed injuries today, or once the trauma patient is awake?**

- *When:* Diagnose · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat the full check now / Check now and again when awake / Scan the newly painful part first
- *It depends on:* alertness and sedation, hours since admission, painful distracting injuries, new pain or swelling, scans not yet reported
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACS: trauma tertiary survey
- *Documents:* [Improving trauma tertiary survey performance and missed injury identification using an…](https://doi.org/10.1097/TA.0000000000003152) (2021)
- <sub>`genera-285`, draft</sub>

</details>

<details>
<summary><b>Nasogastric tube</b> (2)</summary>

**Put a fallen-out nasogastric tube back in after recent stomach or gullet surgery?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Leave it out and watch / Surgeon replaces it by hand / Replace it under X-ray or scope guidance
- *It depends on:* operation and join site, days since surgery, vomiting or belly swelling, output before it fell out, surgeon's written plan
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* Local policy
- <sub>`genera-299`, draft</sub>

**Take out the nasogastric tube today after bowel obstruction or belly surgery?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Remove it today / Clamp for a few hours, then decide / Keep it on suction
- *It depends on:* daily output and color, passing gas or stool, belly swelling, nausea, tube on suction or clamped, contrast study result
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`genera-298`, draft</sub>

</details>

<details>
<summary><b>Neck injury</b> (7)</summary>

**Add CT angiography of the neck to look for artery injury after blunt trauma?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Add neck CT angiography for listed risk signs / Include it in every whole-body scan after a high-energy crash / No vessel imaging
- *It depends on:* Cervical spine fracture pattern, facial or skull base fracture, unexplained stroke signs, neck bruise or hanging, high-energy mechanism
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AAST: cervical vascular injury; EAST: blunt cerebrovascular injury
- *Documents:* [American Association for the Surgery of Trauma-World Society of Emergency Surgery Guidelines…](https://doi.org/10.1097/ta.0000000000004823) (2026); [Evaluation and management of blunt cerebrovascular injury: A practice management guideline…](https://doi.org/10.1097/ta.0000000000002668) (2020); [Diagnosis and management of blunt cerebrovascular injuries: A Western Trauma Association…](https://doi.org/10.1097/ta.0000000000005197) (2027)
- <sub>`genera-046`, checked by an AI acting as a specialist</sub>

**Clear the neck by exam alone or order a CT after blunt injury?**

- *When:* Choose tests · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Clear without imaging / CT of the cervical spine / CT plus MRI
- *It depends on:* Neck midline tenderness, age over 65, limb tingling or weakness, intoxication, distracting injury, mechanism
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACR: acute spinal trauma
- *Documents:* [Western Trauma Association critical decisions in trauma: Cervical spine clearance in trauma…](https://doi.org/10.1097/ta.0000000000002520) (2020)
- *Also faced in:* [Neurosurgery and spine](neurosurgery-and-spine.md)
- <sub>`genera-045`, checked by an AI acting as a specialist</sub>

**Test for a hidden gullet tear after a penetrating neck wound, or watch?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Swallow study with contrast, adding endoscopy if unclear / Endoscopy first when intubated / Observe when the CT path is well clear / Explore during neck surgery already planned
- *It depends on:* Wound path on CT, air in the tissues, painful swallowing, blood in saliva, hours since injury, awake or intubated
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* WTA: penetrating neck injury; EAST: penetrating neck trauma
- <sub>`genera-189`, checked by an AI acting as a specialist</sub>

**Take off the collar or order MRI when an awake patient has a tender neck and normal CT?**

- *When:* Diagnose · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Remove the collar / MRI of the neck / Collar with clinic review in one to two weeks
- *It depends on:* Limb weakness or tingling, pain on movement, CT quality, stiff or worn spine, age, mechanism
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* WTA: cervical spine clearance; ACS: spine injury
- *Documents:* [Western Trauma Association critical decisions in trauma: Cervical spine clearance in trauma…](https://doi.org/10.1097/ta.0000000000002520) (2020)
- <sub>`genera-190`, checked by an AI acting as a specialist</sub>

**Take off the neck collar in an unconscious injured patient when the CT looks normal?**

- *When:* Diagnose · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Remove collar on CT alone / Keep collar and get MRI / Keep collar until awake exam
- *It depends on:* CT quality, limb movement before sedation, mechanism, expected time to waking, degenerative spine disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* EAST: cervical collar removal in obtunded patients
- *Documents:* [Western Trauma Association critical decisions in trauma: Cervical spine clearance in trauma…](https://doi.org/10.1097/ta.0000000000002520) (2020); [ACS TQIP Best Practices Guidelines: Spine Injury](https://ww2.facs.org/media/k45gikqv/spine_injury_guidelines.pdf) (2022)
- *Also faced in:* [Neurosurgery and spine](neurosurgery-and-spine.md)
- <sub>`genera-047`, checked by an AI acting as a specialist</sub>

**Operate, scan or observe a penetrating neck wound?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Straight to surgery / CT angiography of the neck / Observe with repeat exams when the muscle layer is intact
- *It depends on:* Pulsing bleed or growing swelling, airway trouble, muscle layer breached, stroke signs, air bubbling, blood pressure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* WTA: penetrating neck injury; AAST: cervical vascular injury
- *Documents:* [American Association for the Surgery of Trauma-World Society of Emergency Surgery Guidelines…](https://doi.org/10.1097/ta.0000000000004823) (2026)
- <sub>`genera-191`, checked by an AI acting as a specialist</sub>

**Start aspirin, heparin or neither for a blunt tear of a neck artery with brain bleeding?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Aspirin once brain bleeding is stable / Low-dose intravenous heparin without a bolus / Delay with daily review / Add a stent for a growing bulge or new stroke signs
- *It depends on:* Tear grade, repeat head CT stable, stroke signs, planned surgery, spleen or liver injury, reversibility of drug
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAST: blunt cerebrovascular injury; EAST: blunt cerebrovascular injury
- *Documents:* [American Association for the Surgery of Trauma-World Society of Emergency Surgery Guidelines…](https://doi.org/10.1097/ta.0000000000004823) (2026); [American Association for the Surgery of Trauma/American College of Surgeons Committee on…](https://doi.org/10.1097/ta.0000000000005285) (2026); [Evaluation and management of blunt cerebrovascular injury: A practice management guideline…](https://doi.org/10.1097/ta.0000000000002668) (2020)
- <sub>`genera-192`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Neck swelling after surgery</b> (1)</summary>

**Open the neck wound at the bedside for swelling after thyroid surgery?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Open wound at bedside now / Go to operating room at once / Watch with scope check of airway
- *It depends on:* Swelling size and speed, noisy breathing, oxygen level, voice change, drain output, time to operating room
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAES: thyroidectomy
- *Also faced in:* [Ear, nose and throat](ear-nose-and-throat.md)
- <sub>`genera-048`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Necrotizing soft tissue infection</b> (4)</summary>

**Amputate or keep debriding a limb with necrotizing infection?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Keep debriding to save the limb / Amputate now, leaving the stump open / Planned later amputation if the limb will not work
- *It depends on:* Shock not improving, joint or muscle death, speed of spread toward the trunk, vessel disease, function expected, patient's wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: skin and soft tissue infection
- *Documents:* [Necrotizing soft-tissue infections survival guide in adult patients: A position statement by…](https://doi.org/10.1097/ta.0000000000004833) (2026)
- <sub>`genera-193`, checked by an AI acting as a specialist</sub>

**Explore in the operating room now or image first when necrotizing infection is suspected?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Surgical exploration now with antibiotics running / Small bedside cut to check the deep tissue / CT only if stable and it causes no delay / Antibiotics and re-examine within hours when suspicion is low
- *It depends on:* Pain out of proportion, skin blisters or gas under the skin, blood pressure and lactate, sodium and white cells, diabetes or immune suppression, spread over hours
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* EAST: necrotizing soft tissue infection; IDSA: skin and soft tissue infection
- *Documents:* [Optimal timing of initial debridement for necrotizing soft tissue infection: A Practice…](https://doi.org/10.1097/ta.0000000000001857) (2018)
- *Also faced in:* [Infectious disease](infectious-disease.md), [Plastic surgery and burns](plastic-surgery-and-burns.md)
- <sub>`genera-065`, checked by an AI acting as a specialist</sub>

**Return for a second look within a day, or wait for signs of spread, after first debridement?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Planned return within a day / Return within hours for worsening / Bedside wound checks once edges stay clean
- *It depends on:* Skin edge changes, vasopressor need, lactate and white cell trend, dead tissue left behind, organism, dressing output
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: skin and soft tissue infection
- *Documents:* [Practice guidelines for the diagnosis and management of skin and soft tissue infections: 2014…](https://doi.org/10.1093/cid/ciu444) (2014); [Evidence-based, cost-effective management of necrotizing soft tissue infection: An algorithm…](https://doi.org/10.1097/ta.0000000000004943) (2026)
- <sub>`genera-194`, checked by an AI acting as a specialist</sub>

**Stop toxin-blocking and broad antibiotics after debridement of necrotizing infection, or continue?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop the toxin blocker and narrow to cultures / Stop all antibiotics soon after the last clean debridement / Continue both because dead tissue or shock remains
- *It depends on:* Last debridement clean, fever and vasopressors gone, culture result, group A strep or clostridia, days given, bloodstream infection
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: skin and soft tissue infection
- *Documents:* [Practice guidelines for the diagnosis and management of skin and soft tissue infections: 2014…](https://doi.org/10.1093/cid/ciu444) (2014)
- <sub>`genera-195`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Object in the rectum</b> (1)</summary>

**Remove a stuck rectal object at the bedside, under anesthesia or through the belly?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Bedside removal with sedation / Removal under anesthesia through the anus / Belly surgery for perforation or failed removal / Observe without pulling when drug packets are intact, surgery if they leak or block
- *It depends on:* belly tenderness or free air, object size and height, glass or sharp edge, possible drug packets, bleeding, hours stuck, assault concern
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* WSES-AAST: anorectal emergencies
- *Documents:* [Anorectal emergencies: WSES-AAST guidelines](https://doi.org/10.1186/s13017-021-00384-x) (2021)
- <sub>`genera-269`, draft</sub>

</details>

<details>
<summary><b>Open abdomen</b> (6)</summary>

**Open the abdomen for rising bladder pressure, or try drainage and fluid removal first?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Empty stomach and bowel, sedate and remove fluid / Drain free fluid through the skin / Surgical decompression now
- *It depends on:* Repeated bladder pressure readings, new kidney or lung failure, breathing pressures, free fluid on ultrasound, fluid balance, recent abdominal closure
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* Abdominal Compartment Society: abdominal compartment syndrome
- *Documents:* [Intra-abdominal hypertension and the abdominal compartment syndrome: updated consensus…](https://doi.org/10.1007/s00134-013-2906-z) (2013)
- <sub>`genera-196`, checked by an AI acting as a specialist</sub>

**Start tube feeding while the abdomen is still open?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Tube feeding at a low rate / Intravenous nutrition for now / Hold all feeding until the next look
- *It depends on:* Bowel joined or left in segments, vasopressor dose, bowel blood supply, stomach tube output, days without food, fistula
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAST: nutrition in adult trauma; WTA: nutrition after critical injury
- *Documents:* [American Association for the Surgery of Trauma/American College of Surgeons Committee on…](https://doi.org/10.1097/ta.0000000000005160) (2026)
- <sub>`genera-197`, checked by an AI acting as a specialist</sub>

**Close the abdomen or leave it open at the end of damage control surgery?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Close the fascia now / Temporary vacuum cover with a planned return / Close the skin only
- *It depends on:* Bowel swelling and tension, breathing pressure rise on closing, acidosis and temperature, packs left inside, bowel ends not joined, doubtful bowel blood supply
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* WTA: open abdomen after damage control
- *Documents:* [Western Trauma Association critical decisions in trauma: Management of the open abdomen after…](https://doi.org/10.1097/ta.0000000000002389) (2019)
- <sub>`genera-198`, checked by an AI acting as a specialist</sub>

**Join the bowel or bring out a stoma at the second look after damage control?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Join the bowel / Bring out a stoma / Leave the ends stapled and return again
- *It depends on:* Vasopressor need, bowel swelling, small bowel or colon, pancreas injury or pus nearby, blood units given, hours since first surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* EAST: penetrating colon injury; WTA: open abdomen after damage control
- *Documents:* [Western Trauma Association critical decisions in trauma: Management of the open abdomen after…](https://doi.org/10.1097/ta.0000000000002389) (2019); [Management of penetrating intraperitoneal colon injuries: A meta-analysis and practice…](https://doi.org/10.1097/ta.0000000000002146) (2019)
- <sub>`genera-199`, checked by an AI acting as a specialist</sub>

**Which closure plan when the fascia has not met by about a week after damage control?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Fascial traction with repeated tightening / Absorbable mesh, skin graft and later hernia repair / Bridging mesh with skin cover / Skin closure alone
- *It depends on:* Gap width, bowel stuck to the wall, swelling and fluid balance, infection or fistula, planned further surgery, nutrition
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* EAST: open abdomen; WTA: open abdomen after damage control
- *Documents:* [Management of the open abdomen: A systematic review with meta-analysis and practice management…](https://doi.org/10.1097/ta.0000000000003683) (2022); [Western Trauma Association critical decisions in trauma: Management of the open abdomen after…](https://doi.org/10.1097/ta.0000000000002389) (2019)
- <sub>`genera-200`, checked by an AI acting as a specialist</sub>

**Go back within a day or two, or wait longer, for the second look with an open abdomen?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Planned return within a day or two / Return at once for bleeding, dead bowel or high pressure / Delay until shock and clotting recover
- *It depends on:* Ongoing bleeding, bladder pressure, lactate and acidosis trend, packs in place, bowel left unjoined, vasopressor need
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* WTA: open abdomen after damage control
- *Documents:* [Western Trauma Association critical decisions in trauma: Management of the open abdomen after…](https://doi.org/10.1097/ta.0000000000002389) (2019)
- <sub>`genera-201`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Open wound care</b> (3)</summary>

**Change this wound vacuum dressing at the bedside, under sedation or in the operating room?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Bedside with pain medicine / Bedside with sedation team / Operating room
- *It depends on:* pain at the last change, depth and exposed bowel or vessel, bleeding risk, dead tissue left, staff skill
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* FDA: negative pressure wound therapy safety; WOCN Society: wound vacuum therapy
- <sub>`genera-318`, draft</sub>

**Reseal, replace or remove a wound vacuum dressing that has lost suction overnight?**

- *When:* Monitor · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Reseal and watch / Replace the whole dressing / Remove it and use a moist dressing / Call the surgeon now
- *It depends on:* hours without suction, blood in the tubing, exposed bowel or vessel, supplies and trained staff, patient's pain
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: negative pressure wound therapy safety
- <sub>`genera-319`, draft</sub>

**Teach the patient or family to pack this wound, or book nurse visits?**

- *When:* Hand over and follow up · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Family packs it after a watched try / Home nurse visits / Clinic visits / Change to a simpler dressing
- *It depends on:* wound depth and position, pain, helper's confidence, eyesight and hand use, insurance cover, distance to clinic
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* WOCN Society: wound care at home
- <sub>`genera-320`, draft</sub>

</details>

<details>
<summary><b>Operating room day plan</b> (3)</summary>

**Which planned operation should be canceled when the day is running late?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Run late to finish / Move a case to another room or team / Cancel the patient with least harm from waiting and give a new date today
- *It depends on:* harm from waiting for each patient, earlier cancellations, hours already fasted, travel and support at home, expected length, staff hours and beds left
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`genera-284`, draft</sub>

**How long should the room be booked for this operation?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Book the predicted time / Book extra time when the prediction is uncertain / Split a long case or add a second surgeon
- *It depends on:* planned procedure and likely extra steps, surgeon's own past times, body size, earlier surgery in the same area, anesthesia type, teaching case or not
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* MSKCC: surgical duration prediction trial
- *Documents:* [Effect of a Predictive Model on Planned Surgical Duration Accuracy, Patient Wait Time, and Use…](https://doi.org/10.1001/jamasurg.2020.6361) (2021)
- <sub>`genera-282`, draft</sub>

**Which patient should go first on tomorrow's planned list?**

- *When:* Dose and deliver · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Child, diabetes or latex allergy early / Long or uncertain case first with a fixed backup plan / Resistant infection last when this is safe / Order by bed and equipment needs
- *It depends on:* diabetes or long fasting risk, child or person with dementia, latex allergy, resistant infection, same-day discharge planned, intensive care bed needed, chance the case runs long
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`genera-283`, draft</sub>

</details>

<details>
<summary><b>Pancreas surgery</b> (7)</summary>

**Is the leak risk low enough to leave out a drain, or pull it early, after pancreas surgery?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Place a drain and remove it early if amylase is low / Keep the drain until output and amylase settle / No drain
- *It depends on:* gland texture, duct width, tumor type, blood loss, drain amylase on day one, operation type
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Population-Based Assessment of Selective Drain Placement During Pancreatoduodenectomy Using…](https://doi.org/10.1016/j.jamcollsurg.2018.12.007) (2019)
- <sub>`genera-256`, draft</sub>

**Is hidden spread likely enough to look inside the belly before pancreatic cancer surgery?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Laparoscopy with washings first / Liver MRI or repeat CT first / Go straight to planned removal
- *It depends on:* CA 19-9 level, tumor size and site, unclear spots on CT, resectable or borderline, weight loss and pain, bilirubin when CA 19-9 was drawn
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: pancreatic adenocarcinoma; SAGES: diagnostic laparoscopy
- *Documents:* [Staging laparoscopy to detect occult metastases in localized pancreatic cancer: global survey…](https://doi.org/10.1016/j.hpb.2025.12.001) (2026)
- <sub>`genera-261`, draft</sub>

**Place a bile duct stent before pancreas surgery for jaundice?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Surgery first without a stent / Endoscopic metal stent / Drain through the liver when endoscopy fails
- *It depends on:* Bilirubin level, bile duct infection, severe itching, chemotherapy planned first, days until surgery, kidney or clotting problems
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: pancreatic adenocarcinoma; ASGE: malignant biliary obstruction
- <sub>`genera-202`, checked by an AI acting as a specialist</sub>

**Watch or remove a small, silent neuroendocrine tumor of the pancreas?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Watch with scans / Remove the tumor alone / Resect part of the pancreas with nodes / Biopsy before deciding
- *It depends on:* Size and growth, grade on biopsy, widened pancreatic duct, hormone symptoms, inherited syndrome, age and surgical risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AHPBA: pancreatic neuroendocrine tumors; NANETS: pancreatic neuroendocrine tumors
- *Documents:* [Management of asymptomatic, well-differentiated PNETs: results of the Delphi consensus process…](https://doi.org/10.1016/j.hpb.2018.09.020) (2019)
- <sub>`genera-203`, checked by an AI acting as a specialist</sub>

**Which route to drain infected dead pancreatic tissue: endoscope, skin drain or surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Endoscopic drainage through the stomach / Drain through the skin, then keyhole removal if needed / Open surgical removal for bleeding or dead bowel
- *It depends on:* Weeks since onset, walled-off collection on CT, position beside the stomach or in the flanks, organ failure, bleeding or bowel perforation, endoscopy skill on site
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AGA: pancreatic necrosis; ACG: acute pancreatitis
- *Documents:* [American Gastroenterological Association Clinical Practice Update: Management of Pancreatic…](https://doi.org/10.1053/j.gastro.2019.07.064) (2020); [American College of Gastroenterology Guidelines: Management of Acute Pancreatitis](https://doi.org/10.14309/ajg.0000000000002645) (2024)
- *Also faced in:* [Critical care](critical-care.md)
- <sub>`genera-204`, checked by an AI acting as a specialist</sub>

**Angiography, endoscopy or surgery for new bleeding days after pancreas surgery?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* CT angiography at once, then embolize or stent graft / Straight to the angiography suite / Endoscopy for bleeding into the gut / Reoperate
- *It depends on:* Small warning bleed in drain, blood pressure, day after surgery, known leak, blood from gut or drain, angiography access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`genera-205`, checked by an AI acting as a specialist</sub>

**Keep the drain, add another or reoperate for a pancreatic leak after resection?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Keep the surgical drain and feed / Add an image-guided or endoscopic drain / Reoperate
- *It depends on:* Drain amylase, collection on CT, sepsis or organ failure, blood in the drain, drain position, nutrition
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`genera-206`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Parathyroid surgery</b> (5)</summary>

**Operate when scans do not find the overactive parathyroid gland?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Four-gland exploration by an experienced surgeon / Four-dimensional CT or choline PET first / Monitor or treat with drugs
- *It depends on:* Certainty of the blood diagnosis, urine calcium, symptoms, stones or bone loss, earlier neck surgery, surgeon experience
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAES: primary hyperparathyroidism
- *Documents:* [The American Association of Endocrine Surgeons Guidelines for Definitive Management of Primary…](https://doi.org/10.1001/jamasurg.2016.2310) (2016)
- <sub>`genera-207`, checked by an AI acting as a specialist</sub>

**Re-operate when calcium stays high or rises again after parathyroid surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Redo surgery at an expert center / Monitor without surgery / Cinacalcet when surgery is unsafe / Test for inherited high calcium first
- *It depends on:* Confirmed blood and urine tests, first operation and pathology reports, two scans that agree, voice nerve function, symptoms, bone and kidney damage
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAES: primary hyperparathyroidism
- *Documents:* [The American Association of Endocrine Surgeons Guidelines for Definitive Management of Primary…](https://doi.org/10.1001/jamasurg.2016.2310) (2016); [Evaluation and Management of Primary Hyperparathyroidism: Summary Statement and Guidelines…](https://doi.org/10.1002/jbmr.4677) (2022)
- <sub>`genera-208`, checked by an AI acting as a specialist</sub>

**Keep exploring when parathyroid hormone stays high after a gland is removed?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Explore the remaining glands now / Repeat the hormone test after a further wait / Stop, close and reassess later
- *It depends on:* Percent fall from the highest early level, minutes since removal, kidney function, glands already seen, scan findings, risk to voice nerves
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AAES: primary hyperparathyroidism
- *Documents:* [The American Association of Endocrine Surgeons Guidelines for Definitive Management of Primary…](https://doi.org/10.1001/jamasurg.2016.2310) (2016)
- <sub>`genera-209`, checked by an AI acting as a specialist</sub>

**Remove most or all parathyroid tissue in multiple endocrine neoplasia type 1?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Remove three to three and a half glands plus the thymus / Remove all glands with a forearm graft / Remove only the enlarged glands on one side
- *It depends on:* Age, number of enlarged glands, earlier neck surgery, risk of lifelong low calcium, thymus still present, access to follow-up
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAES: primary hyperparathyroidism
- *Documents:* [The American Association of Endocrine Surgeons Guidelines for Definitive Management of Primary…](https://doi.org/10.1001/jamasurg.2016.2310) (2016)
- <sub>`genera-210`, checked by an AI acting as a specialist</sub>

**Search one gland or all four at surgery for primary hyperparathyroidism?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Focused removal with hormone check during surgery / Four-gland exploration
- *It depends on:* Whether scans agree on one gland, suspected inherited disease, lithium use, kidney disease, thyroid nodules, hormone testing available in surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AAES: primary hyperparathyroidism
- *Documents:* [The American Association of Endocrine Surgeons Guidelines for Definitive Management of Primary…](https://doi.org/10.1001/jamasurg.2016.2310) (2016)
- <sub>`genera-211`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Pelvic fracture bleeding</b> (3)</summary>

**Divert the bowel for an open pelvic fracture with a wound near the anus?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Early diverting stoma with repeated washout / Washout and packing without a stoma / Bowel management tube with close wound checks
- *It depends on:* Wound distance from anus, sphincter injury, rectal or vaginal tear, stool contamination, shock, fracture fixation plan, wound size
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* WSES: pelvic trauma; EAST: pelvic fracture bleeding
- <sub>`genera-212`, checked by an AI acting as a specialist</sub>

**Embolize or pack the pelvis first when a pelvic fracture causes shock?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Angioembolization / Preperitoneal packing plus external fixation / Laparotomy first when the abdomen is bleeding
- *It depends on:* Blood pressure response, binder in place, abdominal ultrasound, contrast leak, time to angiography, open fracture
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* WTA: pelvic fracture with shock; EAST: pelvic fracture hemorrhage
- *Documents:* [Preperitoneal packing for pelvic fracture-associated hemorrhage: A systematic review,…](https://doi.org/10.1016/j.amjsurg.2020.05.037) (2020); [To pack or plug: American Association for the Surgery of Trauma multicenter evaluation of…](https://doi.org/10.1097/ta.0000000000004856) (2026); [Rapid Endovascular Hemorrhage Control in Trauma: Joint Position Statement from the American…](https://doi.org/10.1016/j.jvir.2026.108978) (2026)
- *Also faced in:* [Radiology](radiology.md)
- <sub>`genera-049`, checked by an AI acting as a specialist</sub>

**Repeat angiography when a pelvic fracture keeps bleeding after embolization or packing?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Repeat angiography / Return to surgery to repack or search elsewhere / Correct clotting and watch closely
- *It depends on:* Units given since first treatment, blood pressure, lactate, other bleeding sites checked, clotting, first vessels treated
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* EAST: pelvic fracture hemorrhage
- <sub>`genera-213`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Penetrating injury</b> (10)</summary>

**Hand over clothing, bullets or blood samples to police now, or ask for legal papers first?**

- *When:* Triage · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Hand over with a signed record / Seal and hold until papers arrive / Ask hospital legal staff now
- *It depends on:* patient's consent, warrant or court order, state law, patient awake, items needed for care, chain of custody record
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* HHS: HIPAA and law enforcement; Local policy
- <sub>`genera-327`, draft</sub>

**Look inside the abdomen for a hidden diaphragm hole after a stab to the lower left chest?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Diagnostic laparoscopy after observation / Camera look through the chest when already needed / CT and later follow-up scan / Laparotomy now for shock or peritonitis
- *It depends on:* Side of the wound, blood or air in the chest, CT signs, peritonitis, ability to examine, hours since injury
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* WTA: diaphragm injury; EAST: penetrating thoracoabdominal trauma
- *Documents:* [The diagnosis and management of acute traumatic diaphragmatic injury: A Western Trauma…](https://doi.org/10.1097/ta.0000000000004554) (2025)
- <sub>`genera-214`, checked by an AI acting as a specialist</sub>

**Open the sac around the heart, or repeat ultrasound, when a wound near the heart has a normal first scan?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Repeat ultrasound and observe / CT of the chest / Surgical window into the heart sac / Open the chest or breastbone now
- *It depends on:* Blood in the left chest, blood pressure trend, wound path, ultrasound image quality, neck veins, chest CT result
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* WTA: penetrating chest injury
- *Documents:* [Western Trauma Association critical decisions in trauma: Penetrating thoracic injury](https://doi.org/10.1097/ta.0000000000004853) (2026)
- <sub>`genera-215`, checked by an AI acting as a specialist</sub>

**Scan, observe or operate for a stab wound to the flank or back?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* CT with contrast, adding rectal contrast when needed / Serial exams in hospital / Laparotomy now / Discharge after a shallow wound is proven
- *It depends on:* Blood pressure, peritonitis, wound depth, blood in urine, colon near the track, ability to examine
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* EAST: penetrating abdominal trauma
- <sub>`genera-216`, checked by an AI acting as a specialist</sub>

**Operate at once or observe a stab wound to the front of the abdomen?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Laparotomy now / Serial exams in hospital / Diagnostic laparoscopy / Local wound exploration then discharge
- *It depends on:* Blood pressure, peritonitis, bowel or fat protruding, local wound exploration, CT findings, ability to examine
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* WTA: abdominal stab wounds; EAST: penetrating abdominal trauma
- <sub>`genera-050`, checked by an AI acting as a specialist</sub>

**Operate at once or scan first for a gunshot wound to the abdomen in a stable adult?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Laparotomy now / CT then serial exams / Diagnostic laparoscopy for a grazing path
- *It depends on:* Blood pressure, peritonitis, path through liver or body wall only, ability to examine, bleeding from rectum or bladder, surgical team in house
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* WTA: abdominal gunshot wounds
- *Documents:* [Evaluation and management of abdominal gunshot wounds: A Western Trauma Association critical…](https://doi.org/10.1097/ta.0000000000002410) (2019)
- <sub>`genera-217`, checked by an AI acting as a specialist</sub>

**Divert the bowel for a rectal wound below the lining of the belly?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Diverting loop stoma / Repair through the anus / Repair plus diverting stoma
- *It depends on:* Wound size and level on scope, reachable through the anus, bladder or vessel injury, pelvic fracture, shock, contamination
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* WTA: rectal injury
- *Documents:* [Diagnosis and management of traumatic rectal injury: A Western Trauma Association critical…](https://doi.org/10.1097/ta.0000000000004093) (2023)
- <sub>`genera-218`, checked by an AI acting as a specialist</sub>

**Open or leave alone a blood collection behind the bowel found at trauma surgery?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Explore after gaining vessel control / Leave closed and image afterward / Pack and embolize
- *It depends on:* Location near midline or kidney or pelvis, bullet or blunt mechanism, growing or pulsing, shock, pre-operative CT, vessel control ready
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* WTA: abdominal vascular injury
- *Documents:* [Western Trauma Association critical decisions in trauma: Update on the management of abdominal…](https://doi.org/10.1097/ta.0000000000005251) (2026)
- <sub>`genera-219`, checked by an AI acting as a specialist</sub>

**Repair, resect and join, or divert a colon wound from a bullet or knife?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Simple repair / Resect and join / Staple off and join at a second operation / Resect with a stoma
- *It depends on:* Share of bowel wall destroyed, blood supply, shock and transfusion, vasopressor need, stool spill, hours to surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* EAST: penetrating colon injury
- *Documents:* [Management of penetrating intraperitoneal colon injuries: A meta-analysis and practice…](https://doi.org/10.1097/ta.0000000000002146) (2019); [Primary repair versus resection for American Association for the Surgery of Trauma grades I…](https://doi.org/10.1097/ta.0000000000004649) (2025)
- <sub>`genera-220`, checked by an AI acting as a specialist</sub>

**Stop antibiotics at one day or continue after surgery for a penetrating bowel wound?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop within a day / Continue a short treatment course for established infection / Repeat doses only around the next operation
- *It depends on:* Bowel opened, hours from injury to surgery, stool spill, abdomen left open, blood loss, fever or proven infection
- *AI:* ● recommends. Today: early research
- *Guidance to check:* EAST: antibiotics in penetrating abdominal trauma; AAST: antibiotic prophylaxis in trauma
- *Documents:* [Prophylactic antibiotic use in penetrating abdominal trauma: an Eastern Association for the…](https://doi.org/10.1097/ta.0b013e3182701902) (2012); [Antibiotic prophylaxis in trauma: Global Alliance for Infection in Surgery, Surgical Infection…](https://doi.org/10.1097/ta.0000000000004233) (2024)
- <sub>`genera-221`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Perforated ulcer</b> (3)</summary>

**Operate, or treat without surgery, for a perforated ulcer that may have sealed?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Repair now / Stomach tube, acid suppression and antibiotics with rescue surgery ready / Comfort-focused care
- *It depends on:* Peritonitis, blood pressure and lactate, leak on contrast CT, hours since onset, age and frailty, stated goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Perforated and bleeding peptic ulcer: WSES guidelines](https://doi.org/10.1186/s13017-019-0283-9) (2020)
- <sub>`genera-222`, checked by an AI acting as a specialist</sub>

**Patch or resect a perforated stomach or duodenal ulcer?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Patch, with biopsy if in the stomach / Cut out the ulcer and close / Resect part of the stomach / Damage control with drainage tubes
- *It depends on:* Hole over 2 cm, stomach or duodenum, suspected cancer, shock, tissue quality, failed ulcer treatment
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- *Documents:* [Perforated and bleeding peptic ulcer: WSES guidelines](https://doi.org/10.1186/s13017-019-0283-9) (2020)
- <sub>`genera-223`, checked by an AI acting as a specialist</sub>

**Add repeat endoscopy to H. pylori testing after a perforated ulcer repair?**

- *When:* Hand over and follow up · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* H. pylori testing with proof of cure / H. pylori testing plus endoscopy with biopsies / H. pylori testing plus gastrin level
- *It depends on:* Stomach or duodenal site, biopsy taken at surgery, H. pylori result, anti-inflammatory or aspirin use, smoking, weight loss
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACG: Helicobacter pylori infection
- *Documents:* [ACG Clinical Guideline: Treatment of Helicobacter pylori Infection](https://doi.org/10.14309/ajg.0000000000002968) (2024)
- <sub>`genera-224`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Pilonidal disease</b> (1)</summary>

**Drain, treat in clinic or do flap surgery for pilonidal disease?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Drain the abscess only / Hair removal with phenol or pit picking / Excision with off-midline flap / Excise and leave open
- *It depends on:* Abscess now, number of flares, size and side openings, earlier surgery, hair and body size, time off work
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCRS: pilonidal disease
- *Documents:* [The American Society of Colon and Rectal Surgeons' Clinical Practice Guidelines for the…](https://doi.org/10.1097/dcr.0000000000001237) (2019)
- <sub>`genera-225`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Problems after bowel surgery</b> (6)</summary>

**Drain, divert or take down a leaking bowel join?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Antibiotics plus drain / Washout and diverting stoma / Take down the join and make an end stoma / Vacuum sponge or stent by scope
- *It depends on:* Sepsis or peritonitis, contained or free leak on CT, height of join, stoma already in place, days since surgery, tissue condition
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SIS: intra-abdominal infection
- *Documents:* [The Surgical Infection Society Guidelines on the Management of Intra-Abdominal Infection: 2024…](https://doi.org/10.1089/sur.2024.137) (2024)
- <sub>`genera-226`, checked by an AI acting as a specialist</sub>

**Operate on a bowel-to-skin fistula or keep healing it without surgery?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue nutrition, wound care and wait / Planned resection after several months / Drain new infection first / Urgent surgery for bleeding or dead bowel
- *It depends on:* Months since last surgery, daily output, blockage beyond the fistula, albumin and weight, infection drained, cancer or radiation
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASPEN: enterocutaneous fistula
- <sub>`genera-228`, checked by an AI acting as a specialist</sub>

**Return to the operating room, embolize or transfuse for bleeding after abdominal surgery?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Transfuse, correct clotting and watch / Scope to stop bleeding at the join / Embolize / Return to operating room
- *It depends on:* Blood pressure trend, hemoglobin fall, blood in drain or stool, clotting and blood thinners, time since surgery, CT angiography
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`genera-052`, checked by an AI acting as a specialist</sub>

**Save, redo or give up a low rectal join that still leaks months later?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Keep the stoma and reassess healing / Scope or through-anus closure / Redo the join at an expert center / Permanent stoma
- *It depends on:* Size of the cavity, earlier radiation, cancer recurrence ruled out, pelvic pain or sepsis, expected bowel control, patient preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`genera-229`, checked by an AI acting as a specialist</sub>

**Scan, place a stomach tube or keep waiting when the bowel stays asleep after surgery?**

- *When:* Monitor · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Correct salts and cut opioids while waiting / Stomach tube for vomiting plus CT / Start intravenous feeding when long fasting is expected
- *It depends on:* Days since surgery, vomiting and belly swelling, fever or fast pulse, potassium, opioid use, food intake
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCRS: enhanced recovery after colorectal surgery
- *Documents:* [Clinical practice guidelines for enhanced recovery after colon and rectal surgery from the…](https://doi.org/10.1007/s00464-022-09758-x) (2023)
- <sub>`genera-230`, checked by an AI acting as a specialist</sub>

**Scan, reoperate or watch when pulse and inflammation markers rise after a bowel join?**

- *When:* Monitor · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* CT with contrast / Reoperate now / Repeat blood tests and exam in hours
- *It depends on:* C-reactive protein trend, pulse and temperature, belly pain, ileus, day after surgery, steroid use
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* Local policy
- <sub>`genera-051`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Recovery after injury</b> (3)</summary>

**Is the risk of lasting stress or depression high enough to refer before leaving the trauma ward?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Mental health visit before discharge / Booked referral after discharge / Repeat the screen by phone within weeks / Same-day psychiatric assessment for suicidal thoughts
- *It depends on:* injury screening score, past mental illness, fear of dying at the time, assault as the cause, suicidal thoughts, support at home
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACS: mental health screening in trauma
- *Documents:* [Validation of the Injured Trauma Survivor Screen: An American Association for the Surgery of…](https://doi.org/10.1097/TA.0000000000003079) (2021)
- <sub>`genera-257`, draft</sub>

**Is the risk of another shooting or assault high enough to start a violence program before discharge?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Violence program worker at the bedside now / Social work safety plan and later referral / Delay discharge until a safe place is found
- *It depends on:* past violent injury, ongoing threat, weapon access, substance use, age, safe place to go, wish to take part
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACS: hospital-based violence intervention
- <sub>`genera-258`, draft</sub>

**Send the patient back to the hospital near home once the trauma center's part is done?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Transfer back now with a named accepting doctor / Stay until the next planned surgery / Go straight to rehabilitation or home
- *It depends on:* surgery still planned, drains and wound needs, services at the local hospital, family wishes, insurance and transport, trauma bed pressure
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* ACS: interfacility transfer after trauma
- <sub>`genera-291`, draft</sub>

</details>

<details>
<summary><b>Risk before surgery</b> (3)</summary>

**Go ahead, delay to improve health, or offer a smaller operation given predicted risk?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Go ahead / Delay for optimization / Offer smaller procedure or no surgery
- *It depends on:* Procedure, age, daily function or frailty, heart or lung or kidney disease, urgency, patient goals
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACS: surgical risk calculator; ACC/AHA: perioperative cardiovascular care
- <sub>`genera-053`, checked by an AI acting as a specialist</sub>

**Give clot-preventing heparin around abdominal surgery, and from when?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Heparin plus compression devices from before or soon after surgery / Compression devices alone / Start heparin once bleeding risk falls
- *It depends on:* Clot risk score, cancer, prior clot, bleeding risk and spinal catheter, kidney function, length of surgery
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ASH: venous thromboembolism prevention in surgical patients; ASCRS: venous thromboembolism prevention
- *Documents:* [The American Society of Colon and Rectal Surgeons Clinical Practice Guidelines for the…](https://doi.org/10.1097/dcr.0000000000002975) (2023)
- <sub>`genera-231`, checked by an AI acting as a specialist</sub>

**Go ahead with planned colon surgery when the bowel cleansing was not finished?**

- *When:* Dose and deliver · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Go ahead today / Give more cleansing and go later today / Rebook
- *It depends on:* how much was taken, stool still passing, side of the colon, oral antibiotic taken or not, scope needed during surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCRS: bowel preparation before colon surgery
- <sub>`genera-315`, draft</sub>

</details>

<details>
<summary><b>Severe colon infection</b> (1)</summary>

**Remove the colon, divert with washout or continue drugs for worsening C. difficile colitis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue drugs with review in hours / Total colon removal with end ileostomy / Loop ileostomy with colon washout / Fecal microbiota transplant when surgery is too risky
- *It depends on:* Vasopressor need, lactate, white cell count, mental state, megacolon or perforation on CT, age and frailty
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCRS: Clostridioides difficile infection; ACG: Clostridioides difficile infection
- *Documents:* [The American Society of Colon and Rectal Surgeons Clinical Practice Guidelines for the…](https://doi.org/10.1097/dcr.0000000000002047) (2021)
- <sub>`genera-066`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Severe limb injury</b> (3)</summary>

**Go straight to surgery or get CT angiography for an injured limb with a weak pulse?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Surgery now for hard signs / CT angiography for a low pressure ratio or soft signs / Repeat exams when the ratio is normal
- *It depends on:* Pulsing bleed or growing swelling, absent pulse or cold limb, ankle to arm pressure ratio, fracture or dislocation, shock, nerve loss
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* WTA: limb vascular injury; EAST: lower limb artery injury
- *Documents:* [Extremity vascular injury: A Western Trauma Association critical decisions algorithm](https://doi.org/10.1097/ta.0000000000004186) (2024)
- *Also faced in:* [Emergency medicine](emergency-medicine.md)
- <sub>`genera-232`, checked by an AI acting as a specialist</sub>

**Open the leg compartments at the same time as repairing a limb artery?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Fasciotomy at the same operation / Watch closely with repeated exams / Continuous pressure monitoring
- *It depends on:* Hours without blood flow, combined vein injury, calf firmness, compartment pressure, crush injury, ability to examine later
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* WTA: peripheral vascular injury; AAOS: acute compartment syndrome
- *Documents:* [Extremity vascular injury: A Western Trauma Association critical decisions algorithm](https://doi.org/10.1097/ta.0000000000004186) (2024)
- <sub>`genera-054`, checked by an AI acting as a specialist</sub>

**Shunt the artery first or fix the bone first in a broken limb without a pulse?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Temporary shunt then fix the bone / Repair the artery first / Quick external fixation then repair the artery
- *It depends on:* Hours without blood flow, bone stability, wound contamination, shock, feeling and movement, both teams present
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* WTA: limb vascular injury
- *Documents:* [Extremity vascular injury: A Western Trauma Association critical decisions algorithm](https://doi.org/10.1097/ta.0000000000004186) (2024)
- <sub>`genera-233`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Soft tissue tumors</b> (3)</summary>

**Biopsy or go straight to surgery for a mass behind the abdominal organs?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Refer to a sarcoma center before any procedure / Needle biopsy from the back / Planned removal without biopsy for a typical fatty tumor
- *It depends on:* Fat content and enhancement on CT, possible lymphoma or germ cell tumor, hormone-making tumor ruled out, organs involved, symptoms, sarcoma center access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: soft tissue sarcoma
- <sub>`genera-234`, checked by an AI acting as a specialist</sub>

**Image and biopsy a soft tissue lump before removing it, or excise it directly?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* MRI then core needle biopsy / Refer to a sarcoma center before any biopsy / Excise a small superficial lump directly
- *It depends on:* Size over 5 cm, depth below the fascia, growth rate, firmness and fixation, pain, ultrasound appearance
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: soft tissue sarcoma
- <sub>`genera-067`, checked by an AI acting as a specialist</sub>

**Re-excise or watch after a lump removed without planning proves to be a sarcoma?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Refer to a sarcoma center for re-excision / Radiation plus re-excision / Close surveillance with MRI
- *It depends on:* Margin status, grade, tumor size and depth, residual tumor on MRI, site and expected function loss, patient preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: soft tissue sarcoma
- <sub>`genera-068`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Spleen removal</b> (5)</summary>

**Give antibiotics at once and admit for fever in a person without a spleen?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Intravenous antibiotics now and admit / Take the standby antibiotic and come to the emergency department / Observe for some hours after the first dose when well
- *It depends on:* Temperature, blood pressure and pulse, years since spleen removal, vaccines received, standby antibiotic taken, child or adult
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`genera-235`, checked by an AI acting as a specialist</sub>

**Remove the spleen for immune low platelets now, or try another drug first?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Another drug line first / Laparoscopic spleen removal / Watch when bleeding is minor
- *It depends on:* Months since diagnosis, drugs already failed, bleeding, age and clot risk, vaccines done, pregnancy plans
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASH: immune thrombocytopenia
- *Documents:* [American Society of Hematology 2026 guidelines for immune thrombocytopenia: initial and…](https://doi.org/10.1182/bloodadvances.2026021269) (2026)
- <sub>`genera-236`, checked by an AI acting as a specialist</sub>

**Treat or watch a splenic artery aneurysm in someone who may become pregnant?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Coil or stent before pregnancy / Open or laparoscopic repair / Watch with repeat scans
- *It depends on:* Aneurysm size, true or false aneurysm, pregnant now, symptoms, portal hypertension, artery anatomy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SVS: visceral artery aneurysms
- *Documents:* [The Society for Vascular Surgery clinical practice guidelines on the management of visceral…](https://doi.org/10.1016/j.jvs.2020.01.039) (2020)
- <sub>`genera-237`, checked by an AI acting as a specialist</sub>

**Give spleen-removal vaccines before surgery, before discharge or at a later visit?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Vaccinate well before planned surgery / Vaccinate before discharge / Vaccinate at an early booked visit
- *It depends on:* Planned or emergency surgery, days until surgery, rituximab or chemotherapy, vaccine history, age, chance of missed follow-up
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CDC: adult immunization schedule; CDC: child and adolescent immunization schedule
- *Documents:* [Recommended Adult Immunization Schedule for ages 19 years or older; 2025 U.S.](https://www.cdc.gov/vaccines/hcp/imz-schedules/downloads/adult/adult-combined-schedule.pdf) (2025)
- <sub>`genera-238`, checked by an AI acting as a specialist</sub>

**Scan for a portal vein clot when pain or fever follows spleen removal?**

- *When:* Monitor · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Contrast CT today, also checking for abscess or pancreas leak / Doppler ultrasound today / Start heparin while the scan is arranged / Repeat exam and blood tests first when signs are mild
- *It depends on:* Days since surgery, large spleen or blood cancer, platelet rise, fever, belly pain or bloating, bleeding risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`genera-239`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Stoma problems</b> (8)</summary>

**Admit or treat at home when a new ileostomy puts out too much fluid?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Admit for intravenous fluids / Same-day clinic fluids and blood tests / Home salt solution, loperamide and next-day call
- *It depends on:* Daily output, urine amount, dizziness and blood pressure, sodium, magnesium and creatinine, diuretic or blood pressure drugs, infection or partial blockage
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCRS: ostomy surgery
- *Documents:* [The American Society of Colon and Rectal Surgeons Clinical Practice Guidelines for Ostomy…](https://doi.org/10.1097/dcr.0000000000002498) (2022)
- <sub>`genera-240`, checked by an AI acting as a specialist</sub>

**Flush, scan or operate when an ileostomy stops working?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Gentle flush of the stoma by a trained clinician / Drainage tube, fluids and CT / Surgery for a twist, trapped hernia or dead bowel
- *It depends on:* Hours without output, vomiting and cramps, recent high-fiber meal, swelling beside the stoma, stoma color, days since surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`genera-241`, checked by an AI acting as a specialist</sub>

**Is dehydration risk high enough to set up home fluids or early checks after a new ileostomy?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Usual teaching and clinic visit / Output diary with blood tests within days / Booked infusion visits or home fluids / Stay until output settles
- *It depends on:* daily stoma output, creatinine at discharge, diuretic or blood pressure drugs, age, diabetes, ability to measure output at home
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ASCRS: ostomy surgery
- *Documents:* [The American Society of Colon and Rectal Surgeons Clinical Practice Guidelines for Ostomy…](https://doi.org/10.1097/dcr.0000000000002498) (2022); [Predicting the Risk of Readmission From Dehydration After Ileostomy Formation: The Dehydration…](https://doi.org/10.1097/DCR.0000000000001217) (2018)
- <sub>`genera-259`, draft</sub>

**Mark the stoma spot now, or wait for the stoma nurse, before urgent bowel surgery?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Surgeon marks it now / Hold briefly for the stoma nurse / Mark several spots and choose in surgery
- *It depends on:* hours until surgery, trained marker on site, body shape and skin folds, patient able to sit up, likely stoma type
- *AI:* ● recommends. Today: early research
- *Guidance to check:* WOCN Society: stoma site marking; ASCRS: stoma site marking
- *Documents:* [WOCN Society, AUA, and ASCRS Position Statement on Preoperative Stoma Site Marking for…](https://doi.org/10.1097/WON.0000000000000820) (2021); [Preoperative stoma site marking for fecal diversions (ileostomy and colostomy): position…](https://doi.org/10.1503/cjs.022320) (2022)
- <sub>`genera-308`, draft</sub>

**Revise a dark or sunken new stoma tonight or watch it?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Return to surgery now / Recheck every few hours when only the surface is dark / Local revision later for narrowing
- *It depends on:* Depth of dark tissue on test-tube or scope view, stoma below the skin, belly pain, fever and lactate, vasopressor use, hours since surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCRS: ostomy surgery
- *Documents:* [The American Society of Colon and Rectal Surgeons Clinical Practice Guidelines for Ostomy…](https://doi.org/10.1097/dcr.0000000000002498) (2022)
- <sub>`genera-242`, checked by an AI acting as a specialist</sub>

**Which stoma patient should the stoma nurse see first today?**

- *When:* Monitor · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Going home today first / Leaking or damaged skin first / First-day new stomas first
- *It depends on:* day after surgery, leaking or sore skin, discharge planned today, stoma color or output worry, skill of patient or helper
- *AI:* ■ acts. Today: human judgment
- *Guidance to check:* WOCN Society: stoma nursing care
- <sub>`genera-309`, draft</sub>

**Which fix when the stoma pouch keeps leaking and the skin is raw?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Refit with a different pouch or barrier / Treat the skin rash and refit / Send to the stoma nurse or surgeon this week
- *It depends on:* stoma height and shape, skin folds or hernia, output thickness, current pouch and cut size, rash pattern
- *AI:* ● recommends. Today: early research
- *Guidance to check:* WOCN Society: skin problems around a stoma
- <sub>`genera-310`, draft</sub>

**Send a new stoma patient home before they can empty the pouch alone?**

- *When:* Hand over and follow up · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Home with daily nurse visits / One more day of teaching / Short stay in a nursing facility
- *It depends on:* practice done so far, helper at home, daily output, home nurse start date, supplies in hand, eyesight and hand use
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* ASCRS: ostomy surgery; WOCN Society: stoma education before discharge
- <sub>`genera-311`, draft</sub>

</details>

<details>
<summary><b>Stomach tumors</b> (5)</summary>

**Do a camera look inside the belly before treating stomach cancer that seems removable?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Laparoscopy with washings first / Start treatment without laparoscopy / Endoscopic removal of an early tumor
- *It depends on:* Tumor depth, enlarged nodes, fluid in the belly, spreading cell type, suited to endoscopic removal, fitness
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NCCN: gastric cancer
- *Documents:* [Gastric Cancer, Version 2.2025, NCCN Clinical Practice Guidelines In Oncology](https://doi.org/10.6004/jnccn.2025.0022) (2025)
- <sub>`genera-243`, checked by an AI acting as a specialist</sub>

**Bypass, stent or radiation when incurable stomach cancer bleeds or blocks?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Radiation / Stent through the blockage / Surgical or endoscopic bypass / Venting tube with comfort care
- *It depends on:* Bleeding or blockage, expected survival, fluid or tumor in the belly, tumor site, drug treatment options, stated goals
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASTRO: gastric cancer; NCCN: gastric cancer
- *Documents:* [Radiation Therapy for Gastric Cancer: An ASTRO Clinical Practice Guideline](https://doi.org/10.1016/j.prro.2025.10.010) (2026)
- <sub>`genera-244`, checked by an AI acting as a specialist</sub>

**Remove by scope, operate or watch a carcinoid tumor of the stomach?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Endoscopic removal and surveillance / Watch tiny tumors / Stomach resection with nodes / Find and remove a gastrin-making tumor
- *It depends on:* Gastrin level, atrophic gastritis, tumor size and number, grade, depth, enlarged nodes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NANETS: gastric neuroendocrine tumors; NCCN: neuroendocrine tumors
- <sub>`genera-245`, checked by an AI acting as a specialist</sub>

**Remove, watch or shrink with imatinib first a stromal tumor of the stomach?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Resect now / Watch with endoscopic ultrasound / Imatinib first, then resect
- *It depends on:* Tumor size, irregular edge or ulcer, bleeding, site near the esophagus, gene mutation type, surgical risk
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACG: subepithelial lesions; NCCN: gastrointestinal stromal tumors
- *Documents:* [ACG Clinical Guideline: Diagnosis and Management of Gastrointestinal Subepithelial Lesions](https://doi.org/10.14309/ajg.0000000000002100) (2023)
- <sub>`genera-246`, checked by an AI acting as a specialist</sub>

**Remove part or all of the stomach, and how many nodes, for curable stomach cancer?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Part of the stomach with wide node removal / Whole stomach with wide node removal / Smaller node removal in a frail person
- *It depends on:* Tumor site, distance to upper edge, spreading cell type, inherited CDH1 variant, frailty and nutrition, response to drugs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NCCN: gastric cancer
- *Documents:* [Gastric Cancer, Version 2.2025, NCCN Clinical Practice Guidelines In Oncology](https://doi.org/10.6004/jnccn.2025.0022) (2025)
- <sub>`genera-247`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Surgical consult list</b> (1)</summary>

**Which waiting surgical consult should be seen first tonight?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Sickest by vital signs first / Likely dead bowel or bleeding first / Longest wait first when all are stable
- *It depends on:* blood pressure and pulse, belly signs, lactate or white cell trend, time already waiting, scan findings, age and immune state
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACS: emergency general surgery standards
- <sub>`genera-303`, draft</sub>

</details>

<details>
<summary><b>Surgical drains</b> (2)</summary>

**Does this change in drain fluid mean a leak, bleeding or normal healing?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Keep watching and record hourly or daily / Send fluid for tests today / Call the surgeon now for urgent review
- *It depends on:* color and thickness, volume change, days since surgery, pulse and fever, fluid test results
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`genera-297`, draft</sub>

**Take out this belly drain today, or leave it in?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Remove it today / Test the fluid, then decide / Leave it and review tomorrow
- *It depends on:* daily volume, color and smell of the fluid, fluid bilirubin or amylase level, fever, operation done
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`genera-296`, draft</sub>

</details>

<details>
<summary><b>Surgical safety</b> (4)</summary>

**Send this removed tissue fresh, in preservative or for a frozen look?**

- *When:* Diagnose · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Fresh to the lab at once / In preservative / Frozen section now / Split between methods
- *It depends on:* suspected diagnosis, tests likely needed, time to reach the lab, would the answer change surgery now, sample size
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AORN: specimen management; CAP: surgical specimen handling
- *Documents:* [Guidelines in Practice: Specimen Management](https://doi.org/10.1002/aorn.13518) (2021)
- <sub>`genera-314`, draft</sub>

**Does a change in the planned operation need a fresh consent talk before starting?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Talk again and sign a new form / Go ahead under the signed form / Postpone so the patient can think
- *It depends on:* what changed, risk added, words on the signed form, patient awake and not sedated, urgency
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* CMS: surgical informed consent; Joint Commission: consent and time-out
- <sub>`genera-312`, draft</sub>

**X-ray, search again or close when the sponge or instrument count is wrong?**

- *When:* Dose and deliver · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Stop and search the wound and room / X-ray before closing, read at once / Close a dying patient and image as soon as stable
- *It depends on:* item missing, patient stability, body cavity open, emergency operation, staff change during surgery, X-ray quality, tagged sponges in use
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AORN: retained surgical items
- *Documents:* [Guidelines in Practice: Prevention of Unintentionally Retained Surgical Items](https://doi.org/10.1002/aorn.13804) (2022)
- <sub>`genera-274`, draft</sub>

**Wait, swap patients or postpone when an instrument tray is missing or not sterile?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Wait for a new tray / Do the next patient first / Use a suitable other tray / Postpone
- *It depends on:* time to get another tray, other trays that would do, patient already asleep, urgency, rest of the day's list
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* AORN: sterilization and instrument care
- <sub>`genera-313`, draft</sub>

</details>

<details>
<summary><b>Surgical waiting list</b> (2)</summary>

**Move a patient up the planned surgery waiting list because waiting has become riskier?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Move up now / Same place with a set review date / Treat or support while waiting / Refer to a hospital with a shorter wait
- *It depends on:* diagnosis and agreed priority level, weeks waited, emergency visits while waiting, pain and lost function, cancer or organ at risk, other illnesses, missed contact because of language or distance
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACS: medically necessary time-sensitive procedures
- *Documents:* [Medically Necessary, Time-Sensitive Procedures: Scoring System to Ethically and Efficiently…](https://doi.org/10.1016/j.jamcollsurg.2020.04.011) (2020)
- <sub>`genera-280`, draft</sub>

**Who gets the first new date when several operations were canceled?**

- *When:* Hand over and follow up · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Rebook by risk of delay, within a week when the condition is time-limited / Rebook by longest wait when risk is equal / Send to another hospital with space
- *It depends on:* safe limit for each condition, days since cancellation, number of earlier cancellations, tests or blood thinner plans that will expire, travel and home support, intensive care bed needed
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* WSES: timing in acute care surgery
- *Documents:* [The new timing in acute care surgery (new TACS) classification: a WSES Delphi consensus study](https://doi.org/10.1186/s13017-023-00499-3) (2023)
- <sub>`genera-281`, draft</sub>

</details>

<details>
<summary><b>Surgical ward at night</b> (1)</summary>

**Wake the attending surgeon about this patient now, or carry on until morning rounds?**

- *When:* Monitor · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Call the attending now / Ask the senior resident to see the patient first / Set clear limits and recheck in an hour
- *It depends on:* change since evening review, days since surgery, pain and belly signs, oxygen and pulse, what has been tried, resident experience
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ACGME: resident supervision; Joint Commission: handoff communication
- <sub>`genera-304`, draft</sub>

</details>

<details>
<summary><b>Trauma in pregnancy</b> (4)</summary>

**Do the CT an injured pregnant woman needs now, or limit imaging?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* CT now as for any injured adult / Ultrasound and X-rays with observation / MRI when stable and it causes no delay
- *It depends on:* Blood pressure, mechanism, belly or head findings, weeks pregnant, ultrasound result, CT covering several regions
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* EAST: pregnancy and trauma; ACOG: imaging in pregnancy
- *Documents:* [Trauma in pregnancy: A systematic review, meta-analysis, and practice management guideline…](https://doi.org/10.1097/ta.0000000000004661) (2025)
- <sub>`genera-248`, checked by an AI acting as a specialist</sub>

**Deliver the baby early for an injured mother in deepening shock before her heart stops?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Control bleeding and keep the uterus off the great veins / Emergency cesarean during trauma surgery / Deliver at once if the pulse is lost
- *It depends on:* Uterus above the navel, response to blood, bleeding source, baby alive, minutes to operating room, penetrating womb injury
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* EAST: pregnancy and trauma; WTA: pregnancy in trauma
- *Documents:* [Trauma in pregnancy: A systematic review, meta-analysis, and practice management guideline…](https://doi.org/10.1097/ta.0000000000004661) (2025); [Pregnancy in trauma-A Western Trauma Association algorithm](https://doi.org/10.1097/ta.0000000000003740) (2022)
- <sub>`genera-249`, checked by an AI acting as a specialist</sub>

**Keep monitoring or deliver for suspected placental separation after injury with a normal fetal trace?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Admit for continuous monitoring and repeat blood tests / Deliver now / Transfer to a center with newborn intensive care
- *It depends on:* Contractions, tender or hard uterus, vaginal bleeding, fibrinogen trend, weeks pregnant, mother's blood pressure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* EAST: pregnancy and trauma; SOGC: trauma in pregnancy
- *Documents:* [Trauma in pregnancy: A systematic review, meta-analysis, and practice management guideline…](https://doi.org/10.1097/ta.0000000000004661) (2025)
- <sub>`genera-250`, checked by an AI acting as a specialist</sub>

**Monitor the fetus for a few hours or admit overnight after injury in later pregnancy?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Several hours of monitoring then home / Admit for a day of monitoring / Transfer to obstetric trauma center
- *It depends on:* Weeks pregnant, contractions or belly pain, vaginal bleeding, mechanism, fetal heart tracing, Rh type
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* EAST: pregnancy and trauma
- *Documents:* [Trauma in pregnancy: A systematic review, meta-analysis, and practice management guideline…](https://doi.org/10.1097/ta.0000000000004661) (2025); [Pregnancy in trauma-A Western Trauma Association algorithm](https://doi.org/10.1097/ta.0000000000003740) (2022)
- <sub>`genera-055`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Unread surgical tissue report</b> (1)</summary>

**Which unread surgical tissue reports must reach a surgeon today?**

- *When:* Hand over and follow up · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Phone the surgeon or covering partner now / Send to today's work list / Leave for the booked visit
- *It depends on:* cancer word or positive edge, expected or surprise result, days since report, surgeon away, patient's next visit date
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CAP: urgent and unexpected tissue results; Joint Commission: critical results
- <sub>`genera-326`, draft</sub>

</details>

<details>
<summary><b>Urinary catheter after surgery</b> (1)</summary>

**Which day should the bladder catheter come out after low rectal surgery?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Day after surgery / Two to three days after surgery / Later, after a bladder X-ray or urology advice
- *It depends on:* depth of pelvic surgery, bladder injury or repair, epidural in place, past trouble passing urine, prostate symptoms
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCRS: enhanced recovery after colon surgery; CDC: catheter infection prevention
- *Documents:* [Clinical practice guidelines for enhanced recovery after colon and rectal surgery from the…](https://doi.org/10.1007/s00464-022-09758-x) (2023)
- <sub>`genera-301`, draft</sub>

</details>

<details>
<summary><b>Waiting for emergency surgery</b> (1)</summary>

**Feed a fasting patient whose emergency operation keeps slipping down the list?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Meal now and fast again from a set time / Clear fluids until called / Stay fasted with fluid by vein
- *It depends on:* realistic start time, hours already fasted, vomiting or bowel blockage, diabetes drugs, age and frailty
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* ASA: fasting before anesthesia
- <sub>`genera-302`, draft</sub>

</details>

<details>
<summary><b>Wound infection</b> (6)</summary>

**Give bowel cleansing with oral antibiotics before planned colon or rectal surgery?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Mechanical cleansing plus oral antibiotics / Oral antibiotics alone / No preparation
- *It depends on:* Planned or emergency surgery, bowel blockage, side of the colon, kidney function, antibiotic allergy, ability to finish the preparation at home
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCRS: bowel preparation before colorectal surgery; SIS: bowel preparation before colorectal surgery
- *Documents:* [American Society of Colon and Rectal Surgeons and Surgical Infection Society Clinical Practice…](https://doi.org/10.1097/dcr.0000000000004578) (2026)
- <sub>`genera-251`, checked by an AI acting as a specialist</sub>

**Is infection risk high enough to use a vacuum dressing or leave the skin open after belly surgery?**

- *When:* Risk and prognosis · *Clinical task:* [risk and prognosis](../docs/SCAFFOLDS.md#estimate)
- *Options:* Close the skin with a standard dressing / Close the skin with a vacuum dressing / Leave the skin open and close it days later
- *It depends on:* contamination, emergency surgery, body mass index, diabetes, smoking, length of surgery, stoma nearby
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ASCRS: surgical site infection prevention
- *Documents:* [The American Society of Colon and Rectal Surgeons Clinical Practice Guidelines for Preventing…](https://doi.org/10.1097/dcr.0000000000003450) (2024); [Does Prophylactic Negative-Pressure Wound Therapy Prevent Surgical Site Infection After…](https://doi.org/10.1007/s00268-023-06908-7) (2023)
- <sub>`genera-260`, draft</sub>

**Drain, re-operate or give antibiotics alone for a deep abscess after abdominal surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Antibiotics alone for a small collection / Drain through the skin plus antibiotics / Return to surgery
- *It depends on:* Size and position on CT, safe needle path, sepsis, suspected leak, days since surgery, clotting
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* SIS: intra-abdominal infection
- *Documents:* [The Surgical Infection Society Guidelines on the Management of Intra-Abdominal Infection: 2024…](https://doi.org/10.1089/sur.2024.137) (2024)
- <sub>`genera-252`, checked by an AI acting as a specialist</sub>

**Stop preventive antibiotics when the wound is closed or continue after surgery?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop at closure / Continue up to one day / Switch to a treatment course for infection found at surgery
- *It depends on:* Clean or contaminated operation, spilled bowel contents, infection already present, length of surgery, implant placed, kidney function
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCRS: surgical site infection prevention; CDC: surgical site infection prevention
- *Documents:* [The American Society of Colon and Rectal Surgeons Clinical Practice Guidelines for Preventing…](https://doi.org/10.1097/dcr.0000000000003450) (2024)
- <sub>`genera-253`, checked by an AI acting as a specialist</sub>

**Open this surgical wound or recheck it tomorrow?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Open and drain / Recheck in a day / Antibiotics for spreading redness / Urgent exploration
- *It depends on:* Redness spread, discharge, fever, pain out of proportion, days since surgery, mesh or implant
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: skin and soft tissue infection; SIS: surgical site infection
- *Documents:* [Practice guidelines for the diagnosis and management of skin and soft tissue infections: 2014…](https://doi.org/10.1093/cid/ciu444) (2014)
- <sub>`genera-056`, checked by an AI acting as a specialist</sub>

**Return to surgery at once when pink fluid leaks from a belly wound days after surgery?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Cover with moist dressing and return to surgery now / Urgent CT or bedside wound check when unclear / Binder and dressings when the gap is small and the patient unfit
- *It depends on:* Bowel visible, gap felt in the muscle layer, days since surgery, coughing or vomiting, fever, fitness for anesthesia
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`genera-254`, checked by an AI acting as a specialist</sub>

</details>

## Documents behind this page

208 of 324 decisions name a document. When one of these changes, the decisions that use it need another look.

<details>
<summary>See all 163 documents</summary>

| Document | From | Decisions | How far AI read it |
| :--- | :--- | ---: | :--- |
| [Diagnosis and Treatment of Acute Appendicitis: 2025 Edition of the World Society of Emergency Surgery Jerusalem Guidelines](https://doi.org/10.1001/jamasurg.2025.6218) (2026) | WSES | 6 | AI read the summary |
| [The American Society of Colon and Rectal Surgeons Clinical Practice Guidelines for Ostomy Surgery](https://doi.org/10.1097/dcr.0000000000002498) (2022) | American Society of Colon and Rectal Surgeons | 6 | AI saw it only in search results |
| [The American Society of Colon and Rectal Surgeons Clinical Practice Guidelines for the Management of Left-Sided Colonic Diverticulitis](https://doi.org/10.1097/dcr.0000000000004382) (2026) | American Society of Colon and Rectal Surgeons | 6 | AI saw it only in search results |
| [SAGES guideline for the diagnosis and treatment of appendicitis](https://doi.org/10.1007/s00464-024-10813-y) (2024) | SAGES | 5 | AI read the summary |
| [The American Association of Endocrine Surgeons Guidelines for Definitive Management of Primary Hyperparathyroidism](https://doi.org/10.1001/jamasurg.2016.2310) (2016) | American Association of Endocrine Surgeons | 5 | AI saw it only in search results |
| [The American Society of Colon and Rectal Surgeons Clinical Practice Guidelines for the Management of Anorectal Abscess, Fistula-in-Ano, and Rectovaginal Fistula](https://doi.org/10.1097/dcr.0000000000002473) (2022) | American Society of Colon and Rectal Surgeons | 5 | AI saw it only in search results |
| [American Association for the Surgery of Trauma emergency general surgery guideline summaries 2018: acute appendicitis, acute cholecystitis, acute diverticulitis, acute pancreatitis, and small bowel obstruction](https://doi.org/10.1136/tsaco-2018-000281) (2019) | AAST | 4 | AI read the summary |
| [Best Practices Guidelines: Management of Chest Wall Injuries](https://www.facs.org/media/qdgliayt/2025_tr_bestpracticesguidelines_chest-wall.pdf) (2025) | ACS | 4 | AI opened the full text |
| [Clinical practice guidelines for enhanced recovery after colon and rectal surgery from the American Society of Colon and Rectal Surgeons and the Society of American Gastrointestinal and Endoscopic Surgeons](https://doi.org/10.1007/s00464-022-09758-x) (2023) | American Society of Colon and Rectal Surgeons; SAGES | 4 | AI read the summary |
| [The new timing in acute care surgery (new TACS) classification: a WSES Delphi consensus study](https://doi.org/10.1186/s13017-023-00499-3) (2023) | WSES | 4 | AI read the summary |
| [Trauma in pregnancy: A systematic review, meta-analysis, and practice management guideline from the Eastern Association for the Surgery of Trauma](https://doi.org/10.1097/ta.0000000000004661) (2025) | EAST | 4 | AI read the summary |
| [Western Trauma Association critical decisions in trauma: Management of the open abdomen after damage control surgery](https://doi.org/10.1097/ta.0000000000002389) (2019) | WTA | 4 | AI saw it only in search results |
| [Adult blunt hepatic injury: A Western Trauma Association critical decisions algorithm](https://doi.org/10.1097/ta.0000000000004141) (2024) | WTA | 3 | AI saw it only in search results |
| [American Association for the Surgery of Trauma-World Society of Emergency Surgery Guidelines on the diagnosis and management of cervical vascular injuries](https://doi.org/10.1097/ta.0000000000004823) (2026) | AAST and WSES | 3 | AI opened the full text |
| [American Association for the Surgery of Trauma/American College of Surgeons Committee on Trauma: Clinical protocol for damage-control resuscitation for the adult trauma patient](https://doi.org/10.1097/ta.0000000000004088) (2024) | AAST/ACS-COT | 3 | AI read the summary |
| [American Association for the Surgery of Trauma/American College of Surgeons-Committee on Trauma clinical protocol for blunt splenic injury](https://doi.org/10.1097/ta.0000000000005157) (2026) | AAST and ACS | 3 | AI saw it only in search results |
| [American Association of Endocrine Surgeons Guidelines for Adrenalectomy: Executive Summary](https://doi.org/10.1001/jamasurg.2022.3544) (2022) | American Association of Endocrine Surgeons | 3 | AI read the summary |
| [Best Practices Guidelines: Geriatric Trauma Management](https://ww2.facs.org/media/ubyj2ubl/best-practices-guidelines-geriatric-trauma.pdf) (2023) | ACS | 3 | AI opened the full text |
| [Blunt splenic injury, Emergency Department to discharge: A Western Trauma Association critical decisions algorithm](https://doi.org/10.1097/ta.0000000000003829) (2023) | WTA | 3 | AI saw it only in search results |
| [Extremity vascular injury: A Western Trauma Association critical decisions algorithm](https://doi.org/10.1097/ta.0000000000004186) (2024) | WTA | 3 | AI saw it only in search results |
| [Practice guidelines for the diagnosis and management of skin and soft tissue infections: 2014 update by the Infectious Diseases Society of America](https://doi.org/10.1093/cid/ciu444) (2014) | IDSA | 3 | AI read the summary |
| [SAGES guidelines for the use of laparoscopy during pregnancy](https://doi.org/10.1007/s00464-024-10810-1) (2024) | SAGES | 3 | AI read the summary |
| [The American Society of Colon and Rectal Surgeons Clinical Practice Guidelines for the Management of Colon Cancer](https://doi.org/10.1097/dcr.0000000000002323) (2022) | American Society of Colon and Rectal Surgeons | 3 | AI saw it only in search results |
| [The American Society of Colon and Rectal Surgeons Clinical Practice Guidelines for the Management of Colonic Volvulus and Acute Colonic Pseudo-Obstruction](https://doi.org/10.1097/dcr.0000000000002159) (2021) | ASCRS | 3 | AI saw it only in search results |
| [The American Society of Colon and Rectal Surgeons Clinical Practice Guidelines for the Management of Hemorrhoids](https://doi.org/10.1097/dcr.0000000000003276) (2024) | American Society of Colon and Rectal Surgeons | 3 | AI saw it only in search results |
| [The American Society of Colon and Rectal Surgeons Clinical Practice Guidelines for the Screening and Management of Anal Dysplasia and Squamous Cell Carcinoma](https://doi.org/10.1097/dcr.0000000000004511) (2026) | American Society of Colon and Rectal Surgeons | 3 | AI saw it only in search results |
| [The American Society of Colon and Rectal Surgeons Clinical Practice Guidelines for the Surgical Management of Crohn's Disease](https://doi.org/10.1097/dcr.0000000000001716) (2020) | American Society of Colon and Rectal Surgeons | 3 | AI saw it only in search results |
| [The American Society of Colon and Rectal Surgeons Clinical Practice Guidelines for the Surgical Management of Ulcerative Colitis](https://doi.org/10.1097/dcr.0000000000002037) (2021) | American Society of Colon and Rectal Surgeons | 3 | AI saw it only in search results |
| [The Surgical Infection Society Guidelines on the Management of Intra-Abdominal Infection: 2024 Update](https://doi.org/10.1089/sur.2024.137) (2024) | Surgical Infection Society | 3 | AI read the summary |
| [Western Trauma Association critical decisions in trauma: Cervical spine clearance in trauma patients](https://doi.org/10.1097/ta.0000000000002520) (2020) | WTA | 3 | AI saw it only in search results |
| [Western Trauma Association critical decisions in trauma: Traumatic hemothorax](https://doi.org/10.1097/ta.0000000000005207) (2026) | WTA | 3 | AI read the summary |
| [ACG Clinical Guideline: Perioperative Risk Assessment and Management in Patients With Cirrhosis](https://doi.org/10.14309/ajg.0000000000003616) (2025) | ACG | 2 | AI read the summary |
| [ACR Appropriateness Criteria® Right Lower Quadrant Pain: 2022 Update](https://doi.org/10.1016/j.jacr.2022.09.011) (2022) | ACR | 2 | AI read the summary |
| [American College of Gastroenterology Guidelines: Management of Acute Pancreatitis](https://doi.org/10.14309/ajg.0000000000002645) (2024) | ACG | 2 | AI opened the full text |
| [American Society of Breast Surgeons, Society of Breast Imaging, and College of American Pathology 2025 Guidelines for the Management of Infectious and Inflammatory Lesions of the Breast](https://doi.org/10.1001/jamasurg.2026.0613) (2026) | American Society of Breast Surgeons; SBI; CAP | 2 | AI read the summary |
| [Evaluation and management of blunt cerebrovascular injury: A practice management guideline from the Eastern Association for the Surgery of Trauma](https://doi.org/10.1097/ta.0000000000002668) (2020) | EAST | 2 | AI read the summary |
| [Evaluation and management of bowel and mesenteric injuries after blunt trauma: A Western Trauma Association critical decisions algorithm](https://doi.org/10.1097/ta.0000000000003327) (2021) | WTA | 2 | AI saw it only in search results |
| [Gastric Cancer, Version 2.2025, NCCN Clinical Practice Guidelines In Oncology](https://doi.org/10.6004/jnccn.2025.0022) (2025) | NCCN | 2 | AI read the summary |
| [Management of penetrating intraperitoneal colon injuries: A meta-analysis and practice management guideline from the Eastern Association for the Surgery of Trauma](https://doi.org/10.1097/ta.0000000000002146) (2019) | EAST | 2 | AI read the summary |
| [Management of simple and retained hemothorax: A practice management guideline from the Eastern Association for the Surgery of Trauma](https://doi.org/10.1016/j.amjsurg.2020.11.032) (2021) | EAST | 2 | AI read the summary |
| [Perforated and bleeding peptic ulcer: WSES guidelines](https://doi.org/10.1186/s13017-019-0283-9) (2020) | WSES | 2 | AI read the summary |
| [Pregnancy in trauma-A Western Trauma Association algorithm](https://doi.org/10.1097/ta.0000000000003740) (2022) | WTA | 2 | AI read the summary |
| [Radiation Therapy for Rectal Cancer: An ASTRO Clinical Practice Guideline Focused Update](https://doi.org/10.1016/j.prro.2024.11.003) (2025) | ASTRO | 2 | AI read the summary |
| [Resuscitative Endovascular Balloon Occlusion of the Aorta in surgical and trauma patients: a systematic review, meta-analysis and practice management guideline from the Eastern Association for the Surgery of Trauma](https://doi.org/10.1136/tsaco-2024-001730) (2025) | EAST | 2 | AI read the summary |
| [SAGES guidelines for the surgical treatment of gastroesophageal reflux (GERD)](https://doi.org/10.1007/s00464-021-08625-5) (2021) | SAGES | 2 | AI read the summary |
| [SAGES guidelines for the surgical treatment of hiatal hernias](https://doi.org/10.1007/s00464-024-11092-3) (2024) | SAGES | 2 | AI read the summary |
| [SAGES-AHPBA 2025 guideline for the surgical management of bile duct injury following cholecystectomy](https://doi.org/10.1007/s00464-025-12352-6) (2026) | SAGES and AHPBA | 2 | AI read the summary |
| [Safe cholecystectomy multi-society practice guideline and state-of-the-art consensus conference on prevention of bile duct injury during cholecystectomy](https://doi.org/10.1007/s00464-020-07568-7) (2020) | SAGES, AHPBA and partners | 2 | AI read the summary |
| [Sentinel Lymph Node Biopsy in Early-Stage Breast Cancer: ASCO Guideline Update](https://doi.org/10.1200/jco-25-00099) (2025) | ASCO | 2 | AI read the summary |
| [Surgical management of incarcerated and strangulated inguinal hernias requiring urgent surgical intervention: A systematic review, meta-analysis, and practice management guideline from the Eastern Association for the Surgery of Trauma](https://doi.org/10.1097/ta.0000000000004740) (2025) | EAST | 2 | AI opened the full text |
| [The American Society of Colon and Rectal Surgeons Clinical Practice Guidelines for Preventing Surgical Site Infection](https://doi.org/10.1097/dcr.0000000000003450) (2024) | American Society of Colon and Rectal Surgeons | 2 | AI opened the full text |
| [The American Society of Colon and Rectal Surgeons Clinical Practice Guidelines for the Management of Rectal Cancer](https://doi.org/10.1097/dcr.0000000000001762) (2020) | American Society of Colon and Rectal Surgeons | 2 | AI saw it only in search results |
| [The American Society of Colon and Rectal Surgeons Clinical Practice Guidelines for the Reduction of Venous Thromboembolic Disease in Colorectal Surgery](https://doi.org/10.1097/dcr.0000000000002975) (2023) | American Society of Colon and Rectal Surgeons | 2 | AI saw it only in search results |
| [Updated APSA Guidelines for the Management of Blunt Liver and Spleen Injuries](https://doi.org/10.1016/j.jpedsurg.2023.03.012) (2023) | APSA | 2 | AI read the summary |
| [ACG Clinical Guideline: Diagnosis and Management of Gastrointestinal Subepithelial Lesions](https://doi.org/10.14309/ajg.0000000000002100) (2023) | ACG | 1 | AI read the summary |
| [ACG Clinical Guideline: Treatment of Helicobacter pylori Infection](https://doi.org/10.14309/ajg.0000000000002968) (2024) | ACG | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Evaluation of Nipple Discharge: 2022 Update](https://doi.org/10.1016/j.jacr.2022.09.020) (2022) | ACR | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Major Blunt Trauma: Update 2025](https://doi.org/10.1016/j.jacr.2026.01.030) (2026) | ACR | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Radiologic Management of Lower Gastrointestinal Tract Bleeding: 2021 Update](https://doi.org/10.1016/j.jacr.2021.02.018) (2021) | ACR | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Vomiting in Infants](https://doi.org/10.1016/j.jacr.2020.09.002) (2020) | ACR | 1 | AI read the summary |
| [ACS TQIP Best Practices Guidelines: Spine Injury](https://ww2.facs.org/media/k45gikqv/spine_injury_guidelines.pdf) (2022) | ACS | 1 | AI saw it only in search results |
| [AGA Clinical Practice Update on Endoscopic Management of Perforations in Gastrointestinal Tract: Expert Review](https://doi.org/10.1016/j.cgh.2021.06.045) (2021) | AGA | 1 | AI read the summary |
| [Academy of Breastfeeding Medicine Clinical Protocol #36: The Mastitis Spectrum, Revised 2022](https://doi.org/10.1089/bfm.2022.29207.kbm) (2022) | Academy of Breastfeeding Medicine | 1 | AI read the summary |
| [Active Monitoring With or Without Endocrine Therapy for Low-Risk Ductal Carcinoma In Situ: The COMET Randomized Clinical Trial](https://doi.org/10.1001/jama.2024.26698) (2025) | Alliance trial group (JAMA) | 1 | AI read the summary |
| [Adult emergency resuscitative thoracotomy: A Western Trauma Association clinical decisions algorithm](https://doi.org/10.1097/ta.0000000000004462) (2024) | WTA | 1 | AI saw it only in search results |
| [American Association for the Surgery of Trauma/American College of Surgeons Committee on Trauma clinical protocol for nutrition support in adult trauma](https://doi.org/10.1097/ta.0000000000005160) (2026) | AAST and ACS | 1 | AI read the summary |
| [American Association for the Surgery of Trauma/American College of Surgeons Committee on Trauma: Clinical protocol for adult blunt cerebrovascular injury](https://doi.org/10.1097/ta.0000000000005285) (2026) | AAST and ACS | 1 | AI read the summary |
| [American Association for the Surgery of Trauma/American College of Surgeons-Committee on Trauma Clinical Protocol for inpatient venous thromboembolism prophylaxis after trauma](https://doi.org/10.1097/TA.0000000000003475) (2022) | AAST/ACS Committee on Trauma | 1 |  |
| [American Gastroenterological Association Clinical Practice Update: Management of Pancreatic Necrosis](https://doi.org/10.1053/j.gastro.2019.07.064) (2020) | AGA | 1 | AI read the summary |
| [American Society for Gastrointestinal Endoscopy guideline on the role of endoscopy in the management of acute colonic pseudo-obstruction and colonic volvulus](https://doi.org/10.1016/j.gie.2019.09.007) (2020) | American Society for Gastrointestinal Endoscopy | 1 | AI read the summary |
| [American Society for Metabolic and Bariatric Surgery and American Hernia Society consensus guideline on bariatric surgery and hernia surgery](https://doi.org/10.1016/j.soard.2018.07.005) (2018) | ASMBS/AHS | 1 | AI read the summary |
| [American Society for Metabolic and Bariatric Surgery literature review on prevention, diagnosis, and management of internal hernias after Roux-en-Y gastric bypass](https://doi.org/10.1016/j.soard.2023.03.019) (2023) | ASMBS | 1 | AI saw it only in search results |
| [American Society of Breast Surgeons and Society of Breast Imaging 2025 Guidelines for the Management of Benign Breast Fibroepithelial Lesions](https://doi.org/10.1001/jamasurg.2025.4392) (2025) | American Society of Breast Surgeons; SBI | 1 | AI read the summary |
| [American Society of Breast Surgeons, Society of Breast Imaging, and College of American Pathology 2026 Guidelines for the Management of Proliferative Lesions With Atypia and Lobular Carcinoma In Situ](https://doi.org/10.1001/jamasurg.2026.3552) (2026) | American Society of Breast Surgeons; SBI; CAP | 1 | AI read the summary |
| [American Society of Colon and Rectal Surgeons and Surgical Infection Society Clinical Practice Guidelines for the Use of Bowel Preparation in Elective Colon and Rectal Surgery](https://doi.org/10.1097/dcr.0000000000004578) (2026) | American Society of Colon and Rectal Surgeons; Surgical Infection Society | 1 | AI saw it only in search results |
| [American Society of Hematology 2026 guidelines for immune thrombocytopenia: initial and second-line therapy for adults with primary ITP](https://doi.org/10.1182/bloodadvances.2026021269) (2026) | ASH | 1 | AI opened the full text |
| [Anorectal emergencies: WSES-AAST guidelines](https://doi.org/10.1186/s13017-021-00384-x) (2021) | WSES | 1 | AI read the summary |
| [Antibiotic prophylaxis in trauma: Global Alliance for Infection in Surgery, Surgical Infection Society Europe, World Surgical Infection Society, American Association for the Surgery of Trauma, and World Society of Emergency Surgery guidelines](https://doi.org/10.1097/ta.0000000000004233) (2024) | AAST with surgical infection societies | 1 | AI read the summary |
| [Asymptomatic malrotation: Diagnosis and surgical management: An American Pediatric Surgical Association outcomes and evidence based practice committee systematic review](https://doi.org/10.1016/j.jpedsurg.2015.06.019) (2015) | APSA | 1 | AI read the summary |
| [Blunt pancreatic trauma: A Western Trauma Association critical decisions algorithm](https://doi.org/10.1097/ta.0000000000003794) (2023) | WTA | 1 | AI read the summary |
| [Chest Wall Injury Society guidelines for surgical stabilization of rib fractures: Indications, contraindications, and timing](https://doi.org/10.1097/ta.0000000000004750) (2025) | Chest Wall Injury Society | 1 | AI saw it only in search results |
| [Clinical Policy: Critical Issues in the Evaluation and Management of Emergency Department Patients With Suspected Appendicitis: Approved by ACEP Board of Directors February 1, 2023](https://doi.org/10.1016/j.annemergmed.2023.01.015) (2023) | ACEP | 1 | AI saw it only in search results |
| [Delirium in surgical and trauma patients requiring intensive care: an American Association for the Surgery of Trauma critical care committee consensus document](https://doi.org/10.1136/tsaco-2026-002569) (2026) | AAST | 1 | AI read the summary |
| [Diagnosis and management of blunt cerebrovascular injuries: A Western Trauma Association critical decisions algorithm](https://doi.org/10.1097/ta.0000000000005197) (2027) | WTA | 1 | AI saw it only in search results |
| [Diagnosis and management of traumatic rectal injury: A Western Trauma Association critical decisions algorithm](https://doi.org/10.1097/ta.0000000000004093) (2023) | WTA | 1 | AI saw it only in search results |
| [Does Prophylactic Negative-Pressure Wound Therapy Prevent Surgical Site Infection After Laparotomy? A Systematic Review and Meta-analysis of Randomized Controlled trials](https://doi.org/10.1007/s00268-023-06908-7) (2023) | World Journal of Surgery meta-analysis | 1 | AI read the summary |
| [EHS Rapid Guideline: Evidence-Informed European Recommendations on Parastomal Hernia Prevention-With ESCP and EAES Participation](https://doi.org/10.3389/jaws.2023.11549) (2023) | EHS | 1 | AI read the summary |
| [Early anticoagulant reversal after trauma: A Western Trauma Association critical decisions algorithm](https://doi.org/10.1097/ta.0000000000002979) (2021) | WTA | 1 | AI saw it only in search results |
| [Effect of a Predictive Model on Planned Surgical Duration Accuracy, Patient Wait Time, and Use of Presurgical Resources: A Randomized Clinical Trial](https://doi.org/10.1001/jamasurg.2020.6361) (2021) | MSKCC | 1 | AI read the summary |
| [Emergency department thoracotomy in children: A Pediatric Trauma Society, Western Trauma Association, and Eastern Association for the Surgery of Trauma systematic review and practice management guideline](https://doi.org/10.1097/ta.0000000000003879) (2023) | Pediatric Trauma Society/WTA/EAST | 1 | AI read the summary |
| [Endoscopic Recognition and Management Strategies for Malignant Colorectal Polyps: Recommendations of the US Multi-Society Task Force on Colorectal Cancer](https://doi.org/10.1053/j.gastro.2020.08.050) (2020) | US Multi-Society Task Force | 1 | AI saw it only in search results |
| [Evaluation and Management of Primary Hyperparathyroidism: Summary Statement and Guidelines from the Fifth International Workshop](https://doi.org/10.1002/jbmr.4677) (2022) | Fifth International Workshop (ASBMR) | 1 | AI read the summary |
| [Evaluation and management of abdominal gunshot wounds: A Western Trauma Association critical decisions algorithm](https://doi.org/10.1097/ta.0000000000002410) (2019) | WTA | 1 | AI saw it only in search results |
| [Evaluation and management of traumatic pneumothorax: A Western Trauma Association critical decisions algorithm](https://doi.org/10.1097/ta.0000000000003411) (2022) | WTA | 1 | AI read the summary |
| [Evidence-based, cost-effective management of necrotizing soft tissue infection: An algorithm of the Journal of Trauma and Acute Care Surgery emergency general surgery algorithms work group](https://doi.org/10.1097/ta.0000000000004943) (2026) | Journal of Trauma and Acute Care Surgery | 1 | AI saw it only in search results |
| [FDA Licenses First-Ever Freeze-Dried Plasma Product in the U.S.](https://fda.gov/news-events/press-announcements/fda-licenses-first-ever-freeze-dried-plasma-product-us) (2026) | FDA | 1 | AI saw it only in search results |
| [Factors in the Initial Resuscitation of Patients With Severe Trauma: The FiiRST-2 Randomized Clinical Trial](https://doi.org/10.1001/jamanetworkopen.2025.32702) (2025) | JAMA Network Open (Canadian trial) | 1 | AI read the summary |
| [Guidelines for the diagnosis and management of Hirschsprung-associated enterocolitis](https://doi.org/10.1007/s00383-017-4065-8) (2017) | APSA | 1 | AI read the summary |
| [Guidelines in Practice: Prevention of Unintentionally Retained Surgical Items](https://doi.org/10.1002/aorn.13804) (2022) | AORN | 1 | AI read the summary |
| [Guidelines in Practice: Specimen Management](https://doi.org/10.1002/aorn.13518) (2021) | AORN | 1 |  |
| [Impact of consensus guideline publication on the timing of elective pediatric umbilical hernia repair](https://doi.org/10.1016/j.surg.2023.07.024) (2023) | AAP, as reported in Surgery | 1 | AI read the summary |
| [Improving trauma tertiary survey performance and missed injury identification using an education-based quality improvement initiative](https://doi.org/10.1097/TA.0000000000003152) (2021) | Northwestern University study (J Trauma Acute Care Surg) | 1 |  |
| [Intra-abdominal hypertension and the abdominal compartment syndrome: updated consensus definitions and clinical practice guidelines from the World Society of the Abdominal Compartment Syndrome](https://doi.org/10.1007/s00134-013-2906-z) (2013) | World Society of the Abdominal Compartment Syndrome | 1 | AI read the summary |
| [Liver transplantation plus chemotherapy versus chemotherapy alone in patients with permanently unresectable colorectal liver metastases (TransMet): results from a multicentre, open-label, prospective, randomised controlled trial](https://doi.org/10.1016/S0140-6736%2824%2901595-2) (2024) | Lancet (European trial) | 1 | AI read the summary |
| [Local management of second ipsilateral breast cancer events after primary breast-conserving therapy: an international Delphi consensus](https://doi.org/10.1016/s1470-2045%2826%2900177-4) (2026) | International Delphi panel, US and European societies | 1 | AI read the summary |
| [Management and follow-up of gallbladder polyps: updated joint guidelines between the ESGAR, EAES, EFISDS and ESGE](https://doi.org/10.1007/s00330-021-08384-w) (2022) | ESGAR, EAES, EFISDS and ESGE | 1 | AI read the summary |
| [Management of Ductal Carcinoma In Situ: An Ontario Health (Cancer Care Ontario) Clinical Practice Guideline](https://doi.org/10.3390/curroncol31120569) (2024) | Ontario Health (Cancer Care Ontario) | 1 | AI read the summary |
| [Management of Incidentally Detected Gallbladder Polyps: Society of Radiologists in Ultrasound Consensus Conference Recommendations](https://doi.org/10.1148/radiol.213079) (2022) | Society of Radiologists in Ultrasound | 1 | AI read the summary |
| [Management of Locally Advanced Rectal Cancer: ASCO Guideline](https://doi.org/10.1200/jco.24.01160) (2024) | ASCO | 1 | AI read the summary |
| [Management of Patients With Acute Lower Gastrointestinal Bleeding: An Updated ACG Guideline](https://doi.org/10.14309/ajg.0000000000002130) (2023) | ACG | 1 | AI read the summary |
| [Management of adult pancreatic injuries: A practice management guideline from the Eastern Association for the Surgery of Trauma](https://doi.org/10.1097/ta.0000000000001300) (2017) | EAST | 1 | AI read the summary |
| [Management of asymptomatic, well-differentiated PNETs: results of the Delphi consensus process of the Americas Hepato-Pancreato-Biliary Association](https://doi.org/10.1016/j.hpb.2018.09.020) (2019) | AHPBA | 1 | AI read the summary |
| [Management of rhabdomyolysis: A practice management guideline from the Eastern Association for the Surgery of Trauma](https://doi.org/10.1016/j.amjsurg.2021.11.022) (2022) | EAST | 1 | AI read the summary |
| [Management of the open abdomen: A systematic review with meta-analysis and practice management guideline from the Eastern Association for the Surgery of Trauma](https://doi.org/10.1097/ta.0000000000003683) (2022) | EAST | 1 | AI read the summary |
| [Medically Necessary, Time-Sensitive Procedures: Scoring System to Ethically and Efficiently Manage Resource Scarcity and Provider Risk During the COVID-19 Pandemic](https://doi.org/10.1016/j.jamcollsurg.2020.04.011) (2020) | ACS | 1 | AI read the summary |
| [Necrotizing soft-tissue infections survival guide in adult patients: A position statement by the Global Alliance for Infections in Surgery](https://doi.org/10.1097/ta.0000000000004833) (2026) | Global Alliance for Infections in Surgery | 1 | AI read the summary |
| [Non-surgical management and analgesia strategies for older adults with multiple rib fractures: A systematic review, meta-analysis, and joint practice management guideline from the Eastern Association for the Surgery of Trauma and the Chest Wall Injury Society](https://doi.org/10.1097/ta.0000000000003830) (2023) | EAST/Chest Wall Injury Society | 1 | AI read the summary |
| [Optimal timing of initial debridement for necrotizing soft tissue infection: A Practice Management Guideline from the Eastern Association for the Surgery of Trauma](https://doi.org/10.1097/ta.0000000000001857) (2018) | EAST | 1 | AI read the summary |
| [Outcomes of pediatric blunt liver and spleen injury in 1029 patients using the ATOMAC+ pediatric trauma research network guideline](https://doi.org/10.1016/j.jpedsurg.2026.163107) (2026) | ATOMAC research network | 1 | AI read the summary |
| [P250008: FDA Summary of Safety and Effectiveness Data, Claire OCT System](https://www.accessdata.fda.gov/cdrh_docs/pdf25/P250008B.pdf) (2026) | FDA | 1 | AI saw it only in search results |
| [Parastomal Hernia Prevention, Assessment, and Management: A Scoping Review and Consensus-Based Best Practice Recommendations](https://doi.org/10.1097/won.0000000000001255) (2026) | Nurses Specialized in Wound, Ostomy and Continence Canada | 1 | AI read the summary |
| [Pediatric Trauma Society/American Association for the Surgery of Trauma/American College of Surgeons Committee on Trauma clinical protocol for pediatric massive hemorrhage](https://doi.org/10.1097/ta.0000000000005262) (2026) | Pediatric Trauma Society, AAST and ACS | 1 | AI saw it only in search results |
| [Performance of updated American College of Surgeons field triage guidelines in identifying need for trauma center care](https://doi.org/10.1007/s43678-026-01299-9) (2026) | CJEM (Canadian study) | 1 | AI read the summary |
| [Population-Based Assessment of Selective Drain Placement During Pancreatoduodenectomy Using the Modified Fistula Risk Score](https://doi.org/10.1016/j.jamcollsurg.2018.12.007) (2019) | US surgical quality database study | 1 | AI read the summary |
| [Postmastectomy Radiation Therapy: An ASTRO-ASCO-SSO Clinical Practice Guideline](https://doi.org/10.1200/jco-25-01747) (2025) | ASTRO; ASCO; SSO | 1 | AI read the summary |
| [Posttransfusion Management of RhD-Negative Females of Childbearing Potential Who Receive RhD-Positive Low-Titer Group O Whole Blood and RBCs During Trauma Resuscitation: A Joint Position Statement and Resource Document of the American College of Surgeons Committee on Trauma, Prehospital Blood Transfusion Coalition, National Association of Emergency Medical Services Physicians, Trauma Hemostasis and Oxygenation Research Network, and Allo Hope Foundation](https://doi.org/10.1097/xcs.0000000000002099) (2026) | ACS with NAEMSP and partners | 1 | AI read the summary |
| [Predicting the Risk of Readmission From Dehydration After Ileostomy Formation: The Dehydration Readmission After Ileostomy Prediction Score](https://doi.org/10.1097/DCR.0000000000001217) (2018) | US surgical quality database study | 1 | AI read the summary |
| [Prehospital Resuscitation with Type O Whole Blood for Trauma and Hemorrhage](https://doi.org/10.1056/nejmoa2602167) (2026) | New England Journal of Medicine (US trial) | 1 | AI read the summary |
| [Prehospital Trauma Compendium: Fluid Resuscitation in Trauma - a Position Statement and Resource Document of NAEMSP](https://doi.org/10.1080/10903127.2024.2433146) (2024) | NAEMSP | 1 | AI read the summary |
| [Prehospital Whole Blood in Traumatic Hemorrhage - A Randomized Controlled Trial](https://doi.org/10.1056/nejmoa2516043) (2026) | New England Journal of Medicine (UK trial) | 1 | AI read the summary |
| [Preoperative stoma site marking for fecal diversions (ileostomy and colostomy): position statement](https://doi.org/10.1503/cjs.022320) (2022) | Canadian Society of Colon and Rectal Surgeons/NSWOCC | 1 |  |
| [Preperitoneal packing for pelvic fracture-associated hemorrhage: A systematic review, meta-analysis, and practice management guideline from the Eastern Association for the Surgery of Trauma](https://doi.org/10.1016/j.amjsurg.2020.05.037) (2020) | EAST | 1 | AI saw it only in search results |
| [Primary repair versus resection for American Association for the Surgery of Trauma grades I and II colon injuries: Does the management approach really matter? An Eastern Association for the Surgery of Trauma multicenter trial](https://doi.org/10.1097/ta.0000000000004649) (2025) | EAST multicenter study | 1 | AI read the summary |
| [Prophylactic antibiotic use in penetrating abdominal trauma: an Eastern Association for the Surgery of Trauma practice management guideline](https://doi.org/10.1097/ta.0b013e3182701902) (2012) | EAST | 1 | AI read the summary |
| [Radiation Therapy for Gastric Cancer: An ASTRO Clinical Practice Guideline](https://doi.org/10.1016/j.prro.2025.10.010) (2026) | ASTRO | 1 | AI read the summary |
| [Rapid Endovascular Hemorrhage Control in Trauma: Joint Position Statement from the American College of Surgeons Committee on Trauma and the Society of Interventional Radiology](https://doi.org/10.1016/j.jvir.2026.108978) (2026) | ACS/SIR | 1 | AI read the summary |
| [Recommended Adult Immunization Schedule for ages 19 years or older; 2025 U.S.](https://www.cdc.gov/vaccines/hcp/imz-schedules/downloads/adult/adult-combined-schedule.pdf) (2025) | CDC | 1 | AI saw it only in search results |
| [Resource Guide: Surgical Management of Benign or High-Risk Lesions](https://www.breastsurgeons.org/docs/statements/asbrs-high-risk-lesions.pdf) (2024) | American Society of Breast Surgeons | 1 | AI saw it only in search results |
| [SAGES guidelines for the use of intraoperative imaging of the common bile duct](https://doi.org/10.1007/s00464-025-12142-0) (2025) | SAGES | 1 | AI read the summary |
| [Screening and Behavioral Counseling Interventions to Reduce Unhealthy Alcohol Use in Adolescents and Adults: US Preventive Services Task Force Recommendation Statement](https://doi.org/10.1001/jama.2018.16789) (2018) | USPSTF | 1 | AI read the summary |
| [Screening for blunt cardiac injury: an Eastern Association for the Surgery of Trauma practice management guideline](https://doi.org/10.1097/ta.0b013e318270193a) (2012) | EAST | 1 | AI read the summary |
| [Society of Surgical Oncology Breast Disease Site Working Group Statement on Contralateral Mastectomy: Indications, Outcomes, and Risks](https://doi.org/10.1245/s10434-024-14893-x) (2024) | Society of Surgical Oncology | 1 | AI read the summary |
| [Staging laparoscopy to detect occult metastases in localized pancreatic cancer: global survey among nine international societies](https://doi.org/10.1016/j.hpb.2025.12.001) (2026) | Nine international surgical societies (survey) | 1 | AI read the summary |
| [The American Society of Colon and Rectal Surgeons Clinical Practice Guidelines for the Management of Anal Fissures](https://doi.org/10.1097/dcr.0000000000002664) (2023) | American Society of Colon and Rectal Surgeons | 1 | AI saw it only in search results |
| [The American Society of Colon and Rectal Surgeons Clinical Practice Guidelines for the Management of Clostridioides difficile Infection](https://doi.org/10.1097/dcr.0000000000002047) (2021) | American Society of Colon and Rectal Surgeons | 1 | AI saw it only in search results |
| [The American Society of Colon and Rectal Surgeons Clinical Practice Guidelines for the Management of Rectal Cancer 2023 Supplement](https://doi.org/10.1097/dcr.0000000000003057) (2024) | American Society of Colon and Rectal Surgeons | 1 | AI saw it only in search results |
| [The American Society of Colon and Rectal Surgeons Clinical Practice Guidelines for the Surgical Management of Full-Thickness Rectal Prolapse](https://doi.org/10.1097/dcr.0000000000004484) (2027) | American Society of Colon and Rectal Surgeons | 1 | AI saw it only in search results |
| [The American Society of Colon and Rectal Surgeons' Clinical Practice Guidelines for the Management of Pilonidal Disease](https://doi.org/10.1097/dcr.0000000000001237) (2019) | American Society of Colon and Rectal Surgeons | 1 | AI saw it only in search results |
| [The Society for Vascular Surgery clinical practice guidelines on the management of visceral aneurysms](https://doi.org/10.1016/j.jvs.2020.01.039) (2020) | SVS | 1 | AI read the summary |
| [The diagnosis and management of acute traumatic diaphragmatic injury: A Western Trauma Association clinical decisions algorithm](https://doi.org/10.1097/ta.0000000000004554) (2025) | WTA | 1 | AI saw it only in search results |
| [The use of tranexamic acid in the management of injured patients at risk of hemorrhage: a systematic review and meta-analysis and an Eastern Association for the Surgery of Trauma Practice Management Guideline](https://doi.org/10.1097/ta.0000000000004773) (2025) | EAST | 1 | AI read the summary |
| [Thromboelastography and rotational thromboelastometry in bleeding patients with coagulopathy: Practice management guideline from the Eastern Association for the Surgery of Trauma](https://doi.org/10.1097/ta.0000000000002944) (2020) | EAST | 1 | AI read the summary |
| [To pack or plug: American Association for the Surgery of Trauma multicenter evaluation of hemorrhage control interventions in pelvic fracture management](https://doi.org/10.1097/ta.0000000000004856) (2026) | AAST multicenter study | 1 | AI read the summary |
| [Updated guideline for closure of abdominal wall incisions from the European and American Hernia Societies](https://doi.org/10.1093/bjs/znac302) (2022) | European and American Hernia Societies | 1 | AI read the summary |
| [Vaccination after spleen embolization: A practice management guideline from the Eastern Association for the Surgery of Trauma](https://doi.org/10.1016/j.injury.2022.08.006) (2022) | EAST | 1 | AI read the summary |
| [Validation of the Injured Trauma Survivor Screen: An American Association for the Surgery of Trauma multi-institutional trial](https://doi.org/10.1097/TA.0000000000003079) (2021) | AAST multicenter study | 1 | AI read the summary |
| [WOCN Society, AUA, and ASCRS Position Statement on Preoperative Stoma Site Marking for Patients Undergoing Ostomy Surgery](https://doi.org/10.1097/WON.0000000000000820) (2021) | WOCN Society/AUA/ASCRS | 1 |  |
| [Western Trauma Association critical decisions in trauma: Lung injury](https://doi.org/10.1097/ta.0000000000005127) (2026) | WTA | 1 | AI read the summary |
| [Western Trauma Association critical decisions in trauma: Penetrating thoracic injury](https://doi.org/10.1097/ta.0000000000004853) (2026) | WTA | 1 | AI saw it only in search results |
| [Western Trauma Association critical decisions in trauma: Significant blunt cardiac injury](https://doi.org/10.1097/ta.0000000000004929) (2026) | WTA | 1 | AI saw it only in search results |
| [Western Trauma Association critical decisions in trauma: Update on the management of abdominal vascular trauma](https://doi.org/10.1097/ta.0000000000005251) (2026) | WTA | 1 | AI saw it only in search results |
| [When is it safe to start venous thromboembolism prophylaxis after blunt solid organ injury? A prospective American Association for the Surgery of Trauma multi-institutional trial](https://doi.org/10.1097/ta.0000000000004163) (2024) | AAST multicenter trial | 1 | AI read the summary |
| [Whole blood resuscitation for injured patients requiring transfusion: A systematic review, meta-analysis, and practice management guideline from the Eastern Association for the Surgery of Trauma](https://doi.org/10.1097/ta.0000000000004327) (2024) | EAST | 1 | AI read the summary |

</details>

## Shared with other specialties

These decisions come up here too. Each is kept once, on the page of the specialty that usually makes it.

- Give cefazolin before surgery to a patient who reports a severe penicillin allergy? ([Allergy and immunology](allergy-and-immunology.md))
- Call the full trauma team for an older adult after a low fall with near-normal vital signs? ([Emergency medicine](emergency-medicine.md))
- Convert a tourniquet to a pressure dressing, or leave it on until surgery? ([Emergency medicine](emergency-medicine.md))
- Intubate early after a facial burn or smoke exposure when breathing is still comfortable? ([Emergency medicine](emergency-medicine.md))
- Order abdominal CT in a child after blunt trauma with a mild belly exam? ([Emergency medicine](emergency-medicine.md))
- Send home after a high-energy crash when all scans are clean? ([Emergency medicine](emergency-medicine.md))
- Give antibiotics or treat without them for mild acute diverticulitis? ([Gastroenterology and liver](gastroenterology-and-liver.md))
- Watch, stop estrogen or remove a liver adenoma found on a scan? ([Gastroenterology and liver](gastroenterology-and-liver.md))
- Open surgery or catheter treatment for a blocked gut artery found on CT? ([Heart, chest and vascular surgery](heart-chest-and-vascular-surgery.md))
- Repair with vein, a synthetic or engineered graft, or a temporary shunt after limb trauma? ([Heart, chest and vascular surgery](heart-chest-and-vascular-surgery.md))
- Offer surgery to clear colorectal cancer that has spread to the abdominal lining? ([Oncology](oncology.md))
- Watch a desmoid tumor or start treatment? ([Oncology](oncology.md))
- Which treatment before surgery for locally advanced, mismatch repair-proficient rectal cancer? ([Oncology](oncology.md))
- Change the hourly fluid rate when urine output is off target in the first day? ([Plastic surgery and burns](plastic-surgery-and-burns.md))
- Transfer this burn to a burn center now, or treat locally with remote burn advice? ([Plastic surgery and burns](plastic-surgery-and-burns.md))
- Treat this burn as deep and unlikely to heal within three weeks on its own? ([Plastic surgery and burns](plastic-surgery-and-burns.md))
