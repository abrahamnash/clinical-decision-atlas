# Gastroenterology and liver

[← Pulmonology and sleep](pulmonology-and-sleep.md) · [All specialties](README.md) · [Nephrology →](nephrology.md)

[Studies, code and data for this specialty](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/library/landscape/specialties/gastroenterology-and-liver.md)

**362 decisions across 78 clinical problems.** Open a problem to see its decisions, in order of care.

■ AI acts, a clinician checks samples: 0 · ● AI recommends, the clinician decides: 209 · ▲ AI informs, the clinician decides: 153

AI might help with 336 of these. The other 26 rest on human judgment.

> **Research only. No clinician has reviewed it. Never use it for patient care.** AI wrote it. Each decision says how far it has been checked.

<details>
<summary><b>Abnormal liver tests</b> (5)</summary>

**Biopsy the liver through the skin, through the neck vein, or not at all when blood tests leave doubt?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* No biopsy, repeat tests / Biopsy through the skin / Biopsy through the neck vein with pressure readings
- *It depends on:* INR and platelet count, ascites, autoimmune markers, elastography result, whether the result would change treatment, need for pressure readings
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGA: role of liver biopsy; AASLD: procedural bleeding in liver disease
- *Documents:* [AGA Clinical Practice Update on the Role of Liver Biopsy: Commentary](https://doi.org/10.1016/j.cgh.2026.09.015) (2026); [Vascular Liver Disorders, Portal Vein Thrombosis, and Procedural Bleeding in Patients With…](https://doi.org/10.1002/hep.31646) (2021)
- *Also faced in:* [Radiology](radiology.md)
- <sub>`gastro-070`, checked by an AI acting as a specialist</sub>

**Which test next for a raised alkaline phosphatase with otherwise near-normal liver enzymes?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Confirm the liver as source first / Ultrasound, then MRI of the bile ducts / Mitochondrial antibody test / Bone work-up
- *It depends on:* age and pregnancy, gamma-glutamyl transferase, bilirubin, bone pain or known cancer, itch or colitis, recent drugs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACG: abnormal liver chemistries
- *Documents:* [ACG Clinical Guideline: Evaluation of Abnormal Liver Chemistries](https://doi.org/10.1038/ajg.2016.517) (2017)
- <sub>`gastro-071`, checked by an AI acting as a specialist</sub>

**Stop a suspected drug and watch, or biopsy, when liver enzymes rise sharply?**

- *When:* Diagnose · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop drug and repeat tests / Liver biopsy / Admit / Start steroids for autoimmune hepatitis
- *It depends on:* Enzyme pattern, bilirubin and INR, drug and supplement timeline, viral serology, autoimmune markers, ultrasound
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACG: drug-induced liver injury; ACG: abnormal liver chemistries
- *Documents:* [ACG Clinical Guideline: Diagnosis and Management of Idiosyncratic Drug-Induced Liver Injury](https://doi.org/10.14309/ajg.0000000000001259) (2021); [AASLD practice guidance on drug, herbal, and dietary supplement-induced liver injury](https://doi.org/10.1002/hep.32689) (2023)
- <sub>`gastro-001`, checked by an AI acting as a specialist</sub>

**Move a patient with jaundice from a drug reaction to a transplant center before liver failure develops?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Frequent outpatient blood tests with a named contact / Admit locally with daily INR and transplant center advice / Transfer to a transplant center early
- *It depends on:* bilirubin and INR trend, MELD score, albumin, other serious illness, culprit drug known and stopped, any confusion
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACG: drug-induced liver injury; AASLD: drug-induced liver injury
- *Documents:* [Development and validation of a novel model to predict liver-related mortality in patients…](https://doi.org/10.1016/j.hbpd.2023.06.002) (2023); [ACG Clinical Guideline: Diagnosis and Management of Idiosyncratic Drug-Induced Liver Injury](https://doi.org/10.14309/ajg.0000000000001259) (2021)
- <sub>`gastro-312`, draft</sub>

**How often to repeat liver tests after stopping a suspected drug?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Every two to three days / Weekly until falling / Monthly until normal
- *It depends on:* size of the enzyme rise, bilirubin, INR, symptoms, days since stopping, past liver disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACG: drug-induced liver injury; AASLD: drug-induced liver injury
- <sub>`gastro-359`, draft</sub>

</details>

<details>
<summary><b>Achalasia</b> (5)</summary>

**Look for a hidden cancer before treating new achalasia in an older adult?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* proceed with achalasia treatment / CT of chest and abdomen / endoscopic ultrasound with sampling / repeat endoscopy with deep biopsies
- *It depends on:* age, months of symptoms, amount of weight loss, resistance to passing the scope, smoking, uneven narrowing on barium
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACG: achalasia
- *Documents:* [ACG Clinical Guidelines: Diagnosis and Management of Achalasia](https://ersearch2.cvtisr.sk/vufind/SummonRecord/FETCH-LOGICAL-c403t-489f8bd3034d8203b007e69c4dd8902107f59ca75d0a33c60fb064219ea365f53/Details?lng=cs) (2020)
- <sub>`gastro-072`, checked by an AI acting as a specialist</sub>

**Which test next for suspected achalasia when endoscopy shows no blockage?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* manometry plus timed barium swallow / balloon probe during endoscopy / stop opioids then test / esophageal biopsies first
- *It depends on:* trouble with liquids as well as solids, regurgitation, opioid use, biopsies already taken, past stomach or reflux surgery, tolerance of a nasal tube
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACG: achalasia; AGA: functional lumen imaging probe
- *Documents:* [AGA Clinical Practice Update on Incorporating Functional Lumen Imaging Probe Into Esophageal…](https://doi.org/10.1053/j.gastro.2025.05.011) (2025); [AGA Clinical Practice Update on Advances in Per-Oral Endoscopic Myotomy (POEM) and Remaining…](https://doi.org/10.1053/j.gastro.2024.08.038) (2024)
- <sub>`gastro-073`, checked by an AI acting as a specialist</sub>

**Treat or repeat tests when manometry shows blocked outflow but not achalasia?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* watch and repeat tests off opioids / barium swallow and balloon probe / botulinum toxin or dilation / myotomy in selected patients
- *It depends on:* swallowing symptoms, opioid use, barium emptying, balloon probe result, hiatal hernia or past surgery, spasm on manometry
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AGA: endoscopic myotomy; ACG: achalasia
- *Documents:* [AGA Clinical Practice Update on Incorporating Functional Lumen Imaging Probe Into Esophageal…](https://doi.org/10.1053/j.gastro.2025.05.011) (2025); [AGA Clinical Practice Update on Advances in Per-Oral Endoscopic Myotomy (POEM) and Remaining…](https://doi.org/10.1053/j.gastro.2024.08.038) (2024)
- <sub>`gastro-074`, checked by an AI acting as a specialist</sub>

**Which treatment for achalasia: balloon dilation, endoscopic myotomy or surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Pneumatic dilation / Peroral endoscopic myotomy / Surgical myotomy with fundoplication / Botulinum toxin if unfit
- *It depends on:* Manometry subtype, age, surgical fitness, prior treatment, reflux risk, esophageal dilation
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACG: achalasia; ASGE: achalasia
- *Documents:* [AGA Clinical Practice Update on Advances in Per-Oral Endoscopic Myotomy (POEM) and Remaining…](https://doi.org/10.1053/j.gastro.2024.08.038) (2024); [ACG Clinical Guidelines: Diagnosis and Management of Achalasia](https://ersearch2.cvtisr.sk/vufind/SummonRecord/FETCH-LOGICAL-c403t-489f8bd3034d8203b007e69c4dd8902107f59ca75d0a33c60fb064219ea365f53/Details?lng=cs) (2020); [ASGE guideline on the management of achalasia](https://www.asge.org/home/resources/publications/guidelines/asge-guideline-on-the-management-of-achalasia) (2020)
- <sub>`gastro-051`, checked by an AI acting as a specialist</sub>

**Which treatment when trouble swallowing returns after achalasia treatment?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* pneumatic dilation / repeat myotomy by endoscope or surgery / treat reflux and stretch a stricture / surgical review for esophagectomy
- *It depends on:* earlier treatment type, timed barium emptying, balloon probe result, reflux narrowing on endoscopy, esophagus width, surgical fitness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AGA: endoscopic myotomy; ACG: achalasia
- *Documents:* [AGA Clinical Practice Update on Incorporating Functional Lumen Imaging Probe Into Esophageal…](https://doi.org/10.1053/j.gastro.2025.05.011) (2025); [AGA Clinical Practice Update on Advances in Per-Oral Endoscopic Myotomy (POEM) and Remaining…](https://doi.org/10.1053/j.gastro.2024.08.038) (2024)
- <sub>`gastro-075`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Acute cholangitis</b> (3)</summary>

**Drain the bile duct tonight or treat with antibiotics until morning?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Antibiotics plus emergency drainage tonight / Antibiotics plus ERCP within 24 to 48 hours / Antibiotics plus skin-route or ultrasound-guided drainage when ERCP fails
- *It depends on:* Blood pressure, mental status, lactate, response to antibiotics, clotting, altered anatomy
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ASGE: cholangitis management; ASGE: ultrasound-guided biliary drainage
- *Documents:* [ASGE guideline on the management of cholangitis](https://doi.org/10.1016/j.gie.2020.12.032) (2021); [American Society for Gastrointestinal Endoscopy guideline on the role of therapeutic EUS in…](https://doi.org/10.1016/j.gie.2024.03.027) (2024)
- <sub>`gastro-002`, checked by an AI acting as a specialist</sub>

**Clear the stones now or only drain the duct in a very ill patient with cholangitis?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* sphincter cut and stone removal in one session / stent only and return later / drainage through the skin when endoscopy is not possible
- *It depends on:* blood pressure and vasopressors, clotting, blood thinner use, stone size and number, breathing support, expected procedure time
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASGE: cholangitis management
- *Documents:* [ASGE guideline on the management of cholangitis](https://doi.org/10.1016/j.gie.2020.12.032) (2021)
- <sub>`gastro-076`, checked by an AI acting as a specialist</sub>

**Stop antibiotics soon after drainage or give a longer course for cholangitis?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* stop within days of good drainage / full course for bloodstream infection / extend until drainage or abscess is controlled
- *It depends on:* drainage complete or stones left, fever and white cell trend, blood culture organism, liver abscess, heart valve disease, immune suppression
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SIS: intra-abdominal infection; IDSA: complicated intra-abdominal infection
- *Documents:* [The Surgical Infection Society Guidelines on the Management of Intra-Abdominal Infection: 2024…](https://doi.org/10.1089/sur.2024.137) (2024)
- <sub>`gastro-077`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Acute infectious diarrhea</b> (2)</summary>

**Admit or follow with daily blood tests when stool shows Shiga toxin E. coli?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Admit for IV fluids and daily counts / Daily clinic blood tests with return advice / Transfer to a center with dialysis
- *It depends on:* Age, days since diarrhea began, platelet and hemoglobin trend, creatinine, urine output, ability to drink and return
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* IDSA: infectious diarrhea
- *Documents:* [2017 Infectious Diseases Society of America Clinical Practice Guidelines for the Diagnosis and…](https://doi.org/10.1093/cid/cix669) (2017)
- <sub>`gastro-078`, checked by an AI acting as a specialist</sub>

**Send stool tests or treat without testing in acute diarrhea?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* No test and oral fluids / Stool culture or gene panel with Shiga toxin test / C. difficile test alone after recent antibiotics / Parasite tests when illness lasts two weeks
- *It depends on:* Blood in stool, fever, days of illness, age and immune state, recent antibiotics or hospital stay, outbreak or food-handling job
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: infectious diarrhea
- *Documents:* [2017 Infectious Diseases Society of America Clinical Practice Guidelines for the Diagnosis and…](https://doi.org/10.1093/cid/cix669) (2017)
- *Also faced in:* [Pathology and laboratory](pathology-and-laboratory.md)
- <sub>`gastro-079`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Acute liver failure</b> (4)</summary>

**Transfer now to a transplant center for acute liver injury with confusion or raised INR?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Transfer to a transplant center ICU now / Local ICU while the transplant center advises / Admit with INR and mental state checks every few hours if no confusion
- *It depends on:* INR trend, encephalopathy grade, cause, acetaminophen level and timing, pH and lactate, pregnancy
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AASLD/AST: adult liver transplant evaluation; ACG: acute liver failure
- *Documents:* [AASLD AST Practice Guideline on adult liver transplantation: Candidate evaluation](https://doi.org/10.1097/hep.0000000000001644) (2026); [Acute Liver Failure Guidelines](https://doi.org/10.14309/ajg.0000000000002340) (2023)
- *Also faced in:* [Critical care](critical-care.md), [Emergency medicine](emergency-medicine.md)
- <sub>`gastro-003`, checked by an AI acting as a specialist</sub>

**List urgently for transplant or wait for recovery in acute liver failure?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* List now at highest urgency / Continue ICU care and reassess every few hours / Do not list and turn to comfort care
- *It depends on:* cause and acetaminophen level, age, INR and bilirubin, pH and lactate, coma grade, signs of brain death or severe infection
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AASLD/AST: adult liver transplant evaluation; ACG: acute liver failure
- *Documents:* [AASLD AST Practice Guideline on adult liver transplantation: Candidate evaluation](https://doi.org/10.1097/hep.0000000000001644) (2026); [Acute Liver Failure Guidelines](https://doi.org/10.14309/ajg.0000000000002340) (2023)
- <sub>`gastro-080`, checked by an AI acting as a specialist</sub>

**Give IV acetylcysteine in acute liver failure that acetaminophen did not cause?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Start acetylcysteine now / Treat the cause and give supportive care only / Start while acetaminophen is being excluded, then stop
- *It depends on:* adult or child, confusion grade, cause such as drug injury or hepatitis, INR trend, fluid overload, time to transplant center
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACG: acute liver failure; AASLD: drug-induced liver injury
- *Documents:* [Acute Liver Failure Guidelines](https://doi.org/10.14309/ajg.0000000000002340) (2023); [AASLD practice guidance on drug, herbal, and dietary supplement-induced liver injury](https://doi.org/10.1002/hep.32689) (2023)
- <sub>`gastro-081`, checked by an AI acting as a specialist</sub>

**Start acyclovir before herpes results in acute liver failure without a clear cause?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start acyclovir now and stop if tests are negative / Send herpes tests and wait / Urgent biopsy through the neck vein alongside treatment
- *It depends on:* fever and low white cells, very high enzymes with little jaundice, pregnancy, immune suppression, skin or genital sores, turnaround time of the test
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACG: acute liver failure; AASLD: reproductive health and liver disease
- *Documents:* [Acute Liver Failure Guidelines](https://doi.org/10.14309/ajg.0000000000002340) (2023); [Reproductive Health and Liver Disease: Practice Guidance by the American Association for the…](https://doi.org/10.1002/hep.31559) (2021)
- <sub>`gastro-082`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Acute pancreatitis</b> (13)</summary>

**Order a CT on arrival for suspected acute pancreatitis, or wait?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* treat and reassess without an early CT / CT now when the diagnosis is unclear or the patient is collapsing / CT or MRI if no better after two to three days
- *It depends on:* diagnosis still in doubt, lipase level, rigid belly or shock, progress after two to three days, kidney function, pregnancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACG: acute pancreatitis
- *Documents:* [American College of Gastroenterology Guidelines: Management of Acute Pancreatitis](https://doi.org/10.14309/ajg.0000000000002645) (2024)
- <sub>`gastro-083`, checked by an AI acting as a specialist</sub>

**Which test next when first tests show no cause for acute pancreatitis?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* repeat gallbladder ultrasound / endoscopic ultrasound or MRI of the ducts / add gene testing with counseling / observe after one mild attack
- *It depends on:* first or repeat attack, age over 40, family history, gallbladder still present, alcohol and smoking, calcium and triglycerides
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACG: acute pancreatitis; AGA: endoscopy in recurrent pancreatitis
- *Documents:* [American College of Gastroenterology Guidelines: Management of Acute Pancreatitis](https://doi.org/10.14309/ajg.0000000000002645) (2024); [AGA Clinical Practice Update on the Endoscopic Approach to Recurrent Acute and Chronic…](https://doi.org/10.1053/j.gastro.2022.07.079) (2022)
- <sub>`gastro-084`, checked by an AI acting as a specialist</sub>

**Move a patient with acute pancreatitis to ICU or keep on the ward?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Ward care / Step-down monitoring / ICU transfer
- *It depends on:* Persistent organ failure, urea nitrogen trend, hematocrit, inflammatory response, age, oxygen need
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACG: acute pancreatitis
- *Documents:* [American College of Gastroenterology Guidelines: Management of Acute Pancreatitis](https://doi.org/10.14309/ajg.0000000000002645) (2024)
- <sub>`gastro-004`, checked by an AI acting as a specialist</sub>

**Send home an adult with mild acute pancreatitis from the emergency department?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home with a next-day call and early clinic visit / Observe for up to a day, then decide / Admit to the ward
- *It depends on:* guarding on exam, hematocrit and creatinine, inflammatory response, pain control and drinking by mouth, gallstones or very high triglycerides, help at home
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACG: acute pancreatitis
- <sub>`gastro-316`, draft</sub>

**Add insulin or plasma exchange for pancreatitis caused by very high triglycerides?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* fasting, fluids and repeat triglycerides / insulin infusion with glucose / plasma exchange
- *It depends on:* triglyceride level and fall in the first day, glucose and ketones, organ failure, calcium and lactate, pregnancy, potassium
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* American Pancreatic Association: acute pancreatitis
- *Documents:* [International Association of Pancreatology Revised Guidelines on Acute Pancreatitis 2025:…](https://doi.org/10.1016/j.pan.2025.04.020) (2025)
- *Also faced in:* [Cardiology](cardiology.md)
- <sub>`gastro-085`, checked by an AI acting as a specialist</sub>

**Do an urgent ERCP or hold off in gallstone pancreatitis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* urgent ERCP for cholangitis / MRI or endoscopic ultrasound first when a stone is suspected / medical care without a duct procedure
- *It depends on:* fever or other signs of cholangitis, bilirubin trend, duct width and stone on imaging, organ failure, pregnancy, altered anatomy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACG: acute pancreatitis; ASGE: suspected choledocholithiasis
- *Documents:* [American College of Gastroenterology Guidelines: Management of Acute Pancreatitis](https://doi.org/10.14309/ajg.0000000000002645) (2024); [ASGE guideline on the role of endoscopy in the evaluation and management of choledocholithiasis](https://doi.org/10.1016/j.gie.2018.10.001) (2019)
- <sub>`gastro-086`, checked by an AI acting as a specialist</sub>

**Drain infected pancreatic necrosis now or hold on with antibiotics?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Antibiotics and delay / Endoscopic drainage / Percutaneous drainage / Step-up necrosectomy
- *It depends on:* Weeks since onset, sepsis or organ failure, walled-off collection on CT, gas in collection, gastric outlet obstruction
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AGA: pancreatic necrosis; ACG: acute pancreatitis
- *Documents:* [American Gastroenterological Association Clinical Practice Update: Management of Pancreatic…](https://doi.org/10.1053/j.gastro.2019.07.064) (2020); [American College of Gastroenterology Guidelines: Management of Acute Pancreatitis](https://doi.org/10.14309/ajg.0000000000002645) (2024)
- <sub>`gastro-005`, checked by an AI acting as a specialist</sub>

**Watch or drain a walled-off collection that is not infected after pancreatitis?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* watch with repeat imaging / endoscopic drainage / drainage through the skin / surgical drainage
- *It depends on:* pain or weight loss, blocked stomach or bile duct, weeks since onset, solid debris inside, false aneurysm on CT, growth on repeat scan
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGA: pancreatic necrosis; ASGE: chronic pancreatitis
- *Documents:* [American Gastroenterological Association Clinical Practice Update: Management of Pancreatic…](https://doi.org/10.1053/j.gastro.2019.07.064) (2020); [American Society for Gastrointestinal Endoscopy guideline on the role of endoscopy in the…](https://doi.org/10.1016/j.gie.2024.05.016) (2024)
- <sub>`gastro-087`, checked by an AI acting as a specialist</sub>

**Which procedure first for sudden bleeding in a patient with necrotizing pancreatitis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* CT angiography then embolization / straight to angiography when unstable / upper endoscopy first / emergency surgery when embolization fails
- *It depends on:* shock, blood in drain or vomit, stent or drain in place and for how long, false aneurysm on CT, stomach varices, blood thinner use
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AGA: pancreatic necrosis
- *Documents:* [American Gastroenterological Association Clinical Practice Update: Management of Pancreatic…](https://doi.org/10.1053/j.gastro.2019.07.064) (2020)
- <sub>`gastro-088`, checked by an AI acting as a specialist</sub>

**Feed by mouth, by tube or through a vein in acute pancreatitis?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* low-fat solid food by mouth within a day or two / stomach or small bowel tube feeding / intravenous nutrition only when the gut cannot be used
- *It depends on:* severity and organ failure, nausea or vomiting, bowel not moving, blocked stomach outlet, days without food, aspiration risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACG: acute pancreatitis; AGA: pancreatic necrosis
- *Documents:* [American College of Gastroenterology Guidelines: Management of Acute Pancreatitis](https://doi.org/10.14309/ajg.0000000000002645) (2024); [American Gastroenterological Association Clinical Practice Update: Management of Pancreatic…](https://doi.org/10.1053/j.gastro.2019.07.064) (2020)
- *Also faced in:* [Nutrition and obesity medicine](nutrition-and-obesity-medicine.md)
- <sub>`gastro-089`, checked by an AI acting as a specialist</sub>

**Which fluid, and how fast, on the first day of acute pancreatitis?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* moderate lactated Ringer's rate with frequent rechecks / add boluses for low volume / slow or stop fluids for overload
- *It depends on:* blood pressure and pulse, urea nitrogen and hematocrit trend, urine output, heart or kidney disease, oxygen need, hours since onset
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACG: acute pancreatitis; American Pancreatic Association: acute pancreatitis
- *Documents:* [American College of Gastroenterology Guidelines: Management of Acute Pancreatitis](https://doi.org/10.14309/ajg.0000000000002645) (2024); [International Association of Pancreatology Revised Guidelines on Acute Pancreatitis 2025:…](https://doi.org/10.1016/j.pan.2025.04.020) (2025)
- <sub>`gastro-090`, checked by an AI acting as a specialist</sub>

**Slow, stop or continue intravenous fluid after the first day of pancreatitis?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop and drink freely / Slow the rate and recheck in hours / Continue with close checks
- *It depends on:* urine output, blood urea trend, lung crackles or oxygen need, oral intake, heart or kidney disease, blood pressure
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACG: acute pancreatitis
- *Documents:* [American College of Gastroenterology Guidelines: Management of Acute Pancreatitis](https://doi.org/10.14309/ajg.0000000000002645) (2024)
- <sub>`gastro-361`, draft</sub>

**Which long-term treatment to prevent another attack after high-triglyceride pancreatitis?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* low-fat diet with diabetes and alcohol treatment / add a fibrate or prescription omega-3 / add olezarsen, or plozasiran for inherited chylomicronemia
- *It depends on:* fasting triglycerides after recovery, inherited chylomicron disorder, diabetes control, alcohol use, estrogen or other culprit drug, number of attacks
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: olezarsen label; FDA: plozasiran label
- *Documents:* [Notable Approval: FDA Approves First Treatment Shown to Reduce the Risk of Acute Pancreatitis…](https://content.govdelivery.com/accounts/USFDA/bulletins/41d856c) (2026)
- <sub>`gastro-091`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Acute-on-chronic liver failure</b> (1)</summary>

**Offer a time-limited intensive care trial when cirrhosis causes several organs to fail?**

- *When:* Risk and prognosis · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Full intensive care with urgent transplant review / Time-limited trial with a set review day / Ward care without life support / Comfort-focused care
- *It depends on:* number of failing organs, trigger such as infection or bleeding, CLIF-C ACLF score and its trend, transplant candidacy, function before illness, patient wishes
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AASLD: palliative care in decompensated cirrhosis; SCCM: liver failure in the ICU
- *Documents:* [Validation of CLIF-C ACLF score to define a threshold for futility of intensive care support…](https://doi.org/10.1186/s13054-018-2156-0) (2018)
- <sub>`gastro-310`, draft</sub>

</details>

<details>
<summary><b>Alcohol-related hepatitis</b> (4)</summary>

**Accept a patient with steroid-resistant alcohol-related hepatitis for transplant without months of sobriety?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Transplant evaluation now with addiction care / Medical care and reassess after a sober period / Palliative care alongside or instead
- *It depends on:* Lille score and MELD trend, first liver decompensation or not, insight and family support, past failed treatment, other drug use, infection
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AASLD/AST: adult liver transplant evaluation; ACG: alcohol-associated liver disease
- *Documents:* [AASLD AST Practice Guideline on adult liver transplantation: Candidate evaluation](https://doi.org/10.1097/hep.0000000000001644) (2026); [ACG Clinical Guideline: Alcohol-Associated Liver Disease](https://doi.org/10.14309/ajg.0000000000002572) (2024)
- <sub>`gastro-092`, checked by an AI acting as a specialist</sub>

**Add IV acetylcysteine to steroids in severe alcohol-related hepatitis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Steroid plus acetylcysteine / Steroid alone / Supportive care and nutrition when steroids are unsafe
- *It depends on:* MELD score, kidney injury, infection risk, fluid overload, day of steroid treatment, monitored bed
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACG: alcohol-associated liver disease
- *Documents:* [ACG Clinical Guideline: Alcohol-Associated Liver Disease](https://doi.org/10.14309/ajg.0000000000002572) (2024)
- <sub>`gastro-093`, checked by an AI acting as a specialist</sub>

**Give prednisolone to a patient newly admitted with jaundice from heavy drinking?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Prednisolone / Supportive care and nutrition only / Treat infection first then reassess / Early transplant referral
- *It depends on:* MELD score, Maddrey score, active infection, GI bleeding, kidney injury, hepatitis B status
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACG: alcohol-associated liver disease; AASLD: alcohol-associated liver disease
- *Documents:* [ACG Clinical Guideline: Alcohol-Associated Liver Disease](https://doi.org/10.14309/ajg.0000000000002572) (2024)
- <sub>`gastro-052`, checked by an AI acting as a specialist</sub>

**Continue or stop steroids at day 4 to 7 in severe alcohol-related hepatitis?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue to 28 days / Stop steroids / Early transplant evaluation / Palliative care
- *It depends on:* Lille score, bilirubin change, infection, kidney function, GI bleeding
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACG: alcohol-associated liver disease; AASLD: alcohol-associated liver disease
- *Documents:* [ACG Clinical Guideline: Alcohol-Associated Liver Disease](https://doi.org/10.14309/ajg.0000000000002572) (2024)
- <sub>`gastro-006`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Ampullary growth</b> (1)</summary>

**Remove a growth at the bile duct opening by endoscope, operate or watch?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Endoscopic removal with a pancreatic stent / Local surgical removal through the duodenum for a benign growth the endoscope cannot remove / Pancreas head surgery for cancer or deep duct spread / Repeat endoscopy with biopsies, or a stent only when unfit
- *It depends on:* biopsy grade, size, spread into the ducts on endoscopic ultrasound, jaundice, familial polyposis, surgical fitness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASGE: ampullary and duodenal adenomas
- <sub>`gastro-324`, draft</sub>

</details>

<details>
<summary><b>Autoimmune hepatitis</b> (7)</summary>

**Biopsy the liver before starting steroids for suspected autoimmune hepatitis?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Biopsy first, then treat / Start steroids now and biopsy within days / Biopsy through the neck vein when clotting is poor
- *It depends on:* IgG level and autoantibodies, INR and confusion, ascites, recent drugs or supplements, infection, days until biopsy is possible
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AASLD: autoimmune hepatitis
- *Documents:* [Diagnosis and Management of Autoimmune Hepatitis in Adults and Children: 2019 Practice…](https://doi.org/10.1002/hep.31065) (2020)
- <sub>`gastro-094`, checked by an AI acting as a specialist</sub>

**Give steroids or only stop the drug when liver injury after a new drug looks autoimmune?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stop the drug and watch / Biopsy, then decide / Short steroid course with planned withdrawal / Long-term immune suppression
- *It depends on:* bilirubin and INR, enzyme trend since stopping, known culprit such as nitrofurantoin or minocycline, IgG and autoantibodies, biopsy scarring
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACG: drug-induced liver injury; AASLD: drug-induced liver injury
- *Documents:* [ACG Clinical Guideline: Diagnosis and Management of Idiosyncratic Drug-Induced Liver Injury](https://doi.org/10.14309/ajg.0000000000001259) (2021); [AASLD practice guidance on drug, herbal, and dietary supplement-induced liver injury](https://doi.org/10.1002/hep.32689) (2023)
- <sub>`gastro-095`, checked by an AI acting as a specialist</sub>

**Try steroids or go straight to transplant listing in autoimmune hepatitis with a rising INR?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Steroid trial with an early stop rule while transplant evaluation runs / Transplant listing without steroids / Comfort-focused care when transplant is not possible
- *It depends on:* confusion, INR and bilirubin trend over days, MELD score, active infection, age and other illness, distance to a transplant center
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AASLD: autoimmune hepatitis; ACG: acute liver failure
- *Documents:* [Diagnosis and Management of Autoimmune Hepatitis in Adults and Children: 2019 Practice…](https://doi.org/10.1002/hep.31065) (2020); [Acute Liver Failure Guidelines](https://doi.org/10.14309/ajg.0000000000002340) (2023)
- <sub>`gastro-096`, checked by an AI acting as a specialist</sub>

**Which first treatment for newly diagnosed autoimmune hepatitis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Prednisone plus azathioprine / Budesonide plus azathioprine / Prednisone plus mycophenolate / Prednisone alone
- *It depends on:* cirrhosis, jaundice or acute severe onset, thiopurine enzyme test, pregnancy plans, diabetes or weak bones, past cancer
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AASLD: autoimmune hepatitis
- *Documents:* [Diagnosis and Management of Autoimmune Hepatitis in Adults and Children: 2019 Practice…](https://doi.org/10.1002/hep.31065) (2020)
- <sub>`gastro-097`, checked by an AI acting as a specialist</sub>

**Change autoimmune hepatitis drugs before and during pregnancy?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue azathioprine with or without low-dose steroid / Switch off mycophenolate and delay conception until stable / Low-dose steroid alone
- *It depends on:* current mycophenolate, months in remission, cirrhosis and varices, azathioprine tolerance, weeks of pregnancy, past flare after birth
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGA: pregnancy-related liver disease; AASLD: reproductive health and liver disease
- *Documents:* [AGA Clinical Practice Update on Pregnancy-Related Gastrointestinal and Liver Disease: Expert…](https://doi.org/10.1053/j.gastro.2024.06.014) (2024); [Reproductive Health and Liver Disease: Practice Guidance by the American Association for the…](https://doi.org/10.1002/hep.31559) (2021)
- <sub>`gastro-098`, checked by an AI acting as a specialist</sub>

**Stop treatment after years of normal liver tests in autoimmune hepatitis?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue low-dose treatment / Biopsy first and stop only if quiet / Taper off with monthly blood tests at first
- *It depends on:* years of normal enzymes and IgG, past relapse, cirrhosis, biopsy inflammation, drug harms, pregnancy plans
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AASLD: autoimmune hepatitis
- *Documents:* [Diagnosis and Management of Autoimmune Hepatitis in Adults and Children: 2019 Practice…](https://doi.org/10.1002/hep.31065) (2020)
- <sub>`gastro-099`, checked by an AI acting as a specialist</sub>

**Which step when liver enzymes stay high on prednisone and azathioprine for autoimmune hepatitis?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Check adherence and levels, and adjust the dose / Repeat biopsy to recheck the diagnosis / Switch azathioprine to mycophenolate / Switch to or add tacrolimus
- *It depends on:* missed doses and thiopurine levels, IgG trend, months on treatment, fatty liver or bile duct disease, drug side effects, pregnancy plans
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AASLD: autoimmune hepatitis
- *Documents:* [Diagnosis and Management of Autoimmune Hepatitis in Adults and Children: 2019 Practice…](https://doi.org/10.1002/hep.31065) (2020)
- <sub>`gastro-100`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Autoimmune pancreatitis</b> (2)</summary>

**Biopsy first or try steroids when a swollen pancreas may be autoimmune or cancer?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* endoscopic ultrasound biopsy first / short steroid trial with early rescan after a cancer-negative biopsy / surgery when cancer cannot be excluded
- *It depends on:* mass or duct shape on imaging, IgG4 level, other organs involved, blood marker CA 19-9, inflammatory bowel disease, biopsy result so far
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASGE: solid pancreatic masses
- *Documents:* [American Society for Gastrointestinal Endoscopy guideline on the role of endoscopy in the…](https://doi.org/10.1016/j.gie.2024.06.002) (2024)
- <sub>`gastro-101`, checked by an AI acting as a specialist</sub>

**Which treatment when type 1 autoimmune pancreatitis relapses or steroids cannot be stopped?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* repeat steroid course / start inebilizumab / start rituximab / add azathioprine or mycophenolate
- *It depends on:* organs involved, number of relapses, diabetes or bone loss on steroids, hepatitis B status, infections and antibody levels, pregnancy plans
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: inebilizumab label
- <sub>`gastro-102`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Barrett's esophagus</b> (6)</summary>

**Screen this patient with chronic reflux for Barrett's esophagus?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* One-time endoscopy / Swallowable cell-collection device / No screening
- *It depends on:* Reflux duration, age and sex, race, obesity, smoking, family history
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACG: Barrett's esophagus; AGA: Barrett's screening and surveillance
- *Documents:* [American Society for Gastrointestinal Endoscopy guideline on the diagnosis and management of…](https://doi.org/10.1016/j.gie.2024.10.008) (2025); [AGA Clinical Practice Update on New Technology and Innovation for Surveillance and Screening…](https://doi.org/10.1016/j.cgh.2022.06.003) (2022)
- <sub>`gastro-007`, checked by an AI acting as a specialist</sub>

**Ablate or keep surveying Barrett's with confirmed low-grade dysplasia?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Endoscopic eradication therapy / Intensive surveillance / Resect visible lesion then reassess
- *It depends on:* Second pathologist agreement, persistence on repeat biopsy, segment length, visible lesions, life expectancy, patient preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AGA: endoscopic treatment of Barrett's; ACG: Barrett's esophagus
- *Documents:* [AGA Clinical Practice Guideline on Surveillance of Barrett's Esophagus](https://doi.org/10.1053/j.gastro.2025.09.012) (2025); [AGA Clinical Practice Guideline on Endoscopic Eradication Therapy of Barrett's Esophagus and…](https://doi.org/10.1053/j.gastro.2024.03.019) (2024)
- <sub>`gastro-008`, checked by an AI acting as a specialist</sub>

**Which removal method for a visible lump in Barrett's with high-grade dysplasia or early cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* mucosal resection then ablation of the rest / submucosal dissection then ablation of the rest / surgical review for deep invasion / symptom care or watching if unfit
- *It depends on:* lump size and surface, suspected depth, scar or ulcer, biopsy grade, fitness, local expertise
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AGA: endoscopic treatment of Barrett's; ACG: Barrett's esophagus
- *Documents:* [AGA Clinical Practice Guideline on Endoscopic Eradication Therapy of Barrett's Esophagus and…](https://doi.org/10.1053/j.gastro.2024.03.019) (2024)
- <sub>`gastro-103`, checked by an AI acting as a specialist</sub>

**Repeat biopsies soon or keep the usual interval when Barrett's is indefinite for dysplasia?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* raise the acid drug and repeat biopsies in months / expert pathology review before deciding / resect a visible lump / usual surveillance interval
- *It depends on:* second expert pathology review, active inflammation, acid drug dose and adherence, visible lump, segment length, p53 stain result
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGA: Barrett's surveillance; ACG: Barrett's esophagus
- *Documents:* [AGA Clinical Practice Guideline on Surveillance of Barrett's Esophagus](https://doi.org/10.1053/j.gastro.2025.09.012) (2025)
- <sub>`gastro-104`, checked by an AI acting as a specialist</sub>

**Treat again, change method or watch when Barrett's persists or returns after ablation?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* control reflux and ablate again / switch to freezing treatment / resect the visible area / watch with biopsies
- *It depends on:* site of the remaining tissue, current dysplasia grade, visible lump, number of sessions, reflux control on testing, life expectancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AGA: endoscopic treatment of Barrett's; ACG: Barrett's esophagus
- *Documents:* [AGA Clinical Practice Guideline on Endoscopic Eradication Therapy of Barrett's Esophagus and…](https://doi.org/10.1053/j.gastro.2024.03.019) (2024)
- <sub>`gastro-105`, checked by an AI acting as a specialist</sub>

**Set the next endoscopy for Barrett's without dysplasia, or stop surveillance?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* three-year recall / five-year recall / early repeat after a poor exam / stop surveillance
- *It depends on:* segment length, earlier biopsy results, quality of the last exam, age and life expectancy, fitness for treatment, patient preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AGA: Barrett's surveillance; ACG: Barrett's esophagus
- *Documents:* [AGA Clinical Practice Guideline on Surveillance of Barrett's Esophagus](https://doi.org/10.1053/j.gastro.2025.09.012) (2025); [AGA Clinical Practice Update on New Technology and Innovation for Surveillance and Screening…](https://doi.org/10.1016/j.cgh.2022.06.003) (2022)
- <sub>`gastro-106`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Benign liver lesion</b> (1)</summary>

**Watch, stop estrogen or remove a liver adenoma found on a scan?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop hormones and rescan in months / Resection / Embolization for bleeding / Biopsy when MRI is unclear
- *It depends on:* size, sex, estrogen or anabolic steroid use, subtype features on MRI, bleeding or pain, pregnancy plans
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACG: focal liver lesions
- *Documents:* [ACG Clinical Guideline: Focal Liver Lesions](https://doi.org/10.14309/ajg.0000000000002857) (2024)
- *Also faced in:* [General surgery and trauma](general-surgery-and-trauma.md)
- <sub>`gastro-107`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Bile duct narrowing</b> (4)</summary>

**Which sampling next when brushings of a bile duct narrowing show no cancer?**

- *When:* Choose tests · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* direct duct scope with biopsy / endoscopic ultrasound biopsy / repeat brushing plus forceps biopsy / surgery without tissue proof
- *It depends on:* level of the narrowing, mass or lymph nodes on imaging, blood marker CA 19-9, IgG4 level, transplant or surgery candidate, tests already done
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASGE: biliary strictures of unknown cause; ACG: biliary strictures
- *Documents:* [American Society for Gastrointestinal Endoscopy guideline on the role of endoscopy in the…](https://doi.org/10.1016/j.gie.2023.06.005) (2023); [ACG Clinical Guideline: Diagnosis and Management of Biliary Strictures](https://doi.org/10.14309/ajg.0000000000002190) (2023)
- <sub>`gastro-108`, checked by an AI acting as a specialist</sub>

**Plastic, covered metal or bare metal stent for a blocked lower bile duct?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* covered metal stent / bare metal stent for proven cancer / plastic stent as a short bridge
- *It depends on:* cancer proven by tissue, benign cause possible, surgery date, life expectancy, gallbladder present, past stent failure
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASGE: solid pancreatic masses; ACG: biliary strictures
- *Documents:* [American Society for Gastrointestinal Endoscopy guideline on the role of endoscopy in the…](https://doi.org/10.1016/j.gie.2024.06.002) (2024); [ACG Clinical Guideline: Diagnosis and Management of Biliary Strictures](https://doi.org/10.14309/ajg.0000000000002190) (2023)
- <sub>`gastro-109`, checked by an AI acting as a specialist</sub>

**Stent or operate when chronic pancreatitis narrows the bile duct?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* covered metal stent / several plastic stents / bypass or pancreas head surgery / watch liver tests when no symptoms
- *It depends on:* jaundice or cholangitis, alkaline phosphatase trend, cancer excluded, pancreas head mass or stones, ability to return for stent care, surgical fitness
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASGE: chronic pancreatitis; AGA: endoscopy in recurrent pancreatitis
- *Documents:* [American Society for Gastrointestinal Endoscopy guideline on the role of endoscopy in the…](https://doi.org/10.1016/j.gie.2024.05.016) (2024); [AGA Clinical Practice Update on the Endoscopic Approach to Recurrent Acute and Chronic…](https://doi.org/10.1053/j.gastro.2022.07.079) (2022)
- <sub>`gastro-110`, checked by an AI acting as a specialist</sub>

**Which treatment for bile duct narrowing after a liver transplant?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* ERCP with covered metal stent / ERCP with several plastic stents / drainage through the skin / surgical repair or repeat transplant
- *It depends on:* narrowing at the join or in many ducts, liver artery open, duct-to-duct or bowel join, time since transplant, cholangitis, liver tests
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASGE: biliary strictures after liver transplant
- *Documents:* [American Society for Gastrointestinal Endoscopy guideline on management of post-liver…](https://doi.org/10.1016/j.gie.2022.10.007) (2023)
- <sub>`gastro-111`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Bile duct stent</b> (1)</summary>

**Who tracks when a temporary bile duct or pancreas stent must come out?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Book removal before discharge / Add to a stent register with reminders / Hand over in writing to the home hospital
- *It depends on:* stent type, date placed, next procedure booked, symptoms of blockage, hospital where placed, contact details
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASGE: biliary and pancreatic stents; Local policy
- <sub>`gastro-360`, draft</sub>

</details>

<details>
<summary><b>Bile duct stones</b> (6)</summary>

**ERCP directly or MRI or endoscopic ultrasound first for a suspected bile duct stone?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* ERCP directly / MRI bile duct imaging or endoscopic ultrasound first / Gallbladder surgery with duct imaging during it / Gallbladder surgery without duct tests when risk is low
- *It depends on:* Bilirubin, duct diameter, stone seen on ultrasound, cholangitis, age, altered anatomy
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ASGE: suspected choledocholithiasis
- *Documents:* [ASGE guideline on the role of endoscopy in the evaluation and management of choledocholithiasis](https://doi.org/10.1016/j.gie.2018.10.001) (2019)
- <sub>`gastro-009`, checked by an AI acting as a specialist</sub>

**Clear silent bile duct stones in a frail older adult, or leave them?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* ERCP and stone clearance / long-term stent / leave the stones with a plan for fever or jaundice
- *It depends on:* past cholangitis or pancreatitis, liver tests, life expectancy, sedation risk, blood thinner use, patient wishes
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ASGE: suspected choledocholithiasis
- *Documents:* [ASGE guideline on the role of endoscopy in the evaluation and management of choledocholithiasis](https://doi.org/10.1016/j.gie.2018.10.001) (2019)
- <sub>`gastro-112`, checked by an AI acting as a specialist</sub>

**Cut the bile duct sphincter for belly pain after gallbladder removal?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* treat as gut-brain pain without ERCP / endoscopic ultrasound or MRI first / sphincter cut when the duct is wide and enzymes rise
- *It depends on:* duct width, liver enzymes during pain, pain pattern, stone excluded by MRI or ultrasound, opioid use, pancreatitis risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Rome Foundation: gallbladder and sphincter of Oddi disorders
- <sub>`gastro-113`, checked by an AI acting as a specialist</sub>

**Do an ERCP now or delay for bile duct stones in a pregnant patient?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* ERCP now with little or no X-ray / MRI without contrast or endoscopic ultrasound first / supportive care and delay until safer
- *It depends on:* cholangitis or pancreatitis, weeks of pregnancy, stone proven by ultrasound or MRI, bilirubin trend, fetal condition, obstetric support
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASGE: endoscopy in pregnancy; AGA: pregnancy-related liver disease
- *Documents:* [AGA Clinical Practice Update on Pregnancy-Related Gastrointestinal and Liver Disease: Expert…](https://doi.org/10.1053/j.gastro.2024.06.014) (2024)
- <sub>`gastro-114`, checked by an AI acting as a specialist</sub>

**Which route to bile duct stones after gastric bypass surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* ultrasound-guided route through the old stomach / keyhole surgery-assisted ERCP / balloon-scope ERCP / drainage through the skin
- *It depends on:* type of bypass and limb length, gallbladder still present, cholangitis, time since bypass, fear of weight regain, local expertise
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASGE: ultrasound-guided biliary drainage
- *Documents:* [American Society for Gastrointestinal Endoscopy guideline on the role of therapeutic EUS in…](https://doi.org/10.1016/j.gie.2024.03.027) (2024)
- <sub>`gastro-115`, checked by an AI acting as a specialist</sub>

**Which technique for a bile duct stone too large to pull out?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* large-balloon stretch after a sphincter cut / laser or shock wave through a duct scope / plastic stent and planned return / surgical duct clearance
- *It depends on:* stone size against duct width, narrowing below the stone, clotting and blood thinners, infection, past failed attempts, gallbladder surgery planned
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASGE: suspected choledocholithiasis
- *Documents:* [ASGE guideline on the role of endoscopy in the evaluation and management of choledocholithiasis](https://doi.org/10.1016/j.gie.2018.10.001) (2019)
- <sub>`gastro-116`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Bowel preparation</b> (3)</summary>

**When to start the second half of the bowel preparation for an early colonoscopy?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Very early that morning / Late the evening before / Move to a later appointment
- *It depends on:* arrival time, travel time, fasting cutoff, past poor preparation, sleep and toilet access, diabetes drugs
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* US Multi-Society Task Force: bowel preparation
- *Documents:* [Optimizing Bowel Preparation Quality for Colonoscopy: Consensus Recommendations by the US…](https://doi.org/10.14309/ajg.0000000000003287) (2025)
- <sub>`gastro-340`, draft</sub>

**Which step when the patient keeps vomiting the bowel preparation?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Pause and restart slower with a nausea drug / Switch to another preparation / Stop and come in for assessment
- *It depends on:* amount kept down, belly pain or swelling, dizziness, kidney or heart disease, stool color so far, hours until the test
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* US Multi-Society Task Force: bowel preparation; ASGE: bowel preparation
- <sub>`gastro-341`, draft</sub>

**Give bowel preparation by nose tube when an inpatient can't drink enough?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Coach with split smaller amounts / Place a nose tube with the head raised / Postpone or choose another test
- *It depends on:* swallowing safety, alertness, vomiting, blockage ruled out, varices or recent nose surgery, urgency of the test
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* US Multi-Society Task Force: bowel preparation; ACG: lower gastrointestinal bleeding
- <sub>`gastro-342`, draft</sub>

</details>

<details>
<summary><b>Cannabis and cyclic vomiting</b> (3)</summary>

**Name repeated vomiting attacks as cannabis-related or as cyclic vomiting syndrome?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* label cannabis-related and support stopping / label cyclic vomiting and plan prevention / treat both while cannabis is stopped / look for another cause
- *It depends on:* years and frequency of cannabis use, migraine history, length and timing of attacks, months free after stopping cannabis, well between attacks, pregnancy test
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGA: cannabinoid hyperemesis syndrome; AGA: cyclic vomiting syndrome
- *Documents:* [AGA Clinical Practice Update on Diagnosis and Management of Cyclic Vomiting Syndrome:…](https://doi.org/10.1053/j.gastro.2024.05.031) (2024)
- <sub>`gastro-117`, checked by an AI acting as a specialist</sub>

**Start daily prevention for cyclic vomiting, or treat attacks only?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* attack drugs only / tricyclic / topiramate / aprepitant
- *It depends on:* attacks per year, emergency visits, QT interval, mood and suicide risk, kidney stones, pregnancy plans
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ANMS: cyclic vomiting syndrome; AGA: cyclic vomiting syndrome
- *Documents:* [Guidelines on management of cyclic vomiting syndrome in adults by the American…](https://doi.org/10.1111/nmo.13604) (2019); [AGA Clinical Practice Update on Diagnosis and Management of Cyclic Vomiting Syndrome:…](https://doi.org/10.1053/j.gastro.2024.05.031) (2024)
- <sub>`gastro-118`, checked by an AI acting as a specialist</sub>

**Which drug when standard anti-nausea drugs fail in a severe repeated-vomiting attack?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* haloperidol or droperidol / triptan or aprepitant / capsaicin cream on the abdomen / short-term benzodiazepine with fluids
- *It depends on:* QT interval and potassium, cannabis use, migraine history, hours since onset, sedatives or opioids taken, pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* SAEM: cannabinoid hyperemesis in the emergency department; ANMS: cyclic vomiting syndrome
- *Documents:* [Guidelines on management of cyclic vomiting syndrome in adults by the American…](https://doi.org/10.1111/nmo.13604) (2019)
- <sub>`gastro-119`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Celiac disease</b> (7)</summary>

**Test a well relative or a child with type 1 diabetes or Down syndrome for celiac disease?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Blood test now / Gene test first / Test only if symptoms appear / Repeat blood tests at intervals
- *It depends on:* Closeness of the relative, age, growth and iron level, bone or fertility problems, past negative test date, family wishes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACG: celiac disease; ADA: type 1 diabetes care in children
- *Documents:* [American College of Gastroenterology Guidelines Update: Diagnosis and Management of Celiac…](https://doi.org/10.14309/ajg.0000000000002075) (2023)
- <sub>`gastro-120`, checked by an AI acting as a specialist</sub>

**Test for celiac disease by gluten challenge or gene test when a patient already avoids gluten?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Gene test first to rule it out / Gluten challenge then blood tests and biopsy / Stay gluten-free without a diagnosis
- *It depends on:* Weeks off gluten, severity of past reactions, past blood tests, family history, wish for a firm diagnosis, pregnancy or growth concerns
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACG: celiac disease
- *Documents:* [American College of Gastroenterology Guidelines Update: Diagnosis and Management of Celiac…](https://doi.org/10.14309/ajg.0000000000002075) (2023)
- <sub>`gastro-121`, checked by an AI acting as a specialist</sub>

**Diagnose celiac disease from blood tests alone, without a biopsy?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Diagnose without biopsy / Upper endoscopy with duodenal biopsies / Repeat serology on gluten / HLA testing
- *It depends on:* Tissue transglutaminase level, endomysial antibody, age, IgA level, gluten intake, symptoms
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACG: celiac disease; NASPGHAN: celiac disease in children
- *Documents:* [American College of Gastroenterology Guidelines Update: Diagnosis and Management of Celiac…](https://doi.org/10.14309/ajg.0000000000002075) (2023)
- <sub>`gastro-010`, checked by an AI acting as a specialist</sub>

**Start a gluten-free diet when celiac blood tests are positive but the biopsy is normal?**

- *When:* Diagnose · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Expert review or repeat biopsies including the bulb / Keep eating gluten and recheck / Gluten-free diet with follow-up
- *It depends on:* Antibody level and repeat result, endomysial antibody, number and site of biopsies, gluten eaten before the scope, symptoms or anemia, gene test
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACG: celiac disease
- *Documents:* [American College of Gastroenterology Guidelines Update: Diagnosis and Management of Celiac…](https://doi.org/10.14309/ajg.0000000000002075) (2023); [AGA Clinical Practice Update on Diagnosis and Monitoring of Celiac Disease-Changing Utility of…](https://doi.org/10.1053/j.gastro.2018.12.010) (2019)
- <sub>`gastro-122`, checked by an AI acting as a specialist</sub>

**Use IgG tests or go to biopsy when low IgA makes the celiac blood test unreliable?**

- *When:* Diagnose · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* IgG-based celiac tests then biopsy if positive / Biopsy straight away / Gene test to rule it out
- *It depends on:* Total IgA level, strength of suspicion, age, gluten intake, infections suggesting wider antibody loss, anemia or weight loss
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACG: celiac disease
- *Documents:* [American College of Gastroenterology Guidelines Update: Diagnosis and Management of Celiac…](https://doi.org/10.14309/ajg.0000000000002075) (2023)
- <sub>`gastro-123`, checked by an AI acting as a specialist</sub>

**Start budesonide for refractory celiac disease or look for lymphoma first?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Open-capsule budesonide with nutrition support / CT or MRI plus capsule study before steroids / Refer to an expert center
- *It depends on:* Lymphocyte type on flow and gene tests, weight loss or fever, albumin, pain or obstruction, bleeding, scan and capsule findings
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AGA: refractory celiac disease
- *Documents:* [AGA Clinical Practice Update on Management of Refractory Celiac Disease: Expert Review](https://doi.org/10.1053/j.gastro.2022.07.086) (2022)
- <sub>`gastro-124`, checked by an AI acting as a specialist</sub>

**Which next step when symptoms continue on a gluten-free diet?**

- *When:* Monitor · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Dietitian review and gluten exposure tests / Repeat upper scope with biopsies / Tests for microscopic colitis, overgrowth and pancreas failure
- *It depends on:* Proof of the first diagnosis, antibody trend, dietitian review, gluten peptides in stool or urine, weight loss, drugs such as olmesartan
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGA: refractory celiac disease; ACG: celiac disease
- *Documents:* [AGA Clinical Practice Update on Management of Refractory Celiac Disease: Expert Review](https://doi.org/10.1053/j.gastro.2022.07.086) (2022)
- <sub>`gastro-125`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Chronic constipation</b> (5)</summary>

**Test for Hirschsprung disease or treat as ordinary constipation in a baby or child?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* rectal biopsy through surgical referral / contrast enema first / treat as functional and review / emergency care for bowel infection
- *It depends on:* first stool passed after two days of life, swollen belly, green vomit, fever or explosive stool, poor growth, Down syndrome
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NASPGHAN: functional constipation in children
- *Documents:* [European Society for Paediatric Gastroenterology, Hepatology and Nutrition/North American…](https://doi.org/10.1002/jpn3.70447) (2026)
- <sub>`gastro-126`, checked by an AI acting as a specialist</sub>

**Test the pelvic floor before trying another laxative?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* pressure test with balloon expulsion then biofeedback if abnormal / one more laxative trial first / transit study when pelvic floor tests are normal
- *It depends on:* straining or blocked feeling, need for hand help, rectal exam during push, laxatives tried, childbirth or nerve injury, prolapse
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACG: benign anorectal disorders; AGA: refractory constipation
- *Documents:* [ACG Clinical Guidelines: Management of Benign Anorectal Disorders](https://doi.org/10.14309/ajg.0000000000001507) (2021); [AGA Clinical Practice Update on Evaluation and Management of Refractory Constipation: Expert…](https://doi.org/10.1016/j.cgh.2025.09.031) (2026)
- <sub>`gastro-127`, checked by an AI acting as a specialist</sub>

**Clear hard impacted stool from below or above in an older adult?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* hand removal and a safe enema / polyethylene glycol by mouth or tube / CT and surgical review for blockage or perforation
- *It depends on:* rigid or swollen belly, fever, stool felt in the rectum, vomiting or poor swallow, kidney or heart disease, blood thinner use
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: sodium phosphate laxative safety
- <sub>`gastro-128`, checked by an AI acting as a specialist</sub>

**Refer for colon removal when slow-transit constipation resists all treatment?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* more drug combinations and support / trial stoma first / colon removal with small bowel joined to rectum
- *It depends on:* slow transit proven, pelvic floor problem excluded, stomach and small bowel function, pain or bloating as main complaint, mental health, drug combinations tried
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AGA: refractory constipation
- *Documents:* [AGA Clinical Practice Update on Evaluation and Management of Refractory Constipation: Expert…](https://doi.org/10.1016/j.cgh.2025.09.031) (2026)
- <sub>`gastro-130`, checked by an AI acting as a specialist</sub>

**Which drug next when polyethylene glycol fails for chronic constipation?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* add senna or bisacodyl / linaclotide or plecanatide / prucalopride / lubiprostone
- *It depends on:* stool form and frequency, pelvic floor problem, pain or bloating, constipating drugs, kidney disease, heart history
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGA: chronic idiopathic constipation; ACG: chronic idiopathic constipation
- *Documents:* [American Gastroenterological Association-American College of Gastroenterology Clinical…](https://doi.org/10.1053/j.gastro.2023.03.214) (2023)
- <sub>`gastro-131`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Chronic pancreatitis</b> (5)</summary>

**Biopsy, rescan soon or operate for a new mass in chronic pancreatitis?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* endoscopic ultrasound biopsy / repeat pancreas-protocol scan within weeks / surgery without biopsy when suspicion is high
- *It depends on:* weight loss or jaundice, blood marker CA 19-9, duct cut off at the mass, change from old scans, IgG4 level, fitness for surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACG: chronic pancreatitis; ASGE: solid pancreatic masses
- *Documents:* [ACG Clinical Guideline: Chronic Pancreatitis](https://doi.org/10.14309/ajg.0000000000000535) (2020); [American Society for Gastrointestinal Endoscopy guideline on the role of endoscopy in the…](https://doi.org/10.1016/j.gie.2024.06.002) (2024)
- <sub>`gastro-132`, checked by an AI acting as a specialist</sub>

**Order a stool elastase test or start enzymes at once for suspected fat malabsorption?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* stool elastase on a formed sample / start enzymes now when pancreas loss is proven / look for a bowel cause first
- *It depends on:* known pancreas disease or surgery, weight loss, fatty stools, watery sample, diabetes, celiac or bowel disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGA: exocrine pancreatic insufficiency
- *Documents:* [AGA Clinical Practice Update on the Epidemiology, Evaluation, and Management of Exocrine…](https://doi.org/10.1053/j.gastro.2023.07.007) (2023)
- <sub>`gastro-133`, checked by an AI acting as a specialist</sub>

**Offer surgery early or endoscopic treatment first for a painful blocked pancreatic duct?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* drainage or partial removal surgery / shock wave and endoscopic stone clearance / keep drug treatment and abstinence support
- *It depends on:* stone size, number and site, duct width and strictures, months on opioids, fitness for surgery, portal vein clot, patient preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AGA: endoscopy in recurrent pancreatitis; ASGE: chronic pancreatitis
- *Documents:* [AGA Clinical Practice Update on the Endoscopic Approach to Recurrent Acute and Chronic…](https://doi.org/10.1053/j.gastro.2022.07.079) (2022); [American Society for Gastrointestinal Endoscopy guideline on the role of endoscopy in the…](https://doi.org/10.1016/j.gie.2024.05.016) (2024)
- <sub>`gastro-134`, checked by an AI acting as a specialist</sub>

**Remove the whole pancreas with islet transplant for disabling chronic pancreatitis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* continue medical and pain team care / drainage or partial removal / whole-pancreas removal with islet transplant
- *It depends on:* inherited cause, failed drug and duct treatment, own insulin production, past pancreas surgery, opioid dependence, ability to manage diabetes
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ACG: chronic pancreatitis
- *Documents:* [ACG Clinical Guideline: Chronic Pancreatitis](https://doi.org/10.14309/ajg.0000000000000535) (2020)
- <sub>`gastro-135`, checked by an AI acting as a specialist</sub>

**Which drug step before opioids for painful chronic pancreatitis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* acetaminophen or an anti-inflammatory with help to stop smoking and alcohol / add pregabalin or a nerve-pain antidepressant / antioxidant trial / short opioid trial with a stop date
- *It depends on:* pain pattern and severity, blocked duct on imaging, alcohol and smoking, kidney and liver function, depression or poor sleep, current opioid use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACG: chronic pancreatitis
- *Documents:* [ACG Clinical Guideline: Chronic Pancreatitis](https://doi.org/10.14309/ajg.0000000000000535) (2020)
- <sub>`gastro-136`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Cirrhosis ascites</b> (12)</summary>

**Start long-term antibiotics to prevent peritonitis in a patient with ascites?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Daily antibiotic / Short course during bleeding or hospital stay only / No preventive antibiotic
- *It depends on:* past peritonitis, ascites protein level, creatinine and sodium, bilirubin, current gut bleeding, resistant germs or C. difficile
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AASLD: ascites and hepatorenal syndrome
- *Documents:* [Diagnosis, Evaluation, and Management of Ascites, Spontaneous Bacterial Peritonitis and…](https://doi.org/10.1002/hep.31884) (2021); [ACG Clinical Guideline: Preventive Care for Patients With Cirrhosis](https://doi.org/10.14309/ajg.0000000000004186) (2026)
- <sub>`gastro-137`, checked by an AI acting as a specialist</sub>

**Tap the ascites on admission in a patient with cirrhosis, even without fever?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Diagnostic paracentesis now / Ultrasound-guided tap within hours / Start antibiotics first when a tap cannot be done safely
- *It depends on:* New or worsening ascites, encephalopathy, kidney injury, abdominal pain, clotting concerns, GI bleeding
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AGA: ascites and volume overload in cirrhosis; AASLD: ascites and hepatorenal syndrome
- *Documents:* [AGA Clinical Practice Update on the Management of Ascites, Volume Overload, and Hyponatremia…](https://doi.org/10.1053/j.gastro.2025.08.029) (2025); [Diagnosis, Evaluation, and Management of Ascites, Spontaneous Bacterial Peritonitis and…](https://doi.org/10.1002/hep.31884) (2021)
- *Also faced in:* [Emergency medicine](emergency-medicine.md)
- <sub>`gastro-011`, checked by an AI acting as a specialist</sub>

**Offer a shunt (TIPS) or keep draining refractory ascites?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Repeat large-volume paracentesis with albumin / TIPS / Transplant evaluation / Palliative drain
- *It depends on:* Paracentesis frequency, MELD score and bilirubin, prior encephalopathy, heart function, age, transplant candidacy
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AASLD: ascites, bacterial peritonitis and hepatorenal syndrome
- *Documents:* [AGA Clinical Practice Update on the Management of Ascites, Volume Overload, and Hyponatremia…](https://doi.org/10.1053/j.gastro.2025.08.029) (2025); [Diagnosis, Evaluation, and Management of Ascites, Spontaneous Bacterial Peritonitis and…](https://doi.org/10.1002/hep.31884) (2021)
- <sub>`gastro-054`, checked by an AI acting as a specialist</sub>

**Place a long-term abdominal drain for ascites near the end of life?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Repeat taps in clinic / Long-term drain at home / Medicines only under hospice care
- *It depends on:* life expectancy, tap frequency and travel burden, transplant and shunt ruled out, infection risk, home nursing, patient wishes
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AASLD: palliative care in decompensated cirrhosis
- *Documents:* [AASLD Practice Guidance: Palliative care and symptom-based management in decompensated…](https://doi.org/10.1002/hep.32378) (2022)
- <sub>`gastro-138`, checked by an AI acting as a specialist</sub>

**Start antibiotics and albumin for suspected spontaneous bacterial peritonitis after the tap?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Third-generation cephalosporin plus albumin / Broad-spectrum antibiotic plus albumin / Antibiotic without albumin / Await culture
- *It depends on:* Ascitic fluid neutrophil count, creatinine, bilirubin, recent antibiotic or hospital exposure, shock, prior prophylaxis
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AASLD: ascites, bacterial peritonitis and hepatorenal syndrome
- *Documents:* [AGA Clinical Practice Update on the Use of Vasoactive Drugs and Intravenous Albumin in…](https://doi.org/10.1053/j.gastro.2023.10.016) (2024); [Diagnosis, Evaluation, and Management of Ascites, Spontaneous Bacterial Peritonitis and…](https://doi.org/10.1002/hep.31884) (2021)
- <sub>`gastro-053`, checked by an AI acting as a specialist</sub>

**Which treatment for chest fluid from cirrhosis that keeps coming back?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Repeat chest taps with salt limit and water pills / Shunt (TIPS) / Transplant evaluation / Tunneled chest catheter for comfort
- *It depends on:* oxygen level and breathlessness, infected fluid, MELD score, past encephalopathy, heart function, transplant candidacy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AGA: ascites and volume overload in cirrhosis
- *Documents:* [AGA Clinical Practice Update on the Management of Ascites, Volume Overload, and Hyponatremia…](https://doi.org/10.1053/j.gastro.2025.08.029) (2025)
- <sub>`gastro-139`, checked by an AI acting as a specialist</sub>

**Which treatment for low blood sodium in a patient with cirrhosis and ascites?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Stop water pills and limit water / IV albumin / Concentrated saline in ICU
- *It depends on:* sodium level and speed of fall, seizures or drowsiness, volume status, water pills and laxatives, creatinine, days to transplant
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AGA: ascites and volume overload in cirrhosis
- *Documents:* [AGA Clinical Practice Update on the Management of Ascites, Volume Overload, and Hyponatremia…](https://doi.org/10.1053/j.gastro.2025.08.029) (2025)
- <sub>`gastro-140`, checked by an AI acting as a specialist</sub>

**Give platelets or plasma before draining ascites in a patient with poor clotting tests?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Drain without blood products / Correct only a severe abnormality first / Delay and ask a blood specialist
- *It depends on:* platelet count, INR, active bleeding, widespread clotting disorder signs, kidney failure, ultrasound view
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* AASLD: procedural bleeding in liver disease
- *Documents:* [Vascular Liver Disorders, Portal Vein Thrombosis, and Procedural Bleeding in Patients With…](https://doi.org/10.1002/hep.31646) (2021)
- <sub>`gastro-350`, draft</sub>

**Give IV albumin when a tap removes five liters or less?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No albumin / Give albumin / Remove less fluid today
- *It depends on:* volume removed, blood pressure, creatinine, blood sodium, infected fluid, lung congestion
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGA: ascites and volume overload in cirrhosis
- *Documents:* [AGA Clinical Practice Update on the Management of Ascites, Volume Overload, and Hyponatremia…](https://doi.org/10.1053/j.gastro.2025.08.029) (2025)
- <sub>`gastro-141`, checked by an AI acting as a specialist</sub>

**Stop the beta-blocker, the water pills or both when blood pressure or kidney function falls in ascites?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop water pills and keep the beta-blocker / Lower the beta-blocker, or band varices instead / Stop both, give albumin and look for infection
- *It depends on:* systolic blood pressure, creatinine change, blood sodium and potassium, new infection or bleeding, recent variceal bleed, banding possible
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AASLD: ascites and hepatorenal syndrome; AASLD: portal hypertension and varices
- *Documents:* [Diagnosis, Evaluation, and Management of Ascites, Spontaneous Bacterial Peritonitis and…](https://doi.org/10.1002/hep.31884) (2021); [AASLD Practice Guidance on risk stratification and management of portal hypertension and…](https://doi.org/10.1097/hep.0000000000000647) (2024)
- <sub>`gastro-142`, checked by an AI acting as a specialist</sub>

**Bring forward a booked ascites drainage when the patient calls with a tight belly?**

- *When:* Monitor · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Drain today / Send to the emergency department / Keep the booked slot with advice
- *It depends on:* days since last drainage, fever or belly pain, breathlessness, confusion, urine output, next free slot
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AASLD: ascites management; Local policy
- <sub>`gastro-351`, draft</sub>

**Change the water pills after this week's weight and blood tests in cirrhosis?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Raise the dose / Keep the dose / Lower or hold and recheck within days
- *It depends on:* weight change, leg swelling, sodium, potassium, creatinine, dizziness or cramps
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AASLD: ascites management
- *Documents:* [Diagnosis, Evaluation, and Management of Ascites, Spontaneous Bacterial Peritonitis and…](https://doi.org/10.1002/hep.31884) (2021)
- <sub>`gastro-352`, draft</sub>

</details>

<details>
<summary><b>Colon polyps</b> (7)</summary>

**Does this live colonoscopy image contain a possible polyp the endoscopist should inspect?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Stop and inspect the flagged area / Continue withdrawal
- *It depends on:* Lesion shape and surface, bowel prep quality, location, white-light mode, mucosal inflammation, withdrawal speed
- *AI:* ● recommends. Today: authorized product, such as GI Genius
- *Guidance to check:* AGA: computer-aided detection in colonoscopy; ASGE: artificial intelligence in endoscopy
- *Documents:* [AGA Clinical Practice Update on the Role of Artificial Intelligence in Colon Polyp Diagnosis…](https://doi.org/10.1053/j.gastro.2023.07.010) (2023)
- <sub>`gastro-012`, checked by an AI acting as a specialist</sub>

**Treat as serrated polyposis when many serrated polyps have been found over time?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* clear all polyps then frequent colonoscopy / keep the usual polyp interval / gene testing when another syndrome fits / surgery when polyps cannot be cleared
- *It depends on:* lifetime number of serrated polyps, size and location, polyps near the rectum only, adenoma count, family history, expert pathology review
- *AI:* ● recommends. Today: early research
- *Guidance to check:* US Multi-Society Task Force: serrated polyposis
- *Documents:* [Serrated Polyposis Syndrome: A Review and Consensus Statement by the US Multi-Society Task…](https://doi.org/10.14309/ajg.0000000000004081) (2026)
- <sub>`gastro-143`, checked by an AI acting as a specialist</sub>

**Remove a large flat colon polyp piecemeal, en bloc or by surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Refer to an expert center for piecemeal endoscopic resection / En bloc submucosal dissection / Surgical resection / Leave it when life expectancy is short
- *It depends on:* Size, surface pattern, signs of deep invasion, location, prior attempts, surgical fitness and life expectancy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* US Multi-Society Task Force: endoscopic removal of colorectal lesions; AGA: polyp removal techniques
- *Documents:* [AGA Clinical Practice Update on Appropriate and Tailored Polypectomy: Expert Review](https://doi.org/10.1016/j.cgh.2023.10.012) (2024)
- <sub>`gastro-013`, checked by an AI acting as a specialist</sub>

**Remove again by scope, refer or operate when polyp tissue returns at the scar?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* repeat endoscopic removal / refer to an expert endoscopy center / full-thickness removal / bowel surgery
- *It depends on:* size of regrowth, scarring, biopsy result, number of past attempts, location, surgical fitness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AGA: polyp removal techniques; US Multi-Society Task Force: endoscopic removal of colorectal lesions
- *Documents:* [AGA Clinical Practice Update on Appropriate and Tailored Polypectomy: Expert Review](https://doi.org/10.1016/j.cgh.2023.10.012) (2024)
- <sub>`gastro-144`, checked by an AI acting as a specialist</sub>

**Remove or leave a tiny growth flagged by computer detection?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* cold snare removal and pathology / photograph and leave a clearly harmless rectal growth / leave a false alert
- *It depends on:* size, surface pattern, rectal or higher location, confidence of optical diagnosis, bleeding risk, past polyps
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AGA: artificial intelligence for colon polyps; AGA: polyp removal techniques
- *Documents:* [AGA Clinical Practice Update on the Role of Artificial Intelligence in Colon Polyp Diagnosis…](https://doi.org/10.1053/j.gastro.2023.07.010) (2023)
- <sub>`gastro-145`, checked by an AI acting as a specialist</sub>

**When should the next colonoscopy be after polyp removal?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Within 6 months / 1 year / 3 to 5 years / 7 to 10 years
- *It depends on:* Number and size of polyps, histology, complete or piecemeal removal, bowel prep quality, family history, age
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* US Multi-Society Task Force: surveillance after polypectomy
- *Documents:* [AGA Clinical Practice Update on Risk Stratification for Colorectal Cancer Screening and…](https://doi.org/10.1053/j.gastro.2023.06.033) (2023)
- <sub>`gastro-014`, checked by an AI acting as a specialist</sub>

**Who tells the patient the polyp result and sets the recall date?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Endoscopist calls the patient / Nurse sends a letter with the recall date / Clinic visit for cancer or an unclear result
- *It depends on:* pathology result, number and size of polyps, bowel preparation quality, cancer found or not, family doctor named, portal use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* US Multi-Society Task Force: surveillance after polyp removal; ASGE: endoscopy quality indicators
- <sub>`gastro-335`, draft</sub>

</details>

<details>
<summary><b>Colorectal cancer screening</b> (4)</summary>

**Refer for genetic testing for hereditary colorectal cancer?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Genetics referral with multigene panel test / Tumor testing first / No testing
- *It depends on:* Age at diagnosis, family history of colorectal and endometrial cancer, polyp count, tumor mismatch repair result, PREMM5 score
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* US Multi-Society Task Force: Lynch syndrome; ACG: hereditary GI cancer syndromes
- *Documents:* [ACG Clinical Guideline: Diagnosis and Management of Adenomatous Colorectal Polyposis Syndromes](https://doi.org/10.14309/ajg.0000000000004105) (2026)
- <sub>`gastro-055`, checked by an AI acting as a specialist</sub>

**Start colonoscopy screening early in an adult with cystic fibrosis?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* colonoscopy at the early cystic fibrosis age / start sooner after transplant / stool test when colonoscopy is refused or unsafe / defer
- *It depends on:* age, organ transplant, bowel symptoms, past polyps, bowel cleansing needs, lung health and life expectancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Cystic Fibrosis Foundation: colorectal cancer screening
- <sub>`gastro-146`, checked by an AI acting as a specialist</sub>

**Stop screening or polyp surveillance colonoscopy in an older adult?**

- *When:* Prevent and screen · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Continue / Stop / Switch to stool test for screening only / Shared decision visit
- *It depends on:* Age, life expectancy, prior screening results, highest-risk polyp found, frailty, patient values
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* USPSTF: colorectal cancer screening; AGA: colorectal cancer risk groups
- *Documents:* [AGA Clinical Practice Update on Risk Stratification for Colorectal Cancer Screening and…](https://doi.org/10.1053/j.gastro.2023.06.033) (2023)
- <sub>`gastro-015`, checked by an AI acting as a specialist</sub>

**Repeat or look elsewhere when colonoscopy is normal after a positive stool test?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* return to routine interval / early repeat when the exam was poor / upper endoscopy for iron lack or symptoms
- *It depends on:* bowel preparation quality, colon fully seen, type of stool test, iron deficiency, upper gut symptoms, family history
- *AI:* ● recommends. Today: early research
- *Guidance to check:* US Multi-Society Task Force: colorectal cancer screening
- *Documents:* [Negative Colonoscopy After Positive Multitarget Stool DNA: Subsequent Aerodigestive Cancer…](https://doi.org/10.14309/ctg.0000000000001081) (2026)
- <sub>`gastro-147`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Crohn's disease</b> (15)</summary>

**Treat new ulcers in the last small bowel loop as Crohn's disease, or rule out look-alikes first?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Treat as Crohn's disease / Stop anti-inflammatory pills and repeat the scope / Send tissue and chest imaging for tuberculosis before any steroid
- *It depends on:* Anti-inflammatory pill use, tuberculosis exposure and test result, granulomas or caseation on biopsy, ulcer pattern and length on scan, symptom duration, perianal disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACG: Crohn's disease
- *Documents:* [ACG Clinical Guideline: Management of Crohn's Disease in Adults](https://doi.org/10.14309/ajg.0000000000003465) (2025)
- <sub>`gastro-149`, checked by an AI acting as a specialist</sub>

**Start IV steroids or call the surgeon first for acute bowel obstruction in Crohn's disease?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Bowel rest, tube drainage and IV steroids with surgical review / Bowel rest and drainage without steroids / Urgent surgery
- *It depends on:* Signs of strangulation or perforation, active inflammation on CT, abscess on CT, widened bowel above the narrowing, C-reactive protein, earlier resections
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AGA: hospital care of inflammatory bowel disease
- *Documents:* [AGA Clinical Practice Update on Inpatient Management of Adults With Inflammatory Bowel…](https://doi.org/10.1053/j.gastro.2025.08.039) (2026)
- <sub>`gastro-148`, checked by an AI acting as a specialist</sub>

**Drain, give antibiotics alone or operate for an abscess in Crohn's disease?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Needle drainage plus antibiotics / Antibiotics alone with early repeat scan / Urgent surgery plus antibiotics
- *It depends on:* Abscess size and safe needle route, signs of sepsis, free perforation, narrowing or fistula nearby, steroid or biologic use, nutrition
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AGA: hospital care of inflammatory bowel disease; ACG: Crohn's disease
- *Documents:* [AGA Clinical Practice Update on Inpatient Management of Adults With Inflammatory Bowel…](https://doi.org/10.1053/j.gastro.2025.08.039) (2026)
- <sub>`gastro-150`, checked by an AI acting as a specialist</sub>

**Intensify drugs, balloon dilate or operate for a symptomatic Crohn's narrowing?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Start or optimize an advanced drug / Balloon dilation by scope plus drug treatment / Refer for resection or widening surgery
- *It depends on:* Inflammation in the wall on scan, length of narrowing, widened bowel above it, reach by scope, abscess or fistula next to it, earlier dilation or surgery
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACG: Crohn's disease; ASGE: endoscopy in inflammatory bowel disease
- *Documents:* [A global consensus on the definitions, diagnosis and management of fibrostenosing small bowel…](https://doi.org/10.1038/s41575-024-00935-y) (2024)
- <sub>`gastro-151`, checked by an AI acting as a specialist</sub>

**Start an advanced therapy early rather than steroids alone in new Crohn's disease?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Early anti-TNF with or without immunomodulator / Anti-interleukin-23 or other biologic / Steroid course with close review / Early ileocecal resection for limited disease
- *It depends on:* Age at onset, disease extent, perianal or penetrating disease, deep ulcers, smoking, infection and cancer history
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACG: Crohn's disease; AGA: moderate to severe Crohn's disease
- *Documents:* [ACG Clinical Guideline: Management of Crohn's Disease in Adults](https://doi.org/10.14309/ajg.0000000000003465) (2025); [AGA Living Clinical Practice Guideline on the Pharmacologic Management of Moderate-to-Severe…](https://doi.org/10.1053/j.gastro.2025.09.038) (2025)
- <sub>`gastro-016`, checked by an AI acting as a specialist</sub>

**Treat mild Crohn's disease limited to a short segment, or watch it closely?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Short ileal-release budesonide course then reassess / No drug with planned calprotectin and repeat scope / Crohn's exclusion diet with dietitian review / Advanced drug because of high-risk features
- *It depends on:* Ulcer depth on scope, age at diagnosis, length and site of disease, perianal disease or narrowing, calprotectin and C-reactive protein, patient preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACG: Crohn's disease; AGA: diet in inflammatory bowel disease
- *Documents:* [AGA Clinical Practice Update on Diet and Nutritional Therapies in Patients With Inflammatory…](https://doi.org/10.1053/j.gastro.2023.11.303) (2024)
- <sub>`gastro-152`, checked by an AI acting as a specialist</sub>

**Use exclusive liquid nutrition instead of steroids to induce remission in a child with Crohn's?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Exclusive liquid nutrition / Partial liquid nutrition with the Crohn's exclusion diet / Steroids / Early anti-TNF
- *It depends on:* Growth and puberty stage, disease location, perianal disease, ability to tolerate formula, severity, deep ulcers
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NASPGHAN: pediatric Crohn's disease; AGA: diet in inflammatory bowel disease
- *Documents:* [AGA Clinical Practice Update on Diet and Nutritional Therapies in Patients With Inflammatory…](https://doi.org/10.1053/j.gastro.2023.11.303) (2024)
- <sub>`gastro-017`, checked by an AI acting as a specialist</sub>

**Which advanced drug first for moderate to severe Crohn's disease in this adult?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Infliximab or adalimumab / Risankizumab, guselkumab or mirikizumab / Ustekinumab or vedolizumab / Upadacitinib when an anti-TNF failed or is unsuitable
- *It depends on:* Fistula or perianal disease, earlier advanced drugs, infection and cancer history, heart failure or nerve disease, joint or skin disease, pregnancy plans
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGA: moderate to severe Crohn's disease; FDA: upadacitinib label
- *Documents:* [AGA Living Clinical Practice Guideline on the Pharmacologic Management of Moderate-to-Severe…](https://doi.org/10.1053/j.gastro.2025.09.038) (2025)
- <sub>`gastro-153`, checked by an AI acting as a specialist</sub>

**Which treatment once a complex perianal Crohn's fistula is drained?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Infliximab with antibiotics and a seton / Another advanced drug with a seton / Surgical closure once the rectum is healed / Diverting stoma for uncontrolled disease
- *It depends on:* Undrained pus on pelvic MRI, seton in place, rectal inflammation, earlier anti-TNF and drug level, bowel control, wish to avoid a stoma
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AGA: moderate to severe Crohn's disease; ACG: Crohn's disease
- *Documents:* [AGA Clinical Practice Update on Inpatient Management of Adults With Inflammatory Bowel…](https://doi.org/10.1053/j.gastro.2025.08.039) (2026); [AGA Clinical Practice Guidelines on the Medical Management of Moderate to Severe Luminal and…](https://doi.org/10.1053/j.gastro.2021.04.022) (2021)
- <sub>`gastro-154`, checked by an AI acting as a specialist</sub>

**Add a thiopurine or methotrexate when starting infliximab for Crohn's disease, or use it alone?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Infliximab plus thiopurine / Infliximab plus methotrexate / Infliximab alone with drug level checks
- *It depends on:* Antibodies to an earlier anti-TNF, age and sex, Epstein-Barr virus status, thiopurine enzyme gene result, pregnancy plans, past thiopurine use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGA: moderate to severe Crohn's disease
- *Documents:* [AGA Living Clinical Practice Guideline on the Pharmacologic Management of Moderate-to-Severe…](https://doi.org/10.1053/j.gastro.2025.09.038) (2025)
- <sub>`gastro-155`, checked by an AI acting as a specialist</sub>

**Change treatment for ulcers still seen on scope when a Crohn's patient feels well?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Raise the dose or optimize by drug level / Switch drug class / Continue and repeat calprotectin and scope
- *It depends on:* Ulcer size and extent, calprotectin and C-reactive protein, drug level and antibodies, months on current drug, healing on scan, options left
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGA: biomarkers in Crohn's disease; ACG: Crohn's disease
- *Documents:* [Updated treatment targets in inflammatory bowel disease (STRIDE-III): an initiative of the…](https://doi.org/10.1016/s2468-1253%2826%2900292-x) (2026); [AGA Clinical Practice Guideline on the Role of Biomarkers for the Management of Crohn's Disease](https://doi.org/10.1053/j.gastro.2023.09.029) (2023)
- <sub>`gastro-156`, checked by an AI acting as a specialist</sub>

**Step up treatment for slow growth in a child with Crohn's disease who has few symptoms?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Start or optimize an anti-TNF or ustekinumab / Liquid nutrition course with dietitian / Repeat scope and scan before changing drugs / Refer to endocrinology when inflammation is controlled
- *It depends on:* Growth speed over time, puberty stage, bone age, calprotectin and scope findings, steroid exposure, food intake
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NASPGHAN: pediatric Crohn's disease; FDA: ustekinumab label
- *Documents:* [Updated treatment targets in inflammatory bowel disease (STRIDE-III): an initiative of the…](https://doi.org/10.1016/s2468-1253%2826%2900292-x) (2026); [FDA Approves Stelara for Pediatric Ulcerative Colitis](https://www.fda.gov/drugs/news-events-human-drugs/fda-approves-stelara-pediatric-ulcerative-colitis) (2026)
- <sub>`gastro-157`, checked by an AI acting as a specialist</sub>

**Stop the anti-TNF, stop the thiopurine or keep both in long steroid-free Crohn's remission?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Keep both / Stop the thiopurine only / Stop the anti-TNF with close calprotectin checks
- *It depends on:* Healing on scope and scan, calprotectin, years in remission, earlier surgery or fistula, age and lymphoma risk, drug levels
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACG: Crohn's disease; AGA: moderate to severe Crohn's disease
- *Documents:* [ACG Clinical Guideline: Management of Crohn's Disease in Adults](https://doi.org/10.14309/ajg.0000000000003465) (2025); [AGA Living Clinical Practice Guideline on the Pharmacologic Management of Moderate-to-Severe…](https://doi.org/10.1053/j.gastro.2025.09.038) (2025)
- <sub>`gastro-158`, checked by an AI acting as a specialist</sub>

**Try another class, combine two advanced drugs or operate after two classes fail in Crohn's disease?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Switch to an unused class / Combine two advanced drugs at an expert center / Resect limited disease then prevent return / Enter a clinical trial
- *It depends on:* Active inflammation proven, reason each drug failed, drug levels, short removable segment, infection risk, trial access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AGA: moderate to severe Crohn's disease; ACG: Crohn's disease
- *Documents:* [AGA Living Clinical Practice Guideline on the Pharmacologic Management of Moderate-to-Severe…](https://doi.org/10.1053/j.gastro.2025.09.038) (2025)
- <sub>`gastro-159`, checked by an AI acting as a specialist</sub>

**Start a biologic after Crohn's bowel resection or wait for colonoscopy at 6 to 12 months?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start anti-TNF or vedolizumab early / Colonoscopy at 6 to 12 months then decide / Observe
- *It depends on:* Smoking, penetrating disease, prior resections, residual disease, prior biologic failure, perianal disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACG: Crohn's disease; AGA: postoperative Crohn's disease
- *Documents:* [ACG Clinical Guideline: Management of Crohn's Disease in Adults](https://doi.org/10.14309/ajg.0000000000003465) (2025); [AGA Clinical Practice Guideline on the Role of Biomarkers for the Management of Crohn's Disease](https://doi.org/10.1053/j.gastro.2023.09.029) (2023)
- <sub>`gastro-056`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Decompensated cirrhosis</b> (2)</summary>

**Add palliative care now for decompensated cirrhosis, even while transplant is being considered?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Add palliative care alongside liver care / Liver team leads the goals talk and symptom care / Hospice referral when transplant is ruled out and wanted care is comfort
- *It depends on:* symptoms such as pain, itch or cramps, hospital stays this year, MELD score, transplant status, caregiver strain, patient goals
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AASLD: palliative care in decompensated cirrhosis
- *Documents:* [AASLD Practice Guidance: Palliative care and symptom-based management in decompensated…](https://doi.org/10.1002/hep.32378) (2022)
- <sub>`gastro-326`, draft</sub>

**Which follow-up before a patient leaves hospital after decompensated cirrhosis?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Clinic visit and blood tests within a week / Nurse calls plus a booked day-unit tap / Home nursing or a care facility / Stay until safe follow-up is arranged
- *It depends on:* cause of admission, creatinine and sodium trend, confusion and caregiver support, need for repeat taps, new water pill or lactulose dose, travel and phone access
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AASLD: ascites and hepatorenal syndrome; ACG: hepatic encephalopathy
- <sub>`gastro-329`, draft</sub>

</details>

<details>
<summary><b>Diverticulitis</b> (1)</summary>

**Give antibiotics or treat without them for mild acute diverticulitis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* No antibiotic with review in days / Oral antibiotic at home / Admit for IV antibiotic and repeat imaging
- *It depends on:* abscess or perforation on CT, fever and white cell count, immune suppression, frailty and other illness, ability to drink and return, pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGA: acute diverticulitis; ACP: acute left-sided diverticulitis
- *Documents:* [The American Society of Colon and Rectal Surgeons Clinical Practice Guidelines for the…](https://doi.org/10.1097/dcr.0000000000004382) (2026); [Diagnosis and Management of Acute Left-Sided Colonic Diverticulitis: A Clinical Guideline From…](https://doi.org/10.7326/m21-2710) (2022)
- *Also faced in:* [General surgery and trauma](general-surgery-and-trauma.md)
- <sub>`gastro-160`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Dyspepsia</b> (2)</summary>

**Test for H. pylori or go straight to endoscopy for new upper abdominal pain?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Noninvasive H. pylori test and treat / Endoscopy / Trial of acid suppression
- *It depends on:* Age, alarm features, family history of gastric cancer, NSAID use, country of birth
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACG: dyspepsia; CAG: dyspepsia
- *Documents:* [ACG and CAG Clinical Guideline: Management of Dyspepsia](https://doi.org/10.1038/ajg.2017.154) (2017)
- <sub>`gastro-018`, checked by an AI acting as a specialist</sub>

**Which treatment next for functional dyspepsia when an acid drug has not helped?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* low-dose tricyclic / prokinetic drug / psychological therapy / stop drugs and use diet and reassurance
- *It depends on:* pain or fullness as main symptom, H. pylori result, anxiety or depression, QT interval, age and other drugs, constipation
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACG: dyspepsia; CAG: dyspepsia
- *Documents:* [ACG and CAG Clinical Guideline: Management of Dyspepsia](https://doi.org/10.1038/ajg.2017.154) (2017)
- <sub>`gastro-161`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Emergency endoscopy list</b> (1)</summary>

**Which emergency goes to the endoscopy room first tonight?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Go first now / Go next after stabilizing / Wait for the morning list
- *It depends on:* bleeding and blood pressure, food stuck and drooling, infected blocked duct, airway protected or not, fasting state, staff and room free
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* Local policy
- <sub>`gastro-331`, draft</sub>

</details>

<details>
<summary><b>Endoscopy complications</b> (4)</summary>

**Call belly pain after colonoscopy a burn syndrome, trapped gas or a perforation?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* CT now / surgery now for peritonitis / bowel rest, antibiotics and observation / discharge with return advice
- *It depends on:* heat used and polyp site, hours since the procedure, fever and pulse, rigid abdomen, free air or fluid on CT, white cell count
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASGE: adverse events of colonoscopy
- *Documents:* [AGA Clinical Practice Update on Endoscopic Management of Perforations in Gastrointestinal…](https://doi.org/10.1016/j.cgh.2021.06.045) (2021)
- <sub>`gastro-162`, checked by an AI acting as a specialist</sub>

**Close a hole noticed during endoscopy through the scope, or stop and call surgery?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* endoscopic closure with antibiotics and surgical review / surgery now / stent when closure is not possible
- *It depends on:* seen at once or later, size and site, blood pressure, belly signs, bowel cleanliness, skill and devices on hand
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AGA: endoscopic perforation
- *Documents:* [AGA Clinical Practice Update on Endoscopic Management of Perforations in Gastrointestinal…](https://doi.org/10.1016/j.cgh.2021.06.045) (2021)
- <sub>`gastro-163`, checked by an AI acting as a specialist</sub>

**Repeat colonoscopy or watch when bleeding starts days after polyp removal?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* admit and watch / repeat colonoscopy with clip or heat / CT angiography and embolization if unstable / home with return advice if stopped
- *It depends on:* blood pressure and pulse, still bleeding now, polyp size and removal method, blood thinner use, hemoglobin fall, days since the procedure
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASGE: adverse events of colonoscopy; ACG: lower GI bleeding
- *Documents:* [Management of Patients With Acute Lower Gastrointestinal Bleeding: An Updated ACG Guideline](https://doi.org/10.14309/ajg.0000000000002130) (2023)
- <sub>`gastro-164`, checked by an AI acting as a specialist</sub>

**Repeat the endoscopy, embolize or watch when bleeding follows a bile duct sphincter cut?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* support and watch / repeat endoscopy with injection, heat or clip / covered metal stent / catheter embolization
- *It depends on:* blood pressure and transfusions, hours since ERCP, blood thinner and clotting, cholangitis or blocked duct, earlier hemostasis, bypass anatomy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASGE: adverse events of ERCP
- <sub>`gastro-165`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Endoscopy planning</b> (10)</summary>

**Do this endoscopy in an outpatient center, or in a hospital?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Outpatient center / Hospital outpatient unit / Hospital with an anesthesia team
- *It depends on:* sleep apnea and body size, heart or lung disease, past sedation trouble, large polyp expected, blood thinner, home support
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASGE: sedation and anesthesia in endoscopy; ASA: ambulatory care
- <sub>`gastro-336`, draft</sub>

**Which patients get the limited anesthesia-supported endoscopy slots?**

- *When:* Choose treatment · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Anesthesia slot / Nurse-given sedation slot / No sedation or light sedation by choice
- *It depends on:* sleep apnea, opioid or sedative use, past failed sedation, length of the procedure, aspiration risk, heart or lung disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASGE: sedation and anesthesia in endoscopy
- <sub>`gastro-337`, draft</sub>

**Go ahead with sedated endoscopy when the patient has eaten or drunk too late?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Delay some hours today / Rebook / Go ahead with a protected airway
- *It depends on:* what was taken and when, urgency, slow stomach emptying, GLP-1 drug use, sedation depth, room time later today
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ASA: preoperative fasting; ASGE: sedation and anesthesia in endoscopy
- <sub>`gastro-338`, draft</sub>

**Go ahead when a patient arrives for sedated endoscopy without an escort home?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Do it without sedation / Wait for an escort or arranged medical ride / Rebook
- *It depends on:* sedation planned, who can be called, urgency, distance and transport, living alone, unit observation space
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* ASGE: sedation and anesthesia in endoscopy; Joint Commission: discharge after sedation
- <sub>`gastro-339`, draft</sub>

**Go ahead, change the test or postpone when a patient is high risk for sedation?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* anesthesia team with airway plan / unsedated or thin-scope exam / imaging or stool test instead / postpone and treat the risk
- *It depends on:* urgency of the endoscopy, heart and lung reserve, airway and sleep apnea, recent food or GLP-1 drug, frailty, likely effect on care
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASGE: sedation and anesthesia in endoscopy
- <sub>`gastro-166`, checked by an AI acting as a specialist</sub>

**Standard or intensified bowel preparation before this colonoscopy?**

- *When:* Dose and deliver · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Low-volume split-dose prep / Extended or higher-volume prep / Same-day prep for an afternoon slot / Add low-residue diet and navigator calls
- *It depends on:* Prior poor prep, constipation, opioid or GLP-1 drug use, diabetes, kidney or heart disease, appointment time
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* US Multi-Society Task Force: bowel preparation
- *Documents:* [Optimizing Bowel Preparation Quality for Colonoscopy: Consensus Recommendations by the US…](https://doi.org/10.14309/ajg.0000000000003287) (2025)
- <sub>`gastro-020`, checked by an AI acting as a specialist</sub>

**Stop or continue a blood thinner before endoscopy with possible polyp removal?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue / Hold without bridging / Hold with bridging / Defer elective procedure
- *It depends on:* Drug and last dose, procedure bleeding risk, valve or recent stent, stroke risk, kidney function
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACG: antithrombotics in GI bleeding and endoscopy; ASGE: antithrombotics in endoscopy
- *Documents:* [American College of Gastroenterology-Canadian Association of Gastroenterology Clinical…](https://doi.org/10.1093/jcag/gwac010) (2022)
- <sub>`gastro-019`, checked by an AI acting as a specialist</sub>

**Stop the second antiplatelet drug or postpone endoscopy after a recent coronary stent?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* postpone a non-urgent procedure / hold the second drug and keep aspirin / go ahead on both drugs / diagnostic exam now and remove polyps later
- *It depends on:* weeks since the stent, stent reason and site, bleeding risk of the procedure, urgency, blood thinner use, cardiologist advice
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACG: antithrombotics in GI bleeding and endoscopy; CAG: antithrombotics in GI bleeding and endoscopy
- *Documents:* [American College of Gastroenterology-Canadian Association of Gastroenterology Clinical…](https://doi.org/10.1093/jcag/gwac010) (2022)
- <sub>`gastro-167`, checked by an AI acting as a specialist</sub>

**Continue, clean more or rebook when bowel preparation is poor on the day?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* wash and continue / more preparation and scope the same or next day / rebook with a changed preparation / switch to another test
- *It depends on:* area that can be seen, reason for the exam, time of last dose, positive stool test, constipation or opioid use, travel and support
- *AI:* ● recommends. Today: early research
- *Guidance to check:* US Multi-Society Task Force: bowel preparation
- *Documents:* [Optimizing Bowel Preparation Quality for Colonoscopy: Consensus Recommendations by the US…](https://doi.org/10.14309/ajg.0000000000003287) (2025)
- <sub>`gastro-168`, checked by an AI acting as a specialist</sub>

**Stop the colonoscopy when a lightly sedated patient asks to stop?**

- *When:* Monitor · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Stop and withdraw now / Pause and relieve pain and ask again / Finish only the urgent safety step and then stop
- *It depends on:* how clearly the patient asks, sedation depth, wishes agreed beforehand, pain cause, step in progress, safe exit point
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ASGE: informed consent for endoscopy
- <sub>`gastro-343`, draft</sub>

</details>

<details>
<summary><b>Endoscopy waiting list</b> (3)</summary>

**Who should be moved up the colonoscopy waiting list this week?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Move to the next two weeks / Keep the booked date / Ask a clinician to review the referral
- *It depends on:* positive stool test and date, bleeding, low iron, weight loss, family risk, days waiting
- *AI:* ● recommends. Today: early research
- *Guidance to check:* US Multi-Society Task Force: colorectal cancer screening follow-up; Local policy
- <sub>`gastro-332`, draft</sub>

**Who should be offered an endoscopy slot cancelled at short notice?**

- *When:* Hand over and follow up · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Offer to the most urgent ready patient / Offer a test needing no bowel preparation / Hold the slot for an inpatient
- *It depends on:* urgency, bowel preparation possible in time, blood thinner plan, escort available, distance, sedation type
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy
- <sub>`gastro-333`, draft</sub>

**Chase, rebook or close a surveillance colonoscopy the patient did not attend?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Call and rebook now / Send a letter and alert the family doctor / Ask a clinician whether it is still needed
- *It depends on:* reason for the test, last findings, years overdue, age and health, contact attempts, reason for missing
- *AI:* ● recommends. Today: early research
- *Guidance to check:* US Multi-Society Task Force: surveillance after polyp removal
- <sub>`gastro-334`, draft</sub>

</details>

<details>
<summary><b>Eosinophilic esophagitis</b> (5)</summary>

**Take biopsies when the esophagus looks normal in a patient with food sticking?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* biopsies at several levels now / no biopsies when another cause is clear / stop the acid drug and scope again with biopsies
- *It depends on:* past food impaction, asthma or other allergy, age, acid drug or steroid use now, other cause seen, clotting risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACG: eosinophilic esophagitis; ASGE: eosinophilic esophagitis
- *Documents:* [ACG Clinical Guideline: Diagnosis and Management of Eosinophilic Esophagitis](https://doi.org/10.14309/ajg.0000000000003194) (2025); [American Society for Gastrointestinal Endoscopy consensus recommendations on the endoscopic…](https://doi.org/10.1016/j.gie.2025.10.032) (2026)
- <sub>`gastro-169`, checked by an AI acting as a specialist</sub>

**Move to dupilumab or try another step when swallowed steroids fail in eosinophilic esophagitis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* correct technique or change steroid form / dupilumab / elimination diet / dilation plus a new anti-inflammatory treatment
- *It depends on:* how the steroid is taken, current biopsy count, narrowing on endoscopy, asthma or eczema, age and weight, coverage
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACG: eosinophilic esophagitis; FDA: dupilumab label
- *Documents:* [ACG Clinical Guideline: Diagnosis and Management of Eosinophilic Esophagitis](https://doi.org/10.14309/ajg.0000000000003194) (2025); [Vonoprazan Meets Primary Endpoint in Phase 2 Eosinophilic Esophagitis Trial](https://www.hcplive.com/view/vonoprazan-meets-primary-endpoint-in-phase-2-eosinophilic-esophagitis-trial) (2026)
- <sub>`gastro-170`, checked by an AI acting as a specialist</sub>

**Which treatment for eosinophilic esophagitis, and does a narrowing need stretching as well?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Proton pump inhibitor or swallowed steroid / Elimination diet / Dupilumab / Endoscopic dilation plus anti-inflammatory treatment
- *It depends on:* stricture or narrow esophagus on endoscopy, prior treatment response, age and weight, asthma or eczema, ability to follow a diet, growth in a child
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACG: eosinophilic esophagitis; FDA: dupilumab label
- *Documents:* [ACG Clinical Guideline: Diagnosis and Management of Eosinophilic Esophagitis](https://doi.org/10.14309/ajg.0000000000003194) (2025)
- *Also faced in:* [Allergy and immunology](allergy-and-immunology.md)
- <sub>`gastro-021`, checked by an AI acting as a specialist</sub>

**Continue, lower or stop treatment once eosinophilic esophagitis has healed?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* continue the same treatment / lower to the least that keeps healing / switch treatment for side effects / stop with a planned recheck
- *It depends on:* latest biopsies, earlier relapse off treatment, narrowing, yeast infection or low cortisol, growth in a child, patient preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACG: eosinophilic esophagitis
- *Documents:* [ACG Clinical Guideline: Diagnosis and Management of Eosinophilic Esophagitis](https://doi.org/10.14309/ajg.0000000000003194) (2025)
- <sub>`gastro-171`, checked by an AI acting as a specialist</sub>

**Repeat endoscopy to check healing when eosinophilic esophagitis symptoms are gone?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* endoscopy with biopsies / less invasive cell or office test where available / follow symptoms only
- *It depends on:* time since treatment change, earlier narrowing, foods still avoided or chewed long, child or adult, earlier mismatch of symptoms and biopsies
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACG: eosinophilic esophagitis; ASGE: eosinophilic esophagitis
- *Documents:* [ACG Clinical Guideline: Diagnosis and Management of Eosinophilic Esophagitis](https://doi.org/10.14309/ajg.0000000000003194) (2025); [American Society for Gastrointestinal Endoscopy consensus recommendations on the endoscopic…](https://doi.org/10.1016/j.gie.2025.10.032) (2026)
- <sub>`gastro-172`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Fatty liver disease</b> (6)</summary>

**Biopsy the liver or rely on blood and stiffness tests before drug treatment for fatty liver inflammation?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Treat on noninvasive tests / Add a second noninvasive test / Liver biopsy
- *It depends on:* liver stiffness, blood fibrosis score, agreement between tests, platelet count, other liver disease suspected, active alcohol use
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AASLD: metabolic liver disease; AGA: role of liver biopsy
- *Documents:* [Semaglutide therapy for metabolic dysfunction-associated steatohepatitis: November 2025…](https://doi.org/10.1097/hep.0000000000001608) (2026); [AASLD Practice Guidance on the clinical assessment and management of nonalcoholic fatty liver…](https://doi.org/10.1097/hep.0000000000000323) (2023); [AGA Clinical Practice Update on the Role of Noninvasive Biomarkers in the Evaluation and…](https://doi.org/10.1053/j.gastro.2023.06.013) (2023)
- <sub>`gastro-173`, checked by an AI acting as a specialist</sub>

**Order an alcohol blood marker when drinking history and fatty liver tests do not fit?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Questionnaire alone / Add a blood or urine alcohol marker with consent / Ask again and involve family
- *It depends on:* reported drinks per week, enzyme ratio, red cell size, planned drug or surgery, patient consent, past alcohol disorder
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGA: metabolic and alcohol-associated liver disease
- *Documents:* [AGA Clinical Practice Update on the Evaluation and Management of Metabolic Dysfunction- and…](https://doi.org/10.1016/j.cgh.2026.07.027) (2026)
- <sub>`gastro-174`, checked by an AI acting as a specialist</sub>

**Refer to hepatology after a raised FIB-4 score in fatty liver disease?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Repeat FIB-4 in 1 to 3 years / Elastography or blood fibrosis test / Refer to hepatology
- *It depends on:* FIB-4 value, age, liver stiffness, diabetes, platelet count, alcohol intake
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AASLD: metabolic liver disease; AGA: fatty liver clinical care pathway
- *Documents:* [AASLD Practice Guidance on the clinical assessment and management of nonalcoholic fatty liver…](https://doi.org/10.1097/hep.0000000000000323) (2023); [AGA Clinical Practice Update on the Role of Noninvasive Biomarkers in the Evaluation and…](https://doi.org/10.1053/j.gastro.2023.06.013) (2023)
- <sub>`gastro-022`, checked by an AI acting as a specialist</sub>

**Offer weight-loss surgery to a patient with obesity and cirrhosis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Weight-loss drug first / Surgery at a center with liver expertise / Surgery at or after transplant / No surgery
- *It depends on:* decompensation, varices or high portal pressure, BMI and diabetes, alcohol intake, transplant candidacy, center experience
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACG: surgery in patients with cirrhosis; AASLD: metabolic liver disease
- *Documents:* [ACG Clinical Guideline: Perioperative Risk Assessment and Management in Patients With Cirrhosis](https://doi.org/10.14309/ajg.0000000000003616) (2025); [AASLD Practice Guidance on the clinical assessment and management of nonalcoholic fatty liver…](https://doi.org/10.1097/hep.0000000000000323) (2023)
- <sub>`gastro-175`, checked by an AI acting as a specialist</sub>

**Start resmetirom or semaglutide for fatty liver inflammation with scarring?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Resmetirom / Semaglutide / Lifestyle and metabolic care only / Trial referral
- *It depends on:* Fibrosis stage, cirrhosis excluded, diabetes and weight, alcohol intake, gallbladder disease or pancreatitis, statin use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: resmetirom and semaglutide labeling; AASLD: metabolic liver disease
- *Documents:* [Semaglutide therapy for metabolic dysfunction-associated steatohepatitis: November 2025…](https://doi.org/10.1097/hep.0000000000001608) (2026); [AGA Clinical Practice Update on the Evaluation and Management of Metabolic Dysfunction- and…](https://doi.org/10.1016/j.cgh.2026.07.027) (2026)
- <sub>`gastro-023`, checked by an AI acting as a specialist</sub>

**Continue, change or stop a fatty liver drug after a year when tests have barely improved?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue and retest / Switch drug class / Stop and focus on weight and metabolic care
- *It depends on:* change in liver enzymes and stiffness, weight change, side effects or gallstones, missed doses, new cirrhosis, alcohol intake
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AASLD: metabolic liver disease
- *Documents:* [Semaglutide therapy for metabolic dysfunction-associated steatohepatitis: November 2025…](https://doi.org/10.1097/hep.0000000000001608) (2026)
- <sub>`gastro-176`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Gut bleeding on the ward</b> (4)</summary>

**Admit this gut bleed to ICU, a step-down unit or the ward?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* ICU / Step-down unit / Ward with frequent checks
- *It depends on:* blood pressure and pulse, hemoglobin fall, ongoing bleeding, cirrhosis, age and other illness, scope timing
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACG: upper gastrointestinal and ulcer bleeding
- <sub>`gastro-344`, draft</sub>

**When can a patient eat after endoscopy for a bleeding ulcer?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Clear fluids today / Soft food today / Wait a day before eating
- *It depends on:* ulcer appearance, treatment given, chance of repeat scope, nausea, alertness after sedation, diabetes
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* ACG: upper gastrointestinal and ulcer bleeding
- <sub>`gastro-346`, draft</sub>

**How often to repeat the blood count once gut bleeding seems to have stopped?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Every six to eight hours / Once or twice a day / Only for new signs
- *It depends on:* last stool color, pulse and blood pressure, scope findings, last transfusion, heart disease, blood thinner restarted
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Local policy; Choosing Wisely: repeated blood tests in stable inpatients
- <sub>`gastro-345`, draft</sub>

**Call the endoscopist back tonight when black stools continue after ulcer treatment?**

- *When:* Monitor · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Call now / Repeat the blood count and review within two hours / Watch for expected old blood
- *It depends on:* pulse and blood pressure, hemoglobin trend, fresh blood or old, hours since endoscopy, ulcer appearance, blood thinner on board
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACG: upper gastrointestinal and ulcer bleeding
- <sub>`gastro-347`, draft</sub>

</details>

<details>
<summary><b>H. pylori infection</b> (6)</summary>

**Test for H. pylori in an adult who has no ulcer or indigestion?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* stool or breath test / endoscopy with biopsies / no test
- *It depends on:* parent or sibling with stomach cancer, infected household member, birth region, low platelets, unexplained iron deficiency, long-term aspirin or anti-inflammatory use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACG: H. pylori treatment; AGA: gastric cancer screening
- *Documents:* [ACG Clinical Guideline: Treatment of Helicobacter pylori Infection](https://doi.org/10.14309/ajg.0000000000002968) (2024); [AGA Clinical Practice Update on Screening and Surveillance in Individuals at Increased Risk…](https://doi.org/10.1053/j.gastro.2024.11.001) (2025)
- <sub>`gastro-177`, checked by an AI acting as a specialist</sub>

**Test for antibiotic resistance or treat again without it after two failed H. pylori courses?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* resistance test on stool or biopsy, then matched drugs / unused regimen without testing / check penicillin allergy first / stop treating after shared discussion
- *It depends on:* regimens already used, doses missed, penicillin allergy, stool or biopsy resistance testing available, ulcer or cancer risk, QT interval
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACG: H. pylori treatment
- *Documents:* [ACG Clinical Guideline: Treatment of Helicobacter pylori Infection](https://doi.org/10.14309/ajg.0000000000002968) (2024)
- <sub>`gastro-178`, checked by an AI acting as a specialist</sub>

**Do the H. pylori breath or stool test today when an acid drug is still being taken?**

- *When:* Choose tests · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Test today and trust only a positive / Stop the drug and rebook / Bridge with an H2 blocker or antacid and rebook
- *It depends on:* days since last acid drug, recent antibiotics, recent bleeding ulcer, symptoms if stopped, first test or cure check, travel
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* ACG: Helicobacter pylori treatment
- <sub>`gastro-365`, draft</sub>

**Treat H. pylori found by chance in a child without an ulcer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* no treatment after discussion / treat by resistance result / wait for resistance testing first
- *It depends on:* reason for the endoscopy, resistance test result, relative with stomach cancer, age, likely adherence, family preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NASPGHAN: H. pylori in children
- *Documents:* [Updated joint ESPGHAN/NASPGHAN guidelines for management of Helicobacter pylori infection in…](https://doi.org/10.1002/jpn3.12314) (2024)
- <sub>`gastro-179`, checked by an AI acting as a specialist</sub>

**Which H. pylori regimen for this adult, as a first course or after a failed course?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Optimized bismuth quadruple therapy / Rifabutin triple therapy / Vonoprazan with amoxicillin / Susceptibility-guided therapy
- *It depends on:* Previous regimens and antibiotics, penicillin allergy status, macrolide exposure, susceptibility test result, QT risk and drug interactions, adherence
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACG: H. pylori treatment
- *Documents:* [ACG Clinical Guideline: Treatment of Helicobacter pylori Infection](https://doi.org/10.14309/ajg.0000000000002968) (2024)
- <sub>`gastro-024`, checked by an AI acting as a specialist</sub>

**Which test, and when, to confirm that H. pylori is cured?**

- *When:* Monitor · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* stool antigen or breath test after a drug-free gap / biopsies at a planned endoscopy / delay the test because the acid drug cannot stop
- *It depends on:* days since antibiotics, acid drug use, safe to stop the acid drug, recent ulcer bleed, repeat endoscopy already planned
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACG: H. pylori treatment
- *Documents:* [ACG Clinical Guideline: Treatment of Helicobacter pylori Infection](https://doi.org/10.14309/ajg.0000000000002968) (2024)
- <sub>`gastro-180`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Hepatic encephalopathy</b> (7)</summary>

**Treat mild confusion from cirrhosis at home, or bring the patient in?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Adjust lactulose at home with a call within a day / Same-day clinic exam and blood tests / Emergency department or admission now
- *It depends on:* able to swallow and rouse easily, black stool or fever, fall or head injury, bowel movements per day, new sedative or opioid, reliable caregiver
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACG: hepatic encephalopathy
- <sub>`gastro-320`, draft</sub>

**Test for hidden encephalopathy in a patient with cirrhosis who seems well?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Bedside test and give lactulose if abnormal / Lactulose trial without testing / No test, ask again at each visit
- *It depends on:* falls or minor crashes, driving or safety-critical job, sleep change, caregiver report, vision and schooling, past episode
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACG: hepatic encephalopathy; ACG: preventive care in cirrhosis
- *Documents:* [ACG Clinical Guideline: Hepatic Encephalopathy](https://doi.org/10.14309/ajg.0000000000003899) (2026); [ACG Clinical Guideline: Preventive Care for Patients With Cirrhosis](https://doi.org/10.14309/ajg.0000000000004186) (2026)
- <sub>`gastro-181`, checked by an AI acting as a specialist</sub>

**Treat confusion in cirrhosis as hepatic encephalopathy or look for another cause first?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Lactulose and precipitant search / Urgent head CT / Airway protection in ICU
- *It depends on:* Prior episodes, infection or bleeding, focal signs or fall, sodium and glucose, sedative or alcohol use, response to lactulose
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACG: hepatic encephalopathy; AASLD: hepatic encephalopathy
- *Documents:* [ACG Clinical Guideline: Hepatic Encephalopathy](https://doi.org/10.14309/ajg.0000000000003899) (2026)
- <sub>`gastro-025`, checked by an AI acting as a specialist</sub>

**Which next step when confusion keeps returning after a shunt (TIPS)?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Treat triggers and optimize drugs / Narrow or close the shunt / Block a large natural shunt found on CT / Transplant evaluation
- *It depends on:* missed lactulose or rifaximin, trigger such as infection or constipation, reason the shunt was placed, shunt width and pressure, other large natural shunts on CT, MELD score, transplant candidacy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACG: hepatic encephalopathy; AASLD: portal hypertension and varices
- <sub>`gastro-328`, draft</sub>

**Give lactulose by mouth, nose tube or enema to a drowsy patient with cirrhosis?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* By mouth with supervision / By nose tube / By enema
- *It depends on:* alertness and gag, swallowing test, recent banding or varices, bowel blockage, staff available, airway plan
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* AASLD: hepatic encephalopathy
- <sub>`gastro-354`, draft</sub>

**Add rifaximin after an encephalopathy episode in a patient already taking lactulose?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Add rifaximin / Adjust lactulose and treat the trigger only / Look for a large side vein before adding drugs
- *It depends on:* bowel movements per day, missed doses, trigger such as infection or bleeding, earlier episodes, shunt present, insurance cover
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACG: preventive care in cirrhosis; ACG: hepatic encephalopathy
- *Documents:* [ACG Clinical Guideline: Hepatic Encephalopathy](https://doi.org/10.14309/ajg.0000000000003899) (2026); [ACG Clinical Guideline: Preventive Care for Patients With Cirrhosis](https://doi.org/10.14309/ajg.0000000000004186) (2026)
- <sub>`gastro-182`, checked by an AI acting as a specialist</sub>

**Raise, lower or hold the next lactulose dose from today's stool count?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Raise or repeat sooner / Keep the same / Lower or hold and replace fluid
- *It depends on:* stools in the past day, alertness, stool consistency, sodium and kidney function, belly swelling, intake
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACG: hepatic encephalopathy; AASLD: hepatic encephalopathy
- *Documents:* [ACG Clinical Guideline: Hepatic Encephalopathy](https://doi.org/10.14309/ajg.0000000000003899) (2026)
- <sub>`gastro-353`, draft</sub>

</details>

<details>
<summary><b>Hepatitis B</b> (5)</summary>

**Give antiviral prophylaxis before immune-suppressing drugs in current or past hepatitis B?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Start entecavir or tenofovir prophylaxis / Monitor DNA and enzymes every 1 to 3 months
- *It depends on:* Surface antigen, core antibody, viral DNA, drug class such as anti-CD20, steroid dose and duration, liver enzymes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGA: hepatitis B reactivation
- *Documents:* [AGA Clinical Practice Guideline on the Prevention and Treatment of Hepatitis B Virus…](https://doi.org/10.1053/j.gastro.2024.11.008) (2025)
- *Also faced in:* [Infectious disease](infectious-disease.md)
- <sub>`gastro-058`, checked by an AI acting as a specialist</sub>

**Start an antiviral tonight for a severe hepatitis B flare with jaundice?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start entecavir or tenofovir now and call a transplant center / Supportive care with labs every day / Wait for the viral DNA level
- *It depends on:* INR and bilirubin, confusion, recent antiviral or chemotherapy stop, new infection or flare, delta co-infection, distance to transplant center
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AASLD/IDSA: chronic hepatitis B; ACG: acute liver failure
- *Documents:* [AASLD ISDA Practice Guideline on treatment of chronic hepatitis B](https://doi.org/10.1097/hep.0000000000001549) (2026); [Acute Liver Failure Guidelines](https://doi.org/10.14309/ajg.0000000000002340) (2023)
- <sub>`gastro-183`, checked by an AI acting as a specialist</sub>

**Start antiviral treatment or monitor in chronic hepatitis B?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start entecavir or tenofovir / Monitor every 3 to 6 months / Assess fibrosis first
- *It depends on:* Viral DNA level, ALT, fibrosis stage, age and e-antigen status, family history of liver cancer, pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AASLD: chronic hepatitis B
- *Documents:* [AASLD ISDA Practice Guideline on treatment of chronic hepatitis B](https://doi.org/10.1097/hep.0000000000001549) (2026)
- *Also faced in:* [Infectious disease](infectious-disease.md)
- <sub>`gastro-026`, checked by an AI acting as a specialist</sub>

**Start bulevirtide for chronic hepatitis delta in a patient with hepatitis B?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Bulevirtide with hepatitis B antiviral if needed / Pegylated interferon / Hepatitis B antiviral and monitoring only / Transplant evaluation
- *It depends on:* delta virus RNA, liver enzymes, Child-Pugh class, daily injection feasible, risk of sudden stopping, HIV co-infection
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: bulevirtide label; AGA: hepatitis delta
- *Documents:* [FDA Approves First Treatment for Chronic Hepatitis Delta Virus (HDV) Infection](https://fda.gov/news-events/press-announcements/fda-approves-first-treatment-chronic-hepatitis-delta-virus-hdv-infection) (2026); [AGA Clinical Practice Update on Management of Hepatitis Delta: Commentary](https://doi.org/10.1053/j.gastro.2025.07.037) (2025)
- <sub>`gastro-184`, checked by an AI acting as a specialist</sub>

**Stop the antiviral after years of undetectable hepatitis B virus?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue long term / Stop after surface antigen loss / Planned stop with close monitoring if no cirrhosis
- *It depends on:* surface antigen lost or not, e-antigen status, cirrhosis or past liver failure, years undetectable, ability to attend checks, delta or HIV co-infection
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AASLD/IDSA: chronic hepatitis B
- *Documents:* [AASLD ISDA Practice Guideline on treatment of chronic hepatitis B](https://doi.org/10.1097/hep.0000000000001549) (2026)
- <sub>`gastro-185`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Hepatitis C</b> (6)</summary>

**Start simplified hepatitis C treatment now, or refer to a specialist?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Same-day start before all results are back / Simplified primary care treatment after baseline tests / Specialist-directed regimen / Shared decision on treating during or after pregnancy
- *It depends on:* Cirrhosis or decompensation, prior treatment, hepatitis B or HIV, drug interactions, pregnancy, risk of loss to follow-up
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AASLD/IDSA: hepatitis C; CDC: hepatitis C testing and care
- *Documents:* [Hepatitis C Guidance 2023 Update: AASLD-IDSA Recommendations for Testing, Managing, and…](https://doi.org/10.1093/cid/ciad319) (2023)
- *Also faced in:* [Infectious disease](infectious-disease.md)
- <sub>`gastro-027`, checked by an AI acting as a specialist</sub>

**Treat hepatitis C before or after transplant in decompensated cirrhosis?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Treat now without a protease inhibitor / Transplant first, then treat / Treat and re-evaluate need for transplant
- *It depends on:* MELD score, expected wait, liver cancer, eGFR, willingness to accept an infected donor liver, ascites and encephalopathy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AASLD/IDSA: hepatitis C
- *Documents:* [Hepatitis C Guidance 2023 Update: AASLD-IDSA Recommendations for Testing, Managing, and…](https://doi.org/10.1093/cid/ciad319) (2023)
- <sub>`gastro-186`, checked by an AI acting as a specialist</sub>

**Treat hepatitis C in a child from age three now, or wait until older?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Treat now / Wait with yearly checks / Refer to a pediatric liver center first
- *It depends on:* child's age and ability to swallow pills or pellets, genotype, liver scarring, drug interactions, other illness such as cancer or HIV, insurance cover
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AASLD/IDSA: hepatitis C
- *Documents:* [Hepatitis C Guidance 2023 Update: AASLD-IDSA Recommendations for Testing, Managing, and…](https://doi.org/10.1093/cid/ciad319) (2023)
- <sub>`gastro-187`, checked by an AI acting as a specialist</sub>

**Which treatment after a first hepatitis C drug course has failed?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Sofosbuvir, velpatasvir and voxilaprevir / Glecaprevir and pibrentasvir with sofosbuvir and ribavirin / Repeat the first course for new infection
- *It depends on:* earlier drugs and missed doses, relapse or new infection, genotype, cirrhosis or decompensation, eGFR, resistance test
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AASLD/IDSA: hepatitis C
- *Documents:* [Hepatitis C Guidance 2023 Update: AASLD-IDSA Recommendations for Testing, Managing, and…](https://doi.org/10.1093/cid/ciad319) (2023)
- <sub>`gastro-188`, checked by an AI acting as a specialist</sub>

**Continue, extend or restart hepatitis C tablets after missed days?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue and finish as planned / Continue and extend / Stop and refer for a new plan
- *It depends on:* days missed in a row, week of treatment, cirrhosis, virus type, past treatment, virus level now
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* AASLD-IDSA: hepatitis C guidance
- *Documents:* [Hepatitis C Guidance 2023 Update: AASLD-IDSA Recommendations for Testing, Managing, and…](https://doi.org/10.1093/cid/ciad319) (2023)
- <sub>`gastro-367`, draft</sub>

**Which people with untreated hepatitis C should be called back first?**

- *When:* Hand over and follow up · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Call this week / Message and book a treatment visit / Repeat the virus test first
- *It depends on:* scarring score, date of last virus test, pregnancy plans, drug use risk, cover in place, working contact details
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AASLD-IDSA: hepatitis C guidance; CDC: hepatitis C care cascade
- <sub>`gastro-366`, draft</sub>

</details>

<details>
<summary><b>Hepatorenal syndrome</b> (4)</summary>

**Give albumin for a day, or start a vasoconstrictor now, for kidney injury in cirrhosis with ascites?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Albumin and recheck at 24 hours / Balanced salt fluid for true volume loss / Vasoconstrictor now / Stop fluids and remove excess fluid
- *It depends on:* volume status and lung edema, creatinine rise, recent bleeding or large tap, infection, urine sediment and protein, oxygen saturation
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ADQI/ICA: kidney injury in cirrhosis; AGA: vasoactive drugs and albumin in cirrhosis
- *Documents:* [Acute kidney injury in patients with cirrhosis: Acute Disease Quality Initiative (ADQI) and…](https://doi.org/10.1016/j.jhep.2024.03.031) (2024); [AGA Clinical Practice Update on the Use of Vasoactive Drugs and Intravenous Albumin in…](https://doi.org/10.1053/j.gastro.2023.10.016) (2024)
- <sub>`gastro-189`, checked by an AI acting as a specialist</sub>

**Give terlipressin or another vasoconstrictor once hepatorenal syndrome is confirmed?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Terlipressin with albumin / Norepinephrine in ICU / Midodrine plus octreotide / No vasoconstrictor
- *It depends on:* oxygen saturation, creatinine level, heart or limb or gut ischemia, ICU bed, severity of multi-organ failure, transplant listing
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* FDA: terlipressin label; AGA: vasoactive drugs and albumin in cirrhosis
- *Documents:* [AGA Clinical Practice Update on the Use of Vasoactive Drugs and Intravenous Albumin in…](https://doi.org/10.1053/j.gastro.2023.10.016) (2024); [Acute kidney injury in patients with cirrhosis: Acute Disease Quality Initiative (ADQI) and…](https://doi.org/10.1016/j.jhep.2024.03.031) (2024); [Diagnosis, Evaluation, and Management of Ascites, Spontaneous Bacterial Peritonitis and…](https://doi.org/10.1002/hep.31884) (2021)
- <sub>`gastro-190`, checked by an AI acting as a specialist</sub>

**Offer dialysis for hepatorenal syndrome when transplant is not an option?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Time-limited dialysis trial / No dialysis, comfort-focused care / Second transplant center opinion first
- *It depends on:* MELD score, reversible trigger, chance of later transplant, blood pressure tolerance, patient goals, expected time to live
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ADQI/ICA: kidney injury in cirrhosis
- *Documents:* [Acute kidney injury in patients with cirrhosis: Acute Disease Quality Initiative (ADQI) and…](https://doi.org/10.1016/j.jhep.2024.03.031) (2024)
- <sub>`gastro-191`, checked by an AI acting as a specialist</sub>

**Continue, raise or stop terlipressin when creatinine has not fallen as hoped?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Raise the dose / Continue the same dose / Stop and plan dialysis or comfort care
- *It depends on:* creatinine change from baseline, days on treatment, oxygen saturation, chest or belly or limb pain, volume overload, transplant date
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ADQI/ICA: kidney injury in cirrhosis; FDA: terlipressin label
- *Documents:* [Acute kidney injury in patients with cirrhosis: Acute Disease Quality Initiative (ADQI) and…](https://doi.org/10.1016/j.jhep.2024.03.031) (2024)
- <sub>`gastro-192`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Immunotherapy colitis</b> (5)</summary>

**Add a biologic to prevent colitis returning when a checkpoint inhibitor is restarted?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Restart with vedolizumab or infliximab cover / Restart alone with close checks / Do not restart
- *It depends on:* Severity of first colitis, healing on scope or calprotectin, drug class to be restarted, biologic needed before, cancer response so far, other treatment options
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACG: immune checkpoint inhibitor gut and liver toxicity
- *Documents:* [ACG Clinical Guideline: Immune Checkpoint Inhibitor Gastrointestinal, Hepatic, and Pancreatic…](https://doi.org/10.14309/ajg.0000000000004258) (2027)
- <sub>`gastro-193`, checked by an AI acting as a specialist</sub>

**Scope before treating new diarrhea on a checkpoint inhibitor, or start steroids now?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Infection tests plus early sigmoidoscopy with biopsies / Start steroids and scope within days / Supportive care and calprotectin for mild symptoms / CT first for severe pain
- *It depends on:* Stools per day over usual, blood or fever, C. difficile and stool infection tests, calprotectin, single or combined immunotherapy, abdominal pain on exam
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACG: immune checkpoint inhibitor gut and liver toxicity; ASCO: immune-related adverse events
- *Documents:* [ACG Clinical Guideline: Immune Checkpoint Inhibitor Gastrointestinal, Hepatic, and Pancreatic…](https://doi.org/10.14309/ajg.0000000000004258) (2027)
- <sub>`gastro-194`, checked by an AI acting as a specialist</sub>

**Choose infliximab or vedolizumab for immunotherapy colitis that resists steroids?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Infliximab / Vedolizumab / JAK inhibitor or stool microbe transplant at an expert center after both fail / Surgery for perforation
- *It depends on:* Deep ulcers on scope, liver inflammation from the same drug, active infection, speed of decline, other organs affected, cancer type and plan
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACG: immune checkpoint inhibitor gut and liver toxicity; ASCO: immune-related adverse events
- *Documents:* [ACG Clinical Guideline: Immune Checkpoint Inhibitor Gastrointestinal, Hepatic, and Pancreatic…](https://doi.org/10.14309/ajg.0000000000004258) (2027); [Management of Immune-Related Adverse Events in Patients Treated With Immune Checkpoint…](https://doi.org/10.1200/jco.21.01440) (2021); [Society for Immunotherapy of Cancer (SITC) clinical practice guideline on immune checkpoint…](https://doi.org/10.1136/jitc-2021-002435) (2021)
- *Also faced in:* [Oncology](oncology.md)
- <sub>`gastro-195`, checked by an AI acting as a specialist</sub>

**Hold the checkpoint inhibitor and start steroids or a biologic for immunotherapy diarrhea?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Supportive care and continue / Hold drug and start steroids / Add infliximab or vedolizumab / Admit for IV steroids
- *It depends on:* Stools per day over baseline, blood in stool, endoscopic ulcers, infection tests, response to steroids at 3 days, combination immunotherapy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACG: immune checkpoint inhibitor gut and liver toxicity; ASCO: immune-related adverse events
- *Documents:* [ACG Clinical Guideline: Immune Checkpoint Inhibitor Gastrointestinal, Hepatic, and Pancreatic…](https://doi.org/10.14309/ajg.0000000000004258) (2027); [Management of Immune-Related Adverse Events in Patients Treated With Immune Checkpoint…](https://doi.org/10.1200/jco.21.01440) (2021)
- <sub>`gastro-059`, checked by an AI acting as a specialist</sub>

**Watch, start steroids or add a second drug for liver inflammation on a checkpoint inhibitor?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Hold immunotherapy and repeat tests / Start steroids / Add mycophenolate or tacrolimus / Liver biopsy for an unclear cause
- *It depends on:* Enzyme level and speed of rise, bilirubin and INR, viral hepatitis tests, new liver tumor or bile duct change on scan, other drugs, response after 3 days of steroid
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACG: immune checkpoint inhibitor gut and liver toxicity; ASCO: immune-related adverse events
- *Documents:* [ACG Clinical Guideline: Immune Checkpoint Inhibitor Gastrointestinal, Hepatic, and Pancreatic…](https://doi.org/10.14309/ajg.0000000000004258) (2027); [Management of Immune-Related Adverse Events in Patients Treated With Immune Checkpoint…](https://doi.org/10.1200/jco.21.01440) (2021)
- <sub>`gastro-196`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Inflammatory bowel disease</b> (15)</summary>

**How soon should the next cancer surveillance colonoscopy be in long-standing colitis?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* 1 year / 2 to 3 years / 5 years / Refer for resection or colectomy
- *It depends on:* Disease duration and extent, primary sclerosing cholangitis, prior dysplasia, inflammation, family history, exam quality
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGA: dysplasia surveillance in inflammatory bowel disease; ACG: ulcerative colitis
- *Documents:* [ACG Clinical Guideline Update: Ulcerative Colitis in Adults](https://doi.org/10.14309/ajg.0000000000003463) (2025)
- <sub>`gastro-029`, checked by an AI acting as a specialist</sub>

**Which patients phoning with a bowel flare should be seen first this week?**

- *When:* Triage · *Clinical task:* [beds and waiting lists](../docs/SCAFFOLDS.md#allocate)
- *Options:* Emergency department today / Flare clinic within days / Stool test first with a nurse call
- *It depends on:* stools and bleeding, fever or pulse, weight loss, recent steroid use, current drug, pregnancy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* Crohn's and Colitis Foundation: care pathways; Local policy
- <sub>`gastro-362`, draft</sub>

**Order gene and immune tests when bowel inflammation starts before age six?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Immune blood tests and gene panel or exome now / Immune blood tests first, then genes if abnormal / Treat as usual and test if the course is severe
- *It depends on:* age at onset, severe perianal disease, repeated or unusual infections, related parents or affected sibling, poor growth, response to usual drugs
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NASPGHAN: very early onset inflammatory bowel disease
- <sub>`gastro-323`, draft</sub>

**Scope first or adjust treatment on calprotectin when bowel symptoms return?**

- *When:* Diagnose · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Treat as a flare on markers alone / Scope or bowel ultrasound first / Look for a non-inflammatory cause
- *It depends on:* Severity of symptoms, calprotectin and C-reactive protein, stool infection tests, colitis or Crohn's disease, surgery in the past, time since last scope
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGA: biomarkers in Crohn's disease; AGA: biomarkers in ulcerative colitis
- *Documents:* [AGA Clinical Practice Guideline on the Role of Biomarkers for the Management of Crohn's Disease](https://doi.org/10.1053/j.gastro.2023.09.029) (2023); [AGA Clinical Practice Guideline on the Role of Biomarkers for the Management of Ulcerative…](https://doi.org/10.1053/j.gastro.2022.12.007) (2023); [AGA Clinical Practice Update on the Role of Intestinal Ultrasound in Inflammatory Bowel…](https://doi.org/10.1016/j.cgh.2024.04.039) (2024)
- <sub>`gastro-197`, checked by an AI acting as a specialist</sub>

**Keep, switch or pause the bowel drug after a new or recent cancer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Vedolizumab, ustekinumab or an anti-interleukin-23 drug / Keep or restart an anti-TNF with oncology agreement / Stop the thiopurine / Pause and watch while on chemotherapy
- *It depends on:* Cancer type and stage, time since cancer treatment, planned chemotherapy or immunotherapy, thiopurine or anti-TNF use, bowel disease activity, past melanoma or lymphoma
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGA: inflammatory bowel disease with cancer
- *Documents:* [AGA Clinical Practice Update on Management of Inflammatory Bowel Disease in Patients With…](https://doi.org/10.1016/j.cgh.2024.03.032) (2024)
- <sub>`gastro-198`, checked by an AI acting as a specialist</sub>

**Pick one drug for both bowel and joint, skin or eye disease, or treat them separately?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Anti-TNF for both / JAK inhibitor for both / Ustekinumab or anti-interleukin-23 drug when psoriasis coexists / Keep the bowel drug and add local or specialist treatment
- *It depends on:* Joint pattern and spine pain, painful red eye, skin ulcers, whether symptoms follow bowel flares, current drug, heart and clot risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACG: Crohn's disease; ACG: ulcerative colitis
- *Documents:* [ACG Clinical Guideline: Management of Crohn's Disease in Adults](https://doi.org/10.14309/ajg.0000000000003465) (2025); [ACG Clinical Guideline Update: Ulcerative Colitis in Adults](https://doi.org/10.14309/ajg.0000000000003463) (2025)
- <sub>`gastro-199`, checked by an AI acting as a specialist</sub>

**Which advanced drug in an older adult with colitis or Crohn's who has heart, clot or infection risk?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Vedolizumab / Risankizumab, guselkumab, mirikizumab or ustekinumab / Anti-TNF without a thiopurine / JAK inhibitor with clot and heart risk control
- *It depends on:* Frailty, past heart attack, stroke or clot, smoking, serious infections, heart failure, disease severity and fistula
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: tofacitinib and upadacitinib labels; ACG: ulcerative colitis
- *Documents:* [ACG Clinical Guideline Update: Ulcerative Colitis in Adults](https://doi.org/10.14309/ajg.0000000000003463) (2025); [AGA Living Clinical Practice Guideline on Pharmacological Management of Moderate-to-Severe…](https://doi.org/10.1053/j.gastro.2024.10.001) (2024)
- <sub>`gastro-200`, checked by an AI acting as a specialist</sub>

**Continue or stop a biologic or small-molecule drug before and during pregnancy?**

- *When:* Dose and deliver · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue through pregnancy / Switch before conception / Stop now with specialist review
- *It depends on:* Specific drug, disease activity, trimester, previous flare on stopping, conception plans, methotrexate or JAK inhibitor use
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AGA: inflammatory bowel disease in pregnancy
- *Documents:* [Global Consensus Statement on the Management of Pregnancy in Inflammatory Bowel Disease](https://doi.org/10.14309/ajg.0000000000003651) (2026)
- <sub>`gastro-030`, checked by an AI acting as a specialist</sub>

**Give heparin to prevent clots in a hospital patient whose colitis is bleeding?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Preventive-dose heparin / Leg compression until heavy bleeding settles / Heparin extended after discharge for high clot risk
- *It depends on:* Amount of bleeding and hemoglobin trend, blood pressure, platelet count, eGFR, past clot, planned surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGA: hospital care of inflammatory bowel disease
- *Documents:* [AGA Clinical Practice Update on Inpatient Management of Adults With Inflammatory Bowel…](https://doi.org/10.1053/j.gastro.2025.08.039) (2026)
- <sub>`gastro-201`, checked by an AI acting as a specialist</sub>

**Check anti-TNF drug levels on a schedule or only when control slips?**

- *When:* Monitor · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Check early and at set times / Check only when symptoms or markers rise / Check before lowering the dose or stopping the partner drug
- *It depends on:* Infliximab or adalimumab, disease severity, thiopurine partner, past antibodies, weight and albumin, point in treatment
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGA: therapeutic drug monitoring in inflammatory bowel disease
- <sub>`gastro-202`, checked by an AI acting as a specialist</sub>

**Keep immune-suppressing drugs going when a colitis flare tests positive for C. difficile?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Treat C. difficile and continue current drugs / Treat C. difficile and step up colitis treatment / Treat the flare alone when only colonized / Admit and rescope for no response
- *It depends on:* Toxin result as well as gene test, severity of colitis, steroid dose, first or repeat infection, symptoms after 2 to 3 days of treatment, cytomegalovirus on biopsy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AGA: C. difficile in inflammatory bowel disease; ACG: ulcerative colitis
- *Documents:* [AGA Clinical Practice Update on Management of Clostridioides difficile Infection in…](https://doi.org/10.1053/j.gastro.2026.03.008) (2026)
- <sub>`gastro-203`, checked by an AI acting as a specialist</sub>

**Lower, stop or keep the thiopurine when blood counts or liver enzymes change?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Stop now and recheck counts / Lower the dose / Low dose with allopurinol under close checks / Continue and repeat blood tests
- *It depends on:* White cell count and speed of fall, liver enzyme rise, thiopurine metabolite levels, gene result, fever, allopurinol or mesalamine use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: azathioprine label; AGA: therapeutic drug monitoring in inflammatory bowel disease
- <sub>`gastro-204`, checked by an AI acting as a specialist</sub>

**Raise the dose, add a drug or switch class when response to an anti-TNF is lost?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Intensify dose / Add immunomodulator / Switch within class / Switch class
- *It depends on:* Trough level, antidrug antibodies, calprotectin, infection excluded, stricture, previous drug exposure
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGA: therapeutic drug monitoring in inflammatory bowel disease
- <sub>`gastro-031`, checked by an AI acting as a specialist</sub>

**Refill a thiopurine when blood tests are overdue in bowel disease?**

- *When:* Monitor · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Short refill with tests this week / Full refill after tests today / Hold and see for symptoms
- *It depends on:* weeks overdue, past low counts, recent dose change, fever or bruising, enzyme gene result, ease of testing
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* ACG: Crohn's disease; FDA: azathioprine label
- <sub>`gastro-363`, draft</sub>

**Move a young adult with bowel disease to adult care now, or wait?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Transfer with a joint visit and summary / Delay until remission / Stay longer with a set readiness plan
- *It depends on:* Disease activity, knowledge of own drugs, missed visits, mood, planned move or study, adult clinic access
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AAP: health care transition
- <sub>`gastro-205`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Iron deficiency anemia</b> (1)</summary>

**Do both upper and lower endoscopy for iron deficiency anemia without gut symptoms?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Both endoscopies same session / Noninvasive tests and iron trial first / Colonoscopy only / Iron treatment without endoscopy
- *It depends on:* Sex and menopausal status, ferritin, age and frailty, family history of colorectal cancer, celiac serology, H. pylori result
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGA: iron deficiency anemia evaluation
- *Also faced in:* [Primary care and prevention](primary-care-and-prevention.md)
- <sub>`gastro-032`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Iron overload</b> (1)</summary>

**Start blood removal for raised ferritin with hemochromatosis genes, or look for another cause?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start regular blood removal / Liver stiffness test or biopsy first / Treat alcohol or metabolic cause and recheck / Iron-binding drug when blood removal is unsafe
- *It depends on:* ferritin and transferrin saturation, gene result, alcohol use and fatty liver, liver enzymes and stiffness, anemia or heart disease, joint pain or diabetes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACG: hereditary hemochromatosis
- *Also faced in:* [Genetics and rare disease](genetics-and-rare-disease.md)
- <sub>`gastro-206`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Irritable bowel syndrome</b> (5)</summary>

**Make a positive diagnosis of irritable bowel syndrome or keep investigating?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Diagnose and treat now / Limited blood and stool tests / Colonoscopy with biopsies
- *It depends on:* Symptom pattern, age, alarm features, celiac serology, fecal calprotectin, family history
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACG: irritable bowel syndrome
- *Documents:* [ACG Clinical Guideline: Management of Irritable Bowel Syndrome](https://doi.org/10.14309/ajg.0000000000001036) (2021)
- <sub>`gastro-033`, checked by an AI acting as a specialist</sub>

**Add a gut-brain drug, gut-directed therapy or both for lasting irritable bowel pain?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* tricyclic antidepressant / gut-directed psychological therapy / both together / antispasmodic or peppermint oil
- *It depends on:* stool pattern, anxiety or depression, sleep, heart rhythm and other drugs, access to a therapist, opioid use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACG: irritable bowel syndrome; AGA: pain in gut-brain disorders
- *Documents:* [ACG Clinical Guideline: Management of Irritable Bowel Syndrome](https://doi.org/10.14309/ajg.0000000000001036) (2021)
- <sub>`gastro-207`, checked by an AI acting as a specialist</sub>

**Start, avoid or stop a low-FODMAP diet for irritable bowel syndrome?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* time-limited restriction with a dietitian / gentle advice and soluble fiber instead / stop and reintroduce foods
- *It depends on:* symptoms linked to meals, past or current eating disorder, weight loss, access to a dietitian, weeks already restricted, money for food
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGA: diet in irritable bowel syndrome; ACG: irritable bowel syndrome
- *Documents:* [AGA Clinical Practice Update on the Role of Diet in Irritable Bowel Syndrome: Expert Review](https://doi.org/10.1053/j.gastro.2021.12.248) (2022); [ACG Clinical Guideline: Management of Irritable Bowel Syndrome](https://doi.org/10.14309/ajg.0000000000001036) (2021)
- <sub>`gastro-208`, checked by an AI acting as a specialist</sub>

**Which drug next for constipation-type irritable bowel after an osmotic laxative?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* linaclotide or plecanatide / lubiprostone / tenapanor / stay on the laxative and add an antispasmodic
- *It depends on:* pain and bloating, diarrhea on past drugs, pregnancy plans, kidney disease, pelvic floor problem, cost and coverage
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGA: constipation-type irritable bowel syndrome; ACG: irritable bowel syndrome
- *Documents:* [AGA Clinical Practice Guideline on the Pharmacological Management of Irritable Bowel Syndrome…](https://doi.org/10.1053/j.gastro.2022.04.016) (2022); [ACG Clinical Guideline: Management of Irritable Bowel Syndrome](https://doi.org/10.14309/ajg.0000000000001036) (2021)
- <sub>`gastro-209`, checked by an AI acting as a specialist</sub>

**Which drug next for diarrhea-type irritable bowel when loperamide is not enough?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* rifaximin / tricyclic antidepressant / eluxadoline / alosetron for severe disease in women
- *It depends on:* pain or loose stool as main problem, gallbladder removed, alcohol use or past pancreatitis, sex, past ischemic colitis or constipation, heart rhythm risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGA: diarrhea-type irritable bowel syndrome; ACG: irritable bowel syndrome
- *Documents:* [AGA Clinical Practice Guideline on the Pharmacological Management of Irritable Bowel Syndrome…](https://doi.org/10.1053/j.gastro.2022.04.017) (2022); [ACG Clinical Guideline: Management of Irritable Bowel Syndrome](https://doi.org/10.14309/ajg.0000000000001036) (2021)
- <sub>`gastro-210`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Liver cancer surveillance</b> (6)</summary>

**Start six-monthly liver cancer surveillance in chronic liver disease?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Ultrasound with alpha-fetoprotein / MRI or CT when ultrasound views are poor / No surveillance
- *It depends on:* Cirrhosis or fibrosis stage, hepatitis B status, age and family history, Child-Pugh class, transplant candidacy, life expectancy
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AASLD: liver cancer; AGA: liver cancer surveillance
- *Documents:* [AGA Clinical Practice Update on Risk Stratification and Emerging Surveillance Strategies for…](https://doi.org/10.1053/j.gastro.2026.03.006) (2026); [AASLD Practice Guidance on prevention, diagnosis, and treatment of hepatocellular carcinoma](https://doi.org/10.1097/hep.0000000000000466) (2023); [ACG Clinical Guideline: Preventive Care for Patients With Cirrhosis](https://doi.org/10.14309/ajg.0000000000004186) (2026)
- <sub>`gastro-034`, checked by an AI acting as a specialist</sub>

**Biopsy, treat or re-image an indeterminate liver nodule found in a patient with cirrhosis?**

- *When:* Diagnose · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Repeat contrast imaging in 3 to 6 months / Second imaging modality / Biopsy / Tumor board for treatment
- *It depends on:* Nodule size, arterial enhancement and washout, LI-RADS category, alpha-fetoprotein, growth, transplant candidacy
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AASLD: hepatocellular carcinoma; ACR: LI-RADS
- *Documents:* [AASLD Practice Guidance on prevention, diagnosis, and treatment of hepatocellular carcinoma](https://doi.org/10.1097/hep.0000000000000466) (2023)
- <sub>`gastro-060`, checked by an AI acting as a specialist</sub>

**Order MRI or CT when alpha-fetoprotein is rising but the ultrasound is normal?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Contrast MRI or CT now / Repeat both tests in about 3 months
- *It depends on:* size of rise over two tests, ultrasound image quality, active hepatitis, pregnancy or testis tumor, cirrhosis, past liver nodule
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AASLD: liver cancer
- *Documents:* [AASLD Practice Guidance on prevention, diagnosis, and treatment of hepatocellular carcinoma](https://doi.org/10.1097/hep.0000000000000466) (2023)
- <sub>`gastro-211`, checked by an AI acting as a specialist</sub>

**Continue or stop liver cancer scans after hepatitis C is cured?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue ultrasound and alpha-fetoprotein every 6 months / Retest scarring, then decide / Stop scans when scarring was never advanced
- *It depends on:* liver scarring before cure, platelet count, stiffness now, age and sex, alcohol use and diabetes, aMAP or FIB-4 score
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AASLD/IDSA: hepatitis C; AASLD: liver cancer
- *Documents:* [Comparison of six hepatocellular carcinoma prediction models in Japanese patients after…](https://doi.org/10.1111/jgh.16494) (2024)
- <sub>`gastro-313`, draft</sub>

**Stop liver cancer surveillance in a frail older adult or in advanced cirrhosis?**

- *When:* Monitor · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Stop surveillance / Continue every 6 months / Settle transplant candidacy first
- *It depends on:* life expectancy, Child-Pugh class, transplant candidacy, fitness for any cancer treatment, patient wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AGA: surveillance in older adults; AASLD: liver cancer
- *Documents:* [AGA Clinical Practice Update on Surveillance of Pancreatic Cystic Lesions and Hepatocellular…](https://doi.org/10.1016/j.cgh.2026.08.005) (2027); [AASLD Practice Guidance on prevention, diagnosis, and treatment of hepatocellular carcinoma](https://doi.org/10.1097/hep.0000000000000466) (2023)
- <sub>`gastro-212`, checked by an AI acting as a specialist</sub>

**Call back a patient with cirrhosis whose six-month liver scan is overdue?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Call and book now / Send a reminder and recheck in two weeks / Ask a clinician whether scans should continue
- *It depends on:* months overdue, last scan quality, alpha-fetoprotein trend, fitness for treatment, contact attempts, transport
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AASLD: hepatocellular carcinoma
- <sub>`gastro-355`, draft</sub>

</details>

<details>
<summary><b>Liver disease in pregnancy</b> (2)</summary>

**Scope for varices during pregnancy in a woman with cirrhosis?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Endoscopy in the second trimester with banding if large / Beta-blocker without endoscopy / No endoscopy after a recent clear one
- *It depends on:* weeks of pregnancy, last endoscopy date, platelet count and spleen size, current beta-blocker, past bleed, fetal growth
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGA: pregnancy-related liver disease
- *Documents:* [AGA Clinical Practice Update on Pregnancy-Related Gastrointestinal and Liver Disease: Expert…](https://doi.org/10.1053/j.gastro.2024.06.014) (2024)
- <sub>`gastro-213`, checked by an AI acting as a specialist</sub>

**Arrange urgent delivery for suspected acute fatty liver of pregnancy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Urgent delivery with obstetric and ICU care / Transfer to transplant-capable center / Monitor and repeat labs in hours
- *It depends on:* Swansea criteria count, glucose and INR, creatinine, encephalopathy, platelet count and blood pressure, gestational age
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACG: liver disease and pregnancy
- *Documents:* [AGA Clinical Practice Update on Pregnancy-Related Gastrointestinal and Liver Disease: Expert…](https://doi.org/10.1053/j.gastro.2024.06.014) (2024)
- <sub>`gastro-061`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Liver transplant</b> (11)</summary>

**Which test first when liver tests rise in a liver transplant recipient?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Artery and vein ultrasound now / MRI of the bile ducts / Liver biopsy / Adjust drug level and repeat tests
- *It depends on:* days since transplant, enzyme pattern, fever or jaundice, drug level and missed doses, bile duct type, recent antiviral or antifungal
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AASLD/AST: liver graft complications
- *Documents:* [AASLD AST Practice Guideline on adult liver transplantation: Diagnosis and management of…](https://doi.org/10.1097/lvt.0000000000000715) (2026)
- <sub>`gastro-214`, checked by an AI acting as a specialist</sub>

**Decline, delay or accept a frail patient for liver transplant?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Accept and list now / Exercise and nutrition program, then retest / Decline and offer palliative care
- *It depends on:* frailty test score, muscle loss, how much is due to liver disease, heart and lung disease, MELD trend, home support
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AASLD/AST: adult liver transplant evaluation
- *Documents:* [AASLD AST Practice Guideline on adult liver transplantation: Candidate evaluation](https://doi.org/10.1097/hep.0000000000001644) (2026)
- <sub>`gastro-215`, checked by an AI acting as a specialist</sub>

**Refer this patient with cirrhosis for liver transplant evaluation now?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Refer now / Treat cause and reassess / Palliative care alongside or instead
- *It depends on:* MELD 3.0 score, first decompensation, liver cancer within criteria, alcohol use, heart and lung disease, social support
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AASLD: liver transplant evaluation
- *Documents:* [AASLD AST Practice Guideline on adult liver transplantation: Candidate evaluation](https://doi.org/10.1097/hep.0000000000001644) (2026)
- <sub>`gastro-035`, checked by an AI acting as a specialist</sub>

**Scan more often or change drugs after transplant when liver cancer is likely to return?**

- *When:* Risk and prognosis · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* No routine scans when risk is very low / Liver and chest scans every 6 months / Closer scans plus lower tacrolimus or a switch to everolimus
- *It depends on:* alpha-fetoprotein at transplant, vessel invasion in the removed liver, number and size of live tumors, RETREAT score, kidney function, tacrolimus level
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AASLD: liver cancer; AASLD/AST: long-term care after liver transplant
- *Documents:* [A prospective multicenter validation of RETREAT for posttransplantation HCC recurrence…](https://doi.org/10.1097/HEP.0000000000001297) (2025); [Screening for Hepatocellular Carcinoma Recurrence After Liver Transplantation: Prospective…](https://doi.org/10.1002/cam4.71428) (2025)
- <sub>`gastro-314`, draft</sub>

**Accept this donor liver offer now, or wait for another?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Accept now / Accept only if machine perfusion testing is satisfactory / Decline and stay listed / Move to a living donor plan
- *It depends on:* MELD score and speed of decline, donor age and liver fat, donation after circulatory death, expected cold time, machine perfusion available, liver cancer progression
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* OPTN: liver allocation policy; AASLD/AST: adult liver transplant evaluation
- <sub>`gastro-318`, draft</sub>

**Reopen the liver artery or list again when it clots after transplant?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Urgent reopening by surgery or catheter / Urgent repeat transplant listing / Watch with bile duct drainage
- *It depends on:* days since transplant, graft function, bile duct damage or abscess, collateral flow, kidney function, donor availability
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AASLD/AST: liver graft complications
- *Documents:* [AASLD AST Practice Guideline on adult liver transplantation: Diagnosis and management of…](https://doi.org/10.1097/lvt.0000000000000715) (2026)
- <sub>`gastro-216`, checked by an AI acting as a specialist</sub>

**Seek a living donor or wait for a deceased donor liver?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Living donor evaluation while staying listed / Wait for a deceased donor / Split or higher-risk deceased donor offer
- *It depends on:* MELD score and wait-list risk, liver cancer, donor size and anatomy, portal vein clot, donor's free choice, center experience
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AASLD/AST: adult liver transplant evaluation
- *Documents:* [AASLD AST Practice Guideline on adult liver transplantation: Candidate evaluation](https://doi.org/10.1097/hep.0000000000001644) (2026)
- <sub>`gastro-217`, checked by an AI acting as a specialist</sub>

**Give steroid pulses for liver graft rejection, or only raise the tacrolimus?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Raise tacrolimus and recheck in days / High-dose IV steroids, then a taper / Add mycophenolate or everolimus / Antithymocyte globulin when steroids fail
- *It depends on:* biopsy grade, bilirubin and enzyme trend, tacrolimus level and missed doses, active infection, time since transplant, original liver disease
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AASLD/AST: liver graft complications
- *Documents:* [AASLD AST Practice Guideline on adult liver transplantation: Diagnosis and management of…](https://doi.org/10.1097/lvt.0000000000000715) (2026)
- <sub>`gastro-325`, draft</sub>

**Lower or replace tacrolimus when kidney function falls after liver transplant?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Lower tacrolimus and add mycophenolate / Lower tacrolimus and add everolimus / Lower tacrolimus alone / Look for another kidney cause first
- *It depends on:* eGFR trend and urine protein, tacrolimus level, months since transplant, past rejection, wound or hernia repair planned, pregnancy plans
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AASLD/AST: liver graft complications; AASLD/AST: long-term care after liver transplant
- *Documents:* [AASLD AST Practice Guideline on adult liver transplantation: Diagnosis and management of…](https://doi.org/10.1097/lvt.0000000000000715) (2026); [AASLD AST Practice Guideline on adult liver transplantation: Diagnosis and post-transplant…](https://doi.org/10.1097/lvt.0000000000000785) (2026)
- <sub>`gastro-218`, checked by an AI acting as a specialist</sub>

**Lower, keep or stop immune suppression in a child doing well years after liver transplant?**

- *When:* Monitor · *Clinical task:* [dose](../docs/SCAFFOLDS.md#dose)
- *Options:* Keep the current dose / Lower slowly with frequent blood tests / Biopsy first, then lower / Supervised full withdrawal at an expert center
- *It depends on:* years since transplant, liver enzymes and IgG, biopsy findings, past rejection, kidney function and infections, original disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AASLD/AST/NASPGHAN: pediatric liver transplant follow-up
- *Documents:* [AASLD AST NASPGHAN Practice Guideline on pediatric liver transplantation: Posttransplant…](https://doi.org/10.1097/lvt.0000000000000939) (2026)
- <sub>`gastro-219`, checked by an AI acting as a specialist</sub>

**Take a worsening patient off the transplant list and move to comfort care?**

- *When:* Monitor · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Stay listed with a set review time / Inactivate and treat, then reassess / Delist with palliative care
- *It depends on:* failing organs and ventilator need, uncontrolled infection, days in ICU, chance of reversal, patient's stated wishes, transplant team view
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AASLD/AST: adult liver transplant evaluation; AASLD: palliative care in decompensated cirrhosis
- *Documents:* [AASLD AST Practice Guideline on adult liver transplantation: Candidate evaluation](https://doi.org/10.1097/hep.0000000000001644) (2026); [AASLD Practice Guidance: Palliative care and symptom-based management in decompensated…](https://doi.org/10.1002/hep.32378) (2022)
- <sub>`gastro-220`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Liver transplant waiting list</b> (3)</summary>

**Does this patient qualify for extra waiting-list points because the score understates the risk?**

- *When:* Choose treatment · *Clinical task:* [safety and eligibility](../docs/SCAFFOLDS.md#check)
- *Options:* Apply for standard extra points / Write a case for special review / Keep the calculated score
- *It depends on:* liver cancer size and number, lung complication, repeated bile duct infection, treatment response, test dates, regional review board rules
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* OPTN: liver allocation exception guidance
- <sub>`gastro-358`, draft</sub>

**Which waiting-list patients need new blood tests now to keep their score current?**

- *When:* Hand over and follow up · *Clinical task:* [follow-up](../docs/SCAFFOLDS.md#chase)
- *Options:* Order tests today / Book tests before the deadline / Use valid results from another hospital
- *It depends on:* score level, date of last tests, renewal deadline, recent hospital stay, dialysis, travel to a lab
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* OPTN: liver allocation policy
- <sub>`gastro-356`, draft</sub>

**Tell the transplant center tonight that a listed patient has been admitted here?**

- *When:* Hand over and follow up · *Clinical task:* [getting worse](../docs/SCAFFOLDS.md#watch)
- *Options:* Call the center now / Message the coordinator in the morning / Ask for transfer
- *It depends on:* reason for admission, infection, kidney function change, confusion, current score, likely organ offer
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* AST: transplant candidate care; Local policy
- <sub>`gastro-357`, draft</sub>

</details>

<details>
<summary><b>Long-lasting diarrhea</b> (4)</summary>

**Scope now or repeat stool tests for lasting diarrhea in advanced HIV or after a transplant?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Upper and lower scope with biopsies / Repeat targeted stool tests / Lower mycophenolate with the transplant team and review
- *It depends on:* CD4 count or transplant type and date, mycophenolate dose, stool gene panel and parasite tests, blood cytomegalovirus level, weight loss, eGFR
- *AI:* ● recommends. Today: early research
- *Guidance to check:* IDSA: infectious diarrhea; AST: diarrhea after transplant
- *Documents:* [2017 Infectious Diseases Society of America Clinical Practice Guidelines for the Diagnosis and…](https://doi.org/10.1093/cid/cix669) (2017)
- <sub>`gastro-221`, checked by an AI acting as a specialist</sub>

**Start with blood and stool tests or go straight to colonoscopy for diarrhea over four weeks?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Blood and stool tests first / Colonoscopy with biopsies / Stop a likely drug or food cause and review
- *It depends on:* Age and past screening, bleeding or weight loss, night-time stools, new drugs, family history, calprotectin and celiac result
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGA: tests for functional diarrhea
- *Documents:* [AGA Clinical Practice Guidelines on the Laboratory Evaluation of Functional Diarrhea and…](https://doi.org/10.1053/j.gastro.2019.07.004) (2019)
- <sub>`gastro-222`, checked by an AI acting as a specialist</sub>

**Test for bile acid diarrhea or try a binder without testing?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Blood or stool bile acid test first / Trial of a bile acid binder / Antidiarrheal alone when much ileum is missing
- *It depends on:* Gallbladder removal, ileum removed or inflamed, pelvic radiation, blood or stool test available, timing of other drugs, triglycerides
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CAG: bile acid diarrhea
- *Documents:* [Canadian Association of Gastroenterology Clinical Practice Guideline on the Management of Bile…](https://doi.org/10.1016/j.cgh.2019.08.062) (2020)
- <sub>`gastro-223`, checked by an AI acting as a specialist</sub>

**Stop a suspected drug such as metformin or olmesartan, or investigate the diarrhea first?**

- *When:* Diagnose · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop or swap the drug and review / Change to a slow-release form / Upper scope with biopsies plus stopping the drug
- *It depends on:* Start date and dose changes, weight loss, celiac blood tests, low potassium or magnesium, need for the drug, magnesium or sweetener intake
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: olmesartan safety communication; AGA: tests for functional diarrhea
- <sub>`gastro-224`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Lower GI bleeding</b> (5)</summary>

**Discharge an adult whose rectal bleeding has stopped for outpatient colonoscopy?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Discharge with outpatient colonoscopy / Admit for observation / Admit for inpatient colonoscopy
- *It depends on:* Oakland score, hemoglobin, anticoagulant use, age and comorbidity, recent colonoscopy
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACG: lower GI bleeding
- *Documents:* [Management of Patients With Acute Lower Gastrointestinal Bleeding: An Updated ACG Guideline](https://doi.org/10.14309/ajg.0000000000002130) (2023)
- <sub>`gastro-036`, checked by an AI acting as a specialist</sub>

**Look for an upper source first when bright red rectal bleeding comes with low blood pressure?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* upper endoscopy first / CT angiography first / colonoscopy after preparation
- *It depends on:* blood pressure and pulse, urea to creatinine ratio, earlier ulcer or varices, aspirin or anti-inflammatory use, aortic graft, CT result
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASGE: lower GI bleeding; ACG: lower GI bleeding
- *Documents:* [American Society for Gastrointestinal Endoscopy guideline on the role of endoscopy in acute…](https://doi.org/10.1016/j.gie.2026.06.046) (2027)
- <sub>`gastro-225`, checked by an AI acting as a specialist</sub>

**Embolize, clip or operate when CT angiography shows active colon bleeding?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* catheter embolization / colonoscopy with clip or band / surgery / supportive care with repeat scan if bleeding stops
- *It depends on:* blood pressure and transfusions, site and cause, time since the scan, kidney function, bowel blood supply, local teams
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACG: lower GI bleeding; ASGE: lower GI bleeding
- *Documents:* [Management of Patients With Acute Lower Gastrointestinal Bleeding: An Updated ACG Guideline](https://doi.org/10.14309/ajg.0000000000002130) (2023); [American Society for Gastrointestinal Endoscopy guideline on the role of endoscopy in acute…](https://doi.org/10.1016/j.gie.2026.06.046) (2027)
- <sub>`gastro-226`, checked by an AI acting as a specialist</sub>

**Which treatment for rectal bleeding caused by past pelvic radiation?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* observe and avoid straining / sucralfate enemas / argon plasma coagulation / topical formalin or hyperbaric oxygen
- *It depends on:* hemoglobin and transfusions, months since radiation, blood thinner use, other cause excluded by scope, ulcer or fistula, earlier treatment
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASCRS: chronic radiation proctitis
- <sub>`gastro-227`, checked by an AI acting as a specialist</sub>

**Restart a blood thinner or aspirin after a colon bleed, and when?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* restart early in hospital / restart after about a week / switch drug or refer for a device / stop for good
- *It depends on:* reason for the drug, stroke or stent risk, bleeding cause and treatment, days since bleeding stopped, earlier bleeds, anti-inflammatory use
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACG: lower GI bleeding; CAG: antithrombotics in GI bleeding and endoscopy
- *Documents:* [Management of Patients With Acute Lower Gastrointestinal Bleeding: An Updated ACG Guideline](https://doi.org/10.14309/ajg.0000000000002130) (2023); [American College of Gastroenterology-Canadian Association of Gastroenterology Clinical…](https://doi.org/10.1093/jcag/gwac010) (2022)
- <sub>`gastro-228`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Lump under the gut lining</b> (1)</summary>

**Sample, watch or remove a small lump under the stomach lining found at endoscopy?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Leave a typical fatty lump alone / Endoscopic ultrasound with biopsy / Repeat ultrasound at an interval / Refer for endoscopic or surgical removal
- *It depends on:* size, layer and edges on endoscopic ultrasound, ulcer or bleeding, growth since last exam, soft yellow look of fat, fitness for surgery
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACG: gastrointestinal subepithelial lesions
- *Documents:* [ACG Clinical Guideline: Diagnosis and Management of Gastrointestinal Subepithelial Lesions](https://doi.org/10.14309/ajg.0000000000002100) (2023)
- <sub>`gastro-322`, draft</sub>

</details>

<details>
<summary><b>Lung complications of cirrhosis</b> (2)</summary>

**Which test first when a patient with cirrhosis has unexplained low oxygen?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Chest X-ray and drain any fluid first / Bubble echocardiogram with arterial blood gas / CT of the lung arteries for a possible clot
- *It depends on:* sudden or gradual onset, oxygen lying and sitting up, fluid around the lungs or ascites, smoking or lung disease, leg swelling or past clot, transplant candidacy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AASLD/AST: adult liver transplant evaluation
- <sub>`gastro-321`, draft</sub>

**Seek transplant priority now for low oxygen from hepatopulmonary syndrome, or recheck first?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Refer now and request priority points / Home oxygen with repeat blood gases every few months / Symptom-focused care when transplant is unsafe or unwanted
- *It depends on:* arterial oxygen on room air, speed of fall, shunt size on bubble echocardiogram, other lung disease, MELD score, transplant fitness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AASLD/AST: adult liver transplant evaluation; OPTN: liver allocation policy
- *Documents:* [AASLD AST Practice Guideline on adult liver transplantation: Candidate evaluation](https://doi.org/10.1097/hep.0000000000001644) (2026)
- <sub>`gastro-317`, draft</sub>

</details>

<details>
<summary><b>Mesenteric ischemia</b> (3)</summary>

**Order CT angiography now for severe abdominal pain out of proportion to the exam?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* CT angiography now / Straight to surgery when guarding and unstable / Colonoscopy for suspected colon ischemia / Supportive care and serial exams
- *It depends on:* Atrial fibrillation or recent clot, vascular disease, lactate, guarding on exam, vasopressor use, bloody diarrhea
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACG: mesenteric and hepatic circulation disorders; ACG: colon ischemia
- *Documents:* [ACG Clinical Guideline: Disorders of the Hepatic and Mesenteric Circulation](https://doi.org/10.14309/ajg.0000000000000486) (2020); [ACG clinical guideline: epidemiology, risk factors, patterns of presentation, diagnosis, and…](https://doi.org/10.1038/ajg.2014.395) (2015)
- <sub>`gastro-062`, checked by an AI acting as a specialist</sub>

**Call a surgeon, give antibiotics or just observe in colon ischemia?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Fluids, bowel rest and repeat exams / Add antibiotics and surgical review / Urgent surgery
- *It depends on:* Right colon involved, guarding on exam, blood pressure and heart rate, lactate and hemoglobin, gas in the bowel wall, CT angiography of the arteries
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACG: colon ischemia
- *Documents:* [ACG clinical guideline: epidemiology, risk factors, patterns of presentation, diagnosis, and…](https://doi.org/10.1038/ajg.2014.395) (2015)
- <sub>`gastro-229`, checked by an AI acting as a specialist</sub>

**Give a blood thinner alone or add clot removal for a new mesenteric vein clot?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Heparin then a longer oral blood thinner / Heparin plus catheter clot treatment / Heparin plus urgent surgery
- *It depends on:* Guarding or dead bowel on CT, extent of clot, change after 1 to 2 days, bleeding risk or varices, cirrhosis, cancer or clotting disorder
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACG: mesenteric and hepatic circulation disorders
- *Documents:* [ACG Clinical Guideline: Disorders of the Hepatic and Mesenteric Circulation](https://doi.org/10.14309/ajg.0000000000000486) (2020)
- <sub>`gastro-230`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Microscopic colitis</b> (3)</summary>

**Take biopsies from a normal-looking colon in long-lasting watery diarrhea?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Biopsies from right and left colon / Biopsies from the left colon only / No biopsies and treat as irritable bowel
- *It depends on:* Age and sex, night-time stools, weight loss, use of anti-inflammatory pills, acid blockers or antidepressants, celiac disease, calprotectin
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASGE: endoscopy in chronic diarrhea; AGA: microscopic colitis
- <sub>`gastro-231`, checked by an AI acting as a specialist</sub>

**Stop a suspected culprit drug first or start budesonide for microscopic colitis?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop or swap the suspected drug / Stop the drug and give budesonide / Budesonide while the needed drug continues / Loperamide or bismuth for mild symptoms
- *It depends on:* Start date of the drug against symptoms, need for that drug, stools per day, weight loss, bone and diabetes risk, smoking
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGA: microscopic colitis
- <sub>`gastro-232`, checked by an AI acting as a specialist</sub>

**Which plan when microscopic colitis returns after budesonide or does not respond to it?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Lowest-dose budesonide long term / Repeat a short course / Bile acid binder / Biologic or JAK inhibitor for resistant disease
- *It depends on:* Relapse or no response, number of relapses, celiac and bile acid tests, culprit drugs still taken, bone density, age
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGA: microscopic colitis
- <sub>`gastro-233`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Neonatal cholestasis</b> (4)</summary>

**Work up urgently for biliary atresia in a baby still jaundiced after two weeks?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Fractionated bilirubin today / Urgent pediatric liver referral / Treat infection or metabolic disease at once while referring / Liver biopsy and cholangiogram
- *It depends on:* Direct bilirubin, stool color, age in days, weight gain, INR and glucose, ultrasound findings
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NASPGHAN: cholestatic jaundice in infants; AAP: newborn jaundice
- *Documents:* [Clinical Practice Guideline Revision: Management of Hyperbilirubinemia in the Newborn Infant…](https://doi.org/10.1542/peds.2022-058859) (2022)
- <sub>`gastro-037`, checked by an AI acting as a specialist</sub>

**List for liver transplant now or keep watching after the Kasai operation?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* refer and list for transplant now / start evaluation and boost nutrition / keep watching with regular labs
- *It depends on:* bilirubin three months after surgery, growth failure, ascites or varices, repeated cholangitis, PELD score, lung vessel complications
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AASLD/AST/NASPGHAN: pediatric liver transplant evaluation
- *Documents:* [AASLD AST NASPGHAN Practice Guideline on pediatric liver transplantation: Candidate evaluation](https://doi.org/10.1097/hep.0000000000001805) (2027)
- <sub>`gastro-234`, checked by an AI acting as a specialist</sub>

**Start a bile acid transport blocker for severe itch in inherited childhood cholestasis?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* ursodiol, cholestyramine or rifampin first / maralixibat or odevixibat / surgical bile diversion / transplant referral
- *It depends on:* gene result, age and weight, itch and sleep loss, diarrhea, fat-soluble vitamin levels, cirrhosis or decompensation
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: maralixibat and odevixibat labels
- <sub>`gastro-235`, checked by an AI acting as a specialist</sub>

**Admit for IV antibiotics when a child has fever after the Kasai operation?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* admit for IV antibiotics now / admit, add imaging for abscess or blockage and treat / same-day tests with the liver team when another source is clear
- *It depends on:* temperature and appearance, stool color, bilirubin and liver enzyme rise, other infection source, blood culture, past cholangitis
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* Local policy
- <sub>`gastro-236`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>New gut referral</b> (1)</summary>

**Book straight to colonoscopy, see in clinic first, or answer with written advice?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Urgent direct colonoscopy / Clinic visit first / Missing tests first, then decide / Written advice to the referring clinician
- *It depends on:* positive stool blood test, bleeding or iron deficiency, weight loss, calprotectin result, date and quality of last colonoscopy, sedation or blood thinner risk
- *AI:* ● recommends. Today: early research
- *Guidance to check:* CAG: wait times for digestive care
- <sub>`gastro-319`, draft</sub>

</details>

<details>
<summary><b>Obscure GI bleeding</b> (5)</summary>

**Check for a narrowing before giving a swallowed capsule?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* go ahead with the capsule / dissolvable test capsule first / CT or MRI enterography instead
- *It depends on:* Crohn's disease, long-term anti-inflammatory use, past abdominal radiation or surgery, blockage symptoms, urgency of the study, willingness for surgery if stuck
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACG: small bowel bleeding; CAG: video capsule endoscopy
- *Documents:* [ACG Clinical Guideline: Diagnosis and Management of Small Bowel Bleeding](https://doi.org/10.1038/ajg.2015.246) (2015)
- <sub>`gastro-237`, checked by an AI acting as a specialist</sub>

**Repeat endoscopy or go to capsule study when both scopes were normal but bleeding continues?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* repeat upper or lower endoscopy / capsule study / CT enterography / urgent angiography if unstable
- *It depends on:* quality of the first scopes, visible or hidden bleeding, blood pressure, hemoglobin fall, blood thinner use, age
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACG: small bowel bleeding
- *Documents:* [ACG Clinical Guideline: Diagnosis and Management of Small Bowel Bleeding](https://doi.org/10.1038/ajg.2015.246) (2015)
- <sub>`gastro-238`, checked by an AI acting as a specialist</sub>

**Which frames of this small bowel capsule study show a suspected bleeding lesion to review?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Review flagged frames then the full video / Device-assisted enteroscopy for a confirmed lesion / Repeat capsule or CT enterography if incomplete
- *It depends on:* Flagged image appearance, active blood seen, study completeness, transfusion need, anticoagulant use
- *AI:* ● recommends. Today: authorized product, such as NaviCam ProScan
- *Guidance to check:* ACG: small bowel bleeding
- *Documents:* [ACG Clinical Guideline: Diagnosis and Management of Small Bowel Bleeding](https://doi.org/10.1038/ajg.2015.246) (2015)
- <sub>`gastro-038`, checked by an AI acting as a specialist</sub>

**Which next step when small bowel vessel malformations keep bleeding after endoscopic treatment?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* repeat enteroscopy treatment with iron / octreotide / thalidomide under pregnancy safeguards / valve replacement review
- *It depends on:* transfusions per month, severity of aortic stenosis, blood thinner need, pregnancy potential, nerve damage, inherited telangiectasia signs
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACG: small bowel bleeding
- *Documents:* [ACG Clinical Guideline: Diagnosis and Management of Small Bowel Bleeding](https://doi.org/10.1038/ajg.2015.246) (2015)
- <sub>`gastro-239`, checked by an AI acting as a specialist</sub>

**Order an X-ray when a swallowed camera capsule has not been seen to pass?**

- *When:* Monitor · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* X-ray now / Wait and check at two weeks / CT scan for pain or blockage
- *It depends on:* days since swallowing, video reached the colon or not, belly pain or vomiting, known narrowing, planned MRI, past surgery
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* ACG: small bowel bleeding; FDA: capsule endoscopy labeling
- <sub>`gastro-364`, draft</sub>

</details>

<details>
<summary><b>Pancreatic cyst</b> (3)</summary>

**Watch, sample or remove an incidental pancreatic cyst?**

- *When:* Risk and prognosis · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* MRI surveillance / Endoscopic ultrasound with sampling / Surgical referral / No surveillance
- *It depends on:* Cyst size and growth, main duct diameter, solid component, jaundice or pancreatitis, age and fitness, family history
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACG: pancreatic cysts; AGA: pancreatic cyst checks in older adults
- *Documents:* [ACG Clinical Guideline: Diagnosis and Management of Pancreatic Cysts](https://doi.org/10.1038/ajg.2018.14) (2018); [AGA Clinical Practice Update on Surveillance of Pancreatic Cystic Lesions and Hepatocellular…](https://doi.org/10.1016/j.cgh.2026.08.005) (2027)
- *Also faced in:* [Radiology](radiology.md)
- <sub>`gastro-039`, checked by an AI acting as a specialist</sub>

**Operate or watch when a mucin-producing cyst widens the main pancreatic duct?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* partial pancreas removal / endoscopic ultrasound sampling then decide / close MRI checks / no surgery and symptom care
- *It depends on:* main duct width, solid nodule, jaundice or pancreatitis, high-grade cells on sampling, age and fitness, diabetes risk after removal
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACG: pancreatic cysts
- *Documents:* [ACG Clinical Guideline: Diagnosis and Management of Pancreatic Cysts](https://doi.org/10.1038/ajg.2018.14) (2018)
- <sub>`gastro-240`, checked by an AI acting as a specialist</sub>

**Stop checking a small, stable pancreatic cyst in an older adult?**

- *When:* Monitor · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* stop checks after shared discussion / keep MRI checks at a longer interval / keep the current interval
- *It depends on:* age, other serious illness, cyst size and growth over five years, worrisome features, fitness for surgery, patient wishes
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AGA: pancreatic cyst checks in older adults; ACG: pancreatic cysts
- *Documents:* [AGA Clinical Practice Update on Surveillance of Pancreatic Cystic Lesions and Hepatocellular…](https://doi.org/10.1016/j.cgh.2026.08.005) (2027)
- <sub>`gastro-241`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Pancreatic mass workup</b> (3)</summary>

**Start pancreatic cancer screening in a relative or gene carrier?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* yearly MRI and endoscopic ultrasound at an expert center / gene testing and counseling first / wait until the starting age / no screening
- *It depends on:* number of affected close relatives, gene found and its risk, age and youngest family case, hereditary pancreatitis, fitness for surgery, access to an expert center
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGA: pancreatic cancer screening in high-risk people; ASGE: pancreatic cancer screening with genetic risk
- *Documents:* [AGA Clinical Practice Update on Pancreas Cancer Screening in High-Risk Individuals: Expert…](https://doi.org/10.1053/j.gastro.2020.03.088) (2020); [ASGE guideline on screening for pancreatic cancer in individuals with genetic susceptibility:…](https://doi.org/10.1016/j.gie.2021.12.001) (2022)
- <sub>`gastro-242`, checked by an AI acting as a specialist</sub>

**Scan the pancreas of an older adult with new diabetes and weight loss?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* pancreas-protocol CT now / recheck weight and glucose within weeks / treat diabetes with no scan
- *It depends on:* age at onset, weight change, speed of glucose rise, body mass index before onset, back or belly pain, family history
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* USPSTF: pancreatic cancer screening
- <sub>`gastro-243`, checked by an AI acting as a specialist</sub>

**Which test next for painless jaundice with wide ducts and no mass on CT?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* endoscopic ultrasound with biopsy / MRI of the bile ducts / ERCP with sampling when drainage is needed
- *It depends on:* level of blockage, both ducts widened, blood marker CA 19-9, IgG4 level, fever, weight loss
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACG: biliary strictures
- *Documents:* [ACG Clinical Guideline: Diagnosis and Management of Biliary Strictures](https://doi.org/10.14309/ajg.0000000000002190) (2023)
- <sub>`gastro-244`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Peptic ulcer disease</b> (4)</summary>

**Which stomach protection when a patient needs both an anti-inflammatory and heart aspirin?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* avoid the anti-inflammatory and treat pain another way / COX-2 selective drug plus proton pump inhibitor / nonselective drug plus proton pump inhibitor
- *It depends on:* earlier ulcer or bleed, age, blood thinner or steroid use, kidney and heart disease, H. pylori result, other pain options
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACG: prevention of anti-inflammatory drug ulcers
- <sub>`gastro-245`, checked by an AI acting as a specialist</sub>

**Test for a gastrin-making tumor when an ulcer has no H. pylori or pain-pill cause?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* repeat H. pylori test and drug history first / fasting gastrin with stomach acid level / gastrin on the acid drug plus tumor imaging
- *It depends on:* number and site of ulcers, diarrhea, high calcium or family endocrine tumors, H. pylori test done on acid drug, hidden aspirin use, danger of stopping the acid drug
- *AI:* ● recommends. Today: early research
- *Guidance to check:* NANETS: pancreatic neuroendocrine tumors
- <sub>`gastro-246`, checked by an AI acting as a specialist</sub>

**Which treatment for a stomach outlet blocked by ulcer disease?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* stomach drainage and acid suppression first / balloon dilation / surgery / endoscopic bypass or stent
- *It depends on:* cancer excluded by biopsy, swelling or scar, H. pylori and pain-pill use, blood salts and nutrition, earlier dilations, surgical fitness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASGE: gastroduodenal obstruction
- <sub>`gastro-247`, checked by an AI acting as a specialist</sub>

**Repeat endoscopy to prove a stomach ulcer has healed?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* repeat endoscopy with biopsies after treatment / no repeat when low risk / repeat now if biopsies were missing or doubtful
- *It depends on:* biopsies taken and adequate, ulcer size and edges, clear cause found, symptoms after treatment, age and birth region, fitness
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASGE: peptic ulcer disease
- <sub>`gastro-248`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Portal and liver vein clots</b> (2)</summary>

**Give an anticoagulant or watch a portal vein clot in a patient with cirrhosis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Anticoagulant now / Watch with a scan every 3 months / Shunt (TIPS) to reopen the vein
- *It depends on:* age of clot and percent blocked, gut veins involved or gut ischemia, clot growth, transplant candidacy, varices treated, platelet count
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AGA: portal vein clot in cirrhosis
- *Documents:* [AGA Clinical Practice Update on Management of Portal Vein Thrombosis in Patients With…](https://doi.org/10.1053/j.gastro.2024.10.038) (2025)
- <sub>`gastro-249`, checked by an AI acting as a specialist</sub>

**Which next step when blocked liver veins do not improve on an anticoagulant?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Open or stent the vein / Shunt (TIPS) / Urgent transplant listing / Continue the anticoagulant and water pills
- *It depends on:* liver failure or INR rise, ascites and kidney function, length of the narrowing, underlying blood cancer, days on treatment, transplant candidacy
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AASLD: vascular liver disorders; ACG: disorders of the liver and gut circulation
- *Documents:* [Vascular Liver Disorders, Portal Vein Thrombosis, and Procedural Bleeding in Patients With…](https://doi.org/10.1002/hep.31646) (2021); [ACG Clinical Guideline: Disorders of the Hepatic and Mesenteric Circulation](https://doi.org/10.14309/ajg.0000000000000486) (2020)
- <sub>`gastro-250`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Post-ERCP pancreatitis</b> (2)</summary>

**Give rectal indomethacin or place a pancreatic stent to prevent pancreatitis after ERCP?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Rectal indomethacin alone / Indomethacin plus pancreatic stent / Indomethacin plus IV fluids / Stent or IV fluids when indomethacin is unsafe
- *It depends on:* Prior post-ERCP pancreatitis, difficult cannulation, pancreatic duct wire passes, age and sex, suspected sphincter dysfunction, kidney function or drug allergy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ASGE: post-ERCP pancreatitis prevention; ACG: acute pancreatitis
- *Documents:* [American Society for Gastrointestinal Endoscopy guideline on post-ERCP pancreatitis prevention…](https://doi.org/10.1016/j.gie.2022.10.005) (2023); [American College of Gastroenterology Guidelines: Management of Acute Pancreatitis](https://doi.org/10.14309/ajg.0000000000002645) (2024)
- <sub>`gastro-063`, checked by an AI acting as a specialist</sub>

**Send home or admit a patient with belly pain in the hours after ERCP?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* observe and recheck lipase then home / admit for fluids and pain control / urgent CT for perforation
- *It depends on:* pain severity and spread, lipase a few hours after, fever or crackling skin, sphincter cut or difficult access, vital signs, distance from hospital
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASGE: ERCP adverse events
- <sub>`gastro-251`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Pouch inflammation</b> (3)</summary>

**Treat new pouch symptoms with antibiotics now or look inside first?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Short antibiotic course / Pouch scope with biopsies first / Pelvic MRI for leak or abscess
- *It depends on:* First or repeat episode, bleeding or fever, C. difficile test, cuff pain, months since surgery, anti-inflammatory pill use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGA: pouchitis
- *Documents:* [AGA Clinical Practice Guideline on the Management of Pouchitis and Inflammatory Pouch Disorders](https://doi.org/10.1053/j.gastro.2023.10.015) (2024)
- <sub>`gastro-252`, checked by an AI acting as a specialist</sub>

**Treat as cuff inflammation, Crohn's-like disease or a surgical problem when pouch trouble persists?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* Rectal mesalamine or steroid for the cuff / Advanced drug for Crohn's-like disease / Dilate a narrowing / Refer to a pouch surgeon
- *It depends on:* Site of ulcers on scope, bowel above the pouch, fistula and its timing after surgery, narrowing, MRI for leak, emptying difficulty
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGA: pouchitis
- *Documents:* [AGA Clinical Practice Guideline on the Management of Pouchitis and Inflammatory Pouch Disorders](https://doi.org/10.1053/j.gastro.2023.10.015) (2024)
- <sub>`gastro-253`, checked by an AI acting as a specialist</sub>

**Which treatment when pouch inflammation returns soon after antibiotics or stops responding?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Long-term low-dose or rotating antibiotics / Advanced drug / Budesonide course / Probiotic when antibiotics still work
- *It depends on:* Relapse or no response, relapses per year, C. difficile and cytomegalovirus tests, antibiotic side effects, scope findings, bile duct disease
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGA: pouchitis
- *Documents:* [AGA Clinical Practice Guideline on the Management of Pouchitis and Inflammatory Pouch Disorders](https://doi.org/10.1053/j.gastro.2023.10.015) (2024)
- <sub>`gastro-254`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Primary biliary cholangitis</b> (3)</summary>

**Which test next when primary biliary cholangitis is suspected but the mitochondrial antibody is negative?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Disease-specific antinuclear antibodies / MRI of the bile ducts / Liver biopsy
- *It depends on:* alkaline phosphatase level and duration, antinuclear antibody pattern, IgM and IgG, bile ducts on imaging, colitis, drug exposure
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AASLD/AGA: primary biliary cholangitis
- *Documents:* [AASLD AGA clinical Practice Guideline on management of primary biliary cholangitis](https://doi.org/10.1097/hep.0000000000001875) (2026)
- <sub>`gastro-255`, checked by an AI acting as a specialist</sub>

**Add a second drug when ursodiol has not normalized liver tests in primary biliary cholangitis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Continue ursodiol and recheck / Add elafibranor or seladelpar / Add off-label fibrate / Transplant referral
- *It depends on:* Alkaline phosphatase, bilirubin, cirrhosis and decompensation, itch, ursodiol dose and duration, fibrate interactions
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AASLD: primary biliary cholangitis; FDA: elafibranor and seladelpar labels
- *Documents:* [AASLD AGA clinical Practice Guideline on management of primary biliary cholangitis](https://doi.org/10.1097/hep.0000000000001875) (2026)
- <sub>`gastro-064`, checked by an AI acting as a specialist</sub>

**Which drug next for itch that disturbs sleep in primary biliary cholangitis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Cholestyramine / Linerixibat / Rifampin with liver test checks / Naltrexone or sertraline
- *It depends on:* itch score, bilirubin and cirrhosis, diarrhea or belly pain, drugs already tried, timing of other tablets, current second-line drug
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AASLD/AGA: primary biliary cholangitis; FDA: linerixibat label
- *Documents:* [AASLD AGA clinical Practice Guideline on management of primary biliary cholangitis](https://doi.org/10.1097/hep.0000000000001875) (2026); [FDA approves linerixibat for cholestatic pruritus in PBC](https://news.gastro.org/issues/2026/march/fda-approves-linerixibat-for-cholestatic-pruritus-in-pbc/) (2026)
- <sub>`gastro-256`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Primary liver cancer</b> (4)</summary>

**Ablate, embolize or radiate a liver cancer that cannot be resected or transplanted?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Thermal ablation / Chemoembolization / Radioembolization or focused radiation / Drug treatment instead
- *It depends on:* tumor number and size, site near vessels or bile ducts, portal vein invasion, Child-Pugh class and bilirubin, performance status, transplant listing
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AASLD: liver cancer
- *Documents:* [AASLD Practice Guidance on prevention, diagnosis, and treatment of hepatocellular carcinoma](https://doi.org/10.1097/hep.0000000000000466) (2023); [BEACON-HCC: Best evidence and North American consensus on treatment allocation for…](https://doi.org/10.1097/hep.0000000000001834) (2027)
- <sub>`gastro-257`, checked by an AI acting as a specialist</sub>

**List for transplant after shrinking a liver cancer that was outside the usual size limits?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* List after a period of stability / More tumor treatment, then reassess / Drug treatment without transplant
- *It depends on:* starting tumor size and number, response after treatment, alpha-fetoprotein, months of stability, vein invasion, liver function
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AASLD: liver cancer; AASLD/AST: adult liver transplant evaluation
- *Documents:* [AASLD Practice Guidance on prevention, diagnosis, and treatment of hepatocellular carcinoma](https://doi.org/10.1097/hep.0000000000000466) (2023); [AASLD AST Practice Guideline on adult liver transplantation: Candidate evaluation](https://doi.org/10.1097/hep.0000000000001644) (2026)
- <sub>`gastro-258`, checked by an AI acting as a specialist</sub>

**Resect a small liver cancer or go for transplant?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Resection / Transplant listing with bridging treatment / Ablation when unfit for either
- *It depends on:* portal hypertension, Child-Pugh class and MELD score, tumor number and size, remaining liver volume, alpha-fetoprotein, living donor
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AASLD: liver cancer; AASLD/AST: adult liver transplant evaluation
- *Documents:* [AASLD Practice Guidance on prevention, diagnosis, and treatment of hepatocellular carcinoma](https://doi.org/10.1097/hep.0000000000000466) (2023); [AASLD AST Practice Guideline on adult liver transplantation: Candidate evaluation](https://doi.org/10.1097/hep.0000000000001644) (2026)
- <sub>`gastro-259`, checked by an AI acting as a specialist</sub>

**Treat liver cancer or give comfort-focused care when liver function is poor?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Comfort-focused care / Treat the liver disease and reassess / Reduced-intensity cancer treatment
- *It depends on:* Child-Pugh class, performance status, reversible cause of decline, transplant candidacy, symptoms, patient goals
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* AASLD: liver cancer; AASLD: palliative care in decompensated cirrhosis
- *Documents:* [AASLD Practice Guidance on prevention, diagnosis, and treatment of hepatocellular carcinoma](https://doi.org/10.1097/hep.0000000000000466) (2023)
- <sub>`gastro-260`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Primary sclerosing cholangitis</b> (5)</summary>

**Which cancer scans, and how often, in primary sclerosing cholangitis?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* MRI of ducts and liver every six to twelve months / ultrasound at the same interval / no scans for small-duct disease or young patients
- *It depends on:* age, large-duct or small-duct disease, time since diagnosis, ulcerative colitis, cirrhosis, gallbladder polyp
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGA: cancer checks in primary sclerosing cholangitis; AASLD: primary sclerosing cholangitis
- *Documents:* [AGA Clinical Practice Update on Surveillance for Hepatobiliary Cancers in Patients With…](https://doi.org/10.1016/j.cgh.2019.07.011) (2019); [AASLD practice guidance on primary sclerosing cholangitis and cholangiocarcinoma](https://doi.org/10.1002/hep.32771) (2023)
- <sub>`gastro-262`, checked by an AI acting as a specialist</sub>

**Which test next when MRI of the ducts is unclear in suspected sclerosing cholangitis?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* repeat high-quality MRI / liver biopsy for small-duct disease or overlap / ERCP only when treatment is needed
- *It depends on:* MRI quality, alkaline phosphatase, IgG4 level, inflammatory bowel disease, past bile duct surgery or stones, autoimmune features
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AASLD: primary sclerosing cholangitis
- *Documents:* [AASLD practice guidance on primary sclerosing cholangitis and cholangiocarcinoma](https://doi.org/10.1002/hep.32771) (2023); [(Excerpt from the 2022 American Association for the Study of Liver Diseases clinical practice…](https://doi.org/10.3760/cma.j.cn501113-20221226-00612) (2023)
- <sub>`gastro-263`, checked by an AI acting as a specialist</sub>

**Refer for liver transplant for repeated bile duct infections despite a low MELD score?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* refer to a transplant center now / treat narrowing and reassess / preventive antibiotics while evaluated
- *It depends on:* infections per year and resistant germs, narrowing that can be stretched, bilirubin, suspected bile duct cancer, itch and quality of life, fitness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AASLD: primary sclerosing cholangitis
- *Documents:* [AASLD practice guidance on primary sclerosing cholangitis and cholangiocarcinoma](https://doi.org/10.1002/hep.32771) (2023); [(Excerpt from the 2022 American Association for the Study of Liver Diseases clinical practice…](https://doi.org/10.3760/cma.j.cn501113-20221226-00612) (2023)
- <sub>`gastro-264`, checked by an AI acting as a specialist</sub>

**Do an ERCP for a tight bile duct narrowing in sclerosing cholangitis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* ERCP with brushing and balloon stretch / add a short-term stent / repeat MRI soon and no procedure
- *It depends on:* new itch, jaundice or fever, bilirubin change, blood marker CA 19-9, change on MRI, transplant candidate, past brush results
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AASLD: primary sclerosing cholangitis; AGA: cancer checks in primary sclerosing cholangitis
- *Documents:* [AASLD practice guidance on primary sclerosing cholangitis and cholangiocarcinoma](https://doi.org/10.1002/hep.32771) (2023); [(Excerpt from the 2022 American Association for the Study of Liver Diseases clinical practice…](https://doi.org/10.3760/cma.j.cn501113-20221226-00612) (2023); [AGA Clinical Practice Update on Surveillance for Hepatobiliary Cancers in Patients With…](https://doi.org/10.1016/j.cgh.2019.07.011) (2019)
- <sub>`gastro-265`, checked by an AI acting as a specialist</sub>

**Start, continue or stop ursodiol in primary sclerosing cholangitis?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* no ursodiol and regular review / one-year trial then judge the response / stop / refer to a clinical trial
- *It depends on:* alkaline phosphatase after a year, symptoms, dose taken, cirrhosis, side effects, clinical trial open
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AASLD: primary sclerosing cholangitis
- *Documents:* [AASLD practice guidance on primary sclerosing cholangitis and cholangiocarcinoma](https://doi.org/10.1002/hep.32771) (2023); [(Excerpt from the 2022 American Association for the Study of Liver Diseases clinical practice…](https://doi.org/10.3760/cma.j.cn501113-20221226-00612) (2023)
- <sub>`gastro-266`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Reflux disease</b> (9)</summary>

**Test acid exposure off or on treatment when heartburn persists despite a daily acid drug?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* correct the timing or double the dose first / endoscopy with biopsies, then acid test off the drug / acid and impedance test on the drug
- *It depends on:* timing and dose of the pill, earlier endoscopy result, past proof of reflux, main symptom, trouble swallowing, surgery being considered
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACG: gastroesophageal reflux disease; ASGE: gastroesophageal reflux disease
- *Documents:* [ACG Clinical Guideline for the Diagnosis and Management of Gastroesophageal Reflux Disease](https://doi.org/10.14309/ajg.0000000000001538) (2022)
- <sub>`gastro-267`, checked by an AI acting as a specialist</sub>

**Blame reflux for a chronic cough or hoarse voice, or look for another cause?**

- *When:* Diagnose · *Clinical task:* [diagnosis](../docs/SCAFFOLDS.md#read)
- *Options:* look for lung, nose and throat causes first / reflux test off treatment / time-limited acid drug trial / stop the acid drug after a failed trial
- *It depends on:* heartburn or regurgitation present, smoking, ACE inhibitor use, lung and throat exam results, response to earlier acid drug, reflux test result
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGA: extraesophageal reflux; ACG: gastroesophageal reflux disease
- *Documents:* [ACG Clinical Guideline for the Diagnosis and Management of Gastroesophageal Reflux Disease](https://doi.org/10.14309/ajg.0000000000001538) (2022); [AGA Clinical Practice Update on the Diagnosis and Management of Extraesophageal…](https://doi.org/10.1016/j.cgh.2023.01.040) (2023)
- <sub>`gastro-268`, checked by an AI acting as a specialist</sub>

**Give acid suppression to an infant with frequent spitting up?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Reassure and change feeding / Trial cow's milk protein elimination / Time-limited acid suppression / Investigate other cause
- *It depends on:* Weight gain, feeding refusal, blood in stool, bilious or projectile vomiting, age at onset, prematurity
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NASPGHAN: pediatric reflux
- <sub>`gastro-041`, checked by an AI acting as a specialist</sub>

**Offer surgery or an endoscopic repair for proven reflux, or stay on medicine?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* lowest effective acid drug / surgical fundoplication or magnetic ring / endoscopic fundoplication, with hernia repair if needed / gastric bypass when obesity also needs treatment
- *It depends on:* proof of reflux on testing, hiatal hernia size, manometry result, response to acid drug, body mass index, patient preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACG: gastroesophageal reflux disease; ASGE: gastroesophageal reflux disease
- *Documents:* [ACG Clinical Guideline for the Diagnosis and Management of Gastroesophageal Reflux Disease](https://doi.org/10.14309/ajg.0000000000001538) (2022); [American Society for Gastrointestinal Endoscopy guideline on the diagnosis and management of…](https://doi.org/10.1016/j.gie.2024.10.008) (2025)
- <sub>`gastro-269`, checked by an AI acting as a specialist</sub>

**Switch from a proton pump inhibitor to a potassium-competitive blocker, or stay?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* stay and correct timing or dose / switch to vonoprazan / add bedtime H2 blocker or alginate / test for reflux before any change
- *It depends on:* esophagitis grade, healing on last endoscopy, night symptoms, how the current pill is taken, kidney and liver function, coverage and cost
- *AI:* ● recommends. Today: early research
- *Guidance to check:* FDA: vonoprazan label; ACG: gastroesophageal reflux disease
- *Documents:* [Vonoprazan Meets Primary Endpoint in Phase 2 Eosinophilic Esophagitis Trial](https://www.hcplive.com/view/vonoprazan-meets-primary-endpoint-in-phase-2-eosinophilic-esophagitis-trial) (2026)
- <sub>`gastro-270`, checked by an AI acting as a specialist</sub>

**Try a proton pump inhibitor for typical heartburn or do endoscopy first?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Empirical acid suppression trial / Endoscopy first / Cardiac evaluation first
- *It depends on:* Alarm symptoms, age, symptom duration, chest pain needing cardiac workup, Barrett's risk factors
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACG: gastroesophageal reflux disease
- *Documents:* [ACG Clinical Guideline for the Diagnosis and Management of Gastroesophageal Reflux Disease](https://doi.org/10.14309/ajg.0000000000001538) (2022); [American Society for Gastrointestinal Endoscopy guideline on the diagnosis and management of…](https://doi.org/10.1016/j.gie.2024.10.008) (2025)
- <sub>`gastro-040`, checked by an AI acting as a specialist</sub>

**Which drug next when heartburn in pregnancy persists despite diet and antacids?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* sucralfate / H2 blocker / proton pump inhibitor / check for preeclampsia or gallstones first
- *It depends on:* trimester, symptom severity, bleeding or trouble swallowing, blood pressure and upper abdominal pain, drugs already tried, iron tablets
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACG: gastroesophageal reflux disease
- *Documents:* [ACG Clinical Guideline for the Diagnosis and Management of Gastroesophageal Reflux Disease](https://doi.org/10.14309/ajg.0000000000001538) (2022)
- <sub>`gastro-271`, checked by an AI acting as a specialist</sub>

**Repeat endoscopy after treating severe esophagitis, or continue treatment without another look?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* repeat endoscopy after a healing course / continue treatment without repeat endoscopy / repeat early with biopsies if cancer is possible
- *It depends on:* esophagitis grade, ulcer or narrowing, suspected Barrett's under the inflammation, biopsies taken, symptoms on treatment, fitness
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGA: Barrett's screening and surveillance; ACG: gastroesophageal reflux disease
- *Documents:* [ACG Clinical Guideline for the Diagnosis and Management of Gastroesophageal Reflux Disease](https://doi.org/10.14309/ajg.0000000000001538) (2022); [AGA Clinical Practice Update on New Technology and Innovation for Surveillance and Screening…](https://doi.org/10.1016/j.cgh.2022.06.003) (2022)
- <sub>`gastro-272`, checked by an AI acting as a specialist</sub>

**Stop or step down a long-term proton pump inhibitor?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue / Step down to lowest dose / Switch to on-demand / Stop
- *It depends on:* Original indication, erosive esophagitis grade, Barrett's, antiplatelet or NSAID use, prior ulcer bleed, patient preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGA: de-prescribing proton pump inhibitors
- *Documents:* [ACG Clinical Guideline for the Diagnosis and Management of Gastroesophageal Reflux Disease](https://doi.org/10.14309/ajg.0000000000001538) (2022)
- <sub>`gastro-042`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Slow stomach emptying</b> (3)</summary>

**Order a stomach emptying test now, or first stop drugs that slow the stomach?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* stop the drugs if safe then do a four-hour test / test now on current drugs / treat without testing / endoscopy or imaging first
- *It depends on:* opioid use, GLP-1 drug, cannabis, glucose on the test day, blockage excluded by endoscopy, severity of vomiting
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGA: gastroparesis; ACG: gastroparesis
- *Documents:* [AGA Clinical Practice Guideline on Management of Gastroparesis](https://doi.org/10.1053/j.gastro.2025.08.004) (2025); [ACG Clinical Guideline: Gastroparesis](https://doi.org/10.14309/ajg.0000000000001874) (2022)
- <sub>`gastro-273`, checked by an AI acting as a specialist</sub>

**Start metoclopramide or another treatment for confirmed slow stomach emptying?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* time-limited metoclopramide with movement checks / short course of erythromycin / anti-nausea drug only / small-particle diet and glucose control first
- *It depends on:* age, movement disorder or antipsychotic use, QT interval and interacting drugs, kidney function, diabetes control, planned weeks of use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGA: gastroparesis; FDA: metoclopramide label
- *Documents:* [AGA Clinical Practice Guideline on Management of Gastroparesis](https://doi.org/10.1053/j.gastro.2025.08.004) (2025); [ACG Clinical Guideline: Gastroparesis](https://doi.org/10.14309/ajg.0000000000001874) (2022)
- <sub>`gastro-274`, checked by an AI acting as a specialist</sub>

**Which procedure, if any, when slow stomach emptying resists drugs?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* revise drugs and diet without a procedure / endoscopic pyloric myotomy / gastric electrical stimulator / jejunal feeding tube, with stomach venting if needed
- *It depends on:* vomiting or pain as main symptom, emptying result off opioids, cause such as diabetes or surgery, weight loss, glucose control, expert center
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AGA: gastroparesis; ACG: gastroparesis
- *Documents:* [AGA Clinical Practice Guideline on Management of Gastroparesis](https://doi.org/10.1053/j.gastro.2025.08.004) (2025); [ACG Clinical Guideline: Gastroparesis](https://doi.org/10.14309/ajg.0000000000001874) (2022); [AGA Clinical Practice Update on Gastric Peroral Endoscopic Myotomy for Gastroparesis:…](https://doi.org/10.1053/j.gastro.2023.02.027) (2023)
- <sub>`gastro-275`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Small bowel overgrowth and malabsorption</b> (2)</summary>

**Breath test, treat without testing or look elsewhere for suspected small bowel overgrowth?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Glucose or lactulose breath test / Antibiotic trial when risk is high / Test for another cause first
- *It depends on:* Past bowel surgery or narrowing, diabetes or scleroderma, vitamin B12 level, weight loss or fatty stool, opioid use, earlier antibiotic response
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACG: small intestinal bacterial overgrowth; AGA: small intestinal bacterial overgrowth
- *Documents:* [ACG Clinical Guideline: Small Intestinal Bacterial Overgrowth](https://doi.org/10.14309/ajg.0000000000000501) (2020)
- <sub>`gastro-276`, checked by an AI acting as a specialist</sub>

**Give another antibiotic course or correct the cause when small bowel overgrowth returns?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Treat the underlying cause / Repeat or change the antibiotic / Planned repeat courses with nutrition support / Recheck the diagnosis
- *It depends on:* Time to relapse, narrowing or blind loop, opioid or acid blocker use, poor bowel movement, weight and vitamin levels, antibiotic side effects
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGA: small intestinal bacterial overgrowth; ACG: small intestinal bacterial overgrowth
- *Documents:* [AGA Clinical Practice Update on Small Intestinal Bacterial Overgrowth: Expert Review](https://doi.org/10.1053/j.gastro.2020.06.090) (2020)
- <sub>`gastro-277`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Stomach precancer</b> (6)</summary>

**Offer screening endoscopy for stomach cancer to a well adult at higher risk?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* screening endoscopy with mapping biopsies / H. pylori stool or breath test only / no screening
- *It depends on:* parent or sibling with stomach cancer, birth in a high-incidence region, H. pylori history, inherited cancer syndrome, age and fitness, patient preference
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGA: gastric cancer screening; ACG: gastric premalignant conditions
- *Documents:* [ACG Clinical Guideline: Diagnosis and Management of Gastric Premalignant Conditions](https://doi.org/10.14309/ajg.0000000000003350) (2025); [AGA Clinical Practice Update on Screening and Surveillance in Individuals at Increased Risk…](https://doi.org/10.1053/j.gastro.2024.11.001) (2025)
- <sub>`gastro-278`, checked by an AI acting as a specialist</sub>

**Remove the stomach or keep watching in a healthy CDH1 gene carrier?**

- *When:* Prevent and screen · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* preventive total gastrectomy / yearly endoscopy with many biopsies / delay surgery with a set review date
- *It depends on:* family history of diffuse stomach cancer, age, cancer cells on biopsies, nutrition and mental health, pregnancy plans, access to an expert center
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACG: hereditary GI cancer syndromes
- *Also faced in:* [Genetics and rare disease](genetics-and-rare-disease.md)
- <sub>`gastro-279`, checked by an AI acting as a specialist</sub>

**Remove stomach dysplasia by endoscope, look again or operate?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* refer for one-piece endoscopic removal / repeat high-quality endoscopy with mapping / surgery / watch if unfit
- *It depends on:* visible edge, dysplasia grade confirmed by expert, lesion size and ulcer, active H. pylori, signs of deep invasion, fitness
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACG: gastric premalignant conditions; AGA: gastric cancer screening
- *Documents:* [ACG Clinical Guideline: Diagnosis and Management of Gastric Premalignant Conditions](https://doi.org/10.14309/ajg.0000000000003350) (2025); [AGA Clinical Practice Update on Screening and Surveillance in Individuals at Increased Risk…](https://doi.org/10.1053/j.gastro.2024.11.001) (2025)
- <sub>`gastro-280`, checked by an AI acting as a specialist</sub>

**Remove, sample or leave stomach polyps found at endoscopy?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* biopsy polyps and nearby lining / remove the largest or suspicious polyps / leave typical fundic gland polyps / genetics referral for many polyps
- *It depends on:* number and size, surface appearance, long-term acid drug, H. pylori result, polyposis in the family, nearby thinning or metaplasia
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGA: gastric polyps; ACG: gastric premalignant conditions
- *Documents:* [ACG Clinical Guideline: Diagnosis and Management of Gastric Premalignant Conditions](https://doi.org/10.14309/ajg.0000000000003350) (2025); [AGA Clinical Practice Update on Management of Gastric Polyps: Expert Review](https://doi.org/10.1016/j.cgh.2026.01.007) (2026)
- <sub>`gastro-281`, checked by an AI acting as a specialist</sub>

**Recall for endoscopy in autoimmune gastritis, or follow blood tests only?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* individual endoscopy recall / vitamin B12 and iron checks only / remove or sample visible nodules then set recall
- *It depends on:* pernicious anemia, extent of thinning or metaplasia, earlier carcinoid or polyp, relative with stomach cancer, H. pylori status, age and fitness
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACG: gastric premalignant conditions; AGA: gastric cancer screening
- *Documents:* [ACG Clinical Guideline: Diagnosis and Management of Gastric Premalignant Conditions](https://doi.org/10.14309/ajg.0000000000003350) (2025); [AGA Clinical Practice Update on Screening and Surveillance in Individuals at Increased Risk…](https://doi.org/10.1053/j.gastro.2024.11.001) (2025)
- <sub>`gastro-282`, checked by an AI acting as a specialist</sub>

**Recall for repeat endoscopy or discharge after intestinal metaplasia is found in the stomach?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* three-year recall / early repeat with mapping biopsies / no recall after H. pylori is treated / stop because of frailty
- *It depends on:* extent and subtype, number of sites biopsied, relative with stomach cancer, ancestry and birth region, H. pylori status, fitness for treatment
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* ACG: gastric premalignant conditions; AGA: gastric cancer screening
- *Documents:* [ACG Clinical Guideline: Diagnosis and Management of Gastric Premalignant Conditions](https://doi.org/10.14309/ajg.0000000000003350) (2025); [AGA Clinical Practice Update on Screening and Surveillance in Individuals at Increased Risk…](https://doi.org/10.1053/j.gastro.2024.11.001) (2025)
- <sub>`gastro-283`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Stool leakage</b> (2)</summary>

**Treat loose or overflow stool first, or test the anal muscles, for new leakage?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* clear overflow or firm the stool then review / anal pressure test and ultrasound / colonoscopy for alarm features / emergency spine MRI
- *It depends on:* rectal exam and impacted stool, diarrhea or culprit drug, childbirth or surgery history, leg weakness or numb saddle area, rectal bleeding, dementia
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACG: benign anorectal disorders; ASCRS: fecal incontinence
- *Documents:* [ACG Clinical Guidelines: Management of Benign Anorectal Disorders](https://doi.org/10.14309/ajg.0000000000001507) (2021); [The American Society of Colon and Rectal Surgeons Clinical Practice Guidelines for the…](https://www.guidelinecentral.com/guideline/9290/) (2023)
- <sub>`gastro-284`, checked by an AI acting as a specialist</sub>

**Which step when stool leakage continues after diet, loperamide and biofeedback?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* sacral nerve stimulation / sphincter repair / anal insert or bulking injection / stoma
- *It depends on:* muscle gap on ultrasound, time since injury, nerve damage or spinal disease, stool form, daily impact, fitness and preference
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASCRS: fecal incontinence; ACG: benign anorectal disorders
- *Documents:* [ACG Clinical Guidelines: Management of Benign Anorectal Disorders](https://doi.org/10.14309/ajg.0000000000001507) (2021); [The American Society of Colon and Rectal Surgeons Clinical Practice Guidelines for the…](https://www.guidelinecentral.com/guideline/9290/) (2023); [july 2025 fecalincontinence guideline sidebyside](https://www.guidelinecentral.com/insights/july-2025-fecalincontinence-guideline-sidebyside/) (2025)
- <sub>`gastro-285`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Swallowed foreign body</b> (1)</summary>

**Remove a swallowed button battery or stuck food immediately, or wait?**

- *When:* Triage · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Emergency endoscopy within 2 hours / Endoscopy within 24 hours / Observe for passage
- *It depends on:* Object type and size, location on X-ray, time since swallowing, drooling, child's age, bleeding
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* NASPGHAN: ingested foreign bodies in children; ASGE: foreign bodies and food impaction
- *Documents:* [Battery Ingestion Triage and Treatment Guideline](https://www.poison.org:443/battery/guideline) (2018)
- *Also faced in:* [Pediatrics and newborn care](pediatrics-and-newborn-care.md)
- <sub>`gastro-043`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Trouble swallowing</b> (4)</summary>

**See new trouble swallowing today, within two weeks or as a routine referral?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* same-day emergency care / urgent endoscopy within two weeks / routine referral
- *It depends on:* can swallow saliva, weeks of worsening, weight loss, age, vomiting blood, dehydration
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CAG: wait times for digestive care
- <sub>`gastro-286`, checked by an AI acting as a specialist</sub>

**Start with endoscopy or a barium X-ray for new trouble swallowing?**

- *When:* Choose tests · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* endoscopy with biopsies / barium swallow first then endoscopy / swallow study with a speech therapist
- *It depends on:* where food sticks, solids or liquids, past radiation or throat surgery, weight loss, blood thinner use, coughing while eating
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACG: gastroesophageal reflux disease; ASGE: dysphagia
- *Documents:* [ACG Clinical Guideline for the Diagnosis and Management of Gastroesophageal Reflux Disease](https://doi.org/10.14309/ajg.0000000000001538) (2022)
- <sub>`gastro-287`, checked by an AI acting as a specialist</sub>

**Treat for yeast first or do endoscopy for painful swallowing in a patient with low immunity?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* fluconazole trial then review in days / endoscopy with biopsies now / admit for fluids and early endoscopy
- *It depends on:* CD4 count or immune-suppressing drug, mouth thrush, able to drink, fever, bleeding, earlier antifungal use
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGA: esophageal infection and immune disease; NIH: opportunistic infections in HIV
- *Documents:* [AGA Clinical Practice Update on Esophageal Dysfunction Due to Disordered Immunity and…](https://doi.org/10.1016/j.cgh.2024.08.027) (2024)
- <sub>`gastro-288`, checked by an AI acting as a specialist</sub>

**Which step next for a benign esophageal stricture that narrows again after dilation?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* repeat dilation with stronger acid suppression / steroid injection with dilation / cut the ring or scar by endoscope / temporary stent
- *It depends on:* cause of the stricture, number of dilations, widest size reached, length, anti-inflammatory pill use, acid drug adherence
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ASGE: dysphagia
- <sub>`gastro-289`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Ulcerative colitis</b> (16)</summary>

**Admit a patient with a severe ulcerative colitis flare for intravenous steroids?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Admit for IV steroids with infection tests and early scope / Oral steroids with review in days / Urgent outpatient sigmoidoscopy
- *It depends on:* Bloody stools per day, heart rate and temperature, hemoglobin, C-reactive protein, belly tenderness or colon dilation, failure of oral steroids
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AGA: hospital care of inflammatory bowel disease; ACG: ulcerative colitis
- *Documents:* [AGA Clinical Practice Update on Inpatient Management of Adults With Inflammatory Bowel…](https://doi.org/10.1053/j.gastro.2025.08.039) (2026)
- <sub>`gastro-044`, checked by an AI acting as a specialist</sub>

**Operate now for a widening colon, heavy bleeding or a rigid abdomen in severe colitis?**

- *When:* Triage · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Emergency colectomy / Immediate CT with surgeon at the bedside / Continue drugs with repeat exam and films within hours when no guarding
- *It depends on:* Colon width on X-ray, abdominal guarding, blood pressure and heart rate, free air on CT, units transfused, change since steroids began
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AGA: hospital care of inflammatory bowel disease; ASCRS: ulcerative colitis surgery
- *Documents:* [AGA Clinical Practice Update on Inpatient Management of Adults With Inflammatory Bowel…](https://doi.org/10.1053/j.gastro.2025.08.039) (2026)
- <sub>`gastro-290`, checked by an AI acting as a specialist</sub>

**Prepare or start rescue treatment on day one when severe colitis looks likely to resist steroids?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* IV steroids alone with a planned day 3 review / IV steroids with rescue drug tests and surgical review done on day one / Early advanced drug alongside steroids at an expert center
- *It depends on:* albumin and C-reactive protein, ulcer severity on scope, stools per day, earlier steroid or biologic failure, infection tests, colon width
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AGA: hospital care of inflammatory bowel disease; ACG: ulcerative colitis
- *Documents:* [Contemporary multicentre validation and comparative performance of Day 1 prognostic scores in…](https://doi.org/10.1093/ecco-jcc/jjag155) (2026)
- <sub>`gastro-311`, draft</sub>

**Choose planned colectomy or another drug when several classes have failed in ulcerative colitis?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Colectomy with pouch / Colectomy with permanent ileostomy / Switch to an unused class / Combined drugs or trial
- *It depends on:* Drug classes left, steroid dependence, dysplasia, fertility plans, bowel control, patient's goals and view of a stoma
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* ACG: ulcerative colitis; ASCRS: ulcerative colitis surgery
- *Documents:* [ACG Clinical Guideline Update: Ulcerative Colitis in Adults](https://doi.org/10.14309/ajg.0000000000003463) (2025); [Clinical Practice Guideline for the Surgical Management of Ulcerative Colitis](https://doi.org/10.1097/dcr.0000000000004290) (2026)
- <sub>`gastro-291`, checked by an AI acting as a specialist</sub>

**Give budesonide, prednisone or an advanced drug when colitis flares on full-dose mesalamine?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Colon-release budesonide / Prednisone with a set taper / Start an advanced drug with or without a short steroid bridge
- *It depends on:* Severity and weight loss, extent, infection tests, steroid courses in the past year, diabetes or bone disease, age at onset
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACG: ulcerative colitis; AGA: moderate to severe ulcerative colitis
- *Documents:* [AGA Living Clinical Practice Guideline on Pharmacological Management of Moderate-to-Severe…](https://doi.org/10.1053/j.gastro.2024.10.001) (2024)
- <sub>`gastro-292`, checked by an AI acting as a specialist</sub>

**Give mesalamine by rectum, by mouth or both for mild to moderate ulcerative colitis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Rectal mesalamine alone / Oral plus rectal mesalamine / Oral mesalamine alone / Add budesonide early
- *It depends on:* How far inflammation reaches, stool frequency and bleeding, eGFR, ability to use enemas, dose already tried, missed doses
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACG: ulcerative colitis; AGA: mild to moderate ulcerative colitis
- *Documents:* [ACG Clinical Guideline Update: Ulcerative Colitis in Adults](https://doi.org/10.14309/ajg.0000000000003463) (2025)
- <sub>`gastro-293`, checked by an AI acting as a specialist</sub>

**Give rescue drugs or operate when IV steroids fail in a pregnant patient with severe colitis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Infliximab / Cyclosporine / Colectomy with the obstetric team present
- *It depends on:* Weeks of pregnancy, fetal condition, stools per day and C-reactive protein, colon dilation, earlier infliximab, infection tests
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AGA: inflammatory bowel disease in pregnancy; ACG: ulcerative colitis
- *Documents:* [Global Consensus Statement on the Management of Pregnancy in Inflammatory Bowel Disease](https://doi.org/10.14309/ajg.0000000000003651) (2026); [ACG Clinical Guideline Update: Ulcerative Colitis in Adults](https://doi.org/10.14309/ajg.0000000000003463) (2025)
- <sub>`gastro-294`, checked by an AI acting as a specialist</sub>

**Remove the colon or try a second rescue drug when the first fails in acute severe colitis?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Colectomy with ileostomy / JAK inhibitor / Infliximab or cyclosporine, whichever was not used
- *It depends on:* Days since rescue began, C-reactive protein and albumin, colon dilation, drug used first, infection and nutrition, patient's view of a stoma
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACG: ulcerative colitis; ASCRS: ulcerative colitis surgery
- *Documents:* [ACG Clinical Guideline Update: Ulcerative Colitis in Adults](https://doi.org/10.14309/ajg.0000000000003463) (2025); [Clinical Practice Guideline for the Surgical Management of Ulcerative Colitis](https://doi.org/10.1097/dcr.0000000000004290) (2026)
- <sub>`gastro-295`, checked by an AI acting as a specialist</sub>

**Start rescue therapy or call for colectomy when IV steroids fail by day 3 to 5?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Infliximab / Cyclosporine / JAK inhibitor / Colectomy
- *It depends on:* Stool frequency, C-reactive protein, albumin, colon dilation, prior biologic failure, C. difficile or CMV result
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AGA: acute severe ulcerative colitis; ACG: ulcerative colitis
- *Documents:* [AGA Clinical Practice Update on Inpatient Management of Adults With Inflammatory Bowel…](https://doi.org/10.1053/j.gastro.2025.08.039) (2026)
- <sub>`gastro-045`, checked by an AI acting as a specialist</sub>

**Start rescue treatment when a child with acute severe colitis scores high on day 3 to 5?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Infliximab / Cyclosporine or tacrolimus / Continue IV steroids to day 5 with daily scoring / Colectomy
- *It depends on:* Pediatric activity score on days 3 and 5, C. difficile and cytomegalovirus tests, colon width, earlier infliximab, albumin, growth and nutrition
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ECCO/ESPGHAN: acute severe ulcerative colitis in children; FDA: infliximab label
- <sub>`gastro-296`, checked by an AI acting as a specialist</sub>

**Which advanced therapy first for moderate to severe ulcerative colitis after mesalamine fails?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Infliximab or vedolizumab / Anti-interleukin-23 or ustekinumab / JAK inhibitor / Ozanimod or etrasimod
- *It depends on:* Prior biologic exposure, severity, age and clot or heart risk, pregnancy plans, extraintestinal disease, infection history
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGA: moderate to severe ulcerative colitis; ACG: ulcerative colitis
- *Documents:* [AGA Living Clinical Practice Guideline on Pharmacological Management of Moderate-to-Severe…](https://doi.org/10.1053/j.gastro.2024.10.001) (2024)
- <sub>`gastro-065`, checked by an AI acting as a specialist</sub>

**Use standard or intensified infliximab dosing as rescue in acute severe colitis?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Standard schedule / Higher first dose or early second dose / Colectomy instead of more drug
- *It depends on:* Albumin, C-reactive protein and its fall after the first dose, body weight, stools per day, infection, colon dilation or perforation
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AGA: acute severe ulcerative colitis; ACG: ulcerative colitis
- *Documents:* [AGA Clinical Practice Update on Inpatient Management of Adults With Inflammatory Bowel…](https://doi.org/10.1053/j.gastro.2025.08.039) (2026); [ACG Clinical Guideline Update: Ulcerative Colitis in Adults](https://doi.org/10.14309/ajg.0000000000003463) (2025)
- <sub>`gastro-297`, checked by an AI acting as a specialist</sub>

**Escalate treatment for persistent inflammation on tests when the patient feels well?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Optimize current drug / Switch drug class / Repeat endoscopy first / Continue and recheck
- *It depends on:* Fecal calprotectin, endoscopic score, histology, drug level and antibodies, adherence, treatment risks
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGA: biomarkers in ulcerative colitis; ACG: ulcerative colitis
- *Documents:* [Updated treatment targets in inflammatory bowel disease (STRIDE-III): an initiative of the…](https://doi.org/10.1016/s2468-1253%2826%2900292-x) (2026); [AGA Clinical Practice Guideline on the Role of Biomarkers for the Management of Ulcerative…](https://doi.org/10.1053/j.gastro.2022.12.007) (2023)
- <sub>`gastro-046`, checked by an AI acting as a specialist</sub>

**Stop mesalamine or the thiopurine once an advanced drug controls ulcerative colitis?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop mesalamine / Stop the thiopurine but keep the anti-TNF / Keep the combination
- *It depends on:* Which advanced drug, months in steroid-free remission, scope healing, anti-TNF level and antibodies, age and lymphoma risk, pill burden
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGA: moderate to severe ulcerative colitis
- *Documents:* [AGA Living Clinical Practice Guideline on Pharmacological Management of Moderate-to-Severe…](https://doi.org/10.1053/j.gastro.2024.10.001) (2024)
- <sub>`gastro-298`, checked by an AI acting as a specialist</sub>

**Which next step when proctitis persists on rectal mesalamine?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Add oral mesalamine / Rectal steroid course / Tacrolimus suppository / Start an advanced drug
- *It depends on:* Missed doses, stool and sexually transmitted infection tests, constipation above the inflamed area, scope and biopsy result, earlier drugs, effect on daily life
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACG: ulcerative colitis; AGA: mild to moderate ulcerative colitis
- *Documents:* [ACG Clinical Guideline Update: Ulcerative Colitis in Adults](https://doi.org/10.14309/ajg.0000000000003463) (2025)
- <sub>`gastro-299`, checked by an AI acting as a specialist</sub>

**Send home after a severe colitis flare, or stay until the next treatment is secured?**

- *When:* Hand over and follow up · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home with a dated infusion and a review within two weeks / Stay another day on oral drugs / Give the next dose before leaving
- *It depends on:* stools per day and bleeding, C-reactive protein trend, stable on oral steroids, next infusion date and insurance approval, clot risk, access to urgent review
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AGA: hospital care of inflammatory bowel disease
- *Documents:* [AGA Clinical Practice Update on Inpatient Management of Adults With Inflammatory Bowel…](https://doi.org/10.1053/j.gastro.2025.08.039) (2026)
- <sub>`gastro-330`, draft</sub>

</details>

<details>
<summary><b>Upper GI bleeding</b> (10)</summary>

**Send home soon after endoscopy for a bleeding ulcer, or keep in hospital for up to three days?**

- *When:* Risk and prognosis · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Home the same or next day for a low-risk ulcer / Ward care through the high-risk rebleeding days / Monitored bed when unstable or very frail
- *It depends on:* ulcer appearance, endoscopic treatment given, Rockall score, hemoglobin and pulse trend, other serious illness, blood thinner restart
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* ACG: upper GI and ulcer bleeding
- <sub>`gastro-315`, draft</sub>

**Repeat endoscopy, embolize or operate when an ulcer rebleeds after endoscopic treatment?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Second endoscopic treatment / Transcatheter embolization / Surgery
- *It depends on:* Hemodynamic stability, ulcer size and location, quality of first treatment, surgical fitness, interventional radiology access
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACG: upper GI and ulcer bleeding
- *Documents:* [ACG Clinical Guideline: Upper Gastrointestinal and Ulcer Bleeding](https://doi.org/10.14309/ajg.0000000000001245) (2021); [AGA Clinical Practice Update on Endoscopic Therapies for Non-Variceal Upper Gastrointestinal…](https://doi.org/10.1053/j.gastro.2020.05.095) (2020)
- <sub>`gastro-048`, checked by an AI acting as a specialist</sub>

**Reverse the anticoagulant or only hold it in a patient with acute gut bleeding?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Hold the drug only / Prothrombin complex concentrate / Idarucizumab if the drug is dabigatran
- *It depends on:* Drug and last dose, INR or drug level, hemodynamic instability, kidney function, mechanical valve or recent clot, endoscopy timing
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACG: antithrombotics in GI bleeding and endoscopy; CAG: antithrombotics in GI bleeding and endoscopy
- *Documents:* [American College of Gastroenterology-Canadian Association of Gastroenterology Clinical…](https://doi.org/10.1093/jcag/gwac010) (2022); [Update on the Safety of Andexxa](https://www.fda.gov/vaccines-blood-biologics/safety-availability-biologics/update-safety-andexxa) (2025)
- <sub>`gastro-067`, checked by an AI acting as a specialist</sub>

**Scope urgently overnight or wait until the patient is resuscitated and scope the next day?**

- *When:* Choose treatment · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Endoscopy within 12 hours / Endoscopy within 24 hours after resuscitation / CT angiography or embolization first
- *It depends on:* Hemodynamic response to resuscitation, ongoing hematemesis, suspected varices, comorbidity, team and airway availability
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACG: upper GI and ulcer bleeding; ASGE: endoscopy in GI bleeding
- *Documents:* [ACG Clinical Guideline: Upper Gastrointestinal and Ulcer Bleeding](https://doi.org/10.14309/ajg.0000000000001245) (2021)
- <sub>`gastro-047`, checked by an AI acting as a specialist</sub>

**Transfuse red cells now or hold at a restrictive threshold in acute gut bleeding?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Hold transfusion and recheck / Transfuse to a restrictive target / Massive transfusion protocol
- *It depends on:* Hemoglobin, hemodynamic instability, ongoing bleeding, coronary disease, cirrhosis, pace of hemoglobin fall
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACG: upper GI and ulcer bleeding; AABB: red cell transfusion
- *Documents:* [ACG Clinical Guideline: Upper Gastrointestinal and Ulcer Bleeding](https://doi.org/10.14309/ajg.0000000000001245) (2021)
- <sub>`gastro-066`, checked by an AI acting as a specialist</sub>

**Which endoscopic treatment for a high-risk bleeding ulcer?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* heat or clips, with injection if needed / over-the-scope clip / hemostatic powder as a bridge / embolization
- *It depends on:* active bleeding, vessel or stuck clot, ulcer size and scarring, site near a large artery, view obtained, earlier failed treatment
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACG: upper GI and ulcer bleeding; AGA: endoscopic treatment of upper GI bleeding
- *Documents:* [ACG Clinical Guideline: Upper Gastrointestinal and Ulcer Bleeding](https://doi.org/10.14309/ajg.0000000000001245) (2021); [AGA Clinical Practice Update on Endoscopic Therapies for Non-Variceal Upper Gastrointestinal…](https://doi.org/10.1053/j.gastro.2020.05.095) (2020)
- <sub>`gastro-301`, checked by an AI acting as a specialist</sub>

**Which endoscopic treatment for upper bleeding from a tear, tumor or abnormal vessel?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* band or clip / hemostatic powder / heat treatment / no endoscopic treatment
- *It depends on:* cause seen at endoscopy, active bleeding, visible vessel, size and site, cancer treatment plans, clotting
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* CAG: nonvariceal nonulcer upper GI bleeding
- *Documents:* [Canadian Association of Gastroenterology Clinical Practice Guideline for the Endoscopic…](https://doi.org/10.1053/j.gastro.2025.04.041) (2025)
- <sub>`gastro-302`, checked by an AI acting as a specialist</sub>

**Do an endoscopy or keep to comfort care when gut bleeding starts near the end of life?**

- *When:* Choose treatment · *Clinical task:* [consent and goals of care](../docs/SCAFFOLDS.md#agree)
- *Options:* Comfort care with sedation ready / Transfusion and drugs without endoscopy / One endoscopy with agreed limits / Full treatment
- *It depends on:* stated wishes or surrogate, expected survival before the bleed, distress from bleeding, likely treatable source, sedation risk, place of care wanted
- *AI:* ▲ informs. Today: human judgment
- *Guidance to check:* Local policy
- <sub>`gastro-327`, draft</sub>

**Which acid drug plan after endoscopic treatment of a bleeding ulcer?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* continuous infusion / intermittent high-dose treatment / high-dose oral drug / once-daily oral drug for low-risk ulcers
- *It depends on:* ulcer appearance, treatment used, rebleeding risk, able to swallow, drug interactions, planned blood thinner restart
- *AI:* ● recommends. Today: early research
- *Guidance to check:* ACG: upper GI and ulcer bleeding
- *Documents:* [ACG Clinical Guideline: Upper Gastrointestinal and Ulcer Bleeding](https://doi.org/10.14309/ajg.0000000000001245) (2021)
- <sub>`gastro-303`, checked by an AI acting as a specialist</sub>

**Restart aspirin or an anticoagulant after an ulcer bleed, and when?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Continue aspirin or restart it once bleeding is controlled / Restart the anticoagulant within days / Delay restart / Stop for good if the reason is weak
- *It depends on:* Primary or secondary prevention, stent or mechanical valve, stroke risk, ulcer appearance, hemostasis achieved, H. pylori status
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* ACG: antithrombotics in GI bleeding and endoscopy; CAG: antithrombotics in GI bleeding and endoscopy
- *Documents:* [American College of Gastroenterology-Canadian Association of Gastroenterology Clinical…](https://doi.org/10.1093/jcag/gwac010) (2022)
- <sub>`gastro-049`, checked by an AI acting as a specialist</sub>

</details>

<details>
<summary><b>Variceal bleeding</b> (10)</summary>

**Scope and band varices in a child with portal hypertension who has never bled?**

- *When:* Prevent and screen · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Watch and treat only if bleeding occurs / Screening endoscopy with banding of large varices / Refer for bypass surgery of a blocked portal vein
- *It depends on:* cause such as biliary atresia or portal vein clot, child's size, spleen size and platelet count, distance from hospital, transplant timing, family wishes
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AASLD: portal hypertension and varices
- *Documents:* [AASLD Practice Guidance on risk stratification and management of portal hypertension and…](https://doi.org/10.1097/hep.0000000000000647) (2024)
- <sub>`gastro-304`, checked by an AI acting as a specialist</sub>

**Start a beta-blocker, scope for varices or only monitor in compensated cirrhosis?**

- *When:* Prevent and screen · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Start carvedilol or another beta-blocker / Screening endoscopy with banding of large varices / Monitor with yearly stiffness and platelets
- *It depends on:* Liver stiffness, platelet count, varices or collaterals on imaging, blood pressure and heart rate, asthma, cause of liver disease controlled
- *AI:* ● recommends. Today: validated tools
- *Guidance to check:* AASLD: portal hypertension and varices
- *Documents:* [AASLD Practice Guidance on risk stratification and management of portal hypertension and…](https://doi.org/10.1097/hep.0000000000000647) (2024); [ACG Clinical Guideline: Preventive Care for Patients With Cirrhosis](https://doi.org/10.14309/ajg.0000000000004186) (2026)
- <sub>`gastro-068`, checked by an AI acting as a specialist</sub>

**Offer an early shunt (TIPS) within days of controlling a variceal bleed?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Early TIPS / Drugs plus repeat banding / Rescue TIPS only if bleeding recurs
- *It depends on:* Child-Pugh class, active bleeding at endoscopy, encephalopathy, heart function, bilirubin, transplant candidacy
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AASLD: portal hypertension and varices
- *Documents:* [AASLD Practice Guidance on risk stratification and management of portal hypertension and…](https://doi.org/10.1097/hep.0000000000000647) (2024); [ACR Appropriateness Criteria® Radiologic Management of Portal Hypertension](https://doi.org/10.1016/j.jacr.2021.02.013) (2021)
- *Also faced in:* [Radiology](radiology.md)
- <sub>`gastro-050`, checked by an AI acting as a specialist</sub>

**Start a vasoactive drug and antibiotics before endoscopy in a bleeding patient who may have cirrhosis?**

- *When:* Choose treatment · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Octreotide plus antibiotic now / Proton pump inhibitor alone until endoscopy / Add balloon or stent bridge if uncontrolled
- *It depends on:* Known or suspected cirrhosis, hematemesis, blood pressure, ascites or jaundice, platelet count, allergy history
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AASLD: portal hypertension and varices
- *Documents:* [AASLD Practice Guidance on risk stratification and management of portal hypertension and…](https://doi.org/10.1097/hep.0000000000000647) (2024); [AGA Clinical Practice Update on the Use of Vasoactive Drugs and Intravenous Albumin in…](https://doi.org/10.1053/j.gastro.2023.10.016) (2024)
- <sub>`gastro-069`, checked by an AI acting as a specialist</sub>

**Which rescue when variceal bleeding continues despite banding and drugs?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Rescue shunt (TIPS) / Balloon tube as a bridge / Esophageal stent as a bridge / Repeat endoscopy
- *It depends on:* shock and blood loss rate, airway protected, hours since balloon placed, MELD score and lactate, portal vein clot, distance to shunt service
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AASLD: portal hypertension and varices
- *Documents:* [AASLD Practice Guidance on risk stratification and management of portal hypertension and…](https://doi.org/10.1097/hep.0000000000000647) (2024)
- <sub>`gastro-305`, checked by an AI acting as a specialist</sub>

**Which treatment for bleeding stomach varices?**

- *When:* Choose treatment · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Endoscopic glue, with or without coils / Shunt (TIPS) / Catheter blockage of the side vein / Balloon tube as a bridge
- *It depends on:* site in the stomach, side vein from spleen to kidney on CT, past encephalopathy, ascites, portal or splenic vein clot, local skill
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AASLD: portal hypertension and varices
- *Documents:* [AASLD Practice Guidance on risk stratification and management of portal hypertension and…](https://doi.org/10.1097/hep.0000000000000647) (2024); [Patient-Friendly Summary of the ACR Appropriateness Criteria®: Radiologic Management of…](https://doi.org/10.1016/j.jacr.2026.02.032) (2026)
- *Also faced in:* [Radiology](radiology.md)
- <sub>`gastro-306`, checked by an AI acting as a specialist</sub>

**Give platelets or plasma before banding for active variceal bleeding?**

- *When:* Dose and deliver · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* None, go to endoscopy / Platelets or fibrinogen only / Clot-strength test to guide products / Plasma within massive transfusion
- *It depends on:* bleeding still active, platelet count, fibrinogen, INR, volume overload, anticoagulant use
- *AI:* ▲ informs. Today: early research
- *Guidance to check:* AASLD: procedural bleeding in liver disease
- *Documents:* [Vascular Liver Disorders, Portal Vein Thrombosis, and Procedural Bleeding in Patients With…](https://doi.org/10.1002/hep.31646) (2021); [AASLD Practice Guidance on risk stratification and management of portal hypertension and…](https://doi.org/10.1097/hep.0000000000000647) (2024)
- <sub>`gastro-307`, checked by an AI acting as a specialist</sub>

**Which plan to prevent another bleed after a first variceal bleed?**

- *When:* Monitor · *Clinical task:* [treatment](../docs/SCAFFOLDS.md#choose)
- *Options:* Beta-blocker plus repeat banding / Banding alone / Beta-blocker alone / Shunt (TIPS)
- *It depends on:* early shunt already placed, blood pressure and creatinine, ascites, past encephalopathy, portal vein clot, transplant candidacy
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AASLD: portal hypertension and varices
- *Documents:* [AASLD Practice Guidance on risk stratification and management of portal hypertension and…](https://doi.org/10.1097/hep.0000000000000647) (2024)
- <sub>`gastro-308`, checked by an AI acting as a specialist</sub>

**Stop the vasoactive drip early, or finish the full course after banding?**

- *When:* Monitor · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Stop after two days / Run for the full course / Stop once an early shunt is done
- *It depends on:* bleeding stopped, liver disease severity, active bleeding at endoscopy, early shunt planned, drug side effects, line access
- *AI:* ● recommends. Today: early research
- *Guidance to check:* AASLD: portal hypertension and varices
- *Documents:* [AASLD Practice Guidance on risk stratification and management of portal hypertension and…](https://doi.org/10.1097/hep.0000000000000647) (2024)
- <sub>`gastro-348`, draft</sub>

**How soon to repeat variceal banding after the last session?**

- *When:* Hand over and follow up · *Clinical task:* [start, stop or wait](../docs/SCAFFOLDS.md#time)
- *Options:* Two to four weeks / Four to eight weeks / Recheck at three to six months once gone
- *It depends on:* size of remaining varices, banding ulcers, recent bleeding, beta-blocker use, platelet count, liver disease severity
- *AI:* ● recommends. Today: human judgment
- *Guidance to check:* AASLD: portal hypertension and varices
- *Documents:* [AASLD Practice Guidance on risk stratification and management of portal hypertension and…](https://doi.org/10.1097/hep.0000000000000647) (2024)
- <sub>`gastro-349`, draft</sub>

</details>

<details>
<summary><b>Wilson disease</b> (1)</summary>

**Test for Wilson disease in a young patient with unexplained liver disease or liver failure?**

- *When:* Choose tests · *Clinical task:* [investigation](../docs/SCAFFOLDS.md#test)
- *Options:* Ceruloplasmin, urine copper and eye exam / Liver copper measure or gene test / Urgent transplant center call for liver failure / No further testing
- *It depends on:* age, ceruloplasmin, hemolysis with low alkaline phosphatase, eye ring or neurologic signs, urine copper, family history
- *AI:* ▲ informs. Today: validated tools
- *Guidance to check:* AASLD: Wilson disease
- *Documents:* [Minimal Criteria to Screen for Wilson Disease: A Delphi Consensus in the United States](https://doi.org/10.1155/ijh/5525442) (2025)
- *Also faced in:* [Genetics and rare disease](genetics-and-rare-disease.md)
- <sub>`gastro-309`, checked by an AI acting as a specialist</sub>

</details>

## Documents behind this page

292 of 362 decisions name a document. When one of these changes, the decisions that use it need another look.

<details>
<summary>See all 160 documents</summary>

| Document | From | Decisions | How far AI read it |
| :--- | :--- | ---: | :--- |
| [AASLD Practice Guidance on risk stratification and management of portal hypertension and varices in cirrhosis](https://doi.org/10.1097/hep.0000000000000647) (2024) | AASLD | 11 | AI saw it only in search results |
| [AASLD AST Practice Guideline on adult liver transplantation: Candidate evaluation](https://doi.org/10.1097/hep.0000000000001644) (2026) | AASLD and AST | 10 | AI opened the full text |
| [ACG Clinical Guideline Update: Ulcerative Colitis in Adults](https://doi.org/10.14309/ajg.0000000000003463) (2025) | ACG | 9 | AI read the summary |
| [AGA Clinical Practice Update on Inpatient Management of Adults With Inflammatory Bowel Disease: Expert Review](https://doi.org/10.1053/j.gastro.2025.08.039) (2026) | AGA | 9 | AI read the summary |
| [American College of Gastroenterology Guidelines: Management of Acute Pancreatitis](https://doi.org/10.14309/ajg.0000000000002645) (2024) | ACG | 9 | AI opened the full text |
| [AASLD Practice Guidance on prevention, diagnosis, and treatment of hepatocellular carcinoma](https://doi.org/10.1097/hep.0000000000000466) (2023) | AASLD | 8 | AI opened the full text |
| [ACG Clinical Guideline for the Diagnosis and Management of Gastroesophageal Reflux Disease](https://doi.org/10.14309/ajg.0000000000001538) (2022) | ACG | 8 | AI opened the full text |
| [Diagnosis, Evaluation, and Management of Ascites, Spontaneous Bacterial Peritonitis and Hepatorenal Syndrome: 2021 Practice Guidance by the American Association for the Study of Liver Diseases](https://doi.org/10.1002/hep.31884) (2021) | AASLD | 7 | AI saw it only in search results |
| [Acute Liver Failure Guidelines](https://doi.org/10.14309/ajg.0000000000002340) (2023) | ACG | 6 | AI read the summary |
| [AASLD practice guidance on primary sclerosing cholangitis and cholangiocarcinoma](https://doi.org/10.1002/hep.32771) (2023) | AASLD | 5 | AI saw it only in search results |
| [ACG Clinical Guideline: Diagnosis and Management of Eosinophilic Esophagitis](https://doi.org/10.14309/ajg.0000000000003194) (2025) | ACG | 5 | AI read the summary |
| [ACG Clinical Guideline: Diagnosis and Management of Gastric Premalignant Conditions](https://doi.org/10.14309/ajg.0000000000003350) (2025) | ACG | 5 | AI opened the full text |
| [ACG Clinical Guideline: Immune Checkpoint Inhibitor Gastrointestinal, Hepatic, and Pancreatic Toxicity](https://doi.org/10.14309/ajg.0000000000004258) (2027) | ACG | 5 | AI read the summary |
| [ACG Clinical Guideline: Management of Crohn's Disease in Adults](https://doi.org/10.14309/ajg.0000000000003465) (2025) | ACG | 5 | AI read the summary |
| [ACG Clinical Guideline: Management of Irritable Bowel Syndrome](https://doi.org/10.14309/ajg.0000000000001036) (2021) | ACG | 5 | AI read the summary |
| [ACG Clinical Guideline: Preventive Care for Patients With Cirrhosis](https://doi.org/10.14309/ajg.0000000000004186) (2026) | ACG | 5 | AI opened the full text |
| [ACG Clinical Guideline: Upper Gastrointestinal and Ulcer Bleeding](https://doi.org/10.14309/ajg.0000000000001245) (2021) | ACG | 5 | AI read the summary |
| [AGA Clinical Practice Update on Screening and Surveillance in Individuals at Increased Risk for Gastric Cancer in the United States: Expert Review](https://doi.org/10.1053/j.gastro.2024.11.001) (2025) | AGA | 5 | AI read the summary |
| [AGA Clinical Practice Update on the Management of Ascites, Volume Overload, and Hyponatremia in Cirrhosis: Expert Review](https://doi.org/10.1053/j.gastro.2025.08.029) (2025) | AGA | 5 | AI read the summary |
| [AGA Living Clinical Practice Guideline on the Pharmacologic Management of Moderate-to-Severe Crohn's Disease](https://doi.org/10.1053/j.gastro.2025.09.038) (2025) | AGA | 5 | AI read the summary |
| [American College of Gastroenterology Guidelines Update: Diagnosis and Management of Celiac Disease](https://doi.org/10.14309/ajg.0000000000002075) (2023) | ACG | 5 | AI saw it only in search results |
| [American College of Gastroenterology-Canadian Association of Gastroenterology Clinical Practice Guideline: Management of Anticoagulants and Antiplatelets During Acute Gastrointestinal Bleeding and the Periendoscopic Period](https://doi.org/10.1093/jcag/gwac010) (2022) | ACG and CAG | 5 | AI read the summary |
| [Diagnosis and Management of Autoimmune Hepatitis in Adults and Children: 2019 Practice Guidance and Guidelines From the American Association for the Study of Liver Diseases](https://doi.org/10.1002/hep.31065) (2020) | AASLD | 5 | AI saw it only in search results |
| [Hepatitis C Guidance 2023 Update: AASLD-IDSA Recommendations for Testing, Managing, and Treating Hepatitis C Virus Infection](https://doi.org/10.1093/cid/ciad319) (2023) | AASLD and IDSA | 5 | AI read the summary |
| [AASLD AST Practice Guideline on adult liver transplantation: Diagnosis and management of graft-related complications](https://doi.org/10.1097/lvt.0000000000000715) (2026) | AASLD and AST | 4 | AI read the summary |
| [ACG Clinical Guideline: Alcohol-Associated Liver Disease](https://doi.org/10.14309/ajg.0000000000002572) (2024) | ACG | 4 | AI opened the full text |
| [ACG Clinical Guideline: Diagnosis and Management of Small Bowel Bleeding](https://doi.org/10.1038/ajg.2015.246) (2015) | ACG | 4 | AI read the summary |
| [ACG Clinical Guideline: Hepatic Encephalopathy](https://doi.org/10.14309/ajg.0000000000003899) (2026) | ACG | 4 | AI read the summary |
| [ACG Clinical Guideline: Treatment of Helicobacter pylori Infection](https://doi.org/10.14309/ajg.0000000000002968) (2024) | ACG | 4 | AI read the summary |
| [AGA Clinical Practice Update on Advances in Per-Oral Endoscopic Myotomy (POEM) and Remaining Questions-What We Have Learned in the Past Decade: Expert Review](https://doi.org/10.1053/j.gastro.2024.08.038) (2024) | AGA | 4 | AI read the summary |
| [AGA Clinical Practice Update on Pregnancy-Related Gastrointestinal and Liver Disease: Expert Review](https://doi.org/10.1053/j.gastro.2024.06.014) (2024) | AGA | 4 | AI read the summary |
| [AGA Clinical Practice Update on the Use of Vasoactive Drugs and Intravenous Albumin in Cirrhosis: Expert Review](https://doi.org/10.1053/j.gastro.2023.10.016) (2024) | AGA | 4 | AI read the summary |
| [AGA Living Clinical Practice Guideline on Pharmacological Management of Moderate-to-Severe Ulcerative Colitis](https://doi.org/10.1053/j.gastro.2024.10.001) (2024) | AGA | 4 | AI read the summary |
| [ASGE guideline on the role of endoscopy in the evaluation and management of choledocholithiasis](https://doi.org/10.1016/j.gie.2018.10.001) (2019) | ASGE | 4 | AI read the summary |
| [Acute kidney injury in patients with cirrhosis: Acute Disease Quality Initiative (ADQI) and International Club of Ascites (ICA) joint multidisciplinary consensus meeting](https://doi.org/10.1016/j.jhep.2024.03.031) (2024) | ADQI and ICA | 4 | AI opened the full text |
| [American Gastroenterological Association Clinical Practice Update: Management of Pancreatic Necrosis](https://doi.org/10.1053/j.gastro.2019.07.064) (2020) | AGA | 4 | AI read the summary |
| [Management of Patients With Acute Lower Gastrointestinal Bleeding: An Updated ACG Guideline](https://doi.org/10.14309/ajg.0000000000002130) (2023) | ACG | 4 | AI read the summary |
| [Vascular Liver Disorders, Portal Vein Thrombosis, and Procedural Bleeding in Patients With Liver Disease: 2020 Practice Guidance by the American Association for the Study of Liver Diseases](https://doi.org/10.1002/hep.31646) (2021) | AASLD | 4 | AI saw it only in search results |
| [(Excerpt from the 2022 American Association for the Study of Liver Diseases clinical practice guideline: management of primary sclerosing cholangitis and cholangiocarcinoma)](https://doi.org/10.3760/cma.j.cn501113-20221226-00612) (2023) | AASLD (excerpt in Chinese journal) | 4 | AI read the summary |
| [2017 Infectious Diseases Society of America Clinical Practice Guidelines for the Diagnosis and Management of Infectious Diarrhea](https://doi.org/10.1093/cid/cix669) (2017) | IDSA | 3 | AI read the summary |
| [AASLD AGA clinical Practice Guideline on management of primary biliary cholangitis](https://doi.org/10.1097/hep.0000000000001875) (2026) | AASLD and AGA | 3 | AI read the summary |
| [AASLD ISDA Practice Guideline on treatment of chronic hepatitis B](https://doi.org/10.1097/hep.0000000000001549) (2026) | AASLD and IDSA | 3 | AI read the summary |
| [AASLD Practice Guidance on the clinical assessment and management of nonalcoholic fatty liver disease](https://doi.org/10.1097/hep.0000000000000323) (2023) | AASLD | 3 | AI opened the full text |
| [AASLD Practice Guidance: Palliative care and symptom-based management in decompensated cirrhosis](https://doi.org/10.1002/hep.32378) (2022) | AASLD | 3 | AI opened the full text |
| [AASLD practice guidance on drug, herbal, and dietary supplement-induced liver injury](https://doi.org/10.1002/hep.32689) (2023) | AASLD | 3 | AI opened the full text |
| [ACG Clinical Guideline: Chronic Pancreatitis](https://doi.org/10.14309/ajg.0000000000000535) (2020) | ACG | 3 | AI read the summary |
| [ACG Clinical Guideline: Diagnosis and Management of Biliary Strictures](https://doi.org/10.14309/ajg.0000000000002190) (2023) | ACG | 3 | AI read the summary |
| [ACG Clinical Guideline: Diagnosis and Management of Idiosyncratic Drug-Induced Liver Injury](https://doi.org/10.14309/ajg.0000000000001259) (2021) | ACG | 3 | AI read the summary |
| [ACG Clinical Guideline: Disorders of the Hepatic and Mesenteric Circulation](https://doi.org/10.14309/ajg.0000000000000486) (2020) | ACG | 3 | AI read the summary |
| [ACG Clinical Guideline: Gastroparesis](https://doi.org/10.14309/ajg.0000000000001874) (2022) | ACG | 3 | AI opened the full text |
| [ACG Clinical Guidelines: Management of Benign Anorectal Disorders](https://doi.org/10.14309/ajg.0000000000001507) (2021) | ACG | 3 | AI read the summary |
| [AGA Clinical Practice Guideline on Endoscopic Eradication Therapy of Barrett's Esophagus and Related Neoplasia](https://doi.org/10.1053/j.gastro.2024.03.019) (2024) | AGA | 3 | AI opened the full text |
| [AGA Clinical Practice Guideline on Management of Gastroparesis](https://doi.org/10.1053/j.gastro.2025.08.004) (2025) | AGA | 3 | AI read the summary |
| [AGA Clinical Practice Guideline on Surveillance of Barrett's Esophagus](https://doi.org/10.1053/j.gastro.2025.09.012) (2025) | AGA | 3 | AI read the summary |
| [AGA Clinical Practice Guideline on the Management of Pouchitis and Inflammatory Pouch Disorders](https://doi.org/10.1053/j.gastro.2023.10.015) (2024) | AGA | 3 | AI read the summary |
| [AGA Clinical Practice Guideline on the Role of Biomarkers for the Management of Crohn's Disease](https://doi.org/10.1053/j.gastro.2023.09.029) (2023) | AGA | 3 | AI read the summary |
| [AGA Clinical Practice Update on Incorporating Functional Lumen Imaging Probe Into Esophageal Clinical Practice: Expert Review](https://doi.org/10.1053/j.gastro.2025.05.011) (2025) | AGA | 3 | AI read the summary |
| [AGA Clinical Practice Update on New Technology and Innovation for Surveillance and Screening in Barrett's Esophagus: Expert Review](https://doi.org/10.1016/j.cgh.2022.06.003) (2022) | AGA | 3 | AI read the summary |
| [AGA Clinical Practice Update on Surveillance of Pancreatic Cystic Lesions and Hepatocellular Carcinoma in Older Adults: Expert Review](https://doi.org/10.1016/j.cgh.2026.08.005) (2027) | AGA | 3 | AI read the summary |
| [AGA Clinical Practice Update on the Endoscopic Approach to Recurrent Acute and Chronic Pancreatitis: Expert Review](https://doi.org/10.1053/j.gastro.2022.07.079) (2022) | AGA | 3 | AI read the summary |
| [American Society for Gastrointestinal Endoscopy guideline on the diagnosis and management of GERD: summary and recommendations](https://doi.org/10.1016/j.gie.2024.10.008) (2025) | ASGE | 3 | AI read the summary |
| [American Society for Gastrointestinal Endoscopy guideline on the role of endoscopy in the diagnosis and management of solid pancreatic masses: summary and recommendations](https://doi.org/10.1016/j.gie.2024.06.002) (2024) | ASGE | 3 | AI read the summary |
| [American Society for Gastrointestinal Endoscopy guideline on the role of endoscopy in the management of chronic pancreatitis: summary and recommendations](https://doi.org/10.1016/j.gie.2024.05.016) (2024) | ASGE | 3 | AI read the summary |
| [Management of Immune-Related Adverse Events in Patients Treated With Immune Checkpoint Inhibitor Therapy: ASCO Guideline Update](https://doi.org/10.1200/jco.21.01440) (2021) | ASCO | 3 | AI read the summary |
| [Optimizing Bowel Preparation Quality for Colonoscopy: Consensus Recommendations by the US Multi-Society Task Force on Colorectal Cancer](https://doi.org/10.14309/ajg.0000000000003287) (2025) | US Multi-Society Task Force | 3 | AI read the summary |
| [Semaglutide therapy for metabolic dysfunction-associated steatohepatitis: November 2025 updates to AASLD Practice Guidance](https://doi.org/10.1097/hep.0000000000001608) (2026) | AASLD | 3 | AI read the summary |
| [Updated treatment targets in inflammatory bowel disease (STRIDE-III): an initiative of the International Organization for the Study of IBD](https://doi.org/10.1016/s2468-1253%2826%2900292-x) (2026) | IOIBD | 3 | AI read the summary |
| [ACG Clinical Guideline: Diagnosis and Management of Pancreatic Cysts](https://doi.org/10.1038/ajg.2018.14) (2018) | ACG | 2 | AI read the summary |
| [ACG Clinical Guidelines: Diagnosis and Management of Achalasia](https://ersearch2.cvtisr.sk/vufind/SummonRecord/FETCH-LOGICAL-c403t-489f8bd3034d8203b007e69c4dd8902107f59ca75d0a33c60fb064219ea365f53/Details?lng=cs) (2020) | ACG | 2 | AI saw it only in search results |
| [ACG and CAG Clinical Guideline: Management of Dyspepsia](https://doi.org/10.1038/ajg.2017.154) (2017) | ACG and CAG | 2 | AI read the summary |
| [ACG clinical guideline: epidemiology, risk factors, patterns of presentation, diagnosis, and management of colon ischemia (CI)](https://doi.org/10.1038/ajg.2014.395) (2015) | ACG | 2 | AI saw it only in search results |
| [AGA Clinical Practice Guideline on the Role of Biomarkers for the Management of Ulcerative Colitis](https://doi.org/10.1053/j.gastro.2022.12.007) (2023) | AGA | 2 | AI read the summary |
| [AGA Clinical Practice Update on Appropriate and Tailored Polypectomy: Expert Review](https://doi.org/10.1016/j.cgh.2023.10.012) (2024) | AGA | 2 | AI read the summary |
| [AGA Clinical Practice Update on Diagnosis and Management of Cyclic Vomiting Syndrome: Commentary](https://doi.org/10.1053/j.gastro.2024.05.031) (2024) | AGA | 2 | AI read the summary |
| [AGA Clinical Practice Update on Diet and Nutritional Therapies in Patients With Inflammatory Bowel Disease: Expert Review](https://doi.org/10.1053/j.gastro.2023.11.303) (2024) | AGA | 2 | AI read the summary |
| [AGA Clinical Practice Update on Endoscopic Management of Perforations in Gastrointestinal Tract: Expert Review](https://doi.org/10.1016/j.cgh.2021.06.045) (2021) | AGA | 2 | AI read the summary |
| [AGA Clinical Practice Update on Endoscopic Therapies for Non-Variceal Upper Gastrointestinal Bleeding: Expert Review](https://doi.org/10.1053/j.gastro.2020.05.095) (2020) | AGA | 2 | AI read the summary |
| [AGA Clinical Practice Update on Evaluation and Management of Refractory Constipation: Expert Review](https://doi.org/10.1016/j.cgh.2025.09.031) (2026) | AGA | 2 | AI read the summary |
| [AGA Clinical Practice Update on Management of Refractory Celiac Disease: Expert Review](https://doi.org/10.1053/j.gastro.2022.07.086) (2022) | AGA | 2 | AI read the summary |
| [AGA Clinical Practice Update on Risk Stratification for Colorectal Cancer Screening and Post-Polypectomy Surveillance: Expert Review](https://doi.org/10.1053/j.gastro.2023.06.033) (2023) | AGA | 2 | AI opened the full text |
| [AGA Clinical Practice Update on Surveillance for Hepatobiliary Cancers in Patients With Primary Sclerosing Cholangitis: Expert Review](https://doi.org/10.1016/j.cgh.2019.07.011) (2019) | AGA | 2 | AI read the summary |
| [AGA Clinical Practice Update on the Evaluation and Management of Metabolic Dysfunction- and Alcohol-Associated Liver Disease: Expert Review](https://doi.org/10.1016/j.cgh.2026.07.027) (2026) | AGA | 2 | AI read the summary |
| [AGA Clinical Practice Update on the Role of Artificial Intelligence in Colon Polyp Diagnosis and Management: Commentary](https://doi.org/10.1053/j.gastro.2023.07.010) (2023) | AGA | 2 | AI read the summary |
| [AGA Clinical Practice Update on the Role of Noninvasive Biomarkers in the Evaluation and Management of Nonalcoholic Fatty Liver Disease: Expert Review](https://doi.org/10.1053/j.gastro.2023.06.013) (2023) | AGA | 2 | AI read the summary |
| [ASGE guideline on the management of cholangitis](https://doi.org/10.1016/j.gie.2020.12.032) (2021) | ASGE | 2 | AI read the summary |
| [American Society for Gastrointestinal Endoscopy consensus recommendations on the endoscopic management of eosinophilic esophagitis-part 2: disease assessment, monitoring, and pediatric considerations](https://doi.org/10.1016/j.gie.2025.10.032) (2026) | ASGE | 2 | AI read the summary |
| [American Society for Gastrointestinal Endoscopy guideline on the role of endoscopy in acute lower gastrointestinal bleeding](https://doi.org/10.1016/j.gie.2026.06.046) (2027) | ASGE | 2 | AI read the summary |
| [American Society for Gastrointestinal Endoscopy guideline on the role of therapeutic EUS in the management of biliary tract disorders: summary and recommendations](https://doi.org/10.1016/j.gie.2024.03.027) (2024) | ASGE | 2 | AI read the summary |
| [Clinical Practice Guideline for the Surgical Management of Ulcerative Colitis](https://doi.org/10.1097/dcr.0000000000004290) (2026) | ASCRS | 2 | AI saw it only in search results |
| [Global Consensus Statement on the Management of Pregnancy in Inflammatory Bowel Disease](https://doi.org/10.14309/ajg.0000000000003651) (2026) | Global Consensus Consortium | 2 | AI read the summary |
| [Guidelines on management of cyclic vomiting syndrome in adults by the American Neurogastroenterology and Motility Society and the Cyclic Vomiting Syndrome Association](https://doi.org/10.1111/nmo.13604) (2019) | ANMS and CVSA | 2 | AI opened the full text |
| [International Association of Pancreatology Revised Guidelines on Acute Pancreatitis 2025: Supported and Endorsed by the American Pancreatic Association, European Pancreatic Club, Indian Pancreas Club, and Japan Pancreas Society](https://doi.org/10.1016/j.pan.2025.04.020) (2025) | IAP/APA | 2 | AI read the summary |
| [Reproductive Health and Liver Disease: Practice Guidance by the American Association for the Study of Liver Diseases](https://doi.org/10.1002/hep.31559) (2021) | AASLD | 2 | AI saw it only in search results |
| [The American Society of Colon and Rectal Surgeons Clinical Practice Guidelines for the Management of Fecal Incontinence](https://www.guidelinecentral.com/guideline/9290/) (2023) | ASCRS | 2 | AI saw it only in search results |
| [Vonoprazan Meets Primary Endpoint in Phase 2 Eosinophilic Esophagitis Trial](https://www.hcplive.com/view/vonoprazan-meets-primary-endpoint-in-phase-2-eosinophilic-esophagitis-trial) (2026) | HCPLive | 2 | AI saw it only in search results |
| [A global consensus on the definitions, diagnosis and management of fibrostenosing small bowel Crohn's disease in clinical practice](https://doi.org/10.1038/s41575-024-00935-y) (2024) | Consensus panel | 1 | AI read the summary |
| [A prospective multicenter validation of RETREAT for posttransplantation HCC recurrence prediction.](https://doi.org/10.1097/HEP.0000000000001297) (2025) | North American transplant center authors | 1 | AI read the summary |
| [AASLD AST NASPGHAN Practice Guideline on pediatric liver transplantation: Candidate evaluation](https://doi.org/10.1097/hep.0000000000001805) (2027) | AASLD, AST and NASPGHAN | 1 | AI read the summary |
| [AASLD AST NASPGHAN Practice Guideline on pediatric liver transplantation: Posttransplant management](https://doi.org/10.1097/lvt.0000000000000939) (2026) | AASLD, AST and NASPGHAN | 1 | AI read the summary |
| [AASLD AST Practice Guideline on adult liver transplantation: Diagnosis and post-transplant management of non-graft-related complications](https://doi.org/10.1097/lvt.0000000000000785) (2026) | AASLD and AST | 1 | AI read the summary |
| [ACG Clinical Guideline: Diagnosis and Management of Adenomatous Colorectal Polyposis Syndromes](https://doi.org/10.14309/ajg.0000000000004105) (2026) | ACG | 1 | AI read the summary |
| [ACG Clinical Guideline: Diagnosis and Management of Gastrointestinal Subepithelial Lesions](https://doi.org/10.14309/ajg.0000000000002100) (2023) | ACG | 1 | AI read the summary |
| [ACG Clinical Guideline: Evaluation of Abnormal Liver Chemistries](https://doi.org/10.1038/ajg.2016.517) (2017) | ACG | 1 | AI read the summary |
| [ACG Clinical Guideline: Focal Liver Lesions](https://doi.org/10.14309/ajg.0000000000002857) (2024) | ACG | 1 | AI read the summary |
| [ACG Clinical Guideline: Perioperative Risk Assessment and Management in Patients With Cirrhosis](https://doi.org/10.14309/ajg.0000000000003616) (2025) | ACG | 1 | AI read the summary |
| [ACG Clinical Guideline: Small Intestinal Bacterial Overgrowth](https://doi.org/10.14309/ajg.0000000000000501) (2020) | ACG | 1 | AI read the summary |
| [ACR Appropriateness Criteria® Radiologic Management of Portal Hypertension](https://doi.org/10.1016/j.jacr.2021.02.013) (2021) | ACR | 1 | AI read the summary |
| [AGA Clinical Practice Guideline on the Pharmacological Management of Irritable Bowel Syndrome With Constipation](https://doi.org/10.1053/j.gastro.2022.04.016) (2022) | AGA | 1 | AI read the summary |
| [AGA Clinical Practice Guideline on the Pharmacological Management of Irritable Bowel Syndrome With Diarrhea](https://doi.org/10.1053/j.gastro.2022.04.017) (2022) | AGA | 1 | AI read the summary |
| [AGA Clinical Practice Guideline on the Prevention and Treatment of Hepatitis B Virus Reactivation in At-Risk Individuals](https://doi.org/10.1053/j.gastro.2024.11.008) (2025) | AGA | 1 | AI read the summary |
| [AGA Clinical Practice Guidelines on the Laboratory Evaluation of Functional Diarrhea and Diarrhea-Predominant Irritable Bowel Syndrome in Adults (IBS-D)](https://doi.org/10.1053/j.gastro.2019.07.004) (2019) | AGA | 1 | AI saw it only in search results |
| [AGA Clinical Practice Guidelines on the Medical Management of Moderate to Severe Luminal and Perianal Fistulizing Crohn's Disease](https://doi.org/10.1053/j.gastro.2021.04.022) (2021) | AGA | 1 | AI saw it only in search results |
| [AGA Clinical Practice Update on Diagnosis and Monitoring of Celiac Disease-Changing Utility of Serology and Histologic Measures: Expert Review](https://doi.org/10.1053/j.gastro.2018.12.010) (2019) | AGA | 1 | AI saw it only in search results |
| [AGA Clinical Practice Update on Esophageal Dysfunction Due to Disordered Immunity and Infection: Expert Review](https://doi.org/10.1016/j.cgh.2024.08.027) (2024) | AGA | 1 | AI opened the full text |
| [AGA Clinical Practice Update on Gastric Peroral Endoscopic Myotomy for Gastroparesis: Commentary](https://doi.org/10.1053/j.gastro.2023.02.027) (2023) | AGA | 1 | AI read the summary |
| [AGA Clinical Practice Update on Management of Clostridioides difficile Infection in Inflammatory Bowel Disease: Expert Review](https://doi.org/10.1053/j.gastro.2026.03.008) (2026) | AGA | 1 | AI read the summary |
| [AGA Clinical Practice Update on Management of Gastric Polyps: Expert Review](https://doi.org/10.1016/j.cgh.2026.01.007) (2026) | AGA | 1 | AI read the summary |
| [AGA Clinical Practice Update on Management of Hepatitis Delta: Commentary](https://doi.org/10.1053/j.gastro.2025.07.037) (2025) | AGA | 1 | AI read the summary |
| [AGA Clinical Practice Update on Management of Inflammatory Bowel Disease in Patients With Malignancy: Commentary](https://doi.org/10.1016/j.cgh.2024.03.032) (2024) | AGA | 1 | AI read the summary |
| [AGA Clinical Practice Update on Management of Portal Vein Thrombosis in Patients With Cirrhosis: Expert Review](https://doi.org/10.1053/j.gastro.2024.10.038) (2025) | AGA | 1 | AI read the summary |
| [AGA Clinical Practice Update on Pancreas Cancer Screening in High-Risk Individuals: Expert Review](https://doi.org/10.1053/j.gastro.2020.03.088) (2020) | AGA | 1 | AI read the summary |
| [AGA Clinical Practice Update on Risk Stratification and Emerging Surveillance Strategies for Hepatocellular Carcinoma: Expert Review](https://doi.org/10.1053/j.gastro.2026.03.006) (2026) | AGA | 1 | AI read the summary |
| [AGA Clinical Practice Update on Small Intestinal Bacterial Overgrowth: Expert Review](https://doi.org/10.1053/j.gastro.2020.06.090) (2020) | AGA | 1 | AI read the summary |
| [AGA Clinical Practice Update on the Diagnosis and Management of Extraesophageal Gastroesophageal Reflux Disease: Expert Review](https://doi.org/10.1016/j.cgh.2023.01.040) (2023) | AGA | 1 | AI read the summary |
| [AGA Clinical Practice Update on the Epidemiology, Evaluation, and Management of Exocrine Pancreatic Insufficiency: Expert Review](https://doi.org/10.1053/j.gastro.2023.07.007) (2023) | AGA | 1 | AI read the summary |
| [AGA Clinical Practice Update on the Role of Diet in Irritable Bowel Syndrome: Expert Review](https://doi.org/10.1053/j.gastro.2021.12.248) (2022) | AGA | 1 | AI read the summary |
| [AGA Clinical Practice Update on the Role of Intestinal Ultrasound in Inflammatory Bowel Disease: Commentary](https://doi.org/10.1016/j.cgh.2024.04.039) (2024) | AGA | 1 | AI read the summary |
| [AGA Clinical Practice Update on the Role of Liver Biopsy: Commentary](https://doi.org/10.1016/j.cgh.2026.09.015) (2026) | AGA | 1 | AI read the summary |
| [ASGE guideline on screening for pancreatic cancer in individuals with genetic susceptibility: summary and recommendations](https://doi.org/10.1016/j.gie.2021.12.001) (2022) | ASGE | 1 | AI saw it only in search results |
| [ASGE guideline on the management of achalasia](https://www.asge.org/home/resources/publications/guidelines/asge-guideline-on-the-management-of-achalasia) (2020) | ASGE | 1 | AI saw it only in search results |
| [American Gastroenterological Association-American College of Gastroenterology Clinical Practice Guideline: Pharmacological Management of Chronic Idiopathic Constipation](https://doi.org/10.1053/j.gastro.2023.03.214) (2023) | AGA/ACG | 1 | AI read the summary |
| [American Society for Gastrointestinal Endoscopy guideline on management of post-liver transplant biliary strictures: summary and recommendations](https://doi.org/10.1016/j.gie.2022.10.007) (2023) | ASGE | 1 | AI read the summary |
| [American Society for Gastrointestinal Endoscopy guideline on post-ERCP pancreatitis prevention strategies: summary and recommendations](https://doi.org/10.1016/j.gie.2022.10.005) (2023) | ASGE | 1 | AI saw it only in search results |
| [American Society for Gastrointestinal Endoscopy guideline on the role of endoscopy in the diagnosis of malignancy in biliary strictures of undetermined etiology: summary and recommendations](https://doi.org/10.1016/j.gie.2023.06.005) (2023) | ASGE | 1 | AI read the summary |
| [BEACON-HCC: Best evidence and North American consensus on treatment allocation for hepatocellular carcinoma](https://doi.org/10.1097/hep.0000000000001834) (2027) | BEACON-HCC panel | 1 | AI read the summary |
| [Battery Ingestion Triage and Treatment Guideline](https://www.poison.org:443/battery/guideline) (2018) | National Capital Poison Center | 1 | AI saw it only in search results |
| [Canadian Association of Gastroenterology Clinical Practice Guideline for the Endoscopic Management of Nonvariceal Nonpeptic Ulcer Upper Gastrointestinal Bleeding](https://doi.org/10.1053/j.gastro.2025.04.041) (2025) | CAG | 1 | AI read the summary |
| [Canadian Association of Gastroenterology Clinical Practice Guideline on the Management of Bile Acid Diarrhea](https://doi.org/10.1016/j.cgh.2019.08.062) (2020) | CAG | 1 | AI read the summary |
| [Clinical Practice Guideline Revision: Management of Hyperbilirubinemia in the Newborn Infant 35 or More Weeks of Gestation](https://doi.org/10.1542/peds.2022-058859) (2022) | AAP | 1 | AI saw it only in search results |
| [Comparison of six hepatocellular carcinoma prediction models in Japanese patients after sustained virologic response undergoing rigorous surveillance for hepatocellular carcinoma.](https://doi.org/10.1111/jgh.16494) (2024) | Japanese nationwide hepatitis C cohort authors | 1 | AI read the summary |
| [Contemporary multicentre validation and comparative performance of Day 1 prognostic scores in acute severe ulcerative colitis.](https://doi.org/10.1093/ecco-jcc/jjag155) (2026) | Australian multicenter colitis authors | 1 | AI read the summary |
| [Development and validation of a novel model to predict liver-related mortality in patients with idiosyncratic drug-induced liver injury.](https://doi.org/10.1016/j.hbpd.2023.06.002) (2023) | Multicenter drug-induced liver injury authors | 1 | AI read the summary |
| [Diagnosis and Management of Acute Left-Sided Colonic Diverticulitis: A Clinical Guideline From the American College of Physicians](https://doi.org/10.7326/m21-2710) (2022) | ACP | 1 | AI saw it only in search results |
| [European Society for Paediatric Gastroenterology, Hepatology and Nutrition/North American Society for Pediatric Gastroenterology, Hepatology and Nutrition guidelines for treatment of functional constipation in children aged 0-18 years](https://doi.org/10.1002/jpn3.70447) (2026) | ESPGHAN/NASPGHAN | 1 | AI read the summary |
| [FDA Approves First Treatment for Chronic Hepatitis Delta Virus (HDV) Infection](https://fda.gov/news-events/press-announcements/fda-approves-first-treatment-chronic-hepatitis-delta-virus-hdv-infection) (2026) | FDA | 1 | AI read the summary |
| [FDA Approves Stelara for Pediatric Ulcerative Colitis](https://www.fda.gov/drugs/news-events-human-drugs/fda-approves-stelara-pediatric-ulcerative-colitis) (2026) | FDA | 1 | AI saw it only in search results |
| [FDA approves linerixibat for cholestatic pruritus in PBC](https://news.gastro.org/issues/2026/march/fda-approves-linerixibat-for-cholestatic-pruritus-in-pbc/) (2026) | AGA | 1 | AI read the summary |
| [Minimal Criteria to Screen for Wilson Disease: A Delphi Consensus in the United States](https://doi.org/10.1155/ijh/5525442) (2025) | US Delphi panel | 1 | AI read the summary |
| [Negative Colonoscopy After Positive Multitarget Stool DNA: Subsequent Aerodigestive Cancer Diagnosis and Recommendations in the Community Setting](https://doi.org/10.14309/ctg.0000000000001081) (2026) | Study in ACG journal | 1 | AI read the summary |
| [Notable Approval: FDA Approves First Treatment Shown to Reduce the Risk of Acute Pancreatitis in Adults with Severe Hypertriglyceridemia](https://content.govdelivery.com/accounts/USFDA/bulletins/41d856c) (2026) | FDA | 1 | AI saw it only in search results |
| [Patient-Friendly Summary of the ACR Appropriateness Criteria®: Radiologic Management of Gastric Varices](https://doi.org/10.1016/j.jacr.2026.02.032) (2026) | ACR | 1 | AI saw it only in search results |
| [Screening for Hepatocellular Carcinoma Recurrence After Liver Transplantation: Prospective Validation of Binary Criteria.](https://doi.org/10.1002/cam4.71428) (2025) | Cincinnati and Mass General Brigham authors | 1 | AI read the summary |
| [Serrated Polyposis Syndrome: A Review and Consensus Statement by the US Multi-Society Task Force on Colorectal Cancer](https://doi.org/10.14309/ajg.0000000000004081) (2026) | US Multi-Society Task Force | 1 | AI read the summary |
| [Society for Immunotherapy of Cancer (SITC) clinical practice guideline on immune checkpoint inhibitor-related adverse events](https://doi.org/10.1136/jitc-2021-002435) (2021) | SITC | 1 | AI opened the full text |
| [The American Society of Colon and Rectal Surgeons Clinical Practice Guidelines for the Management of Left-Sided Colonic Diverticulitis](https://doi.org/10.1097/dcr.0000000000004382) (2026) | American Society of Colon and Rectal Surgeons | 1 | AI saw it only in search results |
| [The Surgical Infection Society Guidelines on the Management of Intra-Abdominal Infection: 2024 Update](https://doi.org/10.1089/sur.2024.137) (2024) | Surgical Infection Society | 1 | AI read the summary |
| [Update on the Safety of Andexxa](https://www.fda.gov/vaccines-blood-biologics/safety-availability-biologics/update-safety-andexxa) (2025) | FDA | 1 | AI opened the full text |
| [Updated joint ESPGHAN/NASPGHAN guidelines for management of Helicobacter pylori infection in children and adolescents (2023)](https://doi.org/10.1002/jpn3.12314) (2024) | ESPGHAN and NASPGHAN | 1 | AI read the summary |
| [Validation of CLIF-C ACLF score to define a threshold for futility of intensive care support for patients with acute-on-chronic liver failure.](https://doi.org/10.1186/s13054-018-2156-0) (2018) | Royal Free Hospital liver group authors | 1 | AI read the summary |
| [july 2025 fecalincontinence guideline sidebyside](https://www.guidelinecentral.com/insights/july-2025-fecalincontinence-guideline-sidebyside/) (2025) | ASCRS and ACOG (comparison) | 1 | AI saw it only in search results |

</details>

## Shared with other specialties

These decisions come up here too. Each is kept once, on the page of the specialty that usually makes it.

- Discharge or admit after vomiting blood when the patient is now stable? ([Emergency medicine](emergency-medicine.md))
- Order CT angiography or plan colonoscopy for heavy rectal bleeding? ([Emergency medicine](emergency-medicine.md))
- Remove the gallbladder this admission or weeks later after gallstone pancreatitis? ([General surgery and trauma](general-surgery-and-trauma.md))
- Place a feeding tube in advanced dementia when eating declines? ([Geriatrics and palliative care](geriatrics-and-palliative-care.md))
- Stent or bypass narrowed gut arteries causing pain after meals and weight loss? ([Heart, chest and vascular surgery](heart-chest-and-vascular-surgery.md))
- Add microbiome therapy after repeat C. difficile infection? ([Infectious disease](infectious-disease.md))
- Give antibiotics for bloody diarrhea before the Shiga toxin result is back? ([Infectious disease](infectious-disease.md))
- Which antibiotic plan for a first recurrence of C. difficile infection? ([Infectious disease](infectious-disease.md))
- Hold a GLP-1 drug before elective surgery or sedated endoscopy? ([Nutrition and obesity medicine](nutrition-and-obesity-medicine.md))
- Start an antiviral in late pregnancy for hepatitis B to protect the baby? ([Obstetrics and gynecology](obstetrics-and-gynecology.md))
- Which first drug treatment for advanced liver cancer with well-preserved liver function? ([Oncology](oncology.md))
- Clear a child's impacted stool by mouth at home, by enema, or in hospital? ([Pediatrics and newborn care](pediatrics-and-newborn-care.md))
- Offer a blood test for colon cancer to someone who declines stool tests and colonoscopy? ([Primary care and prevention](primary-care-and-prevention.md))
- Offer colonoscopy or a stool test for average-risk colorectal cancer screening? ([Primary care and prevention](primary-care-and-prevention.md))
- Start colonoscopy before age 45 because a relative had colon cancer or advanced polyps? ([Primary care and prevention](primary-care-and-prevention.md))
- Which medicine to prevent drinking relapse in a patient with cirrhosis? ([Psychiatry and addiction](psychiatry-and-addiction.md))
- Give rotavirus vaccine on time to a baby exposed to a biologic before birth? ([Rheumatology](rheumatology.md))
